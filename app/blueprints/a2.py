# -*- coding: utf-8 -*-
"""Parcours d'allemand A2.1 — pages et API.

Adresse : **Aller en Allemagne → Cours → Niveau A2** (`/allemagne/a2`).

Deux espaces, strictement séparés, comme le demande le cahier des charges :

* **LEÇON** (`/allemagne/a2/lecons`) — la théorie, en français, avec le
  vocabulaire allemand, les tableaux, les erreurs fréquentes et les dialogues.
  Aucun exercice n'y figure, et le gabarit ne sait pas en afficher ;
* **EXERCICE** (`/allemagne/a2/exercices`) — les activités, la correction
  expliquée, l'historique des tentatives.

**Accès réservé aux élèves A2.** Une garde ``before_request`` refuse toute
requête — page ou API — dès que le compte n'a pas le niveau A2 : un élève A1
ou B1 ne peut pas ouvrir une leçon A2 en tapant l'URL ni en appelant l'API.
Les administrateurs et super-administrateurs conservent leurs droits.

La correction est calculée **côté serveur** : les bonnes réponses n'arrivent
dans le navigateur qu'une fois la tentative enregistrée. On ne peut pas les
lire avant d'avoir répondu.
"""
from __future__ import annotations

import json

from flask import (Blueprint, abort, flash, g, jsonify, redirect,
                   render_template, request, url_for)

from ..extensions import db
from ..security.core import login_required

bp = Blueprint("a2", __name__, url_prefix="/allemagne/a2")

#: Seuil de réussite d'un exercice et d'une évaluation (%).
SEUIL = 70

#: Les trois paliers, du plus simple au plus exigeant — jamais du B1.
PALIERS = ("decouverte", "entrainement", "consolidation")

#: Les seize formats, dans l'ordre de l'espace EXERCICE.
FORMATS = (
    "vocab-de-fr", "vocab-fr-de", "articles-pluriels", "conjugaison",
    "grammaire", "completion", "ordre", "traduction-de-fr", "traduction-fr-de",
    "comprehension-ecrite", "comprehension-orale", "dialogue-complet",
    "expression-ecrite", "expression-orale", "mise-en-situation",
    "mini-evaluation",
)

#: Compétences évaluées.
COMPETENCES = ("HOREN", "LESEN", "SCHREIBEN", "SPRECHEN")


# ---------------------------------------------------------------------------
# Garde d'accès — la décision vient du serveur
# ---------------------------------------------------------------------------
@bp.before_request
def _garde_a2():
    """Refuse tout le parcours aux comptes qui n'ont pas le niveau A2."""
    from ..a2_acces import autorise_lecon, autorise_niveau, reponse_refus

    utilisateur = getattr(g, "user", None)
    if autorise_niveau(utilisateur):
        return None
    # Un accès de chapitre offert par la Super Admin ouvre au moins cette page.
    args = request.view_args or {}
    cle = args.get("cle", "")
    if cle and (autorise_lecon(utilisateur, cle)
                or autorise_lecon(utilisateur, str(cle).rsplit("-ex", 1)[0])):
        return None
    return reponse_refus("Parcours A2.1")


@bp.app_template_filter("de_gras")
def de_gras(texte) -> str:
    """Rend la notation légère des leçons (gras, italique, tableaux, listes)."""
    from ..a1_markdown import rendre

    return rendre(texte)


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------
def _uid() -> int:
    return int(g.user.id)


@bp.context_processor
def _contexte_commun():
    """Donne à tous les gabarits A2 l'état chiffré du parcours."""
    if not getattr(g, "user", None):
        return {}
    return {"etat": _etat(_uid())}


def _modules():
    from ..a2_models import A2Module
    return (A2Module.query.filter_by(actif=True)
            .order_by(A2Module.genre, A2Module.numero).all())


def _unites():
    from ..a2_models import A2Module
    return (A2Module.query.filter_by(actif=True, genre="unite")
            .order_by(A2Module.numero).all())


def _stations():
    from ..a2_models import A2Module
    return (A2Module.query.filter_by(actif=True, genre="station")
            .order_by(A2Module.numero).all())


