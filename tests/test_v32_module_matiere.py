# -*- coding: utf-8 -*-
"""V3.2 — La matière d'un module est le rôle du professeur.

Demande du fondateur (30/10/2026) :

> « Dans L'administrateur. Modules d'étude / nouveau Module : La Matière ne sera
> le rôle de l'administrateur ainsi que les catégories sont celles des
> catégories de la rôle administrateur. »

Autrement dit, pour un professeur :

1. le champ **Matière** du formulaire « Nouveau module » n'est plus un choix :
   c'est **sa matière** (celle que le fondateur lui a nommée en V3.1) ;
2. la liste des **catégories** ne contient que celles de cette matière ;
3. même en forgeant une requête, rien d'autre n'est accepté (contrôle serveur) :
   une matière étrangère ou une catégorie d'une autre matière sont refusées ;
4. un professeur dont le rôle n'est pas encore nommé ne crée pas de module et
   reçoit une explication ;
5. le fondateur, lui, garde le choix complet (aucune régression).
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (Category, Module, Subject, User,
                        ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER)


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
def _utilisateur(app, username, role, full_name=None, password="MotDePasse2026!",
                 subject_id=None):
    with app.app_context():
        u = User(username=username, full_name=full_name or username.title(), role=role,
                 status="active", must_change_password=False,
                 professor_subject_id=subject_id)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _matiere(app, nom, slug, ordre=1):
    with app.app_context():
        s = Subject.query.filter_by(slug=slug).first()
        if s is None:
            s = Subject(name=nom, slug=slug, icon="book", order_index=ordre, is_active=True)
            db.session.add(s)
            db.session.commit()
        return s.id


def _categorie(app, nom, slug, subject_id):
    with app.app_context():
        c = Category(name=nom, slug=slug, subject_id=subject_id, order_index=1)
        db.session.add(c)
        db.session.commit()
        return c.id


def _texte(reponse) -> str:
    """Le HTML avec les apostrophes françaises échappées remises en clair."""
    return reponse.get_data(as_text=True).replace("&#39;", "'").replace("&#x27;", "'")


def _csrf(client, path):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    client.post("/auth/connexion", data={"csrf_token": _csrf(client, "/auth/connexion"),
                                         "identifier": identifiant, "password": motdepasse})
    return client


def _monde(app):
    """Deux matières, deux professeurs, deux catégories chacune."""
    _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN, "Fondateur Aupairworld Mada")
    svt = _matiere(app, "SVT", "svt", 1)
    eps = _matiere(app, "EPS", "eps", 2)
    _utilisateur(app, "prof.svt", ROLE_ADMIN, "Professeur SVT", subject_id=svt)
    _utilisateur(app, "prof.eps", ROLE_ADMIN, "Professeur EPS", subject_id=eps)
    _utilisateur(app, "prof.sans.role", ROLE_ADMIN, "Professeur Sans Rôle")
    cat_svt = _categorie(app, "Biologie", "svt-biologie", svt)
    cat_eps = _categorie(app, "Athlétisme", "eps-athletisme", eps)
    return {"svt": svt, "eps": eps, "cat_svt": cat_svt, "cat_eps": cat_eps}


# --------------------------------------------------------------------------- #
# 1. Le formulaire affiche la matière du rôle, et elle seule
# --------------------------------------------------------------------------- #
def test_le_formulaire_du_professeur_affiche_sa_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    html = client.get("/admin/modules").get_data(as_text=True)

    assert "Votre rôle" in html
    assert 'name="subject_id" value="%d"' % monde["svt"] in html      # champ figé
    assert "SVT" in html
    # aucune trace de l'autre matière dans le formulaire
    assert "EPS" not in html.split('id="categories"')[0]


def test_les_categories_proposees_sont_celles_de_sa_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    html = client.get("/admin/modules").get_data(as_text=True)

    formulaire = html.split('action="/admin/modules/nouveau"')[1].split("</form>")[0]
    assert "Biologie" in formulaire
    assert "Athlétisme" not in formulaire


def test_le_fondateur_garde_le_choix_de_la_matiere(v_app):
    _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    html = client.get("/admin/modules").get_data(as_text=True)

    assert 'id="subject_id"' in html and 'name="subject_id"' in html
    assert "Votre rôle" not in html
    formulaire = html.split('action="/admin/modules/nouveau"')[1].split("</form>")[0]
    assert "Biologie" in formulaire and "Athlétisme" in formulaire


# --------------------------------------------------------------------------- #
# 2. Création : la matière et la catégorie viennent du rôle
# --------------------------------------------------------------------------- #
def test_creation_du_module_dans_sa_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/modules")

    client.post("/admin/modules/nouveau",
                data={"csrf_token": jeton, "title": "La cellule et le vivant",
                      "summary": "Cours de SVT", "subject_id": str(monde["svt"]),
                      "category_id": str(monde["cat_svt"])},
                follow_redirects=False)
    with v_app.app_context():
        module = Module.query.filter_by(slug="la-cellule-et-le-vivant").one()
        assert module.subject_id == monde["svt"]
        assert module.category_id == monde["cat_svt"]


def test_matiere_etrangere_ignoree_par_le_serveur(v_app):
    """Un professeur de SVT qui forge « subject_id = EPS » crée quand même en SVT."""
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/modules")

    client.post("/admin/modules/nouveau",
                data={"csrf_token": jeton, "title": "Cours forcé", "subject_id": str(monde["eps"])},
                follow_redirects=False)
    with v_app.app_context():
        module = Module.query.filter_by(slug="cours-force").one()
        assert module.subject_id == monde["svt"], "la matière du rôle doit l'emporter"


def test_categorie_d_une_autre_matiere_refusee(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/modules")

    r = client.post("/admin/modules/nouveau",
                    data={"csrf_token": jeton, "title": "Cours piégé",
                          "category_id": str(monde["cat_eps"])},
                    follow_redirects=True)
    assert "n'appartient pas à la matière de votre rôle" in _texte(r)
    with v_app.app_context():
        assert Module.query.filter_by(slug="cours-piege").first() is None


def test_professeur_sans_role_ne_cree_pas_de_module(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.sans.role")
    jeton = _csrf(client, "/admin/modules")

    r = client.post("/admin/modules/nouveau",
                    data={"csrf_token": jeton, "title": "Cours orphelin",
                          "subject_id": str(monde["svt"])},
                    follow_redirects=True)
    assert "n'a pas encore été nommé par le fondateur" in _texte(r)
    with v_app.app_context():
        assert Module.query.filter_by(slug="cours-orphelin").first() is None


# --------------------------------------------------------------------------- #
# 3. Fiche du module : même règle
# --------------------------------------------------------------------------- #
def _module(app, titre, slug, subject_id, professeur):
    with app.app_context():
        prof = User.query.filter_by(username=professeur).one()
        m = Module(title=titre, slug=slug, subject_id=subject_id, status="published",
                   order_index=1, estimated_minutes=30, created_by=prof.id)
        db.session.add(m)
        db.session.commit()
        return m.id


def test_la_fiche_du_module_montre_la_matiere_du_role(v_app):
    monde = _monde(v_app)
    module_id = _module(v_app, "La cellule", "svt-cellule", monde["svt"], "prof.svt")
    client = _connexion(v_app, "prof.svt")
    html = client.get(f"/admin/modules/{module_id}/modifier").get_data(as_text=True)

    assert "Votre rôle" in html
    formulaire = html.split('<form method="post" enctype="multipart/form-data">')[1]
    categories = re.search(r'<select id="category_id".*?</select>', formulaire, re.S).group(0)
    assert "Biologie" in categories and "Athlétisme" not in categories


def test_le_professeur_ne_change_pas_la_matiere_de_son_cours(v_app):
    monde = _monde(v_app)
    module_id = _module(v_app, "La cellule", "svt-cellule", monde["svt"], "prof.svt")
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, f"/admin/modules/{module_id}/modifier")

    client.post(f"/admin/modules/{module_id}/modifier",
                data={"csrf_token": jeton, "title": "La cellule (maj)",
                      "subject_id": str(monde["eps"]), "category_id": str(monde["cat_svt"]),
                      "status": "published"},
                follow_redirects=False)
    with v_app.app_context():
        module = db.session.get(Module, module_id)
        assert module.subject_id == monde["svt"]
        assert module.title == "La cellule (maj)"
        assert module.category_id == monde["cat_svt"]


def test_categorie_etrangere_refusee_sur_la_fiche(v_app):
    monde = _monde(v_app)
    module_id = _module(v_app, "La cellule", "svt-cellule", monde["svt"], "prof.svt")
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, f"/admin/modules/{module_id}/modifier")

    r = client.post(f"/admin/modules/{module_id}/modifier",
                    data={"csrf_token": jeton, "title": "La cellule", "status": "published",
                          "category_id": str(monde["cat_eps"])},
                    follow_redirects=True)
    assert "n'appartient pas à la matière de votre cours" in _texte(r)
    with v_app.app_context():
        assert db.session.get(Module, module_id).category_id is None


# --------------------------------------------------------------------------- #
# 4. Catégories : un professeur ajoute dans sa matière, pas ailleurs
# --------------------------------------------------------------------------- #
def test_le_professeur_ajoute_une_categorie_dans_sa_matiere(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/modules")

    client.post("/admin/categories/nouvelle",
                data={"csrf_token": jeton, "name": "Écologie", "icon": "🌱"},
                follow_redirects=False)
    with v_app.app_context():
        categorie = Category.query.filter_by(name="Écologie").one()
        svt = Subject.query.filter_by(slug="svt").one()
        assert categorie.subject_id == svt.id


def test_le_professeur_ne_cree_pas_de_categorie_ailleurs(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/modules")

    r = client.post("/admin/categories/nouvelle",
                    data={"csrf_token": jeton, "name": "Sprint", "subject_id": str(monde["eps"])},
                    follow_redirects=True)
    assert "Vous ajoutez des catégories à votre matière" in _texte(r)
    with v_app.app_context():
        assert Category.query.filter_by(name="Sprint").first() is None


def test_le_fondateur_cree_toujours_dans_la_matiere_choisie(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/modules")

    client.post("/admin/categories/nouvelle",
                data={"csrf_token": jeton, "name": "Natation", "subject_id": str(monde["eps"])},
                follow_redirects=False)
    with v_app.app_context():
        assert Category.query.filter_by(name="Natation").one().subject_id == monde["eps"]


def test_ecran_sans_role_remplace_le_formulaire(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.sans.role")
    html = client.get("/admin/modules").get_data(as_text=True)

    assert "Votre rôle (matière) n'est pas encore nommé" in html
    assert 'action="/admin/modules/nouveau"' not in html
    assert 'action="/admin/categories/nouvelle"' not in html


def test_professeur_sans_role_n_ajoute_pas_de_categorie(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.sans.role")
    jeton = _csrf(client, "/admin/modules")
    r = client.post("/admin/categories/nouvelle",
                    data={"csrf_token": jeton, "name": "Catégorie sans rôle"},
                    follow_redirects=True)
    assert "Votre rôle (matière) n'a pas encore été nommé" in _texte(r)
    with v_app.app_context():
        assert Category.query.filter_by(name="Catégorie sans rôle").first() is None


# --------------------------------------------------------------------------- #
# 5. Aucune régression sur les droits
# --------------------------------------------------------------------------- #
def test_un_eleve_ne_cree_ni_module_ni_categorie(v_app):
    _monde(v_app)
    eleve = _utilisateur(v_app, "apprenant", ROLE_USER, "Apprenant Test")
    client = _connexion(v_app, "apprenant")
    jeton = _csrf(client, "/parametres")

    for url, donnees in (("/admin/modules/nouveau", {"title": "Cours pirate"}),
                         ("/admin/categories/nouvelle", {"name": "Catégorie pirate"})):
        r = client.post(url, data={"csrf_token": jeton, **donnees}, follow_redirects=False)
        assert r.status_code in (302, 403), url
    with v_app.app_context():
        assert Module.query.filter_by(slug="cours-pirate").first() is None
        assert Category.query.filter_by(name="Catégorie pirate").first() is None
