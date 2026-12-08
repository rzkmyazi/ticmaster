# -*- coding: utf-8 -*-
"""VEILLE INTELLIGENTE — notifications (build 1.010.0).

Chaque test vérifie une **règle annoncée**, pas un rendu :

* un rappel d'échéance apparaît, une seule fois par jour, et disparaît dès que
  l'élève a déposé ;
* un rappel de cours respecte le préavis et le niveau de l'élève ;
* les heures calmes bloquent tout sauf une échéance imminente ;
* le plafond quotidien arrête la veille ;
* l'élève reprend la main : il désactive, et plus rien n'est créé.
"""
from __future__ import annotations

import re
import tempfile
from datetime import timedelta

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Assignment, LibraryItem, Module, Notification, ScheduleSlot, Subject, User, utcnow,
)
from app.notifications_intelligentes import (
    PREFERENCES_DEFAUT, _derniere_analyse, appliquer, candidats, est_heure_calme,
    maintenant_local, oublier_cache, preferences,
)


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=tempfile.mkdtemp(),
        TZ_OFFSET=3,
    )
    with application.app_context():
        db.create_all()
        oublier_cache()
        yield application
        db.session.remove()
        db.drop_all()
        oublier_cache()


def _eleve(niveau=""):
    u = User(username="eleve", full_name="Eleve Test", role="user", status="active",
             must_change_password=False, study_level=niveau)
    u.set_password("MotDePasse2026!")
    db.session.add(u)
    db.session.commit()
    return u.id


def _connexion(app, username="eleve"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": username,
                                         "password": "MotDePasse2026!"})
    return client


def _module(prof_id=None, niveau=""):
    sujet = Subject.query.filter_by(slug="tic").first()
    module = Module(title="Informatique de base", slug=f"info-{niveau or 'tous'}",
                    subject_id=sujet.id if sujet else None, level=niveau,
                    status="published", created_by=prof_id)
    db.session.add(module)
    db.session.commit()
    return module


def _devoir(module, heures=5, statut="publie", titre="Devoir maison n°1"):
    devoir = Assignment(module_id=module.id, subject_id=module.subject_id,
                        title=titre, instructions="Faites l'exercice.",
                        max_score=20, status=statut, due_at=utcnow() + timedelta(hours=heures))
    db.session.add(devoir)
    db.session.commit()
    return devoir


# ---------------------------------------------------------------------------
# 1. Règle « échéance »
# ---------------------------------------------------------------------------
def test_rappel_echeance_cree_une_fois_par_jour(app):
    eleve = _eleve()
    module = _module()
    devoir = _devoir(module, heures=5)

    # Test **déterministe** : on ne dépend ni de l'heure à laquelle la suite est
    # lancée, ni de la date du jour. L'horloge du test est fixée à 10 h locales
    # (hors heures calmes 22 h → 6 h) et l'échéance du devoir est datée
    # **relativement** à cette horloge, à 5 h de distance.
    from datetime import datetime as _datetime, timedelta as _timedelta
    midi = _datetime(2026, 11, 9, 7, 0)          # 10 h locales (TZ +3)
    devoir.due_at = midi + _timedelta(hours=5)
    db.session.commit()
    premier = appliquer(db.session.get(User, eleve), maintenant=midi)
    assert premier >= 1
    second = appliquer(db.session.get(User, eleve), maintenant=midi)   # même jour, même devoir
    assert second == 0                                    # aucun doublon

    titres = [n.title for n in Notification.query.filter_by(user_id=eleve).all()]
    assert any("Devoir maison n°1" in t for t in titres)


def test_pas_de_rappel_si_le_devoir_est_deja_rendu(app):
    from app.models import AssignmentSubmission

    eleve = _eleve()
    module = _module()
    devoir = _devoir(module, heures=5)
    db.session.add(AssignmentSubmission(assignment_id=devoir.id, user_id=eleve,
                                        body="Rendu.", submitted_at=utcnow()))
    db.session.commit()

    reste = [c for c in candidats(db.session.get(User, eleve))
             if c["type"] == "echeance"]
    assert reste == []


def test_pas_de_rappel_pour_un_brouillon_ni_pour_une_echeance_lointaine(app):
    eleve = _eleve()
    module = _module()
    _devoir(module, heures=5, statut="brouillon", titre="Brouillon")
    _devoir(module, heures=200, titre="Trop loin")

    echeances = [c for c in candidats(db.session.get(User, eleve)) if c["type"] == "echeance"]
    assert echeances == []


def test_echeance_proche_est_prioritaire(app):
    eleve = _eleve()
    module = _module()
    _devoir(module, heures=2, titre="Urgent")

    alertes = [c for c in candidats(db.session.get(User, eleve)) if c["type"] == "echeance"]
    assert alertes and alertes[0]["urgent"] is True
    assert alertes[0]["priorite"] == "haute"


