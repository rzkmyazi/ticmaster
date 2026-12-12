# -*- coding: utf-8 -*-
"""Parcours d'allemand A1 — pages et API.

Adresse : **Aller en Allemagne → Cours → Parcours A1**
(`/allemagne/a1`).

Deux espaces, strictement séparés, comme le demande le cahier des charges :

* **LEÇON** (`/allemagne/a1/lecons`) — la théorie, en français, avec le
  vocabulaire allemand, les tableaux, les erreurs fréquentes et les dialogues.
  Aucun exercice n'y figure, et le gabarit ne sait pas en afficher ;
* **EXERCICE** (`/allemagne/a1/exercices`) — les activités, la correction
  expliquée, l'historique des tentatives.

La correction est calculée **côté serveur** : les bonnes réponses n'arrivent
dans le navigateur qu'une fois la tentative enregistrée. On ne peut pas les
lire avant d'avoir répondu.

Chaque personne ne voit que sa propre progression : toutes les requêtes sont
filtrées par `user_id`.
"""
from __future__ import annotations

import json

from flask import (Blueprint, abort, flash, g, jsonify, redirect,
                   render_template, request, url_for)

from ..extensions import db
from ..security.core import login_required

bp = Blueprint("a1", __name__, url_prefix="/allemagne/a1")


@bp.app_template_filter("de_gras")
def de_gras(texte) -> str:
    """Rend la notation légère des leçons : gras, italique, tableaux, listes.

    Le filtre de même nom du programme B1 ne sait rendre que le gras et
    l'italique : les tableaux du parcours A1 s'y affichaient avec leurs barres
    verticales. Ici, tout passe par ``a1_markdown.rendre``, qui échappe le
    contenu avant de le transformer.
    """
    from ..a1_markdown import rendre

    return rendre(texte)

#: Seuil de réussite d'un exercice (%).
SEUIL = 70

#: Ordre des trois paliers, du plus simple au plus exigeant — jamais du A2.
PALIERS = ("decouverte", "entrainement", "consolidation")


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------
def _uid() -> int:
    return int(g.user.id)


@bp.context_processor
def _contexte_commun():
    """Donne à tous les gabarits A1 l'état chiffré du parcours.

    Le socle de l'espace Allemagne (`allemagne/_base.html`) affiche en haut de
    page le compteur de leçons ; les pages A1 doivent donc lui fournir `etat`.
    Un processeur de contexte évite de le répéter à chaque `render_template`.

    Il ne s'exécute qu'au moment de rendre une page : les routes d'API, qui ne
    rendent aucun gabarit, ne paient aucune requête supplémentaire. Et quand
    une vue passe déjà son propre `etat`, le sien l'emporte.
    """
    if not getattr(g, "user", None):
        return {}
    return {"etat": _etat(_uid())}


def _modules():
    from ..a1_models import A1Module
    return (A1Module.query.filter_by(actif=True)
            .order_by(A1Module.numero).all())


def _lecon(cle: str):
    from ..a1_models import A1Lecon
    lecon = A1Lecon.query.filter_by(cle=cle, actif=True).first()
    if lecon is None:
        abort(404)
    return lecon


def _exercice(cle: str):
    from ..a1_models import A1Exercice
    ex = A1Exercice.query.filter_by(cle=cle, actif=True).first()
    if ex is None:
        abort(404)
    return ex


def _corps(lecon) -> dict:
    try:
        return json.loads(lecon.corps or "{}")
    except (ValueError, TypeError):
        return {}


def _questions(ex) -> list:
    try:
        questions = json.loads(ex.donnees or "[]")
        return questions if isinstance(questions, list) else []
    except (ValueError, TypeError):
        return []


def _progression(user_id: int) -> dict[str, object]:
    from ..a1_models import A1ProgressionLecon
    return {p.lecon_cle: p for p in
            A1ProgressionLecon.query.filter_by(user_id=user_id).all()}


