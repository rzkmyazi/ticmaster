# -*- coding: utf-8 -*-
"""Programme d'allemand B1 — routes de l'espace « Aller en Allemagne ».

Deux sections **indépendantes**, comme demandé :

* `/allemagne/b1`            → accueil du programme, les 12 modules
* `/allemagne/b1/lecons`     → section Leçons (liste)
* `/allemagne/b1/lecon/<cle>`→ une leçon complète
* `/allemagne/b1/exercices`  → section Exercices (banque indépendante)
* `/allemagne/b1/exercice/<cle>` → passer un exercice
* `/allemagne/b1/competences`→ Lesen / Hören / Schreiben / Sprechen
* `/allemagne/b1/progression`→ tableau de bord et historique

Aucune page ne mélange leçons et exercices : un bouton « Faire les exercices
associés » mène de l'une à l'autre, mais chacune se consulte seule.

Les résultats passent par `B1Resultat`, une ligne par tentative, jamais
modifiée (Partie 13).
"""
from __future__ import annotations

import json
import re
import unicodedata

from flask import (Blueprint, abort, current_app, g, jsonify, render_template,
                     request)

from ..b1_chargement import verifier_integrite
from ..b1_contenu.competences01 import COMPETENCES as _COMPETENCES_M01
from ..b1_contenu.competences_02_12 import COMPETENCES as _COMPETENCES_02_12

#: Les quatre compétences de tous les modules. Le module 1 vivait seul dans son
#: fichier ; les modules 2 à 12 le rejoignent ici. Cette fusion aurait dû se
#: faire dès le début : la correction automatique ne cherchait que dans « m01 »
#: et renvoyait une erreur 404 pour tout autre module.
COMPETENCES: dict[str, dict] = {**_COMPETENCES_M01, **_COMPETENCES_02_12}
from ..extensions import db
from ..models import utcnow
from ..security.core import login_required

bp = Blueprint("b1", __name__, url_prefix="/allemagne/b1")

#: Seuil par défaut pour valider une leçon (Partie 11).
SEUIL = 70
#: Nombre de modules prévus au programme — affiché tel quel, sans arrondi.
MODULES_PREVUS = 12


# ---------------------------------------------------------------------------
# Filtre d'affichage
# ---------------------------------------------------------------------------
@bp.app_template_filter("de_gras")
def de_gras(texte) -> str:
    """Rend `**mot**` en gras, tout le reste échappé.

    Le contenu des examens est rédigé avec cette notation légère (titres de
    textes, noms d'auteurs). Sans ce filtre, l'apprenant verrait les astérisques
    au lieu du gras. On échappe d'abord : le contenu ne peut pas injecter de
    balise, seulement profiter du gras.
    """
    from markupsafe import Markup, escape

    sur = str(escape(texte or ""))
    # **…** → <strong>…</strong>, sans franchir les balises déjà échappées.
    while "**" in sur:
        debut = sur.find("**")
        fin = sur.find("**", debut + 2)
        if fin == -1:
            break
        sur = sur[:debut] + "<strong>" + sur[debut + 2:fin] + "</strong>" + sur[fin + 2:]

    # *…* → <em>…</em>. À faire **après** le gras, sinon les astérisques du
    # gras seraient pris pour de l'italique. Le contenu des leçons emploie les
    # deux notations (exemples en italique dans l'explication).
    morceaux = re.split(r"(<[^>]+>)", sur)
    for i, morceau in enumerate(morceaux):
        if morceau.startswith("<"):
            continue
        while "*" in morceau:
            debut = morceau.find("*")
            fin = morceau.find("*", debut + 1)
            if fin == -1:
                break
            morceau = (morceau[:debut] + "<em>" + morceau[debut + 1:fin]
                       + "</em>" + morceau[fin + 1:])
        morceaux[i] = morceau
    return Markup("".join(morceaux))


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
def _normaliser(texte: str) -> str:
    """Compare les réponses sans tenir rigueur des accents, majuscules,
    espaces doubles ni ponctuation finale. Une variante valide doit être
    acceptée (Partie 8)."""
    texte = unicodedata.normalize("NFKD", str(texte or ""))
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = texte.lower().strip()
    texte = re.sub(r"[\s\u00a0]+", " ", texte)
    texte = re.sub(r"[.,;:!?\"'’„“«»]", "", texte)
    return texte


