# -*- coding: utf-8 -*-
"""ÉVÉNEMENTS VISUELS GLOBAUX — « GLOBAL THEME EVENTS » · TIC MASTER Aupairworld MADA.

Le fondateur active un **univers graphique** pour toute la plateforme, le temps
d'une période (ou sans limite). Toutes les pages — accueil public, connexion,
tableaux de bord, cours, exercices, bulletins, battle, messages, actualités,
profil, administration — changent d'apparence en même temps, sur tous les
appareils, sans redéploiement et sans toucher au code des pages.

Comment ça marche
-----------------
Le design de TIC MASTER repose sur des **jetons CSS** (`app/static/css/app.css`) :
`--bg`, `--surface`, `--text`, `--accent`, `--grad`, `--line`, `--radius`…
Chaque thème n'est donc qu'un **jeu de valeurs** injecté sur `<html>` ; AUCUNE
page n'est dupliquée ni réécrite. Les effets décoratifs (neige, étoiles, néons)
vivent dans un fichier CSS propre au thème, chargé **uniquement** quand il est
actif.

Ce module ne contient que de la logique : catalogue des univers, lecture de
l'état, résolution du thème à appliquer (programmation comprise), écriture des
personnalisations. Les routes sont dans `app/blueprints/evenements.py`.
"""
from __future__ import annotations

import copy
import json
import re
from datetime import datetime, timedelta

from flask import current_app, g, has_app_context, has_request_context, request

from .extensions import db
from .models import Setting, VisualAsset, VisualTheme, utcnow

# ---------------------------------------------------------------------------
# 1. Catalogue livré
# ---------------------------------------------------------------------------
#: Nom de jeton → variable CSS. Une valeur `None` n'est jamais écrite.
TOKENS = {
    "bg": "--bg",
    "bg_2": "--bg-2",
    "surface": "--surface",
    "surface_solid": "--surface-solid",
    "surface_2": "--surface-2",
    "surface_3": "--surface-3",
    "line": "--line",
    "line_strong": "--line-strong",
    "text": "--text",
    "text_2": "--text-2",
    "text_3": "--text-3",
    "accent": "--accent",
    "accent_2": "--accent-2",
    "accent_soft": "--accent-soft",
    "glow": "--glow",
    "grad": "--grad",
    "grad_soft": "--grad-soft",
    "header_bg": "--header-bg",
    "sidebar_bg": "--sidebar-bg",
    "ambient": "--ambient",
    "brand_by": "--brand-by",
    "on_accent": "--on-accent",
    "font": "--font",
    "radius": "--radius",
    "radius_sm": "--radius-sm",
    "radius_lg": "--radius-lg",
    "shadow": "--shadow",
    "shadow_sm": "--shadow-sm",
    "shadow_lg": "--shadow-lg",
}

#: Couleurs modifiables depuis l'interface (les autres jetons suivent).
COLOR_FIELDS = ("accent", "accent_2", "bg", "surface_solid", "text", "on_accent")
#: Clés de couleur proposées au formulaire de personnalisation.
CUSTOM_COLORS = {
    "accent": "Couleur principale",
    "accent_2": "Couleur secondaire",
    "grad_start": "Couleur des boutons",
    "bg": "Arrière-plan",
    "text": "Couleur du texte",
}

#: Fontes proposées — uniquement des familles déjà présentes sur les appareils
#: (aucun téléchargement, aucun appel réseau, respect de la CSP).
FONT_CHOICES = {
    "moderne": ("Moderne (Segoe UI / Inter)", "\"Segoe UI\", Inter, system-ui, -apple-system, \"Helvetica Neue\", Roboto, Arial, sans-serif"),
    "lisible": ("Très lisible (Verdana)", "Verdana, Geneva, \"DejaVu Sans\", Tahoma, sans-serif"),
    "serif": ("Serif élégante (Georgia)", "Georgia, \"Times New Roman\", \"DejaVu Serif\", serif"),
    "technique": ("Technique (monospace)", "ui-monospace, \"SF Mono\", \"Cascadia Code\", Consolas, \"DejaVu Sans Mono\", monospace"),
    "compacte": ("Compacte (Trebuchet MS)", "\"Trebuchet MS\", \"Segoe UI\", Tahoma, sans-serif"),
}
DEFAULT_FONT = "moderne"

#: Rayons proposés (bordure des cartes et des boutons).
RADIUS_CHOICES = {"net": 8, "doux": 14, "arrondi": 20, "premium": 26}
DEFAULT_RADIUS = "doux"

#: Intensité des ombres.
SHADOW_CHOICES = {"discret": 0.7, "normal": 1.0, "marque": 1.45}
DEFAULT_SHADOW = "normal"

#: Opacité par défaut d'une image de fond téléversée.
DEFAULT_BG_OPACITY = 26


def _palette(base: dict) -> dict:
    return {cle: base[cle] for cle in TOKENS if base.get(cle)}


