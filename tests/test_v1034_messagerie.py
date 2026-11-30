# -*- coding: utf-8 -*-
"""Build 1.034.0 — onglet Message « premium ».

Ce que ces tests protègent :

1. **Indicateur de frappe** : nouvelle table `message_typing`, route
   `/api/messages/frappe`, et le `GET /api/messages` porte les noms.
2. **Non-lus** : table `message_typing` mise à part, le total renvoyé par
   `/api/messages/non-lus` correspond aux messages réellement non lus.
3. **Vue téléphone décidée par le serveur** : `/messages` seul = liste,
   `/messages?room=…` = conversation (et la classe `.mz--fil` / `.mz--liste`).
4. **Robustesse des curseurs** : `after` / `before` négatifs ou illisibles ne
   renvoient plus le début de l'historique.
5. **Noms de pièces jointes** : jamais de chemin (`../etc/passwd.txt`).
6. **Pas de doublon dans la liste** : une personne déjà en conversation privée
   n'apparaît pas une seconde fois dans « Ma classe ».
7. **Rien n'a été supprimé** : autocollants, GIF, cadeaux, pièces jointes,
   réactions, transferts, accusés, salons de classe, modération.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
GABARIT = RACINE / "app" / "templates" / "user" / "messages.html"
CSS = RACINE / "app" / "static" / "css" / "app.css"
JS = RACINE / "app" / "static" / "js" / "chat.js"
SOCIAL = RACINE / "app" / "blueprints" / "social.py"
ATTACHMENTS = RACINE / "app" / "attachments.py"


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    """Application de test sur une base SQLite temporaire (jamais la prod)."""
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1034_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for nom in ("alice", "bob", "carol"):
            compte = User(username=nom, full_name=nom.title(), email=f"{nom}@t.local",
                          role="user", status="active", must_change_password=False)
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        yield application
        db.session.remove()
        db.drop_all()


def _compte(nom):
    from app.models import User
    return User.query.filter_by(username=nom).one()


def _connecte(app, nom):
    """Session + jeton CSRF, comme le navigateur (lu dans la session serveur)."""
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": nom,
                                         "password": "MotDePasse2026!"})
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token") or ""
    return client, jeton


# ---------------------------------------------------------------------------
# 1. Indicateur de frappe
# ---------------------------------------------------------------------------
def test_la_table_de_frappe_existe():
    from app.models import MessageTyping
    colonnes = {c.name for c in MessageTyping.__table__.columns}
    assert {"id", "room", "user_id", "updated_at"} <= colonnes
    assert MessageTyping.__tablename__ == "message_typing"


def test_la_frappe_est_enregistree_et_visible_par_les_autres(app):
    from app.extensions import db
    from app.models import Message, MessageTyping

    with app.app_context():
        db.session.add(Message(sender_id=_compte("bob").id, room="general", body="Bonjour"))
        db.session.commit()

    bob, jeton_bob = _connecte(app, "bob")
    signal = bob.post("/api/messages/frappe", json={"room": "general", "csrf_token": jeton_bob})
    assert signal.status_code in (200, 204), signal.get_data(as_text=True)

    alice, _ = _connecte(app, "alice")
    fil = alice.get("/api/messages?room=general", headers={"X-Requested-With": "XMLHttpRequest"})
    assert fil.status_code == 200
    noms = fil.get_json().get("typing")
    assert isinstance(noms, list) and any("Bob" in nom for nom in noms), noms

    with app.app_context():
        assert MessageTyping.query.count() >= 1


def test_la_frappe_n_est_pas_renvoyee_a_son_auteur(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        db.session.add(Message(sender_id=_compte("alice").id, room="general", body="Bonjour"))
        db.session.commit()

    bob, jeton_bob = _connecte(app, "bob")
    bob.post("/api/messages/frappe", json={"room": "general", "csrf_token": jeton_bob})

    fil = bob.get("/api/messages?room=general", headers={"X-Requested-With": "XMLHttpRequest"})
    assert not fil.get_json().get("typing"), "on ne s'annonce pas soi-même en train d'écrire"


# ---------------------------------------------------------------------------
# 2. Non-lus
# ---------------------------------------------------------------------------
def test_le_total_de_non_lus_compte_les_messages_recus(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        alice, bob = _compte("alice"), _compte("bob")
        prive = f"dm:{min(alice.id, bob.id)}:{max(alice.id, bob.id)}"
        for texte in ("Un", "Deux", "Trois"):
            db.session.add(Message(sender_id=bob.id, room=prive, recipient_id=alice.id, body=texte))
        db.session.commit()

    client, _ = _connecte(app, "alice")
    reponse = client.get("/api/messages/non-lus")
    assert reponse.status_code == 200
    corps = reponse.get_json()
    assert corps["ok"] is True
    assert corps["total"] >= 3


def test_lire_la_conversation_fait_tomber_le_compteur(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        alice, bob = _compte("alice"), _compte("bob")
        prive = f"dm:{min(alice.id, bob.id)}:{max(alice.id, bob.id)}"
        db.session.add(Message(sender_id=bob.id, room=prive, recipient_id=alice.id, body="Coucou"))
        db.session.commit()

    client, _ = _connecte(app, "alice")
    avant = client.get("/api/messages/non-lus").get_json()["total"]
    client.get(f"/api/messages?room={prive}", headers={"X-Requested-With": "XMLHttpRequest"})
    apres = client.get("/api/messages/non-lus").get_json()["total"]
    assert apres < avant, (avant, apres)


# ---------------------------------------------------------------------------
# 3. Vue téléphone décidée par le serveur
# ---------------------------------------------------------------------------
def test_la_liste_et_la_conversation_sont_deux_vues(app):
    client, _ = _connecte(app, "alice")

    liste = client.get("/messages").get_data(as_text=True)
    assert "mz--liste" in liste
    assert 'class="mz mz--liste"' in liste or "mz mz--liste" in liste

    fil = client.get("/messages?room=general").get_data(as_text=True)
    assert "mz--fil" in fil


def test_le_bouton_retour_ramene_a_la_liste():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert "mz-back" in gabarit
    assert "url_for('social.messages')" in gabarit


# ---------------------------------------------------------------------------
# 4. Curseurs d'historique bornés
# ---------------------------------------------------------------------------
def test_un_curseur_negatif_ne_renvoie_pas_le_debut_du_salon(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        bob = _compte("bob")
        for numero in range(130):
            db.session.add(Message(sender_id=bob.id, room="general", body=f"Message {numero}"))
        db.session.commit()

    client, _ = _connecte(app, "alice")
    entetes = {"X-Requested-With": "XMLHttpRequest"}
    normal = client.get("/api/messages?room=general&after=0", headers=entetes).get_json()
    negatif = client.get("/api/messages?room=general&after=-5", headers=entetes).get_json()
    texte = client.get("/api/messages?room=general&after=abc", headers=entetes).get_json()
    avant = client.get("/api/messages?room=general&before=-9", headers=entetes).get_json()

    derniers = [m["body"] for m in normal["messages"]]
    for autre in (negatif, texte, avant):
        assert [m["body"] for m in autre["messages"]] == derniers


def test_les_curseurs_sont_borne_dans_le_code():
    code = SOCIAL.read_text(encoding="utf-8")
    assert 'after = max(0, request.args.get("after", type=int) or 0)' in code
    assert 'before = max(0, request.args.get("before", type=int) or 0)' in code


# ---------------------------------------------------------------------------
# 5. Noms de pièces jointes
# ---------------------------------------------------------------------------
def test_un_nom_de_piece_jointe_ne_contient_jamais_de_chemin():
    code = ATTACHMENTS.read_text(encoding="utf-8")
    assert "os.path.basename" in code


def test_le_depot_d_une_piece_jointe_reduit_le_nom_au_fichier(app):
    from app.attachments import store

    class Faux:
        filename = ".././../etc/passwd.txt"

        def read(self):
            return b"contenu de test"

    with app.app_context():
        champs, erreur = store(Faux())
    assert erreur == ""
    assert champs["attachment_name"] == "passwd.txt"
    assert "/" not in champs["attachment_name"] and ".." not in champs["attachment_name"]


# ---------------------------------------------------------------------------
# 6. Pas de doublon dans la liste
# ---------------------------------------------------------------------------
def test_une_personne_en_conversation_n_est_pas_listee_deux_fois(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        alice, bob = _compte("alice"), _compte("bob")
        prive = f"dm:{min(alice.id, bob.id)}:{max(alice.id, bob.id)}"
        db.session.add(Message(sender_id=bob.id, room=prive, recipient_id=alice.id, body="Salut"))
        db.session.commit()

    client, _ = _connecte(app, "alice")
    page = client.get("/messages").get_data(as_text=True)
    bloc = page.split('class="mz-chat"')[0]        # uniquement la colonne de gauche
    assert bloc.count(">Bob<") == 1, "Bob apparaît dans les privés OU dans la classe, pas les deux"


def test_la_liste_est_construite_a_partir_des_conversations():
    code = SOCIAL.read_text(encoding="utf-8")
    assert "deja_en_discussion" in code
    assert 'deja_en_discussion = {c["user"].id for c in conversations if c.get("user")}' in code


# ---------------------------------------------------------------------------
# 7. L'interface premium est bien là, et rien n'a disparu
# ---------------------------------------------------------------------------
def test_les_nouveaux_blocs_sont_dans_le_gabarit():
    gabarit = GABARIT.read_text(encoding="utf-8")
    for morceau in ("mz-composer", "mz-pile", "mz-draft", "mz-reply",
                    "mz-chips", "mz-chip", "mz-search", "mz-back", "msgx-q"):
        assert morceau in gabarit, morceau
    # La pile contient bien les deux bandeaux, l'un après l'autre.
    pile = gabarit.split('id="chat-pile"')[1].split("</div>\n      </div>")[0]
    assert "chat-draft" in pile and "chat-reply" in pile


def test_le_composeur_n_a_plus_les_classes_heritees():
    gabarit = GABARIT.read_text(encoding="utf-8")
    formulaire = re.search(r'<form class="([^"]*)" id="chat-form"', gabarit)
    assert formulaire, "le formulaire du composeur est introuvable"
    classes = formulaire.group(1).split()
    assert "mz-composer" in classes
    for ancienne in ("chat-form", "chat-draft", "chat-sheet", "chat-locked", "chat-plus"):
        assert ancienne not in classes


def test_la_feuille_de_style_neutralise_la_regle_globale_des_champs():
    css = CSS.read_text(encoding="utf-8")
    assert 'input.mz-input[type="text"]' in css or "input.mz-input" in css
    assert ".mz-tab-badge" in css
    assert ".mz-typing" in css
    # Sur tactile, la pastille de réaction n'occupe plus la bulle.
    assert "hover: none" in css and "reaction-add" in css


def test_le_script_porte_les_nouveautes():
    js = JS.read_text(encoding="utf-8")
    for morceau in ("frappeUrl", "nonLusUrl", "signalerFrappe", "afficherFrappe",
                    "rafraichirPastille", "createObjectURL", "revokeObjectURL",
                    "poidsLisible", "is-actions", "mz-typing"):
        assert morceau in js, morceau
    # Une seule logique de recherche : pas de second gestionnaire de #msgx-q.
    assert js.count('querySelector("#msgx-q")') + js.count("getElementById(\"msgx-q\")") <= 2


def test_les_fonctionnalites_existantes_sont_toujours_la():
    gabarit = GABARIT.read_text(encoding="utf-8")
    for identifiant in ("chat-sheet", "chat-jump", "chat-file", "chat-reply",
                        "msgx-emoji", "mz-send"):
        assert identifiant in gabarit, identifiant
    js = JS.read_text(encoding="utf-8")
    for fonction in ("sticker", "gif", "gift", "receipts", "reaction"):
        assert fonction in js, fonction
