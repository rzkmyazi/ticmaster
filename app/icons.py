# -*- coding: utf-8 -*-
"""V2.6 — Icônes des matières et des cours : emoji **ou** image envoyée.

Trois formes possibles pour la colonne `icon` :

| Valeur stockée | Affichage |
|---|---|
| `cpu`, `map`, `book`… | icône du jeu SVG de la plateforme (`#i-cpu`) |
| `🧪`, `⚽`, `🗺️`… | **emoji** affiché tel quel (texte échappé, jamais de HTML) |
| `upload` | **image envoyée** par le fondateur, conservée en base (`icon_data`) |

Pourquoi la base et pas le disque ? Sur Render le disque est effacé à chaque
déploiement. L'image est donc enregistrée dans `icon_data` (BLOB/BYTEA), comme
les photos de profil : elle survit aux mises en ligne.

Sécurité :

* seules les images réelles sont acceptées (signature binaire vérifiée) ;
* extensions limitées à PNG, JPG, JPEG, GIF, WEBP ;
* taille maximale **512 Ko** ;
* un emoji ne peut contenir ni lettre, ni chiffre, ni caractère HTML :
  `<script>` n'est donc jamais interprété, seulement refusé.
"""
from __future__ import annotations

from markupsafe import Markup, escape

#: Icônes disponibles dans le jeu SVG (`app/templates/_sprite.html`).
SPRITE_ICONS: frozenset[str] = frozenset({
    "home", "book", "books", "clipboard", "award", "chart", "file", "message", "send",
    "forward", "received", "zap", "users", "user", "bell", "grid", "layers", "shield",
    "eye", "eye-off", "key", "lock", "refresh", "settings", "download", "upload",
    "logout", "menu", "moon", "sun", "search", "plus", "edit", "trash", "x", "check",
    "check-circle", "alert", "info", "arrow-right", "arrow-left", "play", "clock",
    "target", "flag", "ban", "pause", "square", "globe", "wifi", "cpu", "sparkles",
    "code", "presentation", "mail", "history", "calendar", "filter", "trophy", "crown",
    "copy", "database", "activity", "star", "link", "external", "inbox", "sliders",
    "server", "terminal", "map", "pin", "megaphone", "shield-alert", "hourglass", "save",
    "book-open", "video", "alert-triangle",
})

#: Emojis proposés d'un clic dans le sélecteur (le fondateur peut aussi en taper un autre).
EMOJI_SUGGESTIONS: tuple[str, ...] = (
    "📚", "✏️", "📝", "🧪", "🔬", "🧮", "🧬", "⚗️",
    "🌍", "🗺️", "🏛️", "🧭", "🎨", "🎵", "🎭", "🖼️",
    "⚽", "🏀", "🏃", "🤸", "🏆", "🥇", "🗣️", "🇬🇧",
    "🇫🇷", "🔤", "💡", "🧠", "🖥️", "💻", "📱", "⌨️",
    "🔧", "⚙️", "🌱", "💰", "📊", "📈", "⚖️", "🕌",
)

#: Marqueur enregistré en base lorsqu'une image a été envoyée.
UPLOAD_MARKER = "upload"

MAX_EMOJI_CHARS = 8
MAX_IMAGE_BYTES = 512 * 1024
IMAGE_TYPES = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "gif": "image/gif",
    "webp": "image/webp",
}
IMAGE_EXTENSIONS = ("png", "jpg", "jpeg", "gif", "webp")

_FORBIDDEN = set('<>&"\'`\\')


