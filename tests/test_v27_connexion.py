# -*- coding: utf-8 -*-
"""V2.7 — Connexion souple : identifiant, e-mail ou nom complet.

Ce que l'élève a sous les yeux doit suffire :

* son **identifiant** (« apprenant ») ;
* son **adresse e-mail** (« Apprenant@Test.mg ») ;
* son **nom complet** (« Apprenant Test »).

Les majuscules, les accents, les espaces, les points et les tirets ne changent
rien, et l'ordre des mots d'un nom n'a pas d'importance. Le **mot de passe**,
lui, reste exactement le même : c'est le seul élément qui prouve l'identité.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import User, ROLE_ADMIN, ROLE_USER


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _user(app, username, full_name, email=None, role=ROLE_USER, password="MotDePasse2026!"):
    with app.app_context():
        person = User(username=username, full_name=full_name, email=email, role=role,
                      status="active", must_change_password=False)
        person.set_password(password)
        db.session.add(person)
        db.session.commit()
        return person.id


def _csrf(client, path="/auth/connexion"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(app, identifier, password="MotDePasse2026!", path="/auth/connexion"):
    """Tente une connexion avec un client neuf et renvoie la réponse Flask."""
    client = app.test_client()
    return client.post(path, data={"csrf_token": _csrf(client, path),
                                   "identifier": identifier, "password": password})


def _ok(reponse):
    """Une connexion réussie redirige (302) vers l'espace du rôle."""
    return reponse.status_code == 302 and "/auth/connexion" not in reponse.headers.get("Location", "")


# --------------------------------------------------------------------------- #
# 1. Les trois écritures acceptées
# --------------------------------------------------------------------------- #
def test_identifiant_majuscules_ou_minuscules(v_app):
    _user(v_app, "apprenant", "Apprenant Test", email="apprenant@tic.mg")
    for ecriture in ("apprenant", "APPRENANT", "AppRenAnt", "  apprenant  "):
        assert _ok(_connexion(v_app, ecriture)), ecriture


def test_email_majuscules_ou_minuscules(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="Miora.Rakoto@TicMaster.mg")
    for ecriture in ("miora.rakoto@ticmaster.mg", "MIORA.RAKOTO@TICMASTER.MG",
                     "  Miora.Rakoto@TicMaster.mg "):
        assert _ok(_connexion(v_app, ecriture)), ecriture


