# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.015.0 : la messagerie prend le contenu de la maquette.

Demande : « Transformer le contenu de tous les messages dans tous les membres
(super admin, administrateur, utilisateurs) comme la photo 1, en gardant le
thème de la photo 2 » — c'est-à-dire la structure de la maquette de messagerie
(bandeau de titre, salons en pastilles, colonne « Salons » avec icônes, fil de
bulles avec mini photo, pastille de rôle, heure, accusés) dessinée avec la peau
créative (papier crème, traits d'encre, cartes arrondies, couleurs pastel).

Ces tests protègent quatre choses :
1. la feuille de style contient bien la section 43 et son papier clair ;
2. le gabarit conserve **tous** les identifiants attendus par ``chat.js``
   (aucune fonctionnalité perdue : envoi, fichiers, autocollants, cadeaux,
   messages de classe, transfert, accusés) ;
3. la charge utile JSON porte la pastille de rôle et la mini photo ;
4. la supervision du super administrateur utilise le même dessin.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import Message, User

CSS = Path("app/static/css/app.css")
GABARIT = Path("app/templates/user/messages.html")
SUPERVISION = Path("app/templates/admin/messages.html")
SCRIPT = Path("app/static/js/chat.js")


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


def _compte(app, identifiant: str, role: str = "user") -> User:
    personne = User(username=identifiant, role=role, status="active",
                    first_name=identifiant.capitalize(), last_name="Test",
                    must_change_password=False)
    personne.set_password("MotDePasse2026!")
    db.session.add(personne)
    db.session.commit()
    return personne


def _connecte(app, identifiant: str, mot_de_passe: str = "MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": mot_de_passe})
    return client


# --------------------------------------------------------------------------- #
# 1. La feuille de style
# --------------------------------------------------------------------------- #
def test_la_section_43_existe_et_pose_le_papier_creatif():
    css = CSS.read_text(encoding="utf-8")
    assert "43. MESSAGERIE" in css
    assert ".msgx-hero" in css and ".msgx-tabs" in css
    assert ".msgx-rooms" in css and ".msgx-thread" in css
    # Le papier de la maquette, réservé au thème clair : les univers visuels
    # (`data-event`) et le thème sombre gardent leurs propres couleurs.
    for regle in ('.msgx-hero {', '.msgx-card {', '.msgx .bubble {', '.msgx-input {'):
        assert regle in css, regle
    bloc = css[css.find("43. MESSAGERIE"):]
    assert '[data-theme="light"]:not([data-event]) .msgx {' in bloc


def test_la_bulle_et_la_pastille_de_role_sont_dessinees():
    css = CSS.read_text(encoding="utf-8")
    for selecteur in (".msgx .msg-role", ".msg-role--super_admin", ".msg-role--admin",
                      ".msg-role--user", ".msgx .msg-pic", ".msgx .msg-author",
                      ".msgx-send", ".msgx-emoji-panel", ".msgx-quote"):
        assert selecteur in css, selecteur
    # La bulle reçue est blanche, la bulle envoyée en pêche, toutes deux
    # bordées à l'encre comme sur la maquette.
    assert ".msgx .msg.is-mine .bubble" in css
    assert "border: 2px solid var(--mx-trait)" in css


def test_les_telephones_gardent_la_bande_de_salons():
    css = CSS.read_text(encoding="utf-8")
    assert "@media (max-width: 720px)" in css
    bloc = css[css.find("43.7 Téléphone"):]
    assert ".msgx .chat-rooms.msgx-rooms" in bloc
    assert "overflow-x: auto" in bloc


# --------------------------------------------------------------------------- #
# 2. Le gabarit : la structure de la maquette, toutes les fonctions gardées
# --------------------------------------------------------------------------- #
def test_le_gabarit_suit_la_structure_de_la_maquette():
    html = GABARIT.read_text(encoding="utf-8")
    # Build 1.034.0 — la maquette 1.015.0 est remplacée par la refonte
    # « premium » : mêmes fonctions, nouveaux noms de blocs (`mz-…`).
    for morceau in ('class="mz-list"', 'class="mz-chips"', 'class="mz-chip',
                    'class="mz-search"', 'id="msgx-new"', 'class="mz-chat"',
                    'class="mz-chat-head', 'id="msgx-emoji"', 'class="mz-send"'):
        assert morceau in html, morceau
    # Le bandeau compte les personnes réellement en ligne.
    assert "En ligne · {{ en_ligne_total }}" in html