# --------------------------------------------------------------------------- #
# Normalisation
# --------------------------------------------------------------------------- #
def clean_emoji(raw: str) -> str:
    """Retourne l'emoji valide contenu dans `raw`, ou une chaîne vide.

    On refuse tout ce qui pourrait être du HTML ou du texte quelconque : un
    emoji est fait de symboles, jamais de lettres ni de chiffres ASCII.
    """
    value = (raw or "").strip()
    if not value:
        return ""
    for char in value:
        if char in _FORBIDDEN or char.isalnum():
            return ""
        if char.isspace() and char != " ":
            return ""
    # Variation selectors (U+FE0F) et ZWJ (U+200D) ne comptent pas comme un signe
    signes = [c for c in value if c not in ("\ufe0f", "\u200d", " ")]
    if not signes or len(signes) > MAX_EMOJI_CHARS:
        return ""
    return value[:MAX_EMOJI_CHARS + 4]


def normalize_icon(raw: str, default: str = "book") -> str:
    """Transforme la saisie libre en valeur stockable (`cpu`, `🧪` ou `upload`)."""
    value = (raw or "").strip()
    if value in SPRITE_ICONS:
        return value
    emoji = clean_emoji(value)
    if emoji:
        return emoji
    return default


def read_icon_upload(file_storage) -> tuple[bytes | None, str, str]:
    """Lit une image envoyée. Retourne `(octets, mime, erreur)`."""
    if not file_storage or not file_storage.filename:
        return None, "", ""

    name = file_storage.filename
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if ext not in IMAGE_TYPES:
        return None, "", "Format d'image non pris en charge : utilisez PNG, JPG, GIF ou WEBP."

    data = file_storage.read()
    file_storage.seek(0)
    if not data:
        return None, "", "Le fichier envoyé est vide."
    if len(data) > MAX_IMAGE_BYTES:
        return None, "", "Image trop lourde : 512 Ko maximum."
    if not _looks_like_image(data):
        return None, "", "Ce fichier n'est pas une image valide."

    return data, IMAGE_TYPES[ext], ""


def _looks_like_image(data: bytes) -> bool:
    """Vérifie la signature binaire (un .php renommé en .png est refusé)."""
    head = data[:12]
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return True
    if head.startswith(b"\xff\xd8\xff"):
        return True
    if head.startswith(b"GIF87a") or head.startswith(b"GIF89a"):
        return True
    return head[:4] == b"RIFF" and head[8:12] == b"WEBP"


# --------------------------------------------------------------------------- #
# Rendu
# --------------------------------------------------------------------------- #
def icon_kind(entity) -> str:
    """`sprite`, `emoji`, `image` ou `default` pour une matière / un cours."""
    icon = (getattr(entity, "icon", "") or "").strip()
    if icon == UPLOAD_MARKER and getattr(entity, "icon_data", None):
        return "image"
    if icon in SPRITE_ICONS:
        return "sprite"
    if clean_emoji(icon):
        return "emoji"
    return "default"


def icon_svg(name: str, size: int) -> Markup:
    """Icône du jeu SVG (même balisage que la macro `icon`)."""
    return Markup(
        f'<svg class="ic" width="{int(size)}" height="{int(size)}" aria-hidden="true" '
        f'focusable="false"><use href="#i-{escape(name)}"></use></svg>'
    )


def _icon_url(entity) -> str:
    from flask import url_for

    if hasattr(entity, "subject_id"):          # Module
        return url_for("learning.module_icon_file", module_id=entity.id)
    return url_for("learning.subject_icon_file", subject_id=entity.id)


def render_icon(entity, size: int = 20, default: str = "book") -> Markup:
    """HTML sûr de l'icône d'une matière ou d'un cours."""
    size = int(size or 20)
    kind = icon_kind(entity)

    if kind == "image":
        return Markup(
            f'<img class="ic-img" src="{escape(_icon_url(entity))}" width="{size}" '
            f'height="{size}" alt="" loading="lazy" decoding="async">'
        )
    if kind == "sprite":
        return icon_svg(entity.icon, size)
    if kind == "emoji":
        return Markup(
            f'<span class="ic-emoji" style="font-size:{round(size * 0.95)}px" '
            f'aria-hidden="true">{escape(entity.icon)}</span>'
        )
    return icon_svg(default if default in SPRITE_ICONS else "book", size)
