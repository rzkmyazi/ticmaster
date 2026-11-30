# -*- coding: utf-8 -*-
"""V2.5 — Toutes les matières dans les exercices, les battles, les examens,
la progression et les résultats.

Ce fichier vérifie les quatre demandes du fondateur :

1. les exercices sont filtrables par onglets de matière ;
2. l'espace étudiant parle de « Modules d'étude » et non plus de « Modules TIC » ;
3. la battle laisse l'élève choisir sa matière, et refuse une matière sans questions ;
4. examens, progression et résultats présentent un bilan par matière.

Les tests créent eux-mêmes leur contenu : ils ne dépendent pas du programme
automatique (`python seed.py seed-subjects`).
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (BattleRoom, Exercise, Lesson, Module, Option, Question, Subject,
                        User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER)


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


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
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
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(client, username, password="MotDePasse2026!"):
    return client.post("/auth/connexion",
                       data={"csrf_token": _csrf(client), "identifier": username,
                             "password": password})


def _token(client, path="/espace"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _matiere(app, slug):
    with app.app_context():
        return Subject.query.filter_by(slug=slug).first().id


def _cours_avec_questions(app, slug, titre, nb_questions=6, kind="exercise"):
    """Crée un module dans la matière `slug` avec un exercice de N questions."""
    with app.app_context():
        matiere = Subject.query.filter_by(slug=slug).first()
        module = Module(title=titre, slug=titre.lower().replace(" ", "-"),
                        status="published", subject_id=matiere.id if matiere else None,
                        order_index=1)
        db.session.add(module)
        db.session.flush()
        db.session.add(Lesson(module_id=module.id, title="Leçon — " + titre,
                              content="## Contenu\n\nLeçon de démonstration V2.5.",
                              order_index=1, published=True))
        exercice = Exercise(module_id=module.id, title="Exercice — " + titre,
                            description="Questions de test", kind=kind,
                            duration_minutes=15, pass_score=50, published=True,
                            term="T1" if kind == "exam" else "")
        db.session.add(exercice)
        db.session.flush()
        for position in range(1, nb_questions + 1):
            question = Question(exercise_id=exercice.id, order_index=position,
                                text=f"Question {position} sur {titre} ?",
                                explanation="Explication de test.")
            db.session.add(question)
            db.session.flush()
            for rang in range(1, 5):
                db.session.add(Option(question_id=question.id, order_index=rang,
                                      text=f"Réponse {rang}", is_correct=(rang == 1)))
        db.session.commit()
        return module.id, exercice.id


# --------------------------------------------------------------------------- #
# 1. Onglets de matières dans les exercices
# --------------------------------------------------------------------------- #
def test_onglets_matieres_dans_les_exercices(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _cours_avec_questions(v_app, "histoire-geographie", "Module Histoire V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")

    page = v_client.get("/exercices").get_data(as_text=True)
    assert "subject-tabs" in page
    for nom in ("TIC", "Histoire-Géographie", "EPS", "Anglais", "Philosophie"):
        assert nom in page, nom
    assert "?matiere=histoire-geographie" in page


def test_exercice_non_tic_visible_dans_son_onglet(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _cours_avec_questions(v_app, "histoire-geographie", "Module Histoire V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")

    tic = v_client.get("/exercices?matiere=tic").get_data(as_text=True)
    assert "Exercice — Module TIC V25" in tic
    assert "Exercice — Module Histoire V25" not in tic

    hist = v_client.get("/exercices?matiere=histoire-geographie").get_data(as_text=True)
    assert "Exercice — Module Histoire V25" in hist
    assert "Exercice — Module TIC V25" not in hist


def test_matiere_inconnue_retombe_sur_tout(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    page = v_client.get("/exercices?matiere=inexistante")
    assert page.status_code == 200
    assert "Exercice — Module TIC V25" in page.get_data(as_text=True)


# --------------------------------------------------------------------------- #
# 2. « Modules d'étude » remplace « Modules TIC »
# --------------------------------------------------------------------------- #
def test_libelle_modules_d_etude(v_app, v_client):
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    page = v_client.get("/espace").get_data(as_text=True)
    assert "Modules d'étude" in page
    assert "Modules TIC" not in page


def test_libelle_modules_d_etude_dans_le_menu_admin(v_app, v_client):
    """Le menu du professeur parle de « Modules d'étude », plus de « Modules TIC »."""
    _user(v_app, "prof25", role=ROLE_ADMIN)
    _connexion(v_client, "prof25")
    page = v_client.get("/admin/modules").get_data(as_text=True)
    assert "Modules d'étude" in page
    assert "Modules TIC" not in page


