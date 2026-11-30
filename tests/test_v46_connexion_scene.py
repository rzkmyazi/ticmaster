# -*- coding: utf-8 -*-
"""Build 1.025.0 — la connexion devient la photographie officielle.

Le fondateur a fourni une photo (852 × 1846 : étudiante devant le bâtiment
TIC MASTER) et demandé qu'elle remplace **le design de la page de connexion et
celui de la page d'accueil**. Ces tests verrouillent :

* la scène `login-scene` sur `/` **et** `/auth/connexion`, alimentée par le
  même partiel — un seul formulaire, un seul système d'authentification ;
* les fichiers photo livrés, optimisés, et les deux cadrages
  (portrait téléphone / cadrage ordinateur) ;
* la disparition complète des icônes sociales, **sans remplacement** ;
* les textes exacts du modèle et la mention « Votre espace, votre réussite » ;
* des champs réels (jamais dessinés), accessibles, sans aucun secret exposé ;
* la bannière personnalisée du fondateur, déplacée sur `/decouvrir` ;
* le build annoncé.
"""
from __future__ import annotations

import os

import pytest

from app import create_app
from app.extensions import db

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(RACINE, "app", "static", "img", "login")
CSS = os.path.join(RACINE, "app", "static", "css", "login-photo.css")


@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def page_connexion(client):
    return client.get("/auth/connexion").get_data(as_text=True)


@pytest.fixture()
def page_accueil(client):
    return client.get("/").get_data(as_text=True)


# ---------------------------------------------------------------------------
# 1. La scène photographique
# ---------------------------------------------------------------------------
def test_la_scene_est_en_place(page_connexion):
    html = page_connexion
    assert "login-scene" in html and "login-photo" in html
    assert "login-photo.css" in html
    assert "login-scene.css" not in html          # l'ancienne feuille n'est plus servie
    assert 'data-page="connexion"' in html        # en-tête et pied de page publics masqués
    assert "login-panel" in html and "login-shell" in html


def test_les_deux_compositions_sont_distinctes():
    """Téléphone et ordinateur ne partagent pas le même cadrage."""
    with open(CSS, encoding="utf-8") as flux:
        css = flux.read()
    assert "@media (min-width: 900px)" in css
    assert "object-fit: cover" in css
    assert "100svh" in css
    # ordinateur : photo à droite, panneau à gauche
    assert ".login-photo-frame" in css and "inset: 0 0 0 auto" in css
    assert "width: 54%" in css
    # téléphone : panneau en bas, sans jamais masquer le visage
    assert "align-items: flex-end" in css
    assert "env(safe-area-inset-bottom" in css


def test_les_deux_cadrages_sont_livres(page_accueil):
    # le portrait (téléphone) et le cadrage ordinateur sont proposés via <picture>
    assert "connexion-480.webp" in page_accueil
    assert "connexion-640.webp" in page_accueil
    assert "connexion-pc.webp" in page_accueil
    assert 'media="(min-width: 900px)"' in page_accueil


def test_les_fichiers_photo_sont_optimises():
    from PIL import Image

    attendus = {
        "connexion.webp": (852, 1846),
        "connexion-640.webp": (640, None),
        "connexion-480.webp": (480, None),
        # cadrage ordinateur : la photo s'arrête avant le panneau dessiné (y < 908)
        # puis se prolonge par un fondu vers le bleu nuit, au rapport du cadre 54 % / 100 %
        "connexion-pc.webp": (852, 987),
    }
    for nom, (largeur, hauteur) in attendus.items():
        chemin = os.path.join(IMG, nom)
        assert os.path.isfile(chemin), nom
        with Image.open(chemin) as image:
            assert image.width == largeur, nom
            if hauteur:
                assert image.height == hauteur, nom
            # le rapport du portrait est conservé : aucune déformation
            if nom == "connexion.webp":
                assert abs(image.width / image.height - 852 / 1846) < 0.01
            if nom == "connexion-pc.webp":
                assert abs(image.width / image.height - 54 / 62.5) < 0.01   # cadre ordinateur
        assert os.path.getsize(chemin) < 400_000, nom        # chargement rapide exigé
    assert os.path.isfile(os.path.join(IMG, "connexion.jpg"))   # repli sans WebP


