# -*- coding: utf-8 -*-
"""Build 1.039.0 — parcours réel du Battle divisé en deux, sur l'atelier.

Alice (élève) ouvre /battle, passe dans l'arène Allemagne, crée une battle
solo A1, le professeur l'accepte, puis elle joue les 5 questions jusqu'à la
correction finale. Aucune erreur JavaScript n'est tolérée, et aucun écran ne
doit déborder horizontalement de 320 px à 1440 px.

Lancement :  python3 tools/pw_battle_1039.py
"""
from __future__ import annotations

import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:5056"
MDP = "MotDePasse2026!"
SORTIE = Path("/home/user/apercus")
LARGEURS = (320, 390, 768, 1024, 1440)

erreurs: list[str] = []


def log(message: str) -> None:
    print(message, flush=True)


async def connexion(page, identifiant: str) -> None:
    await page.goto(f"{BASE}/auth/connexion", wait_until="domcontentloaded")
    await page.fill("input[name='identifier']", identifiant)
    await page.fill("input[name='password']", MDP)
    await page.click("button[type='submit']")
    await page.wait_for_load_state("domcontentloaded")
    if "/bienvenue" in page.url:
        bouton = page.locator("button[type='submit'], a.btn-primary").first
        if await bouton.count():
            await bouton.click()
            await page.wait_for_load_state("domcontentloaded")


async def debordement(page) -> int:
    return await page.evaluate(
        "() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")