def _meilleur_par_exercice(user_id: int) -> dict[str, int]:
    """Meilleur pourcentage obtenu, par exercice — une requête, pas N."""
    from sqlalchemy import func
    from ..a1_models import A1Resultat
    lignes = (db.session.query(A1Resultat.exercice_cle, func.max(A1Resultat.pourcentage))
              .filter(A1Resultat.user_id == user_id)
              .group_by(A1Resultat.exercice_cle).all())
    return {cle: int(pct or 0) for cle, pct in lignes}


def _etat(user_id: int) -> dict:
    """État chiffré du parcours pour UNE personne.

    Une seule requête pour les leçons, une pour les résultats : la page ne doit
    pas coûter un aller-retour par module (leçon apprise sur le B1).
    """
    from ..a1_models import A1Exercice, A1Lecon

    prog = _progression(user_id)
    meilleurs = _meilleur_par_exercice(user_id)
    modules = _modules()

    lecons_actives = A1Lecon.query.filter_by(actif=True).order_by(
        A1Lecon.module_id, A1Lecon.ordre).all()
    exos_actifs = A1Exercice.query.filter_by(actif=True).all()

    par_module_lecons: dict[int, list] = {}
    for lecon in lecons_actives:
        par_module_lecons.setdefault(lecon.module_id, []).append(lecon)
    par_module_exos: dict[str, list] = {}
    for ex in exos_actifs:
        par_module_exos.setdefault(ex.module_cle, []).append(ex)

    cartes = []
    total_lecons = total_faites = total_exos = total_reussis = 0
    for module in modules:
        lecons = par_module_lecons.get(module.id, [])
        exos = par_module_exos.get(module.cle, [])
        faites = sum(1 for l in lecons if getattr(prog.get(l.cle), "terminee", False))
        reussis = sum(1 for e in exos if meilleurs.get(e.cle, 0) >= SEUIL)
        total_lecons += len(lecons)
        total_faites += faites
        total_exos += len(exos)
        total_reussis += reussis
        part = round(100 * faites / len(lecons)) if lecons else 0
        statut = "termine" if lecons and faites == len(lecons) else (
            "encours" if faites else "vierge")
        cartes.append({
            "cle": module.cle, "numero": module.numero, "genre": module.genre,
            "titre_de": module.titre_de, "titre_fr": module.titre_fr,
            "resume_fr": module.resume_fr, "couvre": module.couvre,
            "grammaire": module.grammaire.split("\n") if module.grammaire else [],
            "objectifs": module.objectifs.split("\n") if module.objectifs else [],
            "nb_lecons": len(lecons), "faites": faites, "part": part,
            "nb_exercices": len(exos), "reussis": reussis, "statut": statut,
            "disponible": bool(lecons),
        })

    return {
        "modules": cartes,
        "total_lecons": total_lecons,
        "faites": total_faites,
        "total_exercices": total_exos,
        "reussis": total_reussis,
        "part_globale": round(100 * total_faites / total_lecons) if total_lecons else 0,
        "part_exercices": round(100 * total_reussis / total_exos) if total_exos else 0,
    }


def _normaliser(valeur) -> str:
    """Comparaison des réponses libres : casse, espaces, ponctuation finale."""
    if valeur is None:
        return ""
    texte = str(valeur).strip().lower()
    texte = texte.replace("’", "'").replace("`", "'")
    while texte and texte[-1] in " .,;:!?":
        texte = texte[:-1].strip()
    return " ".join(texte.split())


def _indice(valeur) -> int | None:
    try:
        return int(valeur)
    except (TypeError, ValueError):
        return None


def _en_bool(valeur) -> bool | None:
    if isinstance(valeur, bool):
        return valeur
    if isinstance(valeur, str):
        v = valeur.strip().lower()
        if v in ("true", "vrai", "1", "oui", "ja"):
            return True
        if v in ("false", "faux", "0", "non", "nein"):
            return False
    if isinstance(valeur, int) and valeur in (0, 1):
        return bool(valeur)
    return None


