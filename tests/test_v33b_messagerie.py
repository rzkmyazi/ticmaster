# -*- coding: utf-8 -*-
"""V3.3 build 01 — Messagerie par classe, salon général et réactions.

Demandes du fondateur (30/10/2026) :

> « Ajouter les liste des Élèves enligne dans Utilisateurs, comme avant seule les
>   même classe peuvent envoyer des messages, les autres ne peuvent pas voir.
>   Sauf dans le salon Global que tous le monde peut discuter sans restriction
>   (on peut réagir les message). »
> « Effacer cette information dans le message : "Restez courtois. Tous les
>   messages peuvent être consultés par le super administrateur. Touchez
>   Transférer sous un message pour l'envoyer ailleurs." »

Ce que la suite vérifie :

1. deux élèves de la **même classe** (même niveau + même groupe) discutent ;
2. deux élèves de **classes différentes** ne peuvent ni s'écrire ni se voir
   (messagerie, conversations, « Utilisateurs en ligne ») ;
3. le **personnel** écrit à tout le monde (il doit pouvoir répondre) ;
4. le **salon général** reste ouvert à tous, sans restriction ;
5. la **liste des élèves en ligne** est présente dans la messagerie ;
6. les **réactions** aux messages fonctionnent (ajout, retrait, remplacement,
   comptage, contrôle d'accès) ;
7. la phrase « Restez courtois… » a bien disparu.
"""
from __future__ import annotations

import pytest
from pathlib import Path

from app import create_app
from app.extensions import db
from app.messaging import (
    cle_classe, en_ligne, etiquette_classe, meme_classe, peut_ecrire, personnes_visibles,
)
from app.models import (
    Message, MessageReaction, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER,
)


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username, role=ROLE_USER, level="", groupe=None,
                 password="MotDePasse2026!"):
    with app.app_context():
        u = User(username=username, full_name=username.replace(".", " ").title(),
                 role=role, status="active", must_change_password=False,
                 study_level=level, class_group=groupe)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    import re
    token = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion",
                data={"csrf_token": token, "identifier": identifiant, "password": motdepasse})
    return client


def _csrf(client, path="/messages"):
    import re
    page = client.get(path).get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)


def _texte(reponse) -> str:
    return reponse.get_data(as_text=True).replace("&#39;", "'").replace("&#x27;", "'")


def _monde(app):
    """Deux classes distinctes, un professeur, un fondateur."""
    prof = _utilisateur(app, "prof.tic", ROLE_ADMIN)
    fondateur = _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    a = _utilisateur(app, "miora", ROLE_USER, "Terminale", 1)
    b = _utilisateur(app, "tahina", ROLE_USER, "Terminale", 1)
    c = _utilisateur(app, "nomena", ROLE_USER, "6ème", 2)
    d = _utilisateur(app, "sitraka", ROLE_USER, "Terminale", 3)   # même niveau, autre groupe
    return {"prof": prof, "fondateur": fondateur, "a": a, "b": b, "c": c, "d": d}


def _salon(a: int, b: int) -> str:
    return "dm:" + ":".join(str(i) for i in sorted((a, b)))