# ---------------------------------------------------------------------------
# 2. Ce que le fondateur a demandé de retirer / de conserver
# ---------------------------------------------------------------------------
def test_les_icones_sociales_ont_disparu(page_connexion, page_accueil):
    """Suppression complète, et surtout : aucun remplacement.

    On ne cherche pas les mots dans tout le document (les balises `twitter:`
    des aperçus de partage sont légitimes) mais les VRAIS liens et pictogrammes.
    """
    import re

    for html in (page_connexion, page_accueil):
        bas = html.lower()
        for reseau in ("facebook", "youtube", "discord", "instagram", "tiktok",
                       "whatsapp", "linkedin"):
            assert reseau not in bas, reseau
        # aucun lien sortant vers un réseau social
        assert not re.search(r'href="[^"]*(facebook|youtube|discord|instagram|tiktok)[^"]*"', bas)
        # aucun pictogramme social dans la réserve d'icônes
        assert not re.search(r'id="i-(facebook|youtube|discord|instagram|tiktok)', bas)
        # et aucun libellé « suivez-nous »
        assert "suivez-nous" not in bas and "retrouvez-nous" not in bas


def test_la_photo_est_intacte_hors_signature():
    """Build 1.041.0 — la signature « Aupairworld MADA » a été retirée des photos.

    Le fond (bâtiment, étudiante, vagues, logo) reste intact : on vérifie que
    l'image garde sa richesse de couleurs et son poids, et que la zone de
    l'ancienne signature ne contient plus de texte clair.
    """
    chemin = os.path.join(IMG, "connexion.webp")
    assert os.path.getsize(chemin) > 150_000      # photo et vagues intactes
    from PIL import Image as _Image
    import numpy as _np
    with _Image.open(chemin) as image:
        pixels = _np.asarray(image.convert("RGB")).astype(int)
    # plus aucun pixel blanc dans le bloc de marque (la 2ᵉ ligne a disparu)
    bloc = pixels[95:150, 196:470]
    clairs = int((bloc.min(axis=2) > 170).sum())
    assert clairs < 40, f"la signature est encore visible ({clairs} px clairs)"
    from PIL import Image

    with Image.open(chemin) as image:
        # zone de l'ancienne signature : le dégradé du fond doit rester vivant
        zone = image.convert("RGB").crop((600, 1730, 852, 1830))
        couleurs = zone.getcolors(maxcolors=100000) or []
        assert len(couleurs) > 50, "le fond est resté une image, pas un aplat"


def test_les_textes_du_modele(page_connexion):
    html = page_connexion
    assert "Bienvenue sur" in html and "TIC MASTER" in html
    assert "Connectez-vous pour accéder à votre espace" in html
    assert "Votre espace, votre réussite" in html
    assert "Connexion sécurisée" not in html
    assert "Nom d'utilisateur ou Email" in html


def test_aucun_long_paragraphe(page_accueil):
    """Page élégante et minimaliste : pas de bloc de texte sur l'accueil."""
    html = page_accueil
    # l'ancienne présentation (grand texte d'accroche, trois colonnes) a quitté l'accueil
    assert "home-hero" not in html and "pillar-grid" not in html
    assert "Apprenez les TIC autrement" not in html
    # la page ne contient que les textes courts demandés
    texte_visible = " ".join(
        bloc.split("-->")[-1] for bloc in html.split("<!--")
    )
    for interdit in ("Développez vos compétences numériques",
                     "Première connexion ?",
                     "Aucune inscription publique n'est disponible."):
        assert interdit not in texte_visible, interdit


