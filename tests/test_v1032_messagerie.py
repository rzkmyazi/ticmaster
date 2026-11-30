# -*- coding: utf-8 -*-
"""Build 1.032.0 — onglet Message : bugs corrigés et améliorations.

Trois bugs mesurés au navigateur et quatre manques comblés :

1. **La touche Entrée ne fonctionnait qu'une fois.** `app.js` désactive le
   bouton de soumission de tous les formulaires pendant 9 s ; la messagerie
   envoyant en Ajax, le bouton restait grisé, et un navigateur refuse alors la
   soumission implicite par Entrée.
2. **Sur téléphone, la zone de saisie était hors écran** (959 px pour 844).
3. **Les messages au-delà des 120 derniers étaient inaccessibles.**
4. Brouillon perdu en changeant de conversation.
5. Aucun repère quand un message arrive pendant qu'on relit plus haut.
6. Aucun avertissement à l'approche des 2 000 caractères.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import Message, User, ROLE_USER

RACINE = Path(__file__).resolve().parents[1]
GABARIT = RACINE / "app" / "templates" / "user" / "messages.html"
SCRIPT = RACINE / "app" / "static" / "js" / "chat.js"
CSS = RACINE / "app" / "static" / "css" / "app.css"
JS = RACINE / "app" / "static" / "js" / "chat.js"


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http", SERVER_NAME=None,
        WTF_CSRF_ENABLED=False, UPLOAD_FOLDER=tempfile.mkdtemp(), TZ_OFFSET=3,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _compte(username: str, niveau: str = "6eme") -> User:
    personne = User(username=username, role=ROLE_USER, status="active",
                    first_name=username, last_name="Test", study_level=niveau,
                    must_change_password=False)
    personne.set_password("MotDePasse2026!")
    db.session.add(personne)
    db.session.commit()
    return personne


def _connecte(app, username: str):
    client = app.test_client()
    page = client.get("/auth/connexion")
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": username,
                                         "password": "MotDePasse2026!"})
    page = client.get("/messages").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    return client, jeton


# ---------------------------------------------------------------------------
# BUG 1 — le formulaire échappe au garde-fou de app.js
# ---------------------------------------------------------------------------
def test_le_formulaire_de_chat_ne_declenche_pas_le_grisage_automatique():
    gabarit = GABARIT.read_text(encoding="utf-8")
    index = gabarit.index('id="chat-form"')
    bloc = gabarit[index - 200:index + 200]
    assert "data-no-loading" in bloc, (
        "sans cet attribut, app.js désactive le bouton 9 s après chaque envoi : "
        "le navigateur refuse alors la soumission par Entrée"
    )


def test_app_js_respecte_bien_cet_attribut():
    """Le mécanisme d'exception doit exister côté app.js, sinon l'attribut ne
    servirait à rien."""
    app_js = (RACINE / "app" / "static" / "js" / "app.js").read_text(encoding="utf-8")
    assert "data-no-loading" in app_js


def test_chat_js_reactive_le_bouton_apres_chaque_envoi():
    script = SCRIPT.read_text(encoding="utf-8")
    assert "function libererBouton" in script
    # appelé dans la chaîne d'envoi, en cas de succès comme d'erreur
    assert script.count("libererBouton()") >= 2


# ---------------------------------------------------------------------------
# BUG 2 — le composeur reste visible sur téléphone
# ---------------------------------------------------------------------------
def test_sur_telephone_le_composeur_reste_visible_au_dessus_de_la_barre():
    """Build 1.036.0 — l'intention de ce test a changé sur demande du fondateur.

    En 1.032.0, le composeur était `position: fixed` à 66 px du bas et le script
    lui calculait une hauteur. Le fondateur a signalé (15/11/2026) que sur son
    téléphone « on ne voit pas la case d'écriture » : toute distance devinée
    finit par être fausse dès que l'en-tête grandit. Depuis 1.036.0, le
    composeur est **dans le flux**, dernier enfant d'une colonne flex qui
    remplit l'écran : il est visible par construction, juste au-dessus des
    onglets, et c'est le fil qui défile.
    """
    css = CSS.read_text(encoding="utf-8")
    bloc = css[css.index("49.8 TÉLÉPHONE"):]
    bloc = bloc[:bloc.index("@media (max-width: 300px)")]
    assert ".mz--fil .mz-composer" in bloc
    assert "position: static" in bloc.split(".mz--fil .mz-composer")[1][:300]
    # Le fil s'arrête au-dessus du composeur : il défile au lieu de passer
    # dessous (mesuré en production en 1.032.0 : dernier message masqué de
    # 137 px).
    assert "overscroll-behavior: contain" in css
    # La hauteur de l'écran et celle des onglets sont mesurées, pas devinées.
    js = JS.read_text(encoding="utf-8")
    assert "function mesurerEcran()" in js
    assert "--mz-tabs-h" in js
    assert "--mz-vh" in js
    # L'ancien calcul de hauteur ne doit plus imposer de valeur au fil.
    assert "body.style.maxHeight = hauteur" not in js


def test_la_page_messages_porte_sa_classe_sur_le_body():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert "{% block body_class %} page-messages{% endblock %}" in gabarit
    base = (RACINE / "app" / "templates" / "base.html").read_text(encoding="utf-8")
    assert "{% block body_class %}" in base


# ---------------------------------------------------------------------------
# BUG 3 — accès aux messages plus anciens
# ---------------------------------------------------------------------------
def test_l_api_sait_remonter_les_messages_plus_anciens(app):
    with app.app_context():
        alice = _compte("alice")
        bob = _compte("bob")
        # Plus de 120 : la fenêtre initiale ne montre que les 120 derniers,
        # il reste donc vraiment de l'historique à remonter.
        for i in range(140):
            db.session.add(Message(sender_id=bob.id, room="general", body=f"Message {i}"))
        db.session.commit()

    client, _ = _connecte(app, "alice")
    premier = client.get("/api/messages?room=general").get_json()
    assert premier["ok"] is True
    ids = [m["id"] for m in premier["messages"]]

    # on demande ce qui précède le plus ancien affiché, en deux fois pour forcer
    suite = client.get(f"/api/messages?room=general&before={min(ids)}").get_json()
    assert suite["ok"] is True
    ids_suite = [m["id"] for m in suite["messages"]]
    assert ids_suite, "des messages plus anciens doivent être renvoyés"
    assert not (set(ids) & set(ids_suite)), "aucun doublon avec la fenêtre courante"
    assert max(ids_suite) < min(ids), "ils doivent précéder la fenêtre courante"


def test_before_ne_permet_pas_de_lire_une_conversation_privee(app):
    with app.app_context():
        alice = _compte("alice")
        bob = _compte("bob")
        carol = _compte("carol", niveau="5eme")
        db.session.add(Message(sender_id=alice.id, room=f"dm:{alice.id}:{bob.id}",
                               recipient_id=bob.id, body="Privé"))
        db.session.commit()

    client, _ = _connecte(app, "carol")
    reponse = client.get("/api/messages?room=dm:1:2&before=999")
    assert reponse.status_code == 403


def test_le_gabarit_propose_le_bouton_des_messages_plus_anciens():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert 'id="chat-older"' in gabarit
    script = SCRIPT.read_text(encoding="utf-8")
    assert "chargerPlusAnciens" in script
    assert "&before=" in script


def test_le_chargement_des_anciens_ne_casse_pas_la_position_de_lecture():
    script = SCRIPT.read_text(encoding="utf-8")
    bloc = script[script.index("function chargerPlusAnciens"):]
    bloc = bloc[:1200]
    assert "hauteurAvant" in bloc and "posAvant" in bloc, (
        "il faut compenser la hauteur ajoutée pour que la vue ne saute pas"
    )


# ---------------------------------------------------------------------------
# Améliorations 4, 5 et 6
# ---------------------------------------------------------------------------
def test_le_brouillon_est_conserve_par_conversation():
    script = SCRIPT.read_text(encoding="utf-8")
    assert "CLE_BROUILLON" in script
    assert "localStorage.setItem" in script and "localStorage.removeItem" in script
    assert "lireBrouillon" in script and "ecrireBrouillon" in script
    # effacé dès que le message part
    bloc = script[script.index("function poser"):][:300]
    assert 'ecrireBrouillon("")' in bloc


def test_un_repere_signale_les_nouveaux_messages():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert 'id="chat-jump"' in gabarit
    script = SCRIPT.read_text(encoding="utf-8")
    assert "function majSaut" in script
    assert "nouveaux += 1" in script


def test_le_compteur_apparait_a_l_approche_de_la_limite():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert 'id="chat-count"' in gabarit
    script = SCRIPT.read_text(encoding="utf-8")
    assert "function majCompteur" in script
    assert "LIMITE = 2000" in script
    assert "0.9" in script, "le compteur ne doit apparaître qu'à 90 % de la limite"


def test_le_serveur_et_le_client_sont_d_accord_sur_la_limite():
    social = (RACINE / "app" / "blueprints" / "social.py").read_text(encoding="utf-8")
    assert "len(body) > 2000" in social
    assert "LIMITE = 2000" in SCRIPT.read_text(encoding="utf-8")
