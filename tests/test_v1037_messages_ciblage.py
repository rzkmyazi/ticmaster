# -*- coding: utf-8 -*-
"""Build 1.037.0 — messages de classe : destinataires réels et ciblage.

Demande du fondateur (16/11/2026) :

> « Message de classe — Toute la classe · 1 destinataire. Vérifie impérativement
>   la logique de récupération des élèves et des destinataires… Permettre de
>   sélectionner toute la classe ou certains élèves… Éviter les messages envoyés
>   à des destinataires incorrects… Ne jamais remplacer artificiellement les
>   données réelles par des valeurs fictives. »

Le décompte affiché était **exact** (la base de démonstration ne contient qu'un
élève actif). Ce qui manquait, c'était de savoir **qui** et de pouvoir **cibler**.
Ces tests protègent les deux, plus la confidentialité qui va avec.
"""

from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
SOCIAL = RACINE / "app" / "blueprints" / "social.py"
GABARIT = RACINE / "app" / "templates" / "user" / "messages.html"
JS_PREMIUM = RACINE / "app" / "static" / "js" / "messages_premium.js"
CHAT_JS = RACINE / "app" / "static" / "js" / "chat.js"
MODELS = RACINE / "app" / "models.py"
SCHEMA = RACINE / "app" / "schema.py"


# ---------------------------------------------------------------------------
# Terrain de test : un professeur et QUATRE élèves d'une même classe, plus un
# élève d'une autre classe (pour vérifier qu'on ne peut pas le joindre).
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1037_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        prof = User(username="prof", full_name="M. Rakoto", email="prof@t.local",
                    role="admin", status="active", must_change_password=False)
        prof.set_password("MotDePasse2026!")
        db.session.add(prof)
        for identifiant, nom, niveau, groupe in (
            ("alice", "Alice Andria", "6eme", 1),
            ("bob", "Bob Razafy", "6eme", 1),
            ("carol", "Carol Naivo", "6eme", 1),
            ("dave", "Dave Rasoanaivo", "6eme", 1),
            ("zoe", "Zoé Autre Classe", "5eme", 2),
        ):
            eleve = User(username=identifiant, full_name=nom, email=f"{identifiant}@t.local",
                         role="user", status="active", must_change_password=False,
                         study_level=niveau, class_group=groupe)
            eleve.set_password("MotDePasse2026!")
            db.session.add(eleve)
        db.session.commit()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _connecte(app, identifiant):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _entetes(client):
    page = client.get("/messages").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page)
    entetes = {"X-Requested-With": "XMLHttpRequest"}
    if jeton:
        entetes["X-CSRF-Token"] = jeton.group(1)
    return entetes


def _ids(app):
    from app.models import User
    return {u.username: u.id for u in User.query.all()}


# ---------------------------------------------------------------------------
# 1. Les destinataires affichés sont les vrais inscrits
# ---------------------------------------------------------------------------
def test_la_liste_des_destinataires_est_celle_des_eleves_actifs(app):
    client = _connecte(app, "prof")
    reponse = client.get("/api/messages/destinataires?room=classe:tous")
    assert reponse.status_code == 200
    data = reponse.get_json()
    assert data["ok"] is True
    assert data["type"] == "classe"
    noms = sorted(p["nom"] for p in data["personnes"])
    # Les cinq élèves sont actifs ; « toute la classe » les couvre tous.
    assert "Alice Andria" in noms and "Bob Razafy" in noms
    assert data["total"] == len(data["personnes"]) == 5


def test_le_nombre_affiche_correspond_a_la_liste(app):
    client = _connecte(app, "prof")
    data = client.get("/api/messages/destinataires?room=classe:tous").get_json()
    ids = _ids(app)
    assert ids["alice"] in [p["id"] for p in data["personnes"]]
    assert data["total"] == 5


def test_un_eleve_ne_peut_pas_obtenir_l_annuaire_de_sa_classe(app):
    client = _connecte(app, "alice")
    reponse = client.get("/api/messages/destinataires?room=classe:tous")
    assert reponse.status_code == 403
    assert reponse.get_json()["ok"] is False


def test_les_destinataires_d_un_message_prive_sont_les_deux_participants(app):
    ids = _ids(app)
    client = _connecte(app, "alice")
    room = f"dm:{min(ids['alice'], ids['bob'])}:{max(ids['alice'], ids['bob'])}"
    data = client.get(f"/api/messages/destinataires?room={room}").get_json()
    assert data["ok"] is True and data["type"] == "prive"
    assert data["total"] == 1 and data["personnes"][0]["nom"] == "Bob Razafy"


