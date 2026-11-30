# -*- coding: utf-8 -*-
"""Build 1.041.0 — captures de la nouvelle marque.

1. L'accueil, la connexion et l'à-propos ne portent plus aucune signature.
2. L'espace d'un étudiant Deutsch porte « Deutsch by Aupairworld MADA ».
3. Les autres rôles gardent « TIC MASTER · Aupairworld MADA ».
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
MDP = "MotDePasse2026!"
SORTIE = Path("/home/user/apercus")
SORTIE.mkdir(exist_ok=True)
LARGEURS = (("320", 320), ("390", 390), ("1440", 1440))

erreurs: list[str] = []
constats: list[str] = []


def _console(msg, page_url):
    if msg.type == "error" and "Failed to load resource" not in msg.text:
        erreurs.append(f"[{page_url}] {msg.text}")


def connexion(page, identifiant):
    page.goto(f"{BASE}/auth/connexion", wait_until="domcontentloaded")
    page.fill("input[name='identifier']", identifiant)
    page.fill("input[name='password']", MDP)
    page.click("form button[type='submit']")
    page.wait_for_load_state("networkidle")
    if "/bienvenue" in page.url:
        with page.expect_navigation(wait_until="domcontentloaded"):
            page.click(".bv-continuer, a[data-continuer]")
        page.wait_for_load_state("networkidle")


def debordement(page):
    return page.evaluate(
        "() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth)"
        " - document.documentElement.clientWidth"
    )


def main() -> int:
    with sync_playwright() as p:
        nav = p.chromium.launch()

        # ---------------- pages publiques : aucune signature ----------------
        ctx = nav.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR")
        ctx.on("console", lambda m: _console(m, m.page.url if m.page else "?"))
        page = ctx.new_page()
        for nom, url in (("accueil", "/"), ("connexion", "/auth/connexion"),
                         ("a_propos", "/a-propos")):
            page.goto(BASE + url, wait_until="domcontentloaded")
            page.wait_for_load_state("networkidle")
            body = page.inner_text("body")
            if "Aupairworld Mada" in body or "Aupairworld Mada" in page.content():
                erreurs.append(f"{nom} : une signature subsiste")
            else:
                constats.append(f"{nom} : aucune signature « Aupairworld MADA »")
            page.screenshot(path=str(SORTIE / f"1.041.0_{nom}_1440.png"))
            page.set_viewport_size({"width": 390, "height": 844})
            page.wait_for_timeout(150)
            page.screenshot(path=str(SORTIE / f"1.041.0_{nom}_390.png"))
            page.set_viewport_size({"width": 1440, "height": 900})

        # ---------------- étudiant Deutsch --------------------------------
        connexion(page, "deA1")
        for nom, url in (("espace_deutsch", "/allemagne/espace"),
                         ("cours_deutsch", "/allemagne/cours"),
                         ("battle_allemagne", "/battle/allemagne")):
            page.goto(BASE + url, wait_until="domcontentloaded")
            page.wait_for_load_state("networkidle")
            html = page.content()
            texte = page.inner_text("body")
            if "Aupairworld MADA" not in texte:
                erreurs.append(f"{nom} : la marque Deutsch manque")
            if "TIC MASTER" in html or "Aupairworld Mada" in html:
                erreurs.append(f"{nom} : une trace de TIC MASTER / Aupairworld Mada subsiste")
            else:
                constats.append(f"{nom} : marque « Deutsch by Aupairworld MADA » seule")
            page.screenshot(path=str(SORTIE / f"1.041.0_{nom}_1440.png"))
            for etiquette, largeur in LARGEURS:
                page.set_viewport_size({"width": largeur, "height": 900})
                page.wait_for_timeout(150)
                reste = debordement(page)
                if reste > 2:
                    erreurs.append(f"{nom} {etiquette}px : débordement de {reste}px")
            page.set_viewport_size({"width": 390, "height": 844})
            page.wait_for_timeout(150)
            page.screenshot(path=str(SORTIE / f"1.041.0_{nom}_390.png"), full_page=True)
            page.set_viewport_size({"width": 1440, "height": 900})

        # manifeste servi à l'étudiant Deutsch
        page.goto(BASE + "/allemagne/manifest.webmanifest", wait_until="domcontentloaded")
        if "Aupairworld" not in page.content():
            erreurs.append("manifeste Deutsch : marque absente")
        else:
            constats.append("manifeste : « Deutsch by Aupairworld MADA »")

        # ---------------- autres rôles : rien ne change --------------------
        ctx2 = nav.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR")
        ctx2.on("console", lambda m: _console(m, m.page.url if m.page else "?"))
        autre = ctx2.new_page()
        connexion(autre, "prof")
        autre.goto(BASE + "/admin/", wait_until="domcontentloaded")
        autre.wait_for_load_state("networkidle")
        html = autre.content()
        if "TIC MASTER" in html and "Aupairworld MADA" in html:
            constats.append("professeur : « TIC MASTER · Aupairworld MADA » conservé")
        else:
            erreurs.append("professeur : la marque historique a disparu")
        autre.screenshot(path=str(SORTIE / "1.041.0_marque_prof_1440.png"))

        nav.close()

    print("--- Constats ---")
    for ligne in constats:
        print("  ✔", ligne)
    print("\n--- Problèmes ---")
    if erreurs:
        for ligne in erreurs:
            print("  ✘", ligne)
        return 1
    print("  Aucune erreur, aucun débordement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
