# -*- coding: utf-8 -*-
"""Build 1.041.2 — contrôle visuel du cours A1 (programme officiel).

On ouvre trois leçons du nouveau programme en bureau (1440) et en téléphone
(390), on vérifie que le cours s'affiche (parties, tableaux, exemples), qu'il
n'y a aucun débordement horizontal et que les exercices sont là.
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
SORTIE = Path("/home/user/apercus")
IDENTIFIANT, MOT_DE_PASSE = "root", "MotDePasse2026!"
LECONS = ["a1-21", "a1-31", "a1-51"]
problemes: list[str] = []


def main() -> int:
    with sync_playwright() as pw:
        navigateur = pw.chromium.launch()
        for largeur, hauteur, suffixe in ((1440, 1000, "1440"), (390, 844, "390")):
            contexte = navigateur.new_context(viewport={"width": largeur, "height": hauteur},
                                              locale="fr-FR")
            page = contexte.new_page()
            page.goto(BASE + "/auth/connexion", wait_until="domcontentloaded")
            page.fill('input[name="identifier"]', IDENTIFIANT)
            page.fill('input[name="password"]', MOT_DE_PASSE)
            page.click('button[type="submit"]')
            page.wait_for_load_state("domcontentloaded")
            for cle in LECONS:
                page.goto(f"{BASE}/allemagne/lecon/{cle}", wait_until="networkidle")
                parties = page.locator(".de-cours-partie").count()
                tableaux = page.locator(".de-tab-enveloppe").count()
                exemples = page.locator(".de-ex-de").count()
                exercices = page.locator(".de-question").count()
                debordement = page.evaluate(
                    "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if parties < 4:
                    problemes.append(f"{cle} {suffixe} : {parties} parties de cours")
                if tableaux < 1:
                    problemes.append(f"{cle} {suffixe} : aucun tableau")
                if exemples < 6:
                    problemes.append(f"{cle} {suffixe} : {exemples} exemples")
                if exercices < 11:
                    problemes.append(f"{cle} {suffixe} : {exercices} exercices")
                if debordement > 1:
                    problemes.append(f"{cle} {suffixe} : débordement {debordement} px")
                chemin = SORTIE / f"1.041.2_cours_{cle}_{suffixe}.png"
                page.screenshot(path=str(chemin), full_page=False)
                page.locator(".de-cours-partie").first.screenshot(
                    path=str(SORTIE / f"1.041.2_cours_{cle}_{suffixe}_cours.png"))
                print(f"  {cle} {suffixe:>5}  parties={parties} tableaux={tableaux} "
                      f"exemples={exemples} exercices={exercices} débordement={debordement}")
            contexte.close()
        navigateur.close()
    print("\n--- Problèmes ---")
    if problemes:
        for p in problemes:
            print("  ✘", p)
        return 1
    print("  Aucun : cours affiché, tableaux et exemples présents, aucun débordement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
