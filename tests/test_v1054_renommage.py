# -*- coding: utf-8 -*-
"""Build 1.055.0 — le super administrateur peut changer un nom d'utilisateur.

Le nom d'utilisateur est ce que la personne tape pour se connecter. Jusqu'ici
il était figé après création. Le fondateur a demandé à pouvoir le corriger
(faute de frappe, identifiant mal formé).

Garde-fous vérifiés ici :
  * seul le **super administrateur** peut le changer ;
  * un identifiant déjà pris est refusé, sans rien casser ;
  * le renommage est inscrit au journal du compte ;
  * **aucun compte n'est jamais supprimé** par ces opérations.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE,
                        AuditLog, User)


@pytest.fixture()
def r_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


MDP = "MotDePasse2026!"


def _compte(app, username, role=ROLE_USER, **extra):
    with app.app_context():
        user = User(username=username, full_name=username.title(), role=role,
                    status=STATUS_ACTIVE, must_change_password=False, **extra)
        user.set_password(MDP)
        db.session.add(user)
        db.session.commit()
        return user.id


def _jeton(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _connecter(client, identifiant):
    return client.post("/auth/connexion",
                       data={"csrf_token": _jeton(client), "identifier": identifiant,
                             "password": MDP}, follow_redirects=False)


def _formulaire(user_id, **champs):
    donnees = {"full_name": "Un Eleve", "username": "", "email": "", "role": ROLE_USER,
               "status": STATUS_ACTIVE, "bio": "", "last_name": "", "first_name": "",
               "pseudo": "", "study_level": "", "gender": "", "class_group": "",
               "class_number": "", "user_id": str(user_id)}
    donnees.update(champs)
    return donnees


# ---------------------------------------------------------------------------
# 1. Le super administrateur peut renommer
# ---------------------------------------------------------------------------
def test_le_super_administrateur_renomme_un_compte(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="eleve.corrige")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve.corrige"


def test_le_nouvel_identifiant_permet_de_se_connecter(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="nouveau.nom")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    autre = r_app.test_client()
    reponse = _connecter(autre, "nouveau.nom")
    assert reponse.status_code == 302, "la connexion doit accepter le nouvel identifiant"


def test_l_ancien_identifiant_ne_permet_plus_de_se_connecter(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="nouveau.nom")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    autre = r_app.test_client()
    reponse = _connecter(autre, "eleve")
    assert reponse.status_code != 302 or "/auth/connexion" in (
        reponse.headers.get("Location") or "")


def test_le_renommage_est_inscrit_au_journal(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="eleve2")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        trace = AuditLog.query.filter_by(action="user.renamed").first()
        assert trace is not None, "le changement d'identifiant doit laisser une trace"
        assert trace.target == "eleve2"
        assert "eleve" in (trace.details or ""), "l'ancien identifiant doit rester lisible"


# ---------------------------------------------------------------------------
# 2. Les garde-fous
# ---------------------------------------------------------------------------
def test_un_professeur_ne_peut_pas_renommer(r_app):
    _compte(r_app, "prof", ROLE_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "prof")
    donnees = _formulaire(eleve, username="pirate")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve"


def test_un_identifiant_deja_pris_est_refuse(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)
    _compte(r_app, "occupe", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="occupe")
    donnees["csrf_token"] = _jeton(client)
    reponse = client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                          follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve", "rien ne doit changer"
    assert "déjà utilisé" in reponse.get_data(as_text=True)


def test_un_identifiant_invalide_est_refuse(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="a")          # trop court
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve"


def test_un_identifiant_vide_ne_renomme_pas(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve"


def test_la_casse_du_nouvel_identifiant_est_normalisee(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="Eleve.Majuscules")
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        assert db.session.get(User, eleve).username == "eleve.majuscules"


# ---------------------------------------------------------------------------
# 3. Aucun compte n'est jamais supprimé
# ---------------------------------------------------------------------------
def test_aucun_compte_n_est_supprime_par_le_renommage(r_app):
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    for nom in ("a1", "a2", "a3", "a4"):
        _compte(r_app, nom, ROLE_USER)

    client = r_app.test_client()
    _connecter(client, "patron")
    for nom in ("a1", "a2", "a3", "a4"):
        with r_app.app_context():
            identifiant = User.query.filter_by(username=nom).first().id
        donnees = _formulaire(identifiant, username=nom + ".x")
        donnees["csrf_token"] = _jeton(client)
        client.post(f"/admin/utilisateurs/{identifiant}/modifier", data=donnees,
                    follow_redirects=True)

    with r_app.app_context():
        assert User.query.count() == 5, "les 5 comptes doivent toujours exister"


def test_le_profil_et_la_progression_survivent_au_renommage(r_app):
    """Les données liées pointent sur l'identifiant interne, pas sur le nom."""
    _compte(r_app, "patron", ROLE_SUPER_ADMIN)
    eleve = _compte(r_app, "eleve", ROLE_USER, email="eleve@exemple.mg",
                    study_level="B1", pseudo="eleve")
    with r_app.app_context():
        avant = db.session.get(User, eleve)
        courriel, niveau, pseudo = avant.email, avant.study_level, avant.pseudo

    client = r_app.test_client()
    _connecter(client, "patron")
    donnees = _formulaire(eleve, username="autre.nom", email=courriel,
                          study_level=niveau, pseudo=pseudo)
    donnees["csrf_token"] = _jeton(client)
    client.post(f"/admin/utilisateurs/{eleve}/modifier", data=donnees,
                follow_redirects=True)

    with r_app.app_context():
        apres = db.session.get(User, eleve)
        assert apres is not None
        assert (apres.email, apres.study_level, apres.pseudo) == (courriel, niveau, pseudo)