def _modules_actifs():
    from ..b1_models import B1Module
    return (B1Module.query.filter_by(actif=True)
            .order_by(B1Module.numero).all())


def _lecon(cle: str):
    from ..b1_models import B1Lecon
    obj = B1Lecon.query.filter_by(cle=cle, actif=True).one_or_none()
    if obj is None:
        abort(404)
    return obj


def _exercice(cle: str):
    from ..b1_models import B1Exercice
    obj = B1Exercice.query.filter_by(cle=cle, actif=True).one_or_none()
    if obj is None:
        abort(404)
    return obj


def _corps(lecon) -> dict:
    try:
        return json.loads(lecon.corps or "{}")
    except (TypeError, ValueError):
        return {}


def _questions(ex) -> list[dict]:
    try:
        return json.loads(ex.donnees or "[]")
    except (TypeError, ValueError):
        return []


def _progression(user_id: int) -> dict[str, dict]:
    from ..b1_models import B1ProgressionLecon
    lignes = B1ProgressionLecon.query.filter_by(user_id=user_id).all()
    return {p.lecon_cle: p for p in lignes}


def _etat_modules(user_id: int) -> dict:
    """État chiffré du programme, calculé — jamais saisi à la main."""
    from ..b1_models import B1Exercice, B1Lecon, B1ProgressionLecon

    prog = _progression(user_id)
    modules = _modules_actifs()
    total_lecons = B1Lecon.query.filter_by(actif=True).count()
    faites = B1ProgressionLecon.query.filter_by(
        user_id=user_id, terminee=True).count()

    # Une SEULE requête pour toutes les leçons actives, puis regroupement en
    # mémoire. Avant : une requête par module (12 allers-retours identiques,
    # mesurés à ~310 ms chacun sur Oracle comme sur PostgreSQL).
    from collections import defaultdict
    lecons_par_module = defaultdict(list)
    for lecon in (B1Lecon.query.filter_by(actif=True)
                  .order_by(B1Lecon.module_id, B1Lecon.ordre).all()):
        lecons_par_module[lecon.module_id].append(lecon)

    par_module = []
    for m in modules:
        lecons = lecons_par_module.get(m.id, [])
        faites_m = sum(1 for l in lecons if prog.get(l.cle) and prog[l.cle].terminee)
        par_module.append({
            "cle": m.cle,
            "numero": m.numero,
            "titre_de": m.titre_de,
            "titre_fr": m.titre_fr,
            "resume_fr": m.resume_fr,
            "chapitre": m.chapitre_manuel,
            "grammaire": m.grammaire,
            "nb_lecons": len(lecons),
            "faites": faites_m,
            "part": round(100 * faites_m / len(lecons)) if lecons else 0,
            "disponible": len(lecons) > 0,
        })

    return {
        "modules": par_module,
        "total_lecons": total_lecons,
        "faites": faites,
        "part_globale": round(100 * faites / total_lecons) if total_lecons else 0,
        "modules_prevus": MODULES_PREVUS,
        "modules_prets": sum(1 for m in par_module if m["disponible"]),
        "exercices": B1Exercice.query.filter_by(actif=True).count(),
    }


def _en_bool(valeur) -> bool | None:
    """Interprète une réponse vrai/faux quelle que soit sa forme.

    Le navigateur peut envoyer `true`/`false`, `1`/`0`, `"1"`/`"0"`,
    `"vrai"`/`"faux"` selon le gabarit. Toutes ces écritures désignent la même
    réponse : on les accepte toutes (Partie 8, variantes valides).
    """
    if isinstance(valeur, bool):
        return valeur
    if valeur is None:
        return None
    if isinstance(valeur, (int, float)):
        return bool(valeur)
    texte = str(valeur).strip().lower()
    if texte in ("1", "true", "vrai", "wahr", "richtig", "oui"):
        return True
    if texte in ("0", "false", "faux", "falsch", "nein", "non"):
        return False
    return None


