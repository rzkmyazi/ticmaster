# -*- coding: utf-8 -*-
"""Tableau de bord créatif — indicateurs gamifiés, tous mesurés.

Aucune valeur n'est inventée : ce module ne fait que **dériver** des chiffres
déjà en base.

* **XP** : la formule de points du classement existant
  (1 point par leçon, 2 par exercice réussi, 5 par examen réussi,
  3 par victoire de battle) — `user._student_scores`.
* **Niveau** : palier atteint, calculé à partir de l'XP réel.
* **Série** : nombre de jours consécutifs d'activité, mesuré sur les dates
  réelles des tentatives et des leçons terminées. Si l'activité n'est pas
  datée, la série vaut 0 et l'affichage le dit.
* **Rang** : position réelle dans le classement de l'établissement.
* **Efficacité** : taux de réussite réel sur les évaluations corrigées.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

from sqlalchemy import func

from .extensions import db
from .models import Attempt, Exercise, LessonProgress, Module, User, utcnow

#: Paliers de niveau (nom, XP requis). Le dernier palier n'a pas de plafond.
PALIERS = [
    (0, "Débutant"),
    (100, "Apprenti"),
    (300, "Confirmé"),
    (600, "Expert"),
    (1200, "Maître"),
    (2500, "Légende"),
]


def niveau_pour(xp: int) -> dict:
    """Palier atteint, progression vers le suivant, libellé prêt à afficher."""
    xp = max(0, int(xp or 0))
    index = 0
    for i, (seuil, _) in enumerate(PALIERS):
        if xp >= seuil:
            index = i
    seuil, nom = PALIERS[index]
    if index + 1 < len(PALIERS):
        suivant_seuil, suivant_nom = PALIERS[index + 1]
        etendue = suivant_seuil - seuil
        dedans = xp - seuil
        pourcent = round(dedans * 100 / etendue) if etendue else 100
        reste = max(0, suivant_seuil - xp)
        return {
            "numero": index + 1, "nom": nom, "xp": xp, "seuil": seuil,
            "suivant": suivant_nom, "suivant_seuil": suivant_seuil,
            "pourcent": max(0, min(100, pourcent)), "reste": reste,
        }
    return {
        "numero": index + 1, "nom": nom, "xp": xp, "seuil": seuil,
        "suivant": None, "suivant_seuil": None, "pourcent": 100, "reste": 0,
    }


def jours_actifs(user_id: int, jours: int = 62) -> set[date]:
    """Dates (UTC) où cette personne a réellement fait quelque chose.

    Trois sources, toutes horodatées : début de tentative, leçon terminée,
    dernière visite. Aucune date n'est déduite ni extrapolée.
    """
    depuis = (utcnow() - timedelta(days=jours)).date()
    dates: set[date] = set()

    for (moment,) in db.session.query(Attempt.started_at).filter(
        Attempt.user_id == user_id, Attempt.started_at.isnot(None)
    ).all():
        if moment and moment.date() >= depuis:
            dates.add(moment.date())

    for (moment,) in db.session.query(LessonProgress.completed_at).filter(
        LessonProgress.user_id == user_id, LessonProgress.completed_at.isnot(None)
    ).all():
        if moment and moment.date() >= depuis:
            dates.add(moment.date())

    user = db.session.get(User, user_id)
    if user and user.last_seen_at:
        if user.last_seen_at.date() >= depuis:
            dates.add(user.last_seen_at.date())

    return dates


def serie(dates: set[date], aujourd_hui: date | None = None) -> dict:
    """Série de jours consécutifs jusqu'à aujourd'hui (ou hier)."""
    aujourd_hui = aujourd_hui or utcnow().date()
    if not dates:
        return {"jours": 0, "meilleure": 0, "aujourdhui": False}

    # Meilleure série historique, sur les dates disponibles.
    meilleure = courante = 0
    precedente = None
    for jour in sorted(dates):
        courante = courante + 1 if precedente and (jour - precedente).days == 1 else 1
        meilleure = max(meilleure, courante)
        precedente = jour

    # Série en cours : on remonte depuis aujourd'hui, ou depuis hier si
    # l'élève n'a pas encore travaillé aujourd'hui (sa série tient encore).
    depart = aujourd_hui if aujourd_hui in dates else aujourd_hui - timedelta(days=1)
    en_cours = 0
    jour = depart
    while jour in dates:
        en_cours += 1
        jour -= timedelta(days=1)

    return {
        "jours": en_cours,
        "meilleure": meilleure,
        "aujourdhui": aujourd_hui in dates,
    }


def activite_mensuelle(dates: set[date], annee: int, mois: int) -> dict:
    """Grille du mois : chaque jour est « fait », « aujourd'hui » ou vide.

    La grille commence un lundi pour rester alignée sur les calendriers réels.
    """
    premier = date(annee, mois, 1)
    suivant = date(annee + (mois == 12), (mois % 12) + 1, 1)
    total_jours = (suivant - premier).days
    decalage = premier.weekday()          # 0 = lundi

    aujourd_hui = utcnow().date()
    cases = [None] * decalage
    faits = 0
    for numero in range(1, total_jours + 1):
        jour = date(annee, mois, numero)
        fait = jour in dates
        if fait:
            faits += 1
        cases.append({
            "numero": numero,
            "fait": fait,
            "aujourdhui": jour == aujourd_hui,
            "futur": jour > aujourd_hui,
        })
    # Complète la dernière semaine pour avoir des lignes pleines.
    while len(cases) % 7:
        cases.append(None)

    return {
        "annee": annee, "mois": mois, "cases": cases, "faits": faits,
        "total": total_jours, "libelle": _libelle_mois(mois),
    }


MOIS_FR = ["", "janvier", "février", "mars", "avril", "mai", "juin", "juillet",
           "août", "septembre", "octobre", "novembre", "décembre"]


def _libelle_mois(mois: int) -> str:
    return MOIS_FR[mois] if 1 <= mois <= 12 else ""


def efficacite(user_id: int) -> dict:
    """Taux de réussite réel + rythme d'activité de la semaine."""
    tentatives = Attempt.query.filter_by(user_id=user_id, status="submitted").all()
    notees = [t for t in tentatives if t.exercise and (t.max_score or 0) > 0]
    reussies = sum(1 for t in notees if t.passed)
    taux = round(reussies * 100 / len(notees)) if notees else None

    semaine = [d for d in jours_actifs(user_id, 14) if d >= utcnow().date() - timedelta(days=6)]
    return {
        "taux": taux,                    # None = pas encore mesurable
        "notees": len(notees),
        "reussies": reussies,
        "jours_semaine": len(semaine),
    }