BUILTIN_THEMES: dict[str, dict] = {
    # ------------------------------------------------------------------ 🚀
    "futuristic": {
        "key": "futuristic",
        "name": "FUTURISTIC MODE",
        "emoji": "🚀",
        "tagline": "Néons, hologrammes, réseaux",
        "description": (
            "Une interface technologique : cyan et bleu électrique, halos "
            "lumineux, grille numérique en arrière-plan et balayage holographique."
        ),
        "effects": "events/futuristic.css",
        "banner": {
            "title": "TIC MASTER — FUTURISTIC MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#04070f",
            "bg_2": "#060d1b",
            "surface": "rgba(8, 22, 40, .80)",
            "surface_solid": "#081628",
            "surface_2": "rgba(10, 28, 50, .72)",
            "surface_3": "rgba(56, 189, 248, .07)",
            "line": "rgba(56, 189, 248, .20)",
            "line_strong": "rgba(56, 189, 248, .38)",
            "text": "#e8f7ff",
            "text_2": "#9ed4ef",
            "text_3": "#6d92ad",
            "accent": "#22d3ee",
            "accent_2": "#7dd3fc",
            "accent_soft": "rgba(34, 211, 238, .13)",
            "glow": "rgba(34, 211, 238, .45)",
            "grad": "linear-gradient(135deg, #0e7490 0%, #22d3ee 55%, #67e8f9 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(34, 211, 238, .20), rgba(125, 211, 252, .10))",
            "header_bg": "rgba(4, 7, 15, .72)",
            "sidebar_bg": "linear-gradient(180deg, rgba(6, 18, 34, .97), rgba(3, 8, 18, .98))",
            "ambient": (
                "radial-gradient(900px 520px at 84% -10%, rgba(34, 211, 238, .22), transparent 62%),"
                "radial-gradient(720px 460px at 6% 4%, rgba(37, 99, 235, .20), transparent 60%),"
                "linear-gradient(180deg, #04070f, #03060d)"
            ),
            "brand_by": "#67e8f9",
            "on_accent": "#04121b",
            "radius": "14px",
            "radius_sm": "9px",
            "radius_lg": "20px",
            "shadow": "0 12px 34px -18px rgba(0, 30, 60, .9)",
            "shadow_sm": "0 1px 2px rgba(0, 20, 40, .4)",
            "shadow_lg": "0 30px 70px -32px rgba(0, 40, 80, .95)",
        }),
    },
    # ------------------------------------------------------------------ 🎌
    "manga": {
        "key": "manga",
        "name": "MANGA MODE",
        "emoji": "🎌",
        "tagline": "Encre, trames et vitesse",
        "description": (
            "L'univers du manga : tracés à l'encre, trames de papier, lignes de "
            "vitesse, rose et rouge francs, cartes anguleuses et transitions vives."
        ),
        "effects": "events/manga.css",
        "banner": {
            "title": "TIC MASTER — MANGA MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#120b16",
            "bg_2": "#170e1c",
            "surface": "rgba(32, 20, 34, .86)",
            "surface_solid": "#1d1220",
            "surface_2": "rgba(44, 26, 42, .72)",
            "surface_3": "rgba(255, 61, 110, .07)",
            "line": "rgba(255, 214, 229, .16)",
            "line_strong": "rgba(255, 214, 229, .32)",
            "text": "#fff4f8",
            "text_2": "#e3b9c8",
            "text_3": "#a6808f",
            "accent": "#ff3d6e",
            "accent_2": "#ffd166",
            "accent_soft": "rgba(255, 61, 110, .14)",
            "glow": "rgba(255, 61, 110, .42)",
            "grad": "linear-gradient(135deg, #e11d48 0%, #ff3d6e 55%, #ffd166 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(255, 61, 110, .18), rgba(255, 209, 102, .10))",
            "header_bg": "rgba(18, 11, 22, .78)",
            "sidebar_bg": "linear-gradient(180deg, rgba(32, 20, 34, .97), rgba(16, 9, 20, .98))",
            "ambient": (
                "radial-gradient(circle at 82% -6%, rgba(255, 61, 110, .26), transparent 58%),"
                "radial-gradient(circle at 8% 12%, rgba(255, 209, 102, .12), transparent 55%),"
                "radial-gradient(circle at 50% 108%, rgba(120, 30, 60, .35), transparent 60%),"
                "#120b16"
            ),
            "brand_by": "#ffd166",
            "on_accent": "#20030c",
            "radius": "10px",
            "radius_sm": "6px",
            "radius_lg": "14px",
            "shadow": "0 10px 26px -16px rgba(40, 0, 14, .85)",
            "shadow_sm": "0 1px 2px rgba(40, 0, 14, .5)",
            "shadow_lg": "0 26px 60px -30px rgba(60, 0, 20, .9)",
        }),
    },
    # ------------------------------------------------------------------ 🎮
    "gaming": {
        "key": "gaming",
        "name": "GAMING MODE",
        "emoji": "🎮",
        "tagline": "RGB, néon et adrénaline",
        "description": (
            "Une interface de jeu : vert néon et magenta, bordures RGB animées, "
            "halos lumineux et micro-animations de tableau de bord."
        ),
        "effects": "events/gaming.css",
        "banner": {
            "title": "TIC MASTER — GAMING MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#060411",
            "bg_2": "#0a0618",
            "surface": "rgba(18, 12, 38, .84)",
            "surface_solid": "#120a26",
            "surface_2": "rgba(26, 16, 52, .72)",
            "surface_3": "rgba(124, 58, 237, .09)",
            "line": "rgba(168, 85, 247, .24)",
            "line_strong": "rgba(168, 85, 247, .42)",
            "text": "#f2eaff",
            "text_2": "#c4b0f0",
            "text_3": "#8b76b8",
            "accent": "#22ff9c",
            "accent_2": "#ff2fb9",
            "accent_soft": "rgba(34, 255, 156, .10)",
            "glow": "rgba(34, 255, 156, .40)",
            "grad": "linear-gradient(135deg, #8b5cf6 0%, #ff2fb9 50%, #22ff9c 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(139, 92, 246, .20), rgba(255, 47, 185, .12))",
            "header_bg": "rgba(6, 4, 17, .75)",
            "sidebar_bg": "linear-gradient(180deg, rgba(20, 10, 44, .97), rgba(8, 4, 20, .98))",
            "ambient": (
                "radial-gradient(820px 520px at 92% 0%, rgba(255, 47, 185, .20), transparent 60%),"
                "radial-gradient(700px 480px at 0% 20%, rgba(34, 255, 156, .12), transparent 58%),"
                "radial-gradient(760px 520px at 60% 110%, rgba(139, 92, 246, .22), transparent 62%),"
                "#060411"
            ),
            "brand_by": "#ff2fb9",
            "on_accent": "#04120c",
            "radius": "12px",
            "radius_sm": "8px",
            "radius_lg": "18px",
            "shadow": "0 12px 30px -16px rgba(90, 20, 160, .8)",
            "shadow_sm": "0 1px 2px rgba(60, 10, 120, .45)",
            "shadow_lg": "0 30px 70px -30px rgba(120, 20, 200, .75)",
        }),
    },
    # ------------------------------------------------------------------ 🌌
    "galaxy": {
        "key": "galaxy",
        "name": "GALAXY MODE",
        "emoji": "🌌",
        "tagline": "Étoiles, nébuleuses, infini",
        "description": (
            "Un ciel profond : étoiles qui scintillent, nébuleuses violettes et "
            "bleues, halos doux et cartes flottantes."
        ),
        "effects": "events/galaxy.css",
        "banner": {
            "title": "TIC MASTER — GALAXY MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#05030f",
            "bg_2": "#080518",
            "surface": "rgba(14, 10, 38, .82)",
            "surface_solid": "#0d0a26",
            "surface_2": "rgba(20, 14, 50, .72)",
            "surface_3": "rgba(167, 139, 250, .08)",
            "line": "rgba(167, 139, 250, .22)",
            "line_strong": "rgba(167, 139, 250, .38)",
            "text": "#f3efff",
            "text_2": "#c0b3e8",
            "text_3": "#8a7cb5",
            "accent": "#a78bfa",
            "accent_2": "#f0abfc",
            "accent_soft": "rgba(167, 139, 250, .14)",
            "glow": "rgba(167, 139, 250, .45)",
            "grad": "linear-gradient(135deg, #4c1d95 0%, #a78bfa 55%, #f0abfc 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(167, 139, 250, .20), rgba(240, 171, 252, .10))",
            "header_bg": "rgba(5, 3, 15, .74)",
            "sidebar_bg": "linear-gradient(180deg, rgba(12, 8, 34, .97), rgba(4, 2, 12, .98))",
            "ambient": (
                "radial-gradient(920px 560px at 78% -8%, rgba(139, 92, 246, .26), transparent 60%),"
                "radial-gradient(640px 460px at 10% 18%, rgba(56, 189, 248, .14), transparent 58%),"
                "radial-gradient(760px 520px at 50% 112%, rgba(240, 171, 252, .16), transparent 62%),"
                "#05030f"
            ),
            "brand_by": "#f0abfc",
            "on_accent": "#100420",
            "radius": "18px",
            "radius_sm": "11px",
            "radius_lg": "26px",
            "shadow": "0 14px 36px -18px rgba(40, 10, 90, .85)",
            "shadow_sm": "0 1px 2px rgba(30, 10, 70, .45)",
            "shadow_lg": "0 32px 74px -32px rgba(60, 20, 120, .85)",
        }),
    },
    # ------------------------------------------------------------------ 🎃
    "halloween": {
        "key": "halloween",
        "name": "HALLOWEEN MODE",
        "emoji": "🎃",
        "tagline": "Orange, violet, mystère",
        "description": (
            "Une ambiance mystérieuse : orange citrouille et violet profond, "
            "brume qui dérive, lueurs vacillantes et décorations animées."
        ),
        "effects": "events/halloween.css",
        "banner": {
            "title": "TIC MASTER — HALLOWEEN MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#0e0714",
            "bg_2": "#130a1b",
            "surface": "rgba(30, 16, 34, .86)",
            "surface_solid": "#1a0f20",
            "surface_2": "rgba(40, 20, 44, .72)",
            "surface_3": "rgba(249, 115, 22, .08)",
            "line": "rgba(249, 115, 22, .22)",
            "line_strong": "rgba(249, 115, 22, .40)",
            "text": "#fff3e6",
            "text_2": "#e0bfae",
            "text_3": "#a98a7c",
            "accent": "#fb923c",
            "accent_2": "#c084fc",
            "accent_soft": "rgba(251, 146, 60, .14)",
            "glow": "rgba(251, 146, 60, .44)",
            "grad": "linear-gradient(135deg, #7c2d12 0%, #f97316 55%, #c084fc 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(251, 146, 60, .20), rgba(192, 132, 252, .12))",
            "header_bg": "rgba(14, 7, 20, .78)",
            "sidebar_bg": "linear-gradient(180deg, rgba(26, 15, 32, .97), rgba(12, 6, 18, .98))",
            "ambient": (
                "radial-gradient(880px 540px at 80% -10%, rgba(249, 115, 22, .22), transparent 60%),"
                "radial-gradient(680px 480px at 6% 14%, rgba(139, 92, 246, .20), transparent 58%),"
                "radial-gradient(700px 500px at 54% 108%, rgba(120, 60, 20, .35), transparent 62%),"
                "#0e0714"
            ),
            "brand_by": "#c084fc",
            "on_accent": "#1b0a02",
            "radius": "16px",
            "radius_sm": "9px",
            "radius_lg": "22px",
            "shadow": "0 12px 32px -18px rgba(60, 20, 0, .85)",
            "shadow_sm": "0 1px 2px rgba(40, 12, 0, .5)",
            "shadow_lg": "0 28px 64px -30px rgba(80, 30, 0, .85)",
        }),
    },
    # ------------------------------------------------------------------ 🎄
    "christmas": {
        "key": "christmas",
        "name": "CHRISTMAS MODE",
        "emoji": "🎄",
        "tagline": "Neige, sapin et lumières",
        "description": (
            "Les fêtes de fin d'année : neige qui tombe, rouge et vert de Noël, "
            "guirlandes lumineuses et flocons animés."
        ),
        "effects": "events/christmas.css",
        "banner": {
            "title": "TIC MASTER — CHRISTMAS MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#04100c",
            "bg_2": "#061813",
            "surface": "rgba(10, 32, 26, .84)",
            "surface_solid": "#0a201a",
            "surface_2": "rgba(14, 44, 34, .72)",
            "surface_3": "rgba(52, 211, 153, .08)",
            "line": "rgba(255, 255, 255, .16)",
            "line_strong": "rgba(255, 255, 255, .30)",
            "text": "#f2fff9",
            "text_2": "#b6d9cc",
            "text_3": "#86a89a",
            "accent": "#f43f5e",
            "accent_2": "#34d399",
            "accent_soft": "rgba(244, 63, 94, .14)",
            "glow": "rgba(244, 63, 94, .40)",
            "grad": "linear-gradient(135deg, #065f46 0%, #0ea472 45%, #f43f5e 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(52, 211, 153, .18), rgba(244, 63, 94, .12))",
            "header_bg": "rgba(4, 16, 12, .76)",
            "sidebar_bg": "linear-gradient(180deg, rgba(8, 28, 22, .97), rgba(3, 12, 9, .98))",
            "ambient": (
                "radial-gradient(900px 540px at 84% -8%, rgba(244, 63, 94, .20), transparent 60%),"
                "radial-gradient(700px 480px at 4% 10%, rgba(52, 211, 153, .18), transparent 58%),"
                "radial-gradient(700px 500px at 52% 110%, rgba(251, 191, 36, .12), transparent 62%),"
                "#04100c"
            ),
            "brand_by": "#fbbf24",
            "on_accent": "#210408",
            "radius": "16px",
            "radius_sm": "10px",
            "radius_lg": "22px",
            "shadow": "0 12px 32px -18px rgba(0, 40, 25, .85)",
            "shadow_sm": "0 1px 2px rgba(0, 30, 20, .5)",
            "shadow_lg": "0 28px 66px -30px rgba(0, 50, 30, .85)",
        }),
    },
    # ------------------------------------------------------------------ 🏆
    "legend": {
        "key": "legend",
        "name": "LEGEND MODE",
        "emoji": "🏆",
        "tagline": "Or, prestige, excellence",
        "description": (
            "Un univers premium : or et champagne, éclats dorés, ombres profondes "
            "et animations élégantes réservées aux grands moments."
        ),
        "effects": "events/legend.css",
        "banner": {
            "title": "TIC MASTER — LEGEND MODE ACTIVÉ",
            "sub": "Bienvenue dans notre univers spécial !",
        },
        "palette": _palette({
            "bg": "#0a0703",
            "bg_2": "#100b05",
            "surface": "rgba(30, 22, 10, .86)",
            "surface_solid": "#1a1408",
            "surface_2": "rgba(40, 30, 14, .72)",
            "surface_3": "rgba(245, 196, 81, .08)",
            "line": "rgba(245, 196, 81, .24)",
            "line_strong": "rgba(245, 196, 81, .42)",
            "text": "#fff9ec",
            "text_2": "#e0cba3",
            "text_3": "#ab9573",
            "accent": "#f5c451",
            "accent_2": "#fde68a",
            "accent_soft": "rgba(245, 196, 81, .14)",
            "glow": "rgba(245, 196, 81, .42)",
            "grad": "linear-gradient(135deg, #8a5a12 0%, #f5c451 55%, #fde68a 100%)",
            "grad_soft": "linear-gradient(135deg, rgba(245, 196, 81, .20), rgba(253, 230, 138, .10))",
            "header_bg": "rgba(10, 7, 3, .78)",
            "sidebar_bg": "linear-gradient(180deg, rgba(28, 20, 8, .97), rgba(10, 7, 3, .98))",
            "ambient": (
                "radial-gradient(880px 520px at 80% -10%, rgba(245, 196, 81, .20), transparent 60%),"
                "radial-gradient(680px 460px at 6% 12%, rgba(180, 120, 30, .18), transparent 58%),"
                "radial-gradient(700px 500px at 54% 108%, rgba(120, 80, 10, .22), transparent 62%),"
                "#0a0703"
            ),
            "brand_by": "#fde68a",
            "on_accent": "#1d1405",
            "radius": "22px",
            "radius_sm": "12px",
            "radius_lg": "30px",
            "shadow": "0 14px 36px -18px rgba(60, 40, 0, .85)",
            "shadow_sm": "0 1px 2px rgba(50, 30, 0, .5)",
            "shadow_lg": "0 32px 76px -32px rgba(90, 60, 0, .85)",
        }),
    },
}

