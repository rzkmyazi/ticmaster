# -*- coding: utf-8 -*-
"""Captures de contrôle 1.040.0 (2ᵉ passe) : évaluations, actions, classement.

Vérifie aussi, à la volée, qu'aucune page ne déborde horizontalement
(320 / 390 / 768 / 1440) et qu'aucune erreur JavaScript n'apparaît.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5057"
MDP = "MotDePasse2026!"
SORTIE = Path("/home/user/apercus")
SORTIE.mkdir(exist_ok=True)
LARGEURS = (("320", 320), ("390", 390), ("768", 768), ("1440", 1440))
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
        lien = page.locator(".bv-continuer, a[data-continuer]").first
        with page.expect_navigation(wait_until="domcontentloaded"):
            lien.click()
        page.wait_for_load_state("networkidle")


def verifier_largeurs(page, nom, url):
    for etiquette, largeur in LARGEURS:
        page.set_viewport_size({"width": largeur, "height": 900})
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        debord = page.evaluate(
            "() => { const d = document.documentElement;"
            " return Math.max(d.scrollWidth, document.body.scrollWidth) - d.clientWidth; }"
        )
        if debord > 2:
            erreurs.append(f"[{nom} {etiquette}px] débordement horizontal de {debord}px")
        else:
            constats.append(f"{nom} {etiquette}px : pas de débordement")
        if etiquette in ("390", "1440"):
            page.screenshot(path=str(SORTIE / f"1.040.0_{nom}_{etiquette}.png"), full_page=True)
    page.set_viewport_size({"width": 1440, "height": 900})


def main() -> int:
    with sync_playwright() as p:
        nav = p.chromium.launch()
        ctx = nav.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR")
        ctx.on("console", lambda m: _console(m, m.page.url if m.page else "?"))
        page = ctx.new_page()

        # --- Étudiant A1 : évaluations, cours, battle (classement)
        connexion(page, "deA1")
        page.goto(f"{BASE}/allemagne/evaluations", wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        texte = page.inner_text("body")
        if "Deine Prüfungen" not in texte:
            erreurs.append("évaluations : titre allemand absent")
        if re.search(r"\b(a2|b1|b2)-\d\d\b", texte):
            erreurs.append("évaluations A1 : une clé d'un autre niveau apparaît")
        if "a1-01" not in texte:
            erreurs.append("évaluations A1 : les leçons A1 manquent")
        constats.append("évaluations : seulement les leçons A1")

        page.goto(f"{BASE}/battle/allemagne", wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        if "Classement" not in page.inner_text("body"):
            erreurs.append("battle : le classement n'apparaît pas")
        else:
            constats.append("battle Allemagne : classement affiché")
        verifier_largeurs(page, "evaluations_a1", f"{BASE}/allemagne/evaluations")

        # --- Super admin : panneau, menu d'actions, fiche, modification
        ctx2 = nav.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR")
        ctx2.on("console", lambda m: _console(m, m.page.url if m.page else "?"))
        admin = ctx2.new_page()
        connexion(admin, "root")
        admin.goto(f"{BASE}/admin/deutsch/", wait_until="domcontentloaded")
        admin.wait_for_load_state("networkidle")
        corps = admin.inner_text("body")
        for libelle in ("Voir le profil", "Modifier", "Gérer", "Suspendre"):
            if libelle not in corps:
                erreurs.append(f"panneau : action « {libelle} » absente")
        constats.append("panneau : actions du tableau présentes")

        # le menu « Gérer » s'ouvre et propose les actions attendues
        admin.locator("details.deu-more summary").first.click()
        menu = admin.locator("details.deu-more[open]").first.inner_text()
        for libelle in ("Changer le niveau", "Gérer les permissions", "Supprimer le compte"):
            if libelle not in menu:
                erreurs.append(f"menu Gérer : « {libelle} » absent")
        constats.append("menu Gérer : niveau, permissions, suppression")
        admin.screenshot(path=str(SORTIE / "1.040.0_actions_tableau_1440.png"), full_page=True)
        admin.locator("details.deu-more summary").first.click()

        # fiche : bloc identité, on renomme un étudiant puis on vérifie
        admin.goto(f"{BASE}/admin/deutsch/", wait_until="domcontentloaded")
        admin.wait_for_load_state("networkidle")
        ligne = admin.locator("tr", has_text="@deA1").first
        with admin.expect_navigation(wait_until="domcontentloaded"):
            ligne.locator("a", has_text="Voir le profil").click()
        admin.wait_for_load_state("networkidle")
        if "Identité et contact" not in admin.inner_text("body"):
            erreurs.append("fiche : bloc identité absent")
        admin.fill("#first_name", "Nina")
        admin.fill("#last_name", "Andria")
        admin.fill("#full_name", "Nina A1 — test")
        with admin.expect_navigation(wait_until="domcontentloaded"):
            admin.click("form[action$='/modifier'] button[type='submit']")
        admin.wait_for_load_state("networkidle")
        if "Identité mise à jour" not in admin.inner_text("body"):
            erreurs.append("fiche : la confirmation de modification n'apparaît pas")
        else:
            constats.append("fiche : identité modifiable et confirmée")
        admin.screenshot(path=str(SORTIE / "1.040.0_fiche_identite_1440.png"), full_page=True)

        verifier_largeurs(admin, "evaluations_admin", f"{BASE}/admin/deutsch/")

        # --- Étudiant A1 : la modification est bien visible côté élève
        page.set_viewport_size({"width": 1440, "height": 900})
        page.goto(f"{BASE}/allemagne/espace", wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        if "Nina A1 — test" not in page.inner_text("body"):
            erreurs.append("espace élève : le nouveau nom n'apparaît pas")
        else:
            constats.append("espace élève : nom mis à jour")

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
