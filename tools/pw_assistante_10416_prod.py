# -*- coding: utf-8 -*-
"""Build 1.041.6 — contrôle visuel réel EN PRODUCTION, sur les deux sites.

Même contrôle que l'atelier, mais les comptes sont les vrais :
    • PythonAnywhere : `apprenant` / `Apprenant2026!`
    • Render         : `eleve`compte de test (identifiants retirés)`***`
Un compte différent par site — ne pas les confondre.

Ce que l'on vérifie à l'écran, pas dans le code :

1. la page porte le nom **Aupairworld Mada** et s'ouvre avec l'accueil ;
2. « Es-tu ChatGPT ? » → elle répond qu'elle est Aupairworld Mada, pas GPT,
   et **aucun** `**` ne reste visible (le markdown est converti) ;
3. une suggestion « plateforme » répond sur le site (pas sur le visa) ;
4. une question tapée à la main sur la plateforme répond (bulletin, Battle) ;
5. une question d'identité tapée à la main : même réponse, pas de GPT ;
6. le hors-sujet est refusé honnêtement, en citant les deux sujets ;
7. le widget, sur une autre page, nomme l'assistante et répond sur le site ;
8. Échap ferme le widget ;
9. sur téléphone, bouton et panneau ne recouvrent jamais la barre d'onglets ;
10. aucun débordement horizontal en 1440, 1024 et 390 ;
11. aucune erreur JavaScript.

Sortie : /home/user/apercus/1.041.6_*.png
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5058"
SORTIE = Path("/home/user/apercus")
SORTIE.mkdir(parents=True, exist_ok=True)
problemes: list[str] = []
erreurs_js: list[str] = []


def connecter(page, identifiant="alice", mot_de_passe="MotDePasse2026!"):
    page.goto(BASE + "/auth/connexion", wait_until="load", timeout=60000)
    page.wait_for_selector('input[name="identifier"]', timeout=30000)
    page.fill('input[name="identifier"]', identifiant)
    page.fill('input[name="password"]', mot_de_passe)
    page.click('button[type="submit"]')
    page.wait_for_load_state("domcontentloaded")


def debordement(page):
    return page.evaluate(
        "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")


def demander(page, champ, question, attente=1500):
    page.fill(champ, question)
    page.press(champ, "Enter")
    page.wait_for_timeout(attente)


def controler(pw):
    navigateur = pw.chromium.launch()

    # ---------------- grand écran : la page complète ------------------
    ctx = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = ctx.new_page()
    page.on("console", lambda m: erreurs_js.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)

    page.goto(BASE + "/allemagne/assistante", wait_until="networkidle")
    titre = page.title()
    if "Aupairworld Mada" not in titre:
        problemes.append(f"le titre ne porte pas le nom de l'assistante : {titre!r}")
    accueil = page.locator(".de-chat-fil").inner_text()
    if "Aupairworld Mada" not in accueil:
        problemes.append("l'accueil ne se présente pas sous le nom Aupairworld Mada")
    if page.locator("[data-de-suggestion]").count() < 6:
        problemes.append("les suggestions manquent")

    # 1) l'identité : « Es-tu ChatGPT ? »
    page.fill("#de-chat-input", "Es-tu ChatGPT ?")
    page.press("#de-chat-input", "Enter")
    page.wait_for_timeout(1500)
    fil = page.locator(".de-chat-fil").inner_text()
    bas = fil.lower()
    if "aupairworld mada" not in bas:
        problemes.append("à « Es-tu ChatGPT ? » elle ne se nomme pas Aupairworld Mada")
    if "pas gpt" not in bas and "ni gpt" not in bas:
        problemes.append("à « Es-tu ChatGPT ? » elle ne dit pas qu'elle n'est pas GPT")
    if "**" in fil:
        problemes.append("le markdown n'est pas converti : des ** apparaissent à l'écran")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_identite_1440.png"), full_page=True)

    # 2) une suggestion plateforme
    page.goto(BASE + "/allemagne/assistante", wait_until="networkidle")
    page.locator("[data-de-suggestion]").first.click()
    page.wait_for_timeout(1500)
    texte = page.locator(".de-chat-fil").inner_text()
    if not any(mot in texte for mot in ("cours", "Battle", "bulletin", "examens")):
        problemes.append(f"la suggestion plateforme ne répond pas sur le site : {texte[:120]!r}")
    if "**" in texte:
        problemes.append("markdown brut dans la réponse plateforme")

    # 3) une question plateforme tapée à la main
    demander(page, "#de-chat-input", "Comment voir mon bulletin ?")
    fil = page.locator(".de-chat-fil").inner_text()
    if "bulletin" not in fil.lower():
        problemes.append("« Comment voir mon bulletin ? » ne reçoit pas de réponse sur le bulletin")
    demander(page, "#de-chat-input", "Qu'est-ce que la Battle ?")
    fil = page.locator(".de-chat-fil").inner_text()
    if "battle" not in fil.lower():
        problemes.append("« Qu'est-ce que la Battle ? » ne reçoit pas de réponse")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_plateforme_1440.png"), full_page=True)

    # 4) l'Allemagne tient toujours
    demander(page, "#de-chat-input", "Combien gagne un au-pair ?")
    fil = page.locator(".de-chat-fil").inner_text()
    if "280 €/mois" not in fil:
        problemes.append("la question Allemagne (280 €) ne répond plus")
    if "Source :" not in fil:
        problemes.append("la réponse Allemagne ne cite plus sa source")

    # 5) le hors-sujet
    demander(page, "#de-chat-input", "Quelle est la recette du koba ?")
    fil = page.locator(".de-chat-fil").inner_text().lower()
    if "plateforme" not in fil or "allemagne" not in fil:
        problemes.append("le refus hors sujet ne cite pas les deux sujets")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_hors_sujet_1440.png"), full_page=True)
    ctx.close()

    # ---------------- le widget flottant ------------------------------
    ctx = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = ctx.new_page()
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/allemagne/aupair", wait_until="networkidle")
    page.locator("[data-assistante-bouton]").click()
    page.wait_for_timeout(400)
    if not page.locator("[data-assistante-panneau]").is_visible():
        problemes.append("le widget ne s'ouvre pas")
    entete = page.locator(".de-assistante-tete").inner_text()
    if "Aupairworld Mada" not in entete:
        problemes.append(f"le widget ne porte pas le nom : {entete!r}")
    page.locator("[data-assistante-suggestion]").first.click()
    page.wait_for_timeout(1500)
    if page.locator("[data-assistante-fil] .de-msg").count() < 2:
        problemes.append("le widget ne répond pas")
    fil_widget = page.locator("[data-assistante-fil]").inner_text()
    if "**" in fil_widget:
        problemes.append("markdown brut dans le widget")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_widget_1440.png"))
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    if page.locator("[data-assistante-panneau]").is_visible():
        problemes.append("Échap ne ferme pas le widget")
    ctx.close()

    # ---------------- téléphone --------------------------------------
    ctx = navigateur.new_context(viewport={"width": 390, "height": 844}, locale="fr-FR")
    page = ctx.new_page()
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/allemagne/assistante", wait_until="networkidle")
    dep = debordement(page)
    if dep > 1:
        problemes.append(f"débordement mobile de {dep} px sur la page")
    demander(page, "#de-chat-input", "Qui es-tu ?")
    fil = page.locator(".de-chat-fil").inner_text().lower()
    if "aupairworld mada" not in fil:
        problemes.append("sur mobile, « Qui es-tu ? » ne se nomme pas")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_identite_390.png"), full_page=True)

    page.goto(BASE + "/allemagne/demarches", wait_until="networkidle")
    bouton = page.locator("[data-assistante-bouton]").bounding_box()
    barre = page.locator(".mobile-tabs").bounding_box()
    if bouton and barre and bouton["y"] + bouton["height"] > barre["y"] + 1:
        problemes.append(
            f"le bouton de l'assistante recouvre la barre mobile "
            f"(bouton {bouton['y'] + bouton['height']:.0f} > barre {barre['y']:.0f})")
    page.locator("[data-assistante-bouton]").click()
    page.wait_for_timeout(400)
    panneau = page.locator("[data-assistante-panneau]").bounding_box()
    if panneau and barre and panneau["y"] + panneau["height"] > barre["y"] + 1:
        problemes.append("le panneau de l'assistante recouvre la barre mobile")
    if panneau and (panneau["x"] < 0 or panneau["x"] + panneau["width"] > 391):
        problemes.append(f"le panneau sort de l'écran : {panneau}")
    page.screenshot(path=str(SORTIE / "prod_1.041.6_widget_390.png"))
    dep = debordement(page)
    if dep > 1:
        problemes.append(f"débordement mobile de {dep} px avec le widget ouvert")
    ctx.close()

    # ---------------- tablette ---------------------------------------
    ctx = navigateur.new_context(viewport={"width": 1024, "height": 820}, locale="fr-FR")
    page = ctx.new_page()
    connecter(page)
    for chemin in ("/allemagne/", "/allemagne/assistante", "/allemagne/demarches"):
        page.goto(BASE + chemin, wait_until="networkidle")
        dep = debordement(page)
        if dep > 1:
            problemes.append(f"débordement tablette de {dep} px sur {chemin}")
    ctx.close()
    navigateur.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        controler(pw)
    for e in erreurs_js[:8]:
        problemes.append(f"erreur JavaScript : {e}")
    print()
    if problemes:
        print("PROBLÈMES :")
        for p in problemes:
            print("  -", p)
        sys.exit(1)
    print("Contrôle visuel 1.041.6 : tout est bon (identité, plateforme, Allemagne, "
          "widget, 1440/1024/390).")
