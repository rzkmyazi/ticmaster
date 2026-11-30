# -*- coding: utf-8 -*-
"""Build 1.041.1 — capture de la page de bienvenue, pour chaque rôle.

Contrôle visuel réel : on se connecte, on ouvre /bienvenue, on vérifie qu'aucun
« Aupairworld Mada » n'est visible dans le texte de la page, on note le nom du fichier
d'affiche servi, et on enregistre une capture (bureau 1440 + téléphone 390).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
SORTIE = Path("/home/user/apercus")
COMPTES = [
    ("alice", "MotDePasse2026!", "eleve"),
    ("deA1", "MotDePasse2026!", "etudiant_deutsch"),
    ("prof", "MotDePasse2026!", "professeur"),
    ("root", "MotDePasse2026!", "super_admin"),
]
problemes: list[str] = []


def connecter(page, identifiant, mot_de_passe):
    page.goto(BASE + "/auth/connexion", wait_until="domcontentloaded")
    page.fill('input[name="identifier"]', identifiant)
    page.fill('input[name="password"]', mot_de_passe)
    page.click('button[type="submit"]')
    page.wait_for_load_state("domcontentloaded")


def controler(pw, identifiant, mot_de_passe, etiquette):
    navigateur = pw.chromium.launch()
    for largeur, hauteur, suffixe in ((1440, 1000, "1440"), (390, 844, "390")):
        contexte = navigateur.new_context(viewport={"width": largeur, "height": hauteur},
                                          locale="fr-FR")
        page = contexte.new_page()
        connecter(page, identifiant, mot_de_passe)
        page.goto(BASE + "/bienvenue", wait_until="networkidle")
        if "/bienvenue" not in page.url:
            problemes.append(f"{etiquette} {suffixe} : redirigé vers {page.url}")
            contexte.close()
            continue
        texte = page.inner_text("body")
        affiche = page.get_attribute("[data-affiche]", "data-affiche") or "?"
        if "Aupairworld Mada" in texte:
            problemes.append(f"{etiquette} {suffixe} : « Aupairworld Mada » visible dans la page")
        if "Bienvenue" not in texte:
            problemes.append(f"{etiquette} {suffixe} : le message de bienvenue manque")
        # le nom du site vit dans le <title> et dans l'affiche (pixels), pas dans le corps
        titre = page.title()
        if "TIC MASTER" not in titre:
            problemes.append(f"{etiquette} {suffixe} : le titre de la page a perdu « TIC MASTER » ({titre!r})")
        debordement = page.evaluate(
            "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if debordement > 1:
            problemes.append(f"{etiquette} {suffixe} : débordement horizontal {debordement} px")
        # l'image de l'affiche est bien chargée
        chargee = page.evaluate(
            "() => { const i = document.querySelector('img.bv-image');"
            " return i ? i.complete && i.naturalWidth > 0 : false; }")
        if not chargee:
            problemes.append(f"{etiquette} {suffixe} : l'affiche n'est pas chargée")
        chemin = SORTIE / f"1.041.1_bienvenue_{etiquette}_{suffixe}.png"
        page.screenshot(path=str(chemin), full_page=False)
        print(f"  {etiquette:18} {suffixe:>5}  affiche={affiche:22} "
              f"image={'ok' if chargee else 'KO'}  → {chemin.name}")
        contexte.close()
    navigateur.close()


def main() -> int:
    with sync_playwright() as pw:
        for identifiant, mot_de_passe, etiquette in COMPTES:
            controler(pw, identifiant, mot_de_passe, etiquette)
    print("\n--- Problèmes ---")
    if problemes:
        for p in problemes:
            print("  ✘", p)
        return 1
    print("  Aucun : signature absente, message présent, image chargée, aucun débordement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