# ---------------------------------------------------------------------------
# 2. Règle « cours »
# ---------------------------------------------------------------------------
def test_rappel_de_cours_respecte_le_preavis(app):
    eleve = _eleve()
    module = _module()
    local = maintenant_local()

    proche = ScheduleSlot(module_id=module.id, weekday=local.weekday(),
                          start_min=local.hour * 60 + local.minute + 30,
                          end_min=local.hour * 60 + local.minute + 90, level="")
    loin = ScheduleSlot(module_id=module.id, weekday=local.weekday(),
                        start_min=local.hour * 60 + local.minute + 5 * 60,
                        end_min=local.hour * 60 + local.minute + 6 * 60, level="")
    db.session.add_all([proche, loin])
    db.session.commit()

    cours = [c for c in candidats(db.session.get(User, eleve)) if c["type"] == "cours"]
    assert len(cours) == 1
    assert "Cours dans" in cours[0]["titre"]


def test_cours_d_un_autre_niveau_ignore(app):
    eleve = _eleve(niveau="6ème")
    module = _module()
    local = maintenant_local()
    debut = local.hour * 60 + local.minute + 20

    db.session.add_all([
        ScheduleSlot(module_id=module.id, weekday=local.weekday(), start_min=debut,
                     end_min=debut + 60, level="Terminale"),
        ScheduleSlot(module_id=module.id, weekday=local.weekday(), start_min=debut,
                     end_min=debut + 60, level="6ème"),
    ])
    db.session.commit()

    cours = [c for c in candidats(db.session.get(User, eleve)) if c["type"] == "cours"]
    assert len(cours) == 1


# ---------------------------------------------------------------------------
# 3. Heures calmes et plafond
# ---------------------------------------------------------------------------
def test_heures_calmes_gerees(app):
    prefs = dict(PREFERENCES_DEFAUT, calme_debut=22, calme_fin=6)
    from datetime import datetime
    assert est_heure_calme(datetime(2026, 11, 9, 23, 30), prefs) is True
    assert est_heure_calme(datetime(2026, 11, 9, 3, 0), prefs) is True
    assert est_heure_calme(datetime(2026, 11, 9, 7, 0), prefs) is False
    assert est_heure_calme(datetime(2026, 11, 9, 12, 0), prefs) is False
    # plage qui ne traverse pas minuit
    assert est_heure_calme(datetime(2026, 11, 9, 13, 0),
                           dict(prefs, calme_debut=12, calme_fin=14)) is True


def test_heure_calme_bloque_tout_sauf_urgence(app):
    """La plage calme est calée sur l'heure RÉELLE, pour rester juste.

    Deux versions précédentes de ce test étaient fausses, et les deux de la
    même façon : elles supposaient une heure au lieu de la constater.

    1. La plage « 0 → 23 » était présentée comme « toute la journée calme »,
       mais elle s'arrête à 22 h 59 : à 23 h, le test échouait. Il passait
       23 heures sur 24 — vert le jour, rouge la nuit (constaté le 8/12/2026).
    2. Le corriger en fixant midi ne marchait pas non plus : le devoir était
       créé à « maintenant + 2 h » sur l'horloge réelle, alors que l'analyse
       tournait à midi. L'échéance semblait donc à dix heures, plus urgente.

    On constate l'heure locale, et on pose une plage qui la contient. Le test
    passe à toute heure du jour, et il teste bien ce qu'il annonce.
    """
    from app.notifications_intelligentes import maintenant_local
    from app.models import utcnow

    heure_locale = maintenant_local(utcnow()).hour
    # Plage qui contient l'heure courante : elle exclut une seule heure, la
    # suivante, et couvre donc toujours « maintenant ».
    calme_debut, calme_fin = (heure_locale + 2) % 24, (heure_locale + 1) % 24

    eleve = _eleve()
    module = _module()
    _devoir(module, heures=30, titre="Pas urgent")     # normal : bloqué
    utilisateur = db.session.get(User, eleve)
    utilisateur.set_pref("notifications_veille",
                         {"calme_debut": calme_debut, "calme_fin": calme_fin})
    db.session.commit()

    assert appliquer(utilisateur) == 0, "un rappel normal ne doit pas passer en heure calme"

    # Une échéance à 2 h reste prioritaire et passe malgré les heures calmes.
    _devoir(module, heures=2, titre="Urgent la nuit")
    assert appliquer(db.session.get(User, eleve)) >= 1, "une urgence doit passer"


