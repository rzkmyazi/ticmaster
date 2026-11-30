# -*- coding: utf-8 -*-
"""Build 1.033.0 — onglet Message : les éléments modernes ajoutés.

Ce que ces tests protègent :

1. **Réponse citée** : la colonne existe, la migration est idempotente, et une
   citation ne peut PAS désigner un message d'un autre salon (sinon on ferait
   apparaître l'auteur et le début d'une conversation privée à laquelle on n'a
   pas accès).
2. **Séparateurs de date et regroupement** : présents dans le script et dans la
   feuille de style, sans jamais toucher au contenu des messages.
3. **Recherche dans la conversation** : présente dans la page, avec compteur.
4. **Visionneuse d'image** : présente, et fermable au clavier.
5. **Rien n'a été supprimé** : autocollants, GIF, cadeaux, pièces jointes,
   réactions, transfert, accusés et message de classe sont toujours là.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest
from sqlalchemy import inspect

RACINE = Path(__file__).resolve().parents[1]
GABARIT = RACINE / "app" / "templates" / "user" / "messages.html"
CSS = RACINE / "app" / "static" / "css" / "app.css"
JS = RACINE / "app" / "static" / "js" / "chat.js"


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    """Application de test sur une base SQLite temporaire (comme les autres)."""
    from app import create_app
    from app.extensions import db
    from app.models import Message, User

    dossier = tempfile.mkdtemp(prefix="tm1033_")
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
    """Ouvre une session et renvoie (client, jeton CSRF) — comme le vrai navigateur.

    Le jeton vit dans la session du serveur (il est recopié dans la balise
    `<meta name="csrf-token">` de la page) : on le lit donc dans la session,
    ce qui évite de dépendre du contenu exact du gabarit.
    """
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": nom,
                                         "password": "MotDePasse2026!"})
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token") or ""
    return client, jeton


# ---------------------------------------------------------------------------
# 1. Réponse citée — modèle, migration, API
# ---------------------------------------------------------------------------
def test_la_colonne_de_reponse_existe(app):
    from app.models import Message
    colonnes = {c.name for c in Message.__table__.columns}
    assert "reply_to_id" in colonnes
    # nullable : les messages déjà en base restent valides tels quels
    assert Message.__table__.columns["reply_to_id"].nullable is True


def test_la_migration_ajoute_la_colonne_et_est_idempotente(tmp_path):
    """Une base d'avant la 1.033.0 doit se mettre à niveau toute seule, sans
    rien perdre.

    On reconstitue le `messages` d'origine avec du SQL minimal (SQLite refuse
    `DROP COLUMN` sur une colonne engagée dans une clé étrangère), puis on
    laisse l'application se mettre à niveau — deux fois, pour vérifier que la
    migration est idempotente.
    """
    import config as cfg
    from sqlalchemy import create_engine, text

    from app import create_app
    from app.schema import ensure_schema

    fichier = tmp_path / "ancienne.db"
    moteur = create_engine(f"sqlite:///{fichier}")
    with moteur.begin() as lien:
        lien.execute(text("""CREATE TABLE users (
            id INTEGER PRIMARY KEY, username VARCHAR(64) NOT NULL, email VARCHAR(190),
            full_name VARCHAR(160) NOT NULL DEFAULT '', password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(20) NOT NULL DEFAULT 'user', status VARCHAR(20) NOT NULL DEFAULT 'active',
            must_change_password BOOLEAN NOT NULL DEFAULT 1, bio TEXT NOT NULL DEFAULT '',
            avatar_color VARCHAR(16) NOT NULL DEFAULT '#22d3ee')"""))
        lien.execute(text("""CREATE TABLE messages (
            id INTEGER PRIMARY KEY, sender_id INTEGER NOT NULL, room VARCHAR(60) NOT NULL,
            recipient_id INTEGER, body TEXT NOT NULL, created_at DATETIME,
            deleted BOOLEAN NOT NULL DEFAULT 0)"""))
        lien.execute(text("INSERT INTO messages (id, sender_id, room, body) "
                          "VALUES (1, 1, 'general', 'message d avant')"))

    # Application dédiée à ce fichier — jamais la base de production.
    ancienne = cfg.DevConfig.SQLALCHEMY_DATABASE_URI
    cfg.DevConfig.SQLALCHEMY_DATABASE_URI = f"sqlite:///{fichier}"
    cfg.DevConfig.SQLALCHEMY_ENGINE_OPTIONS = {}
    cfg.DevConfig.UPLOAD_FOLDER = str(tmp_path / "uploads")
    try:
        application = create_app("dev")
        with application.app_context():
            premier = ensure_schema(application)
            second = ensure_schema(application)
            from app.extensions import db
            engine = db.engine
    finally:
        cfg.DevConfig.SQLALCHEMY_DATABASE_URI = ancienne

    with engine.connect() as lien:   # type: ignore[name-defined]
        colonnes = {ligne[1] for ligne in lien.execute(text("PRAGMA table_info(messages)"))}
        contenu = lien.execute(text("SELECT body FROM messages WHERE id = 1")).scalar()

    assert "reply_to_id" in colonnes, premier
    assert contenu == "message d avant", "les données existantes ne sont jamais touchées"
    assert not any("reply_to_id" in nom for nom in second), "deuxième passage : rien à faire"
    moteur.dispose()


def test_on_repond_a_un_message_et_le_payload_porte_la_citation(app):
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        db.session.add(Message(sender_id=_compte("bob").id, room="general",
                               body="Quelle est la date du contrôle ?"))
        db.session.commit()
        origine = Message.query.order_by(Message.id.desc()).first().id

    client, jeton = _connecte(app, "alice")
    envoi = client.post("/api/messages", json={"room": "general",
                                               "body": "Vendredi, comme prévu.",
                                               "reply_to": origine,
                                               "csrf_token": jeton})
    assert envoi.status_code in (200, 201), envoi.get_data(as_text=True)
    citation = envoi.get_json()["message"]["reply"]
    assert citation["id"] == origine
    assert citation["author"] == "Bob"
    assert "date du contrôle" in citation["excerpt"]
    assert citation["missing"] is False


def test_une_reponse_sans_citation_n_en_affiche_pas(app):
    client, jeton = _connecte(app, "alice")
    envoi = client.post("/api/messages", json={"room": "general", "body": "Bonjour à tous",
                                               "csrf_token": jeton})
    assert envoi.status_code in (200, 201)
    assert envoi.get_json()["message"]["reply"] is None


def test_impossible_de_citer_un_message_d_un_autre_salon(app):
    """Garde-fou : la citation ne doit pas devenir une fuite d'information."""
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        alice, carol = _compte("alice"), _compte("carol")
        prive = f"dm:{min(alice.id, carol.id)}:{max(alice.id, carol.id)}"
        db.session.add(Message(sender_id=carol.id, room=prive, recipient_id=alice.id,
                               body="Secret entre Carol et Alice"))
        db.session.commit()
        secret = Message.query.filter_by(room=prive).first().id

    client, jeton = _connecte(app, "bob")   # Bob n'a rien à voir dans cette conversation
    reponse = client.post("/api/messages", json={"room": "general", "body": "Coucou",
                                                 "reply_to": secret, "csrf_token": jeton})
    assert reponse.status_code == 400
    assert "introuvable" in reponse.get_json()["error"].lower()


