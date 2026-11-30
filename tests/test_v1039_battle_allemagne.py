# -*- coding: utf-8 -*-
"""Build 1.039.0 — le Battle se divise en deux arènes.

* **Battle Étudiants** : le Battle historique, sur les matières du programme.
  Rien ne change pour lui (les anciens tests restent la référence).
* **Battle Allemagne** : une arène alimentée par le parcours « Aller en
  Allemagne » (app/deutsch.py). Les questions sont choisies côté serveur,
  les scores restent calculés côté serveur, et une salle ne peut jamais
  changer d'arène.

Lancement :  pytest -q tests/test_v1039_battle_allemagne.py
"""
from __future__ import annotations

import re

import pytest
from sqlalchemy import text

from app import battle_allemagne as banque
from app import create_app
from app.extensions import db
from app.models import (
    BattleMember, BattleRoom, Exercise, Module, Option, Question,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE, User,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def a_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def a_client(a_app):
    return a_app.test_client()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _user(app, username, role=ROLE_USER, password="MotDePasse2026!"):
    with app.app_context():
        user = User(username=username, full_name=username.title(), role=role,
                    status=STATUS_ACTIVE, must_change_password=False)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user.id


def _banque_etudiants(app, n=6, slug="reseaux"):
    """Une matière avec assez de questions pour l'arène historique.

    La bataille étudiante s'appuie sur les matières du programme : on rattache
    donc le module à la matière « tic », créée par l'application.
    """
    with app.app_context():
        from app.models import Subject

        matiere = Subject.query.filter_by(slug="tic").one()
        module = Module(title="Réseaux", slug=slug, summary="", status="published",
                        order_index=1, subject_id=matiere.id)
        db.session.add(module)
        db.session.flush()
        exercise = Exercise(module_id=module.id, title="Banque battle", kind="quiz",
                            term="1", published=True)
        db.session.add(exercise)
        db.session.flush()
        for i in range(n):
            question = Question(exercise_id=exercise.id, text=f"Question réseau {i} ?",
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


def _post(client, url, payload):
    return client.post(url, json=payload, headers={"X-CSRF-Token": _jeton(client)})


def _creer_allemagne(client, niveau="", mode="solo", name=""):
    return _post(client, "/api/battle/create",
                 {"mode": mode, "name": name, "universe": "allemagne", "niveau": niveau})


def _room(app, code):
    with app.app_context():
        return BattleRoom.query.filter_by(code=code).one()


def _valider(app, code, statut="lobby"):
    """L'administration accepte : on reproduit son geste sans passer par l'écran."""
    with app.app_context():
        room = BattleRoom.query.filter_by(code=code).one()
        room.status = statut
        db.session.commit()


# ---------------------------------------------------------------------------
# 1. La banque Allemagne
# ---------------------------------------------------------------------------
def test_la_banque_vient_des_exercices_d_allemand():
    from app import deutsch

    qcm = sum(1 for lecon in deutsch.lecons_ordonnees()
              for exercice in lecon["exercices"] if exercice.get("type") == "qcm")
    assert len(banque.QUESTIONS) >= 5
    assert len(banque.QUESTIONS) <= qcm          # aucun exercice inventé
    assert banque.compter() == len(banque.QUESTIONS)


def test_chaque_question_est_jouable():
    for question in banque.QUESTIONS:
        assert question["text"].strip()
        assert len(question["options"]) >= 2
        assert 0 <= question["correct"] < len(question["options"])
        assert len(set(question["options"])) == len(question["options"])
        assert question["niveau"] in {n["cle"] for n in banque.NIVEAUX}


def test_aucun_doublon_de_question():
    textes = [" ".join(q["text"].split()).lower() for q in banque.QUESTIONS]
    assert len(textes) == len(set(textes))
    jetons = [q["token"] for q in banque.QUESTIONS]
    assert len(jetons) == len(set(jetons))


def test_chaque_jeton_retrouve_sa_question():
    for question in banque.QUESTIONS:
        assert banque.par_token(question["token"]) is question
    assert banque.par_token("zz:0") is None
    assert banque.par_token("") is None


def test_chaque_niveau_propose_est_jouable():
    niveaux = banque.niveaux_disponibles()
    assert len(niveaux) == len(banque.NIVEAUX)
    for niveau in niveaux:
        assert niveau["questions"] == banque.compter(niveau["cle"])
        assert niveau["jouable"] is (niveau["questions"] >= 5)


def test_le_tirage_respecte_le_niveau_et_la_quantite():
    for cle in ("A1", "A2", "B1", "AUP", ""):
        tirees = banque.question(5, cle)
        assert len(tirees) == 5
        assert len({q["token"] for q in tirees}) == 5
        if cle:
            assert all(q["niveau"] == cle for q in tirees)
    assert len(banque.question(5, "")) == 5


# ---------------------------------------------------------------------------
# 2. Les deux arènes dans l'interface
# ---------------------------------------------------------------------------
def test_l_accueil_propose_les_deux_arenes(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    page = a_client.get("/battle").get_data(as_text=True)
    assert "Battle Étudiants" in page
    assert "Battle Allemagne" in page
    assert "/battle/allemagne" in page
    assert 'id="battle-subject"' in page          # l'arène historique est intacte


def test_l_arene_allemagne_affiche_ses_niveaux(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    page = a_client.get("/battle/allemagne").get_data(as_text=True)
    assert 'id="battle-niveau"' in page
    assert 'data-universe="allemagne"' in page
    for niveau in banque.NIVEAUX:
        assert f'value="{niveau["cle"]}"' in page
    # le sélecteur de matière du Battle Étudiants n'a rien à faire ici
    assert 'id="battle-subject"' not in page


def test_chaque_bouton_de_l_arene_est_branche(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    page = a_client.get("/battle/allemagne").get_data(as_text=True)
    debut = page.find('id="battle-launcher"')
    fin = page.find('id="join-code"')
    zone = page[debut - 200: fin + 2000] if debut != -1 and fin > debut else page
    boutons = re.findall(r"<button\b[^>]*>", zone)
    assert boutons, "la page doit proposer des actions réelles"
    for bouton in boutons:
        assert ('data-battle-create' in bouton or 'data-battle-join' in bouton
                or 'type="submit"' in bouton), bouton
    # et le script écoute bien l'arène
    js = (a_app.root_path + "/static/js/battle.js")
    with open(js, encoding="utf-8") as fichier:
        source = fichier.read()
    # le script lit l'arène du lanceur et l'envoie au serveur
    assert 'launcher.dataset.universe' in source
    assert '"allemagne"' in source and "demande.niveau" in source


def test_le_personnel_est_renvoye_vers_la_validation(a_app, a_client):
    _user(a_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(a_client, "chef")
    reponse = a_client.get("/battle/allemagne", follow_redirects=False)
    assert reponse.status_code == 302
    assert "/admin/battles" in reponse.headers["Location"]
    # et il ne peut pas créer de battle d'allemand
    assert _creer_allemagne(a_client).status_code == 403


# ---------------------------------------------------------------------------
# 3. Création d'une battle d'allemand
# ---------------------------------------------------------------------------
def test_creation_allemagne_persistee(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    reponse = _creer_allemagne(a_client, niveau="A1")
    assert reponse.status_code == 201, reponse.get_data(as_text=True)
    donnees = reponse.get_json()
    assert donnees["ok"] is True and donnees["pending"] is True
    assert donnees["universe"] == "allemagne"

    room = _room(a_app, donnees["code"])
    assert room.universe == "allemagne"
    assert room.status == "pending"            # validation admin obligatoire
    assert room.subject_id is None
    assert room.question_count == 5
    jetons = room.tokens()
    assert len(jetons) == 5
    for jeton in jetons:
        assert banque.par_token(jeton) is not None, jeton
    assert room.qids() == []                   # aucun identifiant de base inventé


def test_creation_allemagne_sans_niveau_prend_tout_le_parcours(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client).get_json()["code"]
    niveaux = {banque.par_token(jeton)["niveau"]
               for jeton in _room(a_app, code).tokens()}
    assert niveaux  # au moins un niveau réel
    assert all(n in {n["cle"] for n in banque.NIVEAUX} for n in niveaux)


def test_creation_allemagne_niveau_inconnu_refusee(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    reponse = _creer_allemagne(a_client, niveau="C2")
    assert reponse.status_code == 400
    assert "inconnu" in reponse.get_json()["error"]


def test_creation_allemagne_refusee_si_banque_trop_courte(a_app, a_client, monkeypatch):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    monkeypatch.setattr(banque, "par_niveau", lambda niveau="": banque.QUESTIONS[:2])
    monkeypatch.setattr(banque, "question", lambda n=5, niveau="", rng=None: [])
    reponse = _creer_allemagne(a_client, niveau="B1")
    assert reponse.status_code == 400
    assert "Pas encore assez de questions" in reponse.get_json()["error"]


def test_creation_groupe_allemagne_garde_le_nom(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    donnees = _creer_allemagne(a_client, mode="group", name="Die Klasse").get_json()
    room = _room(a_app, donnees["code"])
    assert room.mode == "group" and room.name == "Die Klasse"
    assert room.universe == "allemagne"


def test_une_seule_battle_active_par_arene(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    allemande = _creer_allemagne(a_client).get_json()["code"]
    # deuxième demande d'allemand : on renvoie la salle existante
    encore = _creer_allemagne(a_client).get_json()
    assert encore.get("existing") is True and encore["code"] == allemande

    # l'arène Étudiants reste indépendante
    _banque_etudiants(a_app)
    etudiante = _post(a_client, "/api/battle/create",
                      {"mode": "solo", "subject": "tic"})
    assert etudiante.status_code == 201
    assert etudiante.get_json()["code"] != allemande


def test_les_deux_arenes_ne_se_melangent_pas(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    _banque_etudiants(a_app)
    allemande = _creer_allemagne(a_client).get_json()["code"]
    etudiante = _post(a_client, "/api/battle/create",
                      {"mode": "solo", "subject": "tic"}).get_json()["code"]

    page_etudiants = a_client.get("/battle").get_data(as_text=True)
    assert etudiante in page_etudiants
    assert allemande not in page_etudiants

    page_allemagne = a_client.get("/battle/allemagne").get_data(as_text=True)
    assert allemande in page_allemagne
    assert etudiante not in page_allemagne


# ---------------------------------------------------------------------------
# 4. Le Battle étudiant n'a pas bougé
# ---------------------------------------------------------------------------
def test_le_battle_historique_reste_sur_les_matieres(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    _banque_etudiants(a_app)
    reponse = _post(a_client, "/api/battle/create", {"mode": "solo", "subject": "tic"})
    assert reponse.status_code == 201
    room = _room(a_app, reponse.get_json()["code"])
    assert room.universe == "etudiants"        # valeur par défaut, jamais allemande
    assert room.subject_id is not None
    assert len(room.qids()) == 5
    assert all(banque.par_token(jeton) is None for jeton in room.tokens())


def test_migration_place_les_anciennes_salles_cote_etudiants(tmp_path):
    """Une salle créée avant la séparation doit rester dans l'arène historique.

    On fabrique une base « d'avant 1.039.0 » : la table `battle_rooms` existe
    sans la colonne `universe` et contient une battle historique.
    `ensure_schema()` doit recréer la colonne **et** remplir les anciennes
    lignes par « etudiants », sans toucher aux scores ni aux codes.
    """
    import sqlite3

    from flask import Flask

    from app import schema as schema_module

    chemin = tmp_path / "ancienne.db"
    con = sqlite3.connect(chemin)
    con.executescript(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY, username VARCHAR(80), full_name VARCHAR(120),
            role VARCHAR(20), status VARCHAR(20), prefs TEXT, professor_subject_id INTEGER
        );
        CREATE TABLE battle_rooms (
            id INTEGER PRIMARY KEY, name VARCHAR(120), mode VARCHAR(20),
            code VARCHAR(10), owner_id INTEGER, subject_id INTEGER,
            status VARCHAR(20), current_index INTEGER, question_count INTEGER,
            question_ids TEXT, question_started_at DATETIME,
            created_at DATETIME, finished_at DATETIME
        );
        INSERT INTO battle_rooms (id, name, mode, code, owner_id, status,
            current_index, question_count, question_ids, created_at)
        VALUES (1, 'Ancienne battle', 'solo', 'OLD123', 1, 'finished',
            5, 5, '1,2,3,4,5', '2026-01-01');
        """
    )
    con.commit()
    con.close()

    application = Flask(__name__)
    application.config.update(SQLALCHEMY_DATABASE_URI="sqlite:///" + str(chemin),
                              SQLALCHEMY_TRACK_MODIFICATIONS=False)
    db.init_app(application)
    with application.app_context():
        import app.models  # noqa: F401  (enregistre les tables)
        applied = schema_module.ensure_schema()
        assert "battle_rooms.universe" in applied, applied
        lignes = db.session.execute(text(
            "SELECT code, universe, question_count FROM battle_rooms")).all()
        db.session.remove()
    assert lignes == [("OLD123", "etudiants", 5)]


# ---------------------------------------------------------------------------
# 5. Une partie d'allemand, de bout en bout, côté serveur
# ---------------------------------------------------------------------------
def test_partie_allemande_complete(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client, niveau="A1").get_json()["code"]
    _valider(a_app, code)

    demarrage = _post(a_client, "/api/battle/start", {"code": code})
    assert demarrage.status_code == 200

    etat = a_client.get(f"/api/battle/state?code={code}").get_json()
    assert etat["room"]["universe"] == "allemagne"
    assert etat["count"] == 5 and etat["index"] == 0
    question = etat["question"]
    attendu = banque.par_token(_room(a_app, code).tokens()[0])
    assert question["text"] == attendu["text"]
    assert [option["text"] for option in question["options"]] == attendu["options"]
    # la bonne réponse n'est jamais envoyée avant la réponse du joueur
    assert "correct" not in question

    score = 0
    for numero in range(5):
        etat = a_client.get(f"/api/battle/state?code={code}").get_json()
        if etat["room"]["status"] == "finished":
            break
        attendu = banque.par_token(_room(a_app, code).tokens()[etat["index"]])
        bonne = etat["question"]["options"][attendu["correct"]]
        reponse = _post(a_client, "/api/battle/answer",
                        {"code": code, "option_id": bonne["id"]})
        assert reponse.status_code == 200, reponse.get_data(as_text=True)
        assert reponse.get_json()["correct"] is True
        score += 1
        # une deuxième réponse avec le même identifiant est refusée : les
        # identifiants d'options sont propres à chaque question
        encore = _post(a_client, "/api/battle/answer",
                       {"code": code, "option_id": bonne["id"]})
        assert encore.status_code == 400

    final = a_client.get(f"/api/battle/state?code={code}").get_json()
    assert final["room"]["status"] == "finished"
    assert final["members"][0]["score"] == score == 5
    assert len(final["corrections"]) == 5
    for correction in final["corrections"]:
        assert correction["text"].strip()
        assert correction["correct"].strip()      # la bonne réponse arrive à la fin


def test_mauvaise_reponse_allemande_ne_rapporte_rien(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client, niveau="A2").get_json()["code"]
    _valider(a_app, code)
    _post(a_client, "/api/battle/start", {"code": code})

    etat = a_client.get(f"/api/battle/state?code={code}").get_json()
    attendu = banque.par_token(_room(a_app, code).tokens()[0])
    mauvaise = next(option for index, option in enumerate(etat["question"]["options"])
                    if index != attendu["correct"])
    reponse = _post(a_client, "/api/battle/answer", {"code": code, "option_id": mauvaise["id"]})
    assert reponse.status_code == 200
    assert reponse.get_json()["correct"] is False
    assert reponse.get_json()["score"] == 0


def test_reponse_invalide_refusee(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client).get_json()["code"]
    _valider(a_app, code)
    _post(a_client, "/api/battle/start", {"code": code})
    for option in (9999, 0, "abc", None):
        reponse = _post(a_client, "/api/battle/answer", {"code": code, "option_id": option})
        assert reponse.status_code == 400, option
    with a_app.app_context():
        room = BattleRoom.query.filter_by(code=code).one()
        membre = BattleMember.query.filter_by(room_id=room.id).one()
        assert (membre.score or 0) == 0


def test_la_salle_affiche_son_arene(a_app, a_client):
    _user(a_app, "eleve")
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client).get_json()["code"]
    page = a_client.get(f"/battle/{code}").get_data(as_text=True)
    assert "Battle Allemagne" in page
    assert "Toutes les battles d’allemand" in page
    assert "parcours Aller en Allemagne" in page

    _banque_etudiants(a_app)
    code_etudiant = _post(a_client, "/api/battle/create",
                          {"mode": "solo", "subject": "tic"}).get_json()["code"]
    page = a_client.get(f"/battle/{code_etudiant}").get_data(as_text=True)
    assert "Battle Étudiants" in page
    assert "parcours Aller en Allemagne" not in page


# ---------------------------------------------------------------------------
# 6. L'administration garde la main
# ---------------------------------------------------------------------------
def test_l_administration_voit_l_arene(a_app, a_client):
    _user(a_app, "eleve")
    _user(a_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(a_client, "eleve")
    _creer_allemagne(a_client)
    a_client.post("/auth/deconnexion", headers={"X-CSRF-Token": _jeton(a_client)})
    _connexion(a_client, "chef")
    page = a_client.get("/admin/battles").get_data(as_text=True)
    assert "🇩🇪 Allemagne" in page
    assert "Questions tirées du parcours d'allemand" in page


def test_les_questions_allemandes_ne_se_modifient_pas(a_app, a_client):
    _user(a_app, "eleve")
    mdp = "MotDePasse2026!"
    _user(a_app, "prof", role=ROLE_ADMIN, password=mdp)
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client).get_json()["code"]
    with a_app.app_context():
        identifiant = BattleRoom.query.filter_by(code=code).one().id

    client_admin = a_app.test_client()
    _connexion(client_admin, "prof")
    reponse = client_admin.get(f"/admin/battles/{identifiant}/questions", follow_redirects=False)
    assert reponse.status_code == 302
    assert "/admin/battles" in reponse.headers["Location"]
    with a_app.app_context():
        room = db.session.get(BattleRoom, identifiant)
        assert all(banque.par_token(jeton) for jeton in room.tokens())


def test_l_administrateur_accepte_et_la_partie_demarre(a_app, a_client):
    _user(a_app, "eleve")
    _user(a_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(a_client, "eleve")
    code = _creer_allemagne(a_client).get_json()["code"]

    admin_client = a_app.test_client()
    _connexion(admin_client, "chef")
    jeton = _jeton(admin_client)
    with a_app.app_context():
        identifiant = BattleRoom.query.filter_by(code=code).one().id
    accepte = admin_client.post(f"/admin/battles/{identifiant}/accepter",
                                data={"csrf_token": jeton}, follow_redirects=False)
    assert accepte.status_code in (302, 303)
    assert _room(a_app, code).status == "lobby"

    assert _post(a_client, "/api/battle/start", {"code": code}).status_code == 200
    assert _room(a_app, code).status == "running"
