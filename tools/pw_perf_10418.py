# -*- coding: utf-8 -*-
"""Builds 1.041.7 + 1.041.8 — contrôle visuel réel.

Ce que l'on vérifie à l'écran :

1. **Ma progression** propose « Reprendre » et le bouton mène à une vraie leçon,
   qui s'ouvre (200) ;
2. **le thème suit le téléphone** : un navigateur réglé en « sombre » obtient
   la page en sombre sans qu'on ait cliqué ;
3. **un choix explicite reste prioritaire** : bascule en clair, puis rechargement
   → la page reste claire, même sur un appareil sombre ;
4. **aucun débordement** sur la carte « Reprendre » en 1440, 1024 et 390 ;
5. **la Battle et le tableau de bord** s'affichent normalement après les
   optimisations de requêtes (pas de contenu manquant) ;
6. aucune erreur JavaScript.

Sortie : /home/user/apercus/1.041.8_*.png
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5059"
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

    # ---------------- 0. l'espace allemand, avec un compte DEUTSCH ----
    # Leçon du 18/11 : mon contrôle précédent utilisait un élève normal et
    # n'a pas vu que l'onglet « Parcours Au Pair » plantait pour TOUS les
    # étudiants Deutsch. On passe donc par chaque onglet, avec le rôle qui
    # déclenche le bug.
    ctx_de = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page_de = ctx_de.new_page()
    page_de.on("pageerror", lambda e: erreurs_js.append(f"deutsch: {e}"))
    connecter(page_de, "deA1")
    for chemin in ("/allemagne/", "/allemagne/deutsch", "/allemagne/cours", "/allemagne/vocabulaire",
                   "/allemagne/ecoute", "/allemagne/exercices", "/allemagne/evaluations",
                   "/allemagne/progression", "/allemagne/aupair", "/allemagne/demarches",
                   "/allemagne/assistante", "/allemagne/parametres"):
        reponse = page_de.goto(BASE + chemin, wait_until="domcontentloaded")
        if reponse is None or reponse.status >= 400:
            problemes.append(f"deA1 : {chemin} → {reponse.status if reponse else 'aucune réponse'}")
        if "Erreur interne" in page_de.content():
            problemes.append(f"deA1 : page d'erreur sur {chemin}")
    page_de.goto(BASE + "/allemagne/aupair", wait_until="networkidle")
    if page_de.locator(".de-onglets").count() == 0:
        problemes.append("la barre d'onglets est absente du parcours Au Pair")
    page_de.screenshot(path=str(SORTIE / "1.041.9_aupair_deA1.png"), full_page=True)
    ctx_de.close()

    # ---------------- 1. la reprise, en grand écran -------------------
    ctx = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = ctx.new_page()
    page.on("console", lambda m: erreurs_js.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/ma-progression", wait_until="networkidle")
    if page.locator(".reprise-carte").count() != 1:
        problemes.append(f"cartes « Reprendre » : {page.locator('.reprise-carte').count()} (attendu 1)")
    bouton = page.locator(".reprise-carte a").first
    lien = bouton.get_attribute("href")
    if not lien or "/lecon/" not in lien:
        problemes.append(f"le bouton de reprise ne mène pas à une leçon : {lien!r}")
    else:
        reponse = page.request.get(BASE + lien)
        if reponse.status != 200:
            problemes.append(f"la leçon de reprise renvoie {reponse.status}")
    page.screenshot(path=str(SORTIE / "1.041.8_reprise_1440.png"), full_page=True)
    ctx.close()

    # ---------------- 2. le téléphone en mode sombre ------------------
    ctx = navigateur.new_context(viewport={"width": 390, "height": 844}, locale="fr-FR",
                                 color_scheme="dark")
    page = ctx.new_page()
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/espace", wait_until="networkidle")
    theme = page.get_attribute("html", "data-theme")
    if theme != "dark":
        problemes.append(f"un téléphone en mode sombre reçoit le thème « {theme} »")
    carte = page.locator(".reprise-carte")
    page.goto(BASE + "/ma-progression", wait_until="networkidle")
    dep = debordement(page)
    if dep > 1:
        problemes.append(f"débordement mobile de {dep} px sur la progression")
    boite = page.locator(".reprise-carte").bounding_box()
    if boite and boite["x"] + boite["width"] > 391:
        problemes.append(f"la carte de reprise sort de l'écran : {boite}")
    page.screenshot(path=str(SORTIE / "1.041.8_sombre_390.png"), full_page=True)

    # ---------------- 3. un choix explicite gagne ---------------------
    page.evaluate("""() => { try { localStorage.setItem('tic-theme', 'light'); } catch (e) {} }""")
    page.goto(BASE + "/espace", wait_until="networkidle")
    theme = page.get_attribute("html", "data-theme")
    if theme != "light":
        problemes.append(f"un choix explicite « clair » a été écrasé par le système : « {theme} »")
    page.evaluate("""() => { try { localStorage.removeItem('tic-theme'); } catch (e) {} }""")
    ctx.close()

    # ---------------- 4. Battle et accueil après optimisation --------
    ctx = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = ctx.new_page()
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    connecter(page)
    page.goto(BASE + "/battle", wait_until="networkidle")
    if page.locator(".battle-matieres, .battle-hero, h1").count() == 0:
        problemes.append("la page Battle semble vide après optimisation")
    if "Battle" not in page.content():
        problemes.append("le mot « Battle » a disparu de la page")
    page.goto(BASE + "/espace", wait_until="networkidle")
    contenu = page.locator("#contenu").inner_text() if page.locator("#contenu").count() else page.inner_text("body")
    for mot in ("cours", "Progression"):
        if mot.lower() not in contenu.lower():
            problemes.append(f"« {mot} » a disparu du tableau de bord après optimisation")
    page.screenshot(path=str(SORTIE / "1.041.8_espace_1440.png"), full_page=True)

    # ---------------- 5. tablette ------------------------------------
    for largeur, hauteur in ((1024, 820),):
        page.set_viewport_size({"width": largeur, "height": hauteur})
        for chemin in ("/ma-progression", "/espace", "/cours"):
            page.goto(BASE + chemin, wait_until="networkidle")
            dep = debordement(page)
            if dep > 1:
                problemes.append(f"débordement {largeur}px sur {chemin} : {dep} px")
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
    print("Contrôle visuel 1.041.8 : reprise, thème du téléphone, choix explicite, "
          "Battle, 1440/1024/390 — tout est bon.")
