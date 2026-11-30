# -*- coding: utf-8 -*-
"""V3.6 build 1.005.3 — le système de commentaires de TIC MASTER.

Mission du 1er novembre 2026 :

> « Reconstruire le système de commentaires : compact, repliable, réponses
>   imbriquées comme Facebook, sans limite de profondeur, identification
>   automatique de la personne à qui l'on répond, permissions strictes dans
>   ACTUALITÉS. Ne pas créer une maquette : modifier réellement le code. »

Cette suite vérifie le **serveur** : structure récursive, lots de chargement,
permissions (élève, administrateur, super administrateur) et conservation des
données. L'affichage mobile et les gestes sont couverts par la recette
Playwright décrite dans `docs/V3.6-ACTUALITES.md`.
"""
from __future__ import annotations

import io
import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Notification, Post, PostComment, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER,
    STATUS_ACTIVE, User,
)

CSRF = "X-CSRF-Token"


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


def _user(app, username="miora", role=ROLE_USER):
    with app.app_context():
        u = User(username=username, full_name=username.replace(".", " ").title(),
                 role=role, status=STATUS_ACTIVE, must_change_password=False,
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


def _publier(client, corps="Publication de test"):
    r = client.post("/actualites/publier",
                    data={"body": corps, "kind": "general"},
                    headers={CSRF: _csrf(client)})
    assert r.status_code == 201, r.get_data(as_text=True)[:300]
    return r.get_json()["id"]


def _commenter(client, pid, corps, parent=None):
    charge = {"body": corps}
    if parent is not None:
        charge["parent_id"] = parent
    r = client.post(f"/actualites/{pid}/commenter", json=charge,
                    headers={CSRF: _csrf(client)})
    return r


# ---------------------------------------------------------------------------
# 1 à 4. Structure récursive, sans limite de profondeur
# ---------------------------------------------------------------------------
def test_01_creation_d_un_commentaire(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)

    r = _commenter(client, pid, "Premier commentaire")
    assert r.status_code == 201
    donnees = r.get_json()
    assert donnees["parent_id"] is None and donnees["depth"] == 0
    assert "data-comment=" in donnees["html"]
    assert "data-cmt-reply" in donnees["html"]           # bouton « Répondre » réel
    assert donnees["total"] == 1
    with app.app_context():
        assert PostComment.query.filter_by(post_id=pid).count() == 1


def test_02_reponse_a_un_commentaire(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    racine = _commenter(client, pid, "Question").get_json()["comment"]["id"]

    r = _commenter(client, pid, "Réponse au commentaire", parent=racine)
    assert r.status_code == 201
    assert r.get_json()["comment"]["parent_id"] == racine
    assert r.get_json()["depth"] == 1
    with app.app_context():
        enfant = db.session.get(PostComment, r.get_json()["comment"]["id"])
        assert enfant.parent.id == racine


def test_03_reponse_a_une_reponse(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    racine = _commenter(client, pid, "n1").get_json()["comment"]["id"]
    reponse = _commenter(client, pid, "n2", parent=racine).get_json()["comment"]["id"]

    r = _commenter(client, pid, "n3 — réponse à la réponse", parent=reponse)
    assert r.status_code == 201
    assert r.get_json()["comment"]["parent_id"] == reponse
    assert r.get_json()["depth"] == 2


def test_04_reponse_a_une_sous_reponse_et_profondeur_sans_limite(app):
    """Cinq niveaux exigés par la mission — et bien au-delà."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)

    parent, profondeurs = None, []
    for niveau in range(1, 11):                 # 10 niveaux, aucun plafond
        r = _commenter(client, pid, f"niveau {niveau}", parent=parent)
        assert r.status_code == 201, f"niveau {niveau} refusé"
        donnees = r.get_json()
        profondeurs.append(donnees["depth"])
        assert donnees["comment"]["parent_id"] == parent
        parent = donnees["comment"]["id"]

    assert profondeurs == list(range(10))       # 0,1,2,…,9 : profondeur réelle
    with app.app_context():
        assert PostComment.query.filter_by(post_id=pid).count() == 10


def test_05_le_parent_doit_appartenir_a_la_meme_publication(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    p1 = _publier(client, "Première publication")
    p2 = _publier(client, "Seconde publication")
    c1 = _commenter(client, p1, "commentaire de p1").get_json()["comment"]["id"]

    r = _commenter(client, p2, "réponse croisée", parent=c1)
    assert r.status_code == 404                 # jamais rattaché au mauvais post
    with app.app_context():
        assert PostComment.query.filter_by(post_id=p2).count() == 0


# ---------------------------------------------------------------------------
# 5 et 6. Destinataire automatique, annulation, envoi vide
# ---------------------------------------------------------------------------
def test_06_destinataire_automatique_de_la_reponse(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client, "Voici un exercice.")
    question = _commenter(client, pid, "Je n'ai pas compris.").get_json()["comment"]["id"]

    prof = app.test_client()
    _login(prof, "prof")
    r = _commenter(prof, pid, "Je t'explique.", parent=question)
    assert r.status_code == 201
    commentaire = r.get_json()["comment"]
    assert commentaire["parent_id"] == question          # id réel, jamais un nom saisi
    assert commentaire["author"] == "Prof"

    with app.app_context():
        notifications = Notification.query.filter_by(user_id=User.query.filter_by(
            username="miora").first().id).all()
        textes = " ".join((n.title or "") + " " + (n.body or "") for n in notifications)
        assert "a répondu à votre commentaire" in textes


def test_07_annulation_et_commentaire_vide(app):
    """« Annuler » ne doit jamais rien créer ; un envoi vide est refusé."""
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)

    r = _commenter(client, pid, "   ")
    assert r.status_code == 400
    with app.app_context():
        assert PostComment.query.filter_by(post_id=pid).count() == 0
    # Annuler = aucun appel réseau : la suppression du brouillon ne laisse rien.
    r = _commenter(client, pid, "Commentaire réel")
    assert r.status_code == 201


# ---------------------------------------------------------------------------
# 7 à 9. Affichage compact, chargement progressif, défilement
# ---------------------------------------------------------------------------
def test_08_affichage_compact_deux_commentaires_puis_le_reste(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    for i in range(6):
        _commenter(client, pid, f"commentaire {i + 1}")

    page = client.get("/actualites").get_data(as_text=True)
    bloc = page[page.index(f'data-comments="{pid}"'):]
    bloc = bloc[:bloc.index("</section>")]
    rendus = len(re.findall(r'<article class="act-cmt[ "]', bloc))
    assert rendus == 2, f"{rendus} commentaires rendus d'emblée"
    assert "Voir les 4 autres commentaires" in bloc
    assert f'data-more-comments="{pid}"' in bloc


def test_09_chargement_progressif_des_commentaires(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    for i in range(15):
        _commenter(client, pid, f"commentaire {i + 1}")

    r = client.get(f"/actualites/{pid}/commentaires?offset=2&limite=10")
    assert r.status_code == 200
    donnees = r.get_json()
    assert donnees["total"] == 15
    assert donnees["offset"] == 12
    assert donnees["restants"] == 3
    assert len(re.findall(r'<article class="act-cmt[ "]', donnees["html"])) == 10

    r = client.get(f"/actualites/{pid}/commentaires?offset=12&limite=10")
    assert r.get_json()["restants"] == 0
    assert len(re.findall(r'<article class="act-cmt[ "]', r.get_json()["html"])) == 3


def test_10_developpement_et_reduction_des_reponses(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    racine = _commenter(client, pid, "fil principal").get_json()["comment"]["id"]
    for i in range(7):
        _commenter(client, pid, f"réponse {i + 1}", parent=racine)

    page = client.get("/actualites").get_data(as_text=True)
    assert "Voir 5 réponses" in page             # 7 réponses, 2 visibles
    assert f'data-more-replies="{racine}"' in page

    r = client.get(f"/actualites/commentaire/{racine}/reponses?offset=2&limite=10")
    donnees = r.get_json()
    assert donnees["total"] == 7 and donnees["offset"] == 7 and donnees["restants"] == 0
    assert len(re.findall(r'<article class="act-cmt[ "]', donnees["html"])) == 5


def test_11_le_fil_developpe_defile_verticalement_et_reste_compact(app):
    """La liste développée a sa propre hauteur maximale sur mobile."""
    css = io.open("app/static/css/actualites.css", encoding="utf-8").read()
    bloc = css[css.index("/* ---------- 11. Commentaires"):]
    bloc = bloc[:bloc.index("/* ---------- 12.")]
    assert ".act-cmts-more" in bloc
    assert ".act-kids" in bloc
    # La hauteur limitée vit dans la requête média mobile du fichier.
    assert ".act-cmts-more:not(:empty)" in css
    assert "max-height: min(58vh, 420px)" in css
    assert "overflow-y: auto" in css
    assert "overscroll-behavior: contain" in css
    # Indentation dégressive : la profondeur est plafonnée pour l'affichage.
    assert '.act-cmt[data-depth="6"]' in bloc
    gabarit = io.open("app/templates/actualites/_commentaires.html", encoding="utf-8").read()
    assert 'n.profondeur if n.profondeur < 6 else 6' in gabarit


# ---------------------------------------------------------------------------
# 10 et 11. Modification et suppression de SES propres commentaires
# ---------------------------------------------------------------------------
def test_12_modifier_son_commentaire(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    cid = _commenter(client, pid, "Première version").get_json()["comment"]["id"]

    r = client.post(f"/actualites/commentaire/{cid}/modifier",
                    json={"body": "Version corrigée"}, headers={CSRF: _csrf(client)})
    assert r.status_code == 200
    assert r.get_json()["comment"]["edited"] is True
    assert "Version corrigée" in r.get_json()["html"]
    with app.app_context():
        assert db.session.get(PostComment, cid).body == "Version corrigée"
        assert db.session.get(PostComment, cid).edited_at is not None


def test_13_supprimer_son_commentaire_et_toute_sa_branche(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    pid = _publier(client)
    racine = _commenter(client, pid, "racine").get_json()["comment"]["id"]
    a = _commenter(client, pid, "n2", parent=racine).get_json()["comment"]["id"]
    b = _commenter(client, pid, "n3", parent=a).get_json()["comment"]["id"]
    c = _commenter(client, pid, "n4", parent=b).get_json()["comment"]["id"]
    _commenter(client, pid, "autre branche")

    r = client.post(f"/actualites/commentaire/{racine}/supprimer",
                    json={}, headers={CSRF: _csrf(client)})
    assert r.status_code == 200
    assert r.get_json()["supprimes"] == 4          # racine + 3 descendants
    with app.app_context():
        for identifiant in (racine, a, b, c):
            assert db.session.get(PostComment, identifiant) is None
        assert PostComment.query.filter_by(post_id=pid).count() == 1


# ---------------------------------------------------------------------------
# 12 à 14. Permissions : mêmes droits pour tous dans ACTUALITÉS
# ---------------------------------------------------------------------------
def test_14_un_administrateur_ne_touche_pas_au_contenu_des_autres(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    eleve = app.test_client()
    _login(eleve, "miora")
    pid = _publier(eleve, "Publication d'élève")
    cid = _commenter(eleve, pid, "Commentaire d'élève").get_json()["comment"]["id"]

    prof = app.test_client()
    _login(prof, "prof")
    entetes = {CSRF: _csrf(prof)}
    assert prof.post(f"/actualites/commentaire/{cid}/supprimer", json={},
                     headers=entetes).status_code == 403
    assert prof.post(f"/actualites/commentaire/{cid}/modifier", json={"body": "x"},
                     headers=entetes).status_code == 403
    assert prof.post(f"/actualites/{pid}/supprimer", json={},
                     headers=entetes).status_code == 403
    assert prof.post(f"/actualites/{pid}/modifier", json={"body": "x"},
                     headers=entetes).status_code == 403
    assert prof.post(f"/actualites/{pid}/action", json={"action": "hide"},
                     headers=entetes).status_code == 403
    with app.app_context():
        assert db.session.get(PostComment, cid) is not None
        assert db.session.get(Post, pid).deleted is False


def test_15_le_super_administrateur_aussi_est_limite_dans_actualites(app):
    _user(app, "miora")
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    eleve = app.test_client()
    _login(eleve, "miora")
    pid = _publier(eleve, "Publication d'élève")
    cid = _commenter(eleve, pid, "Commentaire d'élève").get_json()["comment"]["id"]

    root = app.test_client()
    _login(root, "Aupairworld Mada")
    entetes = {CSRF: _csrf(root)}
    assert root.post(f"/actualites/commentaire/{cid}/supprimer", json={},
                     headers=entetes).status_code == 403
    assert root.post(f"/actualites/{pid}/supprimer", json={},
                     headers=entetes).status_code == 403
    assert root.post(f"/actualites/{pid}/modifier", json={"body": "x"},
                     headers=entetes).status_code == 403
    # Le tableau de bord de modération reste accessible… en lecture.
    assert root.get("/actualites/admin").status_code == 200


def test_16_chacun_garde_tous_ses_droits_sur_ses_propres_contenus(app):
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    for identifiant in ("miora", "prof"):
        client = app.test_client()
        _login(client, identifiant)
        entetes = {CSRF: _csrf(client)}
        pid = _publier(client, f"Publication de {identifiant}")
        cid = _commenter(client, pid, "mon commentaire").get_json()["comment"]["id"]
        assert client.post(f"/actualites/commentaire/{cid}/modifier",
                           json={"body": "corrigé"}, headers=entetes).status_code == 200
        assert client.post(f"/actualites/commentaire/{cid}/supprimer",
                           json={}, headers=entetes).status_code == 200
        assert client.post(f"/actualites/{pid}/modifier",
                           json={"body": "ma publication corrigée"},
                           headers=entetes).status_code == 200
        assert client.post(f"/actualites/{pid}/supprimer",
                           json={}, headers=entetes).status_code == 200


def test_17_les_autres_modules_ne_perdent_aucun_droit(app):
    """La restriction ne concerne QUE le module ACTUALITÉS."""
    _user(app, "miora")
    _user(app, "prof", ROLE_ADMIN)
    _user(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)

    prof = app.test_client()
    _login(prof, "prof")
    assert prof.get("/admin/journal").status_code == 403        # journal réservé au fondateur
    assert prof.get("/admin/sauvegardes").status_code == 403
    assert prof.get("/admin/administrateurs").status_code == 403
    assert prof.get("/admin/cours").status_code == 200          # ses cours, oui
    assert prof.get("/admin/progression").status_code == 200

    root = app.test_client()
    _login(root, "Aupairworld Mada")
    assert root.get("/admin/journal").status_code == 200
    assert root.get("/admin/administrateurs").status_code == 200

    eleve = app.test_client()
    _login(eleve, "miora")
    assert eleve.get("/admin/cours").status_code == 403


# ---------------------------------------------------------------------------
# 15. Profil : plus de raccourci « Fil d'actualité »
# ---------------------------------------------------------------------------
def test_18_le_profil_ne_propose_plus_le_fil_d_actualite(app):
    _user(app, "miora")
    client = app.test_client()
    _login(client, "miora")
    page = client.get("/mon-profil").get_data(as_text=True)
    assert 'data-tab-link="fil"' not in page
    assert "onglet-fil" not in page
    assert "Fil d'actualité" not in page
    # Le module, lui, reste entier : les publications sont toujours là.
    fil = client.get("/actualites")
    assert fil.status_code == 200 and "ACTUALITÉS" in fil.get_data(as_text=True).upper()


def test_19_les_donnees_existantes_sont_conservees(app):
    """Un commentaire ancien (sans parent) reste lisible et répondable."""
    _user(app, "miora")
    with app.app_context():
        auteur = User.query.filter_by(username="miora").first()
        post = Post(author_id=auteur.id, body="Ancienne publication", kind="general")
        db.session.add(post)
        db.session.flush()
        ancien = PostComment(post_id=post.id, author_id=auteur.id, body="Ancien commentaire")
        db.session.add(ancien)
        db.session.commit()
        pid, cid = post.id, ancien.id

    client = app.test_client()
    _login(client, "miora")
    page = client.get("/actualites").get_data(as_text=True)
    assert "Ancien commentaire" in page
    r = _commenter(client, pid, "Réponse à l'ancien commentaire", parent=cid)
    assert r.status_code == 201 and r.get_json()["depth"] == 1
