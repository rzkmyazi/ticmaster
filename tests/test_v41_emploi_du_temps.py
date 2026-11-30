# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.017.0 : l'emploi du temps arrive jusqu'aux élèves.

Constat : l'emploi du temps n'apparaissait pas côté élève. Trois causes
réelles ont été trouvées et corrigées :

1. **Le niveau était comparé au texte brut.** Le formulaire proposait un champ
   libre : un professeur qui écrivait « 6eme » ou « Sixième » créait un créneau
   que l'élève dont la fiche porte « 6ème » ne voyait pas. Le niveau est
   maintenant ramené à son écriture officielle, à l'enregistrement **comme** à
   la lecture.
2. **Un professeur sans cours attribué ne pouvait rien publier** : le
   formulaire était remplacé par « Aucun cours dont vous avez la
   responsabilité ». Il voit désormais les cours de **sa** matière (et jamais
   ceux des autres matières — la règle V3.0 est conservée et testée).
3. **L'emploi du temps n'était pas visible depuis l'interface** : une carte
   « Mon emploi du temps » a été ajoutée à l'accueil de l'élève, et l'élève
   concerné reçoit une notification quand un créneau est publié.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

from app import create_app
from app.emploi_du_temps import creneaux_visibles, niveau_du_creneau
from app.extensions import db
from app.models import Module, Notification, ScheduleSlot, Subject, User

GABARIT_ADMIN = Path("app/templates/admin/emploi_du_temps.html")
GABARIT_ACCUEIL = Path("app/templates/user/dashboard.html")
CSS = Path("app/static/css/app.css")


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
        yield application
        db.session.remove()
        db.drop_all()


def _monde(app):
    """Un fondateur, deux professeurs, deux élèves, un cours."""
    matiere = Subject.query.first()
    autre = Subject.query.filter(Subject.id != matiere.id).first()
    patron = User(username="patron", role="super_admin", status="active", must_change_password=False)
    patron.set_password("MotDePasse2026!")
    prof = User(username="prof", role="admin", status="active", must_change_password=False,
                professor_subject_id=matiere.id)
    prof.set_password("MotDePasse2026!")
    prof_autre = User(username="prof_autre", role="admin", status="active",
                      must_change_password=False, professor_subject_id=autre.id)
    prof_autre.set_password("MotDePasse2026!")
    eleve6 = User(username="e6", role="user", status="active", must_change_password=False,
                  study_level="6ème", class_group=1)
    eleve6.set_password("MotDePasse2026!")
    eleve3 = User(username="e3", role="user", status="active", must_change_password=False,
                  study_level="3ème", class_group=1)
    eleve3.set_password("MotDePasse2026!")
    db.session.add_all([patron, prof, prof_autre, eleve6, eleve3])
    db.session.commit()
    cours = Module(title="Cours de la matière", slug="cours-matiere",
                   subject_id=matiere.id, status="published", created_by=patron.id)
    db.session.add(cours)
    db.session.commit()
    return {"matiere": matiere, "autre": autre, "patron": patron, "prof": prof,
            "prof_autre": prof_autre, "eleve6": eleve6, "eleve3": eleve3, "cours": cours}


def _connexion(app, identifiant: str):
    client = app.test_client()
    page = client.get("/auth/connexion")
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _creneau(app, monde, niveau="6ème", jour=0, debut=480, fin=600):
    creneau = ScheduleSlot(module_id=monde["cours"].id, subject_id=monde["matiere"].id,
                           level=niveau, weekday=jour, start_min=debut, end_min=fin)
    db.session.add(creneau)
    db.session.commit()
    return creneau


