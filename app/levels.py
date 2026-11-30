# -*- coding: utf-8 -*-
"""V3.3 — Le niveau scolaire décide des cours qu'un élève peut ouvrir.

Une seule règle, appliquée partout (cours, leçons, exercices, examens) :

    un élève ne voit et n'ouvre que les cours **de son niveau**, plus ceux
    ouverts à **tous les niveaux**.

Les cours créés avant la V3.3 (niveau « débutant », « intermédiaire »,
« avancé » ou vide) sont lus comme « tous niveaux » : personne ne perd l'accès
à un cours existant, et **aucune donnée n'est supprimée**.

Le niveau d'un élève est renseigné par le **super administrateur** ou par un
**administrateur (professeur)** — écran « Niveaux », fiche de l'élève, ou
affectation groupée.
"""
from __future__ import annotations

from sqlalchemy import or_

from .models import LEGACY_LEVELS, LEVEL_ALL_LABEL, Module, SCHOOL_LEVELS, normalize_level

#: Valeurs de `modules.level` qui ouvrent le cours à tout le monde : le vide,
#: l'absence de valeur et les trois anciennes valeurs.
OPEN_LEVELS = ("", None, *LEGACY_LEVELS)


def student_level(user) -> str:
    """Le niveau scolaire de cette personne, ou ``""`` s'il n'est pas renseigné."""
    return normalize_level(getattr(user, "study_level", ""))


def staff(user) -> bool:
    """Professeur ou fondateur : ils gèrent les cours, ils n'y sont pas inscrits."""
    return bool(user) and bool(getattr(user, "is_admin", False))


def may_study(user, module: Module | None) -> bool:
    """Cette personne peut-elle ouvrir ce cours (et ses leçons) ?

    * le personnel (professeur, fondateur) : oui, il gère le cours ;
    * un élève : seulement si le cours est ouvert à tous ou à son niveau.

    Un exercice ou un examen **sans cours rattaché** (ancienne donnée, cours
    supprimé) n'appartient à aucun niveau : il reste ouvert à tous, exactement
    comme le filtre SQL de :func:`restrict_modules` le laisse passer.
    """
    if staff(user):
        return True
    if module is None:
        return True
    return module.is_open_to(student_level(user))


def open_to_all() -> list:
    """Le critère SQL « ce cours ne dépend d'aucun niveau »."""
    return [Module.level.is_(None), Module.level == ""] + [
        Module.level == ancien for ancien in LEGACY_LEVELS
    ]


def restrict_modules(query, user):
    """Garde uniquement les cours que cette personne peut voir."""
    if staff(user):
        return query
    niveau = student_level(user)
    criteres = open_to_all()
    if niveau:
        criteres.append(Module.level == niveau)
    return query.filter(or_(*criteres))


def level_choices(valeur_actuelle: str = "") -> list[str]:
    """Les sept niveaux, plus la valeur actuelle si elle sort de la liste.

    Une ancienne valeur (« Licence 1 », « débutant »…) reste ainsi visible et
    modifiable au lieu de disparaître silencieusement.
    """
    niveaux = list(SCHOOL_LEVELS)
    actuel = (valeur_actuelle or "").strip()
    if actuel and actuel not in niveaux:
        niveaux.append(actuel)
    return niveaux


def module_level_choices(valeur_actuelle: str = "") -> list[tuple[str, str]]:
    """Les choix du niveau d'un cours : « Tous niveaux », puis 6ème → Terminale."""
    choix = [("", LEVEL_ALL_LABEL)] + [(niveau, niveau) for niveau in SCHOOL_LEVELS]
    actuel = (valeur_actuelle or "").strip()
    if actuel and normalize_level(actuel) == "":
        # ancienne valeur : proposée en tête pour être remplacée en connaissance de cause
        choix.insert(1, (actuel, f"{actuel} (ancien niveau)"))
    return choix
