# -*- coding: utf-8 -*-
"""Pièces jointes de la messagerie (V3.3 build 03).

Le fondateur a demandé : « Dans la message privé, on peut joindre des fichiers
et des images, on peut aussi envoyer des gifts. Mais dans le salon Général on
ne peut pas joindre un fichier ou gift, mais on peut envoyer des autocollants. »

Et pour la taille : « 2 Mo à 10 Mo. Quand il y a supérieur à 5 Mo effacer
définitivement après 1h. »

Règles tenues ici, côté serveur (jamais dans le navigateur) :

* **Messages privés** : image, fichier, GIF, cadeau.
* **Salon général** : autocollant seulement — aucune pièce jointe, aucun cadeau.
* Taille maximale **10 Mo** par pièce jointe (au-delà : refus).
* Une pièce jointe **supérieure à 5 Mo** est effacée définitivement **une heure**
  après l'envoi : seuls le nom, la taille et une phrase explicative restent.
* Le fichier vit **en base** (pas de dossier partagé à sauvegarder) : il suit
  donc les sauvegardes et fonctionne à l'identique sur PythonAnywhere et Render.
"""
from __future__ import annotations

import os

from datetime import timedelta

from flask import Blueprint, abort, current_app, g, jsonify, redirect, send_file, url_for
from sqlalchemy import or_

from .extensions import db
from .models import (
    ATTACHMENT_BIG_BYTES, ATTACHMENT_BIG_TTL_MINUTES, GIFS, GIFTS, Message, STICKERS, utcnow,
)
from .security.core import login_required

#: Extensions acceptées pour un « fichier » (documents de cours, archives).
DOC_EXTENSIONS = {
    "pdf": "application/pdf",
    "doc": "application/msword",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "ppt": "application/vnd.ms-powerpoint",
    "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "xls": "application/vnd.ms-excel",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "txt": "text/plain",
    "csv": "text/csv",
    "zip": "application/zip",
}
IMAGE_EXTENSIONS = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
                    "gif": "image/gif", "webp": "image/webp"}

#: Signature binaire des images : un .php renommé en .png est refusé.
IMAGE_MAGIC = (b"\x89PNG", b"\xff\xd8\xff", b"GIF87a", b"GIF89a", b"BM")
PDF_MAGIC = (b"%PDF", b"PK\x03\x04", b"\xd0\xcf\x11\xe0")
ZIP_MAGIC = b"PK\x03\x04"


def max_bytes() -> int:
    """Taille maximale d'une pièce jointe (réglable par l'administrateur)."""
    return int(current_app.config.get("MESSAGE_ATTACHMENT_MAX_MB", 10)) * 1024 * 1024


def attachment_ttl_minutes(size: int) -> int:
    """0 = conservée ; sinon durée de vie en minutes (> 5 Mo : une heure)."""
    return ATTACHMENT_BIG_TTL_MINUTES if size > ATTACHMENT_BIG_BYTES else 0


def _extension(name: str) -> str:
    return name.rsplit(".", 1)[-1].lower() if "." in name else ""


def _looks_like(data: bytes, kind: str, extension: str) -> bool:
    """Contrôle de signature : on ne se fie jamais à l'extension seule."""
    if kind == "image":
        return any(data.startswith(sig) for sig in IMAGE_MAGIC) or (
            data[:4] == b"RIFF" and data[8:12] == b"WEBP")
    if extension == "pdf":
        return data.startswith(PDF_MAGIC[0])
    if extension in ("zip", "docx", "pptx", "xlsx"):
        return data.startswith(ZIP_MAGIC)
    if extension in ("doc", "ppt", "xls"):
        return data.startswith(PDF_MAGIC[2])
    if extension in ("txt", "csv"):
        return True                      # texte : aucune signature fiable
    return False


def store(file_storage) -> tuple[dict | None, str]:
    """Prépare une pièce jointe. Retourne (champs du message, message d'erreur)."""
    if file_storage is None or not getattr(file_storage, "filename", ""):
        return None, "Aucun fichier reçu."

    # Build 1.034.0 — un nom de fichier fourni par le navigateur ne doit jamais
    # contenir de chemin (« ../../etc/passwd.txt ») : on ne garde que le nom.
    nom = os.path.basename((file_storage.filename or "").replace("\\", "/")).strip()[:160]
    if not nom or nom in (".", ".."):
        nom = "fichier"
    extension = _extension(nom)
    data = file_storage.read()            # le fichier reste en mémoire (10 Mo max)
    taille = len(data)
    if not taille:
        return None, "Le fichier est vide."
    if taille > max_bytes():
        return None, (f"Fichier trop lourd : {taille // (1024 * 1024) + 1} Mo. "
                      f"La limite est de {max_bytes() // (1024 * 1024)} Mo.")

    if extension in IMAGE_EXTENSIONS:
        if not _looks_like(data, "image", extension):
            return None, "Ce fichier n'est pas une image valide."
        kind, mime = "image", IMAGE_EXTENSIONS[extension]
    elif extension in DOC_EXTENSIONS:
        if not _looks_like(data, "fichier", extension):
            return None, "Ce fichier ne correspond pas à son extension."
        kind, mime = "fichier", DOC_EXTENSIONS[extension]
    else:
        return None, ("Format non autorisé. Acceptés : images (png, jpg, gif, webp) "
                      "et documents (pdf, doc, docx, ppt, pptx, xls, xlsx, txt, csv, zip).")

    ttl = attachment_ttl_minutes(taille)
    return {
        "attachment_kind": kind,
        "attachment_name": nom,
        "attachment_mime": mime,
        "attachment_size": taille,
        "attachment_data": data,
        "attachment_expires_at": utcnow() + timedelta(minutes=ttl) if ttl else None,
    }, ""