# ---------------------------------------------------------------------------
# 2. Envoi ciblé
# ---------------------------------------------------------------------------
def test_un_message_cible_n_est_envoye_qu_aux_eleves_choisis(app):
    ids = _ids(app)
    client = _connecte(app, "prof")
    entetes = _entetes(client)
    reponse = client.post("/api/messages", data={
        "room": "classe:tous", "body": "Consigne pour deux élèves",
        "recipients": f"{ids['alice']},{ids['bob']}"}, headers=entetes)
    assert reponse.status_code == 201
    data = reponse.get_json()
    assert data["destinataires"] == 2

    from app.models import Message
    msg = Message.query.filter_by(body="Consigne pour deux élèves").first()
    assert msg.audience == f"{ids['alice']},{ids['bob']}"


def test_seuls_les_eleves_cibles_voient_le_message(app):
    ids = _ids(app)
    prof = _connecte(app, "prof")
    prof.post("/api/messages", data={
        "room": "classe:tous", "body": "Message réservé à Alice",
        "recipients": str(ids["alice"])}, headers=_entetes(prof))

    def voit(ident):
        client = _connecte(app, ident)
        data = client.get("/api/messages?room=classe:tous").get_json()
        return any("réservé à Alice" in m.get("body", "") for m in data["messages"])

    assert voit("alice") is True
    assert voit("bob") is False
    assert voit("carol") is False
    assert voit("prof") is True          # le professeur voit ce qu'il a écrit


def test_un_message_non_cible_reste_visible_par_toute_la_classe(app):
    prof = _connecte(app, "prof")
    prof.post("/api/messages", data={"room": "classe:tous", "body": "Pour tout le monde"},
              headers=_entetes(prof))
    for ident in ("alice", "bob", "dave"):
        client = _connecte(app, ident)
        data = client.get("/api/messages?room=classe:tous").get_json()
        assert any("Pour tout le monde" in m.get("body", "") for m in data["messages"])


# ---------------------------------------------------------------------------
# 3. Sécurité : un identifiant fourni par le navigateur n'est jamais cru
# ---------------------------------------------------------------------------
def test_un_eleve_d_une_autre_classe_ne_peut_pas_etre_ajoute(app):
    ids = _ids(app)
    client = _connecte(app, "prof")
    # « 6Eme » ne contient que les quatre élèves de 6ᵉ : Zoé (5ᵉ) doit être
    # écartée même si son identifiant est envoyé par le navigateur.
    reponse = client.post("/api/messages", data={
        "room": "classe:niveau:6eme", "body": "Tentative hors classe",
        "recipients": f"{ids['alice']},{ids['zoe']}"}, headers=_entetes(client))
    assert reponse.status_code == 201
    from app.models import Message
    msg = Message.query.filter_by(body="Tentative hors classe").first()
    cibles = (msg.audience or "").split(",")
    assert str(ids["zoe"]) not in cibles
    assert msg.audience == str(ids["alice"])


def test_un_identifiant_invente_est_ignore(app):
    ids = _ids(app)
    client = _connecte(app, "prof")
    reponse = client.post("/api/messages", data={
        "room": "classe:tous", "body": "Identifiant inventé",
        "recipients": "999999"}, headers=_entetes(client))
    assert reponse.status_code == 400
    assert reponse.get_json()["ok"] is False


def test_un_eleve_ne_peut_toujours_pas_ecrire_a_la_classe(app):
    client = _connecte(app, "alice")
    reponse = client.post("/api/messages", data={"room": "classe:tous", "body": "Je tente"},
                          headers=_entetes(client))
    assert reponse.status_code == 403


# ---------------------------------------------------------------------------
# 4. Préférences : épingler / sourdine / archiver
# ---------------------------------------------------------------------------
def test_epingler_est_une_preference_personnelle(app):
    client = _connecte(app, "prof")
    entetes = _entetes(client)
    r1 = client.post("/api/messages/prefs", json={"room": "classe:tous", "action": "pin"},
                     headers=entetes)
    assert r1.status_code == 200 and r1.get_json()["pinned"] is True
    # Un second appel retire l'épinglage (bascule), sans supprimer la ligne.
    r2 = client.post("/api/messages/prefs", json={"room": "classe:tous", "action": "pin"},
                     headers=entetes)
    assert r2.get_json()["pinned"] is False
    from app.models import ConversationPref
    assert ConversationPref.query.count() == 1