def _phonetique():
    from ..a2_models import A2Module
    return (A2Module.query.filter_by(actif=True, genre="phonetique")
            .order_by(A2Module.numero).first())


def _lecon(cle: str):
    from ..a2_models import A2Lecon
    lecon = A2Lecon.query.filter_by(cle=cle, actif=True).first()
    if lecon is None:
        abort(404)
    return lecon


def _exercice(cle: str):
    from ..a2_models import A2Exercice
    ex = A2Exercice.query.filter_by(cle=cle, actif=True).first()
    if ex is None:
        abort(404)
    return ex


def _evaluation(cle: str):
    from ..a2_models import A2Evaluation
    ev = A2Evaluation.query.filter_by(cle=cle, actif=True).first()
    if ev is None:
        abort(404)
    return ev


def _corps(lecon) -> dict:
    try:
        return json.loads(lecon.corps or "{}")
    except (ValueError, TypeError):
        return {}


def _questions(ex) -> list:
    try:
        questions = json.loads(ex.questions or "[]")
        return questions if isinstance(questions, list) else []
    except (ValueError, TypeError):
        return []


def _parties(ev) -> list:
    try:
        parties = json.loads(ev.donnees or "[]")
        return parties if isinstance(parties, list) else []
    except (ValueError, TypeError):
        return []


def _progression(user_id: int) -> dict[str, object]:
    from ..a2_models import A2ProgressionLecon
    return {p.lecon_cle: p for p in
            A2ProgressionLecon.query.filter_by(user_id=user_id).all()}


def _meilleur_par_exercice(user_id: int) -> dict[str, int]:
    from sqlalchemy import func
    from ..a2_models import A2Resultat
    lignes = (db.session.query(A2Resultat.exercice_cle, func.max(A2Resultat.pourcentage))
              .filter(A2Resultat.user_id == user_id)
              .group_by(A2Resultat.exercice_cle).all())
    return {cle: int(pct or 0) for cle, pct in lignes}


def _etat(user_id: int) -> dict:
    from ..a2_models import A2Exercice, A2Lecon, A2Module

    prog = _progression(user_id)
    meilleurs = _meilleur_par_exercice(user_id)
    unites = _unites()
    stations = _stations()

    par_unite_lecons: dict[str, list] = {}
    for lecon in A2Lecon.query.filter_by(actif=True).all():
        module = db.session.get(A2Module, lecon.module_id)
        if module is None:
            continue
        par_unite_lecons.setdefault(module.cle, []).append(lecon)
    par_module_exos: dict[str, list] = {}
    for ex in A2Exercice.query.filter_by(actif=True).all():
        par_module_exos.setdefault(ex.module_cle, []).append(ex)

    def cartes(modules):
        sortie = []
        for m in modules:
            lecons = par_unite_lecons.get(m.cle, [])
            exos = par_module_exos.get(m.cle, [])
            faites = sum(1 for l in lecons
                         if getattr(prog.get(l.cle), "terminee", False))
            reussis = sum(1 for e in exos if meilleurs.get(e.cle, 0) >= SEUIL)
            part = round(100 * faites / len(lecons)) if lecons else 0
            sortie.append({
                "cle": m.cle, "numero": m.numero, "genre": m.genre,
                "titre_de": m.titre_de, "titre_fr": m.titre_fr,
                "resume_fr": m.resume_fr, "couvre": m.couvre,
                "grammaire": m.grammaire.split("\n") if m.grammaire else [],
                "objectifs": m.objectifs.split("\n") if m.objectifs else [],
                "nb_lecons": len(lecons), "faites": faites, "part": part,
                "nb_exercices": len(exos), "reussis": reussis,
                "statut": "termine" if lecons and faites == len(lecons)
                          else ("encours" if faites else "vierge"),
            })
        return sortie

    cartes_unites = cartes(unites)
    total_lecons = sum(c["nb_lecons"] for c in cartes_unites)
    faites = sum(c["faites"] for c in cartes_unites)
    total_exos = sum(c["nb_exercices"] for c in cartes_unites)
    reussis = sum(c["reussis"] for c in cartes_unites)
    return {
        "unites": cartes_unites,
        "stations": cartes(stations),
        "total_lecons": total_lecons,
        "faites": faites,
        "total_exercices": total_exos,
        "reussis": reussis,
        "part_globale": round(100 * faites / total_lecons) if total_lecons else 0,
        "part_exercices": round(100 * reussis / total_exos) if total_exos else 0,
    }


