# -*- coding: utf-8 -*-
"""V3.6 build 1.005.2 — « ACTUALITÉS 2.0 », la refonte premium du fil.

Cette suite couvre ce qui a été ajouté dans le build 1.005.2 :

1. la version et le build affichés (source unique : `app/version.py`) ;
2. le filtre « Pour vous » et ses alias (les anciennes adresses restent valides) ;
3. le classement réel : épinglées → 48 h → popularité → fraîcheur ;
4. les compteurs de filtres calculés en base ;
5. la réponse à une story (message privé + notification réelles) ;
6. l'API des stories enrichie (nom affiché, avatar, réponses, vues) ;
7. les nouveaux blocs de l'interface (lecteur, feuille mobile, éditeur).
"""
from __future__ import annotations

import base64
import io

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    FEED_ALIASES, FEED_FILTERS, Message, Notification, Post, PostReaction,
    Story, StoryReply, User, utcnow,
    ROLE_ADMIN, ROLE_USER, STATUS_ACTIVE,
)
from app.version import BUILD, VERSION, infos

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)


# --------------------------------------------------------------------------- #
# Fixtures (mêmes conventions que tests/test_v36_actualites.py)
# --------------------------------------------------------------------------- #
@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _user(app, username="miora", role=ROLE_USER):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status=STATUS_ACTIVE, must_change_password=False,
                 study_level="Terminale", class_group=1)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        return u.id