BUILTIN_ORDER = list(BUILTIN_THEMES)

#: Palette de départ d'un thème créé par le fondateur.
CUSTOM_BASE = copy.deepcopy(BUILTIN_THEMES["futuristic"]["palette"])

#: Identité typographique de chaque univers. Uniquement des familles déjà
#: installées sur les appareils : aucun téléchargement, aucun appel réseau,
#: donc aucun impact sur la vitesse d'affichage (exigence performance).
FONTES_THEMES = {
    "futuristic": "compacte",
    "manga": "compacte",
    "gaming": "technique",
    "galaxy": "moderne",
    "halloween": "serif",
    "christmas": "lisible",
    "legend": "serif",
}
for _cle, _police in FONTES_THEMES.items():
    if _cle in BUILTIN_THEMES:
        BUILTIN_THEMES[_cle]["palette"]["font"] = FONT_CHOICES[_police][1]

# ---------------------------------------------------------------------------
# 2. Réglages persistés (table `settings`, aucune écriture inutile)
# ---------------------------------------------------------------------------
KEY_ACTIVE = "visual_event_active"          # "1" / "0"
KEY_THEME = "visual_event_theme"            # clé du thème armé
KEY_START = "visual_event_start"            # ISO UTC
KEY_END = "visual_event_end"                # ISO UTC
KEY_BANNER = "visual_event_banner"          # "1" / "0"
KEY_BANNER_TITLE = "visual_event_banner_title"
KEY_BANNER_SUB = "visual_event_banner_sub"
KEY_BG = "visual_event_banner_bg"           # slot d'image de fond global ("" = aucun)
KEY_BG_OPACITY = "visual_event_bg_opacity"  # 0 → 100
KEY_VERSION = "visual_event_version"        # incrémenté à chaque changement
KEY_SINCE = "visual_event_since"            # ISO UTC : dernière activation