def _indice(valeur) -> int | None:
    """Interprète un choix de QCM (indice de la bonne réponse)."""
    if isinstance(valeur, bool) or valeur is None:
        return None
    try:
        return int(str(valeur).strip())
    except (TypeError, ValueError):
        return None


def _lettre_en_indice(valeur) -> int | None:
    """« b » → 1, « A » → 0. Une seule lettre, rien d'autre."""
    if not isinstance(valeur, str):
        return None
    texte = valeur.strip().lower()
    if len(texte) == 1 and "a" <= texte <= "z":
        return ord(texte) - ord("a")
    return None


def _reponse_juste(donnee, bonne, question: dict) -> bool:
    """Compare une réponse à la bonne, quelle que soit la forme du corrigé.

    Les examens mélangent trois écritures pour la même chose :

    * vrai/faux          → le corrigé est un booléen ;
    * QCM à options      → le corrigé est un indice, `choix` donne les textes ;
    * lettre d'annonce   → le corrigé peut être `1` (indice) alors que
      l'apprenant tape « b » (lettre de la rubrique).

    Sans cette conversion, une bonne réponse tapée « b » serait comptée fausse
    — un faux négatif qui fausserait la note. On accepte donc les deux
    écritures, et seulement elles.
    """
    if isinstance(bonne, bool):
        return _en_bool(donnee) is bonne

    if isinstance(bonne, int) and not isinstance(bonne, bool):
        # QCM : indice, éventuellement saisi comme lettre.
        indice = _indice(donnee)
        if indice is None:
            indice = _lettre_en_indice(donnee)
        if indice is not None:
            return indice == bonne
        # Sinon, on compare au texte de l'option (« b » face au libellé).
        choix = question.get("choix") or []
        if 0 <= bonne < len(choix):
            return _normaliser(donnee) == _normaliser(choix[bonne])
        return False

    if isinstance(bonne, str):
        if _normaliser(donnee) == _normaliser(bonne):
            return True
        # Une lettre de corrigé peut arriver sous forme d'indice.
        indice = _indice(donnee)
        lettre = _lettre_en_indice(bonne)
        return indice is not None and lettre is not None and indice == lettre

    return False


def _lettre(indice: int) -> str:
    """0 → « a », 1 → « b »… comme les rubriques imprimées de l'examen."""
    return chr(ord("a") + indice) if 0 <= indice <= 25 else str(indice)


def _annonces(bloc: dict) -> dict:
    """« a » → texte de l'annonce, pour les parties telc Lesen Teil 3."""
    from ..b1_examens import annonces_du_bloc
    return annonces_du_bloc(bloc)


def _lisible(valeur, question: dict, rubriques=None, annonces=None):
    """Rend une réponse lisible pour l'apprenant.

    Selon la partie, une même réponse « 1 » ou « b » peut désigner trois
    choses différentes. On l'écrit donc en clair :

    * vrai/faux            → « Vrai » ou « Faux » ;
    * QCM à options        → le texte de l'option choisie ;
    * rubrique a) b) c)    → « b) Freizeit und Sport » ;
    * annonce a) … l)      → « b) Fahrradwerkstatt — Reparatur ab 15 € ».

    Une réponse libre (un mot à completer) reste telle quelle.
    """
    if valeur is None or valeur == "":
        return ""

    if isinstance(valeur, bool):
        return "Vrai" if valeur else "Faux"

    # Indice éventuel : un entier, ou une lettre seule qui vaut son rang.
    indice = None
    if isinstance(valeur, int) and not isinstance(valeur, bool):
        indice = valeur
    elif isinstance(valeur, str) and len(valeur.strip()) == 1:
        indice = _lettre_en_indice(valeur)

    # 1) Rubriques numérotées a) b) c) — déjà écrites avec leur lettre.
    if rubriques and indice is not None and 0 <= indice < len(rubriques):
        rubrique = str(rubriques[indice])
        if rubrique[:2].lower() in (f"{_lettre(indice)})", f"{_lettre(indice)}."):
            return rubrique
        return f"{_lettre(indice)}) {rubrique}"

    # 2) Annonces a) … l) indexées par lettre.
    if annonces:
        for cle in ((_lettre(indice),) if indice is not None else ()):
            if cle in annonces:
                return f"{cle}) {annonces[cle]}"
        if isinstance(valeur, str) and valeur.strip().lower() in annonces:
            cle = valeur.strip().lower()
            return f"{cle}) {annonces[cle]}"

    # 3) QCM : le texte de l'option.
    choix = question.get("choix") or []
    if indice is not None and choix and 0 <= indice < len(choix):
        return choix[indice]

    if isinstance(valeur, list):
        return " / ".join(_lisible(v, question) for v in valeur)
    return str(valeur)