def test_plafond_quotidien_respecte(app):
    eleve = _eleve()
    module = _module()
    for i in range(6):
        _devoir(module, heures=4 + i, titre=f"Devoir {i}")

    utilisateur = db.session.get(User, eleve)
    utilisateur.set_pref("notifications_veille", {"max_par_jour": 2})
    db.session.commit()

    creees = appliquer(db.session.get(User, eleve))
    assert creees <= 2
    assert Notification.query.filter_by(user_id=eleve).count() <= 2


# ---------------------------------------------------------------------------
# 4. L'élève reprend la main
# ---------------------------------------------------------------------------
def test_veille_desactivee_ne_cree_rien(app):
    eleve = _eleve()
    module = _module()
    _devoir(module, heures=5)

    utilisateur = db.session.get(User, eleve)
    utilisateur.set_pref("notifications_veille", {"actif": False})
    db.session.commit()

    assert appliquer(db.session.get(User, eleve)) == 0
    assert Notification.query.filter_by(user_id=eleve).count() == 0


def test_preferences_par_defaut_et_personnalisees(app):
    eleve = _eleve()
    utilisateur = db.session.get(User, eleve)

    prefs = preferences(utilisateur)
    assert prefs["actif"] is True
    assert prefs["nouveaute"] is False          # désactivé par défaut
    assert prefs["calme_debut"] == 22 and prefs["calme_fin"] == 6

    utilisateur.set_pref("notifications_veille", {"actif": True, "nouveaute": True,
                                                  "calme_debut": 23, "calme_fin": 5,
                                                  "max_par_jour": 3})
    db.session.commit()
    prefs = preferences(db.session.get(User, eleve))
    assert prefs["nouveaute"] is True and prefs["max_par_jour"] == 3
    # les valeurs non touchées gardent leur défaut
    assert prefs["avance_heures"] == PREFERENCES_DEFAUT["avance_heures"]


def test_formulaire_de_reglages_enregistre(app):
    _eleve()
    client = _connexion(app)
    page = client.get("/notifications/reglages").get_data(as_text=True)
    assert "Veille intelligente" in page
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)

    client.post("/notifications/reglages", data={
        "csrf_token": jeton, "echeance": "1", "cours": "1",
        "calme_debut": "23", "calme_fin": "5", "max_par_jour": "4",
        "avance_heures": "12", "preavis_minutes": "30",
    })
    with app.app_context():
        utilisateur = User.query.filter_by(username="eleve").first()
        prefs = preferences(utilisateur)
        assert prefs["actif"] is False          # case « actif » non cochée
        assert prefs["nouveaute"] is False
        assert prefs["calme_debut"] == 23 and prefs["calme_fin"] == 5
        assert prefs["max_par_jour"] == 4


def test_reglages_inaccessibles_sans_connexion(app):
    client = app.test_client()
    reponse = client.get("/notifications/reglages")
    assert reponse.status_code == 302


# ---------------------------------------------------------------------------
# 5. Intégration : la veille tourne à la visite, sans doublon
# ---------------------------------------------------------------------------
def test_la_visite_de_la_page_notifications_declenche_la_veille(app):
    eleve = _eleve()
    module = _module()
    devoir = _devoir(module, heures=6)

    client = _connexion(app)
    # Même précaution : horloge fixée et échéance datée par rapport à elle.
    from datetime import datetime as _datetime, timedelta as _timedelta
    moment = _datetime(2026, 11, 9, 7, 0)        # 10 h locales
    with app.app_context():
        from app.notifications_intelligentes import veille as _veille
        devoir_row = db.session.get(type(devoir), devoir.id)
        devoir_row.due_at = moment + _timedelta(hours=6)
        db.session.commit()
        _veille(db.session.get(User, eleve), maintenant=moment, force=True)
        assert Notification.query.filter_by(user_id=eleve).count() >= 1
        # deuxième visite immédiate : l'anti-rebond évite de recalculer…
        _derniere_analyse.clear()          # …mais la déduplication, elle, protège
    client.get("/notifications")
    with app.app_context():
        assert Notification.query.filter(
            Notification.user_id == eleve,
            Notification.dedupe_key.like("veille:echeance:%")).count() == 1


def test_api_notifications_ne_duplique_pas(app):
    eleve = _eleve()
    module = _module()
    _devoir(module, heures=6)

    client = _connexion(app)
    for _ in range(3):
        oublier_cache()
        client.get("/api/notifications")
    with app.app_context():
        assert Notification.query.filter(
            Notification.user_id == eleve,
            Notification.dedupe_key.like("veille:%")).count() <= 5


def test_lancement_manuel_reserve_au_fondateur(app):
    _eleve()
    client = _connexion(app)
    page = client.get("/notifications").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)

    reponse = client.post("/admin/notifications/veille", data={"csrf_token": jeton})
    assert reponse.status_code == 403