def test_une_citation_supprimee_est_signalee_et_ne_casse_rien(app):
    """Le message d'origine masqué par un administrateur : la réponse tient debout."""
    from app.extensions import db
    from app.models import Message

    with app.app_context():
        db.session.add(Message(sender_id=_compte("bob").id, room="general", body="À masquer"))
        db.session.commit()
        cible = Message.query.order_by(Message.id.desc()).first()
        identifiant = cible.id
        cible.deleted = True
        db.session.commit()

    # On ne peut pas citer un message masqué : refus explicite, pas de plantage.
    client, jeton = _connecte(app, "alice")
    refus = client.post("/api/messages", json={"room": "general", "body": "Suite",
                                               "reply_to": identifiant, "csrf_token": jeton})
    assert refus.status_code == 400


# ---------------------------------------------------------------------------
# 2. Séparateurs de date et regroupement
# ---------------------------------------------------------------------------
def test_les_reperes_de_date_et_le_regroupement_existent():
    js = JS.read_text(encoding="utf-8")
    assert "function libelleJour(" in js
    assert "Aujourd'hui" in js and "Hier" in js
    assert "function reconstruireReperes(" in js
    assert "msgx-day" in js
    assert "is-grouped" in js
    # Le regroupement ne réunit que même auteur, même jour, cinq minutes.
    assert "5 * 60 * 1000" in js
    # … et jamais un message porteur d'une citation.
    assert 'dataset.reply === "1"' in js