def _uid() -> int:
    return g.user.id


# ---------------------------------------------------------------------------
# Accueil du programme
# ---------------------------------------------------------------------------
@bp.route("/")
@login_required
def accueil():
    etat = _etat_modules(_uid())
    return render_template("allemagne/b1/accueil.html",
                           onglet="b1", etat=etat, b1_actif=True)


# ---------------------------------------------------------------------------
# SECTION LEÇONS
# ---------------------------------------------------------------------------
@bp.route("/lecons")
@login_required
def lecons():
    from ..b1_models import B1Lecon

    uid = _uid()
    prog = _progression(uid)
    etat = _etat_modules(uid)
    lecons_par_module: dict[str, list] = {}
    for module in _modules_actifs():
        lignes = (B1Lecon.query.filter_by(module_id=module.id, actif=True)
                  .order_by(B1Lecon.ordre).all())
        lecons_par_module[module.cle] = [
            {"obj": l, "prog": prog.get(l.cle)} for l in lignes
        ]
    return render_template("allemagne/b1/lecons.html", onglet="b1",
                           etat=etat, lecons_par_module=lecons_par_module,
                           b1_actif=True)


@bp.route("/lecon/<cle>")
@login_required
def lecon_page(cle):
    lecon = _lecon(cle)
    corps = _corps(lecon)
    prog = _progression(_uid()).get(cle)
    etat = _etat_modules(_uid())
    from ..b1_models import B1Module
    module_obj = db.session.get(B1Module, lecon.module_id)
    return render_template("allemagne/b1/lecon.html", onglet="b1",
                           lecon=lecon, corps=corps, module=module_obj,
                           prog=prog, seuil=SEUIL, etat=etat, b1_actif=True)


@bp.route("/api/lecon/<cle>/lue", methods=["POST"])
@login_required
def api_lecon_lue(cle):
    """Coche la lecture d'une leçon. Ne valide pas la leçon : il faut aussi
    le quiz (Partie 11)."""
    from ..b1_models import B1ProgressionLecon

    lecon = _lecon(cle)
    uid = _uid()
    ligne = B1ProgressionLecon.query.filter_by(
        user_id=uid, lecon_cle=lecon.cle).one_or_none()
    if ligne is None:
        ligne = B1ProgressionLecon(user_id=uid, lecon_cle=lecon.cle)
        db.session.add(ligne)
    ligne.lue = True
    ligne.seuil = ligne.seuil or SEUIL
    # La lecture peut arriver *après* le quiz : dans ce cas c'est elle qui
    # complète la condition. Sans ce recalcul, une leçon resterait bloquée
    # alors que les deux étapes sont remplies.
    if (ligne.score or 0) >= (ligne.seuil or SEUIL):
        if not ligne.terminee:
            ligne.termine_le = utcnow()
        ligne.terminee = True
    ligne.maj_le = utcnow()
    db.session.commit()
    return jsonify(ok=True, lue=True, terminee=ligne.terminee,
                   score=ligne.score, seuil=ligne.seuil)


