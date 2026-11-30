"""Build 1.042.0 — contrôle visuel réel de l'inscription « Aller en Allemagne »."""
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5059"
SORTIE = Path("/home/user/apercus/prod_1.042.0")
SORTIE.mkdir(parents=True, exist_ok=True)
problemes, erreurs_js = [], []

with sync_playwright() as p:
    nav = p.chromium.launch()
    # 1. Accueil : le bouton doit être visible dans le panneau
    for largeur, hauteur, nom in ((1440, 900, "accueil-1440"), (390, 844, "accueil-390")):
        page = nav.new_page(viewport={"width": largeur, "height": hauteur})
        page.on("pageerror", lambda e: erreurs_js.append(str(e)))
        page.goto(BASE + "/", wait_until="networkidle")
        btn = page.locator(".login-inscription-btn")
        btn.scroll_into_view_if_needed()
        if not btn.is_visible():
            problemes.append(f"[{nom}] le bouton « Créer mon compte » n'est pas visible")
        else:
            boite = btn.bounding_box()
            if boite and boite["height"] < 40:
                problemes.append(f"[{nom}] bouton trop petit : {boite['height']:.0f}px")
        page.screenshot(path=str(SORTIE / f"{nom}.png"), full_page=True)
        page.close()

    # 2. Le formulaire aux trois largeurs
    for largeur, hauteur, nom in ((1440, 900, "inscription-1440"), (768, 1000, "inscription-768"),
                                  (390, 844, "inscription-390")):
        page = nav.new_page(viewport={"width": largeur, "height": hauteur})
        page.on("pageerror", lambda e: erreurs_js.append(str(e)))
        page.goto(BASE + "/inscription", wait_until="networkidle")
        # débordement horizontal ?
        deborde = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 1")
        if deborde:
            problemes.append(f"[{nom}] débordement horizontal")
        champs = page.locator(".ins-champ input:not([type=checkbox]), .ins-champ select, .ins-champ textarea").count()
        print(f"{nom} : {champs} contrôles, débordement={deborde}")
        page.screenshot(path=str(SORTIE / f"{nom}.png"), full_page=True)
        if largeur == 1440:
            page.screenshot(path=str(SORTIE / "inscription-hero.png"))
        page.close()

    # 3. Envoi invalide → les messages doivent s'afficher et remonter
    page = nav.new_page(viewport={"width": 390, "height": 844})
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    page.goto(BASE + "/inscription", wait_until="networkidle")
    page.locator("button[type=submit]").click()
    page.wait_for_load_state("networkidle")
    alertes = page.locator(".ins-erreur").count()
    if alertes < 10:
        problemes.append(f"seulement {alertes} messages d'erreur affichés après un envoi vide")
    page.screenshot(path=str(SORTIE / "inscription-erreurs.png"), full_page=True)
    page.close()

    # 4. Parcours complet réel
    page = nav.new_page(viewport={"width": 1280, "height": 900})
    page.on("pageerror", lambda e: erreurs_js.append(str(e)))
    page.goto(BASE + "/inscription", wait_until="networkidle")
    page.fill("#champ-nom_complet-input", "Fanja Rasoanaivo")
    page.fill("#champ-email-input", f"fanja.rasoanaivo{__import__('time').time_ns()}@exemple.mg")
    page.fill("#champ-telephone-input", "+261 33 11 222 33")
    page.fill("#champ-ville-input", "Antananarivo")
    page.fill("#champ-date_naissance-input", "2003-07-19")
    page.select_option("#champ-niveau_allemand-input", "A2")
    page.select_option("#champ-niveau_etudes-input", "lycee")
    page.select_option("#champ-experience-input", "reguliere")
    page.select_option("#champ-objectif-input", "aupair")
    page.select_option("#champ-date_depart-input", "12-18")
    page.select_option("#champ-duree_souhaitee-input", "12")
    page.fill("#champ-langues-input", "malgache, français, un peu d'anglais")
    page.fill("#champ-diplome-input", "Baccalauréat série C, 2022")
    page.select_option("#champ-disponibilite-input", "nimporte")
    page.fill("#champ-motivation-input",
              "Je garde mes petits cousins depuis trois ans et je voudrais vivre une année "
              "en Allemagne pour apprendre la langue en immersion, tout en aidant une famille "
              "au quotidien. Je suis patiente et j'aime beaucoup les enfants.")
    page.select_option("#champ-comment_nous_avez_connus-input", "facebook")
    page.check("#champ-accepte_reglement input")
    page.click("button[type=submit]")
    page.wait_for_load_state("networkidle")
    print("après envoi →", page.url)
    if "confirmee" not in page.url:
        problemes.append(f"l'envoi ne mène pas à la confirmation : {page.url}")
    if page.locator(".ins-dossier-num").count():
        print("numéro de dossier :", page.locator(".ins-dossier-num").inner_text())
    page.screenshot(path=str(SORTIE / "confirmation.png"), full_page=True)
    page.close()

    nav.close()

print("\n--- BILAN ---")
print("problèmes :", problemes or "aucun")
print("erreurs JS :", erreurs_js or "aucune")