async def main() -> int:
    SORTIE.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        navigateur = await p.chromium.launch()
        contexte = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        page = await contexte.new_page()
        page.on("console", lambda m: erreurs.append(f"console: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: erreurs.append(f"pageerror: {e}"))

        # ---------------------------------------------------------- élève
        await connexion(page, "alice")
        await page.goto(f"{BASE}/battle", wait_until="networkidle")
        assert "Battle Étudiants" in await page.content(), "sélecteur absent sur /battle"
        assert "Battle Allemagne" in await page.content(), "arène Allemagne absente"
        assert await page.locator("#battle-subject").count() == 1, "Battle historique cassé"
        await page.screenshot(path=str(SORTIE / "1.039.0_battle_choix_1440.png"), full_page=True)

        for largeur in LARGEURS:
            await page.set_viewport_size({"width": largeur, "height": 900})
            await page.wait_for_timeout(150)
            reste = await debordement(page)
            if reste > 0:
                erreurs.append(f"/battle déborde de {reste}px à {largeur}px")
        await page.set_viewport_size({"width": 1440, "height": 950})

        # ------------------------------------------------- arène Allemagne
        await page.click("a[href='/battle/allemagne']")
        await page.wait_for_load_state("networkidle")
        assert page.url.endswith("/battle/allemagne"), page.url
        contenu = await page.content()
        for niveau in ("A1", "A2", "B1", "AUP"):
            assert f'value="{niveau}"' in contenu, f"niveau {niveau} absent"
        await page.screenshot(path=str(SORTIE / "1.039.0_battle_allemagne_1440.png"), full_page=True)

        for largeur in LARGEURS:
            await page.set_viewport_size({"width": largeur, "height": 900})
            await page.wait_for_timeout(150)
            reste = await debordement(page)
            if reste > 0:
                erreurs.append(f"/battle/allemagne déborde de {reste}px à {largeur}px")
        await page.set_viewport_size({"width": 1440, "height": 950})

        # ------------------------------------------------- création solo A1
        await page.select_option("#battle-niveau", "A1")
        depart = page.url
        await page.click("[data-battle-create='solo']")
        await page.wait_for_url(lambda url: url != depart and "/battle/" in url, timeout=15000)
        await page.wait_for_load_state("networkidle")
        code = page.url.rstrip("/").split("/")[-1]
        log(f"  battle créée : {code}")
        texte = await page.content()
        assert "Battle Allemagne" in texte, "l'arène n'est pas affichée dans la salle"
        assert "attente" in texte.lower(), "la demande devrait attendre la validation"
        await page.screenshot(path=str(SORTIE / "1.039.0_salle_attente_1440.png"), full_page=True)

        # ------------------------------------------------ validation admin
        contexte_prof = await navigateur.new_context(viewport={"width": 1440, "height": 950})
        prof = await contexte_prof.new_page()
        prof.on("pageerror", lambda e: erreurs.append(f"pageerror prof: {e}"))
        await connexion(prof, "prof")
        await prof.goto(f"{BASE}/admin/battles", wait_until="networkidle")
        corps = await prof.content()
        assert code in corps, "la demande n'apparaît pas à l'administration"
        assert "Allemagne" in corps, "l'arène n'est pas signalée à l'administration"
        await prof.screenshot(path=str(SORTIE / "1.039.0_admin_battles_1440.png"), full_page=True)
        # deux présentations coexistent (cartes / tableau) : on vise la ligne
        # de CETTE battle, jamais une demande laissée par un essai précédent
        clic = False
        for conteneur in (f"article.battle-card:has-text('{code}')",
                          f"tr:has-text('{code}')"):
            bouton = prof.locator(f"{conteneur} button:has-text('Accepter')")
            if await bouton.count() and await bouton.first.is_visible():
                await bouton.first.click()
                clic = True
                break
        assert clic, "bouton Accepter introuvable pour cette battle"
        await prof.wait_for_load_state("networkidle")
        await contexte_prof.close()

        # -------------------------------------------------------- la partie
        await page.reload(wait_until="networkidle")
        repondues = 0
        for _ in range(8):
            await page.wait_for_function(
                "() => { const s = document.querySelector('#battle-status');"
                " if (!s) return false;"
                " return s.textContent.includes('Terminée')"
                " || s.textContent.includes('Salon')"
                " || document.querySelectorAll('#battle-options button').length > 0; }",
                timeout=20000)
            statut = await page.locator("#battle-status").inner_text()
            log(f"    statut : {statut} | options : {await page.locator('#battle-options button').count()}")
            if "Terminée" in statut:
                break
            if "Salon" in statut:
                await page.click("[data-battle-start]")
                await page.wait_for_timeout(700)
                continue
            avant = await page.locator("#battle-question-progress").inner_text()
            options = page.locator("#battle-options button")
            nombre = await options.count()
            if nombre == 0:
                await page.wait_for_timeout(700)
                continue
            await options.nth(repondues % nombre).click()
            repondues += 1
            if repondues == 1:
                await page.wait_for_timeout(400)
                await page.screenshot(path=str(SORTIE / "1.039.0_question_allemagne_1440.png"),
                                      full_page=True)
            # on attend que la question change vraiment (ou que la partie se close)
            await page.wait_for_function(
                "(avant) => { const p = document.querySelector('#battle-question-progress');"
                " const s = document.querySelector('#battle-status');"
                " return (p && p.textContent !== avant)"
                " || (s && s.textContent.includes('Terminée')); }",
                arg=avant, timeout=20000)

        await page.wait_for_function(
            "() => { const b = document.querySelector('#battle-corrections');"
            " return b && !b.hidden && b.children.length > 0; }", timeout=20000)
        page_finale = await page.content()
        assert "corrections" in page_finale.lower(), "la correction finale ne s'affiche pas"
        assert repondues >= 5, f"seulement {repondues} questions répondues"
        log(f"  question(s) répondue(s) : {repondues}")
        await page.screenshot(path=str(SORTIE / "1.039.0_correction_1440.png"), full_page=True)

        for largeur in (390, 768, 1440):
            await page.set_viewport_size({"width": largeur, "height": 900})
            await page.wait_for_timeout(150)
            reste = await debordement(page)
            if reste > 0:
                erreurs.append(f"correction déborde de {reste}px à {largeur}px")

        # --------------------------------------------------- vues mobiles
        for largeur, nom in ((390, "390"), (320, "320")):
            contexte_mobile = await navigateur.new_context(
                viewport={"width": largeur, "height": 900},
                is_mobile=largeur == 390, has_touch=largeur == 390)
            mobile = await contexte_mobile.new_page()
            mobile.on("pageerror", lambda e: erreurs.append(f"pageerror mobile: {e}"))
            await connexion(mobile, "alice")
            for chemin, etiquette in (("/battle", "battle_choix"),
                                      ("/battle/allemagne", "battle_allemagne")):
                await mobile.goto(BASE + chemin, wait_until="networkidle")
                reste = await debordement(mobile)
                if reste > 0:
                    erreurs.append(f"{chemin} déborde de {reste}px à {largeur}px")
                await mobile.screenshot(path=str(SORTIE / f"1.039.0_{etiquette}_{nom}.png"),
                                        full_page=True)
            await contexte_mobile.close()

        await navigateur.close()

    log("")
    if erreurs:
        log("PROBLÈMES :")
        for erreur in erreurs:
            log("  -", erreur)
        return 1
    log("OK — parcours complet, aucune erreur JavaScript, aucun débordement.")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
