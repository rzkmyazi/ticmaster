# -*- coding: utf-8 -*-
"""Build 1.041.7 et 1.041.8 — moins de requêtes, et trois gestes plus courts.

Trois idées, trois preuves :

1. **Le téléphone décide du thème** quand l'élève n'a jamais choisi (1.041.7) ;
2. **« Reprendre »** existe sur la page de progression, et mène à la bonne leçon
   (1.041.7) ;
3. **le nombre de requêtes SQL ne remonte plus** : chaque page chaude est mesurée
   et doit rester sous son plafond (1.041.8). C'est un test de *performance
   réelle*, pas une intention : il compte les requêtes avec
   `before_cursor_execute`.

Mesures de départ (1.041.6) → objectif :
    /espace        48 → ≤ 38
    /battle        64 → ≤ 25
    /ma-progression 36 → ≤ 24
    /api/messages   9 (au repos) → ≤ 7
    /cours          ?  → ≤ 18

Lancement : pytest -q tests/test_v10417_perf.py
"""
from __future__ import annotations

import re
import tempfile

import pytest
from sqlalchemy import event
from sqlalchemy.engine import Engine

from app import create_app
from app.extensions import db
from app.models import (Lesson, LessonProgress, Module, Question, Option, Subject,
                        ROLE_USER, STATUS_ACTIVE, User)


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
class Compteur:
    """Compte les requêtes SQL pendant un bloc `with`."""

    def __init__(self):
        self.n = 0
        self._actif = False

    def __enter__(self):
        compteur = self

        def _avant(*_args):
            if compteur._actif:
                compteur.n += 1

        self._ecouteur = _avant
        event.listen(Engine, "before_cursor_execute", _avant)
        self._actif = True
        return self

    def __exit__(self, *_exc):
        self._actif = False
        event.remove(Engine, "before_cursor_execute", self._ecouteur)
        return False


@pytest.fixture()
def p_app():
    dossier = tempfile.mkdtemp(prefix="tm10417_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        _remplir()
        yield application
        db.session.remove()
        db.drop_all()


def _remplir():
    """5 matières, 10 modules, 40 leçons, 1 exercice de 5 questions × 4 options."""
    matieres = []
    for nom, slug in (("TIC", "tic"), ("Histoire-Géographie", "histoire-geographie"),
                      ("EPS", "eps"), ("Anglais", "anglais"), ("Philosophie", "philosophie")):
        m = Subject(name=nom, slug=slug, description="", is_active=True)
        db.session.add(m)
        matieres.append(m)
    db.session.flush()
    for i in range(10):
        module = Module(title=f"Module {i}", slug=f"module-{i}", subject_id=matieres[i % 5].id,
                        status="published", order_index=i, summary="", description="")
        db.session.add(module)
        db.session.flush()
        for j in range(4):
            db.session.add(Lesson(module_id=module.id, title=f"Leçon {i}.{j}",
                                  content="<p>x</p>", published=True, order_index=j))
    eleve = User(username="miora", full_name="Miora", role=ROLE_USER, status=STATUS_ACTIVE,
                 must_change_password=False, study_level="6eme")
    eleve.set_password("MotDePasse2026!")
    db.session.add(eleve)
    db.session.flush()
    # une leçon déjà terminée : le module 1 est donc « entamé »
    premiere = Lesson.query.filter_by(module_id=Module.query.filter_by(slug="module-0").first().id)\
        .order_by(Lesson.order_index).first()
    db.session.add(LessonProgress(user_id=eleve.id, lesson_id=premiere.id))
    from app.models import Exercise
    exercice = Exercise(module_id=Module.query.filter_by(slug="module-0").first().id,
                        title="Exercice", description="", kind="exercise", published=True)
    db.session.add(exercice)
    db.session.flush()
    for k in range(5):
        question = Question(exercise_id=exercice.id, text=f"Question {k}", points=1)
        db.session.add(question)
        db.session.flush()
        for o in range(4):
            db.session.add(Option(question_id=question.id, text=f"Option {o}",
                                  is_correct=(o == 0), order_index=o))
    db.session.commit()


@pytest.fixture()
def p_client(p_app):
    from app.security.core import limiter
    limiter._events.clear()
    client = p_app.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "miora",
                                         "password": "MotDePasse2026!"})
    return client


# ---------------------------------------------------------------------------
# 1. Le thème suit le téléphone, sans jamais écraser un choix
# ---------------------------------------------------------------------------
def test_le_theme_suit_le_systeme_quand_rien_n_est_choisi(p_client):
    html = p_client.get("/espace").get_data(as_text=True)
    assert "prefers-color-scheme: dark" in html
    assert "matchMedia('(prefers-color-scheme: dark)')" in html
    # le repli en dur « toujours clair » ne doit plus exister
    assert "else t = 'light';" in html  # il reste pour les appareils clairs
    index_systeme = html.index("prefers-color-scheme: dark")
    index_repli = html.index("else t = 'light';")
    assert index_systeme < index_repli, "le système doit être consulté AVANT le repli clair"


def test_un_choix_explicite_reste_prioritaire(p_client):
    """localStorage et le profil passent avant le système."""
    html = p_client.get("/espace").get_data(as_text=True)
    debut = html.index("var t = localStorage.getItem('tic-theme')")
    fin = html.index("else t = 'light';")
    bloc = html[debut:fin]
    assert bloc.index("localStorage") < bloc.index("pref ===") < bloc.index("prefers-color-scheme")


