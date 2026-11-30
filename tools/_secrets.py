# -*- coding: utf-8 -*-
"""TIC MASTER — lecture des secrets pour les outils de vérification.

Pourquoi ce module : aucun mot de passe ne doit être écrit dans un fichier
versionné. Le dépôt GitHub est **public** ; un mot de passe en clair dans
`tools/verify.py` est un mot de passe publié.

Ordre de recherche, du plus prioritaire au moins prioritaire :

1. la variable d'environnement (`SUPER_PASSWORD`, `SUPER_ADMIN_PASSWORD`…) ;
2. le fichier `.env` à la racine du dépôt (ignoré par Git, jamais déployé) ;
3. aucune valeur : l'outil s'arrête avec un message clair, jamais un secret
   de repli.

Exemple :
    from _secrets import mot_de_passe_fondateur
    SUPER = (os.environ.get("SUPER_USER", "Aupairworld Mada"), mot_de_passe_fondateur(obligatoire=True))
"""
from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER_ENV = RACINE / ".env"


def _lire_env(cle: str) -> str:
    """Lit une clé dans le fichier .env, sans jamais l'afficher."""
    if not FICHIER_ENV.exists():
        return ""
    try:
        for ligne in FICHIER_ENV.read_text(encoding="utf-8", errors="ignore").splitlines():
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#") or "=" not in ligne:
                continue
            nom, valeur = ligne.split("=", 1)
            if nom.strip() == cle:
                return valeur.strip().strip('"').strip("'")
    except OSError:
        return ""
    return ""


def secret(cle: str, defaut: str = "") -> str:
    """Variable d'environnement, puis .env, puis la valeur par défaut fournie."""
    import os

    valeur = os.environ.get(cle) or _lire_env(cle) or defaut
    return valeur.strip()


def mot_de_passe_fondateur(obligatoire: bool = False) -> str:
    """Mot de passe du compte SUPER ADMIN, ou une chaîne vide.

    Avec ``obligatoire=True``, s'arrête proprement en expliquant quoi faire
    plutôt que de laisser l'outil échouer à mi-parcours.
    """
    valeur = secret("SUPER_PASSWORD") or secret("SUPER_ADMIN_PASSWORD")
    if valeur:
        return valeur
    if obligatoire:
        raise SystemExit(
            "✘ Mot de passe du fondateur absent.\n"
            "  Définissez-le de l'une de ces deux façons :\n"
            "    SUPER_PASSWORD='…' python3 tools/verify.py\n"
            "    ou ajoutez SUPER_ADMIN_PASSWORD=… dans le fichier .env (ignoré par Git).\n"
            "  Il n'existe volontairement aucune valeur de repli dans le code :\n"
            "  ce dépôt est public."
        )
    return ""