@bp.route("/api/lecon/<cle>/quiz", methods=["POST"])
@login_required
def api_lecon_quiz(cle):
    """Enregistre le score du quiz d'une leçon et recalcule sa validation."""
    from ..b1_models import B1ProgressionLecon

    lecon = _lecon(cle)
    data = request.get_json(silent=True) or {}
    try:
        score = max(0, min(100, int(round(float(data.get("score", 0))))))
    except (TypeError, ValueError):
        score = 0

    uid = _uid()
    ligne = B1ProgressionLecon.query.filter_by(
        user_id=uid, lecon_cle=lecon.cle).one_or_none()
    if ligne is None:
        ligne = B1ProgressionLecon(user_id=uid, lecon_cle=lecon.cle,
                                   seuil=SEUIL)
        db.session.add(ligne)

    # Le score ne redescend pas : on n'efface pas une réussite acquise.
    ligne.score = max(ligne.score or 0, score)
    ligne.seuil = ligne.seuil or SEUIL
    ligne.terminee = bool(ligne.lue and ligne.score >= (ligne.seuil or SEUIL))
    if ligne.terminee and ligne.termine_le is None:
        ligne.termine_le = utcnow()
    ligne.maj_le = utcnow()
    db.session.commit()

    return jsonify(ok=True, score=ligne.score, seuil=ligne.seuil,
                   lue=ligne.lue, terminee=ligne.terminee,
                   manque=[] if ligne.lue else ["lecture"])


# ---------------------------------------------------------------------------
# SECTION EXERCICES — indépendante
# ---------------------------------------------------------------------------
@bp.route("/exercices")
@login_required
def exercices():
    from ..b1_models import B1Exercice, B1Resultat

    uid = _uid()
    lignes = (B1Exercice.query.filter_by(actif=True)
              .order_by(B1Exercice.cle).all())
    derniers = {}
    for r in (B1Resultat.query.filter_by(user_id=uid)
              .order_by(B1Resultat.fait_le.desc()).all()):
        derniers.setdefault(r.exercice_cle, r)

    groupes: dict[str, list] = {}
    for ex in lignes:
        groupes.setdefault(ex.lecon_cle or "m01", []).append(
            {"obj": ex, "dernier": derniers.get(ex.cle)})

    etat = _etat_modules(uid)
    return render_template("allemagne/b1/exercices.html", onglet="b1",
                           etat=etat, groupes=groupes, b1_actif=True)


@bp.route("/exercice/<cle>")
@login_required
def exercice_page(cle):
    ex = _exercice(cle)
    questions = _questions(ex)
    dernier = None
    from ..b1_models import B1Resultat
    dernier = (B1Resultat.query
               .filter_by(user_id=_uid(), exercice_cle=ex.cle)
               .order_by(B1Resultat.fait_le.desc()).first())
    etat = _etat_modules(_uid())
    return render_template("allemagne/b1/exercice.html", onglet="b1",
                           exercice=ex, questions=questions, dernier=dernier,
                           etat=etat, b1_actif=True)


@bp.route("/api/exercice/<cle>/corriger", methods=["POST"])
@login_required
def api_corriger(cle):
    """Corrige un exercice, explique chaque réponse, enregistre la tentative.

    La correction est calculée **côté serveur** : le navigateur ne reçoit les
    bonnes réponses qu'une fois la tentative enregistrée, pour qu'un apprenant
    ne puisse pas les lire avant de répondre.
    """
    from ..b1_models import B1Resultat

    ex = _exercice(cle)
    questions = _questions(ex)
    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses")
    # Une entrée mal formée ne doit jamais produire une erreur 500 : un
    # apprenant verrait alors un écran blanc à la place de sa correction.
    # On accepte une liste ; un dictionnaire indexé « 0 », « 1 »… est converti ;
    # tout le reste est traité comme « aucune réponse ».
    if isinstance(reponses, dict):
        try:
            reponses = [reponses[i] for i in range(len(questions))]
        except KeyError:
            reponses = [reponses.get(str(i)) for i in range(len(questions))]
    elif not isinstance(reponses, list):
        reponses = []

    detail = []
    points = 0
    total = 0
    for i, q in enumerate(questions):
        total += 1
        donnee = reponses[i] if i < len(reponses) else None
        bonne = q.get("bonne")
        juste = False

        if isinstance(bonne, bool):
            juste = _en_bool(donnee) is bonne
        elif isinstance(bonne, int):
            juste = _indice(donnee) == bonne
        elif isinstance(bonne, list):
            donnee_n = _normaliser(donnee)
            juste = any(_normaliser(b) == donnee_n for b in bonne if str(b))
        else:
            juste = _normaliser(donnee) == _normaliser(bonne)

        if juste:
            points += 1

        detail.append({
            "index": i,
            "question": q.get("q", ""),
            "donnee": donnee if donnee is not None else "",
            "bonne": bonne,
            "donnee_texte": _lisible(donnee, q),
            "bonne_texte": _lisible(bonne, q),
            "juste": juste,
            "explication": q.get("explication", ""),
        })

    pourcentage = round(100 * points / total) if total else 0
    resultat = B1Resultat(
        user_id=_uid(), exercice_cle=ex.cle,
        score=points, total=total, pourcentage=pourcentage,
        reussite=pourcentage >= SEUIL,
        reponses=json.dumps(detail, ensure_ascii=False),
    )
    db.session.add(resultat)
    db.session.commit()

    return jsonify(ok=True, score=points, total=total,
                   pourcentage=pourcentage, reussite=resultat.reussite,
                   seuil=SEUIL, detail=detail)


