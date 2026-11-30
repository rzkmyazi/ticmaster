# -*- coding: utf-8 -*-
"""V2.4 — Matières : TIC, Histoire-Géographie, EPS, Anglais, Philosophie.

Vérifie que l'élève choisit ses cours par matière, que la création est
réservée au SUPER ADMIN et que le personnel ne voit pas les menus du fondateur.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import Module, Subject, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        from app.subjects_seed import ensure_subjects

        ensure_subjects()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def v_client(v_app):
    return v_app.test_client()


def _user(app, username, role=ROLE_USER, password="MotDePasse2026!"):
    with app.app_context():
        person = User(username=username, full_name=username.title(), role=role,
                      status="active", email=f"{username}@tic.mg",
                      must_change_password=False)
        person.set_password(password)
        db.session.add(person)
        db.session.commit()
        return person.id


def _csrf(client, path="/auth/connexion"):
    """Jeton CSRF stocké dans la session serveur (posé à la première requête)."""
    client.get(path)
    with client.session_transaction() as sess:
        token = sess.get("csrf_token")
    if token:
        return token
    import re

    page = client.get(path).get_data(as_text=True)
    match = re.search(r'name="csrf_token" value="([^"]+)"', page)
    return match.group(1) if match else ""


def _connexion(client, username, password="MotDePasse2026!"):
    token = _csrf(client)
    return client.post("/auth/connexion", data={"csrf_token": token, "identifier": username,
                                                "password": password})


def _token(client, path="/admin/cours/ajouter"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


# --------------------------------------------------------------------------- #
# Installation
# --------------------------------------------------------------------------- #
def test_les_cinq_matieres_existent(v_app):
    with v_app.app_context():
        noms = [m.name for m in Subject.query.order_by(Subject.order_index).all()]
    assert noms == ["TIC", "Histoire-Géographie", "EPS", "Anglais", "Philosophie"]


def test_installation_idempotente(v_app):
    with v_app.app_context():
        from app.subjects_seed import ensure_subjects

        assert ensure_subjects() == []          # rien n'est recréé
        assert Subject.query.count() == 5


def test_un_module_sans_matiere_est_rattache_a_tic(v_app):
    """Cas réel : les cours existaient avant la V2.4, donc sans matière."""
    with v_app.app_context():
        for matiere in Subject.query.all():
            db.session.delete(matiere)
        db.session.add(Module(title="Ancien cours", slug="ancien-cours", status="published"))
        db.session.commit()

        from app.subjects_seed import ensure_subjects

        assert ensure_subjects()          # la table était vide : les 5 matières reviennent
        tic = Subject.query.filter_by(slug="tic").first()
        assert tic is not None
        assert Module.query.filter_by(slug="ancien-cours").first().subject_id == tic.id


# --------------------------------------------------------------------------- #
# L'élève choisit ses cours
# --------------------------------------------------------------------------- #
def test_accueil_eleve_propose_les_matieres(v_app, v_client):
    _user(v_app, "amina")
    _connexion(v_client, "amina")
    page = v_client.get("/espace").get_data(as_text=True)
    assert "Choisissez vos cours" in page
    for nom in ("TIC", "Histoire-Géographie", "EPS", "Anglais", "Philosophie"):
        assert nom in page, nom


def test_catalogue_filtre_par_matiere(v_app, v_client):
    with v_app.app_context():
        tic = Subject.query.filter_by(slug="tic").first()
        hist = Subject.query.filter_by(slug="histoire-geographie").first()
        db.session.add_all([
            Module(title="Cours TIC A", slug="cours-tic-a", status="published",
                   subject_id=tic.id, order_index=1),
            Module(title="Cours Histoire A", slug="cours-histoire-a", status="published",
                   subject_id=hist.id, order_index=1),
        ])
        db.session.commit()
    _user(v_app, "bruno")
    _connexion(v_client, "bruno")

    tout = v_client.get("/cours").get_data(as_text=True)
    assert "Cours TIC A" in tout and "Cours Histoire A" in tout

    tic_only = v_client.get("/cours?matiere=tic").get_data(as_text=True)
    assert "Cours TIC A" in tic_only and "Cours Histoire A" not in tic_only

    hist_only = v_client.get("/cours?matiere=histoire-geographie").get_data(as_text=True)
    assert "Cours Histoire A" in hist_only and "Cours TIC A" not in hist_only


def test_matiere_masquee_disparait_pour_les_eleves(v_app, v_client):
    with v_app.app_context():
        hist = Subject.query.filter_by(slug="histoire-geographie").first()
        db.session.add(Module(title="Cours Histoire B", slug="cours-histoire-b",
                              status="published", subject_id=hist.id))
        hist.is_active = False
        db.session.commit()
    _user(v_app, "carla")
    _connexion(v_client, "carla")
    page = v_client.get("/cours").get_data(as_text=True)
    assert "Cours Histoire B" not in page
    assert "Cours Histoire B" not in v_client.get("/espace").get_data(as_text=True)


# --------------------------------------------------------------------------- #
# Ajout des cours : SUPER ADMIN seulement
# --------------------------------------------------------------------------- #
def test_page_ajout_des_cours_reservee_au_fondateur(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _user(v_app, "prof", role=ROLE_ADMIN)
    _user(v_app, "eleve")

    _connexion(v_client, "chef")
    assert v_client.get("/admin/cours/ajouter").status_code == 200

    prof = v_app.test_client()
    _connexion(prof, "prof")
    assert prof.get("/admin/cours/ajouter").status_code == 403

    eleve = v_app.test_client()
    _connexion(eleve, "eleve")
    assert eleve.get("/admin/cours/ajouter").status_code == 403


def test_menu_ajout_des_cours_pour_le_fondateur_seulement(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _user(v_app, "prof", role=ROLE_ADMIN)

    _connexion(v_client, "chef")
    assert "Ajout des cours" in v_client.get("/admin/").get_data(as_text=True)

    prof = v_app.test_client()
    _connexion(prof, "prof")
    assert "Ajout des cours" not in prof.get("/admin/").get_data(as_text=True)


def test_le_fondateur_cree_une_matiere_et_un_cours(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")

    token = _token(v_client)
    v_client.post("/admin/cours/ajouter",
                  data={"csrf_token": token, "action": "matiere",
                        "name": "SVT", "description": "Sciences de la vie"})

    with v_app.app_context():
        svt = Subject.query.filter_by(slug="svt").first()
        assert svt is not None and svt.is_active

    token = _token(v_client)
    v_client.post("/admin/cours/ajouter",
                  data={"csrf_token": token, "action": "module", "subject_id": svt_id(svt),
                        "title": "La cellule", "published": "1"})

    with v_app.app_context():
        cours = Module.query.filter_by(slug="la-cellule").first()
        assert cours is not None
        assert cours.subject_id == Subject.query.filter_by(slug="svt").first().id
        assert cours.status == "published"


def svt_id(svt):
    # l'objet a été détaché de la session : on relit l'identifiant
    return svt.id


def test_creation_de_matiere_refusee_pour_un_professeur(v_app, v_client):
    _user(v_app, "prof", role=ROLE_ADMIN)
    _connexion(v_client, "prof")
    token = _token(v_client, "/admin/")
    response = v_client.post("/admin/cours/ajouter",
                             data={"csrf_token": token, "action": "matiere", "name": "SVT"})
    assert response.status_code == 403
    with v_app.app_context():
        assert Subject.query.filter_by(slug="svt").first() is None


def test_masquer_une_matiere_ne_supprime_rien(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    with v_app.app_context():
        eps = Subject.query.filter_by(slug="eps").first()
        eps_id = eps.id
    token = _token(v_client)
    v_client.post(f"/admin/cours/ajouter/{eps_id}/statut", data={"csrf_token": token})
    with v_app.app_context():
        eps = db.session.get(Subject, eps_id)
        assert eps.is_active is False
        assert len(eps.modules) == 0            # aucune donnée perdue
