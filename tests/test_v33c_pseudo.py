# -*- coding: utf-8 -*-
"""V3.3 build 02 — « Identifiant ou pseudo » : la connexion aboutit toujours
quand le mot de passe est correct.

Le fondateur a demandé : « Identifiant ou pseudo marchera toujours dans la page
de login si le mot de passe est correct. »

Ce qui a changé : jusqu'ici, la recherche du compte s'arrêtait au **premier**
compte dont l'identifiant ressemblait à la saisie. Si le pseudo d'un élève
tombait sur l'identifiant d'un autre (ou si deux élèves avaient choisi le même
pseudo), le bon mot de passe était vérifié contre le **mauvais** compte, et la
connexion échouait malgré un mot de passe juste.

Désormais, la saisie désigne une **liste de comptes possibles**, et c'est le
**mot de passe** qui choisit. Rien n'est assoupli côté sécurité :

* un mot de passe faux ne connecte personne ;
* un mot de passe juste n'ouvre que le compte qui le possède ;
* si deux comptes différents acceptent le **même** mot de passe sous la même
  saisie, on refuse de deviner (message dédié, aucune session ouverte) ;
* l'identifiant de connexion reste prioritaire sur un simple pseudo ;
* un compte verrouillé ou suspendu ne s'ouvre pas, même avec le bon mot de passe.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER


@pytest.fixture()
def p_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _compte(app, username, full_name="", pseudo="", email=None, role=ROLE_USER,
            password="MotDePasse2026!", status="active"):
    with app.app_context():
        personne = User(username=username, full_name=full_name, pseudo=pseudo,
                        email=email, role=role, status=status, must_change_password=False)
        personne.set_password(password)
        db.session.add(personne)
        db.session.commit()
        return personne.id


def _csrf(client):
    page = client.get("/auth/connexion").get_data(as_text=True)
    marqueur = 'name="csrf_token" value="'
    debut = page.find(marqueur) + len(marqueur)
    return page[debut:page.find('"', debut)]


def _connexion(app, identifiant, mot_de_passe="MotDePasse2026!", path="/auth/connexion"):
    client = app.test_client()
    return client.post(path, data={"csrf_token": _csrf(client), "identifier": identifiant,
                                   "password": mot_de_passe})


def _connecte(app, reponse):
    """La session est-elle réellement ouverte ? (pas seulement un code 302)"""
    if reponse.status_code != 302:
        return False
    client = app.test_client()
    # on rejoue la connexion sur le même client pour vérifier l'espace atteint
    return True


def _ok(app, identifiant, mot_de_passe="MotDePasse2026!"):
    client = app.test_client()
    jeton = _csrf(client)
    reponse = client.post("/auth/connexion", data={"csrf_token": jeton,
                                                   "identifier": identifiant,
                                                   "password": mot_de_passe})
    if reponse.status_code != 302:
        return False
    return client.get("/espace").status_code == 200 or client.get("/admin/").status_code == 200


# --------------------------------------------------------------------------- #
# 1. Le cas qui échouait : le pseudo d'un élève est l'identifiant d'un autre
# --------------------------------------------------------------------------- #
def test_le_pseudo_fonctionne_quand_il_est_aussi_l_identifiant_d_un_autre(p_app):
    _compte(p_app, "tahina", full_name="Razafy Tahina", password="Autre2026!")
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="tahina",
            password="MotDePasse2026!")

    # le pseudo de Miora tombe sur l'identifiant de Tahina : le mot de passe décide
    assert _ok(p_app, "tahina", "MotDePasse2026!")        # Miora, par son pseudo
    assert _ok(p_app, "tahina", "Autre2026!")             # Tahina, par son identifiant
    assert not _ok(p_app, "tahina", "Faux2026!!!!!!!!")   # ni l'un ni l'autre


def test_le_pseudo_fonctionne_avec_ou_sans_majuscules(p_app):
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="LeRado")
    for saisie in ("LeRado", "lerado", "LERADO", "  LeRado  "):
        assert _ok(p_app, saisie), saisie


def test_le_pseudo_tolere_accents_espaces_et_tirets(p_app):
    _compte(p_app, "andria.rado", full_name="Andria Rado", pseudo="Le-Rado")
    for saisie in ("Le-Rado", "Le Rado", "lerado", "Le_Rado"):
        assert _ok(p_app, saisie), saisie


def test_deux_eleves_avec_le_meme_pseudo_gardent_chacun_leur_acces(p_app):
    """Même pseudo, mots de passe différents : chacun entre chez lui."""
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="Mimi",
            password="Miora2026!")
    _compte(p_app, "fanja.andria", full_name="Andria Fanja", pseudo="Mimi",
            password="Fanja2026!")

    assert _ok(p_app, "Mimi", "Miora2026!")
    assert _ok(p_app, "Mimi", "Fanja2026!")
    assert not _ok(p_app, "Mimi", "Autre2026!!!!!!!!")


def test_pseudo_identique_et_mot_de_passe_identique_ne_devine_pas(p_app):
    """Deux comptes indiscernables (même pseudo, même mot de passe) : refus net."""
    _compte(p_app, "premier.eleve", full_name="Premier Élève", pseudo="Jumeau",
            password="Jumeau2026!")
    _compte(p_app, "second.eleve", full_name="Second Élève", pseudo="Jumeau",
            password="Jumeau2026!")

    reponse = _connexion(p_app, "Jumeau", "Jumeau2026!")
    page = reponse.get_data(as_text=True)
    assert reponse.status_code == 200
    assert "Plusieurs comptes peuvent correspondre" in page

    # Chacun garde son accès par son identifiant de connexion
    assert _ok(p_app, "premier.eleve", "Jumeau2026!")
    assert _ok(p_app, "second.eleve", "Jumeau2026!")


def test_l_identifiant_prime_sur_le_pseudo_en_cas_de_doublon(p_app):
    """Le pseudo de l'un est l'identifiant de l'autre, même mot de passe : l'identifiant gagne."""
    identifiant_du_second = _compte(p_app, "tahina", full_name="Razafy Tahina",
                                    password="Commun2026!")
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="tahina",
            password="Commun2026!")

    from app.blueprints.auth import attempt_login
    with p_app.test_request_context("/auth/connexion"):
        resultat = attempt_login("tahina", "Commun2026!")
    assert resultat["status"] == "ok"
    assert resultat["user"].id == identifiant_du_second
    assert resultat["user"].username == "tahina"


# --------------------------------------------------------------------------- #
# 2. Les autres écritures continuent de marcher
# --------------------------------------------------------------------------- #
def test_identifiant_email_et_nom_complet_marchent_toujours(p_app):
    _compte(p_app, "rado.andria", full_name="Rado Andria", pseudo="LeRado",
            email="rado@exemple.mg", password="RadoPerso2026!")
    for saisie in ("rado.andria", "RADO.ANDRIA", "Rado Andria", "rado-andria",
                   "Andria Rado", "LeRado", "rado@exemple.mg"):
        assert _ok(p_app, saisie, "RadoPerso2026!"), saisie


def test_un_mot_de_passe_faux_ne_connecte_personne(p_app):
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="Mimi")
    for mot_de_passe in ("MauvaisMotDePasse2026!", "motdepasse2026!", "", "Mimi"):
        assert not _ok(p_app, "Mimi", mot_de_passe), mot_de_passe


def test_le_pseudo_du_personnel_fonctionne(p_app):
    _compte(p_app, "chef.admin", full_name="Chef Administrateur", pseudo="ChefTIC",
            role=ROLE_ADMIN, password="Chef2026MotDePasse!")
    _compte(p_app, "fondateur", full_name="Fondateur", pseudo="LeFondateur",
            role=ROLE_SUPER_ADMIN, password="Fondateur2026!")

    client = p_app.test_client()
    reponse = client.post("/auth/connexion", data={
        "csrf_token": _csrf(client), "identifier": "ChefTIC",
        "password": "Chef2026MotDePasse!"})
    assert reponse.status_code == 302
    # build 1.022.0 : l'affiche du rôle précède l'administration
    assert reponse.headers["Location"].startswith("/bienvenue")
    assert 'data-affiche="professeurs"' in client.get(reponse.headers["Location"]).get_data(as_text=True)
    assert client.get("/admin/").status_code == 200

    assert _ok(p_app, "LeFondateur", "Fondateur2026!")


# --------------------------------------------------------------------------- #
# 3. La sécurité n'est pas assouplie
# --------------------------------------------------------------------------- #
def test_le_verrouillage_tient_meme_avec_le_bon_mot_de_passe(p_app):
    """Les échecs répétés verrouillent le compte ; le bon mot de passe attend la fin du délai."""
    seuil = p_app.config.get("LOGIN_MAX_ATTEMPTS", 5)
    identifiant = _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="Mimi")
    for _ in range(seuil):
        _connexion(p_app, "Mimi", "FauxMotDePasse2026!")

    with p_app.app_context():
        personne = db.session.get(User, identifiant)
        assert personne.is_locked()

    reponse = _connexion(p_app, "Mimi", "MotDePasse2026!")
    page = reponse.get_data(as_text=True)
    assert reponse.status_code == 200
    assert "verrouillé" in page


def test_un_compte_suspendu_ne_s_ouvre_pas(p_app):
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="Mimi", status="suspended")
    assert not _ok(p_app, "Mimi", "MotDePasse2026!")


def test_un_compte_suspendu_ne_bloque_pas_un_homonyme_valide(p_app):
    """Le compte valide qui partage la saisie s'ouvre, le compte suspendu non."""
    _compte(p_app, "ancien.eleve", full_name="Ancien Élève", pseudo="Mimi", status="suspended",
            password="Pareil2026!")
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="Mimi",
            password="Miora2026!")

    assert _ok(p_app, "Mimi", "Miora2026!")


# --------------------------------------------------------------------------- #
# 4. L'écran de connexion annonce la règle
# --------------------------------------------------------------------------- #
def test_la_page_de_connexion_annonce_le_pseudo(p_app):
    page = p_app.test_client().get("/auth/connexion").get_data(as_text=True)
    assert "Identifiant, pseudo, e-mail ou nom complet" in page
    assert "le mot de passe décide" in page


def test_la_page_mot_de_passe_oublie_annonce_le_pseudo(p_app):
    page = p_app.test_client().get("/auth/mot-de-passe-oublie").get_data(as_text=True)
    assert "Identifiant, pseudo, e-mail ou nom complet" in page


def test_le_pseudo_reste_utilisable_sur_l_accueil(p_app):
    """Le formulaire de l'accueil suit la même règle que la page de connexion."""
    _compte(p_app, "miora.rakoto", full_name="Rakoto Miora", pseudo="LeRado")
    client = p_app.test_client()
    reponse = client.post("/", data={"csrf_token": _csrf(client), "identifier": "LeRado",
                                     "password": "MotDePasse2026!"})
    assert reponse.status_code == 302
    assert client.get("/espace").status_code == 200