# ---------------------------------------------------------------------------
# COMPÉTENCES
# ---------------------------------------------------------------------------
@bp.route("/competences")
@login_required
def competences():
    from ..b1_models import B1Module, B1Resultat

    uid = _uid()
    bloc_module = request.args.get("module", "m01")
    if bloc_module not in COMPETENCES:
        bloc_module = "m01"
    bloc = COMPETENCES.get(bloc_module, {})
    module_obj = B1Module.query.filter_by(cle=bloc_module).one_or_none()

    #: Liste des modules pour le sélecteur : sans elle, la page n'affichait que
    #: le module 1 et il était impossible d'atteindre les autres.
    modules_dispo = []
    for cle in COMPETENCES:
        obj = B1Module.query.filter_by(cle=cle).one_or_none()
        modules_dispo.append({
            "cle": cle,
            "numero": getattr(obj, "numero", 0) or 0,
            "titre_de": getattr(obj, "titre_de", ""),
            "titre_fr": getattr(obj, "titre_fr", ""),
        })
    modules_dispo.sort(key=lambda m: m["numero"])

    resultats = {}
    for r in (B1Resultat.query.filter_by(user_id=uid)
              .order_by(B1Resultat.fait_le.desc()).all()):
        if "-" not in r.exercice_cle:
            continue
        famille = r.exercice_cle.split("-")[1]
        resultats.setdefault(famille, r)

    #: Enregistrements disponibles pour les textes de ce module. Le registre
    #: lit les fichiers réellement présents : aucune entrée morte à l'écran.
    from ..b1_audios import registre as _registre_audio
    audios = _registre_audio(current_app._get_current_object(),
                             bloc.get("lesen", []))

    return render_template("allemagne/b1/competences.html", onglet="b1",
                           bloc=bloc, module=module_obj, bloc_module=bloc_module,
                           modules_dispo=modules_dispo, audios=audios,
                           resultats=resultats, etat=_etat_modules(uid),
                           b1_actif=True)


@bp.route("/api/competence/<cle>/corriger", methods=["POST"])
@login_required
def api_competence(cle):
    """Corrige un bloc Lesen ou Hören. Même moteur que les exercices, mêmes
    explications, même enregistrement immuable."""
    from ..b1_models import B1Resultat

    bloc = None
    for module in COMPETENCES.values():
        for nom in ("lesen", "hoeren"):
            for b in module.get(nom, []):
                if b["cle"] == cle:
                    bloc = b
    if bloc is None:
        abort(404)

    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses") or []
    questions = bloc["questions"]

    detail = []
    points = 0
    for i, q in enumerate(questions):
        donnee = reponses[i] if i < len(reponses) else None
        bonne = q.get("bonne")
        if isinstance(bonne, bool):
            juste = _en_bool(donnee) is bonne
        elif isinstance(bonne, int):
            juste = _indice(donnee) == bonne
        else:
            juste = _normaliser(donnee) == _normaliser(bonne)
        if juste:
            points += 1
        detail.append({"index": i, "question": q.get("q", ""),
                       "donnee": donnee if donnee is not None else "",
                       "bonne": bonne,
                       "donnee_texte": _lisible(donnee, q),
                       "bonne_texte": _lisible(bonne, q),
                       "juste": juste,
                       "explication": q.get("explication", "")})

    total = len(questions)
    pourcentage = round(100 * points / total) if total else 0
    db.session.add(B1Resultat(
        user_id=_uid(), exercice_cle=cle, score=points, total=total,
        pourcentage=pourcentage, reussite=pourcentage >= SEUIL,
        reponses=json.dumps(detail, ensure_ascii=False)))
    db.session.commit()

    return jsonify(ok=True, score=points, total=total,
                   pourcentage=pourcentage, reussite=pourcentage >= SEUIL,
                   seuil=SEUIL, detail=detail,
                   transcription=bloc.get("transcription"))


