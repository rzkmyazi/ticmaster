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

from flask import Blueprint, abort, g, jsonify, render_template, request

from ..b1_chargement import verifier_integrite
from ..b1_contenu.competences01 import COMPETENCES
from ..extensions import db
from ..models import utcnow
from ..security.core import login_required

bp = Blueprint("b1", __name__, url_prefix="/allemagne/b1")

#: Seuil par défaut pour valider une leçon (Partie 11).
SEUIL = 70
#: Nombre de modules prévus au programme — affiché tel quel, sans arrondi.
MODULES_PREVUS = 12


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

    par_module = []
    for m in modules:
        lecons = (B1Lecon.query.filter_by(module_id=m.id, actif=True)
                  .order_by(B1Lecon.ordre).all())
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


def _lisible(valeur, question: dict):
    """Rend une réponse lisible pour l'apprenant.

    Pour un QCM, `0` ou `1` ne disent rien : on renvoie le texte de l'option
    choisie. Pour un vrai/faux, on écrit « Vrai » ou « Faux ». Une réponse
    libre est rendue telle quelle.
    """
    if valeur is None or valeur == "":
        return ""
    if isinstance(valeur, bool):
        return "Vrai" if valeur else "Faux"
    choix = question.get("choix") or []
    if isinstance(valeur, int) and choix and 0 <= valeur < len(choix):
        return choix[valeur]
    if isinstance(valeur, str) and valeur.isdigit() and choix:
        i = int(valeur)
        if 0 <= i < len(choix):
            return choix[i]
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
    reponses = data.get("reponses") or []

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
    bloc = COMPETENCES.get(bloc_module, {})
    module_obj = B1Module.query.filter_by(cle=bloc_module).one_or_none()

    resultats = {}
    for r in (B1Resultat.query.filter_by(user_id=uid)
              .order_by(B1Resultat.fait_le.desc()).all()):
        if "-" not in r.exercice_cle:
            continue
        famille = r.exercice_cle.split("-")[1]
        resultats.setdefault(famille, r)

    return render_template("allemagne/b1/competences.html", onglet="b1",
                           bloc=bloc, module=module_obj, bloc_module=bloc_module,
                           resultats=resultats, etat=_etat_modules(uid),
                           b1_actif=True)


@bp.route("/api/competence/<cle>/corriger", methods=["POST"])
@login_required
def api_competence(cle):
    """Corrige un bloc Lesen ou Hören. Même moteur que les exercices, mêmes
    explications, même enregistrement immuable."""
    from ..b1_models import B1Resultat

    bloc = None
    for nom in ("lesen", "hoeren"):
        for b in COMPETENCES.get("m01", {}).get(nom, []):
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
