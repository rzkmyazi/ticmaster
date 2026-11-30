# -*- coding: utf-8 -*-
"""V3.1 — La matière (le rôle) d'un administrateur est nommée par le fondateur.

Demande du fondateur (30/10/2026) :

> « Seule la super Administrateur a le droit de nommer les rôles (matière) des
> administrateurs. Donc quand on crée un administrateur, il faut que la super
> administrateur ajoute son rôle. »

Ce que ces tests vérifient réellement :

1. créer un ADMIN sans matière est refusé (aucun compte en base) ;
2. créer un ADMIN avec une matière enregistre la matière et le titre
   « Professeur de … » ;
3. un professeur (ADMIN) ne peut ni créer un ADMIN, ni changer sa matière ni
   celle d'un collègue (403) ;
4. l'intéressé lui-même ne peut pas changer sa matière via la fiche utilisateur ;
5. seul le fondateur change la matière après coup (`/admin/administrateurs/<id>/matiere`) ;
6. repasser un professeur en élève efface la matière ;
7. la matière reste facultative pour un élève (aucune régression sur les élèves) ;
8. la liste des administrateurs affiche la matière et signale ceux qui n'en ont pas.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (Module, Subject, User,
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
    _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN, "Fondateur Aupairworld Mada")
    svt = _matiere(app, "SVT", "svt", 1)
    eps = _matiere(app, "EPS", "eps", 2)
    _utilisateur(app, "prof.svt", ROLE_ADMIN, "Professeur SVT", subject_id=svt)
    _utilisateur(app, "prof.eps", ROLE_ADMIN, "Professeur EPS", subject_id=eps)
    eleve = _utilisateur(app, "apprenant", ROLE_USER, "Apprenant Test")
    with app.app_context():
        m1 = Module(title="La cellule", slug="svt-cellule", subject_id=svt, status="published",
                    order_index=1, estimated_minutes=30)
        m2 = Module(title="Athlétisme", slug="eps-athletisme", subject_id=eps, status="published",
                    order_index=1, estimated_minutes=30)
        db.session.add_all([m1, m2])
        db.session.commit()
    return {"svt": svt, "eps": eps, "eleve": eleve}


# --------------------------------------------------------------------------- #
# 1-2. Création d'un administrateur : matière obligatoire
# --------------------------------------------------------------------------- #
def test_creation_admin_sans_matiere_refusee(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post("/admin/administrateurs",
                    data={"csrf_token": jeton, "full_name": "Rakoto Miora",
                          "username": "miora", "email": "", "password": ""},
                    follow_redirects=False)
    assert r.status_code == 200
    assert "Nommez la matière (rôle) de ce professeur" in r.get_data(as_text=True)
    with v_app.app_context():
        assert User.query.filter_by(username="miora").first() is None


def test_creation_admin_avec_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post("/admin/administrateurs",
                    data={"csrf_token": jeton, "full_name": "Rakoto Miora",
                          "username": "miora", "email": "", "password": "MotDePasse2026!",
                          "subject_id": str(monde["svt"])},
                    follow_redirects=False)
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "Compte professeur créé" in html
    assert "professeur de SVT" in html
    with v_app.app_context():
        miora = User.query.filter_by(username="miora").one()
        assert miora.role == ROLE_ADMIN
        assert miora.professor_subject_id == monde["svt"]
        assert miora.subject_label == "SVT"
        assert miora.professor_title == "Professeur de SVT"


def test_matiere_inconnue_refusee(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post("/admin/administrateurs",
                    data={"csrf_token": jeton, "full_name": "Rakoto Miora",
                          "username": "miora", "email": "", "password": "",
                          "subject_id": "9999"},
                    follow_redirects=False)
    assert r.status_code == 200
    assert "Nommez la matière (rôle) de ce professeur" in r.get_data(as_text=True)
    with v_app.app_context():
        assert User.query.filter_by(username="miora").first() is None


# --------------------------------------------------------------------------- #
# 3-4. Personne d'autre ne nomme la matière
# --------------------------------------------------------------------------- #
def test_un_professeur_ne_cree_pas_d_admin(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/utilisateurs/nouveau")

    r = client.post("/admin/utilisateurs/nouveau",
                    data={"csrf_token": jeton, "full_name": "Faux Chef", "username": "faux.chef",
                          "email": "", "role": ROLE_ADMIN, "status": "active"},
                    follow_redirects=False)
    # 403 (interdit) ou formulaire réaffiché : dans tous les cas aucun compte créé
    assert r.status_code in (200, 302, 403)
    with v_app.app_context():
        assert User.query.filter_by(username="faux.chef").first() is None


def test_un_professeur_ne_change_pas_sa_matiere(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof = User.query.filter_by(username="prof.svt").one()
        prof_id = prof.id
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/utilisateurs")

    r = client.post(f"/admin/utilisateurs/{prof_id}/modifier",
                    data={"csrf_token": jeton, "full_name": "Professeur SVT",
                          "username": "prof.svt", "email": "", "role": ROLE_ADMIN,
                          "status": "active", "professor_subject_id": str(monde["eps"])},
                    follow_redirects=False)
    assert r.status_code in (302, 403)
    with v_app.app_context():
        assert db.session.get(User, prof_id).professor_subject_id == monde["svt"]


def test_un_professeur_ne_change_pas_la_matiere_d_un_collegue(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        collegue = User.query.filter_by(username="prof.eps").one()
        collegue_id = collegue.id

    # route dédiée : réservée au fondateur
    client = _connexion(v_app, "prof.svt")
    jeton = _csrf(client, "/admin/utilisateurs")
    r = client.post(f"/admin/administrateurs/{collegue_id}/matiere",
                    data={"csrf_token": jeton, "subject_id": str(monde["svt"])},
                    follow_redirects=False)
    assert r.status_code in (302, 403)
    with v_app.app_context():
        assert db.session.get(User, collegue_id).professor_subject_id == monde["eps"]


def test_l_eleve_ne_change_pas_sa_propre_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "apprenant")
    jeton = _csrf(client, "/parametres")

    r = client.post(f"/admin/utilisateurs/{monde['eleve']}/modifier",
                    data={"csrf_token": jeton, "full_name": "Apprenant Test",
                          "username": "apprenant", "role": ROLE_ADMIN,
                          "professor_subject_id": str(monde["svt"])},
                    follow_redirects=False)
    assert r.status_code in (302, 403)
    with v_app.app_context():
        eleve = db.session.get(User, monde["eleve"])
        assert eleve.role == ROLE_USER and eleve.professor_subject_id is None


# --------------------------------------------------------------------------- #
# 5-6. Le fondateur nomme et renomme
# --------------------------------------------------------------------------- #
def test_le_fondateur_change_la_matiere(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof_id = User.query.filter_by(username="prof.svt").one().id
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post(f"/admin/administrateurs/{prof_id}/matiere",
                    data={"csrf_token": jeton, "subject_id": str(monde["eps"])},
                    follow_redirects=False)
    assert r.status_code == 302
    with v_app.app_context():
        prof = db.session.get(User, prof_id)
        assert prof.professor_subject_id == monde["eps"]
        assert prof.professor_title == "Professeur d'EPS"


def test_le_fondateur_confie_les_cours_en_meme_temps(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof_id = User.query.filter_by(username="prof.eps").one().id
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    client.post(f"/admin/administrateurs/{prof_id}/matiere",
                data={"csrf_token": jeton, "subject_id": str(monde["svt"]),
                      "assign_courses": "1"}, follow_redirects=False)
    with v_app.app_context():
        cours = Module.query.filter_by(slug="svt-cellule").one()
        assert cours.created_by == prof_id


def test_repasser_en_eleve_efface_la_matiere(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof_id = User.query.filter_by(username="prof.svt").one().id
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post(f"/admin/administrateurs/{prof_id}/promouvoir",
                    data={"csrf_token": jeton, "role": ROLE_USER}, follow_redirects=False)
    assert r.status_code == 302
    with v_app.app_context():
        prof = db.session.get(User, prof_id)
        assert prof.role == ROLE_USER
        assert prof.professor_subject_id is None


# --------------------------------------------------------------------------- #
# 7-8. Pas de régression élèves / affichage
# --------------------------------------------------------------------------- #
def test_un_eleve_se_cree_sans_matiere(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/utilisateurs/nouveau")

    r = client.post("/admin/utilisateurs/nouveau",
                    data={"csrf_token": jeton, "full_name": "Nouvel Élève",
                          "username": "nouvel.eleve", "email": "", "role": ROLE_USER,
                          "status": "active", "password": "MotDePasse2026!"},
                    follow_redirects=False)
    assert r.status_code in (200, 302)
    with v_app.app_context():
        eleve = User.query.filter_by(username="nouvel.eleve").one()
        assert eleve.role == ROLE_USER and eleve.professor_subject_id is None


def test_la_liste_des_administrateurs_affiche_la_matiere(v_app):
    monde = _monde(v_app)
    sans = _utilisateur(v_app, "sans.matiere", ROLE_ADMIN, "Sans Matière")

    client = _connexion(v_app, "Aupairworld Mada")
    html = client.get("/admin/administrateurs").get_data(as_text=True)
    assert "Rôle (matière)" in html
    assert "SVT" in html and "EPS" in html
    assert "Sans matière" in html or "sans matière" in html


def test_la_fiche_du_professeur_affiche_son_titre(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof_id = User.query.filter_by(username="prof.svt").one().id
    client = _connexion(v_app, "Aupairworld Mada")

    html = client.get(f"/admin/utilisateurs/{prof_id}").get_data(as_text=True)
    assert "professeur de SVT" in html


def test_le_professeur_voit_son_titre_sur_son_tableau_de_bord(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.svt")
    html = client.get("/admin/").get_data(as_text=True)
    assert "Professeur de SVT" in html


def test_le_professeur_n_est_pas_un_super_admin(v_app):
    """Rappel de la règle : promouvoir en SUPER ADMIN reste impossible."""
    monde = _monde(v_app)
    with v_app.app_context():
        eleve_id = User.query.filter_by(username="apprenant").one().id
    client = _connexion(v_app, "Aupairworld Mada")
    jeton = _csrf(client, "/admin/administrateurs")

    r = client.post(f"/admin/administrateurs/{eleve_id}/promouvoir",
                    data={"csrf_token": jeton, "role": ROLE_SUPER_ADMIN,
                          "subject_id": str(monde["svt"])}, follow_redirects=False)
    assert r.status_code == 400
    with v_app.app_context():
        assert db.session.get(User, eleve_id).role == ROLE_USER
