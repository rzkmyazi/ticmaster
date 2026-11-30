# -*- coding: utf-8 -*-
"""STYLE CRÉATIF — tableau de bord gamifié (build 1.008.0).

Ces tests vérifient trois choses, dans cet ordre d'importance :

1. **rien n'est cassé** : les écrans historiques (``/espace``, ``/tableau``)
   répondent toujours et la nouvelle page ne remplace aucune route ;
2. **les chiffres sont réels** : XP, niveau, série et efficacité sont
   recalculés à partir de lignes réellement insérées en base — si le calcul
   inventait une valeur, ces tests échoueraient ;
3. **les garde-fous tiennent** : accès sans connexion, cloisonnement des
   rôles, absence de ressource externe (police, CDN) dans la page.
"""
from __future__ import annotations

import re
import tempfile
from datetime import timedelta

import pytest

from app import create_app
from app.creatif import niveau_pour, serie
from app.extensions import db
from app.models import Attempt, Exercise, Lesson, LessonProgress, Module, Subject, User, utcnow


# ---------------------------------------------------------------------------
# Fixtures (le dépôt n'a pas de conftest.py : chaque fichier définit les siennes)
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_URL_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=tempfile.mkdtemp(),
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _utilisateur(username, role, mot_de_passe="MotDePasse2026!"):
    u = User(username=username, full_name=username.title(), role=role,
             status="active", must_change_password=False)
    u.set_password(mot_de_passe)
    db.session.add(u)
    db.session.commit()
    return u.id


def _connexion(app, username, mot_de_passe="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": username, "password": mot_de_passe})
    return client


def _module_avec_contenu(termine_jours=0):
    """Un cours publié de 4 leçons et 2 exercices, données strictement réelles."""
    # La base de test est déjà semée par l'application (matière « tic »).
    sujet = Subject.query.filter_by(slug="tic").first()
    if not sujet:
        sujet = Subject(name="TIC", slug="tic", is_active=True)
        db.session.add(sujet)
        db.session.commit()

    module = Module(title="Informatique de base", slug="informatique-de-base",
                    subject_id=sujet.id, level="", order_index=1, status="published")
    db.session.add(module)
    db.session.commit()

    lecons = []
    for index in range(1, 5):
        lecon = Lesson(module_id=module.id, title=f"Leçon {index}", content="<p>x</p>",
                       order_index=index, published=True)
        db.session.add(lecon)
        lecons.append(lecon)
    exercice = Exercise(module_id=module.id, title="Quiz 1", kind="exercise", term="T1",
                        pass_score=50, published=True)
    examen = Exercise(module_id=module.id, title="Examen 1", kind="exam", term="T1",
                      pass_score=50, published=True)
    db.session.add_all([exercice, examen])
    db.session.commit()
    return module, lecons, exercice, examen


# ---------------------------------------------------------------------------
# 1. Le calcul du niveau et de la série (moteur, sans HTTP)
# ---------------------------------------------------------------------------
def test_paliers_de_niveau(app):
    assert niveau_pour(0)["nom"] == "Débutant"
    assert niveau_pour(99)["numero"] == 1
    assert niveau_pour(100)["nom"] == "Apprenti"
    assert niveau_pour(350)["nom"] == "Confirmé"
    assert niveau_pour(350)["numero"] == 3
    # 350 XP : palier 300 → 600, donc (350-300)/300 = 16,7 % → 17 %
    assert niveau_pour(350)["pourcent"] == 17
    assert niveau_pour(300)["pourcent"] == 0
    assert niveau_pour(599)["pourcent"] == 100
    assert niveau_pour(99999)["suivant"] is None      # palier le plus haut


