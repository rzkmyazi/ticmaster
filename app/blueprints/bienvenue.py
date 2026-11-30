# -*- coding: utf-8 -*-
"""Page de bienvenue — l'affiche personnalisée affichée avant le tableau de bord.

Demande du propriétaire (11/11/2026, puis mise à jour premium le même jour) :
trois affiches ont été dessinées une par rôle ; la page doit les afficher
**en grand**, avec le bouton « Continuer » posé sur l'image, puis conduire
chacun à son espace.

Ce que fait ce module, et rien d'autre :

* il choisit l'affiche du rôle **côté serveur** (`g.user.role`), jamais depuis
  l'URL ni depuis le navigateur ;
* il donne la géométrie exacte de la pastille « Continuer » déjà dessinée dans
  l'image (mesurée au pixel), pour que le bouton cliquable se pose pile dessus ;
* il calcule la destination du rôle, en refusant tout `?next=` qui sortirait du
  périmètre autorisé.

Aucune écriture en base : la page ne consulte ni ne modifie quoi que ce soit.
"""
from __future__ import annotations

from flask import Blueprint, g, redirect, render_template, request, url_for

from ..models import ROLE_SUPER_ADMIN
from ..security.core import log_audit, login_required

bp = Blueprint("bienvenue", __name__)


# ---------------------------------------------------------------------------
# Les affiches. Les pourcentages viennent de la mesure des trois images :
# ce sont les bords de la pastille « Continuer » telle qu'elle est dessinée,
# en proportion de la largeur et de la hauteur de l'affiche.
# ---------------------------------------------------------------------------
AFFICHES = {
    "user": {
        "image": "etudiants",
        "largeur": 1066,
        "hauteur": 1842,
        # texte de l'affiche, mot pour mot — il est aussi lu par les lecteurs d'écran
        "salutation": "Bienvenue",
        "titre": "Chers Étudiants",
        "message": ("Bienvenue chers étudiants dans la nouvelle plateforme d'éducation. "
                    "On sera ravis de vous trouver parmi nous."),
        "signature": "Apprendre • Progresser • Réussir",
        "role_libelle": "Étudiant",
        "etiquette": "Espace élève",
        "bouton": {"gauche": 28.14, "haut": 80.35, "largeur": 45.50, "hauteur": 7.00},
        "lueur": "37, 99, 235",
        "destination": "user.dashboard",
    },
    "admin": {
        "image": "professeurs",
        "largeur": 1074,
        "hauteur": 1842,
        "salutation": "Bienvenue",
        "titre": "Chers Professeurs",
        "message": ("Bienvenue chers professeurs dans l'espace d'administration de TIC MASTER, "
                    "nous sommes heureux de vous accueillir."),
        "signature": "Enseigner • Accompagner • Inspirer",
        "role_libelle": "Professeur",
        "etiquette": "Espace enseignant",
        "bouton": {"gauche": 29.98, "haut": 80.35, "largeur": 44.69, "hauteur": 7.00},
        "lueur": "37, 99, 235",
        "destination": "admin.dashboard",
    },
    "super_admin": {
        "image": "super-administrateur",
        "largeur": 1124,
        "hauteur": 1842,
        "salutation": "Bienvenue",
        "titre": "Chers Super Administrateur",
        "message": ("Bienvenue dans votre espace privilégié. Vous disposez des commandes nécessaires "
                    "pour gérer et faire évoluer TIC MASTER."),
        "signature": "Contrôler • Décider • Innover",
        "role_libelle": "Super Administrateur",
        "etiquette": "Espace fondateur",
        "bouton": {"gauche": 30.34, "haut": 80.40, "largeur": 42.35, "hauteur": 6.95},
        "lueur": "124, 58, 237",          # violet de l'affiche du fondateur
        "destination": "admin.dashboard",
    },
}


def affiche_pour(user) -> dict:
    """L'affiche du rôle — le rôle vient de la session, jamais de l'URL."""
    if user is None:
        return AFFICHES["user"]
    if getattr(user, "role", "") == ROLE_SUPER_ADMIN:
        return AFFICHES["super_admin"]
    if getattr(user, "is_admin", False):
        return AFFICHES["admin"]
    return AFFICHES["user"]


def destination_par_defaut(user) -> str:
    """Où l'on atterrit après l'affiche de bienvenue.

    Build 1.035.0 — le fondateur a demandé que **l'actualité** s'ouvre en
    premier et non le tableau de bord ; celui-ci reste accessible par le menu
    de l'espace (aucune porte n'a été fermée).
    """
    return url_for("actualites.index")


def lien_connexion(user, *_args, **_kwargs) -> str:
    """Cible de redirection après une connexion réussie (appelée par `auth`)."""
    return url_for("bienvenue.accueil")


@bp.route("/bienvenue")
@login_required
def accueil():
    """L'affiche du rôle, une fois par connexion (et sur demande, `?revoir=1`).

    Aucun paramètre d'URL n'influence la destination : le bouton « Continuer »
    renvoie vers `bienvenue.continuer`, qui choisit l'espace **côté serveur**.
    """
    user = g.user
    return render_template(
        "bienvenue/index.html",
        affiche=affiche_pour(user),
        nom=(user.full_name or user.username or "").strip(),
        cible=destination_par_defaut(user),      # seulement pour précharger la page
        revoir=request.args.get("revoir") in ("1", "oui", "true"),
    )


@bp.route("/bienvenue/continuer")
@login_required
def continuer():
    """Le bouton « Continuer » : la destination est décidée ici, et nulle part ailleurs.

    Build 1.023.0 — le bouton ne portait plus une URL calculée au rendu
    (`?next=` pouvait la déplacer) : il passe par cette route, qui lit le rôle
    dans la session, ouvre l'espace correspondant et **journalise** le passage.
    Un élève ne peut donc pas atterrir ailleurs que dans son espace, et un
    administrateur dans l'administration — quel que soit le lien utilisé.
    """
    user = g.user
    destination = destination_par_defaut(user)
    log_audit("bienvenue.continuer", target=destination, details=f"rôle={user.role}", actor=user)
    return redirect(destination)
