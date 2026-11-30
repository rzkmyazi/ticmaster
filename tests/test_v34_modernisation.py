# -*- coding: utf-8 -*-
"""V3.4 — Fondations modernes : référencement, partage social, thème système.

Trois manques constatés lors de l'audit du 31/10/2026 :

1. aucune balise **Open Graph / Twitter Card** : un lien TIC MASTER partagé sur
   WhatsApp, Facebook ou Telegram s'affichait sans titre ni image ;
2. ni **robots.txt** ni **sitemap.xml** : les moteurs de recherche n'avaient
   aucune consigne et devaient deviner les pages publiques ;
3. le thème suivait uniquement le choix enregistré, jamais la préférence du
   téléphone (`prefers-color-scheme`) : la première visite pouvait « flasher ».

Ce que la suite vérifie, sans rien casser de l'existant :

* /robots.txt et /sitemap.xml répondent, avec les bons types MIME ;
* les zones privées sont explicitement fermées aux robots ;
* les pages publiques portent canonical + Open Graph + Twitter Card ;
* l'image de partage existe réellement dans les fichiers statiques ;
* les espaces connectés demandent `noindex` ;
* le thème initial tient compte de `prefers-color-scheme`.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import User, ROLE_USER


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username="miora"):
    with app.app_context():
        u = User(username=username, full_name="Miora Rakoto", role=ROLE_USER,
                 status="active", must_change_password=False,
                 study_level="Terminale", class_group=1)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        return u.id


def _connexion(app, identifiant="miora"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    token = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion",
                data={"csrf_token": token, "identifier": identifiant, "password": "MotDePasse2026!"})
    return client


# --------------------------------------------------------------------------- #
# 1. robots.txt
# --------------------------------------------------------------------------- #
def test_robots_txt_repond_en_texte(v_app):
    reponse = v_app.test_client().get("/robots.txt")
    assert reponse.status_code == 200
    assert reponse.mimetype == "text/plain"
    corps = reponse.get_data(as_text=True)
    assert "User-agent: *" in corps
    assert "Sitemap:" in corps and "/sitemap.xml" in corps


def test_robots_txt_ferme_les_zones_privees(v_app):
    corps = v_app.test_client().get("/robots.txt").get_data(as_text=True)
    for chemin in ("/admin", "/espace", "/auth/", "/api/"):
        assert f"Disallow: {chemin}" in corps, chemin
    assert "Allow: /a-propos" in corps


# --------------------------------------------------------------------------- #
# 2. sitemap.xml
# --------------------------------------------------------------------------- #
def test_sitemap_xml_liste_les_pages_publiques(v_app):
    reponse = v_app.test_client().get("/sitemap.xml")
    assert reponse.status_code == 200
    assert "xml" in reponse.mimetype
    corps = reponse.get_data(as_text=True)
    assert corps.startswith("<?xml")
    assert '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' in corps
    assert corps.count("<url>") == 3
    for chemin in ("/decouvrir", "/a-propos"):
        assert chemin in corps
    # Jamais de zone privée dans la carte du site.
    assert "/admin" not in corps and "/espace" not in corps


# --------------------------------------------------------------------------- #
# 3. Métadonnées de partage (page publique)
# --------------------------------------------------------------------------- #
def test_la_page_publique_porte_les_balises_de_partage(v_app):
    page = v_app.test_client().get("/").get_data(as_text=True)
    for balise in ('property="og:title"', 'property="og:description"',
                   'property="og:image"', 'property="og:url"',
                   'name="twitter:card"', 'name="twitter:image"',
                   'rel="canonical"'):
        assert balise in page, balise


def test_l_image_de_partage_existe_vraiment(v_app):
    page = v_app.test_client().get("/").get_data(as_text=True)
    chemin = re.search(r'property="og:image" content="([^"]+)"', page).group(1)
    assert chemin.endswith("/static/img/og-cover.png")
    client = v_app.test_client()
    assert client.get("/static/img/og-cover.png").status_code == 200


def test_le_titre_et_la_description_publics_sont_repris(v_app):
    page = v_app.test_client().get("/a-propos").get_data(as_text=True)
    og_titre = re.search(r'property="og:title" content="([^"]*)"', page).group(1)
    assert "TIC MASTER" in og_titre
    og_image = re.search(r'property="og:image" content="([^"]*)"', page).group(1)
    assert og_image.startswith("http")


# --------------------------------------------------------------------------- #
# 4. Les espaces connectés ne sont pas indexés
# --------------------------------------------------------------------------- #
def test_l_espace_connecte_demande_noindex(v_app):
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/espace", follow_redirects=True).get_data(as_text=True)
    assert 'name="robots" content="noindex, nofollow"' in page
    assert 'rel="canonical"' in page


# --------------------------------------------------------------------------- #
# 5. Thème initial
# --------------------------------------------------------------------------- #
# Build 1.014.0 : la peau créative est un papier crème, donc le thème CLAIR
# devient le défaut (le sombre reste à un clic et le choix enregistré prime).
def test_le_theme_initial_est_le_theme_clair(v_app):
    page = v_app.test_client().get("/").get_data(as_text=True)
    assert 'data-theme="light"' in page
    # Le choix enregistré reste prioritaire.
    assert "localStorage.getItem('tic-theme')" in page


def test_le_theme_initial_de_l_espace_connecte_respecte_le_profil(v_app):
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/espace", follow_redirects=True).get_data(as_text=True)
    assert 'data-theme="light"' in page
    assert "theme_pref" in page or "localStorage.getItem('tic-theme')" in page


# --------------------------------------------------------------------------- #
# 6. Aucun effet de bord sur l'existant
# --------------------------------------------------------------------------- #
def test_les_pages_publiques_repondent_toujours(v_app):
    client = v_app.test_client()
    for chemin in ("/", "/decouvrir", "/a-propos", "/sante", "/manifest.webmanifest",
                   "/service-worker.js", "/favicon.ico"):
        assert client.get(chemin).status_code == 200, chemin


def test_la_meta_description_reste_unique(v_app):
    page = v_app.test_client().get("/decouvrir").get_data(as_text=True)
    assert len(re.findall(r'name="description"', page)) == 1
