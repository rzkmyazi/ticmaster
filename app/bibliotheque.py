# -*- coding: utf-8 -*-
"""BIBLIOTHÈQUE NUMÉRIQUE — règles métier (build 1.009.0).

La bibliothèque est un catalogue de ressources pédagogiques : fiches, PDF,
vidéos, images, liens. Deux principes non négociables, hérités des phases
précédentes :

1. **rien n'est fictif** : une fiche décrit un fichier réellement déposé ou
   une adresse réellement saisie, et les compteurs sont ceux des téléchargements
   effectués ;
2. **un fichier n'est jamais servi publiquement** : il passe par une route qui
   vérifie les droits, et il est toujours renvoyé en pièce jointe (jamais
   interprété par le navigateur), ce qui neutralise les fichiers piégés.

Les formats actifs (SVG, HTML) sont refusés : ils peuvent contenir du script.
"""
from __future__ import annotations

import secrets
from pathlib import Path
from urllib.parse import urlparse

from flask import current_app

from .extensions import db
from .levels import OPEN_LEVELS
from .models import (
    EXTENSIONS_BIBLIOTHEQUE, LEGACY_LEVELS, TAILLE_MAX_BIBLIOTHEQUE, TYPES_RESSOURCE,
    LibraryItem, Module,
)
from .ownership import owned_module_ids, sees_everything

#: Sous-dossier de `UPLOAD_FOLDER` réservé aux fichiers de la bibliothèque.
DOSSIER = "bibliotheque"

#: Types qui exigent un fichier joint / ceux qui exigent une adresse.
TYPES_FICHIER = ("pdf", "document", "image", "video", "audio")


# ---------------------------------------------------------------------------
# Catalogue
# ---------------------------------------------------------------------------
def ressources_visibles(user, inclure_brouillons: bool = False):
    """Ressources que cette personne peut consulter.

    * élève : uniquement les fiches **publiées** ;
    * professeur : les fiches publiées + les siennes (même en brouillon) ;
    * fondateur : tout.
    """
    requete = LibraryItem.query
    if user is None:
        return requete.filter(LibraryItem.status == "publie")
    if sees_everything(user):
        return requete                      # le fondateur voit tout
    if inclure_brouillons:
        # Un professeur voit les ressources publiées et **ses** brouillons,
        # jamais ceux d'un collègue.
        return requete.filter(
            db.or_(LibraryItem.status == "publie",
                   LibraryItem.created_by == user.id)
        )
    return requete.filter(LibraryItem.status == "publie")


def peut_voir(user, item: LibraryItem) -> bool:
    if item.est_publie:
        return True
    if user is None:
        return False
    return sees_everything(user) or item.created_by == user.id


def peut_gerer(user, item: LibraryItem | None = None) -> bool:
    """Qui peut créer / modifier / dépublier."""
    if user is None:
        return False
    if sees_everything(user):
        return True
    if item is None:
        return True                      # un professeur peut créer une fiche
    return item.created_by == user.id


def filtrer(requete, q: str = "", matiere: str = "", niveau: str = "",
            type_: str = "", niveau_eleve: str = ""):
    """Applique les filtres de l'écran public, sans jamais casser la requête."""
    if niveau_eleve:
        # L'élève ne voit que les ressources de son niveau et celles ouvertes à tous.
        requete = requete.filter(
            db.or_(LibraryItem.level.in_(OPEN_VALUES), LibraryItem.level == niveau_eleve)
        )
    if q:
        motif = f"%{q.strip()}%"
        requete = requete.filter(
            db.or_(LibraryItem.title.ilike(motif),
                   LibraryItem.summary.ilike(motif),
                   LibraryItem.tags.ilike(motif))
        )
    if matiere:
        requete = requete.filter(LibraryItem.subject_id == matiere)
    if niveau:
        requete = requete.filter(LibraryItem.level == niveau)
    if type_:
        requete = requete.filter(LibraryItem.kind == type_)
    return requete


#: Valeurs de niveau qui signifient « tous les élèves » (vide + anciennes).
OPEN_VALUES = tuple(v for v in OPEN_LEVELS if isinstance(v, str)) + tuple(LEGACY_LEVELS)
OPEN_VALUES = tuple(sorted(set(OPEN_VALUES)))