def test_les_preferences_ne_fuient_pas_d_un_compte_a_l_autre(app):
    prof = _connecte(app, "prof")
    prof.post("/api/messages/prefs", json={"room": "general", "action": "mute"},
              headers=_entetes(prof))
    eleve = _connecte(app, "alice")
    data = eleve.get("/api/messages/prefs").get_json()
    assert "general" not in data["prefs"] or data["prefs"]["general"]["muted"] is False


def test_une_conversation_inaccessible_ne_peut_pas_etre_epinglee(app):
    client = _connecte(app, "alice")
    reponse = client.post("/api/messages/prefs",
                          json={"room": "dm:4:5", "action": "pin"}, headers=_entetes(client))
    assert reponse.status_code == 403


def test_la_sourdine_empeche_la_notification_mais_pas_le_message(app):
    ids = _ids(app)
    # Alice met la classe en sourdine
    alice = _connecte(app, "alice")
    alice.post("/api/messages/prefs", json={"room": "classe:tous", "action": "mute"},
               headers=_entetes(alice))
    prof = _connecte(app, "prof")
    prof.post("/api/messages", data={"room": "classe:tous", "body": "Annonce du jour"},
              headers=_entetes(prof))

    from app.models import Message, Notification
    assert Message.query.filter_by(body="Annonce du jour").count() == 1
    # aucune notification pour Alice, mais bien pour Bob
    notifies = {n.user_id for n in Notification.query.filter(
        Notification.title.like("Message de classe%")).all()}
    assert ids["alice"] not in notifies
    assert ids["bob"] in notifies
    # et le message reste lisible par Alice
    data = alice.get("/api/messages?room=classe:tous").get_json()
    assert any("Annonce du jour" in m.get("body", "") for m in data["messages"])


# ---------------------------------------------------------------------------
# 5. Rendu : la nouvelle interface est bien branchée
# ---------------------------------------------------------------------------
def test_l_entete_propose_les_details_et_le_menu(app):
    client = _connecte(app, "prof")
    html = client.get("/messages?room=classe:tous").get_data(as_text=True)
    assert 'id="mz-info"' in html
    assert 'id="mz-menu"' in html
    for action in ("participants", "mute", "pin", "archive"):
        assert f'data-mz-action="{action}"' in html


def test_le_panneau_liste_les_eleves_reels(app):
    client = _connecte(app, "prof")
    html = client.get("/messages?room=classe:tous").get_data(as_text=True)
    assert 'class="mz-info-check"' in html
    assert "Alice Andria" in html and "Bob Razafy" in html


def test_le_titre_de_classe_n_est_plus_coupe(app):
    client = _connecte(app, "prof")
    html = client.get("/messages?room=classe:tous").get_data(as_text=True)
    # Le titre est le nom de la classe ; la nature du salon est dans le
    # sous-titre, masquable sur téléphone.
    assert "<strong>Toute la classe</strong>" in html
    assert "mz-sub-long" in html


def test_le_module_premium_demande_confirmation_avant_un_envoi_collectif():
    script = JS_PREMIUM.read_text(encoding="utf-8")
    assert "window.mzConfirmer" in script
    assert "window.mzRecipients" in script
    assert "window.mzApresEnvoi" in script
    assert "Envoi à " in script or "Envoyer ce message à " in script


def test_chat_js_transmet_les_destinataires_et_confirme():
    script = CHAT_JS.read_text(encoding="utf-8")
    assert 'donnees.append("recipients"' in script
    assert "charge.recipients = cibles" in script
    assert "window.mzConfirmer" in script


def test_aucun_bouton_inerte_dans_le_menu():
    gabarit = GABARIT.read_text(encoding="utf-8")
    # « Quitter le groupe » n'a pas de sens ici : les salons de classe sont
    # définis par le niveau et le groupe de l'élève, pas par une liste
    # d'inscrits. Le bouton est donc rendu sous `{% if false %}` (jamais).
    assert gabarit.count('data-mz-action="leave"') == 1
    assert "{% if false %}" in gabarit.split('data-mz-action="leave"')[0][-400:]


def test_la_colonne_audience_existe_en_base():
    assert "audience = db.Column" in MODELS.read_text(encoding="utf-8")
    assert '"audience": "VARCHAR(400)"' in SCHEMA.read_text(encoding="utf-8")