def test_nom_complet_majuscules(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    for ecriture in ("Miora Rakoto", "miora rakoto", "MIORA RAKOTO"):
        assert _ok(_connexion(v_app, ecriture)), ecriture


# --------------------------------------------------------------------------- #
# 2. Tolérance d'écriture du nom (accents, ponctuation, ordre des mots)
# --------------------------------------------------------------------------- #
def test_accents_et_ponctuation_ignores(v_app):
    _user(v_app, "elodie.rakoto", "Élodie Ràkoto", email="elodie@tic.mg")
    for ecriture in ("Élodie Ràkoto", "elodie rakoto", "ELODIE RAKOTO",
                     "elodie-rakoto", "elodie.rakoto", "ÉLODIE  RÀKOTO"):
        assert _ok(_connexion(v_app, ecriture)), ecriture


def test_accents_ajoutes_alors_que_le_nom_n_en_a_pas(v_app):
    """Le nom est enregistré sans accent, l'élève en tape un : ça passe."""
    _user(v_app, "elodie.rakoto", "Elodie Rakoto", email="elodie@tic.mg")
    assert _ok(_connexion(v_app, "Élodie Ràkoto"))
    assert _ok(_connexion(v_app, "élodie rakoto"))


def test_ordre_des_mots_indifferent(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    assert _ok(_connexion(v_app, "Rakoto Miora"))
    assert _ok(_connexion(v_app, "RAKOTO MIORA"))


# --------------------------------------------------------------------------- #
# 3. Ce qui doit rester refusé
# --------------------------------------------------------------------------- #
def test_mot_de_passe_incorrect_refuse_meme_avec_le_bon_nom(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    for nom in ("miora.rakoto", "MIORA@TIC.MG", "Miora Rakoto", "rakoto miora"):
        reponse = _connexion(v_app, nom, "MauvaisMotDePasse2026!")
        assert reponse.status_code == 200, nom
        assert "Identifiant ou mot de passe incorrect" in reponse.get_data(as_text=True)


def test_mot_de_passe_sensible_a_la_casse(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    assert _connexion(v_app, "Miora Rakoto", "motdepasse2026!").status_code == 200


def test_compte_inconnu_message_generique(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    reponse = _connexion(v_app, "personne.inconnue")
    page = reponse.get_data(as_text=True)
    assert reponse.status_code == 200
    assert "Identifiant ou mot de passe incorrect" in page
    assert "inconnu" not in page.lower() or "inconnue" in page.lower()


def test_ambiguite_refusee_au_lieu_de_choisir(v_app):
    """Deux comptes que la même écriture désigne et le **même** mot de passe : on ne devine pas.

    « Jean Paul » et « Jeanpaul » se réduisent tous deux à « jeanpaul » et
    partagent ici le même mot de passe : taper « Jean-Paul » n'ouvre aucune des
    deux sessions. (Quand les mots de passe diffèrent, c'est le mot de passe qui
    désigne la bonne personne — voir `test_v33c_pseudo.py`.)
    """
    _user(v_app, "jean.paul", "Jean Paul", email="jp1@tic.mg", password="MotDePasse2026!")
    _user(v_app, "jeanpaul.deux", "Jeanpaul", email="jp2@tic.mg", password="MotDePasse2026!")
    reponse = _connexion(v_app, "Jean-Paul")
    page = reponse.get_data(as_text=True)
    assert reponse.status_code == 200
    assert ("Plusieurs comptes peuvent correspondre" in page
            or "Identifiant ou mot de passe incorrect" in page)

    # Chaque compte garde son accès par son écriture exacte.
    assert _ok(_connexion(v_app, "jean.paul"))
    assert _ok(_connexion(v_app, "jeanpaul.deux"))


def test_nom_different_refuse(v_app):
    """Des mots différents ne doivent pas ouvrir la session (pas d'approximation)."""
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    assert _connexion(v_app, "Miora Ra").status_code == 200       # nom tronqué
    assert _connexion(v_app, "Miora Rakoto Zafy").status_code == 200  # mot en trop


# --------------------------------------------------------------------------- #
# 4. Le même comportement partout : page de connexion **et** accueil
# --------------------------------------------------------------------------- #
def test_connexion_depuis_l_accueil_avec_le_nom_complet(v_app):
    _user(v_app, "miora.rakoto", "Miora Rakoto", email="miora@tic.mg")
    reponse = _connexion(v_app, "MIORA RAKOTO", path="/")
    assert _ok(reponse)


def test_connexion_d_administration_avec_l_email(v_app):
    _user(v_app, "chef.admin", "Chef Administrateur", email="Chef.Admin@Tic.mg", role=ROLE_ADMIN)
    reponse = _connexion(v_app, "CHEF.ADMIN@TIC.MG")
    assert _ok(reponse)
    # build 1.021.0 : page de bienvenue avant l'administration
    assert reponse.headers["Location"].startswith("/bienvenue")


# --------------------------------------------------------------------------- #
# 5. L'écran de connexion explique la règle
# --------------------------------------------------------------------------- #
def test_page_de_connexion_annonce_les_trois_ecritures(v_app):
    page = v_app.test_client().get("/auth/connexion").get_data(as_text=True)
    assert "Identifiant, pseudo, e-mail ou nom complet" in page
    assert "les majuscules ne changent rien" in page
    assert "Se souvenir de moi" in page


def test_page_mot_de_passe_oublie_accepte_les_trois_ecritures(v_app):
    page = v_app.test_client().get("/auth/mot-de-passe-oublie").get_data(as_text=True)
    assert "Identifiant, pseudo, e-mail ou nom complet" in page


def test_champ_identifiant_sans_majuscule_automatique(v_app):
    """Android ne doit pas mettre une majuscule d'office : le clavier reste neutre."""
    page = v_app.test_client().get("/auth/connexion").get_data(as_text=True)
    assert 'autocapitalize="none"' in page
    assert 'autocomplete="username"' in page
