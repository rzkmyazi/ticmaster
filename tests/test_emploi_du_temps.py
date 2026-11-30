# -*- coding: utf-8 -*-
"""EMPLOI DU TEMPS (build 1.009.0).

Trois choses sont vérifiées ici : le **chevauchement refusé côté serveur**,
le **cloisonnement par niveau** (un élève ne voit pas les créneaux des autres
niveaux), et le fait que l'**export .ics** soit un vrai calendrier.
"""
from __future__ import annotations

import re
import tempfile
from datetime import date

import pytest

from app import create_app
from app.emploi_du_temps import conflit, grille, valider_creneau, vers_ics
from app.extensions import db
from app.models import Module, ScheduleSlot, Subject, User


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


def _utilisateur(username, role, niveau=""):
    u = User(username=username, full_name=username.title(), role=role, status="active",
             must_change_password=False, study_level=niveau)
    u.set_password("MotDePasse2026!")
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


def _csrf(client, url="/admin/emploi-du-temps"):
    page = client.get(url).get_data(as_text=True)
    trouve = re.search(r'name="csrf_token" value="([^"]+)"', page)
    return trouve.group(1) if trouve else ""


def _module(prof_id, niveau=""):
    sujet = Subject.query.filter_by(slug="tic").first()
    module = Module(title="Informatique de base", slug="informatique-base",
                    subject_id=sujet.id if sujet else None, level=niveau,
                    status="published", created_by=prof_id)
    db.session.add(module)
    db.session.commit()
    return module


def _creneau(module_id, jour=0, debut=480, fin=600, niveau="", salle="Salle info"):
    creneau = ScheduleSlot(module_id=module_id, weekday=jour, start_min=debut,
                           end_min=fin, level=niveau, room=salle)
    db.session.add(creneau)
    db.session.commit()
    return creneau.id


# ---------------------------------------------------------------------------
# 1. Règles de validation et de chevauchement
# ---------------------------------------------------------------------------
def test_validation_des_creneaux(app):
    assert valider_creneau(0, 480, 600, "", 1) == ""
    assert "fin" in valider_creneau(0, 600, 480, "", 1)       # fin avant début
    assert "jour" in valider_creneau(9, 480, 600, "", 1)      # jour inexistant
    assert "cours" in valider_creneau(0, 480, 600, "", None)  # cours manquant
    assert "06h00" in valider_creneau(0, 60, 600, "", 1)      # trop tôt
    assert "4 heures" in valider_creneau(0, 480, 800, "", 1)  # trop long


def test_chevauchement_refuse_par_le_moteur(app):
    prof = _utilisateur("prof", "admin")
    module = _module(prof)
    _creneau(module.id, jour=0, debut=480, fin=600)

    avec_conflit = conflit(0, 540, 660, "")
    assert avec_conflit is not None
    assert conflit(0, 600, 660, "") is None            # juste après : accepté
    assert conflit(1, 480, 600, "") is None            # autre jour : accepté
    assert conflit(0, 480, 600, "6ème") is None        # autre niveau : accepté


def test_grille_regroupe_par_jour(app):
    prof = _utilisateur("prof", "admin")
    module = _module(prof)
    _creneau(module.id, jour=2, debut=600, fin=660)
    _creneau(module.id, jour=2, debut=480, fin=540)

    creneaux = ScheduleSlot.query.all()
    semaine = grille(creneaux)
    assert len(semaine) == 6                            # lundi → samedi par défaut
    mercredi = semaine[2]
    assert [c.start_min for c in mercredi["creneaux"]] == [480, 600]   # triés
    assert all(not jour["creneaux"] for jour in semaine if jour["numero"] != 2)


# ---------------------------------------------------------------------------
# 2. Interfaces
# ---------------------------------------------------------------------------
def test_professeur_cree_un_creneau(app):
    prof = _utilisateur("prof", "admin")
    module = _module(prof)
    client = _connexion(app, "prof")
    jeton = _csrf(client)

    reponse = client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": module.id, "weekday": "1",
        "start": "08:00", "end": "10:00", "level": "", "room": "Salle info",
    })
    assert reponse.status_code == 302
    with app.app_context():
        creneau = ScheduleSlot.query.first()
        assert creneau is not None
        assert creneau.weekday == 1
        assert (creneau.start_min, creneau.end_min) == (480, 600)
        assert creneau.jour_libelle == "Mardi"
        assert creneau.plage == "08h00 – 10h00"