_COLOR_RE = re.compile(
    r"^(#[0-9a-fA-F]{3,8}|rgba?\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*(?:,\s*[\d.]+\s*)?\))$"
)
_LINEAR_RE = re.compile(r"^linear-gradient\([^;{}<>\"']+\)$")


def _safe_color(value: str, default: str) -> str:
    valeur = (value or "").strip()
    return valeur if _COLOR_RE.match(valeur) else default


_GRADIENT_SAFE = re.compile(r"^[a-zA-Z0-9#(),.%\s\-]+$")


def _safe_gradient(value: str, default: str) -> str:
    """N'accepte qu'une liste de dégradés (``linear-gradient`` / ``radial-gradient``)."""
    valeur = (value or "").strip()
    if not valeur or "gradient(" not in valeur or not _GRADIENT_SAFE.match(valeur):
        return default
    return valeur


def _safe_text(value: str, limit: int, default: str = "") -> str:
    texte = re.sub(r"[<>]", "", (value or "").strip())
    return texte[:limit] if texte else default


def _iso(value: datetime | None) -> str:
    return value.replace(microsecond=0).isoformat() if value else ""


def _parse_iso(raw: str) -> datetime | None:
    brut = (raw or "").strip()
    if not brut:
        return None
    try:
        return datetime.fromisoformat(brut)
    except ValueError:
        return None


def tz_offset() -> float:
    try:
        return float(current_app.config.get("TZ_OFFSET", 3))
    except (TypeError, RuntimeError):
        return 3.0


