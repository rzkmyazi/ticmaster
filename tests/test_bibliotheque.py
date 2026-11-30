# -*- coding: utf-8 -*-
"""BIBLIOTHÈQUE NUMÉRIQUE (build 1.009.0).

Les tests portent sur ce qui compte : ce que voit chaque rôle, ce qui est
refusé (formats dangereux, adresses `javascript:`), et le fait qu'un fichier
n'est **jamais** servi sans contrôle ni affiché en ligne.
"""
from __future__ import annotations

import io
import re
import tempfile

import pytest

from app import create_app
from app.bibliotheque import adresse_valide, type_depuis_extension
from app.extensions import db
from app.models import LibraryItem, Module, Subject, User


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


def _csrf(client, url="/admin/bibliotheque"):
    page = client.get(url).get_data(as_text=True)
    trouve = re.search(r'name="csrf_token" value="([^"]+)"', page)
    return trouve.group(1) if trouve else ""


def _module(prof_id):
    sujet = Subject.query.filter_by(slug="tic").first()
    module = Module(title="Informatique de base", slug="informatique-base",
                    subject_id=sujet.id if sujet else None, level="",
                    status="published", created_by=prof_id)
    db.session.add(module)
    db.session.commit()
    return module


def _ressource(titre="Fiche matériel", statut="publie", **extra):
    item = LibraryItem(title=titre, summary="Description réelle", kind="pdf",
                       status=statut, file_stored=None, **extra)
    db.session.add(item)
    db.session.commit()
    return item.id


# ---------------------------------------------------------------------------
# 1. Validation des entrées
# ---------------------------------------------------------------------------
def test_adresses_seulement_http_et_https(app):
    assert adresse_valide("https://exemple.mg/doc.pdf")[0] is True
    assert adresse_valide("http://exemple.mg")[0] is True
    assert adresse_valide("")[0] is True                     # champ facultatif
    for danger in ("javascript:alert(1)", "file:///etc/passwd", "data:text/html;base64,AAA"):
        assert adresse_valide(danger)[0] is False, danger


def test_type_deduit_de_l_extension(app):
    assert type_depuis_extension("pdf") == "pdf"
    assert type_depuis_extension("PNG") == "image"
    assert type_depuis_extension("mp4") == "video"
    assert type_depuis_extension("mp3") == "audio"
    assert type_depuis_extension("docx") == "document"


# ---------------------------------------------------------------------------
# 2. Ce que voit chaque rôle
# ---------------------------------------------------------------------------
def test_eleve_ne_voit_que_les_ressources_publiees(app):
    _utilisateur("eleve", "user")
    publiee = _ressource("Ressource publiée", "publie")
    cachee = _ressource("Brouillon du professeur", "brouillon")

    client = _connexion(app, "eleve")
    catalogue = client.get("/bibliotheque").get_data(as_text=True)
    assert "Ressource publiée" in catalogue
    assert "Brouillon du professeur" not in catalogue

    # La fiche d'un brouillon reste interdite, même en connaissant son identifiant.
    assert client.get(f"/bibliotheque/{cachee}").status_code == 403
    assert client.get(f"/bibliotheque/{publiee}").status_code == 200


