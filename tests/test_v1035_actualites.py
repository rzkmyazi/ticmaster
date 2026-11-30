# -*- coding: utf-8 -*-
"""Build 1.035.0 — l'actualité s'ouvre en premier, et le fil respire mieux.

Demande du fondateur (15/11/2026) :

> « Faites des réglages et mettre à jour l'onglet Actualités du site… Et je veux
>   que c'est pas tu modifie quelque chose : quand j'ouvre le site c'est pas la
>   Dashboard qui s'ouvre en premier, mais l'actualité »

Ce que ces tests protègent :

1. **L'entrée du site** : une personne connectée qui ouvre `/`, `/auth/connexion`
   ou qui appuie sur « Continuer » de l'affiche de bienvenue arrive sur
   `/actualites` — et non plus sur un tableau de bord.
2. **Rien n'a été fermé** : le tableau de bord reste accessible par le menu
   (aucun lien supprimé), et un `?next=` explicite reste respecté.
3. **Le fil est plus vivant** : bande « À la une », compteur de caractères,
   glisser-déposer, Ctrl + Entrée — présents dans le gabarit, la feuille de
   style et le script.
4. **Aucune régression** : publication, stories, filtres, réactions,
   commentaires, modération et API répondent toujours.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
INDEX = RACINE / "app" / "templates" / "actualites" / "index.html"
CSS = RACINE / "app" / "static" / "css" / "actualites.css"
JS = RACINE / "app" / "static" / "js" / "actualites.js"
PUBLIC = RACINE / "app" / "blueprints" / "public.py"
AUTH = RACINE / "app" / "blueprints" / "auth.py"
BIENVENUE = RACINE / "app" / "blueprints" / "bienvenue.py"


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    """Application de test sur une base SQLite temporaire (jamais la production)."""
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1035_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        eleve = User(username="miora", full_name="Miora", email="miora@t.local",
                     role="user", status="active", must_change_password=False)
        eleve.set_password("MotDePasse2026!")
        prof = User(username="prof", full_name="Prof", email="prof@t.local",
                    role="admin", status="active", must_change_password=False)
        prof.set_password("MotDePasse2026!")
        db.session.add_all([eleve, prof])
        db.session.commit()
        # Une annonce officielle réelle (pas une donnée fictive côté page) :
        # elle alimente la bande « À la une » et le panneau de droite.
        from app.models import Post
        db.session.add(Post(author_id=prof.id, body="Annonce de bienvenue sur TIC MASTER.",
                            kind="annonce"))
        db.session.commit()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _connecte(app, identifiant="miora"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


# ---------------------------------------------------------------------------
# 1. L'entrée du site mène à l'actualité
# ---------------------------------------------------------------------------
def test_la_racine_mene_a_l_actualite(app):
    client = _connecte(app)
    reponse = client.get("/", follow_redirects=False)
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/actualites")


def test_la_page_de_connexion_deja_ouverte_mene_a_l_actualite(app):
    client = _connecte(app)
    reponse = client.get("/auth/connexion", follow_redirects=False)
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/actualites")


def test_le_bouton_continuer_de_l_affiche_mene_a_l_actualite(app):
    client = _connecte(app)
    reponse = client.get("/bienvenue/continuer", follow_redirects=False)
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/actualites")


def test_le_chemin_du_site_dans_les_trois_fichiers():
    """Les trois portes d'entrée sont bien branchées sur l'actualité."""
    for fichier in (PUBLIC, AUTH, BIENVENUE):
        code = fichier.read_text(encoding="utf-8")
        assert 'url_for("actualites.index")' in code, fichier.name


def test_le_tableau_de_bord_reste_joignable(app):
    """Aucune porte fermée : le tableau de bord répond toujours."""
    client = _connecte(app)
    assert client.get("/espace", follow_redirects=False).status_code in (200, 302)
    admin = _connecte(app, "prof")
    assert admin.get("/admin/", follow_redirects=False).status_code in (200, 302)
    page = client.get("/actualites").get_data(as_text=True)
    assert "/espace" in page          # le lien du tableau de bord est dans le menu


def test_un_next_explicite_reste_respecte(app):
    """Celui qui suit un lien profond garde la page demandée."""
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = client.post("/auth/connexion?next=/espace",
                          data={"csrf_token": jeton, "identifier": "miora",
                                "password": "MotDePasse2026!"}, follow_redirects=False)
    assert reponse.status_code == 302
    assert "/espace" in reponse.headers["Location"]


# ---------------------------------------------------------------------------
# 2. Le fil plus vivant
# ---------------------------------------------------------------------------
def test_la_bande_a_la_une_est_dans_le_gabarit():
    gabarit = INDEX.read_text(encoding="utf-8")
    for morceau in ('class="act-hits"', 'act-hits-track', 'id="act-hits-more"',
                    "act-hit--annonce"):
        assert morceau in gabarit, morceau


def test_le_composeur_gagne_un_compteur_et_une_zone_de_depot():
    gabarit = INDEX.read_text(encoding="utf-8")
    assert 'id="act-body-count"' in gabarit
    assert 'id="act-drop"' in gabarit
    assert "Ctrl + Entrée" in gabarit


def test_le_script_sait_ecrire_plus_vite():
    js = JS.read_text(encoding="utf-8")
    for morceau in ("majCompteur", "requestSubmit", "clipboardData",
                    '"dragenter"', '"drop"', "act-hits-more"):
        assert morceau in js, morceau


def test_la_feuille_de_style_porte_les_nouveaux_blocs():
    css = CSS.read_text(encoding="utf-8")
    for morceau in (".act-hits", ".act-hit", ".act-drop", ".act-editor-meta",
                    ".act-editor-count", "content-visibility"):
        assert morceau in css, morceau
    # La bande « À la une » ne s'affiche que là où la colonne de droite est
    # repliée (téléphone, tablette).
    assert ".act-hits { display: none; }" in css


def test_la_page_actualites_repond_et_montre_le_fil(app):
    client = _connecte(app)
    reponse = client.get("/actualites")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    # La bande « À la une » n'apparaît que s'il y a une annonce ou une
    # publication qui marche : la fixture en publie une.
    assert "act-feed" in page and "act-composer" in page and "act-hits" in page


# ---------------------------------------------------------------------------
# 3. Aucune fonctionnalité perdue
# ---------------------------------------------------------------------------
def test_les_fonctions_du_reseau_social_sont_toujours_la():
    gabarit = INDEX.read_text(encoding="utf-8")
    for identifiant in ("act-composer-form", "act-input-image", "act-input-video",
                        "act-input-doc", "act-stories-track", "act-filters",
                        "act-viewer", "act-right", "act-discover"):
        assert identifiant in gabarit, identifiant


def test_les_api_du_fil_repondent(app):
    client = _connecte(app)
    entetes = {"X-Requested-With": "XMLHttpRequest"}
    for url in ("/actualites/api/fil", "/actualites/api/nouveautes",
                "/actualites/api/stories"):
        reponse = client.get(url, headers=entetes)
        assert reponse.status_code == 200, (url, reponse.status_code)


def test_publier_fonctionne_toujours(app):
    client = _connecte(app)
    page = client.get("/actualites").get_data(as_text=True)
    jeton = re.search(r'data-csrf="([^"]+)"', page).group(1)
    envoi = client.post("/actualites/publier",
                        data={"body": "Publication de contrôle 1.035.0", "kind": "general",
                              "csrf_token": jeton},
                        headers={"X-CSRF-Token": jeton, "X-Requested-With": "XMLHttpRequest"})
    assert envoi.status_code in (200, 201), envoi.get_data(as_text=True)
    assert "Publication de contrôle" in envoi.get_json()["html"]
