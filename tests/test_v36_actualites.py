# -*- coding: utf-8 -*-
"""V3.6 — ACTUALITÉS : le réseau social éducatif de TIC MASTER.

Demande du fondateur (31/10/2026) :

> « Ajoute un espace communautaire inspiré de l'expérience utilisateur de
>   Facebook, avec une identité originale TIC MASTER… Je ne veux pas une
>   maquette : tout doit être réellement fonctionnel. »

Cette suite couvre ce qui a été **réellement** construit :

1. le fil paginé et ses filtres (Tout, Récent, Populaires, Pédagogie, Annonces) ;
2. la publication de textes, plusieurs images, vidéos, documents et liens ;
3. les huit réactions, les commentaires, les réponses, la modification ;
4. les partages (fil, salon, message privé, lien) et leurs permissions ;
5. les stories de 24 h et le suivi des vues ;
6. les signalements et l'espace « Gestion des actualités » ;
7. les notifications réelles et la sécurité (CSRF, XSS, fichiers, droits).
"""
from __future__ import annotations

import base64
import io
import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    CommentReaction, Notification, Post, PostBlock, PostComment, PostMedia, PostReaction,
    PostReport, PostShare, Story, StoryView, User, utcnow,
    REACTION_KINDS, REACTION_UI, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE,
)

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)
PDF = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
       b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
       b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 300 200]>>endobj\n"
       b"trailer<</Root 1 0 R>>\n%%EOF")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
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


def _user(app, username="miora", role=ROLE_USER, niveau="Terminale", groupe=1):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status=STATUS_ACTIVE, must_change_password=False,
                 study_level=niveau, class_group=groupe)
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


# ---------------------------------------------------------------------------
# 1. Le fil et la navigation
# ---------------------------------------------------------------------------
def test_page_actualites_et_navigation(app):
    _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()

    assert client.get("/actualites").status_code == 302      # non connecté → connexion

    _login(client, "miora")
    page = client.get("/actualites")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    # Build 1.005.2 : le titre est « Actualités » (le style capitales du
    # build précédent est abandonné au profit d'un vrai titre de fil).
    for attendu in ("Actualités", "Quoi de neuf dans la communauté", "act-stories",
                    "act-composer", "act-feed", "Annonces officielles"):
        assert attendu in html
    # Les cinq filtres demandés sont présents (« Pour vous » remplace « Tout »).
    for filtre in ("Pour vous", "Récent", "Populaires", "Pédagogie", "Annonces"):
        assert filtre in html
    # L'onglet Messages existant n'a pas été remplacé.
    assert "Messages" in html

    client.get("/auth/deconnexion")
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    admin_page = client.get("/actualites/admin")
    assert admin_page.status_code == 200
    assert "Gestion des actualités" in admin_page.get_data(as_text=True)


