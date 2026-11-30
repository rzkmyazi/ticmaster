# -*- coding: utf-8 -*-
"""PHASE 1 — Devoirs (build 1.007.0).

Ces tests vérifient les règles annoncées, pas seulement le rendu :
permissions, unicité du rendu, sécurité des fichiers, absence de note
modifiable par un élève.
"""
from __future__ import annotations

import io
import re
import tempfile
from datetime import timedelta

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Assignment, AssignmentSubmission, Module, Subject, User, utcnow,
)


# ---------------------------------------------------------------------------
# Fixtures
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


def _utilisateur(app, username, role, mot_de_passe):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status="active", must_change_password=False)
        u.set_password(mot_de_passe)
        db.session.add(u)
        db.session.commit()
        return u.id


def _connexion(app, username, mot_de_passe):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": username, "password": mot_de_passe})
    return client


def _csrf(client, url="/devoirs"):
    page = client.get(url).get_data(as_text=True)
    trouve = re.search(r'name="csrf_token" value="([^"]+)"', page)
    return trouve.group(1) if trouve else ""


def _decor(app, prof_id, publie=True):
    """Un cours appartenant au professeur + un devoir publié."""
    with app.app_context():
        matiere = Subject.query.first()
        module = Module(title="Cours du professeur", slug="cours-prof",
                        subject_id=matiere.id, status="published", created_by=prof_id)
        db.session.add(module)
        db.session.commit()
        devoir = Assignment(module_id=module.id, subject_id=matiere.id, created_by=prof_id,
                            title="Devoir test", instructions="Faites l'exercice 1.",
                            max_score=20, status="publie" if publie else "brouillon",
                            due_at=utcnow() + timedelta(days=2))
        db.session.add(devoir)
        db.session.commit()
        return module.id, devoir.id


