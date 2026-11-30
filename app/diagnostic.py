# -*- coding: utf-8 -*-
"""Diagnostic pédagogique et remédiation — build 1.028.0.

Le fondateur a demandé une amélioration qui rende la plateforme importante
pour l'éducation. Ce module ne stocke rien : il **lit** les réponses déjà
enregistrées (``answers``, ``attempts``, ``lesson_progress``) et en tire trois
réponses utiles, chacune vérifiable par une requête :

* :func:`diagnostic_eleve` — « ce que je dois revoir », pour un élève ;
* :func:`notions_fragiles` — les questions que la classe rate réellement,
  pour le professeur et le fondateur ;
* :func:`eleves_a_accompagner` — les élèves en difficulté ou absents,
  avec la raison lisible.

Règles tenues partout :

* **aucune donnée inventée** : un taux n'existe que s'il y a des réponses ;
* **aucune note modifiée**, aucune écriture en base ;
* **périmètre serveur** : un professeur ne voit que ses cours
  (``canvas`` = ``module_ids`` fourni par l'appelant via ``_portee()``) ;
* un élève ne voit que **ses** analyses (l'identifiant vient de la session).

Aucune table, aucune colonne, aucune migration.
"""
from __future__ import annotations

from datetime import timedelta

from sqlalchemy import case, func

from .extensions import db
from .levels import restrict_modules
from .models import (
    Answer, Attempt, Exercise, Lesson, LessonProgress, Module, Question, User,
    ROLE_USER, STATUS_ACTIVE, utcnow,
)

#: En dessous de ce taux de réussite, une notion est dite « fragile ».
SEUIL_ECHEC_DEFAUT = 40

#: Il faut au moins ce nombre de réponses pour parler d'une notion fragile :
#: une seule erreur ne fait pas une lacune de classe.
REPONSES_MINIMUM = 3

#: Au-delà de ce nombre de jours sans activité, un élève est « à relancer ».
JOURS_INACTIVITE = 14

#: En dessous de ce taux de réussite, un élève est « à accompagner ».
SEUIL_REUSSITE_ELEVE = 50


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
def _taux(justes, total) -> int | None:
    """Pourcentage arrondi, ou ``None`` s'il n'y a rien à mesurer."""
    total = int(total or 0)
    if not total:
        return None
    return round(int(justes or 0) * 100 / total)


def nb_jours_sans_activite(user) -> int | None:
    """Jours écoulés depuis la dernière trace d'activité, ou ``None``."""
    derniere = user.last_seen_at
    if derniere is None:
        return None
    return max(0, (utcnow() - derniere).days)


