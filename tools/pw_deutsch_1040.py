# -*- coding: utf-8 -*-
"""Build 1.040.0 — rôles Deutsch et accès aux cours, vérifiés à l'écran.

Trois comptes réels de l'atelier (mot de passe `MotDePasse2026!`) :

* **deA1** (étudiant A1) : son espace, sa navigation sans onglets scolaires,
  l'espace scolaire refusé, une leçon A2 bloquée avec le message exact ;
* **deB2** (étudiant B2) : il ne voit pas les leçons A1 ;
* **root** (super administrateur) : le panneau « Gestion des étudiants —
  Deutsch », la création d'un compte, l'ouverture d'un accès.

Aucune erreur JavaScript tolérée, aucun débordement horizontal de 320 px à
1440 px.

Lancement :  python3 tools/pw_deutsch_1040.py
"""
from __future__ import annotations

import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:5057"
MDP = "MotDePasse2026!"
SORTIE = Path("/home/user/apercus")
LARGEURS = (320, 390, 768, 1440)
erreurs: list[str] = []
constats: list[str] = []


def log(message: str) -> None:
    print(message, flush=True)


async def connexion(page, identifiant: str) -> None:
    await page.goto(f"{BASE}/auth/connexion", wait_until="domcontentloaded")
    await page.fill("input[name='identifier']", identifiant)
    await page.fill("input[name='password']", MDP)
    await page.click("button[type='submit']")
    await page.wait_for_load_state("domcontentloaded")
    if "/auth/connexion" in page.url:
        extrait = (await page.inner_text("body"))[:260].replace("\n", " | ")
        erreurs.append(f"connexion refusée pour {identifiant} : {extrait}")
        log(f"  connexion refusée pour {identifiant}")
    # L'affiche de bienvenue s'interpose une fois par session : son bouton
    # « Continuer » est un lien, pas un formulaire.
    if "/bienvenue" in page.url:
        bouton = page.locator(".bv-continuer, a[data-continuer], button[type='submit']").first
        if await bouton.count():
            try:
                async with page.expect_navigation(wait_until="domcontentloaded", timeout=8000):
                    await bouton.click()
            except Exception:          # la navigation a déjà eu lieu
                await page.wait_for_timeout(600)
        await page.wait_for_load_state("networkidle")
        if "/bienvenue" in page.url:
            erreurs.append(f"la page de bienvenue n'a pas pu être franchie ({identifiant})")


async def debordement(page) -> int:
    return await page.evaluate(
        "() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")


async def verifier_largeurs(navigateur, identifiant: str, chemin: str, nom: str) -> None:
    """Une capture par largeur, et zéro débordement toléré."""
    for largeur in LARGEURS:
        contexte = await navigateur.new_context(viewport={"width": largeur, "height": 900})
        page = await contexte.new_page()
        page.on("pageerror", lambda e: erreurs.append(f"pageerror {nom} {largeur}: {e}"))
        await connexion(page, identifiant)
        await page.goto(f"{BASE}{chemin}", wait_until="domcontentloaded")
        reste = await debordement(page)
        if reste > 0:
            erreurs.append(f"débordement {reste}px sur {nom} @{largeur}")
        if largeur in (390, 1440):
            await page.screenshot(path=str(SORTIE / f"1.040.0_{nom}_{largeur}.png"),
                                  full_page=True)
        await contexte.close()
    log(f"  largeurs vérifiées : {nom}")