def test_aucune_fonctionnalite_de_messagerie_n_a_ete_perdue():
    html = GABARIT.read_text(encoding="utf-8")
    for identifiant in ('id="chat"', 'id="chat-body"', 'id="chat-form"', 'id="chat-input"',
                        'id="chat-file"', 'id="chat-plus"', 'id="chat-sheet"',
                        'id="chat-draft"', 'id="chat-draft-x"', 'id="forward-dialog"',
                        'id="forward-target"', 'id="forward-preview"'):
        assert identifiant in html, identifiant
    # Envoi, pièces jointes, autocollants, cadeaux, GIF, messages de classe,
    # réponses en privé, accusés : les blocs historiques restent présents.
    for morceau in ("data-pick=\"image\"", "data-pick=\"file\"", "data-gif=",
                    "data-gift=", "data-sticker=", "mz-locked",
                    'class="mz-badge"', "Répondre au professeur en privé"):
        assert morceau in html, morceau


def test_la_page_des_messages_repond_et_montre_la_nouvelle_mise_en_page(app):
    eleve = _compte(app, "miora")
    prof = _compte(app, "prof", role="admin")
    db.session.add(Message(sender_id=prof.id, room="general", body="Bienvenue sur TIC MASTER !"))
    db.session.commit()

    client = _connecte(app, "miora")
    reponse = client.get("/messages")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    # Build 1.034.0 — structure premium : liste + fil, avec les mêmes repères.
    assert "mz--liste" in page and "mz-list" in page and "mz-thread" in page
    assert "Communiquez avec vos utilisateurs" in page
    assert "Salon général" in page and "Tous les membres" in page
    # Le rôle de l'élève n'est jamais modifiable depuis cette page.
    assert "/admin" not in page or "Administration" in page


def test_la_supervision_du_super_administrateur_est_habillee(app):
    patron = _compte(app, "patron", role="super_admin")
    eleve = _compte(app, "sakshi")
    db.session.add(Message(sender_id=eleve.id, room="general", body="Bonjour tout le monde"))
    db.session.commit()

    client = _connecte(app, "patron")
    reponse = client.get("/admin/messages-utilisateurs")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    assert "msgx-cell-user" in page and "msgx-quote" in page
    assert "msg-role--user" in page
    assert "Bonjour tout le monde" in page


# --------------------------------------------------------------------------- #
# 3. La charge utile : rôle, photo, présence
# --------------------------------------------------------------------------- #
def test_chaque_message_porte_le_role_et_la_photo_de_son_auteur(app):
    from app.blueprints.social import _message_payload

    prof = _compte(app, "prof", role="admin")
    eleve = _compte(app, "sakshi")
    message = Message(sender_id=prof.id, room="general", body="Bonjour")
    db.session.add(message)
    db.session.commit()

    with app.test_request_context("/messages"):
        charge = _message_payload(message, eleve)
    assert charge["sender"]["role"] == "admin"
    assert charge["sender"]["role_label"] == "Admin"
    assert charge["sender"]["avatar"] == ""          # pas de photo : initiales
    assert charge["sender"]["online"] in (True, False)

    prof.avatar_filename = "photo.png"
    db.session.commit()
    with app.test_request_context("/messages"):
        charge = _message_payload(message, eleve)
    assert charge["sender"]["avatar"].endswith("/avatar/photo.png")


def test_le_script_affiche_la_pastille_de_role_et_la_mini_photo():
    js = SCRIPT.read_text(encoding="utf-8")
    assert "ROLE_ICONS" in js and "crown" in js and "shield" in js
    assert "function roleChip" in js and "function userPhoto" in js
    assert "msg-role" in js and "msg-pic" in js
    # La recherche de salon et le nuancier d'emojis sont réels (pas décoratifs).
    assert "msgx-q" in js and "msgx-noresult" in js
    assert "msgx-emoji-panel" in js and "data-emoji" in js


# --------------------------------------------------------------------------- #
# 4. Rien d'autre ne bouge
# --------------------------------------------------------------------------- #
def test_les_autres_ecrans_ne_sont_pas_touches(app):
    client = app.test_client()
    for chemin in ("/", "/decouvrir", "/a-propos", "/sante", "/auth/connexion"):
        assert client.get(chemin).status_code == 200, chemin


def test_le_jeton_mauve_existe_dans_les_deux_themes():
    css = CSS.read_text(encoding="utf-8")
    assert css.count("--cr-mauve:") == 2, "un jeton par thème (sombre et clair)"