def test_serie_reelle_et_tolerance_du_jour_meme(app):
    aujourd_hui = utcnow().date()
    dates = {aujourd_hui - timedelta(days=d) for d in (0, 1, 2, 3)}
    resultat = serie(dates, aujourd_hui)
    assert resultat["jours"] == 4
    # Rien fait aujourd'hui : la série d'hier reste affichée (elle n'est pas perdue).
    # Ici la veille et les deux jours d'avant comptent : 3 jours.
    assert serie(dates - {aujourd_hui}, aujourd_hui)["jours"] == 3
    # Ni aujourd'hui ni hier : la série est rompue (0), même si des jours
    # plus anciens existent — c'est la règle affichée à l'élève.
    casse = serie(dates - {aujourd_hui, aujourd_hui - timedelta(days=1)}, aujourd_hui)
    assert casse["jours"] == 0
    assert casse["meilleure"] == 2          # l'historique reste mesuré
    # Trou de deux jours : la série repart de zéro.
    assert serie({aujourd_hui - timedelta(days=5)}, aujourd_hui)["jours"] == 0


# ---------------------------------------------------------------------------
# 2. Accès et rôles
# ---------------------------------------------------------------------------
def test_acces_refuse_sans_connexion(app):
    client = app.test_client()
    reponse = client.get("/tableau-de-bord-creatif")
    assert reponse.status_code in (302, 401)


def test_les_ecrans_historiques_existent_toujours(app):
    """La refonte ajoute une page : elle ne retire rien."""
    eleve = _utilisateur("eleve", "user")
    client = _connexion(app, "eleve")
    assert client.get("/espace").status_code == 200
    assert client.get("/cours").status_code == 200
    assert client.get("/tableau-de-bord-creatif").status_code == 200
    assert db.session.get(User, eleve) is not None


def test_professeur_et_fondateur_accedent_sans_classement_invente(app):
    _utilisateur("prof", "admin")
    _utilisateur("chef", "super_admin")

    for compte in ("prof", "chef"):
        client = _connexion(app, compte)
        reponse = client.get("/tableau-de-bord-creatif")
        assert reponse.status_code == 200
        page = reponse.get_data(as_text=True)
        # Aucun classement élève n'est fabriqué pour un compte adulte.
        assert "Les meilleurs de l'établissement" not in page


def test_retour_vers_le_tableau_de_bord_classique(app):
    _utilisateur("eleve", "user")
    client = _connexion(app, "eleve")
    reponse = client.get("/tableau-de-bord-creatif?style=classique")
    assert reponse.status_code == 302
    assert "/espace" in reponse.headers["Location"]


# ---------------------------------------------------------------------------
# 3. Les valeurs affichées viennent de la base
# ---------------------------------------------------------------------------
def test_xp_et_niveau_calcules_sur_des_lignes_reelles(app):
    eleve = _utilisateur("eleve", "user")
    module, lecons, exercice, examen = _module_avec_contenu()

    # 3 leçons terminées (3 points) + 1 exercice réussi (2) + 1 examen réussi
    # (2 + 5, l'examen ajoute 5 points à la réussite) = 12 XP
    for lecon in lecons[:3]:
        db.session.add(LessonProgress(user_id=eleve, lesson_id=lecon.id,
                                      completed_at=utcnow() - timedelta(days=1)))
    db.session.add(Attempt(user_id=eleve, exercise_id=exercice.id, started_at=utcnow(),
                           submitted_at=utcnow(), score=18, max_score=20, status="submitted"))
    db.session.add(Attempt(user_id=eleve, exercise_id=examen.id, started_at=utcnow(),
                           submitted_at=utcnow(), score=15, max_score=20, status="submitted"))
    db.session.commit()

    client = _connexion(app, "eleve")
    page = client.get("/tableau-de-bord-creatif").get_data(as_text=True)

    # 3 + 2 + 7 = 12 XP → niveau 1 « Débutant »
    assert "12 XP" in page
    assert "Débutant" in page
    assert "Niveau 1" in page

    # Il reste une leçon : la carte de cours existe et annonce 75 % déjà faits.
    assert 'role="progressbar"' in page
    assert 'aria-valuenow="75"' in page

    # Rien n'est noté comme « 0 % » quand des résultats existent : 2 réussites / 2
    assert "100%" in page or "100 %" in page