def _normaliser(valeur) -> str:
    if valeur is None:
        return ""
    texte = str(valeur).strip().lower()
    texte = texte.replace("’", "'").replace("`", "'")
    while texte and texte[-1] in " .,;:!?…":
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


def _bonne_texte(question: dict) -> str:
    """La bonne réponse affichée à l'élève, selon le type de question.

    Les questions à choix renvoient le libellé du choix ; les appariements
    renvoient la colonne attendue ; les dictées et les réponses libres
    renvoient les formes acceptées, séparées par « · ».
    """
    bonne = question.get("bonne")
    if question.get("type") == "appariement":
        couples = question.get("couples") or []
        attendus = [c[1] for c in couples
                    if isinstance(c, (list, tuple)) and len(c) == 2]
        return " · ".join(str(x) for x in attendus) or "—"
    reponses = question.get("reponses") or []
    if reponses:
        return " · ".join(str(r) for r in reponses)
    return _lisible(bonne, question)


def _corriger_question(question: dict, donnee):
    """Corrige UNE question ; renvoie ``(juste, pourcentage_partiel, note)``.

    Les questions de production (oral, écrit, situation) n'ont pas de bonne
    réponse unique : on compte les mots-clés présents dans la production. Le
    pourcentage est **indicatif** et l'interface le dit clairement.
    """
    type_ = question.get("type")
    bonne = question.get("bonne")
    if type_ in ("qcm", "choix"):
        indice = _indice(donnee)
        return (indice is not None and indice == _indice(bonne)), 100.0, None
    if type_ in ("vrai_faux", "bool"):
        valeur = _en_bool(donnee)
        return (valeur is not None and valeur == bool(bonne)), 100.0, None
    if type_ == "appariement":
        # L'interface montre la colonne de gauche et demande la traduction :
        # la bonne réponse est donc la colonne de **droite**. On accepte les
        # termes dans n'importe quel ordre, séparés par des virgules.
        couples = question.get("couples") or []
        attendus = []
        for couple in couples:
            if isinstance(couple, (list, tuple)) and len(couple) == 2:
                n = _normaliser(couple[1])
                if n:
                    attendus.append(n)
        if not attendus:
            return False, 0.0, None
        saisie = _normaliser(donnee)
        trouves = sum(1 for n in attendus if n and n in saisie)
        pct = round(100 * trouves / len(attendus))
        return trouves == len(attendus), float(pct), pct
    if type_ in ("production", "redaction", "oral", "situation", "dictee"):
        if type_ == "dictee":
            reponses = question.get("reponses") or [bonne]
            return _normaliser(donnee) in {_normaliser(r) for r in reponses}, 100.0, None
        mots_cles = question.get("mots_cles") or []
        if not mots_cles:
            return False, 0.0, None
        texte = _normaliser(donnee)
        poids_total = 0.0
        poids_trouve = 0.0
        for mot, poids in mots_cles:
            poids = float(poids or 1)
            poids_total += poids
            if _normaliser(mot) and _normaliser(mot) in texte:
                poids_trouve += poids
        pct = round(100 * poids_trouve / poids_total) if poids_total else 0
        return pct >= SEUIL, float(pct), pct
    # Types à réponse libre : complete, ordre, traduction, texte…
    reponses = question.get("reponses") or ([bonne] if bonne is not None else [])
    attendues = {_normaliser(r) for r in reponses} - {""}
    return _normaliser(donnee) in attendues, 100.0, None


