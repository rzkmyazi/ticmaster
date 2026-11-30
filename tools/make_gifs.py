# -*- coding: utf-8 -*-
"""Génère la bibliothèque de GIF animés intégrée à la messagerie.

Ces huit GIF sont livrés avec l'application (`app/static/img/gifs/`) : aucune
requête vers un service extérieur, donc ils s'affichent même quand la connexion
est lente ou coupée. Relancer ce script régénère les images à l'identique :

    python3 tools/make_gifs.py
"""
from __future__ import annotations

import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

SORTIE = pathlib.Path(__file__).resolve().parent.parent / "app" / "static" / "img" / "gifs"
LARGEUR, HAUTEUR = 288, 216
IMAGES = 12
POLICE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Fond, couleur du texte, texte, emoji décoratif (dessiné en formes)
MODELES = [
    ("bravo", "#0f172a", "#38bdf8", "Bravo !", "sparkle"),
    ("mdr", "#1b0f24", "#f472b6", "MDR", "bounce"),
    ("bien-joue", "#0b1a12", "#34d399", "Bien joué !", "star"),
    ("coucou", "#101828", "#a78bfa", "Coucou !", "wave"),
    ("merci", "#1a0f14", "#fb7185", "Merci !", "heart"),
    ("top", "#0a1720", "#22d3ee", "Top !", "check"),
    ("genial", "#1a1607", "#fbbf24", "Génial !", "sparkle"),
    ("courage", "#0d1524", "#60a5fa", "Courage !", "sun"),
]


def police(taille: int):
    try:
        return ImageFont.truetype(POLICE, taille)
    except Exception:                       # police absente : repli sur la police par défaut
        return ImageFont.load_default()


def fond(couleur: str) -> Image.Image:
    """Dégradé diagonal doux + halo central."""
    base = Image.new("RGB", (LARGEUR, HAUTEUR), couleur)
    pixels = base.load()
    for y in range(HAUTEUR):
        for x in range(LARGEUR):
            d = math.hypot(x - LARGEUR / 2, y - HAUTEUR / 2) / (LARGEUR / 2)
            halo = max(0.0, 1.0 - d) ** 2 * 0.30
            r, g, b = pixels[x, y]
            pixels[x, y] = (min(255, int(r + 255 * halo * 0.35)),
                            min(255, int(g + 255 * halo * 0.35)),
                            min(255, int(b + 255 * halo * 0.45)))
    return base


def etoile(draw, cx, cy, r, couleur, epaisseur=3):
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        rayon = r if i % 2 == 0 else r * 0.45
        points.append((cx + rayon * math.cos(angle), cy + rayon * math.sin(angle)))
    draw.polygon(points, outline=couleur, fill=None)
    if epaisseur:
        draw.line(points + [points[0]], fill=couleur, width=epaisseur)


def coeur(draw, cx, cy, r, couleur):
    draw.ellipse([cx - r, cy - r * 0.9, cx, cy + r * 0.1], fill=couleur)
    draw.ellipse([cx, cy - r * 0.9, cx + r, cy + r * 0.1], fill=couleur)
    draw.polygon([(cx - r, cy), (cx + r, cy), (cx, cy + r * 1.25)], fill=couleur)


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    for cle, fond_c, accent, texte, motif in MODELES:
        frames = []
        for i in range(IMAGES):
            t = i / IMAGES
            image = fond(fond_c)
            draw = ImageDraw.Draw(image)

            # anneau lumineux qui respire
            rayon = 76 + 4 * math.sin(2 * math.pi * t)
            draw.ellipse([LARGEUR / 2 - rayon, HAUTEUR / 2 - rayon,
                          LARGEUR / 2 + rayon, HAUTEUR / 2 + rayon],
                         outline=accent, width=2)

            # texte qui pulse doucement, ajusté pour toujours tenir dans l'anneau
            taille = 34
            f = police(taille)
            while taille > 18 and draw.textlength(texte, font=f) > 2 * rayon - 34:
                taille -= 2
                f = police(taille)
            boite = draw.textbbox((0, 0), texte, font=f)
            largeur = boite[2] - boite[0]
            hauteur = boite[3] - boite[1]
            y = HAUTEUR / 2 - hauteur / 2 - boite[1] + 2 * math.sin(2 * math.pi * t)
            draw.text(((LARGEUR - largeur) / 2, y), texte, font=f, fill="#ffffff")

            # motif animé autour du texte
            angle = 2 * math.pi * t
            if motif == "sparkle":
                for k, (dx, dy) in enumerate(((-104, -56), (104, -56), (-104, 56), (104, 56))):
                    r = 8 + 4 * math.sin(angle + k * 1.4)
                    etoile(draw, LARGEUR / 2 + dx, HAUTEUR / 2 + dy, abs(r), accent, 2)
            elif motif == "star":
                etoile(draw, LARGEUR / 2 + 108 * math.cos(angle),
                       HAUTEUR / 2 + 78 * math.sin(angle), 12, accent, 3)
            elif motif == "bounce":
                décalage = 10 * abs(math.sin(2 * math.pi * t))
                draw.ellipse([LARGEUR / 2 - 88, HAUTEUR / 2 + 58 - décalage,
                              LARGEUR / 2 - 68, HAUTEUR / 2 + 78 - décalage], fill=accent)
                draw.ellipse([LARGEUR / 2 + 68, HAUTEUR / 2 + 58 - décalage,
                              LARGEUR / 2 + 88, HAUTEUR / 2 + 78 - décalage], fill=accent)
            elif motif == "heart":
                taille_c = 10 + 4 * math.sin(2 * math.pi * t)
                coeur(draw, LARGEUR / 2, HAUTEUR / 2 - 74 - 6 * math.sin(angle), taille_c, accent)
            elif motif == "wave":
                for k in range(3):
                    r = 22 + ((i * 3 + k * 8) % 46)
                    draw.arc([LARGEUR / 2 - r - 78, HAUTEUR / 2 - r + 24,
                              LARGEUR / 2 + r - 78, HAUTEUR / 2 + r + 24],
                             start=-60, end=60, fill=accent, width=3)
            elif motif == "check":
                draw.line([(LARGEUR / 2 - 26, HAUTEUR / 2 + 66), (LARGEUR / 2 - 6, HAUTEUR / 2 + 84),
                           (LARGEUR / 2 + 34, HAUTEUR / 2 + 38)], fill=accent, width=6)
            elif motif == "sun":
                for k in range(10):
                    a = angle + k * math.pi / 5
                    draw.line([(LARGEUR / 2 + 30 * math.cos(a), HAUTEUR / 2 + 30 * math.sin(a)),
                               (LARGEUR / 2 + 44 * math.cos(a), HAUTEUR / 2 + 44 * math.sin(a))],
                              fill=accent, width=3)

            frames.append(image.convert("P", palette=Image.ADAPTIVE, colors=32))

        chemin = SORTIE / f"{cle}.gif"
        frames[0].save(chemin, save_all=True, append_images=frames[1:],
                       duration=85, loop=0, optimize=True, disposal=2)
        print(f"  {chemin.name:18} {chemin.stat().st_size // 1024} Ko")


if __name__ == "__main__":
    main()