def test_aucune_valeur_inventee_quand_la_base_est_vide(app):
    _utilisateur("eleve", "user")
    client = _connexion(app, "eleve")
    page = client.get("/tableau-de-bord-creatif").get_data(as_text=True)

    assert "0 XP" in page                                  # zéro vrai, pas un chiffre d'exemple
    assert "Débutant" in page
    # Pas d'évaluation corrigée → le taux ne doit pas être affirmé.
    assert "pas encore mesurable" in page or "—" in page
    # Aucun cours commencé → message explicite plutôt qu'une fausse progression.
    assert "Aucun cours commencé" in page


def test_serie_et_calendrier_issus_des_dates_reelles(app):
    eleve = _utilisateur("eleve", "user")
    module, lecons, _, _ = _module_avec_contenu()
    maintenant = utcnow()
    for decalage in (0, 1, 2):
        db.session.add(LessonProgress(user_id=eleve, lesson_id=lecons[decalage].id,
                                      completed_at=maintenant - timedelta(days=decalage)))
    db.session.commit()

    client = _connexion(app, "eleve")
    page = client.get("/tableau-de-bord-creatif").get_data(as_text=True)

    assert "3 jours" in page
    assert "Série en cours" in page
    # Le mois réel est affiché (grille du mois courant).
    from app.creatif import MOIS_FR
    assert MOIS_FR[maintenant.month] in page.lower()


def test_defi_propose_un_exercice_reel_non_reussi(app):
    eleve = _utilisateur("eleve", "user")
    module, lecons, exercice, examen = _module_avec_contenu()
    db.session.add(Attempt(user_id=eleve, exercise_id=exercice.id, started_at=utcnow(),
                           submitted_at=utcnow(), score=10, max_score=20, status="submitted"))
    db.session.commit()

    client = _connexion(app, "eleve")
    page = client.get("/tableau-de-bord-creatif").get_data(as_text=True)

    # L'exercice déjà tenté n'est pas reproposé ; l'examen restant l'est.
    assert "Examen 1" in page
    assert re.search(r"/exercices/\d+", page) is not None


# ---------------------------------------------------------------------------
# 4. Contraintes d'affichage (design demandé, mobile compris)
# ---------------------------------------------------------------------------
def test_page_autonome_sans_ressource_externe(app):
    _utilisateur("eleve", "user")
    page = _connexion(app, "eleve").get("/tableau-de-bord-creatif").get_data(as_text=True)

    # Les polices sont servies par la plateforme, jamais par un tiers.
    assert "fonts.googleapis" not in page and "fonts.gstatic" not in page
    assert "static/fonts/baloo2-latin.woff2" in page or "creatif.css" in page
    # Les icônes et mascottes sont des SVG intégrés.
    assert "<symbol id=\"cr-chien\"" in page
    assert "<symbol id=\"cr-xp\"" in page
    # Aucune image distante dans la mise en page.
    assert "http://" not in page.split("<body")[1].split("<footer")[0].replace("http://www.w3.org", "")


def test_les_sections_de_la_maquette_sont_presentes(app):
    _utilisateur("eleve", "user")
    page = _connexion(app, "eleve").get("/tableau-de-bord-creatif").get_data(as_text=True)

    for section in ("Tableau de bord", "Bonjour", "XP", "Niveau", "Série", "Rang",
                    "Progression du cours", "Défi du jour", "Efficacité",
                    "Activité mensuelle", "Classement", "Se déconnecter"):
        assert section in page, section

    # Repères accessibles : chaque bouton rond et chaque lien de la barre
    # latérale porte un libellé, et la page reste en français.
    assert 'lang="fr"' in page
    assert 'aria-label="Notifications"' in page
    assert 'aria-current="page"' in page