# ---------------------------------------------------------------------------
# 1. Création et permissions
# ---------------------------------------------------------------------------
def test_professeur_cree_un_devoir_sur_son_cours(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    module_id, _ = _decor(app, prof, publie=False)
    client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(client, "/admin/devoirs")
    client.post("/admin/devoirs/nouveau", data={
        "csrf_token": jeton, "module_id": module_id, "title": "Devoir maison n°1",
        "instructions": "Rédiger une synthèse.", "max_score": "20", "publier": "1",
    })
    with app.app_context():
        devoir = Assignment.query.filter_by(title="Devoir maison n°1").first()
        assert devoir is not None
        assert devoir.status == "publie"
        assert devoir.published_at is not None


def test_professeur_ne_cree_pas_sur_le_cours_d_un_autre(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    autre = _utilisateur(app, "autre", "admin", "AutrePass2026!")
    with app.app_context():
        matiere = Subject.query.first()
        module = Module(title="Cours d'un autre", slug="cours-autre",
                        subject_id=matiere.id, status="published", created_by=autre)
        db.session.add(module)
        db.session.commit()
        module_id = module.id

    client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(client, "/admin/devoirs")
    client.post("/admin/devoirs/nouveau", data={
        "csrf_token": jeton, "module_id": module_id, "title": "Tentative interdite"})
    with app.app_context():
        assert Assignment.query.filter_by(title="Tentative interdite").first() is None


def test_eleve_ne_peut_pas_acceder_a_l_administration_des_devoirs(app):
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    client = _connexion(app, "eleve", "ElevePass2026!")
    assert client.get("/admin/devoirs").status_code == 403


def test_eleve_ne_voit_pas_un_brouillon(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof, publie=False)
    client = _connexion(app, "eleve", "ElevePass2026!")
    assert client.get(f"/devoirs/{devoir_id}").status_code == 403
    assert "Devoir test" not in client.get("/devoirs").get_data(as_text=True)


# ---------------------------------------------------------------------------
# 2. Dépôt du travail
# ---------------------------------------------------------------------------
def test_eleve_depose_puis_modifie_sans_creer_de_doublon(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    eleve = _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")

    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Première version."})
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Version finale."})

    with app.app_context():
        rendus = AssignmentSubmission.query.filter_by(
            assignment_id=devoir_id, user_id=eleve).all()
        assert len(rendus) == 1, "un seul rendu par élève et par devoir"
        assert rendus[0].body == "Version finale."


def test_echeance_depassee_bloque_le_depot_sauf_autorisation(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    with app.app_context():
        devoir = db.session.get(Assignment, devoir_id)
        devoir.due_at = utcnow() - timedelta(days=1)
        db.session.commit()

    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Trop tard."})
    with app.app_context():
        assert AssignmentSubmission.query.count() == 0

    # Le professeur autorise le retard : le dépôt redevient possible.
    with app.app_context():
        db.session.get(Assignment, devoir_id).allow_late = True
        db.session.commit()
    jeton = _csrf(client, "/devoirs")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "En retard."})
    with app.app_context():
        rendu = AssignmentSubmission.query.first()
        assert rendu is not None and rendu.late is True


def test_fichier_exige_est_verifie(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    with app.app_context():
        db.session.get(Assignment, devoir_id).require_file = True
        db.session.commit()

    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    page = client.post(f"/devoirs/{devoir_id}/rendre",
                       data={"csrf_token": jeton, "body": "Texte seul."},
                       follow_redirects=True).get_data(as_text=True)
    assert "exige un fichier" in page
    with app.app_context():
        assert AssignmentSubmission.query.count() == 0


# ---------------------------------------------------------------------------
# 3. Sécurité des fichiers
# ---------------------------------------------------------------------------
def test_pdf_accepte_et_servi_en_piece_jointe(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")

    client.post(f"/devoirs/{devoir_id}/rendre", data={
        "csrf_token": jeton,
        "fichier": (io.BytesIO(b"%PDF-1.4 contenu"), "copie.pdf"),
    }, content_type="multipart/form-data")

    with app.app_context():
        rendu = AssignmentSubmission.query.first()
        assert rendu is not None and rendu.file_name == "copie.pdf"
        rendu_id = rendu.id

    reponse = client.get(f"/devoirs/rendu/{rendu_id}/fichier")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Disposition"].startswith("attachment")
    assert "copie.pdf" in reponse.headers["Content-Disposition"]


def test_svg_refuse_car_il_peut_contenir_du_script(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")

    page = client.post(f"/devoirs/{devoir_id}/rendre", data={
        "csrf_token": jeton,
        "fichier": (io.BytesIO(b"<svg onload=alert(1)>"), "piege.svg"),
    }, content_type="multipart/form-data", follow_redirects=True).get_data(as_text=True)
    assert "Format non accepté" in page
    with app.app_context():
        assert AssignmentSubmission.query.count() == 0


def test_fichier_d_un_eleve_inaccessible_a_un_autre(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _utilisateur(app, "curieux", "user", "Curieux2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={
        "csrf_token": jeton, "fichier": (io.BytesIO(b"%PDF-1.4 x"), "prive.pdf"),
    }, content_type="multipart/form-data")
    with app.app_context():
        rendu_id = AssignmentSubmission.query.first().id

    autre = _connexion(app, "curieux", "Curieux2026!")
    assert autre.get(f"/devoirs/rendu/{rendu_id}/fichier").status_code == 403
    # Le professeur, lui, doit pouvoir lire la copie.
    le_prof = _connexion(app, "prof", "ProfPass2026!")
    assert le_prof.get(f"/devoirs/rendu/{rendu_id}/fichier").status_code == 200


# ---------------------------------------------------------------------------
# 4. Notation : jamais par l'élève
# ---------------------------------------------------------------------------
def test_eleve_ne_peut_pas_se_noter(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Travail."})
    with app.app_context():
        rendu_id = AssignmentSubmission.query.first().id

    reponse = client.post(f"/admin/devoirs/rendu/{rendu_id}/noter",
                          data={"csrf_token": jeton, "score": "20"})
    assert reponse.status_code == 403
    with app.app_context():
        assert db.session.get(AssignmentSubmission, rendu_id).score is None


def test_professeur_note_et_l_eleve_lit_sa_correction(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)

    eleve_client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(eleve_client, f"/devoirs/{devoir_id}")
    eleve_client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Mon travail."})
    with app.app_context():
        rendu_id = AssignmentSubmission.query.first().id

    prof_client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(prof_client, f"/admin/devoirs/{devoir_id}")
    prof_client.post(f"/admin/devoirs/rendu/{rendu_id}/noter",
                     data={"csrf_token": jeton, "score": "16,5", "feedback": "Bon travail."})

    with app.app_context():
        rendu = db.session.get(AssignmentSubmission, rendu_id)
        assert rendu.score == 16.5
        assert rendu.graded_at is not None
        assert rendu.feedback == "Bon travail."

    page = eleve_client.get(f"/devoirs/{devoir_id}").get_data(as_text=True)
    assert "16.5" in page and "Bon travail." in page
    # Une copie corrigée ne se modifie plus.
    assert 'name="body"' not in page


def test_note_hors_bareme_refusee(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Travail."})
    with app.app_context():
        rendu_id = AssignmentSubmission.query.first().id

    prof_client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(prof_client, f"/admin/devoirs/{devoir_id}")
    prof_client.post(f"/admin/devoirs/rendu/{rendu_id}/noter",
                     data={"csrf_token": jeton, "score": "42"})
    with app.app_context():
        assert db.session.get(AssignmentSubmission, rendu_id).score is None


# ---------------------------------------------------------------------------
# 5. Publication, archivage, notifications
# ---------------------------------------------------------------------------
def test_publication_notifie_les_eleves_une_seule_fois(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof, publie=False)
    client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(client, f"/admin/devoirs/{devoir_id}")

    client.post(f"/admin/devoirs/{devoir_id}/statut",
                data={"csrf_token": jeton, "action": "publier"})
    client.post(f"/admin/devoirs/{devoir_id}/statut",
                data={"csrf_token": jeton, "action": "publier"})

    from app.models import Notification

    with app.app_context():
        assert Notification.query.filter_by(kind="devoir").count() == 1, \
            "publier deux fois ne doit pas doubler la notification"


def test_archivage_retire_le_devoir_de_la_liste_eleve(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    prof_client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(prof_client, f"/admin/devoirs/{devoir_id}")
    prof_client.post(f"/admin/devoirs/{devoir_id}/statut",
                     data={"csrf_token": jeton, "action": "archiver"})

    eleve_client = _connexion(app, "eleve", "ElevePass2026!")
    assert "Devoir test" not in eleve_client.get("/devoirs").get_data(as_text=True)
    with app.app_context():
        assert db.session.get(Assignment, devoir_id).status == "archive"


def test_seul_le_fondateur_supprime_un_devoir(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "fondateur", "super_admin", "FondPass2026!")
    _, devoir_id = _decor(app, prof)

    prof_client = _connexion(app, "prof", "ProfPass2026!")
    jeton = _csrf(prof_client, f"/admin/devoirs/{devoir_id}")
    prof_client.post(f"/admin/devoirs/{devoir_id}/supprimer", data={"csrf_token": jeton})
    with app.app_context():
        assert db.session.get(Assignment, devoir_id) is not None

    fond_client = _connexion(app, "fondateur", "FondPass2026!")
    jeton = _csrf(fond_client, f"/admin/devoirs/{devoir_id}")
    fond_client.post(f"/admin/devoirs/{devoir_id}/supprimer", data={"csrf_token": jeton})
    with app.app_context():
        assert db.session.get(Assignment, devoir_id) is None


def test_export_csv_des_notes(app):
    prof = _utilisateur(app, "prof", "admin", "ProfPass2026!")
    _utilisateur(app, "eleve", "user", "ElevePass2026!")
    _, devoir_id = _decor(app, prof)
    client = _connexion(app, "eleve", "ElevePass2026!")
    jeton = _csrf(client, f"/devoirs/{devoir_id}")
    client.post(f"/devoirs/{devoir_id}/rendre", data={"csrf_token": jeton, "body": "Travail."})

    prof_client = _connexion(app, "prof", "ProfPass2026!")
    reponse = prof_client.get(f"/admin/devoirs/{devoir_id}/notes.csv")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"].startswith("text/csv")
    assert reponse.headers["Cache-Control"] == "no-store"
    contenu = reponse.data.decode("utf-8-sig")
    assert "Devoir test" in contenu
    assert "Élève;Déposé le" in contenu          # en-tête du tableau
    assert "Eleve;" in contenu                    # une ligne par élève