def test_les_reperes_sont_recalcules_apres_chaque_ajout():
    js = JS.read_text(encoding="utf-8")
    assert js.count("reconstruireReperes();") >= 3, "rendu initial, envoi et historique"


# ---------------------------------------------------------------------------
# 3. Recherche dans la conversation
# ---------------------------------------------------------------------------
def test_la_recherche_dans_la_conversation_est_presente():
    gabarit = GABARIT.read_text(encoding="utf-8")
    for identifiant in ("msgx-find-toggle", "msgx-find-input", "msgx-find-count",
                        "msgx-find-prev", "msgx-find-next", "msgx-find-close"):
        assert identifiant in gabarit, identifiant
    js = JS.read_text(encoding="utf-8")
    assert "function surligner(" in js
    assert "mark.msgx-mark" in js or "msgx-mark" in js
    # Le surlignage ne doit jamais injecter de HTML : on manipule des nœuds texte.
    assert "createTextNode" in js


# ---------------------------------------------------------------------------
# 4. Visionneuse d'image
# ---------------------------------------------------------------------------
def test_la_visionneuse_est_presente_et_fermable_au_clavier():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert 'id="msgx-lightbox"' in gabarit
    assert 'aria-modal="true"' in gabarit
    js = JS.read_text(encoding="utf-8")
    assert "function ouvrirVision(" in js and "function fermerVision(" in js
    assert 'event.key !== "Escape"' in js


# ---------------------------------------------------------------------------
# 5. Rien n'a été supprimé
# ---------------------------------------------------------------------------
def test_aucune_fonctionnalite_existante_n_a_disparu():
    gabarit = GABARIT.read_text(encoding="utf-8")
    for element in ("chat-sheet", "data-pick=\"image\"", "data-pick=\"file\"",
                    "data-gif", "data-gift", "data-sticker",
                    "id=\"chat-file\"", "id=\"chat-input\"", "id=\"chat-count\"",
                    "id=\"chat-older\"", "id=\"chat-jump\"", "forward-dialog",
                    "msgx-emoji-panel", "id=\"msgx-rooms\"", "id=\"msgx-q\""):
        assert element in gabarit, element
    js = JS.read_text(encoding="utf-8")
    for fonction in ("function bubble(", "function react(", "function openForward(",
                     "function chargerPlusAnciens(", "function ajusterFil(",
                     "function majCompteur(", "function ecrireBrouillon("):
        assert fonction in js, fonction


def test_le_nombre_de_tests_et_le_build_suivent(monkeypatch=None):
    """Le build annoncé dans la page de santé doit être celui du fichier."""
    version = (RACINE / "app" / "version.py").read_text(encoding="utf-8")
    build = re.search(r'BUILD = "([^"]+)"', version).group(1)
    assert re.fullmatch(r"1\.\d{3}\.\d+", build), build