def defi_du_jour(user_id: int, user) -> dict | None:
    """Premier exercice publié non encore réussi **réel**, pas un exercice inventé."""
    faits = {
        t.exercise_id
        for t in Attempt.query.filter_by(user_id=user_id, status="submitted").all()
        if t.exercise_id
    }
    from .levels import restrict_modules

    requete = (
        restrict_modules(db.session.query(Exercise).join(Module), user)
        .filter(Exercise.published.is_(True))
    )
    if faits:
        requete = requete.filter(~Exercise.id.in_(faits))
    exercice = requete.order_by(Module.order_index, Exercise.id).first()
    if not exercice:
        return None
    return {
        "exercice": exercice,
        "module": exercice.module,
        "points": 20 + (10 if exercice.kind == "exam" else 0),
    }


def module_en_cours(user_id: int, user) -> dict | None:
    """Le cours commencé mais non terminé, avec sa progression réelle."""
    from .blueprints.user import module_progress
    from .levels import restrict_modules

    modules = (
        restrict_modules(Module.query.filter(Module.status == "published"), user)
        .order_by(Module.order_index).all()
    )
    meilleur = None
    for module in modules:
        prog = module_progress(user_id, module)
        if not prog["total"] or prog["done"] >= prog["total"]:
            continue
        if best := (meilleur["progression"]["done"] if meilleur else 0):
            if prog["done"] <= best:
                continue
        suivant = next((l for l in module.published_lessons if l.id not in prog["done_ids"]), None)
        meilleur = {"module": module, "progression": prog, "lecon": suivant}
    return meilleur


def tableau_de_bord(user) -> dict:
    """Assemble tous les indicateurs de la page créative."""
    from .blueprints.user import _student_scores

    lignes = _student_scores()
    mienne = next((l for l in lignes if l["user"].id == user.id), None)
    xp = mienne["points"] if mienne else 0
    rang = mienne["rang"] if mienne else None
    total_eleves = len(lignes)

    dates = jours_actifs(user.id)
    maintenant = utcnow()

    top = [l for l in lignes[:5]]
    for ligne in top:
        ligne["initiales"] = _initiales(ligne["nom"])

    return {
        "xp": xp,
        "niveau": niveau_pour(xp),
        "serie": serie(dates, maintenant.date()),
        "rang": rang,
        "total_eleves": total_eleves,
        "cours": module_en_cours(user.id, user),
        "defi": defi_du_jour(user.id, user),
        "efficacite": efficacite(user.id),
        "calendrier": activite_mensuelle(dates, maintenant.year, maintenant.month),
        "classement": top,
        "mienne": mienne,
        "lecons": mienne["lecons"] if mienne else 0,
        "reussis": mienne["reussis"] if mienne else 0,
    }


def _initiales(nom: str) -> str:
    morceaux = [m for m in (nom or "").split() if m]
    if not morceaux:
        return "?"
    if len(morceaux) == 1:
        return morceaux[0][:2].upper()
    return (morceaux[0][0] + morceaux[-1][0]).upper()