# ---------------------------------------------------------------------------
# 1. Élève — « ce que je dois revoir »
# ---------------------------------------------------------------------------
def diagnostic_eleve(user) -> dict:
    """Trois actions concrètes, tirées des résultats réels de cet élève.

    Retourne ``{"actions": [...], "notions": [...], "mesures": {...}}``.

    * ``actions`` : au plus trois gestes, du plus urgent au moins urgent
      (refaire l'exercice raté le plus récent, relire le cours le moins réussi,
      lire la prochaine leçon) ;
    * ``notions`` : les questions qu'il a ratées au moins une fois, avec la
      correction et l'explication déjà enregistrées ;
    * ``mesures`` : ses taux réels, ``None`` quand rien n'a été mesuré.
    """
    modules = (restrict_modules(Module.query.filter_by(status="published"), user)
               .order_by(Module.subject_id, Module.order_index).all())
    ids_modules = {m.id for m in modules}

    # --- leçons lues (une seule requête) ---------------------------------
    ids_lecons = [l.id for m in modules for l in m.published_lessons]
    lues = set()
    if ids_lecons:
        lues = {p.lesson_id for p in LessonProgress.query.filter(
            LessonProgress.user_id == user.id,
            LessonProgress.lesson_id.in_(ids_lecons),
        ).all()}

    # --- tentatives corrigées de cet élève, dans son périmètre ------------
    tentatives = [
        t for t in Attempt.query.filter(Attempt.user_id == user.id,
                                        Attempt.status == "submitted").all()
        if t.exercise and t.exercise.module_id in ids_modules
    ]
    reussies = [t for t in tentatives if t.exercise and t.percentage >= (t.exercise.pass_score or 50)]
    mesures = {
        "tentatives": len(tentatives),
        "reussies": len(reussies),
        # « réussite » = part d'évaluations au-dessus de la barre de réussite ;
        # « moyenne » = moyenne réelle des scores. Les deux sont distinctes et
        # affichées séparément : 0/1 réussie n'empêche pas 33 % de moyenne.
        "reussite": _taux(len(reussies), len(tentatives)),
        "moyenne": (round(sum(t.percentage for t in tentatives) / len(tentatives))
                    if tentatives else None),
        "lecons_lues": len(lues),
        "lecons_total": len(ids_lecons),
    }

    # --- exercices échoués, le plus récent d'abord ------------------------
    echoues = {}
    for t in tentatives:
        if t in reussies:
            continue
        cle = t.exercise.id
        if cle not in echoues or t.started_at > echoues[cle].started_at:
            echoues[cle] = t
    dernier_echec = max(echoues.values(), key=lambda t: t.started_at, default=None)

    actions: list[dict] = []
    if dernier_echec:
        actions.append({
            "type": "refaire",
            "titre": f"Refaire « {dernier_echec.exercise.title} »",
            "detail": f"Votre dernier score : {dernier_echec.percentage} %",
            "cible": ("exercice", dernier_echec.exercise.id),
            "bouton": "Refaire l'exercice",
        })

    # --- module le moins réussi (au moins une tentative) ------------------
    par_module: dict[int, list] = {}
    for t in tentatives:
        par_module.setdefault(t.exercise.module_id, []).append(t)
    plus_faible = None
    for module in modules:
        items = par_module.get(module.id)
        if not items:
            continue
        taux = sum(t.percentage for t in items) / len(items)
        if plus_faible is None or taux < plus_faible[1]:
            plus_faible = (module, taux)
    if plus_faible and actions.__len__() < 3:
        module, taux = plus_faible
        actions.append({
            "type": "relire",
            "titre": f"Relire « {module.title} »",
            "detail": f"Moyenne dans ce cours : {round(taux)} %",
            "cible": ("module", module.slug),
            "bouton": "Ouvrir le cours",
        })

    # --- prochaine leçon à lire ------------------------------------------
    if len(actions) < 3:
        for module in modules:
            non_lues = [l for l in module.published_lessons if l.id not in lues]
            if non_lues:
                lecon = non_lues[0]
                actions.append({
                    "type": "lire",
                    "titre": f"Lire « {lecon.title} »",
                    "detail": _detail_lecons(len(lecon.module.published_lessons) - len(non_lues)),
                    "cible": ("lecon", module.slug, lecon.id),
                    "bouton": "Lire la leçon",
                })
                break

    # --- questions ratées, avec leur correction --------------------------
    questions = (
        db.session.query(
            Question.text, Question.explanation,
            Exercise.title, Exercise.id,
            func.count(Answer.id).label("tentatives"),
            func.sum(case((Answer.is_correct.is_(True), 1), else_=0)).label("justes"),
        )
        .join(Answer, Answer.question_id == Question.id)
        .join(Attempt, Attempt.id == Answer.attempt_id)
        .join(Exercise, Exercise.id == Question.exercise_id)
        .filter(Attempt.user_id == user.id,
                Attempt.status == "submitted",
                Exercise.module_id.in_(ids_modules or {-1}),
                Answer.is_correct.is_(False))
        # Postgres exige que la clé de l'exercice figure dans le regroupement.
        .group_by(Question.id, Exercise.id)
        .order_by(func.count(Answer.id).desc())
        .limit(5)
        .all()
    )
    notions = [
        {
            "question": texte,
            "explication": explication or "",
            "exercice": titre,
            "exercice_id": exo_id,
            "ratees": int(total or 0),
        }
        for texte, explication, titre, exo_id, total, _justes in questions
    ]

    return {"actions": actions, "notions": notions, "mesures": mesures}


def _detail_lecons(lues: int) -> str:
    """« 1 leçon déjà lue dans ce cours », « 2 leçons déjà lues »."""
    if lues <= 0:
        return "Aucune leçon lue dans ce cours pour l'instant"
    return f"{lues} leçon{'s' if lues > 1 else ''} déjà lue{'s' if lues > 1 else ''} dans ce cours"


def urls_actions(actions: list[dict]) -> list[dict]:
    """Complète chaque action avec son adresse réelle.

    Appelée **dans la vue** (donc dans une requête) : ce module de lecture
    n'a pas besoin de Flask pour être testé seul.
    """
    from flask import url_for

    for action in actions:
        cible = action.get("cible")
        action["url"] = None
        if not cible:
            continue
        if cible[0] == "exercice":
            action["url"] = url_for("learning.exercise_detail", exercise_id=cible[1])
        elif cible[0] == "module":
            action["url"] = url_for("learning.module_detail", slug=cible[1])
        elif cible[0] == "lecon":
            action["url"] = url_for("learning.lesson", slug=cible[1], lesson_id=cible[2])
    return actions


def url_module(slug: str) -> str:
    from flask import url_for
    return url_for("learning.module_detail", slug=slug)


def url_exercice(exo_id: int) -> str:
    from flask import url_for
    return url_for("learning.exercise_detail", exercise_id=exo_id)


