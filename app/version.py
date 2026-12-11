# -*- coding: utf-8 -*-
"""Version et build de TIC MASTER — Aupairworld MADA.

Le fondateur l'a demandé explicitement :

> « La version restera V3.6, mais c'est le build qui augmente lors des mises à
>   jour (ex. V 3.6 build 1.005.2). »

Une seule source de vérité : ce fichier. Il est affiché dans l'espace
ACTUALITÉS et dans le pied de page public, et renvoyé par l'API de version.
"""
from __future__ import annotations

#: Version majeure/mineure du produit (ne change pas à chaque livraison).
VERSION = "3.6"

#: Numéro de build : **le seul** à incrémenter à chaque mise à jour.
BUILD = "1.054.1"

#: Date de la livraison correspondant au build.
BUILD_DATE = "2026-10-28"

#: Nom de la livraison (lisible par le fondateur).
BUILD_NAME = "Oracle : chaîne vide, booléens et santé de la base — migration B1 au complet"

#: Libellé affiché partout : « V3.6 build 1.005.2 ».
LIBELLE = f"V{VERSION} build {BUILD}"


def infos() -> dict:
    """Informations de version, prêtes pour un gabarit ou une API."""
    return {
        "version": VERSION,
        "build": BUILD,
        "libelle": LIBELLE,
        "date": BUILD_DATE,
        "nom": BUILD_NAME,
    }