# --------------------------------------------------------------------------- #
# 1. La règle de classe
# --------------------------------------------------------------------------- #
def test_deux_eleves_de_meme_classe_peuvent_se_parler(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        a = db.session.get(User, monde["a"])
        b = db.session.get(User, monde["b"])
        assert cle_classe(a) == cle_classe(b) == ("Terminale", 1)
        assert meme_classe(a, b) is True
        assert peut_ecrire(a, b) is True


def test_autre_classe_ou_autre_groupe_interdits(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        a = db.session.get(User, monde["a"])
        for autre in ("c", "d"):                     # autre niveau / autre groupe
            u = db.session.get(User, monde[autre])
            assert meme_classe(a, u) is False
            assert peut_ecrire(a, u) is False


def test_le_personnel_ecrit_a_tout_le_monde(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        prof = db.session.get(User, monde["prof"])
        c = db.session.get(User, monde["c"])
        a = db.session.get(User, monde["a"])
        assert peut_ecrire(prof, c) is True          # le professeur répond à l'élève
        assert peut_ecrire(c, prof) is True          # l'élève répond au professeur
        assert peut_ecrire(a, prof) is True


def test_personnes_visibles_par_un_eleve(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        a = db.session.get(User, monde["a"])
        vus = {u.username for u in personnes_visibles(a)}
        assert vus == {"tahina", "prof.tic", "Aupairworld Mada"}     # sa classe + le personnel
        assert "nomena" not in vus and "sitraka" not in vus


def test_etiquette_de_classe():
    class Faux:
        study_level = "Terminale"
        class_group = 3

    assert etiquette_classe(Faux()) == "Terminale · Groupe 3"
    Faux.class_group = None
    assert etiquette_classe(Faux()) == "Terminale"
    Faux.study_level = ""
    assert etiquette_classe(Faux()) == "Classe non renseignée"


# --------------------------------------------------------------------------- #
# 2. La messagerie applique la règle
# --------------------------------------------------------------------------- #
def test_message_prive_entre_camarades_de_classe(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    r = client.post("/api/messages", json={"room": _salon(monde["a"], monde["b"]),
                                           "body": "Salut Tahina"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 201
    with v_app.app_context():
        assert Message.query.filter_by(body="Salut Tahina").count() == 1


def test_message_prive_refuse_a_une_autre_classe(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    r = client.post("/api/messages", json={"room": _salon(monde["a"], monde["c"]),
                                           "body": "Hors classe"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 403
    assert "classe" in r.get_json()["error"]


def test_conversation_dune_autre_classe_inaccessible(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "miora")
    salon = _salon(monde["a"], monde["c"])
    assert client.get(f"/api/messages?room={salon}").status_code == 403
    # la page retombe sur le salon général au lieu d'ouvrir la conversation
    page = _texte(client.get(f"/messages?room={salon}"))
    assert "Salon général" in page


def test_une_autre_classe_napparait_pas_dans_les_contacts(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    page = _texte(client.get("/messages"))
    assert "Tahina" in page                          # sa classe
    assert "Nomena" not in page                      # 6ème groupe 2
    assert "Sitraka" not in page                     # Terminale mais groupe 3


def test_les_anciennes_conversations_hors_classe_sont_masquees(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        db.session.add(Message(sender_id=monde["a"], room=_salon(monde["a"], monde["c"]),
                               recipient_id=monde["c"], body="Ancien message hors classe"))
        db.session.commit()
    client = _connexion(v_app, "miora")
    assert "Ancien message hors classe" not in _texte(client.get("/messages"))


# --------------------------------------------------------------------------- #
# 3. « Utilisateurs en ligne » : ma classe seulement
# --------------------------------------------------------------------------- #
def test_utilisateurs_en_ligne_limites_a_sa_classe(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    page = _texte(client.get("/utilisateurs-en-ligne"))
    assert "Ma classe" in page and "Terminale · Groupe 1" in page
    assert "Tahina" in page
    assert "Nomena" not in page and "Sitraka" not in page
    assert "/membre/" in page and "Discuter" in page


def test_le_personnel_voit_tout_le_monde(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "prof.tic")
    page = _texte(client.get("/utilisateurs-en-ligne"))
    for prenom in ("Miora", "Tahina", "Nomena", "Sitraka"):
        assert prenom in page
    with v_app.app_context():
        prof = db.session.get(User, monde["prof"])
        # 4 élèves + le fondateur (le professeur ne se voit pas lui-même)
        assert len(personnes_visibles(prof)) == 5


# --------------------------------------------------------------------------- #
# 4. Le salon général reste ouvert à tous
# --------------------------------------------------------------------------- #
def test_salon_general_ouvert_a_toutes_les_classes(v_app):
    _monde(v_app)
    for compte, texte in (("miora", "Bonjour de Terminale 1"),
                          ("nomena", "Bonjour de 6ème 2"),
                          ("sitraka", "Bonjour de Terminale 3")):
        client = _connexion(v_app, compte)
        token = _csrf(client)
        r = client.post("/api/messages", json={"room": "general", "body": texte},
                        headers={"X-CSRF-Token": token})
        assert r.status_code == 201, compte
    client = _connexion(v_app, "nomena")
    lecture = client.get("/api/messages?room=general").get_json()
    corps = {m["body"] for m in lecture["messages"]}
    assert {"Bonjour de Terminale 1", "Bonjour de 6ème 2", "Bonjour de Terminale 3"} <= corps


def test_le_salon_general_affiche_les_reactions_dans_le_gabarit(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    page = _texte(client.get("/messages"))
    assert 'data-react-base="/api/messages"' in page
    # Build 1.034.0 — l'indication est portée par l'action « Réagir » des
    # bulles (visible au survol, au toucher et au clavier).
    script = (Path(__file__).resolve().parents[1] / "app" / "static" / "js" / "chat.js")
    code = script.read_text(encoding="utf-8")
    assert 'actionButton("reaction"' in code and "reaction-add" in code


# --------------------------------------------------------------------------- #
# 5. La phrase supprimée
# --------------------------------------------------------------------------- #
def test_la_phrase_de_courtoisie_est_supprimee(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    page = _texte(client.get("/messages"))
    assert "Restez courtois" not in page
    assert "Touchez Transférer sous un message" not in page


# --------------------------------------------------------------------------- #
# 6. Les réactions aux messages
# --------------------------------------------------------------------------- #
def _message(app, auteur_id, body="Message du salon"):
    with app.app_context():
        m = Message(sender_id=auteur_id, room="general", body=body)
        db.session.add(m)
        db.session.commit()
        return m.id


def test_ajouter_une_reaction(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    r = client.post(f"/api/messages/{msg}/react", json={"kind": "love"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 200
    data = r.get_json()
    assert data["state"] == "ajoutée"
    assert data["reactions"][0]["count"] == 1
    assert data["reactions"][0]["mine"] is True
    assert data["reactions"][0]["emoji"]


def test_recliquer_retire_la_reaction(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    client.post(f"/api/messages/{msg}/react", json={"kind": "love"},
                headers={"X-CSRF-Token": token})
    r = client.post(f"/api/messages/{msg}/react", json={"kind": "love"},
                    headers={"X-CSRF-Token": token})
    assert r.get_json()["state"] == "retirée"
    assert r.get_json()["reactions"] == []
    with v_app.app_context():
        assert MessageReaction.query.count() == 0


def test_une_reaction_remplace_lautre(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    client.post(f"/api/messages/{msg}/react", json={"kind": "love"},
                headers={"X-CSRF-Token": token})
    r = client.post(f"/api/messages/{msg}/react", json={"kind": "haha"},
                    headers={"X-CSRF-Token": token})
    assert r.get_json()["state"] == "changée"
    kinds = [x["kind"] for x in r.get_json()["reactions"]]
    assert kinds == ["haha"]
    with v_app.app_context():
        assert MessageReaction.query.count() == 1      # une seule par personne


def test_deux_eleves_comptent_deux_reactions(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    for compte in ("miora", "nomena"):                 # deux classes différentes
        client = _connexion(v_app, compte)
        token = _csrf(client)
        r = client.post(f"/api/messages/{msg}/react", json={"kind": "fist"},
                        headers={"X-CSRF-Token": token})
        assert r.status_code == 200, compte
    client = _connexion(v_app, "miora")
    lecture = client.get("/api/messages?room=general").get_json()
    message = next(m for m in lecture["messages"] if m["id"] == msg)
    assert message["reactions"][0]["count"] == 2
    assert message["reactions"][0]["mine"] is True


def test_reaction_inconnue_refusee(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    r = client.post(f"/api/messages/{msg}/react", json={"kind": "licorne"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 400


def test_reaction_sur_un_message_dune_autre_classe_refusee(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        m = Message(sender_id=monde["c"], room=_salon(monde["c"], monde["a"]),
                    recipient_id=monde["a"], body="Privé entre autres")
        db.session.add(m)
        db.session.commit()
        msg = m.id
    client = _connexion(v_app, "sitraka")               # ni l'un ni l'autre
    token = _csrf(client)
    r = client.post(f"/api/messages/{msg}/react", json={"kind": "love"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 404


def test_reaction_visible_dans_le_fil_du_salon(v_app):
    monde = _monde(v_app)
    msg = _message(v_app, monde["b"])
    client = _connexion(v_app, "miora")
    token = _csrf(client)
    client.post(f"/api/messages/{msg}/react", json={"kind": "sad"},
                headers={"X-CSRF-Token": token})
    lecture = client.get("/api/messages?room=general").get_json()
    assert str(msg) in lecture["reactions"]
    assert lecture["can_react"] is True


# --------------------------------------------------------------------------- #
# 7. La liste des élèves en ligne dans la messagerie
# --------------------------------------------------------------------------- #
def test_la_liste_des_eleves_en_ligne_est_dans_la_messagerie(v_app):
    """Les personnes connectées sont listées — sans bandeau ni compteur (V3.3 build 04)."""
    monde = _monde(v_app)
    with v_app.app_context():
        from app.models import utcnow
        db.session.get(User, monde["b"]).last_seen_at = utcnow()   # Tahina en ligne
        db.session.commit()
    client = _connexion(v_app, "miora")
    page = _texte(client.get("/messages"))
    assert "Tahina" in page
    assert _salon(monde["a"], monde["b"]) in page.replace("%3A", ":")
    # le bandeau « Élèves en ligne 0 » a été supprimé : plus de conteneur, plus de chiffre
    assert "chat-side-section" not in page
    assert "chat-side-count" not in page


def test_en_ligne_selon_la_fenetre_de_presence(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        from datetime import timedelta
        from app.models import utcnow
        u = db.session.get(User, monde["b"])
        u.last_seen_at = utcnow() - timedelta(minutes=30)
        assert en_ligne(u) is False
        u.last_seen_at = utcnow()
        assert en_ligne(u) is True


# --------------------------------------------------------------------------- #
# 8. Régressions : ce qui fonctionnait doit continuer
# --------------------------------------------------------------------------- #
def test_un_eleve_sans_classe_ecrit_aux_autres_eleves_sans_classe(v_app):
    """Tant que l'administration n'a rien renseigné, la messagerie reste utilisable."""
    _utilisateur(v_app, "sans.classe.a")
    _utilisateur(v_app, "sans.classe.b")
    with v_app.app_context():
        a = User.query.filter_by(username="sans.classe.a").first().id
        b = User.query.filter_by(username="sans.classe.b").first().id
        assert peut_ecrire(db.session.get(User, a), db.session.get(User, b)) is True
    client = _connexion(v_app, "sans.classe.a")
    token = _csrf(client)
    r = client.post("/api/messages", json={"room": _salon(a, b), "body": "Coucou"},
                    headers={"X-CSRF-Token": token})
    assert r.status_code == 201


def test_un_tiers_ne_lit_toujours_pas_un_prive(v_app):
    monde = _monde(v_app)
    client = _connexion(v_app, "sitraka")
    assert client.get(f"/api/messages?room={_salon(monde['a'], monde['b'])}").status_code == 403