def test_admin_reserve_a_lequipe(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    assert client.get("/actualites/admin").status_code == 403
    client.get("/auth/deconnexion")
    _login(client, "prof")
    assert client.get("/actualites/admin").status_code == 200


# ---------------------------------------------------------------------------
# 2. Publication
# ---------------------------------------------------------------------------
def test_publier_texte_image_video_document_lien(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")

    r = _publier(client, body="Cours de TIC", kind="pedagogie",
                 files=[(io.BytesIO(PNG), "a.png"), (io.BytesIO(PNG), "b.png")])
    assert r.status_code == 201
    pid = r.get_json()["id"]

    with app.app_context():
        post = db.session.get(Post, pid)
        assert post.kind == "pedagogie"
        assert len(post.media) == 2
        assert {m.kind for m in post.media} == {"image"}

    r = _publier(client, body="Fiche", files=(io.BytesIO(PDF), "fiche.pdf"))
    assert r.status_code == 201
    with app.app_context():
        assert db.session.get(Post, r.get_json()["id"]).media[0].kind == "document"

    r = _publier(client, body="Voir le site", link="ticmaster.onrender.com")
    assert r.status_code == 201
    with app.app_context():
        lien = db.session.get(Post, r.get_json()["id"]).media[0]
        assert lien.kind == "link" and lien.url.startswith("https://")


def test_publication_vide_refusee_et_annonce_reservee(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    client = app.test_client()
    _login(client, "miora")

    assert _publier(client, body="", kind="general").status_code == 400
    # Un élève ne peut pas publier une annonce officielle : le type est corrigé.
    r = _publier(client, body="Fausse annonce", kind="annonce")
    assert r.status_code == 201
    with app.app_context():
        assert db.session.get(Post, r.get_json()["id"]).kind == "pedagogie"

    client.get("/auth/deconnexion")
    _login(client, "prof")
    r = _publier(client, body="Annonce du professeur", kind="annonce")
    with app.app_context():
        assert db.session.get(Post, r.get_json()["id"]).kind == "annonce"


def test_xss_neutralise(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    r = _publier(client, body='<script>alert("x")</script>Bonjour <b>tout</b> le monde')
    assert r.status_code == 201
    with app.app_context():
        corps = db.session.get(Post, r.get_json()["id"]).body
    assert "<" not in corps and "script" not in corps.lower()
    assert "Bonjour" in corps


def test_fichiers_invalides_refuses(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")

    r = _publier(client, body="", files=(io.BytesIO(b"<?php system($_GET['x']); ?>"), "photo.png"))
    assert r.status_code == 400                       # signature d'image absente

    r = _publier(client, body="", files=(io.BytesIO(b"MZ..."), "virus.exe"))
    assert r.status_code == 400                       # extension non prise en charge


# ---------------------------------------------------------------------------
# 3. Réactions, commentaires, réponses
# ---------------------------------------------------------------------------
def test_sept_reactions_et_toggle(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Réagissez !").get_json()["id"]

    # Build 1.005.8 : les sept réactions demandées, dans cet ordre.
    assert REACTION_UI == ("like", "love", "haha", "sad", "wow", "bravo", "angry")
    assert set(REACTION_UI) == {"like", "love", "haha", "sad", "wow", "bravo", "angry"}
    for kind in REACTION_UI:
        r = client.post(f"/actualites/{pid}/reagir", json={"kind": kind},
                        headers={"X-CSRF-Token": _csrf(client)})
        assert r.status_code == 200
    assert client.post(f"/actualites/{pid}/reagir", json={"kind": "inconnu"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 400

    with app.app_context():
        assert PostReaction.query.filter_by(post_id=pid).count() == 1   # une seule par personne

    # Recliquer sur la même réaction la retire (le dernier essai était « angry »).
    r = client.post(f"/actualites/{pid}/reagir", json={"kind": REACTION_UI[-1]},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.get_json()["current"] == "" and r.get_json()["total"] == 0

    # Une ancienne réaction (« party ») reste utilisable : elle remplace, puis se retire.
    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "party"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.get_json()["current"] == "party"
    r = client.post(f"/actualites/{pid}/reagir", json={"kind": "party"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.get_json()["current"] == "" and r.get_json()["total"] == 0

    # Les variantes historiques restent acceptées : aucune donnée n'est perdue.
    for ancien in ("love", "haha", "fist", "party", "angry", "sad", "wow", "bravo"):
        assert ancien in REACTION_KINDS


def test_reaction_du_fil_existant_intacte(app):
    """Le fil du tableau de bord (/api/posts) continue de fonctionner."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    assert client.get("/api/posts").status_code == 200
    r = client.post("/api/posts", data={"body": "Ancien fil"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code in (200, 201)
    pid = r.get_json().get("id") or r.get_json().get("post", {}).get("id")
    if pid:
        assert client.post(f"/api/posts/{pid}/react", json={"kind": "love"},
                           headers={"X-CSRF-Token": _csrf(client)}).status_code == 200


def test_commentaires_reponses_modification_suppression(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Question ouverte").get_json()["id"]

    r = client.post(f"/actualites/{pid}/commenter", json={"body": "Première idée"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 201
    cid = r.get_json()["comment"]["id"]
    assert "data-cmt-reply" in r.get_json()["html"]

    r = client.post(f"/actualites/{pid}/commenter",
                    json={"body": "Je complète", "parent_id": cid},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 201
    assert r.get_json()["comment"]["parent_id"] == cid

    r = client.post(f"/actualites/commentaire/{cid}/modifier",
                    json={"body": "Première idée (corrigée)"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 200 and r.get_json()["comment"]["edited"] is True

    r = client.post(f"/actualites/commentaire/{cid}/reagir", json={"kind": "bravo"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 200
    with app.app_context():
        assert CommentReaction.query.filter_by(comment_id=cid).count() == 1

    # Un autre membre ne peut pas modifier le commentaire d'autrui.
    client.get("/auth/deconnexion")
    _login(client, "prof")
    assert client.post(f"/actualites/commentaire/{cid}/modifier",
                       json={"body": "Je change tout"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 403
    # … et, depuis le build 1.005.3, ne peut PAS le supprimer non plus :
    # dans ACTUALITÉS, un administrateur n'a aucun droit sur le contenu d'autrui.
    assert client.post(f"/actualites/commentaire/{cid}/supprimer", json={},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 403
    with app.app_context():
        assert db.session.get(PostComment, cid) is not None
    # L'auteur, lui, supprime son commentaire (et ses réponses avec).
    client.get("/auth/deconnexion")
    _login(client, "miora")
    assert client.post(f"/actualites/commentaire/{cid}/supprimer", json={},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 200
    with app.app_context():
        assert db.session.get(PostComment, cid) is None


# ---------------------------------------------------------------------------
# 4. Partages
# ---------------------------------------------------------------------------
def test_partages_fil_salon_message_lien(app):
    auteur = _user(app, "miora")
    _user(app, "tahina", ROLE_USER)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="À partager").get_json()["id"]
    jeton = {"X-CSRF-Token": _csrf(client)}

    assert client.post(f"/actualites/{pid}/partager", json={"target": "fil", "note": "Génial"},
                       headers=jeton).status_code == 200
    assert client.post(f"/actualites/{pid}/partager", json={"target": "salon", "ref": "general"},
                       headers=jeton).status_code == 200
    r = client.post(f"/actualites/{pid}/partager", json={"target": "lien"}, headers=jeton)
    assert r.status_code == 200 and r.get_json()["url"].endswith(f"#post-{pid}")

    with app.app_context():
        cibles = {s.target for s in PostShare.query.filter_by(post_id=pid)}
        assert {"fil", "salon", "lien"} <= cibles
        # Le repartage crée une vraie publication dans le fil.
        assert Post.query.filter_by(author_id=auteur).count() == 2

    # Partage vers une personne de sa classe : autorisé.
    with app.app_context():
        tahina = User.query.filter_by(username="tahina").first().id
    r = client.post(f"/actualites/{pid}/partager",
                    json={"target": "message", "ref": str(tahina)}, headers=jeton)
    assert r.status_code == 200


def test_partage_message_respecte_les_permissions(app):
    _user(app, "miora", ROLE_USER, "Terminale", 1)
    _user(app, "koto", ROLE_USER, "Sixième", 2)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Privé").get_json()["id"]
    with app.app_context():
        autre = User.query.filter_by(username="koto").first().id
    r = client.post(f"/actualites/{pid}/partager",
                    json={"target": "message", "ref": str(autre)},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 403        # même règle que la messagerie (classe différente)


# ---------------------------------------------------------------------------
# 5. Signalements et modération
# ---------------------------------------------------------------------------
def test_signalement_et_traitement(app):
    _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Contenu douteux").get_json()["id"]

    r = client.post(f"/actualites/{pid}/signaler", json={"reason": "spam", "details": "publicité"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 200
    # Deuxième signalement du même membre : pas de doublon.
    client.post(f"/actualites/{pid}/signaler", json={"reason": "spam"},
                headers={"X-CSRF-Token": _csrf(client)})
    with app.app_context():
        assert PostReport.query.filter_by(post_id=pid).count() == 1
        assert Notification.query.filter_by(kind="signalement").count() >= 1

    client.get("/auth/deconnexion")
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    page = client.get("/actualites/admin").get_data(as_text=True)
    assert "Signalements" in page
    with app.app_context():
        rid = PostReport.query.first().id
    r = client.post(f"/actualites/admin/signalement/{rid}/traiter",
                    data={"csrf_token": _csrf(client)}, follow_redirects=False)
    assert r.status_code == 302
    with app.app_context():
        assert db.session.get(PostReport, rid).status == "traite"


def test_epingler_masquer_supprimer(app):
    """Build 1.005.3 : ces actions n'appartiennent qu'à l'auteur du contenu."""
    _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="À modérer").get_json()["id"]
    jeton = lambda: {"X-CSRF-Token": _csrf(client)}

    # L'auteur épingle, masque puis supprime sa propre publication.
    assert client.post(f"/actualites/{pid}/action", json={"action": "pin"},
                       headers=jeton()).get_json()["pinned"] is True
    assert client.post(f"/actualites/{pid}/action", json={"action": "hide"},
                       headers=jeton()).get_json()["hidden"] is True

    # Une publication masquée disparaît du fil.
    assert f'data-post="{pid}"' not in client.get("/actualites").get_data(as_text=True)

    # Le super administrateur n'a plus aucun droit sur ce contenu.
    client.get("/auth/deconnexion")
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    assert client.post(f"/actualites/{pid}/action", json={"action": "pin"},
                       headers=jeton()).status_code == 403
    assert client.post(f"/actualites/admin/{pid}/supprimer",
                       data={"csrf_token": _csrf(client), "reason": "Test"},
                       follow_redirects=False).status_code == 403

    client.get("/auth/deconnexion")
    _login(client, "miora")
    client.post(f"/actualites/{pid}/supprimer", json={},
                headers={"X-CSRF-Token": _csrf(client)})
    with app.app_context():
        assert db.session.get(Post, pid).deleted is True


def test_suspension_de_publication(app):
    auteur = _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    r = client.post(f"/actualites/admin/bloquer/{auteur}",
                    data={"csrf_token": _csrf(client), "hours": "2", "reason": "Spam"},
                    follow_redirects=False)
    assert r.status_code == 302

    client.get("/auth/deconnexion")
    _login(client, "miora")
    r = _publier(client, body="Je ne dois pas passer")
    assert r.status_code == 403
    assert "suspendu" in r.get_json()["error"]
    r = client.post("/actualites/stories", data={"file": (io.BytesIO(PNG), "s.png")},
                    headers={"X-CSRF-Token": _csrf(client)}, content_type="multipart/form-data")
    assert r.status_code == 403

    client.get("/auth/deconnexion")
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    with app.app_context():
        bid = PostBlock.query.first().id
    client.post(f"/actualites/admin/debloquer/{bid}", data={"csrf_token": _csrf(client)})

    client.get("/auth/deconnexion")
    _login(client, "miora")
    assert _publier(client, body="De nouveau autorisé").status_code == 201


def test_annonce_officielle_notifiee(app):
    _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = app.test_client()
    _login(client, "Aupairworld Mada", "MotDePasse2026!")
    r = client.post("/actualites/admin/annonce",
                    data={"csrf_token": _csrf(client), "title": "Reprise",
                          "body": "Les cours reprennent lundi."}, follow_redirects=False)
    assert r.status_code == 302
    with app.app_context():
        annonce = Post.query.filter_by(kind="annonce").first()
        assert annonce is not None and annonce.pinned is True
        assert Notification.query.filter_by(kind="annonce").count() >= 1


# ---------------------------------------------------------------------------
# 6. Stories
# ---------------------------------------------------------------------------
def test_stories_creation_vue_expiration(app):
    _user(app, "miora")
    _user(app, "tahina", ROLE_USER)
    client = app.test_client()
    _login(client, "miora")
    r = client.post("/actualites/stories",
                    data={"file": (io.BytesIO(PNG), "story.png"), "caption": "Bonjour"},
                    headers={"X-CSRF-Token": _csrf(client)},
                    content_type="multipart/form-data")
    assert r.status_code == 201
    sid = r.get_json()["id"]

    with app.app_context():
        story = db.session.get(Story, sid)
        assert story.is_alive() is True
        assert (story.expires_at - story.created_at).total_seconds() > 23 * 3600

    assert client.get(f"/actualites/stories/{sid}").status_code == 200
    assert client.post(f"/actualites/stories/{sid}/vue", json={},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 200
    with app.app_context():
        assert StoryView.query.filter_by(story_id=sid).count() == 1

    # Une story de 25 h n'est plus servie.
    with app.app_context():
        story = db.session.get(Story, sid)
        story.expires_at = utcnow().replace(year=utcnow().year - 1)
        db.session.commit()
    assert client.get(f"/actualites/stories/{sid}").status_code == 404


# ---------------------------------------------------------------------------
# 7. Filtres, pagination, recherche
# ---------------------------------------------------------------------------
def test_filtres_pagination_recherche(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    for i in range(9):
        _publier(client, body=f"Publication numéro {i}", kind="pedagogie")
    general = _publier(client, body="Annonce importante", kind="general").get_json()["id"]

    page1 = client.get("/actualites").get_data(as_text=True)
    assert page1.count('id="post-') == 8                 # PAGE_SIZE

    data = client.get("/actualites/api/fil?filtre=tout&page=2").get_json()
    assert data["ok"] is True and data["count"] >= 1

    pedagogie = client.get("/actualites?filtre=pedagogie").get_data(as_text=True)
    assert f'id="post-{general}"' not in pedagogie         # la publication générale est exclue
    assert pedagogie.count('id="post-') == 8               # une page complète de pédagogie

    recherche = client.get("/actualites?q=num%C3%A9ro%207").get_data(as_text=True)
    assert recherche.count('id="post-') == 1
    assert "Publication numéro 7" in recherche

    assert client.get("/actualites?filtre=populaires").status_code == 200
    assert client.get("/actualites?filtre=recent").status_code == 200


# ---------------------------------------------------------------------------
# 8. Notifications et sécurité
# ---------------------------------------------------------------------------
def test_notifications_des_interactions(app):
    auteur = _user(app, "miora")
    _user(app, "tahina", ROLE_USER)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Publication suivie").get_json()["id"]

    client.get("/auth/deconnexion")
    _login(client, "tahina")
    jeton = {"X-CSRF-Token": _csrf(client)}
    client.post(f"/actualites/{pid}/reagir", json={"kind": "love"}, headers=jeton)
    client.post(f"/actualites/{pid}/commenter", json={"body": "Bravo"}, headers=jeton)
    client.post(f"/actualites/{pid}/partager", json={"target": "lien"}, headers=jeton)

    with app.app_context():
        kinds = {n.kind for n in Notification.query.filter_by(user_id=auteur)}
        assert {"reaction", "commentaire"} <= kinds
        # Jamais de notification pour soi-même.
        assert Notification.query.filter_by(user_id=User.query.filter_by(
            username="tahina").first().id).count() == 0


def test_csrf_obligatoire(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    r = client.post("/actualites/publier", data={"body": "Sans jeton"},
                    content_type="multipart/form-data")
    assert r.status_code == 400


def test_medias_proteges(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    r = _publier(client, body="Photo", files=(io.BytesIO(PNG), "p.png"))
    with app.app_context():
        mid = db.session.get(Post, r.get_json()["id"]).media[0].id
    assert client.get(f"/actualites/media/{mid}").status_code == 200
    client.get("/auth/deconnexion")
    assert client.get(f"/actualites/media/{mid}").status_code == 302     # connexion exigée
    assert client.get("/actualites/media/99999").status_code in (302, 404)


def test_pas_de_regression_sur_les_pages_existantes(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    for chemin in ("/espace", "/cours", "/messages", "/mon-profil", "/resultats"):
        assert client.get(chemin).status_code in (200, 302)

def test_modification_et_nouveautes(app):
    """Modifier sa publication, et compter les nouveautés sans recharger."""
    _user(app, "miora")
    _user(app, "tahina", ROLE_USER)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, body="Texte d'origine").get_json()["id"]

    r = client.post(f"/actualites/{pid}/modifier", json={"body": "Texte corrigé"},
                    headers={"X-CSRF-Token": _csrf(client)})
    assert r.status_code == 200 and r.get_json()["edited"] is True
    with app.app_context():
        post = db.session.get(Post, pid)
        assert post.body == "Texte corrigé" and post.edited_at is not None

    # Un autre membre ne modifie pas la publication d'autrui.
    client.get("/auth/deconnexion")
    _login(client, "tahina")
    assert client.post(f"/actualites/{pid}/modifier", json={"body": "Piratage"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 403
    # … mais peut la signaler.
    assert client.post(f"/actualites/{pid}/signaler", json={"reason": "hors_sujet"},
                       headers={"X-CSRF-Token": _csrf(client)}).status_code == 200

    # Le compteur de nouveautés du fil répond.
    data = client.get("/actualites/api/nouveautes?depuis=3600").get_json()
    assert data["ok"] is True and data["nouveaux"] >= 1
