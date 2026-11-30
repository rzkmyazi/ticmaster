# -*- coding: utf-8 -*-
"""Rôles des battles — le super administrateur valide, il ne joue pas.

Lancement :  pytest -q tests/test_battles_roles.py
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.extensions import db
from app.models import (
    BattleMember, BattleRoom, Exercise, Module, Option, Question,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE, User, utcnow,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def b_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def b_client(b_app):
    return b_app.test_client()


def _user(b_app, username, role=ROLE_USER, password="MotDePasse2026!"):
    from app.models import User as U

    with b_app.app_context():
        user = U(username=username, full_name=username.title(), role=role,
                 status=STATUS_ACTIVE, must_change_password=False)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user.id


def _banque(b_app, n=6):
    """Six questions publiées : de quoi tirer une battle de 5 questions."""
    with b_app.app_context():
        module = Module(title="Réseaux", slug="reseaux", summary="", status="published",
                        order_index=1)
        db.session.add(module)
        db.session.flush()
        exercise = Exercise(module_id=module.id, title="Banque battle", kind="quiz",
                            term="1", published=True)
        db.session.add(exercise)
        db.session.flush()
        for i in range(n):
            question = Question(exercise_id=exercise.id, text=f"Question numéro {i} ?",
                                explanation="", points=1, order_index=i + 1)
            db.session.add(question)
            db.session.flush()
            db.session.add_all([
                Option(question_id=question.id, text="Bonne", is_correct=True, order_index=1),
                Option(question_id=question.id, text="Mauvaise", is_correct=False, order_index=2),
            ])
        db.session.commit()


def _jeton(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _connexion(client, identifiant, mot_de_passe="MotDePasse2026!"):
    jeton = _jeton(client)
    return client.post("/auth/connexion",
                       data={"csrf_token": jeton, "identifier": identifiant,
                             "password": mot_de_passe},
                       follow_redirects=False)


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _prepare(b_app):
    _banque(b_app)
    _user(b_app, "eleve")
    _user(b_app, "eleve2")
    _user(b_app, "prof", role=ROLE_ADMIN)
    _user(b_app, "chef", role=ROLE_SUPER_ADMIN)


# ---------------------------------------------------------------------------
# Le personnel ne joue pas
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("compte", ["chef", "prof"])
def test_le_personnel_ne_cree_pas_de_battle(b_app, b_client, compte):
    _prepare(b_app)
    _connexion(b_client, compte)
    jeton = _jeton(b_client)
    r = b_client.post("/api/battle/create", json={"mode": "solo"},
                      headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403
    data = r.get_json()
    assert data["ok"] is False and "ne participe pas" in data["error"]
    with b_app.app_context():
        assert BattleRoom.query.count() == 0
        assert BattleMember.query.count() == 0


def test_le_super_admin_ne_rejoint_pas(b_app, b_client):
    _prepare(b_app)
    # un élève crée et fait accepter sa battle
    _connexion(b_client, "eleve")
    jeton = _jeton(b_client)
    r = b_client.post("/api/battle/create", json={"mode": "group", "name": "Les As"},
                      headers={"X-CSRF-Token": jeton})
    assert r.status_code == 201
    code = r.get_json()["code"]
    with b_app.app_context():
        room = BattleRoom.query.filter_by(code=code).one()
        room.status = "lobby"
        db.session.commit()
        room_id = room.id

    client2 = b_app.test_client()
    _connexion(client2, "chef")
    jeton2 = _jeton(client2)
    r = client2.post("/api/battle/join", json={"code": code},
                     headers={"X-CSRF-Token": jeton2})
    assert r.status_code == 403
    with b_app.app_context():
        chef = User.query.filter_by(username="chef").one()
        assert BattleMember.query.filter_by(room_id=room_id, user_id=chef.id).count() == 0


def test_le_super_admin_ne_repond_pas(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "eleve")
    jeton = _jeton(b_client)
    code = b_client.post("/api/battle/create", json={"mode": "solo"},
                         headers={"X-CSRF-Token": jeton}).get_json()["code"]
    with b_app.app_context():
        room = BattleRoom.query.filter_by(code=code).one()
        room.status = "running"
        db.session.commit()
        question = db.session.get(Question, room.qids()[0])
        option_id = question.options[0].id

    client2 = b_app.test_client()
    _connexion(client2, "chef")
    jeton2 = _jeton(client2)
    for url, payload in (("/api/battle/answer", {"code": code, "option_id": option_id}),
                         ("/api/battle/start", {"code": code}),
                         ("/api/battle/rename", {"code": code, "name": "Triche"})):
        r = client2.post(url, json=payload, headers={"X-CSRF-Token": jeton2})
        assert r.status_code == 403, url
    assert client2.get(f"/api/battle/state?code={code}").status_code == 403


def test_pages_de_battle_redirigent_le_personnel(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "chef")
    r = b_client.get("/battle", follow_redirects=False)
    assert r.status_code == 302 and "/admin/battles" in r.headers["Location"]
    r = b_client.get("/battle/ABCDEF", follow_redirects=False)
    assert r.status_code == 302 and "/admin/battles" in r.headers["Location"]


# ---------------------------------------------------------------------------
# L'élève dépose une demande : elle attend la décision du super administrateur
# ---------------------------------------------------------------------------
def test_la_battle_de_l_eleve_attend_une_validation(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "eleve")
    jeton = _jeton(b_client)
    r = b_client.post("/api/battle/create", json={"mode": "solo"},
                      headers={"X-CSRF-Token": jeton})
    assert r.status_code == 201
    data = r.get_json()
    assert data["pending"] is True and data["status"] == "pending"
    with b_app.app_context():
        room = BattleRoom.query.filter_by(code=data["code"]).one()
        assert room.mode == "solo" and room.status == "pending"
        assert room.name == "Eleve"          # nom de l'utilisateur pour un solo


def test_le_super_admin_accepte_et_gere_les_questions(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "eleve")
    jeton = _jeton(b_client)
    code = b_client.post("/api/battle/create", json={"mode": "group", "name": "Groupe A"},
                         headers={"X-CSRF-Token": jeton}).get_json()["code"]
    with b_app.app_context():
        room = BattleRoom.query.filter_by(code=code).one()
        room_id = room.id
        avant = room.question_count
        assert avant == 5

    client2 = b_app.test_client()
    _connexion(client2, "chef")
    jeton2 = _jeton(client2)

    # 1. ajouter une question au battle avant de l'accepter
    r = client2.post(f"/admin/battles/{room_id}/questions",
                     data={"csrf_token": jeton2, "action": "create",
                           "text": "Quelle est la commande qui affiche l'adresse IP ?",
                           "option_1": "ipconfig", "option_2": "dir", "option_3": "cd",
                           "option_4": "", "correct": "1",
                           "explanation": "ipconfig (Windows) ou ip a (Linux).",
                           "points": "1"},
                     follow_redirects=False)
    assert r.status_code == 302
    with b_app.app_context():
        room = db.session.get(BattleRoom, room_id)
        assert room.question_count == avant + 1

    # 2. accepter la demande
    r = client2.post(f"/admin/battles/{room_id}/accepter",
                     data={"csrf_token": jeton2}, follow_redirects=False)
    assert r.status_code == 302
    with b_app.app_context():
        room = db.session.get(BattleRoom, room_id)
        assert room.status == "lobby"
        chef = User.query.filter_by(username="chef").one()
        assert BattleMember.query.filter_by(room_id=room_id, user_id=chef.id).count() == 0

    # 3. l'élève peut lancer sa battle
    r = b_client.post("/api/battle/start", json={"code": code},
                      headers={"X-CSRF-Token": jeton})
    assert r.status_code == 200


def test_administrateur_simple_accepte_aussi(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "eleve")
    jeton = _jeton(b_client)
    code = b_client.post("/api/battle/create", json={"mode": "solo"},
                         headers={"X-CSRF-Token": jeton}).get_json()["code"]
    with b_app.app_context():
        room_id = BattleRoom.query.filter_by(code=code).one().id

    client2 = b_app.test_client()
    _connexion(client2, "prof")
    jeton2 = _jeton(client2)
    r = client2.post(f"/admin/battles/{room_id}/accepter",
                     data={"csrf_token": jeton2}, follow_redirects=False)
    assert r.status_code == 302
    with b_app.app_context():
        assert db.session.get(BattleRoom, room_id).status == "lobby"


# ---------------------------------------------------------------------------
# Aucune entrée « Battle » dans l'interface du personnel
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("compte", ["chef", "prof"])
def test_aucun_menu_battle_pour_le_personnel(b_app, b_client, compte):
    _prepare(b_app)
    _connexion(b_client, compte)
    page = b_client.get("/admin/").get_data(as_text=True)
    assert 'href="/battle"' not in page
    assert '>Battle</a>' not in page
    # la validation reste accessible depuis la section de gestion
    assert "/admin/battles" in page


def test_le_menu_battle_reste_pour_un_eleve(b_app, b_client):
    _prepare(b_app)
    _connexion(b_client, "eleve")
    page = b_client.get("/espace").get_data(as_text=True)
    assert 'href="/battle"' in page