# --------------------------------------------------------------------------- #
# 3. Battle : l'élève choisit la matière
# --------------------------------------------------------------------------- #
def test_battle_page_propose_les_matieres(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _cours_avec_questions(v_app, "eps", "Module EPS V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")

    page = v_client.get("/battle").get_data(as_text=True)
    assert 'id="battle-subject"' in page
    assert 'value="tic"' in page and 'value="eps"' in page


def test_battle_refusee_sans_assez_de_questions(v_app, v_client):
    """EPS n'a que 2 questions : la battle doit être refusée côté serveur."""
    _cours_avec_questions(v_app, "eps", "Module EPS V25", nb_questions=2)
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    token = _token(v_client)

    reponse = v_client.post("/api/battle/create",
                            json={"mode": "solo", "name": "Ma battle", "subject": "eps"},
                            headers={"X-CSRF-Token": token})
    assert reponse.status_code == 400
    message = reponse.get_json().get("error", "")
    assert "EPS" in message or "questions" in message
    with v_app.app_context():
        assert BattleRoom.query.count() == 0


def test_battle_par_matiere_enregistre_la_matiere(v_app, v_client):
    _cours_avec_questions(v_app, "histoire-geographie", "Module Histoire V25", nb_questions=8)
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    token = _token(v_client)

    reponse = v_client.post("/api/battle/create",
                            json={"mode": "solo", "name": "Battle Histoire",
                                  "subject": "histoire-geographie"},
                            headers={"X-CSRF-Token": token})
    assert reponse.status_code == 201, reponse.get_data(as_text=True)
    with v_app.app_context():
        room = BattleRoom.query.order_by(BattleRoom.id.desc()).first()
        assert room is not None
        assert room.subject is not None
        assert room.subject.slug == "histoire-geographie"
        # 5 questions de la matière, toutes prises dans son programme
        assert len(room.qids()) == 5
        hist = Subject.query.filter_by(slug="histoire-geographie").first()
        modules = Module.query.filter_by(subject_id=hist.id).all()
        autorisees = {
            q.id for q in Question.query.filter(
                Question.exercise_id.in_([e.id for m in modules for e in m.exercises])).all()
        }
        assert set(room.qids()) <= autorisees


def test_battle_matiere_inconnue_refusee(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    token = _token(v_client)

    reponse = v_client.post("/api/battle/create",
                            json={"mode": "solo", "name": "Battle", "subject": "martien"},
                            headers={"X-CSRF-Token": token})
    assert reponse.status_code == 400
    assert "Matière inconnue" in reponse.get_json().get("error", "")


def test_battle_matiere_masquee_refusee(v_app, v_client):
    _cours_avec_questions(v_app, "eps", "Module EPS V25", nb_questions=8)
    with v_app.app_context():
        Subject.query.filter_by(slug="eps").first().is_active = False
        db.session.commit()
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")
    token = _token(v_client)

    reponse = v_client.post("/api/battle/create",
                            json={"mode": "solo", "name": "Battle", "subject": "eps"},
                            headers={"X-CSRF-Token": token})
    assert reponse.status_code == 400
    assert "Matière inconnue" in reponse.get_json().get("error", "")


def test_administrateur_ne_cree_pas_de_battle(v_app, v_client):
    """Les droits existants ne changent pas : un professeur est redirigé."""
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _user(v_app, "prof25", role=ROLE_ADMIN)
    _connexion(v_client, "prof25")
    token = _token(v_client, "/admin/")
    reponse = v_client.post("/api/battle/create",
                            json={"mode": "solo", "name": "Battle", "subject": "tic"},
                            headers={"X-CSRF-Token": token})
    assert reponse.status_code in (302, 403)
    with v_app.app_context():
        assert BattleRoom.query.count() == 0


# --------------------------------------------------------------------------- #
# 4. Examens, progression et résultats par matière
# --------------------------------------------------------------------------- #
def test_examens_filtrables_par_matiere(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25", kind="exam")
    _cours_avec_questions(v_app, "anglais", "Module Anglais V25", kind="exam")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")

    page = v_client.get("/examens").get_data(as_text=True)
    assert "?matiere=anglais" in page
    anglais = v_client.get("/examens?matiere=anglais").get_data(as_text=True)
    assert "Exercice — Module Anglais V25" in anglais
    assert "Exercice — Module TIC V25" not in anglais


def test_progression_par_matiere(v_app, v_client):
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _cours_avec_questions(v_app, "philosophie", "Module Philo V25")
    _user(v_app, "eleve25")
    _connexion(v_client, "eleve25")

    page = v_client.get("/ma-progression").get_data(as_text=True)
    assert "Avancement par matière" in page
    assert "Philosophie" in page and "TIC" in page
    assert "subject-progress" in page


def test_resultats_par_matiere(v_app, v_client):
    from app.models import Attempt, utcnow

    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _, exercice_eps = _cours_avec_questions(v_app, "eps", "Module EPS V25")
    user_id = _user(v_app, "eleve25")
    with v_app.app_context():
        db.session.add(Attempt(user_id=user_id, exercise_id=exercice_eps, score=4,
                               max_score=6, status="submitted", submitted_at=utcnow()))
        db.session.commit()
    _connexion(v_client, "eleve25")

    page = v_client.get("/resultats").get_data(as_text=True)
    assert "Résultats par matière" in page
    assert "EPS" in page


# --------------------------------------------------------------------------- #
# 5. Programme automatique des matières (seed.py seed-subjects)
# --------------------------------------------------------------------------- #
def test_programme_des_matieres_installe_et_idempotent(v_app):
    from app.seed_subjects_content import PROGRAMME, ensure_subject_content

    with v_app.app_context():
        crees = ensure_subject_content()
        assert set(crees) == set(PROGRAMME)
        # deuxième appel : plus rien à créer
        assert ensure_subject_content() == []

        for slug in PROGRAMME:
            matiere = Subject.query.filter_by(slug=slug).first()
            modules = Module.query.filter_by(subject_id=matiere.id).all()
            assert len(modules) == 1, slug
            exercices = Exercise.query.filter_by(module_id=modules[0].id).all()
            assert len(exercices) == 2, slug          # exercice + examen
            questions = Question.query.filter(
                Question.exercise_id.in_([e.id for e in exercices])).count()
            assert questions >= 12, slug
            # au moins 5 questions => la battle est jouable dans cette matière
            assert questions >= 5


def test_programme_ne_touche_pas_une_matiere_deja_remplie(v_app):
    from app.seed_subjects_content import ensure_subject_content

    _cours_avec_questions(v_app, "eps", "Cours EPS du fondateur")
    with v_app.app_context():
        crees = ensure_subject_content()
        assert "eps" not in crees
        eps = Subject.query.filter_by(slug="eps").first()
        assert Module.query.filter_by(subject_id=eps.id).count() == 1


def test_programme_installe_une_seule_fois_au_demarrage(v_app):
    """Le marqueur en base évite de recréer le programme à chaque démarrage."""
    from app.models import Setting
    from app.subjects_seed import ensure_subject_content_once

    with v_app.app_context():
        assert ensure_subject_content_once()            # première fois : création
        assert Setting.get("subject_content_version") == "2.5"
        assert ensure_subject_content_once() == []      # ensuite : plus rien


# --------------------------------------------------------------------------- #
# 6. « … et autres que la super administratrice peut ajouter »
# --------------------------------------------------------------------------- #
def test_matiere_ajoutee_par_le_fondateur_obtient_son_onglet_partout(v_app, v_client):
    """Une matière créée par le SUPER ADMIN apparaît seule dans les onglets.

    Aucune liste n'est codée en dur : exercices, examens et battle lisent la
    table `subjects`. Ce test le prouve de bout en bout, par HTTP.
    """
    from app.models import Attempt, Question

    _user(v_app, "chef25", role=ROLE_SUPER_ADMIN)
    _user(v_app, "prof25", role=ROLE_ADMIN)
    _user(v_app, "eleve25")
    _cours_avec_questions(v_app, "tic", "Module TIC V25")
    _connexion(v_client, "chef25")
    token = _token(v_client, "/admin/cours/ajouter")

    # --- le fondateur crée la matière puis le cours -------------------------
    v_client.post("/admin/cours/ajouter",
                  data={"csrf_token": token, "action": "matiere",
                        "name": "Physique-Chimie", "description": "Sciences physiques"})
    with v_app.app_context():
        matiere = Subject.query.filter_by(slug="physique-chimie").first()
        assert matiere is not None, "la matière n'a pas été créée"
        matiere_id = matiere.id

    v_client.post("/admin/cours/ajouter",
                  data={"csrf_token": token, "action": "module",
                        "title": "Chimie de base", "subject_id": matiere_id,
                        "summary": "Atomes et molécules", "published": "1"})
    with v_app.app_context():
        module = Module.query.filter_by(subject_id=matiere_id).first()
        assert module is not None
        db.session.add(Lesson(module_id=module.id, title="Atome", content="## L'atome",
                              order_index=1, published=True))
        exercice = Exercise(module_id=module.id, title="Quiz — Chimie de base",
                            kind="exercise", published=True, duration_minutes=10)
        examen = Exercise(module_id=module.id, title="Examen — Chimie de base",
                          kind="exam", term="T1", published=True, duration_minutes=20)
        db.session.add_all([exercice, examen])
        db.session.commit()

    # --- le professeur ne peut pas créer de matière -------------------------
    prof = v_app.test_client()
    _connexion(prof, "prof25")
    avant = None
    with v_app.app_context():
        avant = Subject.query.count()
    prof.post("/admin/cours/ajouter",
              data={"csrf_token": _token(prof, "/admin/"), "action": "matiere",
                    "name": "Matière interdite"})
    with v_app.app_context():
        assert Subject.query.count() == avant
        assert Subject.query.filter_by(slug="matiere-interdite").first() is None

    # --- l'élève voit l'onglet de la nouvelle matière -----------------------
    eleve = v_app.test_client()
    _connexion(eleve, "eleve25")
    ex_page = eleve.get("/exercices").get_data(as_text=True)
    assert "Physique-Chimie" in ex_page
    assert "?matiere=physique-chimie" in ex_page
    filtre = eleve.get("/exercices?matiere=physique-chimie").get_data(as_text=True)
    assert "Quiz — Chimie de base" in filtre
    assert "Module TIC V25" not in filtre

    exam_page = eleve.get("/examens").get_data(as_text=True)
    assert "?matiere=physique-chimie" in exam_page
    exam_filtre = eleve.get("/examens?matiere=physique-chimie").get_data(as_text=True)
    assert "Examen — Chimie de base" in exam_filtre

    # --- battle : matière proposée, puis jouable dès 5 questions -----------
    battle_page = eleve.get("/battle").get_data(as_text=True)
    assert 'value="physique-chimie"' in battle_page
    assert "pas encore de questions" in battle_page     # 0 question pour l'instant
    token_eleve = _token(eleve, "/battle")
    refus = eleve.post("/api/battle/create",
                       json={"mode": "solo", "name": "Battle", "subject": "physique-chimie"},
                       headers={"X-CSRF-Token": token_eleve})
    assert refus.status_code == 400
    assert "Physique-Chimie" in refus.get_json().get("error", "")

    with v_app.app_context():
        exercice = Exercise.query.filter_by(title="Quiz — Chimie de base").first()
        for position in range(1, 7):
            question = Question(exercise_id=exercice.id, order_index=position,
                                text=f"Question {position} de chimie ?")
            db.session.add(question)
            db.session.flush()
            for rang in range(1, 3):
                db.session.add(Option(question_id=question.id, order_index=rang,
                                      text=f"Réponse {rang}", is_correct=(rang == 1)))
        db.session.commit()

    battle_page = eleve.get("/battle").get_data(as_text=True)
    assert "Physique-Chimie — pas encore de questions" not in battle_page
    ok = eleve.post("/api/battle/create",
                    json={"mode": "solo", "name": "Battle", "subject": "physique-chimie"},
                    headers={"X-CSRF-Token": token_eleve})
    assert ok.status_code == 201, ok.get_data(as_text=True)
    with v_app.app_context():
        room = BattleRoom.query.order_by(BattleRoom.id.desc()).first()
        assert room.subject.slug == "physique-chimie"
        assert len(room.qids()) == 5
