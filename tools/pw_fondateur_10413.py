# -*- coding: utf-8 -*-
"""Build 1.041.3 — le profil du fondateur (Aupairworld MADA).

Contrôle visuel réel : on se connecte en super administrateur, on vérifie la
photo, le nom, le lien de la barre latérale et la fiche « à propos » ; puis on
vérifie qu'un élève et un professeur gardent leur propre profil.
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
SORTIE = Path("/home/user/apercus")
LIEN = "https://www.facebook.com/aupariworldmada"
NOM = "Aupairworld MADA"
problemes: list[str] = []


def connecter(page, identifiant, mot_de_passe):
    page.goto(BASE + "/auth/connexion", wait_until="load", timeout=60000)
    page.wait_for_selector('input[name="identifier"]', timeout=30000)
    page.fill('input[name="identifier"]', identifiant)
    page.fill('input[name="password"]', mot_de_passe)
    page.click('button[type="submit"]')
    page.wait_for_load_state("domcontentloaded")


def controler(pw):
    navigateur = pw.chromium.launch()
    for largeur, hauteur, suffixe in ((1440, 1000, "1440"), (390, 844, "390")):
        contexte = navigateur.new_context(viewport={"width": largeur, "height": hauteur},
                                          locale="fr-FR",
                                          service_workers="block")
        page = contexte.new_page()
        connecter(page, "root", "MotDePasse2026!")
        page.goto(BASE + "/admin/", wait_until="networkidle")
        # le nom et la photo
        if NOM not in page.inner_text("body"):
            problemes.append(f"fondateur {suffixe} : le nom {NOM} n'apparaît pas")
        chargee = page.evaluate(
            "() => { const i = document.querySelector('.avatar-img');"
            " return i ? i.complete && i.naturalWidth > 0 : false; }")
        if not chargee:
            problemes.append(f"fondateur {suffixe} : la photo ne se charge pas")
        lien = page.get_attribute(".sb-profil", "href")
        if lien != LIEN:
            problemes.append(f"fondateur {suffixe} : le profil ouvre {lien!r}")
        debordement = page.evaluate(
            "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if debordement > 1:
            problemes.append(f"fondateur {suffixe} : débordement {debordement} px")
        page.screenshot(path=str(SORTIE / f"1.041.3_fondateur_{suffixe}.png"))
        print(f"  fondateur {suffixe:>5}  photo={'ok' if chargee else 'KO'}  lien={lien}")

        # la fiche « à propos » : photo + bouton vers la page officielle
        page.goto(BASE + "/a-propos", wait_until="networkidle")
        if LIEN not in page.content():
            problemes.append(f"à-propos {suffixe} : le lien officiel manque")
        page.screenshot(path=str(SORTIE / f"1.041.3_apropos_{suffixe}.png"))

        # les autres rôles gardent leur profil
        page.goto(BASE + "/auth/deconnexion", wait_until="load", timeout=60000)
        for identifiant, etiquette in (("alice", "eleve"), ("prof", "professeur")):
            connecter(page, identifiant, "MotDePasse2026!")
            page.goto(BASE + "/espace" if identifiant == "alice" else BASE + "/admin/",
                      wait_until="networkidle")
            lien_role = page.get_attribute(".sb-profil", "href")
            if lien_role != "/mon-profil":
                problemes.append(f"{etiquette} {suffixe} : le profil ouvre {lien_role!r}")
            if LIEN in page.content():
                problemes.append(f"{etiquette} {suffixe} : le lien du fondateur fuit")
            page.goto(BASE + "/auth/deconnexion", wait_until="load", timeout=60000)
        contexte.close()
    navigateur.close()


def main() -> int:
    with sync_playwright() as pw:
        controler(pw)
    print("\n--- Problèmes ---")
    if problemes:
        for p in problemes:
            print("  ✘", p)
        return 1
    print("  Aucun : photo chargée, nom, lien du fondateur, autres rôles intacts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
