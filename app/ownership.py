# -*- coding: utf-8 -*-
"""V3.0 — Chaque professeur ne voit et ne modifie que ses propres cours.

Demande du fondateur :

> « Administrateur est aussi des professeurs, et chaque professeur a ses propres
> cours. Chaque Administrateur ne voit que ses propres cours et peuvent modifier
> que ses propres cours (Ex : un Administrateur SVT ne peut pas voir les cours
> EPS). Administrateur voit que leurs cours et leurs exercices. Modifier aussi la
> progression dans l'administrateur consiste seulement son cours et aussi dans
> les résultats des élèves seulement par rapport à ses cours, l'examen c'est
> l'examen de son cours donc éliminé ou effacé tous ce qui ne le concerne pas. »

Règles appliquées partout dans `/admin` :

* **Fondateur (super administrateur)** : il voit **tout** — c'est lui qui
  surveille l'ensemble de l'établissement.
* **Professeur (administrateur)** : il ne voit que les cours dont il est le
  **responsable** (`modules.created_by`), les leçons, ressources, exercices et
  examens de ces cours, et les résultats qui en découlent.
* Un cours sans responsable (créé avant la V3.0, ou par le fondateur) reste
  visible du **fondateur seul** ; celui-ci peut l'attribuer à un professeur
  depuis la fiche du cours (« Professeur responsable »).
* Un professeur ne peut **jamais** ouvrir la fiche, modifier, publier ou
  supprimer un cours qui n'est pas le sien : le contrôle est fait **côté
  serveur** (403), pas seulement en masquant un bouton.

Ce module ne contient que des fonctions de lecture : aucune donnée n'est
supprimée, aucun cours n'est déplacé.
"""
from __future__ import annotations

from sqlalchemy import and_, or_

from .models import Attempt, Exercise, Module, User, ROLE_ADMIN, ROLE_SUPER_ADMIN


def sees_everything(user) -> bool:
    """Le fondateur voit l'établissement entier."""
    return bool(user) and getattr(user, "role", None) == ROLE_SUPER_ADMIN


def is_professor(user) -> bool:
    return bool(user) and getattr(user, "role", None) == ROLE_ADMIN


def owned_module_ids(user) -> set[int] | None:
    """Identifiants des cours du professeur.

    ``None`` signifie « aucune limite » (fondateur). Un ensemble vide signifie
    « aucun cours » : le professeur ne voit alors aucun résultat.
    """
    if sees_everything(user):
        return None
    if user is None:
        return set()
    rows = Module.query.filter(Module.created_by == user.id).with_entities(Module.id).all()
    return {identifiant for (identifiant,) in rows}


def modules_for(user):
    """Requête des cours visibles par cette personne."""
    query = Module.query
    if sees_everything(user):
        return query
    if user is None:
        return query.filter(Module.id.is_(None))
    return query.filter(Module.created_by == user.id)


def exercise_query_for(user):
    """Requête des exercices visibles : ceux de ses cours (+ les siens sans cours)."""
    query = Exercise.query
    if sees_everything(user):
        return query
    identifiants = owned_module_ids(user) or set()
    if not identifiants:
        return query.filter(Exercise.module_id.is_(None), Exercise.created_by == user.id)
    return query.filter(or_(
        Exercise.module_id.in_(identifiants),
        and_(Exercise.module_id.is_(None), Exercise.created_by == user.id),
    ))


def attempts_for(user):
    """Requête des copies qui concernent les cours de cette personne."""
    query = Attempt.query
    if sees_everything(user):
        return query
    identifiants = owned_module_ids(user) or set()
    if not identifiants:
        return query.filter(Attempt.id.is_(None))
    return query.filter(Attempt.exercise_id.in_(
        Exercise.query.filter(Exercise.module_id.in_(identifiants)).with_entities(Exercise.id)
    ))


def can_manage_module(user, module: Module | None) -> bool:
    """Vrai si cette personne a le droit de modifier ce cours."""
    if module is None or user is None:
        return False
    if sees_everything(user):
        return True
    return module.created_by == user.id


def can_manage_exercise(user, exercise: Exercise | None) -> bool:
    """Vrai si cette personne a le droit de modifier cet exercice."""
    if exercise is None or user is None:
        return False
    if sees_everything(user):
        return True
    if exercise.module is not None:
        return can_manage_module(user, exercise.module)
    return exercise.created_by == user.id


def professors() -> list[User]:
    """Les personnes à qui le fondateur peut confier un cours."""
    return (
        User.query.filter(User.role.in_([ROLE_ADMIN, ROLE_SUPER_ADMIN]))
        .order_by(User.full_name, User.username)
        .all()
    )


def module_owner(module: Module) -> User | None:
    """Le professeur responsable d'un cours (ou None)."""
    if not module.created_by:
        return None
    return User.query.filter(User.id == module.created_by).first()


def owner_label(module: Module) -> str:
    """Nom du professeur responsable, ou « Non attribué »."""
    personne = module_owner(module)
    if personne is None:
        return "Non attribué"
    return personne.full_name or personne.username
