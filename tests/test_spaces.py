# -*- coding: utf-8 -*-
"""V2.3 — trois interfaces réellement distinctes.

Vérifie :
  * les menus propres à chaque rôle (aucune entrée d'un rôle chez l'autre) ;
  * les nouvelles pages : classement, ma progression, paramètres, gestion des
    administrateurs, gestion des cours, progression pédagogique ;
  * les permissions serveur de ces pages (403/302 selon le rôle) ;
  * l'enregistrement réel des préférences (thème, bannières).
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Attempt, Exercise, Lesson, LessonProgress, Module, Option, Question,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE, Subject, User, utcnow,
)


@pytest.fixture()
def v_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def v_client(v_app):
    return v_app.test_client()


@pytest.fixture(autouse=True)
def _limiteur():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _user(v_app, username, role=ROLE_USER, password="MotDePasse2026!", **extra):
    with v_app.app_context():
        user = User(username=username, full_name=username.title(), role=role,
                    status=STATUS_ACTIVE, must_change_password=False, **extra)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user.id


def _jeton(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _connexion(client, identifiant, mdp="MotDePasse2026!"):
    jeton = _jeton(client)
    return client.post("/auth/connexion",
                       data={"csrf_token": jeton, "identifier": identifiant,
                             "password": mdp}, follow_redirects=False)


def _programme(v_app):
    """Un module publié avec deux leçons et un exercice corrigé."""
    with v_app.app_context():
        module = Module(title="Introduction aux TIC", slug="introduction-aux-tic",
                        summary="Bases", status="published", order_index=1)
        db.session.add(module)
        db.session.flush()
        for i in (1, 2):
            db.session.add(Lesson(module_id=module.id, title=f"Leçon {i}",
                                  content="Contenu", published=True, order_index=i))
        exercice = Exercise(module_id=module.id, title="Quiz TIC", kind="exercise",
                            published=True)
        db.session.add(exercice)
        db.session.flush()
        question = Question(exercise_id=exercice.id, text="Question ?", points=1, order_index=1)
        db.session.add(question)
        db.session.flush()
        db.session.add_all([
            Option(question_id=question.id, text="Bonne", is_correct=True, order_index=1),
            Option(question_id=question.id, text="Mauvaise", is_correct=False, order_index=2),
        ])
        db.session.commit()
        return module.id, exercice.id


# ---------------------------------------------------------------------------
# 1. Trois menus réellement distincts
# ---------------------------------------------------------------------------
def test_menu_super_admin(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    page = v_client.get("/admin/").get_data(as_text=True)

    attendus = ["Tableau de bord", "Gestion des administrateurs", "Gestion des élèves",
                "Ajout des cours", "Gestion des cours", "Gestion des modules", "Exercices et évaluations",
                "Examens trimestriels", "Messages des utilisateurs",
                "Élèves en ligne", "Surveillance des activités",
                "Gestion des Battle", "Statistiques générales", "Journal d'audit",
                "Annonces", "Paramètres généraux", "À-propos"]
    for libelle in attendus:
        assert libelle in page, libelle

    interdits = ['href="/battle"', 'href="/classement"', "Ma progression",
                 "Mes cours", "Mes résultats", "Mes élèves"]
    # V3.3 build 03 : un seul « À-propos » dans le tiroir du super admin.
    assert page.count("À-propos") == 1
    for lien in interdits:
        assert lien not in page, lien


def test_menu_admin(v_app, v_client):
    _user(v_app, "prof", role=ROLE_ADMIN)
    _connexion(v_client, "prof")
    page = v_client.get("/admin/").get_data(as_text=True)

    for libelle in ("Espace professeur", "Mes élèves", "Mes cours", "Modules d'étude",
                    "Exercices", "Examens trimestriels", "Progression pédagogique",
                    "Résultats des élèves", "Messages", "Annonces",
                    "Gestion des Battle", "Statistiques de classe"):
        assert libelle in page, libelle

    for interdit in ("Gestion des administrateurs", "Journal d'audit",
                     "Paramètres généraux", "Sauvegardes", "Rôles &amp; permissions",
                     'href="/battle"', 'href="/classement"'):
        assert interdit not in page, interdit


def test_menu_eleve(v_app, v_client):
    _user(v_app, "eleve")
    _connexion(v_client, "eleve")
    page = v_client.get("/espace").get_data(as_text=True)

    for libelle in ("Accueil", "Mes cours", "Modules d'étude", "Exercices",
                    "Examens trimestriels", "Battle", "Classement", "Messages",
                    "Annonces", "Ma progression", "Mes résultats", "Mon profil",
                    "Paramètres"):
        assert libelle in page, libelle

    for interdit in ("Gestion des administrateurs", "Statistiques générales",
                     "Journal d'audit", "Messages des utilisateurs",
                     'href="/admin/'):
        assert interdit not in page, interdit


# ---------------------------------------------------------------------------
# 2. Nouvelles pages — accès et permissions serveur
# ---------------------------------------------------------------------------
def test_classement_eleve(v_app, v_client):
    _programme(v_app)
    eleve = _user(v_app, "eleve")
    _user(v_app, "camarade")
    with v_app.app_context():
        module = Module.query.first()
        lecon = module.published_lessons[0]
        db.session.add(LessonProgress(user_id=eleve, lesson_id=lecon.id))
        db.session.commit()

    _connexion(v_client, "eleve")
    page = v_client.get("/classement")
    html = page.get_data(as_text=True)
    assert page.status_code == 200
    assert "Classement" in html and "points" in html.lower()
    assert "Eleve" in html and "Camarade" in html


def test_classement_reserve_aux_eleves(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    r = v_client.get("/classement", follow_redirects=False)
    assert r.status_code == 302 and "/admin/statistiques" in r.headers["Location"]


def test_progression_eleve(v_app, v_client):
    module_id, exercice_id = _programme(v_app)
    eleve = _user(v_app, "eleve")
    with v_app.app_context():
        lecon = db.session.get(Module, module_id).published_lessons[0]
        db.session.add(LessonProgress(user_id=eleve, lesson_id=lecon.id))
        exercice = db.session.get(Exercise, exercice_id)
        db.session.add(Attempt(user_id=eleve, exercise_id=exercice.id, score=1, max_score=1,
                               status="submitted", submitted_at=utcnow()))
        db.session.commit()

    _connexion(v_client, "eleve")
    page = v_client.get("/ma-progression")
    html = page.get_data(as_text=True)
    assert page.status_code == 200
    assert "Progression globale" in html
    assert "Introduction aux TIC" in html
    assert "1/2 leçons" in html          # une leçon sur deux terminée


def test_parametres_enregistrent_les_preferences(v_app, v_client):
    _user(v_app, "eleve")
    _connexion(v_client, "eleve")
    page = v_client.get("/parametres")
    assert page.status_code == 200 and "Affichage et notifications" in page.get_data(as_text=True)

    jeton = _jeton(v_client)
    r = v_client.post("/parametres", data={"csrf_token": jeton, "section": "affichage",
                                           "theme": "light"},
                      follow_redirects=False)
    assert r.status_code == 302
    with v_app.app_context():
        eleve = User.query.filter_by(username="eleve").one()
        assert eleve.theme_pref == "light"
        assert eleve.banner_notifications is False    # case non cochée
        assert eleve.get_prefs()["banner"] is False

    # le thème est appliqué côté serveur sur les pages suivantes
    page = v_client.get("/espace").get_data(as_text=True)
    assert 'data-theme="light"' in page
    assert 'data-notif-banner="0"' in page


def test_gestion_des_administrateurs(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _user(v_app, "prof", role=ROLE_ADMIN)
    _connexion(v_client, "chef")

    page = v_client.get("/admin/administrateurs")
    html = page.get_data(as_text=True)
    assert page.status_code == 200
    assert "Gestion des administrateurs" in html and "Nouveau professeur" in html
    assert "Prof" in html

    jeton = _jeton(v_client)
    with v_app.app_context():
        matiere = Subject.query.first()
        matiere_id = matiere.id

    # V3.1 : sans matière, le compte n'est pas créé (le fondateur doit nommer le rôle)
    refus = v_client.post("/admin/administrateurs",
                          data={"csrf_token": jeton, "full_name": "Rakoto Miora",
                                "username": "miora.rakoto", "email": "",
                                "password": ""},
                          follow_redirects=False)
    assert refus.status_code == 200
    assert "Nommez la matière (rôle) de ce professeur" in refus.get_data(as_text=True)
    with v_app.app_context():
        assert User.query.filter_by(username="miora.rakoto").first() is None

    r = v_client.post("/admin/administrateurs",
                      data={"csrf_token": jeton, "full_name": "Rakoto Miora",
                            "username": "miora.rakoto", "email": "",
                            "password": "", "subject_id": str(matiere_id)},
                      follow_redirects=False)
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "Compte professeur créé" in html and "Mot de passe temporaire" in html
    with v_app.app_context():
        nouveau = User.query.filter_by(username="miora.rakoto").one()
        assert nouveau.role == ROLE_ADMIN and nouveau.must_change_password is True
        assert nouveau.professor_subject_id == matiere_id


def test_gestion_des_administrateurs_reservee(v_app, v_client):
    _user(v_app, "prof", role=ROLE_ADMIN)
    _connexion(v_client, "prof")
    r = v_client.get("/admin/administrateurs", follow_redirects=False)
    assert r.status_code in (302, 403)
    if r.status_code == 302:
        assert "/admin/administrateurs" not in r.headers.get("Location", "")


def test_un_admin_ne_peut_pas_toucher_au_fondateur(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    prof_role = ROLE_ADMIN
    _user(v_app, "prof", role=prof_role)
    with v_app.app_context():
        chef = User.query.filter_by(username="chef").one()
        chef_id = chef.id

    _connexion(v_client, "prof")
    jeton = _jeton(v_client)
    for url, data in ((f"/admin/utilisateurs/{chef_id}/statut", {"action": "suspend"}),
                      (f"/admin/utilisateurs/{chef_id}/supprimer", {"confirm": "chef"}),
                      (f"/admin/utilisateurs/{chef_id}/reinitialiser", {})):
        r = v_client.post(url, data={**data, "csrf_token": jeton}, follow_redirects=False)
        assert r.status_code in (302, 403), url
        assert r.status_code != 500
    with v_app.app_context():
        chef = db.session.get(User, chef_id)
        assert chef is not None and chef.status == STATUS_ACTIVE


def test_promotion_impossible_vers_super_admin(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    eleve = _user(v_app, "eleve")
    _connexion(v_client, "chef")
    jeton = _jeton(v_client)

    r = v_client.post(f"/admin/administrateurs/{eleve}/promouvoir",
                      data={"csrf_token": jeton, "role": "super_admin"})
    assert r.status_code == 400
    with v_app.app_context():
        assert db.session.get(User, eleve).role == ROLE_USER

    # V3.1 : promouvoir exige de nommer la matière ; sans elle, rien ne change
    r = v_client.post(f"/admin/administrateurs/{eleve}/promouvoir",
                      data={"csrf_token": jeton, "role": "admin"}, follow_redirects=False)
    assert r.status_code == 302
    with v_app.app_context():
        assert db.session.get(User, eleve).role == ROLE_USER

    with v_app.app_context():
        matiere_id = Subject.query.first().id
    r = v_client.post(f"/admin/administrateurs/{eleve}/promouvoir",
                      data={"csrf_token": jeton, "role": "admin",
                            "subject_id": str(matiere_id)}, follow_redirects=False)
    assert r.status_code == 302
    with v_app.app_context():
        promu = db.session.get(User, eleve)
        assert promu.role == ROLE_ADMIN and promu.professor_subject_id == matiere_id


def test_gestion_des_cours_et_progression(v_app, v_client):
    _programme(v_app)
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")

    cours = v_client.get("/admin/cours")
    assert cours.status_code == 200
    html = cours.get_data(as_text=True)
    assert "Gestion des cours" in html and "Introduction aux TIC" in html
    assert "Programme pédagogique" in html

    progression = v_client.get("/admin/progression")
    assert progression.status_code == 200
    html = progression.get_data(as_text=True)
    assert "Progression pédagogique" in html and "Avancement des élèves" in html


def test_progression_reservee_au_personnel(v_app, v_client):
    _user(v_app, "eleve")
    _connexion(v_client, "eleve")
    assert v_client.get("/admin/progression").status_code == 403
    assert v_client.get("/admin/cours").status_code == 403


def test_anonyme_renvoye_vers_la_connexion(v_client):
    for chemin in ("/classement", "/ma-progression", "/parametres",
                   "/admin/administrateurs", "/admin/cours", "/admin/progression"):
        r = v_client.get(chemin, follow_redirects=False)
        assert r.status_code == 302, chemin
        assert "/auth/connexion" in r.headers["Location"], chemin