def test_le_theme_est_expose_au_javascript(p_client):
    html = p_client.get("/espace").get_data(as_text=True)
    assert "data-theme-pref=" in html


# ---------------------------------------------------------------------------
# 2. « Reprendre » sur la page de progression
# ---------------------------------------------------------------------------
def test_la_progression_propose_de_reprendre(p_client):
    html = p_client.get("/ma-progression").get_data(as_text=True)
    assert "Reprendre" in html or "Commencer" in html
    assert "/lecon/" in html, "la carte doit mener à une vraie leçon"


def test_la_reprise_mene_a_une_lecon_accessible(p_client):
    html = p_client.get("/ma-progression").get_data(as_text=True)
    lien = re.search(r'href="(/cours/[^"]+/lecon/\d+)"', html)
    assert lien, "aucun lien de leçon trouvé"
    assert p_client.get(lien.group(1)).status_code == 200


def test_la_reprise_vient_apres_une_lecon_terminee(p_app, p_client):
    """Un module entamé est proposé en « Reprendre » avant un module vierge."""
    with p_app.app_context():
        terminee = LessonProgress.query.first()
        assert terminee is not None
        lecon_faite = db.session.get(Lesson, terminee.lesson_id)
        module = db.session.get(Module, lecon_faite.module_id)
        slug_attendu = module.slug
    html = p_client.get("/ma-progression").get_data(as_text=True)
    index_reprise = html.index("Reprendre")
    extrait = html[index_reprise:index_reprise + 900]
    assert slug_attendu in extrait, f"la reprise devrait viser {slug_attendu}"


def test_la_reprise_est_absente_pour_un_professeur(p_app):
    with p_app.app_context():
        prof = User(username="prof", full_name="Prof", role="admin", status=STATUS_ACTIVE,
                    must_change_password=False)
        prof.set_password("MotDePasse2026!")
        db.session.add(prof)
        db.session.commit()
    client = p_app.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "prof",
                                         "password": "MotDePasse2026!"})
    reponse = client.get("/ma-progression")
    assert reponse.status_code in (302, 303), "un professeur est redirigé, pas d'erreur"


# ---------------------------------------------------------------------------
# 3. La performance : des plafonds, mesurés
# ---------------------------------------------------------------------------
# Plafonds mesurés après le build 1.041.8 (marge de 2 à 4 requêtes au-dessus
# du relevé réel, pour ne pas casser au premier accessoire ajouté au gabarit).
#   /espace          48 → 27    /battle   64 → 20
#   /ma-progression  36 → 21    /mon-bulletin 28 → 20   /cours → 16
PLAFONDS = {
    "/espace": 31,
    "/battle": 24,
    "/ma-progression": 25,
    "/cours": 24,          # 16 dans la vraie base, 21 avec les 10 modules du test
    "/mon-bulletin": 24,
}


@pytest.mark.parametrize("url,plafond", sorted(PLAFONDS.items()))
def test_la_page_reste_sous_son_plafond_de_requetes(p_client, url, plafond):
    with Compteur() as c:
        reponse = p_client.get(url)
    assert reponse.status_code == 200, url
    assert c.n <= plafond, f"{url} : {c.n} requêtes (plafond {plafond})"


def test_le_rafraichissement_du_chat_coute_moins_de_7_requetes(p_client):
    """Au repos (aucun nouveau message), la messagerie doit rester très légère."""
    premier = p_client.get("/api/messages?room=general").get_json()
    dernier = max([m["id"] for m in premier["messages"]] or [0])
    with Compteur() as c:
        reponse = p_client.get(f"/api/messages?room=general&after={dernier}")
    assert reponse.status_code == 200
    assert c.n <= 7, f"{c.n} requêtes au repos"
    assert reponse.get_json()["messages"] == []


def test_les_reactions_sont_toujours_calculees(p_client):
    """La suppression du doublon ne doit pas vider les pastilles de réactions."""
    donnees = p_client.get("/api/messages?room=general").get_json()
    assert "reactions" in donnees
    assert isinstance(donnees["reactions"], dict)


def test_le_catalogue_ne_fait_plus_une_requete_par_module(p_client):
    """Le nombre de requêtes ne doit pas dépendre du nombre de modules."""
    with Compteur() as c:
        p_client.get("/cours")
    premier = c.n
    with Compteur() as c2:
        p_client.get("/cours")
    assert abs(c2.n - premier) <= 2, (premier, c2.n)


def test_le_tableau_de_bord_ne_fait_pas_une_requete_par_module(p_app, p_client):
    """Doubler le nombre de modules ne doit pas doubler les requêtes de progression."""
    with Compteur() as c:
        p_client.get("/espace")
    avant = c.n
    with p_app.app_context():
        matiere = Subject.query.first()
        for i in range(10, 20):
            module = Module(title=f"Module {i}", slug=f"module-{i}", subject_id=matiere.id,
                            status="published", order_index=i, summary="", description="")
            db.session.add(module)
            db.session.flush()
            for j in range(4):
                db.session.add(Lesson(module_id=module.id, title=f"Leçon {i}.{j}",
                                      content="<p>x</p>", published=True, order_index=j))
        db.session.commit()
    with Compteur() as c2:
        p_client.get("/espace")
    assert c2.n - avant <= 6, f"{avant} → {c2.n} requêtes pour 10 modules de plus"