def local_to_utc(value: str) -> datetime | None:
    """Convertit une saisie locale (``2026-11-10T08:00``) en UTC naïf."""
    brut = (value or "").strip()
    if not brut:
        return None
    for format_ in ("%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            naive = datetime.strptime(brut, format_)
        except ValueError:
            continue
        return naive - timedelta(hours=tz_offset())
    return None


def utc_to_local_input(value: datetime | None) -> str:
    """UTC → valeur d'un champ ``datetime-local`` (heure de Madagascar)."""
    if not value:
        return ""
    return (value + timedelta(hours=tz_offset())).strftime("%Y-%m-%dT%H:%M")


# ---------------------------------------------------------------------------
# 3. Lecture de l'état
# ---------------------------------------------------------------------------
_PREFIX = "visual_event"

#: Compteur global de révision du cache. Il permet d'invalider les valeurs
#: mises en cache dans `g` même lorsqu'on écrit depuis un contexte imbriqué
#: (tâche de fond, commande CLI, test) : sans lui, une page pouvait afficher
#: l'univers précédent après une activation.
_GENERATION = 0
_MANQUANT = object()


def _cache_lire(nom: str):
    """Valeur en cache, ou `_MANQUANT` si elle est périmée.

    Chaque entrée porte sa **propre** révision et l'identité de la requête :
    une activation faite depuis un contexte imbriqué (tâche, CLI, test) ne
    peut donc jamais laisser une page afficher l'univers précédent.
    """
    if not has_app_context():
        return _MANQUANT
    entree = getattr(g, nom, _MANQUANT)
    if entree is _MANQUANT:
        return _MANQUANT
    revision, requete, valeur = entree
    if revision != _GENERATION:
        return _MANQUANT
    if has_request_context() and requete is not request._get_current_object():
        return _MANQUANT
    return valeur


def _cache_ecrire(nom: str, valeur) -> None:
    if has_app_context():
        requete = request._get_current_object() if has_request_context() else None
        setattr(g, nom, (_GENERATION, requete, valeur))


def _settings() -> dict:
    """Tous les réglages d'événement en **une seule** requête (cache de requête).

    Le processeur de contexte est appelé sur chaque page : sans ce cache, une
    douzaine de `SELECT` seraient ajoutés à chaque affichage.
    """
    cached = _cache_lire("_visual_event_settings")
    if cached is not _MANQUANT:
        return cached
    valeurs: dict[str, str] = {}
    try:
        lignes = Setting.query.filter(Setting.key.like(f"{_PREFIX}%")).all()
        valeurs = {ligne.key: (ligne.value or "") for ligne in lignes}
    except Exception:  # pragma: no cover - base indisponible au démarrage
        db.session.rollback()
    _cache_ecrire("_visual_event_settings", valeurs)
    return valeurs


def _get(key: str, default: str = "") -> str:
    return _settings().get(key, default)


def _invalidate():
    """Vide tous les caches : la prochaine lecture relit la base."""
    global _GENERATION
    _GENERATION += 1
    if has_app_context():
        for attribut in ("_visual_event_state", "_visual_event_settings",
                         "_visual_event_resolved", "_visual_event_gen"):
            try:
                g.pop(attribut, None)
            except Exception:  # pragma: no cover - contexte déjà fermé
                pass


def state() -> dict:
    """État brut de l'événement (mis en cache pour la requête en cours)."""
    cached = _cache_lire("_visual_event_state")
    if cached is not _MANQUANT:
        return cached

    actif = _get(KEY_ACTIVE, "0") == "1"
    debut = _parse_iso(_get(KEY_START))
    fin = _parse_iso(_get(KEY_END))
    maintenant = utcnow()

    if not actif or not _get(KEY_THEME):
        fenetre = "off"
    elif debut and maintenant < debut:
        fenetre = "pending"
    elif fin and maintenant >= fin:
        fenetre = "expired"
    else:
        fenetre = "running"

    try:
        opacite = int(_get(KEY_BG_OPACITY, str(DEFAULT_BG_OPACITY)) or DEFAULT_BG_OPACITY)
    except ValueError:
        opacite = DEFAULT_BG_OPACITY

    data = {
        "active": actif,
        "key": _get(KEY_THEME),
        "starts_at": debut,
        "ends_at": fin,
        "banner_enabled": _get(KEY_BANNER, "1") != "0",
        "banner_title": _get(KEY_BANNER_TITLE),
        "banner_sub": _get(KEY_BANNER_SUB),
        "background": _get(KEY_BG),
        "background_opacity": max(0, min(100, opacite)),
        "version": int(_get(KEY_VERSION, "0") or 0),
        "since": _parse_iso(_get(KEY_SINCE)),
        "window": fenetre,
    }
    _cache_ecrire("_visual_event_state", data)
    return data


def bump_version() -> int:
    """Incrémente la version : les navigateurs se synchronisent en quelques secondes."""
    version = int(_get(KEY_VERSION, "0") or 0) + 1
    Setting.set(KEY_VERSION, str(version))
    db.session.commit()
    _invalidate()
    return version


# ---------------------------------------------------------------------------
# 4. Catalogue effectif (base + valeurs livrées)
# ---------------------------------------------------------------------------
def _row_for(key: str) -> VisualTheme | None:
    try:
        return VisualTheme.query.filter_by(key=key).first()
    except Exception:  # pragma: no cover - table absente sur une base très ancienne
        db.session.rollback()
        return None


def theme_dict(row: VisualTheme) -> dict:
    """Vue complète d'un thème : valeurs livrées + personnalisations en base."""
    livree = BUILTIN_THEMES.get(row.key)
    base = copy.deepcopy(livree) if livree else {
        "key": row.key,
        "name": row.name,
        "emoji": row.emoji,
        "tagline": row.tagline,
        "description": row.description,
        "effects": "",
        "banner": {},
        "palette": copy.deepcopy(CUSTOM_BASE),
    }

    palette = dict(base.get("palette") or {})
    for cle, valeur in (row.palette_dict() or {}).items():
        if cle in TOKENS and isinstance(valeur, str) and valeur.strip():
            palette[cle] = valeur.strip()

    options = {"motion": True, "background_opacity": DEFAULT_BG_OPACITY}
    options.update(base.get("options") or {})
    options.update(row.options_dict() or {})

    base.update({
        "key": row.key,
        "name": row.name or base.get("name") or row.key,
        "emoji": row.emoji or base.get("emoji") or "🎨",
        "tagline": row.tagline or base.get("tagline", ""),
        "description": row.description or base.get("description", ""),
        "palette": palette,
        "options": options,
        "is_builtin": bool(row.is_builtin),
        "is_enabled": bool(row.is_enabled),
        "custom": bool(row.custom),
        "sort_order": row.sort_order or 100,
        "updated_at": row.updated_at,
        "row_id": row.id,
    })
    return base


def all_themes(include_disabled: bool = False) -> list[dict]:
    """Tous les univers disponibles, dans l'ordre d'affichage."""
    try:
        lignes = VisualTheme.query.order_by(VisualTheme.sort_order, VisualTheme.id).all()
    except Exception:  # pragma: no cover
        db.session.rollback()
        lignes = []
    themes = [theme_dict(ligne) for ligne in lignes]
    if not include_disabled:
        themes = [t for t in themes if t.get("is_enabled", True)]
    return themes


def get_theme(key: str, include_disabled: bool = True) -> dict | None:
    if not key:
        return None
    ligne = _row_for(key)
    if ligne is None:
        livree = BUILTIN_THEMES.get(key)
        return copy.deepcopy(livree) if livree else None
    if not include_disabled and not ligne.is_enabled:
        return None
    return theme_dict(ligne)


# ---------------------------------------------------------------------------
# 5. Résolution : quel thème s'applique MAINTENANT ?
# ---------------------------------------------------------------------------
SALT_APERCU = "ticmaster-apercu-evenement"


def sign_preview(key: str, minutes: int = 60) -> str:
    """Jeton signé pour prévisualiser **une page publique** (connexion, accueil).

    Sans ce jeton, l'aperçu d'un thème non actif resterait réservé au fondateur
    connecté — impossible à montrer sur la page de connexion, où personne n'est
    connecté.
    """
    from itsdangerous import URLSafeTimedSerializer

    secret = current_app.secret_key or "ticmaster"
    return URLSafeTimedSerializer(secret, salt=SALT_APERCU).dumps({"k": key, "m": minutes})


def read_preview(token: str) -> str:
    if not token:
        return ""
    from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

    secret = current_app.secret_key or "ticmaster"
    try:
        charge = URLSafeTimedSerializer(secret, salt=SALT_APERCU).loads(
            token, max_age=60 * 60 * 12
        )
    except (BadSignature, SignatureExpired, Exception):  # noqa: B014 - jeton invalide
        return ""
    if not isinstance(charge, dict):
        return ""
    return (charge.get("k") or "").strip()[:64]


def _preview_key() -> str:
    """Aperçu : ``?evenement=<clef>`` (super admin) ou ``?apercu=<jeton signé>``."""
    if not has_request_context():
        return ""
    utilisateur = getattr(g, "user", None)
    if utilisateur and getattr(utilisateur, "is_super_admin", False):
        cle = (request.args.get("evenement") or "").strip()[:64]
        if cle:
            return cle
    return read_preview((request.args.get("apercu") or "").strip()[:400])


def resolve() -> dict | None:
    """Thème effectif, ou ``None`` (design habituel de TIC MASTER)."""
    cached = _cache_lire("_visual_event_resolved")
    if cached is not _MANQUANT:
        return cached

    resultat = None
    apercu = _preview_key()
    if apercu:
        theme = get_theme(apercu, include_disabled=False)
        if theme:
            theme["preview"] = True
            resultat = theme
    if resultat is None:
        etat = state()
        if etat["window"] == "running":
            resultat = get_theme(etat["key"], include_disabled=False)

    if has_request_context():
        _cache_ecrire("_visual_event_resolved", resultat)
    return resultat


def background_slot(theme: dict | None) -> str:
    """Image de fond : celle du thème, sinon celle appliquée à tous les thèmes."""
    if theme:
        propre = _row_for(theme["key"])
        if propre is not None:
            slot = f"{propre.key}:bg"
            if _asset(slot) is not None:
                return slot
    glob = state()["background"]
    if glob and _asset(glob) is not None:
        return glob
    return ""


def background_opacity(theme: dict | None) -> int:
    """Opacité de l'image **réellement affichée**.

    Quand l'image globale est utilisée, c'est son réglage de transparence qui
    s'applique (c'est celui que règle le fondateur depuis le tableau de bord).
    """
    if theme:
        slot = background_slot(theme)
        if slot and slot == state()["background"]:
            return state()["background_opacity"]
        try:
            valeur = int((theme.get("options") or {}).get("background_opacity", DEFAULT_BG_OPACITY))
        except (TypeError, ValueError):
            valeur = DEFAULT_BG_OPACITY
        return max(0, min(100, valeur))
    return state()["background_opacity"]


def asset_version() -> int:
    return state()["version"] or 1


def asset_url(slot: str) -> str:
    if not slot:
        return ""
    from flask import url_for

    return url_for("evenements.asset", slot=slot, v=asset_version())


# ---------------------------------------------------------------------------
# 6. Style injecté dans `<html>` (le cœur de la transformation globale)
# ---------------------------------------------------------------------------
def style_vars(theme: dict | None, slot: str = "", opacity: int = 0) -> str:
    """Construit l'attribut ``style`` posé sur `<html>`.

    Aucune page n'est dupliquée : on remplace les **jetons** du design system.
    Le style en ligne l'emporte sur `[data-theme="dark"]` **et** sur
    `[data-theme="light"]` : la préférence personnelle ne peut donc pas annuler
    l'événement global.
    """
    if not theme:
        return ""
    morceaux: list[str] = []
    for cle, variable in TOKENS.items():
        valeur = (theme.get("palette") or {}).get(cle)
        if not valeur:
            continue
        if cle in ("font",):
            valeur = valeur.replace('"', "'")
        elif cle in ("grad", "ambient"):
            valeur = _safe_gradient(valeur, BUILTIN_THEMES["futuristic"]["palette"]["grad"]
                                    if cle == "grad" else CUSTOM_BASE["ambient"])
        morceaux.append(f"{variable}:{valeur}")
    if slot:
        morceaux.append(f"--evt-bg:url('{asset_url(slot)}')")
        morceaux.append(f"--evt-bg-opacity:{max(0, min(100, int(opacity)))/100:.2f}")
    return ";".join(morceaux)


def effect_url(theme: dict | None) -> str:
    if not theme:
        return ""
    effets = theme.get("effects") or ""
    if not effets:
        return ""
    from flask import url_for

    return url_for("static", filename=f"css/{effets}")


def banner(theme: dict | None) -> dict:
    etat = state()
    if not theme or theme.get("preview"):
        return {"enabled": False, "title": "", "sub": ""}
    defaut = (theme.get("banner") or {})
    titre = etat["banner_title"] or defaut.get("title") or f"TIC MASTER — {theme['name']} ACTIVÉ"
    sous_titre = etat["banner_sub"] or defaut.get("sub") or "Bienvenue dans notre univers spécial !"
    return {
        "enabled": bool(etat["banner_enabled"]),
        "title": titre,
        "sub": sous_titre,
        "emoji": theme.get("emoji", "🎨"),
        "name": theme.get("name", ""),
        "key": theme.get("key", ""),
    }


def payload(version_client: int | None = None) -> dict:
    """Charge utile de synchronisation (API publique, minuscule)."""
    etat = state()
    theme = resolve()
    cle = theme["key"] if theme else ""
    if version_client is not None and version_client == etat["version"]:
        return {"ok": True, "unchanged": True, "version": etat["version"], "key": cle}
    return {
        "ok": True,
        "unchanged": False,
        "version": etat["version"],
        "key": cle,
        "name": theme["name"] if theme else "",
        "emoji": theme["emoji"] if theme else "",
        "style": style_vars(theme, background_slot(theme), background_opacity(theme)) if theme else "",
        "effects": effect_url(theme) if theme else "",
        "banner": banner(theme) if theme else {"enabled": False},
        "window": etat["window"],
    }


# ---------------------------------------------------------------------------
# 7. Écriture : activation, programmation, bandeau, images
# ---------------------------------------------------------------------------
def activate(key: str, starts_at: datetime | None = None, ends_at: datetime | None = None,
             since: datetime | None = None) -> dict:
    """Arme un thème pour tout le site (immédiat ou programmé)."""
    precedent = _get(KEY_THEME)
    Setting.set(KEY_THEME, key)
    if precedent and precedent != key:
        # Changer d'univers remet le bandeau par défaut du nouvel univers :
        # un texte écrit pour MANGA ne doit pas s'afficher en GALAXY MODE.
        Setting.set(KEY_BANNER_TITLE, "")
        Setting.set(KEY_BANNER_SUB, "")
    Setting.set(KEY_ACTIVE, "1")
    Setting.set(KEY_START, _iso(starts_at))
    Setting.set(KEY_END, _iso(ends_at))
    Setting.set(KEY_SINCE, _iso(since or utcnow()))
    db.session.commit()
    bump_version()
    return state()


def deactivate() -> dict:
    """Retour au thème d'origine — les réglages sont conservés, rien n'est effacé."""
    Setting.set(KEY_ACTIVE, "0")
    Setting.set(KEY_START, "")
    Setting.set(KEY_END, "")
    db.session.commit()
    bump_version()
    return state()


def schedule(starts_at: datetime | None, ends_at: datetime | None, key: str = "") -> dict:
    """Programme l'événement : le serveur l'active et le retire tout seul.

    Programmer **arme** l'événement (``visual_event_active = 1``) : sans cela,
    une programmation faite avant toute activation n'aurait jamais démarré.
    """
    if key:
        precedent = _get(KEY_THEME)
        Setting.set(KEY_THEME, key)
        if precedent and precedent != key:
            Setting.set(KEY_BANNER_TITLE, "")
            Setting.set(KEY_BANNER_SUB, "")
    Setting.set(KEY_ACTIVE, "1")
    Setting.set(KEY_START, _iso(starts_at))
    Setting.set(KEY_END, _iso(ends_at))
    db.session.commit()
    bump_version()
    return state()


def set_banner(enabled: bool, title: str = "", sub: str = "") -> None:
    Setting.set(KEY_BANNER, "1" if enabled else "0")
    Setting.set(KEY_BANNER_TITLE, _safe_text(title, 120))
    Setting.set(KEY_BANNER_SUB, _safe_text(sub, 140))
    db.session.commit()
    bump_version()


def set_global_background(slot: str, opacity: int) -> None:
    Setting.set(KEY_BG, slot)
    Setting.set(KEY_BG_OPACITY, str(max(0, min(100, int(opacity)))))
    db.session.commit()
    bump_version()


def _asset(slot: str) -> VisualAsset | None:
    if not slot:
        return None
    try:
        return VisualAsset.query.filter_by(slot=slot).first()
    except Exception:  # pragma: no cover
        db.session.rollback()
        return None


def put_asset(slot: str, data: bytes, mime: str, filename: str = "") -> VisualAsset:
    ligne = _asset(slot)
    if ligne is None:
        ligne = VisualAsset(slot=slot)
        db.session.add(ligne)
    ligne.data = data
    ligne.mime = mime or "image/png"
    ligne.filename = (filename or "")[:190]
    ligne.size = len(data or b"")
    ligne.updated_at = utcnow()
    db.session.commit()
    bump_version()
    return ligne


def drop_asset(slot: str) -> bool:
    ligne = _asset(slot)
    if ligne is None:
        return False
    db.session.delete(ligne)
    db.session.commit()
    bump_version()
    return True


def has_asset(slot: str) -> bool:
    return _asset(slot) is not None


# ---------------------------------------------------------------------------
# 8. Personnalisation
# ---------------------------------------------------------------------------
def _gradient_for(accent: str, secondaire: str, bouton: str) -> str:
    return (f"linear-gradient(135deg, {bouton} 0%, {accent} 55%, {secondaire} 100%)")


def apply_customization(key: str, form) -> list[str]:
    """Enregistre les personnalisations d'un thème. Retourne les erreurs."""
    ligne = _row_for(key)
    if ligne is None:
        return ["Thème inconnu."]
    theme = theme_dict(ligne)
    palette = dict(theme["palette"])
    options = dict(theme.get("options") or {})
    erreurs: list[str] = []

    def couleur(champ: str, jeton: str) -> None:
        valeur = (form.get(champ) or "").strip()
        if not valeur:
            return
        propre = _safe_color(valeur, "")
        if not propre:
            erreurs.append(f"« {CUSTOM_COLORS.get(champ, champ)} » n'est pas une couleur valide.")
            return
        palette[jeton] = propre

    couleur("accent", "accent")
    couleur("accent_2", "accent_2")
    couleur("bg", "bg")
    couleur("text", "text")
    couleur("on_accent", "on_accent")

    bouton = _safe_color((form.get("grad_start") or "").strip(), "")
    if bouton:
        palette["grad"] = _gradient_for(palette.get("accent", "#22d3ee"),
                                        palette.get("accent_2", "#7dd3fc"), bouton)
        palette["grad_soft"] = (
            f"linear-gradient(135deg, {_alpha(palette.get('accent', '#22d3ee'), .20)}, "
            f"{_alpha(palette.get('accent_2', '#7dd3fc'), .10)})"
        )

    # Les fonds dérivés suivent la couleur d'arrière-plan choisie.
    if (form.get("bg") or "").strip() and _safe_color(form.get("bg"), ""):
        base = palette["bg"]
        palette["bg_2"] = base
        palette["header_bg"] = _alpha(base, .78)
        palette["sidebar_bg"] = f"linear-gradient(180deg, {_alpha(base, .97)}, {base})"

    police = form.get("font") or DEFAULT_FONT
    if police in FONT_CHOICES:
        palette["font"] = FONT_CHOICES[police][1]
    rayon = form.get("radius") or DEFAULT_RADIUS
    if rayon in RADIUS_CHOICES:
        valeur = RADIUS_CHOICES[rayon]
        palette["radius"] = f"{valeur}px"
        palette["radius_sm"] = f"{max(4, valeur - 5)}px"
        palette["radius_lg"] = f"{valeur + 6}px"
    ombre = form.get("shadow") or DEFAULT_SHADOW
    if ombre in SHADOW_CHOICES:
        options["shadow"] = SHADOW_CHOICES[ombre]

    options["motion"] = (form.get("motion") or "1") == "1"
    options["background_opacity"] = _clamp_int(form.get("background_opacity"), 0, 100, DEFAULT_BG_OPACITY)

    ligne.palette = json.dumps(palette, ensure_ascii=False)
    ligne.options = json.dumps(options, ensure_ascii=False)
    ligne.updated_at = utcnow()
    db.session.commit()
    bump_version()
    return erreurs


def _clamp_int(raw, mini: int, maxi: int, defaut: int) -> int:
    try:
        valeur = int(str(raw).strip())
    except (TypeError, ValueError):
        return defaut
    return max(mini, min(maxi, valeur))


def _alpha(couleur: str, facteur: float) -> str:
    """Transforme ``#rrggbb`` en ``rgba(...)`` (les autres formats sont rendus tels quels)."""
    valeur = (couleur or "").strip()
    if not valeur.startswith("#"):
        return valeur
    hexa = valeur[1:]
    if len(hexa) == 3:
        hexa = "".join(c * 2 for c in hexa)
    if len(hexa) != 6:
        return valeur
    try:
        r, v, b = (int(hexa[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return valeur
    return f"rgba({r}, {v}, {b}, {facteur:g})"


def rename_theme(key: str, name: str, emoji: str, tagline: str) -> None:
    ligne = _row_for(key)
    if ligne is None:
        return
    ligne.name = _safe_text(name, 80, ligne.name)[:80]
    ligne.emoji = _safe_text(emoji, 16, "🎨")[:16]
    ligne.tagline = _safe_text(tagline, 140)
    ligne.updated_at = utcnow()
    db.session.commit()
    bump_version()


def create_theme(key: str, name: str, emoji: str, tagline: str, description: str,
                 palette: dict, actor=None) -> VisualTheme:
    ligne = VisualTheme(
        key=key, name=name[:80], emoji=emoji[:16] or "🎨",
        tagline=tagline[:140], description=description[:400],
        palette=json.dumps(palette, ensure_ascii=False),
        options=json.dumps({"motion": True, "background_opacity": DEFAULT_BG_OPACITY}),
        is_builtin=False, is_enabled=True, custom=True, sort_order=200,
        created_by_id=getattr(actor, "id", None),
    )
    db.session.add(ligne)
    db.session.commit()
    bump_version()
    return ligne


def delete_theme(key: str) -> bool:
    """Supprime un thème créé par le fondateur (jamais un univers livré)."""
    ligne = _row_for(key)
    if ligne is None or ligne.is_builtin:
        return False
    etat = state()
    if etat["key"] == key:
        deactivate()
    for slot in (f"{key}:bg", f"{key}:icon"):
        drop_asset(slot)
    db.session.delete(ligne)
    db.session.commit()
    bump_version()
    return True


def toggle_theme(key: str, enabled: bool) -> bool:
    ligne = _row_for(key)
    if ligne is None:
        return False
    ligne.is_enabled = bool(enabled)
    ligne.updated_at = utcnow()
    db.session.commit()
    bump_version()
    return True


# ---------------------------------------------------------------------------
# 9. Semis idempotent (au démarrage)
# ---------------------------------------------------------------------------
def ensure_themes() -> list[str]:
    """Installe les 7 univers livrés s'ils manquent. Ne modifie **jamais** une
    ligne existante : les personnalisations du fondateur sont préservées."""
    crees: list[str] = []
    try:
        existants = {row.key for row in VisualTheme.query.all()}
    except Exception:  # pragma: no cover - table pas encore créée
        db.session.rollback()
        return crees

    for ordre, key in enumerate(BUILTIN_ORDER):
        if key in existants:
            continue
        theme = BUILTIN_THEMES[key]
        db.session.add(VisualTheme(
            key=key,
            name=theme["name"],
            emoji=theme["emoji"],
            tagline=theme["tagline"],
            description=theme["description"],
            palette="{}",
            options="{}",
            is_builtin=True,
            is_enabled=True,
            custom=False,
            sort_order=ordre * 10,
        ))
        crees.append(key)
    if crees:
        try:
            db.session.commit()
        except Exception:  # pragma: no cover - deux workers simultanés
            db.session.rollback()
            crees = []
    return crees


def summary() -> dict:
    """Chiffres du tableau de bord."""
    etat = state()
    themes = all_themes(include_disabled=True)
    actifs = [t for t in themes if t.get("is_enabled")]
    theme_actif = get_theme(etat["key"]) if etat["key"] else None
    return {
        "state": etat,
        "themes": themes,
        "actifs": actifs,
        "total": len(themes),
        "total_actifs": len(actifs),
        "theme_actif": theme_actif,
        "applique": resolve(),
        "banner": banner(resolve()),
        "background_slot": background_slot(resolve()),
        "has_global_background": bool(etat["background"]),
    }