# --------------------------------------------------------------------------- #
# 1. Le niveau est comparé sur son écriture officielle
# --------------------------------------------------------------------------- #
def test_un_creneau_saisi_6eme_est_visible_par_un_eleve_de_6eme(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6eme")
    vus = creneaux_visibles(monde["eleve6"])
    assert len(vus) == 1, "« 6eme » doit être lu comme « 6ème »"


@pytest.mark.parametrize("ecriture", ["6ème", "6eme", "6e", "Sixième", "sixieme", "6ÈME"])
def test_toutes_les_ecritures_du_meme_niveau_sont_reconnues(app, ecriture):
    monde = _monde(app)
    _creneau(app, monde, niveau=ecriture)
    assert len(creneaux_visibles(monde["eleve6"])) == 1, ecriture


def test_un_eleve_ne_voit_jamais_le_niveau_des_autres(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6ème", jour=0)
    assert creneaux_visibles(monde["eleve3"]) == []
    _creneau(app, monde, niveau="3ème", jour=1)
    assert len(creneaux_visibles(monde["eleve3"])) == 1


def test_un_creneau_tous_niveaux_est_visible_par_tout_le_monde(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="")
    assert len(creneaux_visibles(monde["eleve6"])) == 1
    assert len(creneaux_visibles(monde["eleve3"])) == 1


def test_le_personnel_voit_tous_les_creneaux(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6ème", jour=0)
    _creneau(app, monde, niveau="3ème", jour=1)
    assert len(creneaux_visibles(monde["prof"])) == 2
    assert len(creneaux_visibles(monde["patron"])) == 2


def test_le_niveau_du_creneau_est_toujours_normalise():
    class Faux:
        level = "6eme"
    assert niveau_du_creneau(Faux()) == "6ème"


# --------------------------------------------------------------------------- #
# 2. Un professeur peut vraiment publier un créneau
# --------------------------------------------------------------------------- #
def test_le_professeur_de_la_matiere_voit_le_formulaire(app):
    monde = _monde(app)
    client = _connexion(app, "prof")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    assert 'name="module_id"' in page
    assert "Cours de la matière" in page


def test_un_professeur_d_une_autre_matiere_ne_voit_pas_ces_cours(app):
    monde = _monde(app)
    client = _connexion(app, "prof_autre")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    assert "Cours de la matière" not in page


def test_le_formulaire_propose_la_liste_fermee_des_niveaux():
    page = GABARIT_ADMIN.read_text(encoding="utf-8")
    assert '<select name="level">' in page
    assert "Tous les niveaux" in page
    assert 'type="text" name="level"' not in page, "plus de saisie libre du niveau"


def test_la_creation_par_un_professeur_enregistre_le_niveau_normalise(app):
    monde = _monde(app)
    client = _connexion(app, "prof")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": monde["cours"].id, "weekday": "0",
        "start": "08:00", "end": "10:00", "level": "6ème", "room": "Salle A",
    }, follow_redirects=True)
    assert reponse.status_code == 200
    creneau = ScheduleSlot.query.first()
    assert creneau is not None
    assert creneau.level == "6ème"
    assert creneau.plage  # horaire lisible


def test_un_niveau_inconnu_est_refuse_clairement(app):
    monde = _monde(app)
    client = _connexion(app, "prof")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": monde["cours"].id, "weekday": "0",
        "start": "08:00", "end": "10:00", "level": "CM2",
    }, follow_redirects=True)
    assert ScheduleSlot.query.count() == 0
    assert "non reconnu" in reponse.get_data(as_text=True)


def test_deux_ecritures_du_meme_niveau_ne_se_superposent_pas(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6eme", debut=480, fin=600)
    client = _connexion(app, "prof")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": monde["cours"].id, "weekday": "0",
        "start": "09:00", "end": "11:00", "level": "6ème",
    }, follow_redirects=True)
    assert ScheduleSlot.query.count() == 1, "le chevauchement doit être refusé"
    assert "occupe déjà" in reponse.get_data(as_text=True)


# --------------------------------------------------------------------------- #
# 3. L'élève est prévenu et voit son emploi du temps
# --------------------------------------------------------------------------- #
def test_les_eleves_du_niveau_sont_prevenus(app):
    monde = _monde(app)
    client = _connexion(app, "prof")
    page = client.get("/admin/emploi-du-temps").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": monde["cours"].id, "weekday": "0",
        "start": "08:00", "end": "10:00", "level": "6ème",
    }, follow_redirects=True)
    destinataires = {n.user_id for n in Notification.query.all()}
    assert monde["eleve6"].id in destinataires, "l'élève de 6ème doit être prévenu"
    assert monde["eleve3"].id not in destinataires, "les autres niveaux ne sont pas concernés"


def test_l_accueil_de_l_eleve_affiche_son_emploi_du_temps(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6ème", jour=2)
    client = _connexion(app, "e6")
    accueil = client.get("/espace").get_data(as_text=True)
    assert "Mon emploi du temps" in accueil
    assert "Voir la semaine" in accueil


def test_la_page_emploi_du_temps_montre_les_creneaux_reels(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6ème", jour=0, debut=480, fin=600)
    client = _connexion(app, "e6")
    page = client.get("/emploi-du-temps").get_data(as_text=True)
    assert "Cours de la matière" in page
    assert "Aucun créneau" not in page


def test_l_export_agenda_contient_le_creneau(app):
    monde = _monde(app)
    _creneau(app, monde, niveau="6ème", jour=0, debut=480, fin=600)
    client = _connexion(app, "e6")
    reponse = client.get("/emploi-du-temps.ics")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"].startswith("text/calendar")
    assert "Cours de la matière" in reponse.get_data(as_text=True)


def test_la_carte_de_l_accueil_est_dessinee():
    assert "Mon emploi du temps" in GABARIT_ACCUEIL.read_text(encoding="utf-8")
    assert ".edt-carte-liste" in CSS.read_text(encoding="utf-8")