def test_deuxieme_creneau_qui_se_superpose_est_refuse(app):
    prof = _utilisateur("prof", "admin")
    module = _module(prof)
    client = _connexion(app, "prof")
    jeton = _csrf(client)

    for debut, fin in (("08:00", "10:00"), ("09:00", "11:00")):
        client.post("/admin/emploi-du-temps/nouveau", data={
            "csrf_token": jeton, "module_id": module.id, "weekday": "3",
            "start": debut, "end": fin, "level": "",
        })
    with app.app_context():
        assert ScheduleSlot.query.count() == 1        # le second a été refusé

    # Un créneau identique sur un autre niveau est accepté.
    client.post("/admin/emploi-du-temps/nouveau", data={
        "csrf_token": jeton, "module_id": module.id, "weekday": "3",
        "start": "09:00", "end": "11:00", "level": "6ème",
    })
    with app.app_context():
        assert ScheduleSlot.query.count() == 2


def test_eleve_ne_voit_que_son_niveau(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("eleve", "user", niveau="6ème")
    module = _module(prof)
    # Salles distinctes : elles servent de marqueur fiable dans la page.
    _creneau(module.id, jour=0, niveau="", salle="Salle commune")
    _creneau(module.id, jour=2, niveau="6ème", debut=540, fin=600, salle="Salle de mon niveau")
    _creneau(module.id, jour=4, niveau="Terminale", debut=660, fin=720, salle="Salle Terminale")

    page = _connexion(app, "eleve").get("/emploi-du-temps").get_data(as_text=True)
    assert "Lundi" in page and "Mercredi" in page
    assert "Salle commune" in page                     # ouvert à tous
    assert "Salle de mon niveau" in page               # son niveau
    assert "Salle Terminale" not in page               # jamais celui des autres


def test_eleve_ne_peut_pas_creer_de_creneau(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("eleve", "user")
    module = _module(prof)
    client = _connexion(app, "eleve")
    assert client.get("/admin/emploi-du-temps").status_code == 403

    client.post("/admin/emploi-du-temps/nouveau", data={
        "module_id": module.id, "weekday": "0", "start": "08:00", "end": "09:00"})
    with app.app_context():
        assert ScheduleSlot.query.count() == 0


# ---------------------------------------------------------------------------
# 3. Export d'agenda réel
# ---------------------------------------------------------------------------
def test_export_ics_est_un_calendrier_valide(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("eleve", "user")
    module = _module(prof)
    _creneau(module.id, jour=0, debut=480, fin=600, salle="Salle A")

    creneaux = ScheduleSlot.query.all()
    contenu = vers_ics(creneaux, domaine="ticmaster.mg",
                       lundi=date(2026, 11, 9))       # un lundi réel

    assert contenu.startswith("BEGIN:VCALENDAR")
    assert contenu.rstrip().endswith("END:VCALENDAR")
    assert "BEGIN:VEVENT" in contenu and "END:VEVENT" in contenu
    assert "RRULE:FREQ=WEEKLY" in contenu
    assert "DTSTART:20261109T080000" in contenu
    assert "DTEND:20261109T100000" in contenu
    assert "SUMMARY:Informatique de base" in contenu
    assert "LOCATION:Salle A" in contenu
    # Le fichier est bien proposé au téléchargement, avec le bon type.
    reponse = _connexion(app, "eleve").get("/emploi-du-temps.ics")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"].startswith("text/calendar")
    assert "attachment" in reponse.headers["Content-Disposition"]


def test_export_csv_des_creneaux(app):
    prof = _utilisateur("prof", "admin")
    module = _module(prof)
    _creneau(module.id, jour=1, debut=540, fin=600)
    client = _connexion(app, "prof")
    reponse = client.get("/admin/emploi-du-temps/export.csv")
    assert reponse.status_code == 200
    assert reponse.data.startswith(b"\xef\xbb\xbf")
    texte = reponse.get_data(as_text=True)
    assert "Mardi" in texte and "09h00" in texte
