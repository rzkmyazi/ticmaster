# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.014.0 : la peau créative sur toute l'interface.

La vue créative (papier crème, traits à l'encre, cartes pastel, Baloo 2)
n'était appliquée qu'à sa propre page. Ce build l'étend à **tout** le site :
accueil public, connexion, espace élève, espace professeur, administration.

Ces tests protègent trois choses :
1. les jetons de la peau remplacent bien ceux du design system ;
2. chaque famille de composants est redessinée (cartes, boutons, champs,
   tableaux, pastilles, dialogues, images) ;
3. rien n'est perdu : les règles d'origine restent dans le fichier et les
   univers visuels gardent la priorité sur les couleurs.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import User

CSS = Path("app/static/css/app.css")


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=tempfile.mkdtemp(),
        TZ_OFFSET=3,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _bloc(numero: str, titre: str) -> str:
    css = CSS.read_text(encoding="utf-8")
    debut = css.find(f"{numero}. {titre}")
    assert debut != -1, f"le bloc {numero} ({titre}) doit exister"
    return css[debut:]


# --------------------------------------------------------------------------- #
# 1. Les jetons
# --------------------------------------------------------------------------- #
def test_les_jetons_du_design_system_pointent_vers_le_papier_creme():
    globale = _bloc("41", "PEAU CRÉATIVE GLOBALE")
    for jeton in ("--cr-papier", "--cr-encre", "--cr-trait", "--cr-mandarine", "--cr-ombre"):
        assert jeton in globale, jeton
    # les jetons consommés partout sont réellement redéfinis
    for redéfini in ("--font:", "--bg:", "--surface:", "--text:", "--accent:", "--radius:"):
        assert redéfini in globale, redéfini
    # la police de la maquette est chargée
    assert '"Baloo 2"' in globale


def test_le_theme_clair_porte_les_couleurs_de_la_maquette():
    globale = _bloc("41", "PEAU CRÉATIVE GLOBALE")
    assert '[data-theme="light"]:not([data-event])' in globale
    for couleur in ("#fdf8ec", "#fffdf7", "#2f2a26", "#d8cdbd", "#ffe3c2"):
        assert couleur in globale, couleur


# --------------------------------------------------------------------------- #
# 2. Les composants
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize(
    "selecteur",
    [
        ".card",            # cartes
        ".btn",             # boutons
        ".icon-btn",        # boutons d'icône de la barre du haut
        "select, textarea", # champs
        ".badge",           # pastilles
        ".tab",             # onglets
        ".table-wrap",      # tableaux
        ".alert",           # messages
        ".empty",           # états vides
        ".topbar",          # barre du haut
        ".mobile-tabs",     # barre d'onglets Android
        ".pager-btn",       # pagination
        ".cmdk-dialog",     # palette de commandes
    ],
)
def test_chaque_famille_de_composants_est_redessinee(selecteur):
    globale = _bloc("41", "PEAU CRÉATIVE GLOBALE")
    assert selecteur in globale, f"{selecteur} doit être redessiné"


def test_les_pages_publiques_et_la_connexion_suivent_la_peau():
    publique = _bloc("42", "PAGES PUBLIQUES")
    for selecteur in (".public-header", ".home-orb", ".orb-chip", ".login-card", ".auth-visual", ".auth-panel"):
        assert selecteur in publique, selecteur


def test_les_graphiques_prennent_la_mandarine():
    globale = _bloc("41", "PEAU CRÉATIVE GLOBALE")
    assert ".bar-chart .bar > span" in globale


# --------------------------------------------------------------------------- #
# 3. Rien n'est perdu
# --------------------------------------------------------------------------- #
def test_aucune_regle_dorigine_nest_supprimee():
    """La peau s'ajoute : le design system d'origine est toujours là."""
    css = CSS.read_text(encoding="utf-8")
    assert css.count(":root {") >= 2, "les jetons d'origine doivent rester"
    assert "--grad: linear-gradient(135deg, #2563eb" in css, "le dégradé d'origine reste défini"
    assert ".sidebar {" in css, "la barre latérale d'origine reste stylée"


def test_les_univers_visuels_gardent_la_priorite():
    """data-event surcharge les jetons : la peau ne doit pas les écraser."""
    globale = _bloc("41", "PEAU CRÉATIVE GLOBALE")
    # toutes les surcharges de la peau sont conditionnées à :not([data-event])
    surcharges = [l for l in globale.splitlines() if l.strip().startswith("[data-theme=\"light\"]")]
    assert surcharges
    for ligne in surcharges:
        assert ":not([data-event])" in ligne, f"surcharge non conditionnée : {ligne}"


# --------------------------------------------------------------------------- #
# 4. Le thème clair est le choix par défaut
# --------------------------------------------------------------------------- #
def test_le_theme_clair_est_le_defaut(app):
    with app.app_context():
        u = User(username="peau_eleve", full_name="Eleve Peau", role="user",
                 status="active", must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "peau_eleve",
                                         "password": "MotDePasse2026!"})
    page = client.get("/espace").get_data(as_text=True)
    assert 'data-theme="light"' in page, "sans préférence enregistrée, le thème doit être clair"
    assert 'name="theme-color" content="#fdf8ec"' in page


def test_le_theme_sombre_reste_disponible(app):
    """Le choix de l'utilisateur l'emporte toujours sur le défaut."""
    with app.app_context():
        u = User(username="peau_sombre", full_name="Eleve Sombre", role="user",
                 status="active", must_change_password=False)
        u.set_pref("theme", "dark")
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "peau_sombre",
                                         "password": "MotDePasse2026!"})
    page = client.get("/espace").get_data(as_text=True)
    assert 'data-theme="dark"' in page
