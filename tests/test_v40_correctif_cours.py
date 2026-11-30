# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.016.0 : correctif de la page « Ajouter cours ».

Constat (capture du 9 novembre 2026) : sur l'onglet « Ajouter cours » du super
administrateur, le code JavaScript du sélecteur d'icônes s'affichait en clair à
la place de la page.

Cause : le `<script>` du sélecteur avait été collé **dans le bloc `title`** du
gabarit. Comme il contient des guillemets, il refermait l'attribut
`content="…"` de `og:title` et `twitter:title` ; le navigateur rendait alors le
reste de la balise comme du texte, sur toute la page.

Ces tests empêchent le retour du défaut et vérifient que le formulaire continue
de fonctionner réellement (création d'une matière, icône emoji enregistrée).
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import Subject, User

RACINE = Path("app/templates")
GABARIT = RACINE / "admin" / "course_new.html"
BASE = RACINE / "base.html"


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


def _patron(app) -> User:
    compte = User(username="patron", role="super_admin", status="active",
                  must_change_password=False, first_name="Pa", last_name="Tron")
    compte.set_password("MotDePasse2026!")
    db.session.add(compte)
    db.session.commit()
    return compte


def _connecte(app, identifiant: str = "patron"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


# --------------------------------------------------------------------------- #
# 1. Le gabarit : plus aucun script dans le titre
# --------------------------------------------------------------------------- #
def test_le_bloc_title_ne_contient_que_du_texte():
    source = GABARIT.read_text(encoding="utf-8")
    bloc = re.search(r"{% block title %}(.*?){% endblock %}", source, re.S)
    assert bloc, "le gabarit doit définir un bloc title"
    assert "<script" not in bloc.group(1)
    assert bloc.group(1).strip() == "Ajout des cours"


def test_aucun_gabarit_ne_glisse_de_script_dans_un_titre():
    """Le défaut ne doit pas pouvoir réapparaître ailleurs."""
    for fichier in RACINE.rglob("*.html"):
        source = fichier.read_text(encoding="utf-8", errors="ignore")
        for bloc in re.finditer(r"{% block (title|page_title|page_subtitle) %}(.*?){% endblock %}",
                                source, re.S):
            assert "<script" not in bloc.group(2).lower(), f"{fichier} → bloc {bloc.group(1)}"


def test_le_script_du_selecteur_d_icones_est_dans_le_bloc_scripts():
    source = GABARIT.read_text(encoding="utf-8")
    assert "{% block scripts %}" in source
    apres = source[source.find("{% block scripts %}"):]
    assert "data-icon-picker" in apres, "le script vit avec les autres scripts de la page"
    assert source.count("document.querySelectorAll('[data-icon-picker]')") == 1


def test_les_balises_de_partage_sont_protegees():
    source = BASE.read_text(encoding="utf-8")
    assert 'property="og:title" content="{{ self.title()|striptags|trim|e }}"' in source
    assert 'name="twitter:title" content="{{ self.title()|striptags|trim|e }}"' in source


# --------------------------------------------------------------------------- #
# 2. La page réelle
# --------------------------------------------------------------------------- #
def test_la_page_ajouter_cours_n_affiche_plus_de_code(app):
    _patron(app)
    client = _connecte(app)
    reponse = client.get("/admin/cours/ajouter")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)

    tete = page.split("</head>")[0]
    assert "querySelectorAll" not in tete, "aucun code dans l'en-tête"
    assert "document.createElement" not in tete
    assert re.search(r"<title>\s*Ajout des cours\s*</title>", page), "titre propre"
    assert 'property="og:title" content="Ajout des cours"' in page
    # Le code n'apparaît que dans de vraies balises <script>, jamais en texte.
    corps_sans_scripts = re.sub(r"<script.*?</script>", "", page.split("<body", 1)[1], flags=re.S)
    assert "lecteur.readAsDataURL" not in corps_sans_scripts
    assert "bouton.dataset.emoji" not in corps_sans_scripts
    assert "querySelectorAll('[data-icon-picker]')" not in corps_sans_scripts


def test_le_selecteur_d_icones_et_le_formulaire_sont_intacts(app):
    _patron(app)
    client = _connecte(app)
    page = client.get("/admin/cours/ajouter").get_data(as_text=True)
    assert page.count("data-icon-picker") >= 2, "matière et cours ont chacun leur sélecteur"
    assert page.count('class="emoji-btn"') >= 40
    assert 'name="name"' in page and 'name="icon"' in page and 'name="icon_file"' in page
    assert "Créer la matière" in page and "Créer le cours" in page


def test_une_matire_se_cree_reellement_avec_son_icone(app):
    _patron(app)
    client = _connecte(app)
    page = client.get("/admin/cours/ajouter").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = client.post("/admin/cours/ajouter", data={
        "csrf_token": jeton,
        "action": "matiere",
        "name": "Sciences physiques",
        "description": "Contrôle du formulaire",
        "icon": "🧪",
        "order_index": "6",
    }, follow_redirects=True)
    assert reponse.status_code == 200
    matiere = Subject.query.filter_by(name="Sciences physiques").first()
    assert matiere is not None, "la matière doit être enregistrée en base"
    assert matiere.icon == "🧪"
    assert "Sciences physiques" in reponse.get_data(as_text=True)


def test_la_page_ne_casse_pas_les_autres_ecrans(app):
    _patron(app)
    client = _connecte(app)
    for chemin in ("/admin/", "/admin/cours", "/admin/cours/ajouter", "/espace", "/messages"):
        assert client.get(chemin, follow_redirects=True).status_code == 200, chemin
