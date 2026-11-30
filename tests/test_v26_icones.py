# -*- coding: utf-8 -*-
"""V2.6 — Icônes des matières et des cours : emoji **ou** image envoyée.

Le fondateur choisit dans « Ajout des cours » :

* une icône du jeu SVG de la plateforme (`cpu`, `map`, `book`…) ;
* un **emoji** (🧪, ⚽, 🗺️…) tapé ou cliqué dans le sélecteur ;
* une **image envoyée** depuis la galerie (PNG, JPG, GIF, WEBP · 512 Ko max),
  conservée dans la base et servie par `/icone/matiere/<id>`.

Et il peut **modifier** l'icône d'une matière déjà créée
(`POST /admin/cours/ajouter/<id>/icone`), toujours réservé au SUPER ADMIN.
"""
from __future__ import annotations

import io
import struct
import zlib

import pytest

from app import create_app
from app.extensions import db
from app.icons import MAX_IMAGE_BYTES, clean_emoji, normalize_icon
from app.models import Module, Subject, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER


def png_bytes(width: int = 8, height: int = 8) -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        payload = tag + data
        return struct.pack(">I", len(data)) + payload + struct.pack(
            ">I", zlib.crc32(payload) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes((30, 120, 220)) * width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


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


def _token(client, path="/admin/cours/ajouter"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _fichier(nom: str, donnees: bytes, mime: str = "image/png"):
    """Représentation attendue par le client de test : (flux, nom, type)."""
    return (io.BytesIO(donnees), nom, mime)


def _creer_matiere(client, nom, icon="", fichier=None, token=None):
    """POST du formulaire « Nouvelle matière », avec ou sans image."""
    data = {"csrf_token": token or _token(client), "action": "matiere", "name": nom,
            "description": "Matière de test", "icon": icon}
    if fichier is not None:
        data["icon_file"] = _fichier(*fichier)
    return client.post("/admin/cours/ajouter", data=data,
                       content_type="multipart/form-data", follow_redirects=True)


# --------------------------------------------------------------------------- #
# 1. Logique pure : normalisation et nettoyage
# --------------------------------------------------------------------------- #
def test_normalisation_des_icones():
    assert normalize_icon("cpu") == "cpu"                 # icône du jeu SVG
    assert normalize_icon("🧪") == "🧪"                    # emoji simple
    assert normalize_icon("🗺️") == "🗺️"                   # emoji avec sélecteur de variante
    assert normalize_icon("") == "book"                   # vide → icône par défaut
    assert normalize_icon("<script>alert(1)</script>") == "book"
    assert normalize_icon("Maths") == "book"              # du texte n'est pas un emoji
    assert clean_emoji("⚽") == "⚽"
    assert clean_emoji("abc") == ""
    assert clean_emoji("<b>") == ""


# --------------------------------------------------------------------------- #
# 2. Création d'une matière avec un emoji
# --------------------------------------------------------------------------- #
def test_matiere_creee_avec_un_emoji(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    _creer_matiere(v_client, "Physique-Chimie", icon="🧪")

    with v_app.app_context():
        matiere = Subject.query.filter_by(slug="physique-chimie").first()
        assert matiere is not None
        assert matiere.icon == "🧪"
        assert not matiere.icon_data

    # l'élève voit l'emoji dans les onglets et sur son accueil
    eleve = v_app.test_client()
    _user(v_app, "eleve")
    _connexion(eleve, "eleve")
    page = eleve.get("/exercices").get_data(as_text=True)
    assert "🧪" in page
    assert "Physique-Chimie" in page
    assert "Choisissez vos cours" in eleve.get("/espace").get_data(as_text=True)


def test_emoji_est_echappe_dans_la_page(v_app, v_client):
    """Aucune balise ne peut entrer par le champ icône."""
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    _creer_matiere(v_client, "Test Balise", icon="<img src=x onerror=alert(1)>")

    with v_app.app_context():
        matiere = Subject.query.filter_by(slug="test-balise").first()
        assert matiere.icon == "book"           # saisie refusée, icône par défaut
    page = v_client.get("/admin/cours/ajouter").get_data(as_text=True)
    assert "onerror=alert" not in page


# --------------------------------------------------------------------------- #
# 3. Création avec une image envoyée
# --------------------------------------------------------------------------- #
def test_matiere_creee_avec_une_image(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    fichier = ("icone.png", png_bytes(), "image/png")
    _creer_matiere(v_client, "SVT", icon="", fichier=fichier)

    with v_app.app_context():
        matiere = Subject.query.filter_by(slug="svt").first()
        assert matiere is not None
        assert matiere.icon == "upload"
        assert matiere.icon_mime == "image/png"
        assert matiere.icon_data and matiere.icon_data[:8] == b"\x89PNG\r\n\x1a\n"
        matiere_id = matiere.id

    reponse = v_client.get(f"/icone/matiere/{matiere_id}")
    assert reponse.status_code == 200
    assert reponse.headers["Content-Type"].startswith("image/png")
    assert reponse.data[:4] == b"\x89PNG"


def test_image_invalide_refusee(v_app, v_client):
    """Un fichier renommé en .png mais qui n'est pas une image est refusé."""
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    fichier = ("faux.png", b"<?php echo 'pirate'; ?>", "image/png")
    page = _creer_matiere(v_client, "Faux", icon="", fichier=fichier).get_data(as_text=True)
    assert "pas une image valide" in page
    with v_app.app_context():
        matiere = Subject.query.filter_by(slug="faux").first()
        assert matiere.icon == "book" and not matiere.icon_data


def test_extension_refusee(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    fichier = ("script.php", b"<?php echo 1; ?>", "application/x-php")
    page = _creer_matiere(v_client, "Php", icon="", fichier=fichier).get_data(as_text=True)
    assert "pris en charge" in page          # message échappé dans la page
    with v_app.app_context():
        assert not Subject.query.filter_by(slug="php").first().icon_data


def test_image_trop_lourde_refusee(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    gros = png_bytes() + b"\x00" * (MAX_IMAGE_BYTES + 10)
    fichier = ("gros.png", gros, "image/png")
    page = _creer_matiere(v_client, "Lourd", icon="", fichier=fichier).get_data(as_text=True)
    assert "trop lourde" in page
    with v_app.app_context():
        assert not Subject.query.filter_by(slug="lourd").first().icon_data


# --------------------------------------------------------------------------- #
# 4. Modifier l'icône d'une matière existante
# --------------------------------------------------------------------------- #
def test_modifier_icone_matiere_existante(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    with v_app.app_context():
        tic = Subject.query.filter_by(slug="tic").first()
        assert tic.icon == "cpu"
        tic_id = tic.id

    token = _token(v_client)
    v_client.post(f"/admin/cours/ajouter/{tic_id}/icone",
                  data={"csrf_token": token, "icon": "💻"}, follow_redirects=True)
    with v_app.app_context():
        assert db.session.get(Subject, tic_id).icon == "💻"

    # puis une image, qui remplace l'emoji
    token = _token(v_client)
    v_client.post(f"/admin/cours/ajouter/{tic_id}/icone",
                  data={"csrf_token": token, "icon": "",
                        "icon_file": _fichier("tic.png", png_bytes())},
                  content_type="multipart/form-data", follow_redirects=True)
    with v_app.app_context():
        matiere = db.session.get(Subject, tic_id)
        assert matiere.icon == "upload" and matiere.icon_data
    assert v_client.get(f"/icone/matiere/{tic_id}").status_code == 200

    # retour à une icône simple
    token = _token(v_client)
    v_client.post(f"/admin/cours/ajouter/{tic_id}/icone",
                  data={"csrf_token": token, "icon": "cpu", "icon_reset": "1"},
                  follow_redirects=True)
    with v_app.app_context():
        matiere = db.session.get(Subject, tic_id)
        assert matiere.icon == "cpu" and not matiere.icon_data
    assert v_client.get(f"/icone/matiere/{tic_id}").status_code == 404


def test_modifier_icone_reservee_au_fondateur(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _user(v_app, "prof", role=ROLE_ADMIN)
    _user(v_app, "eleve")
    with v_app.app_context():
        tic_id = Subject.query.filter_by(slug="tic").first().id

    for compte in ("prof", "eleve"):
        client = v_app.test_client()
        _connexion(client, compte)
        reponse = client.post(f"/admin/cours/ajouter/{tic_id}/icone",
                              data={"csrf_token": _token(client, "/espace"), "icon": "🔥"},
                              follow_redirects=False)
        assert reponse.status_code == 403, compte
    with v_app.app_context():
        assert db.session.get(Subject, tic_id).icon == "cpu"


# --------------------------------------------------------------------------- #
# 5. Icône d'un cours (module)
# --------------------------------------------------------------------------- #
def test_icone_d_un_cours_modifiable(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    with v_app.app_context():
        module = Module(title="Cours à icône", slug="cours-a-icone", status="published",
                        icon="book-open")
        db.session.add(module)
        db.session.commit()
        module_id = module.id

    _connexion(v_client, "chef")
    token = _token(v_client, f"/admin/modules/{module_id}/modifier")
    reponse = v_client.post(f"/admin/modules/{module_id}/modifier",
                            data={"csrf_token": token, "title": "Cours à icône",
                                  "icon": "📘", "level": "débutant", "status": "published"},
                            follow_redirects=True)
    assert reponse.status_code == 200
    with v_app.app_context():
        assert db.session.get(Module, module_id).icon == "📘"

    # image envoyée pour le cours
    token = _token(v_client, f"/admin/modules/{module_id}/modifier")
    v_client.post(f"/admin/modules/{module_id}/modifier",
                  data={"csrf_token": token, "title": "Cours à icône", "icon": "",
                        "level": "débutant", "status": "published",
                        "icon_file": _fichier("cours.png", png_bytes())},
                  content_type="multipart/form-data", follow_redirects=True)
    with v_app.app_context():
        module = db.session.get(Module, module_id)
        assert module.icon == "upload" and module.icon_data
    assert v_client.get(f"/icone/cours/{module_id}").status_code == 200


# --------------------------------------------------------------------------- #
# 6. Le sélecteur est bien présent dans « Ajout des cours »
# --------------------------------------------------------------------------- #
def test_page_ajout_des_cours_propose_emojis_et_envoi(v_app, v_client):
    _user(v_app, "chef", role=ROLE_SUPER_ADMIN)
    _connexion(v_client, "chef")
    page = v_client.get("/admin/cours/ajouter").get_data(as_text=True)
    assert 'class="emoji-grid"' in page
    assert 'data-emoji="🧪"' in page
    assert 'type="file"' in page and 'name="icon_file"' in page
    assert 'enctype="multipart/form-data"' in page
    assert "Changer l'icône de" in page          # modification d'une matière existante