# ---------------------------------------------------------------------------
# Fichiers
# ---------------------------------------------------------------------------
def _dossier() -> Path:
    chemin = Path(current_app.config["UPLOAD_FOLDER"]) / DOSSIER
    chemin.mkdir(parents=True, exist_ok=True)
    return chemin


def type_depuis_extension(extension: str) -> str:
    extension = (extension or "").lower()
    if extension == "pdf":
        return "pdf"
    if extension in {"png", "jpg", "jpeg", "webp", "gif"}:
        return "image"
    if extension in {"mp4", "webm"}:
        return "video"
    if extension in {"mp3", "ogg", "wav"}:
        return "audio"
    return "document"


def enregistrer_fichier(fichier) -> tuple[str, str, int, str, str]:
    """Valide et range un fichier. Retourne (stocké, nom, taille, mime, erreur)."""
    nom = (fichier.filename or "").strip()
    extension = nom.rsplit(".", 1)[-1].lower() if "." in nom else ""
    if extension not in EXTENSIONS_BIBLIOTHEQUE:
        autorisees = ", ".join(sorted(EXTENSIONS_BIBLIOTHEQUE))
        return "", "", 0, "", (
            f"Format non accepté ({extension or 'inconnu'}). "
            f"Formats acceptés : {autorisees}."
        )

    stocke = f"{secrets.token_hex(16)}.{extension}"
    cible = _dossier() / stocke
    fichier.save(cible)
    taille = cible.stat().st_size
    if taille == 0:
        cible.unlink(missing_ok=True)
        return "", "", 0, "", "Le fichier envoyé est vide."
    if taille > TAILLE_MAX_BIBLIOTHEQUE:
        cible.unlink(missing_ok=True)
        return "", "", 0, "", "Fichier trop volumineux (25 Mo maximum)."
    return stocke, nom[:255], taille, (fichier.mimetype or "")[:100], ""


def chemin_fichier(item: LibraryItem):
    """Chemin disque du fichier, ou None. Refuse toute remontée de répertoire."""
    if not item or not item.file_stored:
        return None
    nom = item.file_stored
    if "/" in nom or "\\" in nom or ".." in nom:
        return None
    chemin = _dossier() / nom
    return chemin if chemin.exists() else None


def supprimer_fichier(nom_stocke: str | None) -> None:
    if not nom_stocke or "/" in nom_stocke or "\\" in nom_stocke or ".." in nom_stocke:
        return
    try:
        (_dossier() / nom_stocke).unlink(missing_ok=True)
    except OSError:  # pragma: no cover - disque indisponible
        current_app.logger.warning("Fichier de bibliothèque non supprimé : %s", nom_stocke)


# ---------------------------------------------------------------------------
# Validation des adresses et des champs
# ---------------------------------------------------------------------------
def adresse_valide(url: str) -> tuple[bool, str]:
    """N'accepte que http/https : ni `javascript:`, ni `file:`, ni données inline."""
    url = (url or "").strip()
    if not url:
        return True, ""                       # champ facultatif
    if len(url) > 500:
        return False, "L'adresse est trop longue (500 caractères maximum)."
    analyse = urlparse(url)
    if analyse.scheme not in ("http", "https"):
        return False, "L'adresse doit commencer par http:// ou https://."
    if not analyse.netloc or "." not in analyse.netloc:
        return False, "L'adresse ne semble pas valide (domaine manquant)."
    return True, ""


def minutes_depuis_heure(valeur: str) -> int | None:
    """« 08:30 » → 510. Accepte aussi « 8h30 » et « 8:30 »."""
    if not valeur:
        return None
    texte = valeur.strip().lower().replace("h", ":")
    if ":" not in texte:
        return None
    heures, _, minutes = texte.partition(":")
    try:
        h, m = int(heures), int(minutes or 0)
    except ValueError:
        return None
    if not (0 <= h <= 23 and 0 <= m <= 59):
        return None
    return h * 60 + m


def libelle_minutes(minutes: int) -> str:
    return f"{minutes // 60:02d}h{minutes % 60:02d}"


def types_disponibles() -> dict:
    return TYPES_RESSOURCE


def modules_pour(user) -> list[Module]:
    """Cours auxquels rattacher une ressource (ceux que la personne gère)."""
    requete = Module.query.filter(Module.status != "archive")
    ids = owned_module_ids(user)
    if ids is not None:
        requete = requete.filter(Module.id.in_(ids or [-1]))
    return requete.order_by(Module.order_index).all()