# ---------------------------------------------------------------------------
# 3. Le formulaire reste réel, branché et accessible
# ---------------------------------------------------------------------------
def test_le_formulaire_reste_reel_et_sans_secret(page_connexion):
    html = page_connexion
    assert 'name="csrf_token"' in html
    assert 'name="identifier"' in html and 'name="password"' in html
    assert 'action="/auth/connexion"' in html
    assert "data-pw-toggle" in html
    assert "Se souvenir de moi" in html and "Mot de passe oublié" in html
    bas = html.lower()
    for interdit in ("apprenant2026", "fiaram131213", "argon2", "password_hash"):
        assert interdit not in bas, interdit


def test_le_bouton_porte_ses_animations(page_connexion):
    with open(CSS, encoding="utf-8") as flux:
        css = flux.read()
    for marque in ("lp-pulse", "lp-sheen", "lp-spin", "lp-btn-in"):
        assert marque in css, marque
    assert ":hover" in css and ":active" in css
    assert "prefers-reduced-motion" in css          # respect de l'accessibilité
    # le libellé d'attente est bien celui demandé, porté par le vrai bouton
    assert 'data-loading="Connexion en cours…"' in page_connexion


def test_accessibilite_des_champs(page_connexion):
    html = page_connexion
    assert 'for="identifier"' in html and 'for="password"' in html
    assert 'aria-required="true"' in html
    assert 'aria-describedby="aide-identifier"' in html
    assert "les majuscules ne changent rien" in html
    assert "sr-only" in html


# ---------------------------------------------------------------------------
# 4. Accueil = même panneau ; ancienne affiche retirée ; bannière déplacée
# ---------------------------------------------------------------------------
def test_l_accueil_affiche_la_meme_scene(page_accueil):
    """C'est le premier écran que voit un visiteur : même panneau, vrais champs."""
    html = page_accueil
    assert "login-scene" in html and "login-panel" in html
    assert "login-card--affiche" not in html        # l'ancienne carte a disparu
    assert "img/login/carte" not in html
    for marque in ("lf-id", "lf-pw", "lf-opt", "lf-go"):
        assert marque in html, marque
    assert 'name="identifier"' in html and 'name="password"' in html
    assert 'name="csrf_token"' in html and "data-pw-toggle" in html
    assert "Votre espace, votre réussite" in html


def test_la_page_de_connexion_et_l_accueil_montrent_le_meme_panneau(page_accueil, page_connexion):
    for marque in ("Votre espace, votre réussite", "Se souvenir de moi",
                   "Mot de passe oublié", "Nom d'utilisateur ou Email"):
        assert marque in page_accueil and marque in page_connexion, marque


def test_la_banniere_du_fondateur_est_conservee_sur_decouvrir(client):
    """La bannière personnalisée n'est pas supprimée : elle change de page."""
    accueil = client.get("/").get_data(as_text=True)
    decouvrir = client.get("/decouvrir").get_data(as_text=True)
    assert "hero-banner" not in accueil            # l'accueil est la page de connexion
    assert "{% include" not in decouvrir
    # le bloc existe dans le gabarit, qu'une bannière soit publiée ou non
    with open(os.path.join(RACINE, "app", "templates", "public", "decouvrir.html"),
              encoding="utf-8") as flux:
        gabarit = flux.read()
    assert '{% include "partials/hero_banner.html" %}' in gabarit


def test_le_build_est_annonce(client):
    """Le build monte à chaque livraison ; la version produit reste V3.6."""
    from app.version import BUILD, LIBELLE, VERSION

    assert VERSION == "3.6"
    assert BUILD.count(".") == 2, BUILD          # forme 1.0xx.0
    assert LIBELLE == f"V3.6 build {BUILD}"
    sante = client.get("/sante")
    if sante.status_code == 200:
        assert sante.get_json()["version"]["libelle"] == LIBELLE
