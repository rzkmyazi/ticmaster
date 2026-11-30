# -*- coding: utf-8 -*-
"""V3.3 build 01 — Qui peut écrire à qui, et qui peut voir qui.

Règle voulue par le fondateur (30/10/2026) :

> « comme avant seule les même classe peuvent envoyer des messages, les autres
>   ne peuvent pas voir. Sauf dans le salon Global que tous le monde peut
>   discuter sans restriction »

Autrement dit :

* un **élève** n'écrit qu'aux élèves de **sa classe** — même niveau scolaire
  (6ème → Terminale) et même groupe de classe — et ne voit qu'eux dans la
  messagerie et dans « Utilisateurs en ligne » ;
* les **professeurs** et le **fondateur** écrivent à tout le monde : ils doivent
  pouvoir répondre à un élève (c'est aussi ce que propose le bouton
  « Répondre au professeur en privé ») ;
* le **salon général** reste ouvert à tous, sans restriction.

Deux comptes dont la classe n'est pas encore renseignée (ni niveau ni groupe)
forment la même classe « à compléter » : tant que l'administration n'a pas rempli
les fiches, la messagerie reste utilisable, comme avant la V3.3.

Ce module ne dépend que de `models` : il est utilisé par la messagerie
(`blueprints/social.py`), par « Utilisateurs en ligne » et par les gabarits.
"""
from __future__ import annotations

from datetime import timedelta

from .models import ROLE_USER, STATUS_ACTIVE, User, normalize_level, utcnow

#: Au-delà de cette durée sans activité, un compte n'est plus « en ligne ».
DEFAULT_ONLINE_SECONDS = 120


def staff(user) -> bool:
    """Professeur ou fondateur : il écrit à tout le monde."""
    return bool(user) and bool(getattr(user, "is_admin", False))


def niveau_scolaire(user) -> str:
    """Le niveau scolaire reconnu (6ème → Terminale), sinon ``""``."""
    return normalize_level(getattr(user, "study_level", ""))


def groupe(user) -> int:
    """Le numéro de groupe de classe (1 → 99), 0 s'il n'est pas renseigné."""
    try:
        valeur = int(getattr(user, "class_group", 0) or 0)
    except (TypeError, ValueError):
        return 0
    return valeur


def cle_classe(user) -> tuple[str, int]:
    """L'identité de la classe d'un élève : (niveau, groupe)."""
    return (niveau_scolaire(user), groupe(user))


def etiquette_classe(user) -> str:
    """« Terminale · Groupe 3 », « Terminale », « Classe non renseignée »…"""
    niveau = niveau_scolaire(user)
    num = groupe(user)
    if niveau and num:
        return f"{niveau} · Groupe {num}"
    if niveau:
        return niveau
    if num:
        return f"Groupe {num}"
    return "Classe non renseignée"


def meme_classe(a, b) -> bool:
    """Deux élèves sont-ils dans la même classe ?"""
    if not a or not b:
        return False
    return cle_classe(a) == cle_classe(b)


def peut_ecrire(a, b) -> bool:
    """Cette personne peut-elle écrire en privé à cette autre personne ?

    * le personnel écrit à tout le monde (et reçoit de tout le monde) ;
    * un élève écrit aux élèves de sa classe seulement.
    """
    if not a or not b:
        return False
    if a.id == b.id:
        return False
    if staff(a) or staff(b):
        return True
    if getattr(b, "role", "") != ROLE_USER:
        return True                       # écrire au personnel : toujours possible
    return meme_classe(a, b)


def personnes_visibles(user, limite: int = 1000) -> list:
    """Les personnes que `user` peut joindre — les seules qu'il voit.

    Le personnel voit tout le monde ; un élève voit les élèves de sa classe et
    le personnel (professeurs, fondateur). Les comptes fermés sont exclus.
    """
    if not user:
        return []
    rows = (
        User.query.filter(User.status == STATUS_ACTIVE)
        .order_by(User.full_name.asc(), User.username.asc())
        .limit(limite)
        .all()
    )
    return [autre for autre in rows if autre.id != user.id and peut_ecrire(user, autre)]


def en_ligne(user, fenetre: int = DEFAULT_ONLINE_SECONDS) -> bool:
    """Ce compte a-t-il donné signe de vie dans la fenêtre de présence ?"""
    dernier = getattr(user, "last_seen_at", None)
    if not dernier:
        return False
    return dernier >= utcnow() - timedelta(seconds=int(fenetre or DEFAULT_ONLINE_SECONDS))


def trier_en_ligne_d_abord(personnes, fenetre: int = DEFAULT_ONLINE_SECONDS) -> list:
    """Les personnes en ligne d'abord, puis les autres (ordre alphabétique gardé)."""
    connectes = [p for p in personnes if en_ligne(p, fenetre)]
    absents = [p for p in personnes if not en_ligne(p, fenetre)]
    return connectes + absents
