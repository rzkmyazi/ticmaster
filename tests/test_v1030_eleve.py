# -*- coding: utf-8 -*-
"""Build 1.030.0 — améliorations de l'interface élève.

Trois constats mesurés (voir `docs/AMELIORATIONS-ELEVE-1.030.md`) :

1. **Aucune page n'avait de `<h1>`** : le titre était un `<span>`. Un lecteur
   d'écran n'avait donc aucune bannière de niveau 1 (WCAG 1.3.1 et 2.4.6).
2. **Cibles tactiles sous 24 px** (WCAG 2.2 AA) : boutons de messagerie, lien
   « Ouvrir le cours », nom de l'auteur dans les actualités.
3. **L'élève ne savait pas où il en était** : une évaluation commencée et
   quittée affichait « Commencer », comme si rien n'avait été fait.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Attempt, Exercise, Module, Question, Option, Subject, User,
    ROLE_USER, STATUS_ACTIVE, utcnow,
)


@pytest.fixture()
def app_eleve():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_URL_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _eleve(username="eleve.tic"):
    user = User(username=username, full_name=username.title(), role=ROLE_USER,
                status=STATUS_ACTIVE, must_change_password=False)
    user.set_password("MotDePasse2026!")
    db.session.add(user)
    db.session.commit()
    return user


def _connexion(client, identifiant="eleve.tic"):
    client.get("/auth/connexion")
    with client.session_transaction() as session:
        jeton = session.get("csrf_token")
    reponse = client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": identifiant, "password": "MotDePasse2026!",
    }, follow_redirects=False)
    if reponse.status_code == 302 and "/bienvenue" in reponse.headers.get("Location", ""):
        client.get("/bienvenue/continuer")
    return reponse


def _exercice_publie(titre="Quiz de test", slug="tableur-test"):
    matiere = Subject.query.filter_by(slug="tic").first()
    if matiere is None:
        matiere = Subject(name="TIC", slug="tic")
        db.session.add(matiere)
        db.session.commit()
    module = Module(title="Tableur", slug=slug, subject_id=matiere.id,
                    status="published")
    db.session.add(module)
    db.session.commit()
    exercice = Exercise(module_id=module.id, title=titre, kind="exercise",
                        description="Un exercice pour mesurer.", duration_minutes=10,
                        published=True)
    db.session.add(exercice)
    db.session.commit()
    question = Question(exercise_id=exercice.id, text="Combien de colonnes ?", points=1)
    db.session.add(question)
    db.session.commit()
    db.session.add_all([
        Option(question_id=question.id, text="26", is_correct=True),
        Option(question_id=question.id, text="12", is_correct=False),
    ])
    db.session.commit()
    return exercice


# ---------------------------------------------------------------------------
# 1. Un seul titre de niveau 1 par page
# ---------------------------------------------------------------------------
PAGES_ELEVE = ["/espace", "/cours", "/exercices", "/resultats", "/ma-progression",
               "/mon-bulletin", "/classement", "/devoirs", "/bibliotheque",
               "/emploi-du-temps", "/actualites", "/messages", "/parametres",
               "/mon-profil", "/historique", "/annonces", "/ressources"]


@pytest.mark.parametrize("url", PAGES_ELEVE)
def test_chaque_page_eleve_a_exactement_un_titre_h1(app_eleve, url):
    with app_eleve.app_context():
        _eleve()
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get(url).get_data(as_text=True)
    assert page.count("<h1") == 1, f"{url} doit avoir exactement un <h1>"


def test_le_titre_de_page_porte_le_nom_de_la_page(app_eleve):
    with app_eleve.app_context():
        _eleve()
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get("/parametres").get_data(as_text=True)
    titre = re.search(r'<h1 class="topbar-title">(.*?)</h1>', page, re.S)
    assert titre is not None
    assert "Paramètres" in re.sub(r"<[^>]+>", "", titre.group(1))


# ---------------------------------------------------------------------------
# 2. Cibles tactiles : la feuille de style ne descend plus sous 24 px
# ---------------------------------------------------------------------------
def test_les_boutons_de_messagerie_atteignent_24_px(app_eleve):
    from pathlib import Path

    css = (Path(app_eleve.root_path) / "static" / "css" / "app.css").read_text(encoding="utf-8")
    bloc = css.split(".msgx .bubble-forward {")[1][:220]
    assert "width: 24px" in bloc and "height: 24px" in bloc
    bloc2 = css.split(".msgx .reaction-add {")[1][:260]
    assert "min-width: 24px" in bloc2 and "min-height: 24px" in bloc2


def test_les_liens_courts_atteignent_24_px(app_eleve):
    from pathlib import Path

    dossier = Path(app_eleve.root_path) / "static" / "css"
    edt = (dossier / "app.css").read_text(encoding="utf-8")
    bloc = edt.split(".edt-lien {")[1][:300]
    assert "min-height: 24px" in bloc

    actu = (dossier / "actualites.css").read_text(encoding="utf-8")
    bloc = actu.split(".act-post-name {")[1][:400]
    assert "min-height: 24px" in bloc


# ---------------------------------------------------------------------------
# 3. « Où j'en suis » dans la liste des exercices
# ---------------------------------------------------------------------------
def test_un_exercice_jamais_fait_le_dit(app_eleve):
    with app_eleve.app_context():
        eleve = _eleve()
        _exercice_publie()
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get("/exercices").get_data(as_text=True)
    assert "Jamais fait" in page
    assert "Commencer" in page


def test_un_exercice_commence_propose_de_reprendre(app_eleve):
    with app_eleve.app_context():
        eleve = _eleve()
        exercice = _exercice_publie()
        tentative = Attempt(user_id=eleve.id, exercise_id=exercice.id, status="in_progress",
                            started_at=utcnow(), max_score=1)
        db.session.add(tentative)
        db.session.commit()
        id_tentative = tentative.id
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get("/exercices").get_data(as_text=True)

    assert "En cours" in page
    assert "Reprendre" in page
    assert f"/exercices/tentative/{id_tentative}" in page, \
        "le bouton doit mener à la tentative existante, pas en créer une autre"


def test_un_exercice_reussi_affiche_reussi_et_a_refaire_sinon(app_eleve):
    with app_eleve.app_context():
        eleve = _eleve()
        reussi = _exercice_publie("Réussi", slug="module-a")
        rate = _exercice_publie("Raté", slug="module-b")
        db.session.add_all([
            Attempt(user_id=eleve.id, exercise_id=reussi.id, status="submitted",
                    started_at=utcnow(), submitted_at=utcnow(), score=1, max_score=1),
            Attempt(user_id=eleve.id, exercise_id=rate.id, status="submitted",
                    started_at=utcnow(), submitted_at=utcnow(), score=0, max_score=1),
        ])
        db.session.commit()
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get("/exercices").get_data(as_text=True)

    assert "Réussi" in page
    assert "À refaire" in page


def test_un_exercice_commence_passe_avant_un_ancien_resultat(app_eleve):
    """Si l'élève a un résultat ET une tentative en cours, c'est le travail en
    cours qui compte : c'est ce qu'il doit finir."""
    with app_eleve.app_context():
        eleve = _eleve()
        exercice = _exercice_publie()
        db.session.add(Attempt(user_id=eleve.id, exercise_id=exercice.id, status="submitted",
                               started_at=utcnow(), submitted_at=utcnow(),
                               score=1, max_score=1))
        db.session.add(Attempt(user_id=eleve.id, exercise_id=exercice.id, status="in_progress",
                               started_at=utcnow(), max_score=1))
        db.session.commit()
    client = app_eleve.test_client()
    _connexion(client)
    page = client.get("/exercices").get_data(as_text=True)

    assert "En cours" in page
    assert "Reprendre" in page