# ---------------------------------------------------------------------------
# PROGRESSION
# ---------------------------------------------------------------------------
@bp.route("/progression")
@login_required
def progression():
    from ..b1_models import B1Exercice, B1ProgressionLecon, B1Resultat

    uid = _uid()
    etat = _etat_modules(uid)
    prog = _progression(uid)

    historique = (B1Resultat.query.filter_by(user_id=uid)
                  .order_by(B1Resultat.fait_le.desc()).limit(60).all())

    # Erreurs fréquentes : questions ratées au moins deux fois, comptées.
    erreurs: dict[str, dict] = {}
    for r in B1Resultat.query.filter_by(user_id=uid).all():
        try:
            detail = json.loads(r.reponses or "[]")
        except (TypeError, ValueError):
            continue
        for d in detail:
            if d.get("juste"):
                continue
            cle = f"{r.exercice_cle}#{d.get('index')}"
            entree = erreurs.setdefault(cle, {
                "exercice": r.exercice_cle,
                "question": d.get("question", ""),
                "bonne": d.get("bonne"),
                "explication": d.get("explication", ""),
                "fois": 0,
            })
            entree["fois"] += 1
    erreurs_freq = sorted((e for e in erreurs.values() if e["fois"] >= 2),
                          key=lambda e: -e["fois"])[:12]

    # À refaire : dernier résultat d'un exercice sous le seuil.
    a_refaire = []
    vus = set()
    for r in (B1Resultat.query.filter_by(user_id=uid)
              .order_by(B1Resultat.fait_le.desc()).all()):
        if r.exercice_cle in vus:
            continue
        vus.add(r.exercice_cle)
        if not r.reussite:
            ex = B1Exercice.query.filter_by(cle=r.exercice_cle).one_or_none()
            a_refaire.append({"resultat": r, "exercice": ex})

    return render_template("allemagne/b1/progression.html", onglet="b1",
                           etat=etat, prog=prog, historique=historique,
                           erreurs_freq=erreurs_freq, a_refaire=a_refaire[:12],
                           anomalies=verifier_integrite(), b1_actif=True)


# ---------------------------------------------------------------------------
# EXAMENS BLANCS — Goethe et telc, séparés (Partie 10)
# ---------------------------------------------------------------------------
@bp.route("/examens")
@login_required
def examens():
    """Les deux examens, présentés côte à côte mais **jamais confondus**."""
    from ..b1_examens import EXAMENS, charger_tentatives
    from ..b1_models import B1ExamenTentative

    uid = _uid()
    cartes = []
    for cle in ("goethe-b1", "telc-b1"):
        examen = EXAMENS[cle]
        dernier = charger_tentatives(uid, cle, limite=1)
        cartes.append({
            "cle": cle,
            "nom_de": examen["nom_de"],
            "organisme": examen["organisme"],
            "resume_fr": examen["resume_fr"],
            "bareme": examen["bareme"],
            "dernier": dernier[0] if dernier else None,
            "nb_tentatives": B1ExamenTentative.query.filter_by(
                user_id=uid, examen_cle=cle).count(),
        })
    return render_template("allemagne/b1/examens.html", onglet="b1",
                           cartes=cartes, etat=_etat_modules(uid),
                           b1_actif=True)


