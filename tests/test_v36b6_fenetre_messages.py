# -*- coding: utf-8 -*-
"""TIC MASTER — fenêtre d'affichage d'un salon de discussion (Aupairworld MADA).

Défaut trouvé pendant la vérification du build 1.005.5, corrigé au build 1.005.6 :

    GET /api/messages?room=<salon>   (premier chargement, sans `after`)

renvoyait les **120 messages les PLUS ANCIENS** du salon
(`order_by(Message.id.asc()).limit(120)`). Tant qu'un salon comptait moins de
120 messages, personne ne pouvait le remarquer. Au-delà, la conversation
s'ouvrait sur son tout début : les messages récents devenaient invisibles
jusqu'à ce que le navigateur les rattrape par des sondages successifs.

Ces tests figent le comportement correct :

* premier chargement → les 120 messages **les plus récents**, en ordre
  chronologique croissant (comme un fil de discussion) ;
* rafraîchissement (`after`) → uniquement les messages postérieurs, dans
  l'ordre ;
* aucun message perdu ni dupliqué à la jonction des deux fenêtres.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app import models as m


@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _compte(username: str = "apprenant") -> m.User:
    u = m.User(username=username, full_name="Élève", role="apprenant",
               status="active", study_level="6ème", must_change_password=False)
    u.set_password("Apprenant2026!")
    db.session.add(u)
    db.session.commit()
    return u


def _client(app, username: str = "apprenant"):
    client = app.test_client()
    html = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": username, "password": "Apprenant2026!"})
    return client


def _salon(app, nombre: int) -> list[int]:
    auteur = _compte()
    ids = []
    for i in range(nombre):
        msg = m.Message(room="general", sender_id=auteur.id, body=f"message {i:03d}")
        db.session.add(msg)
        db.session.commit()
        ids.append(msg.id)
    return ids


def test_01_un_salon_long_s_ouvre_sur_les_messages_recents(app):
    """150 messages : le premier chargement montre les 120 derniers."""
    ids = _salon(app, 150)
    client = _client(app)
    charge = client.get("/api/messages?room=general").get_json()
    corps = [x["body"] for x in charge["messages"]]
    assert len(corps) == 120
    assert "message 149" in corps, "le message le plus récent doit être affiché"
    assert "message 000" not in corps, "le tout début du salon ne doit plus s'imposer"


def test_02_ordre_chronologique_croissant(app):
    """Le fil se lit du plus ancien au plus récent, comme une conversation."""
    _salon(app, 130)
    client = _client(app)
    corps = [x["body"] for x in client.get("/api/messages?room=general").get_json()["messages"]]
    assert corps == sorted(corps), "les messages doivent être dans l'ordre d'envoi"
    assert corps[-1] == "message 129"


def test_03_rafraichissement_ne_renvoie_que_les_nouveaux(app):
    """`after` reste un delta : rien de déjà affiché n'est répété."""
    ids = _salon(app, 20)
    client = _client(app)
    premier = client.get("/api/messages?room=general").get_json()["messages"]
    dernier = premier[-1]["id"]
    auteur = m.User.query.first()
    for i in range(3):
        db.session.add(m.Message(room="general", sender_id=auteur.id, body=f"nouveau {i}"))
    db.session.commit()
    suite = client.get(f"/api/messages?room=general&after={dernier}").get_json()["messages"]
    assert [x["body"] for x in suite] == ["nouveau 0", "nouveau 1", "nouveau 2"]
    assert ids[-1] < suite[0]["id"]


def test_04_aucun_trou_entre_les_deux_fenetres(app):
    """Le dernier message de la première fenêtre précède le premier de la suivante."""
    _salon(app, 140)
    client = _client(app)
    premiere = client.get("/api/messages?room=general").get_json()["messages"]
    seconde = client.get(
        f"/api/messages?room=general&after={premiere[-1]['id']}").get_json()["messages"]
    identifiants = [x["id"] for x in premiere] + [x["id"] for x in seconde]
    assert identifiants == sorted(set(identifiants)), "ni doublon, ni message sauté"
    assert seconde == [], "aucun message ne suit le dernier de la fenêtre"


def test_05_salon_court_inchange(app):
    """Un salon de 5 messages s'affiche exactement comme avant."""
    _salon(app, 5)
    client = _client(app)
    corps = [x["body"] for x in client.get("/api/messages?room=general").get_json()["messages"]]
    assert corps == [f"message {i:03d}" for i in range(5)]
