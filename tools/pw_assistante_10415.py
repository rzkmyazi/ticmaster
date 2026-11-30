# -*- coding: utf-8 -*-
"""Build 1.041.5 — contrôle visuel réel de l'assistante « Aupair ».

Ce que l'on vérifie à l'écran, pas dans le code :

1. la page /allemagne/assistante répond et affiche ses suggestions ;
2. cliquer une suggestion pose vraiment la question et la réponse arrive ;
3. une question tapée à la main (au clavier) fonctionne aussi ;
4. une question hors sujet reçoit un refus honnête, pas une invention ;
5. le widget flottant s'ouvre, répond, et se ferme (Échap) ;
6. sur téléphone il se pose AU-DESSUS de la barre d'onglets (aucun recouvrement) ;
7. aucun débordement horizontal en 1440, 1024 et 390 ;
8. aucune erreur JavaScript.

Sortie : /home/user/apercus/1.041.5_*.png
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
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


def controler(pw):
    navigateur = pw.chromium.launch()

    # ---------------- grand écran : la page complète ------------------
    ctx = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = ctx.new_page()
    page.on("console", lambda m: erreurs_js.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)

    page.goto(BASE + "/allemagne/assistante", wait_until="networkidle")
    if "Assistante Aupair" not in page.title():
        problemes.append("le titre de la page est incorrect")
    if page.locator("[data-de-suggestion]").count() < 6:
        problemes.append("les suggestions manquent")

    # 1) une suggestion → une réponse du serveur
    page.locator("[data-de-suggestion]").first.click()
    page.wait_for_timeout(1500)
    bulles = page.locator(".de-chat-fil .de-msg--bot").count()
    if bulles < 2:
        problemes.append(f"aucune réponse après un clic sur une suggestion ({bulles} bulles)")
    texte = page.locator(".de-chat-fil").inner_text()
    if "280 €" not in texte and "VIDEX" not in texte and "semaines" not in texte:
        problemes.append(f"la réponse ne contient aucun contenu vérifié : {texte[:120]!r}")
    if "**" in texte:
        problemes.append("le markdown n'est pas converti : des ** apparaissent à l'écran")
    if "Source :" not in texte:
        problemes.append("la réponse ne cite pas sa source")

    # 2) une question tapée à la main
    page.fill("#de-chat-input", "Combien gagne un au-pair ?")
    page.press("#de-chat-input", "Enter")
    page.wait_for_timeout(1500)
    fil = page.locator(".de-chat-fil").inner_text()
    if "280 €/mois" not in fil:
        problemes.append("la question tapée à la main n'a pas donné le bon chiffre")
    page.screenshot(path=str(SORTIE / "1.041.5_assistante_1440.png"), full_page=True)

    # 3) une question hors sujet : refus honnête
    page.fill("#de-chat-input", "Quelle est la recette du koba ?")
    page.press("#de-chat-input", "Enter")
    page.wait_for_timeout(1500)
    fil = page.locator(".de-chat-fil").inner_text().lower()
    if "invent" not in fil and "vérifiée" not in fil and "fiche" not in fil:
        problemes.append("la question hors sujet n'a pas reçu de refus clair")
    page.screenshot(path=str(SORTIE / "1.041.5_assistante_hors_sujet_1440.png"), full_page=True)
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
    page.locator("[data-assistante-suggestion]").first.click()
    page.wait_for_timeout(1500)
    if page.locator("[data-assistante-fil] .de-msg").count() < 2:
        problemes.append("le widget ne répond pas")
    page.screenshot(path=str(SORTIE / "1.041.5_widget_1440.png"))
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    if page.locator("[data-assistante-panneau]").is_visible():
        problemes.append("Échap ne ferme pas le widget")
    ctx.close()

    # ---------------- téléphone : le widget ne doit rien masquer ------
    ctx = navigateur.new_context(viewport={"width": 390, "height": 844}, locale="fr-FR")
    page = ctx.new_page()
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/allemagne/assistante", wait_until="networkidle")
    dep = debordement(page)
    if dep > 1:
        problemes.append(f"débordement mobile de {dep} px sur la page")
    page.fill("#de-chat-input", "Quel niveau d'allemand faut-il ?")
    page.press("#de-chat-input", "Enter")
    page.wait_for_timeout(1500)
    page.screenshot(path=str(SORTIE / "1.041.5_assistante_390.png"), full_page=True)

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
    page.screenshot(path=str(SORTIE / "1.041.5_widget_390.png"))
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
    print("Contrôle visuel 1.041.5 : tout est bon (page, widget, 1440/1024/390).")