def _lisible(donnee, question) -> str:
    """Rend une réponse compréhensible : indice transformé en texte."""
    if donnee is None or donnee == "":
        return "—"
    if isinstance(donnee, bool):
        return "Vrai" if donnee else "Faux"
    choix = question.get("choix") or []
    if isinstance(donnee, int) and 0 <= donnee < len(choix):
        return str(choix[donnee])
    indice = _indice(donnee)
    if indice is not None and choix and 0 <= indice < len(choix):
        return str(choix[indice])
    if isinstance(donnee, list):
        return ", ".join(str(x) for x in donnee)
    return str(donnee)


# ---------------------------------------------------------------------------
# Vue d'ensemble
# ---------------------------------------------------------------------------
@bp.route("/")
@login_required
def accueil():
    """Parcours A1 : les 12 chapitres, puis les 4 plateformes de révision."""
    etat = _etat(_uid())
    chapitres = [m for m in etat["modules"] if m["genre"] == "chapitre"]
    revisions = [m for m in etat["modules"] if m["genre"] == "revision"]
    return render_template("allemagne/a1/accueil.html", etat=etat,
                           chapitres=chapitres, revisions=revisions,
                           onglet="cours")


@bp.route("/chapitre/<cle>")
@login_required
def chapitre(cle: str):
    """Un chapitre : ses leçons (espace LEÇON) et ses exercices (espace EXERCICE)."""
    from ..a1_models import A1Exercice, A1Module

    module = A1Module.query.filter_by(cle=cle, actif=True).first()
    if module is None:
        abort(404)
    prog = _progression(_uid())
    meilleurs = _meilleur_par_exercice(_uid())

    lecons = [{"lecon": l, "progression": prog.get(l.cle),
               "corps": _corps(l)} for l in module.lecons if l.actif]
    exercices = (A1Exercice.query.filter_by(module_cle=cle, actif=True)
                 .order_by(A1Exercice.lecon_cle, A1Exercice.cle).all())
    for ex in exercices:
        ex.meilleur = meilleurs.get(ex.cle, 0)
        ex.fait = ex.meilleur >= SEUIL
    return render_template("allemagne/a1/chapitre.html", module=module,
                           lecons=lecons, exercices=exercices, seuil=SEUIL,
                           onglet="cours")


# ---------------------------------------------------------------------------
# ESPACE A — LEÇON
# ---------------------------------------------------------------------------
@bp.route("/lecons")
@login_required
def lecons():
    """Toutes les leçons, chapitre par chapitre — aucun exercice ici."""
    from ..a1_models import A1Lecon

    prog = _progression(_uid())
    modules = []
    for module in _modules():
        items = [l for l in module.lecons if l.actif]
        if not items:
            continue
        modules.append({
            "module": module,
            "lecons": [{"lecon": l, "progression": prog.get(l.cle)} for l in items],
            "faites": sum(1 for l in items
                          if getattr(prog.get(l.cle), "terminee", False)),
        })
    return render_template("allemagne/a1/lecons.html", modules=modules,
                           onglet="cours")


@bp.route("/lecon/<cle>")
@login_required
def lecon(cle: str):
    """Une leçon complète : explications, vocabulaire, grammaire, dialogues."""
    lecon = _lecon(cle)
    corps = _corps(lecon)
    prog = _progression(_uid()).get(cle)

    # Voisines, pour avancer sans revenir à la liste.
    from ..a1_models import A1Lecon
    toutes = (A1Lecon.query.filter_by(actif=True)
              .order_by(A1Lecon.module_id, A1Lecon.ordre).all())
    cles = [l.cle for l in toutes]
    i = cles.index(cle) if cle in cles else -1
    precedente = toutes[i - 1] if i > 0 else None
    suivante = toutes[i + 1] if 0 <= i < len(toutes) - 1 else None

    # Les exercices de CETTE leçon sont proposés à part, jamais dans le corps.
    from ..a1_models import A1Exercice
    exercices = (A1Exercice.query.filter_by(lecon_cle=cle, actif=True)
                 .order_by(A1Exercice.cle).all())
    meilleurs = _meilleur_par_exercice(_uid())
    for ex in exercices:
        ex.meilleur = meilleurs.get(ex.cle, 0)

    return render_template("allemagne/a1/lecon.html", lecon=lecon, corps=corps,
                           module=lecon.module, progression=prog,
                           precedente=precedente, suivante=suivante,
                           exercices=exercices, seuil=SEUIL, onglet="cours")