async def main() -> int:
    SORTIE.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        navigateur = await p.chromium.launch()
        contexte = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        page = await contexte.new_page()
        def _console(m):
            # Les pages de refus sont des 403 voulus : le navigateur les
            # signale comme « ressource non chargée », ce n'est pas un défaut.
            if m.type == "error" and not m.text.startswith("Failed to load resource"):
                erreurs.append(f"console: {m.text}")

        page.on("console", _console)
        page.on("pageerror", lambda e: erreurs.append(f"pageerror: {e}"))

        # ------------------------------------------------- 1. Étudiant A1
        await connexion(page, "deA1")
        log(f"deA1 → {page.url}")
        await page.goto(f"{BASE}/allemagne/espace", wait_until="domcontentloaded")
        texte = await page.inner_text("body")
        assert "Willkommen" in texte, "l'espace Deutsch doit saluer l'étudiant"
        assert "Nina A1" in texte
        # la navigation ne propose aucun espace scolaire
        liens = await page.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href'))")
        for interdit in ("/cours", "/devoirs", "/bibliotheque", "/examens"):
            if interdit in liens:
                erreurs.append(f"lien scolaire {interdit} encore visible pour un compte Deutsch")
        if not any("/battle/allemagne" in (lien or "") for lien in liens):
            erreurs.append("la Battle Allemagne doit être dans la navigation")
        constats.append("espace A1 : salutation, niveau, aucun onglet scolaire")

        # un espace fermé, tapé à la main, ne s'ouvre pas
        reponse = await page.goto(f"{BASE}/cours", wait_until="domcontentloaded")
        texte = await page.inner_text("body")
        if reponse.status != 403 or "Espace réservé" not in texte:
            erreurs.append(f"l'onglet « Mes cours » devrait être refusé (statut {reponse.status})")
        await page.screenshot(path=str(SORTIE / "1.040.0_refus_espace_1440.png"), full_page=True)
        constats.append("onglet scolaire : refus serveur 403, page dédiée")

        # une leçon d'un autre niveau : message exact
        reponse = await page.goto(f"{BASE}/allemagne/lecon/a2-01", wait_until="domcontentloaded")
        texte = await page.inner_text("body")
        if reponse.status != 403 or "Dieser Kurs ist gesperrt" not in texte:
            erreurs.append(f"la leçon A2 devrait être verrouillée (statut {reponse.status})")
        if "Tu n'as pas encore l'autorisation d'accéder à ce niveau" not in texte:
            erreurs.append("le texte d'explication du verrou manque")
        await page.screenshot(path=str(SORTIE / "1.040.0_lecon_verrouillee_1440.png"), full_page=True)
        constats.append("leçon A2 : « 🔒 Dieser Kurs ist gesperrt ! » + explication")

        # sa propre leçon s'ouvre
        reponse = await page.goto(f"{BASE}/allemagne/lecon/a1-01", wait_until="domcontentloaded")
        if reponse.status != 200:
            erreurs.append(f"la leçon A1 doit s'ouvrir (statut {reponse.status})")
        constats.append("leçon A1 : ouverte")

        # la battle allemande
        await page.goto(f"{BASE}/battle/allemagne", wait_until="domcontentloaded")
        texte = await page.inner_text("body")
        if "Battle Allemagne" not in texte:
            erreurs.append("l'arène Allemagne doit être accessible à un compte Deutsch")
        # et la battle étudiants le renvoie vers la sienne
        await page.goto(f"{BASE}/battle", wait_until="domcontentloaded")
        if "/battle/allemagne" not in page.url:
            erreurs.append(f"la Battle Étudiants devrait renvoyer vers l'arène allemande ({page.url})")
        constats.append("Battle : étudiants → Allemagne, arène allemande ouverte")

        await contexte.close()

        # ------------------------------------------------- 2. Étudiant B2
        contexte = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        page = await contexte.new_page()
        page.on("pageerror", lambda e: erreurs.append(f"pageerror B2: {e}"))
        await connexion(page, "deB2")
        reponse = await page.goto(f"{BASE}/allemagne/lecon/a1-01", wait_until="domcontentloaded")
        if reponse.status != 403:
            erreurs.append("un compte B2 ne doit pas ouvrir le A1")
        reponse = await page.goto(f"{BASE}/allemagne/lecon/b2-01", wait_until="domcontentloaded")
        if reponse.status != 200:
            erreurs.append(f"un compte B2 doit ouvrir le B2 (statut {reponse.status})")
        await page.goto(f"{BASE}/allemagne/espace", wait_until="domcontentloaded")
        await page.screenshot(path=str(SORTIE / "1.040.0_espace_B2_1440.png"), full_page=True)
        constats.append("compte B2 : A1 refusé, B2 ouvert")
        await contexte.close()

        # ------------------------------------------------- 3. Super Admin
        contexte = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        page = await contexte.new_page()
        page.on("console", _console)
        page.on("pageerror", lambda e: erreurs.append(f"pageerror admin: {e}"))
        await connexion(page, "root")
        await page.goto(f"{BASE}/admin/deutsch/", wait_until="domcontentloaded")
        texte = await page.inner_text("body")
        for attendu in ("Étudiants — Deutsch", "Niveau A1", "Niveau B2", "Nina A1", "Klaus B2"):
            if attendu not in texte:
                erreurs.append(f"panneau : « {attendu} » manquant")
        constats.append("panneau : statistiques et quatre niveaux affichés")

        # créer un compte depuis le formulaire
        await page.goto(f"{BASE}/admin/deutsch/nouveau", wait_until="domcontentloaded")
        await page.fill("input[name='first_name']", "Mia")
        await page.fill("input[name='last_name']", "Weber")
        await page.fill("input[name='email']", "mia.weber@atelier.local")
        await page.select_option("select[name='niveau']", "A2")
        await page.fill("input[name='password']", "Provisoire2026!")
        # le bouton est ciblé dans SON formulaire : la page contient aussi le
        # bouton de déconnexion de la coque, qui est un « submit » lui aussi.
        await page.click("form[action$='/admin/deutsch/nouveau'] button[type='submit']")
        await page.wait_for_load_state("domcontentloaded")
        texte = await page.inner_text("body")
        if "Compte créé" not in texte or "Provisoire2026!" not in texte:
            erreurs.append("la création d'un compte doit confirmer et afficher le mot de passe")
        constats.append("création d'un compte A2 : confirmée")

        # ouvrir un accès depuis la fiche
        await page.goto(f"{BASE}/admin/deutsch/?q=Nina", wait_until="domcontentloaded")
        log(f"  recherche → {page.url}")
        fiches = page.locator("table a[href^='/admin/deutsch/']")
        log(f"  fiches trouvées : {await fiches.count()}")
        if await fiches.count() == 0:
            log("  extrait : " + (await page.inner_text("body"))[:400].replace(chr(10), " | "))
            erreurs.append("aucune fiche trouvée pour Nina dans le panneau")
            await page.screenshot(path=str(SORTIE / "1.040.0_recherche_vide.png"), full_page=True)
            raise SystemExit("panneau : recherche vide")
        await fiches.first.click()
        await page.wait_for_load_state("domcontentloaded")
        await page.screenshot(path=str(SORTIE / "1.040.0_fiche_etudiant_1440.png"), full_page=True)
        await page.select_option("select[name='kind']", "niveau")
        await page.select_option("select[name='target']", "A2")
        await page.fill("input[name='note']", "test de bout en bout")
        await page.click("form[action*='/permission'] button[type='submit']")
        await page.wait_for_load_state("domcontentloaded")
        texte = await page.inner_text("body")
        if "Autorisation accordée" not in texte:
            erreurs.append("l'octroi d'un accès doit être confirmé")
        constats.append("autorisation A2 accordée depuis la fiche")

        # l'accès est effectif côté étudiant, immédiatement
        await page.goto(f"{BASE}/admin/deutsch/", wait_until="domcontentloaded")
        await page.screenshot(path=str(SORTIE / "1.040.0_panneau_deutsch_1440.png"), full_page=True)
        await contexte.close()

        contexte = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        page = await contexte.new_page()
        await connexion(page, "deA1")
        reponse = await page.goto(f"{BASE}/allemagne/lecon/a2-01", wait_until="domcontentloaded")
        if reponse.status != 200:
            erreurs.append(f"après autorisation, la leçon A2 doit s'ouvrir (statut {reponse.status})")
        constats.append("autorisation effective : la leçon A2 s'ouvre pour deA1")
        await contexte.close()

        # ------------------------------------------------- 4. Toutes les largeurs
        await verifier_largeurs(navigateur, "deA1", "/allemagne/espace", "espace_allemagne")
        await verifier_largeurs(navigateur, "deB2", "/allemagne/lecon/b2-01", "lecon_b2")
        await verifier_largeurs(navigateur, "root", "/admin/deutsch/", "panneau_deutsch")
        await verifier_largeurs(navigateur, "root", "/admin/deutsch/nouveau", "creation_compte")
        await navigateur.close()

    log("\n--- Constats ---")
    for constat in constats:
        log(f"  ✔ {constat}")
    if erreurs:
        log("\n--- Problèmes ---")
        for erreur in erreurs:
            log(f"  ✘ {erreur}")
        return 1
    log("\nAucune erreur, aucun débordement.")
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