def test_professeur_voit_ses_brouillons_et_le_fondateur_tout(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("chef", "super_admin")
    _ressource("Brouillon professeur", "brouillon", created_by=prof)

    page_prof = _connexion(app, "prof").get("/admin/bibliotheque").get_data(as_text=True)
    assert "Brouillon professeur" in page_prof

    page_chef = _connexion(app, "chef").get("/admin/bibliotheque").get_data(as_text=True)
    assert "Brouillon professeur" in page_chef


def test_acces_anonyme_redirige_vers_la_connexion(app):
    client = app.test_client()
    reponse = client.get("/bibliotheque")
    assert reponse.status_code == 302
    assert "/auth/connexion" in reponse.headers["Location"]


def test_eleve_ne_peut_pas_gerer_la_bibliotheque(app):
    _utilisateur("eleve", "user")
    client = _connexion(app, "eleve")
    assert client.get("/admin/bibliotheque").status_code == 403


# ---------------------------------------------------------------------------
# 3. Dépôt réel par un professeur
# ---------------------------------------------------------------------------
def test_professeur_depose_un_pdf_et_l_eleve_le_telecharge(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("eleve", "user")
    module = _module(prof)

    client = _connexion(app, "prof")
    jeton = _csrf(client)
    reponse = client.post("/admin/bibliotheque/nouveau", data={
        "csrf_token": jeton, "title": "Fiche : les composants", "summary": "Carte mère, CPU, RAM",
        "kind": "pdf", "module_id": str(module.id), "publier": "1",
        "fichier": (io.BytesIO(b"%PDF-1.4 contenu reel"), "fiche.pdf"),
    }, content_type="multipart/form-data")
    assert reponse.status_code == 302

    with app.app_context():
        item = LibraryItem.query.filter_by(title="Fiche : les composants").first()
        assert item is not None
        assert item.status == "publie"
        assert item.file_stored and item.file_size > 0
        assert item.kind == "pdf"
        identifiant = item.id

    # L'élève voit la fiche et récupère le fichier en pièce jointe.
    eleve = _connexion(app, "eleve")
    assert "Fiche : les composants" in eleve.get("/bibliotheque").get_data(as_text=True)

    fichier = eleve.get(f"/bibliotheque/{identifiant}/fichier")
    assert fichier.status_code == 200
    assert "attachment" in fichier.headers["Content-Disposition"]
    assert "fiche.pdf" in fichier.headers["Content-Disposition"]

    # Le compteur de téléchargements reflète un vrai téléchargement.
    with app.app_context():
        assert db.session.get(LibraryItem, identifiant).downloads == 1


def test_formats_dangereux_refuses(app):
    prof = _utilisateur("prof", "admin")
    client = _connexion(app, "prof")
    jeton = _csrf(client)

    for nom in ("piege.svg", "page.html", "script.js"):
        client.post("/admin/bibliotheque/nouveau", data={
            "csrf_token": jeton, "title": f"Tentative {nom}", "kind": "document",
            "publier": "1", "fichier": (io.BytesIO(b"<svg onload=alert(1)>"), nom),
        }, content_type="multipart/form-data")

    with app.app_context():
        assert LibraryItem.query.filter(LibraryItem.title.like("Tentative%")).count() == 0


def test_lien_externe_sans_adresse_est_refuse(app):
    _utilisateur("prof", "admin")
    client = _connexion(app, "prof")
    jeton = _csrf(client)
    client.post("/admin/bibliotheque/nouveau", data={
        "csrf_token": jeton, "title": "Lien vide", "kind": "lien", "publier": "1"})
    with app.app_context():
        assert LibraryItem.query.filter_by(title="Lien vide").count() == 0


def test_lien_javascript_refuse(app):
    _utilisateur("prof", "admin")
    client = _connexion(app, "prof")
    jeton = _csrf(client)
    client.post("/admin/bibliotheque/nouveau", data={
        "csrf_token": jeton, "title": "Lien piege", "kind": "lien",
        "url": "javascript:alert(1)", "publier": "1"})
    with app.app_context():
        assert LibraryItem.query.filter_by(title="Lien piege").count() == 0


# ---------------------------------------------------------------------------
# 4. Publication, droits de suppression, inventaire
# ---------------------------------------------------------------------------
def test_depublier_retire_la_ressource_du_catalogue_eleve(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("eleve", "user")
    identifiant = _ressource("Fiche à retirer", "publie", created_by=prof)

    client = _connexion(app, "prof")
    jeton = _csrf(client, f"/admin/bibliotheque/{identifiant}")
    client.post(f"/admin/bibliotheque/{identifiant}/statut",
                data={"csrf_token": jeton, "action": "depublier"})

    with app.app_context():
        assert db.session.get(LibraryItem, identifiant).status == "brouillon"
    assert "Fiche à retirer" not in _connexion(app, "eleve").get("/bibliotheque").get_data(as_text=True)


def test_seul_le_fondateur_supprime(app):
    prof = _utilisateur("prof", "admin")
    _utilisateur("chef", "super_admin")
    identifiant = _ressource("Fiche supprimable", "publie", created_by=prof)

    client_prof = _connexion(app, "prof")
    jeton = _csrf(client_prof, f"/admin/bibliotheque/{identifiant}")
    client_prof.post(f"/admin/bibliotheque/{identifiant}/supprimer", data={"csrf_token": jeton})
    with app.app_context():
        assert db.session.get(LibraryItem, identifiant) is not None   # toujours là

    client_chef = _connexion(app, "chef")
    jeton = _csrf(client_chef, f"/admin/bibliotheque/{identifiant}")
    client_chef.post(f"/admin/bibliotheque/{identifiant}/supprimer", data={"csrf_token": jeton})
    with app.app_context():
        assert db.session.get(LibraryItem, identifiant) is None


def test_filtres_recherche_et_compteur_reels(app):
    prof = _utilisateur("prof", "admin")
    _ressource("Les bases du tableur", "publie", created_by=prof, tags="tableur, calcul")
    _ressource("Le clavier et la souris", "publie", created_by=prof)

    client = _connexion(app, "prof")
    page = client.get("/bibliotheque?q=tableur").get_data(as_text=True)
    assert "Les bases du tableur" in page
    assert "Le clavier et la souris" not in page


def test_inventaire_csv_avec_bom(app):
    prof = _utilisateur("prof", "admin")
    _ressource("Fiche inventoriée", "publie", created_by=prof)
    client = _connexion(app, "prof")
    reponse = client.get("/admin/bibliotheque/export.csv")
    assert reponse.status_code == 200
    assert reponse.data.startswith(b"\xef\xbb\xbf")
    assert "Fiche inventoriée" in reponse.get_data(as_text=True)