# ---------------------------------------------------------------------------
# 2. Personnel — notions fragiles
# ---------------------------------------------------------------------------
def notions_fragiles(module_ids: set[int] | None = None,
                     seuil: int = SEUIL_ECHEC_DEFAUT,
                     minimum: int = REPONSES_MINIMUM,
                     limite: int = 8) -> list[dict]:
    """Questions réellement ratées par la classe, du plus problématique au moins.

    ``module_ids=None`` = tout l'établissement (fondateur) ; un ensemble (même
    vide) = les cours d'un professeur. Une question n'apparaît que si elle a
    reçu au moins ``minimum`` réponses et que son taux d'échec atteint ``seuil``.
    """
    if module_ids is not None and not module_ids:
        return []

    justes = func.sum(case((Answer.is_correct.is_(True), 1), else_=0))
    query = (
        db.session.query(
            Question.id, Question.text, Question.explanation,
            Exercise.id, Exercise.title,
            Module.id, Module.title, Module.slug,
            func.count(Answer.id).label("reponses"),
            justes.label("justes"),
            func.count(func.distinct(Attempt.user_id)).label("eleves"),
        )
        .join(Answer, Answer.question_id == Question.id)
        .join(Attempt, Attempt.id == Answer.attempt_id)
        .join(Exercise, Exercise.id == Question.exercise_id)
        .join(Module, Module.id == Exercise.module_id)
        .filter(Attempt.status == "submitted")
    )
    if module_ids is not None:
        query = query.filter(Exercise.module_id.in_(module_ids))
    lignes = (query.group_by(Question.id, Exercise.id, Module.id)
              .having(func.count(Answer.id) >= minimum)
              .all())

    notions = []
    for (_qid, texte, explication, exo_id, exo_titre, mod_id, mod_titre,
         slug, reponses, bonnes, eleves) in lignes:
        taux_reussite = _taux(bonnes, reponses)
        if taux_reussite is None:
            continue
        echec = 100 - taux_reussite
        if echec < seuil:
            continue
        notions.append({
            "question": texte,
            "explication": explication or "",
            "exercice": exo_titre,
            "exercice_id": exo_id,
            "module": mod_titre,
            "module_id": mod_id,
            "slug": slug,
            "reponses": int(reponses),
            "eleves": int(eleves or 0),
            "echec": echec,
            "reussite": taux_reussite,
            "_slug": slug,
            "_exercice_id": exo_id,
        })
    notions.sort(key=lambda n: (-n["echec"], -n["eleves"]))
    return notions[:limite]


# ---------------------------------------------------------------------------
# 3. Personnel — élèves à accompagner
# ---------------------------------------------------------------------------
def eleves_a_accompagner(module_ids: set[int] | None = None,
                         seuil: int = SEUIL_REUSSITE_ELEVE,
                         jours: int = JOURS_INACTIVITE,
                         limite: int = 12) -> list[dict]:
    """Élèves dont un indicateur réel demande une intervention humaine.

    Deux raisons, jamais devinées :

    * ``reussite`` : réussite réelle sous ``seuil`` **avec** au moins une
      évaluation corrigée (aucun jugement sans mesure) ;
    * ``inactivite`` : aucune trace d'activité depuis plus de ``jours`` jours.
    """
    from .reports import student_rows

    lignes = student_rows(module_ids=module_ids)
    maintenant = utcnow()
    resultat = []
    for ligne in lignes:
        eleve = ligne["user"]
        if eleve.status != STATUS_ACTIVE:
            continue
        raisons = []
        if ligne["average"] is not None and ligne["average"] < seuil:
            raisons.append({
                "type": "reussite",
                "texte": f"Réussite {round(ligne['average'])} % sur "
                         f"{ligne['submitted']} évaluation"
                         f"{'s' if ligne['submitted'] > 1 else ''}",
            })
        derniere = ligne["last_activity"]
        inactif = None
        if derniere is None:
            inactif = None
        else:
            inactif = (maintenant - derniere).days
        if inactif is not None and inactif > jours:
            raisons.append({
                "type": "inactivite",
                "texte": f"Sans activité depuis {inactif} jours",
            })
        elif derniere is None:
            raisons.append({"type": "inactivite",
                            "texte": "Aucune activité enregistrée"})
        if not raisons:
            continue
        resultat.append({
            "eleve": eleve,
            "nom": eleve.full_name or eleve.username,
            "moyenne": ligne["average"],
            "progression": ligne["progress"],
            "derniere_activite": derniere,
            "inactif_jours": inactif,
            "raisons": raisons,
            "priorite": 0 if any(r["type"] == "reussite" for r in raisons) else 1,
        })
    resultat.sort(key=lambda e: (e["priorite"], e["moyenne"] if e["moyenne"] is not None else 101,
                                 -(e["inactif_jours"] or 0)))
    return resultat[:limite]


# ---------------------------------------------------------------------------
# 4. Résumé pour un écran
# ---------------------------------------------------------------------------
def resume_pedagogique(module_ids: set[int] | None = None) -> dict:
    """Les trois chiffres qu'un chef d'établissement regarde en premier."""
    notions = notions_fragiles(module_ids=module_ids)
    eleves = eleves_a_accompagner(module_ids=module_ids)
    return {
        "notions": notions,
        "eleves": eleves,
        "nb_notions": len(notions),
        "nb_eleves": len(eleves),
        "pire_echec": notions[0]["echec"] if notions else None,
    }
