# -*- coding: utf-8 -*-
"""V3.3 build 03 — Rectifications de la messagerie et du tiroir.

Demandes du fondateur (31 octobre 2026) :

1. « Dans l'utilisateur ; élèves en ligne n'est pas dans la bonne emplacement.
   Met la dans la tiroir en bas de la message dans communauté et en haut de
   l'annonce. »
2. « Dans la message privé, on peut joindre des fichiers et des images, on peut
   aussi envoyer des gifts. Mais dans le salon Général on ne peut pas joindre un
   fichier ou gift, mais on peut envoyer des autocollants. »
3. « Dans Super Admin : Il y a 2 À propos : il faut que tu efface, supprimé
   définitivement l'onglet A propos dans le tiroir du super admin. »
4. Précision sur la taille : « 2 Mo à 10 Mo. Quand il y a supérieur à 5 Mo
   effacer définitivement après 1h. »

Ce fichier vérifie les règles **côté serveur** (le navigateur ne décide de rien).
"""
from __future__ import annotations

import io

import pytest

from app import create_app
from app.extensions import db
from app.models import Message, User, utcnow
from datetime import timedelta


@pytest.fixture()
def w_app():
    app = create_app("testing")
    app.config.update(MESSAGE_ATTACHMENT_MAX_MB=10)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _user(app, username, full_name="", role="user", level="Terminale", groupe=1):
    with app.app_context():
        personne = User(username=username, full_name=full_name or username,
                        role=role, status="active", must_change_password=False,
                        study_level=level, class_group=groupe)
        personne.set_password("MotDePasse2026!")
        db.session.add(personne)
        db.session.commit()
        return personne.id


def _csrf(client):
    page = client.get("/auth/connexion").get_data(as_text=True)
    marqueur = 'name="csrf_token" value="'
    debut = page.find(marqueur) + len(marqueur)
    return page[debut:page.find('"', debut)]


def _csrf_page(page_html: str) -> str:
    marqueur = 'name="csrf_token" value="'
    debut = page_html.find(marqueur) + len(marqueur)
    return page_html[debut:page_html.find('"', debut)] if debut > len(marqueur) - 1 else ""


def _connexion(app, identifiant):
    """Ouvre la session puis renvoie un jeton CSRF valable pour cette session."""
    client = app.test_client()
    client.post("/auth/connexion",
                data={"csrf_token": _csrf(client), "identifier": identifiant,
                      "password": "MotDePasse2026!"})
    page = client.get("/messages").get_data(as_text=True)
    return client, _csrf_page(page)


def _png(taille: int = 400) -> bytes:
    """Petit PNG valide (signature réelle) suivi de remplissage."""
    signature = (b"\x89PNG\r\n\x1a\n" + b"\x00" * 40)
    return signature + b"\x00" * max(0, taille - len(signature))


def _dm(a: int, b: int) -> str:
    return f"dm:{min(a, b)}:{max(a, b)}"


# --------------------------------------------------------------------------- #
# 1. Le tiroir : « Élèves en ligne » entre Messages et Annonces
# --------------------------------------------------------------------------- #
def test_lelèves_en_ligne_est_entre_messages_et_annonces(w_app):
    _user(w_app, "miora")
    client, _ = _connexion(w_app, "miora")
    page = client.get("/espace").get_data(as_text=True)

    assert "Élèves en ligne" in page
    position_messages = page.find("Messages<")
    if position_messages == -1:
        position_messages = page.find("> Messages")
    position_eleves = page.find("Élèves en ligne")
    position_annonces = page.find("Annonces")
    assert -1 < position_messages < position_eleves < position_annonces


def test_lelibelle_est_eleves_en_ligne_pour_le_personnel(w_app):
    _user(w_app, "chef", full_name="Chef", role="super_admin")
    client, _ = _connexion(w_app, "chef")
    page = client.get("/admin/").get_data(as_text=True)
    assert "Élèves en ligne" in page
    assert "Utilisateurs en ligne</a>" not in page


def test_un_seul_a_propos_dans_le_tiroir_du_super_admin(w_app):
    _user(w_app, "chef", full_name="Chef", role="super_admin")
    client, _ = _connexion(w_app, "chef")
    page = client.get("/admin/").get_data(as_text=True)
    assert page.count("À-propos") == 1
    # la page publique reste accessible par le lien du pied de page et l'URL
    assert client.get("/a-propos").status_code == 200


def test_le_professeur_garde_son_a_propos(w_app):
    _user(w_app, "prof", full_name="Prof", role="admin")
    client, _ = _connexion(w_app, "prof")
    page = client.get("/admin/").get_data(as_text=True)
    assert "À-propos" in page