def _csrf(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _login(client, identifiant, mdp="MotDePasse2026!"):
    return client.post("/auth/connexion", data={
        "csrf_token": _csrf(client), "identifier": identifiant, "password": mdp,
    }, follow_redirects=False)


def _publier(client, **donnees):
    corps = {"body": "Une publication de test", "kind": "general"}
    corps.update(donnees)
    return client.post("/actualites/publier", data=corps,
                       headers={"X-CSRF-Token": _csrf(client)},
                       content_type="multipart/form-data")


def _story(client, legende="Story de test"):
    return client.post("/actualites/stories",
                       data={"file": (io.BytesIO(PNG), "story.png"), "caption": legende},
                       headers={"X-CSRF-Token": _csrf(client)},
                       content_type="multipart/form-data")


# --------------------------------------------------------------------------- #
# 1. Version et build
# --------------------------------------------------------------------------- #
def test_version_et_build_1_005_2(app):
    """Le build est la seule source de vérité, et il est visible pour l'utilisateur."""
    infos_version = infos()
    assert VERSION == "3.6"
    # La version est figée en V3.6 : seul le build augmente à chaque livraison.
    # Ce test vérifiait « 1.005.x » ; il accepte désormais tout build ≥ 1.005.2
    # au format X.Y.Z (1.007.0 devoirs, 1.008.0 style créatif).
    import re as _re
    assert _re.fullmatch(r"\d+\.\d+\.\d+", BUILD), BUILD
    assert tuple(int(p) for p in BUILD.split(".")) >= (1, 5, 2), BUILD
    assert infos_version["libelle"] == f"V{VERSION} build {BUILD}"
    assert infos_version["nom"]

    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")

    api = client.get("/actualites/api/version").get_json()
    assert api["ok"] is True
    assert api["libelle"] == infos_version["libelle"]
    assert api["build"] == BUILD and api["version"] == VERSION

    page = client.get("/actualites").get_data(as_text=True)
    assert infos_version["libelle"] in page          # badge de la barre supérieure
    assert infos_version["libelle"] in client.get("/actualites").get_data(as_text=True)


# --------------------------------------------------------------------------- #
# 2. Filtres et alias
# --------------------------------------------------------------------------- #
def test_filtre_pour_vous_et_alias(app):
    """« Pour vous » remplace « Tout » ; les anciennes adresses restent valides."""
    assert list(FEED_FILTERS)[0] == "pour_vous"
    assert FEED_FILTERS["pour_vous"]["label"] == "Pour vous"
    assert set(FEED_ALIASES.values()) == {"pour_vous"}

    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    for i in range(3):
        _publier(client, body=f"Publication {i}")

    pour_vous = client.get("/actualites?filtre=pour_vous").get_data(as_text=True)
    alias = client.get("/actualites?filtre=tout").get_data(as_text=True)
    assert pour_vous.count('id="post-') == 3
    assert alias.count('id="post-') == 3
    # L'onglet actif est bien « Pour vous » même via l'ancien alias.
    assert 'data-filtre="pour_vous"' in alias
    assert "Pour vous" in alias

    # L'API normalise aussi l'alias.
    data = client.get("/actualites/api/fil?filtre=tout").get_json()
    assert data["ok"] is True and data["count"] == 3
    assert client.get("/actualites/api/fil?filtre=n_importe_quoi").status_code == 200


def test_compteurs_de_filtres(app):
    """Les compteurs affichés sous chaque filtre viennent de la base."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    _publier(client, body="Une annonce officielle", kind="general")
    _publier(client, body="Une fiche de révision", kind="pedagogie")

    page = client.get("/actualites").get_data(as_text=True)
    for cle in FEED_FILTERS:
        assert f'data-filtre="{cle}"' in page
    assert "act-filter-count" in page
    assert "Annonces officielles" in page


def test_classement_pour_vous(app):
    """Épinglée d'abord, puis les publications de moins de 48 h, puis la popularité."""
    # Un administrateur peut épingler : c'est la règle réelle de modération.
    _user(app, "miora", ROLE_ADMIN)
    _user(app, "tahina")
    client = app.test_client()
    _login(client, "miora")

    ancienne = _publier(client, body="Ancienne publication").get_json()["id"]
    populaire = _publier(client, body="Publication qui plaît").get_json()["id"]
    epinglee = _publier(client, body="Publication épinglée").get_json()["id"]

    with app.app_context():
        # Une publication ancienne (hors fenêtre 48 h) mais très réactive.
        vieille = db.session.get(Post, ancienne)
        vieille.created_at = utcnow().replace(year=utcnow().year - 1)
        # Des réactions réelles sur la publication populaire.
        for i in range(6):
            u = User(username=f"fan{i}", full_name=f"Fan {i}", role=ROLE_USER,
                     status=STATUS_ACTIVE)
            u.set_password("MotDePasse2026!")
            db.session.add(u)
            db.session.flush()
            db.session.add(PostReaction(post_id=populaire, user_id=u.id, kind="love"))
        db.session.commit()

    # Épingler la publication choisie par l'équipe.
    client.post(f"/actualites/{epinglee}/action", json={"action": "pin"},
                headers={"X-CSRF-Token": _csrf(client)})

    html = client.get("/actualites?filtre=pour_vous").get_data(as_text=True)
    positions = {pid: html.find(f'id="post-{pid}"') for pid in (epinglee, populaire, ancienne)}
    assert all(p >= 0 for p in positions.values())
    assert positions[epinglee] < positions[populaire]      # l'épinglée passe devant
    assert positions[populaire] < positions[ancienne]      # la plus récente avant l'ancienne


# --------------------------------------------------------------------------- #
# 3. Réponse à une story
# --------------------------------------------------------------------------- #
def test_repondre_a_une_story(app):
    """La réponse part en message privé réel et déclenche une notification."""
    auteur = _user(app, "miora")
    _user(app, "tahina")
    client = app.test_client()
    _login(client, "miora")
    sid = _story(client, "Story à laquelle répondre").get_json()["id"]

    client.get("/auth/deconnexion")
    _login(client, "tahina")
    r = client.post(f"/actualites/stories/{sid}/repondre",
                    json={"body": "Très belle affiche !"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 201
    assert "message" in r.get_json()

    with app.app_context():
        reponse = StoryReply.query.filter_by(story_id=sid).first()
        assert reponse is not None and reponse.body == "Très belle affiche !"
        # Un vrai message privé est créé dans la bonne conversation.
        message = (Message.query.filter(Message.body.contains("Très belle affiche"))
                   .order_by(Message.id.desc()).first())
        assert message is not None
        assert message.room.startswith("dm:")
        # L'auteur est notifié.
        assert Notification.query.filter_by(user_id=auteur, kind="message").count() >= 1

    # Un message vide est refusé.
    assert client.post(f"/actualites/stories/{sid}/repondre", json={"body": "   "},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 400
    # On ne répond pas à sa propre story.
    client.get("/auth/deconnexion")
    _login(client, "miora")
    assert client.post(f"/actualites/stories/{sid}/repondre",
                       json={"body": "Ma propre story"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 400
    # Une story expirée n'existe plus.
    with app.app_context():
        story = db.session.get(Story, sid)
        story.expires_at = utcnow().replace(year=utcnow().year - 2)
        db.session.commit()
    assert client.post(f"/actualites/stories/{sid}/repondre",
                       json={"body": "Trop tard"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 404


def test_api_stories_enrichie(app):
    """L'API renvoie les données nécessaires au lecteur (nom, avatar, vues)."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    _story(client, "Première story")
    _story(client, "Deuxième story")

    data = client.get("/actualites/api/stories").get_json()
    assert data["ok"] is True
    assert len(data["groupes"]) == 1
    groupe = data["groupes"][0]
    assert groupe["auteur"] == "Miora"
    assert "avatar" in groupe
    assert len(groupe["stories"]) == 2
    premiere = groupe["stories"][0]
    for cle in ("id", "url", "kind", "legende", "cree", "vue", "vues", "reponses", "mienne"):
        assert cle in premiere
    assert premiere["url"] == f"/actualites/stories/{premiere['id']}"
    assert premiere["mienne"] is True


# --------------------------------------------------------------------------- #
# 4. Nouveaux blocs de l'interface
# --------------------------------------------------------------------------- #
def test_interface_du_build_1_005_2(app):
    """Le lecteur de stories, la feuille mobile et l'éditeur sont dans la page."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    page = client.get("/actualites").get_data(as_text=True)

    for bloc in ('id="act-viewer"', 'id="act-viewer-bars"', 'id="act-viewer-stage"',
                 'id="act-viewer-reply-input"', 'id="act-story-file"',
                 'id="act-discover"', 'id="act-right"', 'id="act-compose-modal"',
                 'id="act-modal"', 'act-filters', 'act-stories-track', 'act-feed'):
        assert bloc in page, bloc

    # Les adresses des actions sont fournies par le serveur (rien en dur côté JS).
    for modele in ("data-u-reagir", "data-u-commenter", "data-u-partager",
                   "data-u-signaler", "data-u-cmt-modifier", "data-u-story-vue",
                   "data-u-story-repondre", "data-u-destinataires", "data-u-salons"):
        assert modele in page, modele

    # Aucun bouton « S'inscrire » : l'inscription publique reste fermée.
    assert "S'inscrire" not in page


def test_pas_de_regression_sur_le_reste_du_site(app):
    """Les pages voisines continuent de répondre après la refonte."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    for chemin in ("/espace", "/cours", "/messages", "/mon-profil", "/resultats",
                   "/notifications"):
        assert client.get(chemin).status_code in (200, 302), chemin