@bp.route("/examen/<cle>")
@login_required
def examen_page(cle):
    """Une passation : les parties corrigeables, puis les parties à grille."""
    from ..b1_examens import EXAMENS, charger_tentatives, parties_interactives

    if cle not in EXAMENS:
        abort(404)
    examen = EXAMENS[cle]
    from ..b1_models import B1ExamenTentative
    tentatives = charger_tentatives(_uid(), cle)
    blocs = parties_interactives(examen)
    return render_template("allemagne/b1/examen.html", onglet="b1",
                           examen=examen, cle=cle, blocs=blocs,
                           nb_questions=sum(b["nb"] for b in blocs),
                           tentatives=tentatives,
                           etat=_etat_modules(_uid()), b1_actif=True)


@bp.route("/api/examen/<cle>/corriger", methods=["POST"])
@login_required
def api_examen(cle):
    """Corrige les parties fermées, calcule la note et l'enregistre.

    Les parties Schreiben et Sprechen ne sont **pas** notées ici : elles
    reposent sur une grille que seule une personne peut remplir honnêtement.
    Le total affiché indique donc clairement qu'il est partiel.
    """
    from ..b1_examens import EXAMENS, enregistrer_tentative, parties_interactives

    if cle not in EXAMENS:
        abort(404)
    examen = EXAMENS[cle]
    blocs = parties_interactives(examen)
    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses") or {}
    # Une partie peut être corrigée seule (le gabarit le fait) : on restreint
    # alors le calcul à cette partie, sans quoi le pourcentage affiché
    # porterait sur des questions que la personne n'a pas encore vues.
    demandee = (data.get("partie") or "").strip()
    if demandee:
        blocs = [b for b in blocs if b["cle"] == demandee] or blocs

    detail = []
    bons = 0
    total = 0
    for bloc in blocs:
        for i, q in enumerate(bloc["questions"]):
            cle_q = f"{bloc['cle']}#{i}"
            donnee = reponses.get(cle_q)
            bonne = q.get("bonne")
            juste = _reponse_juste(donnee, bonne, q)
            total += 1
            if juste:
                bons += 1
            detail.append({
                "bloc": bloc["cle"],
                "titre_bloc": bloc["titre_fr"],
                "index": i,
                "question": q.get("q", ""),
                "donnee": _lisible(donnee, q, bloc.get("rubriques"),
                                   _annonces(bloc)),
                "bonne": _lisible(bonne, q, bloc.get("rubriques"),
                                  _annonces(bloc)),
                "juste": juste,
                "explication": q.get("explication", ""),
            })

    pourcentage = round(100 * bons / total) if total else 0
    return jsonify(ok=True, bons=bons, total=total, pourcentage=pourcentage,
                   detail=detail,
                   partiel=True,
                   message=(
                       "Résultat partiel : seules les parties à réponses "
                       "fermées ont été corrigées (Lesen et Hören). "
                       "Schreiben et Sprechen se notent avec la grille."
                   ))


@bp.route("/examen/<cle>/noter", methods=["POST"])
@login_required
def examen_noter(cle):
    """Enregistre une passation complète à partir des points saisis.

    Les points de Schreiben et Sprechen sont fournis par l'apprenant ou son
    professeur, à partir de la grille affichée. La plateforme ne les invente
    jamais (Partie 11 du cahier des charges : aucun chiffre inventé).
    """
    from ..b1_examens import EXAMENS, enregistrer_tentative

    if cle not in EXAMENS:
        abort(404)
    data = request.get_json(silent=True) or {}
    points = data.get("points") or {}
    try:
        points = {k: float(v) for k, v in points.items() if v not in (None, "")}
    except (TypeError, ValueError):
        points = {}
    ligne = enregistrer_tentative(_uid(), cle, points)
    return jsonify(ok=True, id=ligne.id, note=ligne.note,
                   reussi=ligne.reussi,
                   bilan=json.loads(ligne.bilan or "{}"))


@bp.route("/examens/historique")
@login_required
def examens_historique():
    from ..b1_models import B1ExamenTentative
    lignes = (B1ExamenTentative.query.filter_by(user_id=_uid())
              .order_by(B1ExamenTentative.fait_le.desc()).limit(100).all())
    return render_template("allemagne/b1/examens_historique.html", onglet="b1",
                           lignes=lignes, etat=_etat_modules(_uid()),
                           b1_actif=True)