@bp.route("/api/lecon/<cle>/terminer", methods=["POST"])
@login_required
def api_terminer_lecon(cle: str):
    """Marque une leçon comme lue. La complétion reste conditionnée aux exercices."""
    from ..a1_models import A1ProgressionLecon

    lecon = _lecon(cle)
    ligne = A1ProgressionLecon.query.filter_by(
        user_id=_uid(), lecon_cle=lecon.cle).first()
    if ligne is None:
        ligne = A1ProgressionLecon(user_id=_uid(), lecon_cle=lecon.cle)
        db.session.add(ligne)
    ligne.lue = True
    _recalculer_completion(ligne)
    db.session.commit()
    return jsonify(ok=True, terminee=bool(ligne.terminee), score=ligne.score)


def _recalculer_completion(ligne) -> None:
    """Une leçon est terminée si elle est lue ET si un exercice est réussi."""
    from ..a1_models import A1Resultat
    meilleur = (db.session.query(db.func.max(A1Resultat.pourcentage))
                .filter(A1Resultat.user_id == ligne.user_id,
                        A1Resultat.exercice_cle.like(f"{ligne.lecon_cle}-ex%"))
                .scalar()) or 0
    ligne.score = int(meilleur)
    if ligne.lue and ligne.score >= ligne.seuil and not ligne.terminee:
        from ..models import utcnow
        ligne.terminee = True
        ligne.termine_le = utcnow()
    elif ligne.score < ligne.seuil:
        ligne.terminee = False


# ---------------------------------------------------------------------------
# ESPACE B — EXERCICE
# ---------------------------------------------------------------------------
@bp.route("/exercices")
@login_required
def exercices():
    """Tous les exercices, groupés par chapitre — aucune théorie longue ici."""
    from ..a1_models import A1Exercice

    meilleurs = _meilleur_par_exercice(_uid())
    modules = []
    for module in _modules():
        items = (A1Exercice.query.filter_by(module_cle=module.cle, actif=True)
                 .order_by(A1Exercice.lecon_cle, A1Exercice.cle).all())
        if not items:
            continue
        for ex in items:
            ex.meilleur = meilleurs.get(ex.cle, 0)
            ex.fait = ex.meilleur >= SEUIL
        reussis = sum(1 for ex in items if ex.fait)
        modules.append({"module": module, "exercices": items,
                        "reussis": reussis, "total": len(items)})
    return render_template("allemagne/a1/exercices.html", modules=modules,
                           seuil=SEUIL, onglet="cours")


@bp.route("/exercice/<cle>")
@login_required
def exercice(cle: str):
    """Un exercice à faire. Les réponses ne sont pas transmises au navigateur."""
    ex = _exercice(cle)
    questions = []
    for i, q in enumerate(_questions(ex)):
        # On n'envoie QUE ce qui se voit : jamais la bonne réponse.
        questions.append({cle: q[cle] for cle in
                          ("q", "choix", "aide", "type", "avant", "apres")
                          if cle in q})
        questions[-1]["index"] = i
    from ..a1_models import A1Resultat
    historique = (A1Resultat.query.filter_by(user_id=_uid(), exercice_cle=cle)
                  .order_by(A1Resultat.fait_le.desc()).limit(10).all())
    # L'appariement n'a pas de « bonne réponse » unique à afficher : la
    # question reçoit la liste des éléments à relier, en champ libre.
    if ex.type == "appariement":
        for q in questions:
            q["choix"] = None
            q["association"] = True
    return render_template("allemagne/a1/exercice.html", exercice=ex,
                           questions=questions, historique=historique,
                           seuil=SEUIL, onglet="cours")