def _corriger_questions(questions: list, reponses: list) -> dict:
    detail = []
    points = 0.0
    for i, q in enumerate(questions):
        donnee = reponses[i] if i < len(reponses) else None
        juste, pct, note = _corriger_question(q, donnee)
        type_q = q.get("type")
        if juste:
            points += 1
        detail.append({
            "index": i,
            "question": q.get("q", ""),
            "donnee": donnee if donnee is not None else "",
            "bonne": q.get("bonne"),
            "donnee_texte": _lisible(donnee, q),
            "bonne_texte": _bonne_texte(q),
            # Le modèle d'expression libre n'est révélé qu'ici, après l'envoi.
            "modele": q.get("modele", "") if type_q in ("production", "redaction",
                                                        "oral", "situation") else "",
            "indicatif": type_q in ("production", "redaction", "oral", "situation"),
            "juste": juste,
            "pourcentage": note,
            "explication": q.get("explication", ""),
        })
    total = len(questions)
    pourcentage = round(100 * points / total) if total else 0
    return {"detail": detail, "score": round(points), "total": total,
            "pourcentage": pourcentage, "reussite": pourcentage >= SEUIL}


# ---------------------------------------------------------------------------
# Vue d'ensemble
# ---------------------------------------------------------------------------
@bp.route("/")
@login_required
def accueil():
    """Parcours A2.1 : les 14 unités, les 4 stations, l'écoute et le bilan."""
    etat = _etat(_uid())
    phon = _phonetique()
    return render_template("allemagne/a2/accueil.html", etat=etat,
                           phonetique=phon, onglet="cours")


@bp.route("/unite/<cle>")
@login_required
def unite(cle: str):
    """Une unité : ses leçons (LEÇON) et ses exercices (EXERCICE)."""
    from ..a2_models import A2Exercice, A2Evaluation, A2Module

    module = A2Module.query.filter_by(cle=cle, actif=True).first()
    if module is None:
        abort(404)
    prog = _progression(_uid())
    meilleurs = _meilleur_par_exercice(_uid())
    lecons = [{"lecon": l, "progression": prog.get(l.cle), "corps": _corps(l)}
              for l in module.lecons if l.actif]
    exercices = (A2Exercice.query.filter_by(module_cle=cle, actif=True)
                 .order_by(A2Exercice.lecon_cle, A2Exercice.cle).all())
    for ex in exercices:
        ex.meilleur = meilleurs.get(ex.cle, 0)
        ex.fait = ex.meilleur >= SEUIL
    evaluation = (A2Evaluation.query.filter_by(module_cle=cle, actif=True)
                  .order_by(A2Evaluation.cle).first())
    return render_template("allemagne/a2/unite.html", module=module,
                           lecons=lecons, exercices=exercices,
                           evaluation=evaluation, seuil=SEUIL, onglet="cours")


# ---------------------------------------------------------------------------
# ESPACE A — LEÇON
# ---------------------------------------------------------------------------
@bp.route("/lecons")
@login_required
def lecons():
    """Toutes les leçons, unité par unité — aucun exercice ici."""
    prog = _progression(_uid())
    modules = []
    for module in _unites():
        items = [l for l in module.lecons if l.actif]
        if not items:
            continue
        modules.append({
            "module": module,
            "lecons": [{"lecon": l, "progression": prog.get(l.cle)} for l in items],
            "faites": sum(1 for l in items
                          if getattr(prog.get(l.cle), "terminee", False)),
        })
    return render_template("allemagne/a2/lecons.html", modules=modules,
                           onglet="cours")


@bp.route("/lecon/<cle>")
@login_required
def lecon(cle: str):
    """Une leçon complète : explications, vocabulaire, grammaire, dialogues."""
    lecon = _lecon(cle)
    corps = _corps(lecon)
    prog = _progression(_uid()).get(cle)

    from ..a2_models import A2Lecon
    toutes = (A2Lecon.query.filter_by(actif=True)
              .order_by(A2Lecon.module_id, A2Lecon.ordre).all())
    cles = [l.cle for l in toutes]
    i = cles.index(cle) if cle in cles else -1
    precedente = toutes[i - 1] if i > 0 else None
    suivante = toutes[i + 1] if 0 <= i < len(toutes) - 1 else None

    from ..a2_models import A2Exercice
    exercices = (A2Exercice.query.filter_by(lecon_cle=cle, actif=True)
                 .order_by(A2Exercice.cle).all())
    meilleurs = _meilleur_par_exercice(_uid())
    for ex in exercices:
        ex.meilleur = meilleurs.get(ex.cle, 0)

    return render_template("allemagne/a2/lecon.html", lecon=lecon, corps=corps,
                           module=lecon.module, progression=prog,
                           precedente=precedente, suivante=suivante,
                           exercices=exercices, seuil=SEUIL, onglet="cours")