# --------------------------------------------------------------------------- #
# 2. Salon général : autocollants seulement
# --------------------------------------------------------------------------- #
def test_autocollant_accepte_dans_le_salon_general(w_app):
    _user(w_app, "miora")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": "general", "sticker": "bravo"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 201, r.get_json()
    data = r.get_json()["message"]
    assert data["sticker"]["emoji"] == "\U0001F44F"
    assert data["attachment"] is None


def test_autocollant_inconnu_refuse(w_app):
    _user(w_app, "miora")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": "general", "sticker": "licorne"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 400


def test_fichier_refuse_dans_le_salon_general(w_app):
    _user(w_app, "miora")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages",
                    data={"room": "general", "attachment": (io.BytesIO(_png()), "photo.png")},
                    headers={"X-CSRF-Token": jeton},
                    content_type="multipart/form-data")
    assert r.status_code == 403
    assert "salon général" in r.get_json()["error"]


def test_cadeau_refuse_dans_le_salon_general(w_app):
    _user(w_app, "miora")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": "general", "gift": "coeur-or"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403
    assert "privé" in r.get_json()["error"]


def test_gif_refuse_dans_le_salon_general(w_app):
    _user(w_app, "miora")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": "general", "gif": "bravo"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403


def test_autocollant_refuse_en_message_prive(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": _dm(a, b), "sticker": "bravo"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 403
    assert "salon général" in r.get_json()["error"]


# --------------------------------------------------------------------------- #
# 3. Messages privés : image, fichier, GIF, cadeau
# --------------------------------------------------------------------------- #
def test_image_acceptee_en_message_prive(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages",
                    data={"room": _dm(a, b), "body": "Regarde",
                          "attachment": (io.BytesIO(_png(2048)), "photo.png")},
                    headers={"X-CSRF-Token": jeton},
                    content_type="multipart/form-data")
    assert r.status_code == 201, r.get_json()
    piece = r.get_json()["message"]["attachment"]
    assert piece["kind"] == "image"
    assert piece["name"] == "photo.png"
    assert piece["ttl_minutes"] == 0
    assert piece["url"]


def test_le_destinataire_telecharge_la_piece_jointe(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "attachment": (io.BytesIO(_png()), "photo.png")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    identifiant = envoi.get_json()["message"]["id"]

    autre, _ = _connexion(w_app, "tahina")
    telechargement = autre.get(f"/messages/{identifiant}/piece-jointe")
    assert telechargement.status_code == 200
    assert telechargement.headers["Content-Type"].startswith("image/png")


def test_un_eleve_dune_autre_classe_ne_telecharge_pas(w_app):
    a = _user(w_app, "miora", level="Terminale", groupe=1)
    b = _user(w_app, "tahina", level="Terminale", groupe=1)
    _user(w_app, "fanja", level="6ème", groupe=2)
    client, jeton = _connexion(w_app, "miora")
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "attachment": (io.BytesIO(_png()), "photo.png")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    identifiant = envoi.get_json()["message"]["id"]

    intrus, _ = _connexion(w_app, "fanja")
    assert intrus.get(f"/messages/{identifiant}/piece-jointe").status_code in (403, 404)


def test_fichier_pdf_accepte_et_servi_en_telechargement(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    pdf = b"%PDF-1.4\n" + b"0" * 500
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "attachment": (io.BytesIO(pdf), "cours.pdf")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    assert envoi.status_code == 201
    piece = envoi.get_json()["message"]["attachment"]
    assert piece["kind"] == "fichier"
    reponse = client.get(piece["url"])
    assert reponse.status_code == 200
    assert "attachment" in reponse.headers.get("Content-Disposition", "")


def test_extension_interdite_refusee(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages",
                    data={"room": _dm(a, b), "attachment": (io.BytesIO(b"<?php echo 1; ?>"), "pirate.php")},
                    headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    assert r.status_code == 400
    assert "Format non autorisé" in r.get_json()["error"]


def test_faux_png_refuse(w_app):
    """Un .php renommé en .png ne passe pas : la signature est contrôlée."""
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages",
                    data={"room": _dm(a, b), "attachment": (io.BytesIO(b"<?php echo 1; ?>"), "photo.png")},
                    headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    assert r.status_code == 400


def test_gros_fichier_refuse_au_dela_de_10_mo(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    gros = b"%PDF-1.4\n" + b"0" * (10 * 1024 * 1024 + 10)
    r = client.post("/api/messages",
                    data={"room": _dm(a, b), "attachment": (io.BytesIO(gros), "gros.pdf")},
                    headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    assert r.status_code == 400
    assert "trop lourd" in r.get_json()["error"]


def test_gif_accepte_en_message_prive(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": _dm(a, b), "gif": "bravo"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 201, r.get_json()
    message = r.get_json()["message"]
    assert message["attachment"]["kind"] == "gif"
    assert message["gif"] and message["gif"].endswith("/img/gifs/bravo.gif")


def test_cadeau_accepte_en_message_prive(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    r = client.post("/api/messages", json={"room": _dm(a, b), "gift": "medaille-or"},
                    headers={"X-CSRF-Token": jeton})
    assert r.status_code == 201, r.get_json()
    cadeau = r.get_json()["message"]["gift"]
    assert cadeau["label"] == "Médaille d'or"
    assert cadeau["emoji"]


def test_gros_fichier_efface_apres_une_heure(w_app):
    """Au-delà de 5 Mo : la pièce jointe est effacée définitivement après 1 h."""
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    lourd = _png(6 * 1024 * 1024)
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "body": "Gros fichier",
                              "attachment": (io.BytesIO(lourd), "gros.png")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    assert envoi.status_code == 201, envoi.get_json()
    message = envoi.get_json()["message"]
    assert message["attachment"]["ttl_minutes"] == 60

    # une heure plus tard, au prochain chargement de la messagerie
    with w_app.app_context():
        ligne = db.session.get(Message, message["id"])
        ligne.attachment_expires_at = utcnow() - timedelta(minutes=1)
        db.session.commit()

    client.get("/api/messages?room=" + _dm(a, b).replace(":", "%3A"))
    with w_app.app_context():
        ligne = db.session.get(Message, message["id"])
        assert ligne.attachment_data is None          # octets effacés définitivement
        assert ligne.body == "Gros fichier"           # le message reste lisible
        assert ligne.attachment_name == "gros.png"

    vue = client.get("/api/messages?room=" + _dm(a, b).replace(":", "%3A")).get_json()
    piece = [m for m in vue["messages"] if m["id"] == message["id"]][0]["attachment"]
    assert piece["expired"] is True and piece["url"] is None


def test_un_fichier_ordinaire_n_expire_pas(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "attachment": (io.BytesIO(_png(1024)), "photo.png")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    with w_app.app_context():
        ligne = db.session.get(Message, envoi.get_json()["message"]["id"])
        assert ligne.attachment_expires_at is None


def test_une_piece_jointe_effacee_repond_410(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, jeton = _connexion(w_app, "miora")
    envoi = client.post("/api/messages",
                        data={"room": _dm(a, b), "attachment": (io.BytesIO(_png()), "photo.png")},
                        headers={"X-CSRF-Token": jeton}, content_type="multipart/form-data")
    identifiant = envoi.get_json()["message"]["id"]
    with w_app.app_context():
        ligne = db.session.get(Message, identifiant)
        ligne.attachment_expires_at = utcnow() - timedelta(minutes=1)
        db.session.commit()
    assert client.get(f"/messages/{identifiant}/piece-jointe").status_code == 410


# --------------------------------------------------------------------------- #
# 4. L'écran propose les bons outils selon la conversation
# --------------------------------------------------------------------------- #
def test_le_salon_general_ne_propose_que_les_autocollants(w_app):
    _user(w_app, "miora")
    client, _ = _connexion(w_app, "miora")
    page = client.get("/messages?room=general").get_data(as_text=True)
    assert 'data-sticker="bravo"' in page
    assert 'data-gift=' not in page
    assert 'data-pick="file"' not in page
    assert "autocollants seulement" in page


def test_la_conversation_privee_propose_tout(w_app):
    a = _user(w_app, "miora")
    b = _user(w_app, "tahina")
    client, _ = _connexion(w_app, "miora")
    page = client.get(f"/messages?room={_dm(a, b)}").get_data(as_text=True)
    assert 'data-pick="image"' in page
    assert 'data-pick="file"' in page
    assert 'data-gift="coeur-or"' in page
    assert 'data-gif="bravo"' in page
    assert 'data-sticker=' not in page


def test_la_bibliotheque_de_gifs_existe(w_app):
    """Les GIF sont livrés avec l'application : aucun appel réseau."""
    from pathlib import Path
    dossier = Path(w_app.root_path) / "static" / "img" / "gifs"
    fichiers = sorted(p.name for p in dossier.glob("*.gif"))
    assert len(fichiers) == 8
    assert "bravo.gif" in fichiers
    assert all((dossier / nom).stat().st_size > 20_000 for nom in fichiers)


def test_la_feuille_de_style_porte_les_nouveaux_blocs(w_app):
    client = w_app.test_client()
    feuille = client.get("/static/css/app.css").get_data(as_text=True)
    for regle in (".chat-plus", ".chat-sheet", ".chat-sticker-grid", ".bubble-attachment",
                  ".bubble-gift", ".chat-gif-grid"):
        assert regle in feuille, regle