def public_payload(message: Message) -> dict:
    """Forme JSON de la pièce jointe, du GIF, du cadeau ou de l'autocollant."""
    expired = (message.attachment_expires_at is not None
               and message.attachment_expires_at <= utcnow())
    attachment = None
    if message.attachment_kind:
        attachment = {
            "kind": message.attachment_kind,
            "name": message.attachment_name or "",
            "mime": message.attachment_mime or "",
            "size": message.attachment_size or 0,
            "size_label": size_label(message.attachment_size or 0),
            "url": None if expired else url_for("attachments.download", message_id=message.id),
            "expired": expired,
            "ttl_minutes": attachment_ttl_minutes(message.attachment_size or 0),
        }
    gif = message.attachment_kind == "gif"
    return {
        "attachment": attachment,
        "gif": url_for("static", filename=f"img/gifs/{message.attachment_name}.gif")
        if gif and not expired and message.attachment_name in GIFS else None,
        "sticker": ({"key": message.sticker, "emoji": STICKERS.get(message.sticker, "")}
                    if message.sticker in STICKERS else None),
        "gift": ({"key": message.gift, "emoji": GIFTS[message.gift][0],
                  "label": GIFTS[message.gift][1]}
                 if message.gift in GIFTS else None),
    }


def size_label(size: int) -> str:
    """« 820 Ko » / « 3,4 Mo » — lisible sur un téléphone."""
    if size < 1024:
        return f"{size} o"
    if size < 1024 * 1024:
        return f"{size / 1024:.0f} Ko"
    return f"{size / (1024 * 1024):.1f} Mo".replace(".", ",")


def store_gif(key: str) -> dict | None:
    """Un GIF de la bibliothèque intégrée devient une « pièce jointe » image."""
    if key not in GIFS:
        return None
    from pathlib import Path
    chemin = Path(current_app.root_path) / "static" / "img" / "gifs" / f"{key}.gif"
    try:
        data = chemin.read_bytes()
    except OSError:
        return None
    return {
        "attachment_kind": "gif",
        "attachment_name": key,           # la clé, pas un chemin : rien à échapper
        "attachment_mime": "image/gif",
        "attachment_size": len(data),
        "attachment_data": data,
        "attachment_expires_at": None,    # un GIF de la bibliothèque reste affiché
    }


def purge_expired() -> int:
    """Efface définitivement les pièces jointes arrivées à échéance.

    Appelée à chaque ouverture de la messagerie : une seule requête indexée,
    et seulement sur les messages qui portent encore des octets. Le texte du
    message et son auteur sont conservés — aucune ligne n'est supprimée.
    """
    maintenant = utcnow()
    lignes = (Message.query
              .filter(Message.attachment_data.isnot(None))
              .filter(or_(Message.attachment_expires_at <= maintenant,
                          Message.attachment_expires_at.is_(None)))
              .filter(Message.attachment_expires_at.isnot(None))
              .limit(200).all())
    effaces = 0
    for message in lignes:
        message.attachment_data = None
        message.body = ((message.body or "").strip() + " ").strip()
        effaces += 1
    if effaces:
        db.session.commit()
    return effaces


# ---------------------------------------------------------------------------
# Téléchargement
# ---------------------------------------------------------------------------
bp = Blueprint("attachments", __name__)


@bp.route("/messages/<int:message_id>/piece-jointe")
@login_required
def download(message_id: int):
    """Sert la pièce jointe — uniquement à qui a le droit de lire le salon."""
    from .blueprints.social import _can_access_room   # import différé : évite un cycle

    message = db.session.get(Message, message_id) or abort(404)
    if message.deleted or not message.attachment_kind or not message.attachment_data:
        abort(404)
    if not _can_access_room(g.user, message.room):
        abort(403)
    if message.attachment_expires_at and message.attachment_expires_at <= utcnow():
        abort(410)                                     # parti, comme annoncé

    inline = message.attachment_kind in ("image", "gif")
    nom = message.attachment_name or "piece-jointe"
    if inline and message.attachment_kind == "image":
        nom = nom if "." in nom else nom + ".png"
    import io
    reponse = send_file(
        io.BytesIO(message.attachment_data),
        mimetype=message.attachment_mime or "application/octet-stream",
        as_attachment=not inline,
        download_name=nom,
        max_age=300,
    )
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    # Une image peut s'afficher dans la page ; un document ne s'exécute jamais.
    reponse.headers["Content-Security-Policy"] = "default-src 'none'; img-src 'self' data:; sandbox"
    return reponse