@bp.route("/api/exercice/<cle>/corriger", methods=["POST"])
@login_required
def api_corriger(cle: str):
    """Corrige, explique chaque réponse et enregistre la tentative.

    La correction est calculée **côté serveur** : le navigateur ne reçoit les
    réponses qu'une fois la tentative enregistrée.
    """
    from ..a1_models import A1ProgressionLecon, A1Resultat

    ex = _exercice(cle)
    questions = _questions(ex)
    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses")
    if isinstance(reponses, dict):
        reponses = [reponses.get(str(i), reponses.get(i)) for i in range(len(questions))]
    elif not isinstance(reponses, list):
        reponses = []

    detail = []
    points = 0
    for i, q in enumerate(questions):
        donnee = reponses[i] if i < len(reponses) else None
        bonne = q.get("bonne")
        juste = False
        if isinstance(bonne, bool):
            juste = _en_bool(donnee) is bonne
        elif isinstance(bonne, list):
            # Appariement : la réponse porte souvent plusieurs traductions
            # acceptables. Une saisie unique (« l'armoire ») est comparée à
            # chacune d'elles ; une liste est acceptée si un élément concorde.
            saisies = donnee if isinstance(donnee, list) else [donnee]
            donnees_n = {_normaliser(x) for x in saisies} - {""}
            justes_n = {_normaliser(b) for b in bonne if str(b)} - {""}
            juste = bool(donnees_n & justes_n)
        elif isinstance(bonne, int):
            juste = _indice(donnee) == bonne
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

    total = len(questions)
    pourcentage = round(100 * points / total) if total else 0
    db.session.add(A1Resultat(
        user_id=_uid(), exercice_cle=ex.cle, score=points, total=total,
        pourcentage=pourcentage, reussite=pourcentage >= SEUIL,
        reponses=json.dumps(detail, ensure_ascii=False)))

    # La progression de la leçon tient compte de ce nouveau résultat.
    if ex.lecon_cle:
        ligne = A1ProgressionLecon.query.filter_by(
            user_id=_uid(), lecon_cle=ex.lecon_cle).first()
        if ligne is None:
            ligne = A1ProgressionLecon(user_id=_uid(), lecon_cle=ex.lecon_cle,
                                       seuil=SEUIL)
            db.session.add(ligne)
        ligne.score = max(ligne.score or 0, pourcentage)
        if ligne.lue and ligne.score >= ligne.seuil:
            from ..models import utcnow
            ligne.terminee = True
            ligne.termine_le = ligne.termine_le or utcnow()

    db.session.commit()
    return jsonify(ok=True, score=points, total=total, pourcentage=pourcentage,
                   reussite=pourcentage >= SEUIL, seuil=SEUIL, detail=detail)


# ---------------------------------------------------------------------------
# Progression, favoris, révision
# ---------------------------------------------------------------------------
@bp.route("/progression")
@login_required
def progression():
    from ..a1_models import A1Resultat

    etat = _etat(_uid())
    historique = (A1Resultat.query.filter_by(user_id=_uid())
                  .order_by(A1Resultat.fait_le.desc()).limit(30).all())
    return render_template("allemagne/a1/progression.html", etat=etat,
                           historique=historique, seuil=SEUIL, onglet="cours")


@bp.route("/api/favori", methods=["POST"])
@login_required
def api_favori():
    """Range un mot dans les favoris de la personne connectée."""
    from ..a1_models import A1Favori

    data = request.get_json(silent=True) or {}
    mot = (data.get("mot") or "").strip()[:160]
    if not mot:
        return jsonify(ok=False, erreur="mot vide"), 400
    existant = A1Favori.query.filter_by(user_id=_uid(), mot_de=mot).first()
    if existant:
        db.session.delete(existant)
        db.session.commit()
        return jsonify(ok=True, favori=False)
    db.session.add(A1Favori(user_id=_uid(), mot_de=mot,
                            mot_fr=(data.get("traduction") or "")[:240],
                            exemple=(data.get("exemple") or "")[:1000],
                            lecon_cle=(data.get("lecon") or "")[:24]))
    db.session.commit()
    return jsonify(ok=True, favori=True)


@bp.route("/favoris")
@login_required
def favoris():
    from ..a1_models import A1Favori
    mots = (A1Favori.query.filter_by(user_id=_uid())
            .order_by(A1Favori.cree_le.desc()).all())
    return render_template("allemagne/a1/favoris.html", mots=mots, onglet="cours")
