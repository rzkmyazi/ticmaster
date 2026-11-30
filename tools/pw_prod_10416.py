# -*- coding: utf-8 -*-
"""Build 1.041.6 — vérification en production des deux sites."""
from __future__ import annotations
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

SORTIE = Path("/home/user/apercus/prod_1.041.6"); SORTIE.mkdir(parents=True, exist_ok=True)
SITES = [
    ("PythonAnywhere", "https://myazirzk1.pythonanywhere.com", "apprenant", "Apprenant2026!"),
    ("Render", "https://ticmaster.onrender.com", "eleve", "***"),
]
problemes, erreurs_js = [], []

def connecter(page, base, identifiant, mot_de_passe):
    page.goto(base + "/auth/connexion", wait_until="load", timeout=90000)
    page.wait_for_selector('input[name="identifier"]', timeout=45000)
    page.fill('input[name="identifier"]', identifiant)
    page.fill('input[name="password"]', mot_de_passe)
    page.click('button[type="submit"]')
    page.wait_for_load_state("domcontentloaded")

def demander(page, question, attente=2500):
    page.fill("#de-chat-input", question)
    page.press("#de-chat-input", "Enter")
    page.wait_for_timeout(attente)
    return page.locator(".de-chat-fil").inner_text()

def controler(pw):
    nav = pw.chromium.launch()
    for nom, base, ident, mdp in SITES:
        print(f"--- {nom} ---")
        ctx = nav.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
        page = ctx.new_page()
        page.on("pageerror", lambda e: erreurs_js.append(f"{nom}: {e}"))
        connecter(page, base, ident, mdp)
        page.goto(base + "/allemagne/assistante", wait_until="networkidle", timeout=90000)
        titre = page.title()
        if "Aupairworld Mada" not in titre:
            problemes.append(f"{nom}: titre sans le nom ({titre!r})")

        t = demander(page, "Es-tu ChatGPT ?")
        if "Aupairworld Mada" not in t:
            problemes.append(f"{nom}: « Es-tu ChatGPT ? » ne se nomme pas")
        if "pas gpt" not in t.lower() and "ni gpt" not in t.lower():
            problemes.append(f"{nom}: ne dit pas qu'elle n'est pas GPT")
        if "**" in t:
            problemes.append(f"{nom}: markdown brut dans l'identité")
        page.screenshot(path=str(SORTIE / f"{nom}_identite.png"), full_page=True)

        t = demander(page, "Quelles sont les fonctions de la plateforme ?")
        if not any(m in t for m in ("cours", "Battle", "bulletin", "examens")):
            problemes.append(f"{nom}: les fonctions de la plateforme ne répondent pas")

        t = demander(page, "Comment voir mon bulletin ?")
        if "bulletin" not in t.lower():
            problemes.append(f"{nom}: le bulletin ne répond pas")
        if "**" in t:
            problemes.append(f"{nom}: markdown brut dans la réponse plateforme")
        page.screenshot(path=str(SORTIE / f"{nom}_plateforme.png"), full_page=True)

        t = demander(page, "Combien gagne un au-pair ?")
        if "280 €/mois" not in t:
            problemes.append(f"{nom}: l'allemagne (280 €) ne répond plus")
        if "Source :" not in t:
            problemes.append(f"{nom}: source absente")

        t = demander(page, "Quelle est la recette du koba ?").lower()
        if "plateforme" not in t or "allemagne" not in t:
            problemes.append(f"{nom}: le refus hors sujet est incorrect")
        page.screenshot(path=str(SORTIE / f"{nom}_hors_sujet.png"), full_page=True)

        # le widget, sur une autre page
        page.goto(base + "/allemagne/aupair", wait_until="networkidle", timeout=90000)
        page.locator("[data-assistante-bouton]").click()
        page.wait_for_timeout(500)
        entete = page.locator(".de-assistante-tete").inner_text()
        if "Aupairworld Mada" not in entete:
            problemes.append(f"{nom}: widget sans le nom")
        page.locator("[data-assistante-suggestion]").first.click()
        page.wait_for_timeout(2500)
        if page.locator("[data-assistante-fil] .de-msg").count() < 2:
            problemes.append(f"{nom}: le widget ne répond pas")
        page.keyboard.press("Escape"); page.wait_for_timeout(300)
        if page.locator("[data-assistante-panneau]").is_visible():
            problemes.append(f"{nom}: Échap ne ferme pas")
        page.screenshot(path=str(SORTIE / f"{nom}_widget.png"))

        dep = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if dep > 1:
            problemes.append(f"{nom}: débordement {dep} px")
        ctx.close()

        # mobile
        ctx = nav.new_context(viewport={"width": 390, "height": 844}, locale="fr-FR")
        page = ctx.new_page()
        page.on("pageerror", lambda e: erreurs_js.append(f"{nom}/mobile: {e}"))
        connecter(page, base, ident, mdp)
        page.goto(base + "/allemagne/demarches", wait_until="networkidle", timeout=90000)
        bouton = page.locator("[data-assistante-bouton]").bounding_box()
        barre = page.locator(".mobile-tabs").bounding_box()
        if bouton and barre and bouton["y"] + bouton["height"] > barre["y"] + 1:
            problemes.append(f"{nom}: le bouton recouvre la barre mobile")
        d = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if d > 1:
            problemes.append(f"{nom}: débordement mobile {d} px")
        page.screenshot(path=str(SORTIE / f"{nom}_mobile.png"))
        ctx.close()
    nav.close()

if __name__ == "__main__":
    with sync_playwright() as pw:
        controler(pw)
    for e in erreurs_js[:8]:
        problemes.append(f"JS {e}")
    print()
    if problemes:
        print("PROBLÈMES :")
        for p in problemes: print("  -", p)
        sys.exit(1)
    print("Production 1.041.6 : les deux sites sont bons.")