@bp.route("/api/lecon/<cle>/terminer", methods=["POST"])
@login_required
def api_terminer_lecon(cle: str):
    """Marque une leçon comme lue. La complétion reste conditionnée aux exercices."""
    from ..a2_models import A2ProgressionLecon

    lecon = _lecon(cle)
    ligne = A2ProgressionLecon.query.filter_by(
        user_id=_uid(), lecon_cle=lecon.cle).first()
    if ligne is None:
        ligne = A2ProgressionLecon(user_id=_uid(), lecon_cle=lecon.cle)
        db.session.add(ligne)
    ligne.lue = True
    _recalculer_completion(ligne)
    db.session.commit()
    return jsonify(ok=True, terminee=bool(ligne.terminee), score=ligne.score)


def _recalculer_completion(ligne) -> None:
    from ..a2_models import A2Resultat
    meilleur = (db.session.query(db.func.max(A2Resultat.pourcentage))
                .filter(A2Resultat.user_id == ligne.user_id,
                        A2Resultat.exercice_cle.like(f"{ligne.lecon_cle}-ex%"))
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
    """Tous les exercices, groupés par unité — aucune théorie longue ici."""
    from ..a2_models import A2Exercice

    meilleurs = _meilleur_par_exercice(_uid())
    modules = []
    for module in _unites():
        items = (A2Exercice.query
                 .filter_by(module_cle=module.cle, actif=True)
                 .order_by(A2Exercice.lecon_cle, A2Exercice.cle).all())
        if not items:
            continue
        for ex in items:
            ex.meilleur = meilleurs.get(ex.cle, 0)
            ex.fait = ex.meilleur >= SEUIL
        reussis = sum(1 for ex in items if ex.fait)
        modules.append({"module": module, "exercices": items,
                        "reussis": reussis, "total": len(items)})
    return render_template("allemagne/a2/exercices.html", modules=modules,
                           seuil=SEUIL, onglet="exercices")


@bp.route("/exercice/<cle>")
@login_required
def exercice(cle: str):
    """Un exercice à faire. Les réponses ne sont pas transmises au navigateur."""
    from ..a2_models import A2Resultat

    ex = _exercice(cle)
    questions = []
    for i, q in enumerate(_questions(ex)):
        # Jamais la réponse, jamais le modèle : ils n'arrivent qu'après l'envoi.
        questions.append({cle: q[cle] for cle in
                          ("q", "choix", "aide", "type", "couples")
                          if cle in q})
        questions[-1]["index"] = i
    historique = (A2Resultat.query.filter_by(user_id=_uid(), exercice_cle=cle)
                  .order_by(A2Resultat.fait_le.desc()).limit(10).all())
    return render_template("allemagne/a2/exercice.html", exercice=ex,
                           questions=questions, historique=historique,
                           seuil=SEUIL, onglet="exercices")


@bp.route("/api/exercice/<cle>/corriger", methods=["POST"])
@login_required
def api_corriger(cle: str):
    """Corrige, explique chaque réponse et enregistre la tentative."""
    from ..a2_models import A2ProgressionLecon, A2Resultat

    ex = _exercice(cle)
    questions = _questions(ex)
    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses")
    if isinstance(reponses, dict):
        reponses = [reponses.get(str(i), reponses.get(i)) for i in range(len(questions))]
    elif not isinstance(reponses, list):
        reponses = []

    resultat = _corriger_questions(questions, reponses)
    db.session.add(A2Resultat(
        user_id=_uid(), exercice_cle=ex.cle, score=resultat["score"],
        total=resultat["total"], pourcentage=resultat["pourcentage"],
        reussite=resultat["reussite"],
        reponses=json.dumps(resultat["detail"], ensure_ascii=False)))

    if ex.lecon_cle:
        ligne = A2ProgressionLecon.query.filter_by(
            user_id=_uid(), lecon_cle=ex.lecon_cle).first()
        if ligne is None:
            ligne = A2ProgressionLecon(user_id=_uid(), lecon_cle=ex.lecon_cle,
                                       seuil=SEUIL)
            db.session.add(ligne)
        ligne.score = max(ligne.score or 0, resultat["pourcentage"])
        if ligne.lue and ligne.score >= ligne.seuil:
            from ..models import utcnow
            ligne.terminee = True
            ligne.termine_le = ligne.termine_le or utcnow()

    db.session.commit()
    return jsonify(ok=True, **resultat, seuil=SEUIL)


# ---------------------------------------------------------------------------
# Stations de révision
# ---------------------------------------------------------------------------
@bp.route("/revisions")
@login_required
def revisions():
    """Les quatre stations de révision du manuel."""
    etat = _etat(_uid())
    return render_template("allemagne/a2/revisions.html", etat=etat,
                           stations=etat["stations"], onglet="revisions")


@bp.route("/revision/<cle>")
@login_required
def revision(cle: str):
    """Une station : révision grammaticale, vocabulaire, compréhension, dialogue."""
    from ..a2_models import A2Exercice, A2Evaluation, A2Module

    module = A2Module.query.filter_by(cle=cle, actif=True, genre="station").first()
    if module is None:
        abort(404)
    prog = _progression(_uid())
    meilleurs = _meilleur_par_exercice(_uid())
    lecons = [{"lecon": l, "progression": prog.get(l.cle), "corps": _corps(l)}
              for l in module.lecons if l.actif]
    exercices = (A2Exercice.query.filter_by(module_cle=cle, actif=True)
                 .order_by(A2Exercice.lecon_cle, A2Exercice.cle).all())
    for ex in exercices:
        ex.meilleur = meilleurs.get(ex.cle, 0)
        ex.fait = ex.meilleur >= SEUIL
    evaluation = (A2Evaluation.query.filter_by(module_cle=cle, actif=True)
                  .order_by(A2Evaluation.cle).first())
    return render_template("allemagne/a2/revision.html", module=module,
                           lecons=lecons, exercices=exercices,
                           evaluation=evaluation, seuil=SEUIL,
                           onglet="revisions")


# ---------------------------------------------------------------------------
# Évaluations
# ---------------------------------------------------------------------------
@bp.route("/evaluations")
@login_required
def evaluations():
    """Évaluations d'unité, de station et bilan global A2.1."""
    from ..a2_models import A2Evaluation
    items = (A2Evaluation.query.filter_by(actif=True)
             .order_by(A2Evaluation.genre, A2Evaluation.cle).all())
    return render_template("allemagne/a2/evaluations.html", evaluations=items,
                           onglet="evaluations")


@bp.route("/evaluation/<cle>")
@login_required
def evaluation(cle: str):
    """Une évaluation : quatre compétences, questions sans réponses."""
    from ..a2_models import A2EvaluationResultat
    ev = _evaluation(cle)
    parties = []
    for p in _parties(ev):
        questions = []
        for i, q in enumerate(p.get("questions", [])):
            # Le modèle de production ne part qu'après la tentative.
            questions.append({cle: q[cle] for cle in
                              ("q", "choix", "aide", "type", "couples")
                              if cle in q})
            questions[-1]["index"] = i
        parties.append({"competence": p.get("competence", ""),
                        "titre": p.get("titre", ""),
                        "questions": questions})
    historique = (A2EvaluationResultat.query
                  .filter_by(user_id=_uid(), evaluation_cle=cle)
                  .order_by(A2EvaluationResultat.fait_le.desc()).limit(20).all())
    return render_template("allemagne/a2/evaluation.html", evaluation=ev,
                           parties=parties, historique=historique,
                           seuil=SEUIL, onglet="evaluations")


@bp.route("/api/evaluation/<cle>/corriger", methods=["POST"])
@login_required
def api_corriger_evaluation(cle: str):
    """Corrige une évaluation par compétence et enregistre la tentative."""
    from ..a2_models import A2EvaluationResultat

    ev = _evaluation(cle)
    parties = _parties(ev)
    data = request.get_json(silent=True) or {}
    reponses = data.get("reponses") or {}

    detail_par_competence = []
    total_points = 0.0
    total_questions = 0
    for p in parties:
        competence = p.get("competence", "")
        questions = p.get("questions", [])
        liste = reponses.get(competence)
        if isinstance(liste, dict):
            liste = [liste.get(str(i), liste.get(i)) for i in range(len(questions))]
        elif not isinstance(liste, list):
            liste = []
        resultat = _corriger_questions(questions, liste)
        total_points += resultat["score"]
        total_questions += resultat["total"]
        db.session.add(A2EvaluationResultat(
            user_id=_uid(), evaluation_cle=cle, competence=competence,
            score=resultat["score"], total=resultat["total"],
            pourcentage=resultat["pourcentage"],
            reussite=resultat["reussite"],
            reponses=json.dumps(resultat["detail"], ensure_ascii=False)))
        detail_par_competence.append({"competence": competence,
                                      "titre": p.get("titre", ""),
                                      **resultat})

    pourcentage = round(100 * total_points / total_questions) if total_questions else 0
    db.session.commit()
    return jsonify(ok=True, pourcentage=pourcentage,
                   reussite=pourcentage >= SEUIL, seuil=SEUIL,
                   detail=detail_par_competence)


# ---------------------------------------------------------------------------
# HÖREN UND AUSSPRACHE
# ---------------------------------------------------------------------------
@bp.route("/phonetique")
@login_required
def phonetique():
    """Écoute et prononciation — uniquement des supports réels, jamais de faux bouton."""
    module = _phonetique()
    return render_template("allemagne/a2/phonetique.html", module=module,
                           onglet="phonetique")


# ---------------------------------------------------------------------------
# Progression et favoris
# ---------------------------------------------------------------------------
@bp.route("/progression")
@login_required
def progression():
    from ..a2_models import A2EvaluationResultat, A2Resultat
    etat = _etat(_uid())
    historique = (A2Resultat.query.filter_by(user_id=_uid())
                  .order_by(A2Resultat.fait_le.desc()).limit(30).all())
    evals = (A2EvaluationResultat.query.filter_by(user_id=_uid())
             .order_by(A2EvaluationResultat.fait_le.desc()).limit(30).all())
    return render_template("allemagne/a2/progression.html", etat=etat,
                           historique=historique, evals=evals,
                           seuil=SEUIL, onglet="progression")


@bp.route("/api/favori", methods=["POST"])
@login_required
def api_favori():
    from ..a2_models import A2Favori

    data = request.get_json(silent=True) or {}
    mot = (data.get("mot") or "").strip()[:160]
    if not mot:
        return jsonify(ok=False, erreur="mot vide"), 400
    existant = A2Favori.query.filter_by(user_id=_uid(), mot_de=mot).first()
    if existant:
        db.session.delete(existant)
        db.session.commit()
        return jsonify(ok=True, favori=False)
    db.session.add(A2Favori(user_id=_uid(), mot_de=mot,
                            mot_fr=(data.get("traduction") or "")[:240],
                            exemple=(data.get("exemple") or "")[:1000],
                            lecon_cle=(data.get("lecon") or "")[:24]))
    db.session.commit()
    return jsonify(ok=True, favori=True)


@bp.route("/favoris")
@login_required
def favoris():
    from ..a2_models import A2Favori
    mots = (A2Favori.query.filter_by(user_id=_uid())
            .order_by(A2Favori.cree_le.desc()).all())
    return render_template("allemagne/a2/favoris.html", mots=mots,
                           onglet="progression")
