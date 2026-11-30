# -*- coding: utf-8 -*-
"""Build 1.041.4 — contrôle visuel réel de « Visa & démarches ».

Ce que l'on vérifie, à l'écran (pas dans le code) :

1. la page /allemagne/demarches s'ouvre pour un élève et pour la super admin ;
2. les 15 pièces se cochent, le compteur suit, et la coche survit au
   rechargement (localStorage) ;
3. le calendrier recalcule quand on change la date ;
4. aucun débordement horizontal en 1440, 1024 (tablette) et 390 (téléphone) ;
5. les pages enrichies (accueil, Au Pair) n'ont pas débordé non plus ;
6. aucune erreur JavaScript dans la console.

Sortie : /home/user/apercus/1.041.4_*.png
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
SORTIE = Path("/home/user/apercus")
SORTIE.mkdir(parents=True, exist_ok=True)
problemes: list[str] = []
erreurs_js: list[str] = []


def connecter(page, identifiant, mot_de_passe="MotDePasse2026!"):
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
    for largeur, hauteur, nom in ((1440, 1000, "1440"), (1024, 820, "1024"), (390, 844, "390")):
        contexte = navigateur.new_context(viewport={"width": largeur, "height": hauteur},
                                          locale="fr-FR", service_workers="block",
                                          timezone_id="Indian/Antananarivo")
        page = contexte.new_page()
        page.on("console", lambda m: erreurs_js.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: erreurs_js.append(str(e)))
        connecter(page, "alice")

        # ---------- la page des démarches ----------
        page.goto(BASE + "/allemagne/demarches", wait_until="networkidle")
        titre = page.inner_text("h2")
        if "visa" not in page.inner_text("body").lower():
            problemes.append(f"{nom} : la page démarches ne parle pas du visa")
        n_pieces = page.locator(".de-check").count()
        if n_pieces != 15:
            problemes.append(f"{nom} : {n_pieces} pièces au lieu de 15")
        n_chiffres = page.locator(".de-compteur-valeur").count()
        if n_chiffres < 9:
            problemes.append(f"{nom} : {n_chiffres} chiffres affichés au lieu de 9")

        # cocher trois pièces : le compteur doit suivre
        cases = page.locator(".de-check input")
        for i in range(3):
            cases.nth(i).check()
        page.wait_for_timeout(150)
        compte = page.inner_text("#de-check-compte")
        if not compte.startswith("3 / 15"):
            problemes.append(f"{nom} : compteur = {compte!r} après 3 coches")

        # rechargement : la coche doit tenir
        page.reload(wait_until="networkidle")
        compte = page.inner_text("#de-check-compte")
        if not compte.startswith("3 / 15"):
            problemes.append(f"{nom} : la coche n'a pas survécu au rechargement ({compte!r})")
        page.locator("[data-de-check-reset]").click()
        page.wait_for_timeout(150)
        if not page.inner_text("#de-check-compte").startswith("0 / 15"):
            problemes.append(f"{nom} : la réinitialisation ne remet pas le compteur à zéro")

        # ---------- le calendrier ----------
        depart = (date.today() + timedelta(weeks=70)).isoformat()
        page.fill("#de-depart", depart)
        page.dispatch_event("#de-depart", "change")
        page.wait_for_timeout(900)
        etat = page.inner_text("#de-calendrier-etat")
        if "semaines" not in etat:
            problemes.append(f"{nom} : le calendrier n'a pas répondu ({etat!r})")
        if "manque" in etat.lower():
            problemes.append(f"{nom} : 70 semaines jugées insuffisantes ({etat!r})")
        if page.locator("#de-calendrier-texte .de-jalon").count() < 3:
            problemes.append(f"{nom} : le calendrier n'affiche pas ses étapes")

        dep = debordement(page)
        if dep > 1:
            problemes.append(f"{nom} : débordement de {dep} px sur les démarches")
        page.screenshot(path=str(SORTIE / f"1.041.4_demarches_{nom}.png"), full_page=True)
        print(f"  démarches {nom:>5}  pièces={n_pieces}  calendrier={etat[:60]!r}  dép débord={dep}")

        # ---------- l'accueil et le parcours Au Pair ----------
        for chemin, attendu in (("/allemagne/", "La réalité du départ"),
                                ("/allemagne/aupair", "Les conditions réelles")):
            page.goto(BASE + chemin, wait_until="networkidle")
            if attendu not in page.inner_text("body"):
                problemes.append(f"{nom} : {chemin} ne montre pas « {attendu} »")
            dep = debordement(page)
            if dep > 1:
                problemes.append(f"{nom} : débordement de {dep} px sur {chemin}")
            page.screenshot(path=str(SORTIE / f"1.041.4_{chemin.strip('/').split('/')[-1]}_{nom}.png"),
                            full_page=True)

        # ---------- l'onglet « Visa & démarches » existe partout ----------
        page.goto(BASE + "/allemagne/deutsch", wait_until="networkidle")
        if "Visa" not in page.inner_text(".de-onglets"):
            problemes.append(f"{nom} : l'onglet Visa n'apparaît pas dans la navigation")
        contexte.close()

    # ---------- la super admin voit la même page ----------
    contexte = navigateur.new_context(viewport={"width": 1440, "height": 1000}, locale="fr-FR")
    page = contexte.new_page()
    connecter(page, "root")
    page.goto(BASE + "/allemagne/demarches", wait_until="networkidle")
    if page.locator(".de-check").count() != 15:
        problemes.append("root : la page démarches est incomplète")
    page.screenshot(path=str(SORTIE / "1.041.4_demarches_root_1440.png"), full_page=True)
    contexte.close()
    navigateur.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        controler(pw)
    if erreurs_js:
        for e in erreurs_js[:8]:
            problemes.append(f"erreur JavaScript : {e}")
    print()
    if problemes:
        print("PROBLÈMES :")
        for p in problemes:
            print("  -", p)
        sys.exit(1)
    print("Contrôle visuel 1.041.4 : tout est bon (1440 / 1024 / 390 + super admin).")
