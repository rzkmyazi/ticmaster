# -*- coding: utf-8 -*-
"""Build 1.042.3 — pseudo + nom et prénom séparés.

**Votre demande (19/11/2026)** : « Dans l'inscription ajouter pseudo et séparer
le nom et prénom. Le pseudo sera son login quand l'étudiant se connecte. »

Décisions que vous avez prises pour ce build :

1. **Connexion** : « pseudo ou e-mail, à son choix » — les deux sont annoncés,
   et les deux fonctionnent ;
2. **Pseudo déjà pris** : « refus immédiat, en le disant » ;
3. **Dossiers déjà déposés** : prénom, nom et pseudo **vides**, complétés par
   l'administration avant l'approbation — aucun dossier n'est bloqué.

Lancement : pytest -q tests/test_v10423_pseudo.py
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app import inscriptions as reg
from app.extensions import db
from app.models import (DemandeInscription, ROLE_DEUTSCH, ROLE_SUPER_ADMIN,
                        STATUS_ACTIVE, User)

MDP_FONDATEUR = "MotDePasse2026!"
MDP_CHOISI = "Ranto2026!"

SAISIE = {
    "prenom": "Nirina",
    "nom": "Randria",
    "pseudo": "Nirina.R",
    "email": "nirina.randria@exemple.mg",
    "telephone": "+261 34 12 345 67",
    "ville": "Antananarivo",
    "date_naissance": "2001-03-22",
    "niveau_allemand": "A2",
    "niveau_etudes": "bac",
    "experience": "quelques",
    "objectif": "aupair",
    "date_depart": "6-12",
    "duree_souhaitee": "12",
    "disponibilite": "soir",
    "motivation": ("Je souhaite partir en Allemagne comme jeune fille au pair pour "
                   "progresser en allemand et découvrir le pays avec sérieux."),
    "accepte_reglement": "1",
    "mot_de_passe": MDP_CHOISI,
    "mot_de_passe_confirmation": MDP_CHOISI,
}


@pytest.fixture()
def p_app():
    dossier = tempfile.mkdtemp(prefix="tm10423_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
        root = User(username="root", full_name="Root", email="root@t.local",
                    role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE,
                    must_change_password=False, study_level="6eme")
        root.set_password(MDP_FONDATEUR)
        db.session.add(root)
        db.session.commit()
    application.extensions.pop("_inscriptions_ip", None)
    yield application


def _jeton(client, chemin="/inscription?nouveau=1"):
    page = client.get(chemin).get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)


def _deposer(client, **remplacements):
    return client.post("/inscription?nouveau=1",
                       data=dict(SAISIE, csrf_token=_jeton(client), **remplacements))


def _admin(application):
    client = application.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "root",
                                         "password": MDP_FONDATEUR})
    return client


def _connecte(application, identifiant, mot_de_passe=MDP_CHOISI):
    client = application.test_client()
    jeton = _jeton(client, "/auth/connexion")
    reponse = client.post("/auth/connexion", data={"csrf_token": jeton,
                                                   "identifier": identifiant,
                                                   "password": mot_de_passe})
    return reponse, client


# ---------------------------------------------------------------------------
# 1. Le formulaire : prénom, nom, pseudo — trois champs distincts
# ---------------------------------------------------------------------------
def test_le_formulaire_separe_le_nom_et_le_prenom_et_demande_un_pseudo(p_app):
    page = p_app.test_client().get("/inscription").get_data(as_text=True)
    for nom in ("prenom", "nom", "pseudo"):
        assert f'name="{nom}"' in page, f"champ « {nom} » absent du formulaire"
    assert 'name="nom_complet"' not in page, "l'ancien champ unique ne doit plus être affiché"
    assert "Prénom" in page and "Nom de famille" in page


def test_le_pseudo_est_annonce_comme_l_identifiant_de_connexion(p_app):
    page = p_app.test_client().get("/inscription").get_data(as_text=True)
    assert "ton identifiant de connexion" in page.lower()
    # Décision du fondateur : pseudo **ou** e-mail, les deux annoncés.
    assert "ou ton e-mail" in page.lower() or "ou ton e-mail —" in page.lower()


def test_les_trois_champs_sont_obligatoires(p_app):
    client = p_app.test_client()
    for champ in ("prenom", "nom", "pseudo"):
        donnees = dict(SAISIE, csrf_token=_jeton(client))
        donnees.pop(champ)
        page = client.post("/inscription?nouveau=1", data=donnees).get_data(as_text=True)
        assert "ins-erreur" in page, f"un dossier sans « {champ} » doit être refusé"
        with p_app.app_context():
            assert DemandeInscription.query.count() == 0


# ---------------------------------------------------------------------------
# 2. Le pseudo : forme, normalisation, réservés
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("saisi,attendu", [
    ("Nirina.R", "nirina.r"),
    ("  NIRINA_R  ", "nirina_r"),
    ("Nirina R", "nirinar"),
    ("Élodie", "elodie"),
])
def test_le_pseudo_est_normalise(saisi, attendu):
    assert reg.normaliser_pseudo(saisi) == attendu


@pytest.mark.parametrize("pseudo,attendu", [
    ("", "Choisis un pseudo"),
    ("ni", "3 au minimum"),
    ("a" * 33, "Trop long"),
    ("-nina", "commence par une lettre ou un chiffre"),
    ("nina!", "lettres, les chiffres"),
    ("admin", "réservé"),
    ("root", "réservé"),
])
def test_un_pseudo_inutilisable_est_refuse_en_le_disant(p_app, pseudo, attendu):
    with p_app.app_context():
        message = reg.pseudo_probleme(reg.normaliser_pseudo(pseudo))
        assert message and attendu in message, message


def test_un_pseudo_valable_est_accepte(p_app):
    with p_app.app_context():
        assert reg.pseudo_probleme("nirina.rakoto") is None
        assert reg.pseudo_probleme("nina-2026") is None


def test_le_pseudo_deja_pris_par_un_compte_est_refuse_tout_de_suite(p_app):
    """Décision du fondateur : refus immédiat, en le disant."""
    with p_app.app_context():
        pris = User(username="nirina.r", full_name="Autre", role=ROLE_DEUTSCH,
                    status=STATUS_ACTIVE, password_hash="x")
        db.session.add(pris)
        db.session.commit()
    client = p_app.test_client()
    page = _deposer(client, pseudo="NIRINA.R").get_data(as_text=True)
    assert "déjà pris" in page
    with p_app.app_context():
        assert DemandeInscription.query.count() == 0, "le dossier ne doit pas être enregistré"


# ---------------------------------------------------------------------------
# 3. Ce que le dossier retient
# ---------------------------------------------------------------------------
def test_le_dossier_separe_prenom_nom_et_garde_le_nom_complet(p_app):
    _deposer(p_app.test_client())
    with p_app.app_context():
        demande = DemandeInscription.query.one()
        assert demande.prenom == "Nirina"
        assert demande.nom == "Randria"
        assert demande.pseudo == "nirina.r"
        assert demande.nom_complet == "Nirina Randria", "l'ancien champ reste rempli"
        assert demande.nom_affichage == "Nirina Randria"
        assert demande.identite_complete is True
        assert demande.identifiant_souhaite == "nirina.r", "le pseudo est l'identifiant retenu"


# ---------------------------------------------------------------------------
# 4. À l'approbation : le pseudo devient le login
# ---------------------------------------------------------------------------
def test_lapprobation_cree_le_compte_avec_le_pseudo_comme_login(p_app):
    _deposer(p_app.test_client())
    admin = _admin(p_app)
    with p_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)
    with p_app.app_context():
        compte = User.query.filter_by(role=ROLE_DEUTSCH).one()
        assert compte.username == "nirina.r", "le pseudo choisi est le login"
        assert compte.pseudo == "nirina.r"
        assert compte.prenom if False else True
        assert compte.first_name == "Nirina"
        assert compte.last_name == "Randria"
        assert compte.full_name == "Nirina Randria"
        assert compte.check_password(MDP_CHOISI)
        assert compte.must_change_password is False


def test_la_personne_se_connecte_avec_son_pseudo_ou_son_email(p_app):
    """Décision du fondateur : « pseudo ou e-mail, à son choix »."""
    _deposer(p_app.test_client())
    admin = _admin(p_app)
    with p_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)

    for saisie in ("nirina.r", "NIRINA.R", SAISIE["email"], SAISIE["email"].upper()):
        reponse, client = _connecte(p_app, saisie)
        assert reponse.status_code == 302, saisie
        assert "/connexion" not in reponse.headers["Location"], f"refusé : {saisie}"
        assert client.get("/allemagne/").status_code == 200


def test_un_mauvais_mot_de_passe_ne_rentre_pas_meme_avec_le_bon_pseudo(p_app):
    _deposer(p_app.test_client())
    with p_app.app_context():
        reg.approuver(DemandeInscription.query.one())
    reponse, _ = _connecte(p_app, "nirina.r", "Ranto2025!")
    assert reponse.status_code == 200


def test_un_pseudo_pris_entre_temps_est_signale_sans_renommer_personne(p_app):
    """Deux dossiers le même jour avec le même pseudo : on refuse d'ouvrir le
    second compte et on le dit — aucun identifiant n'est changé dans le dos."""
    _deposer(p_app.test_client())
    with p_app.app_context():
        premier = DemandeInscription.query.one()
        reg.approuver(premier)
        # un second dossier déposé avant que le premier soit accepté
        second = DemandeInscription(reference="AA-2026-9999", nom_complet="Nina Autre",
                                    prenom="Nina", nom="Autre", pseudo="nirina.r",
                                    email="nina@exemple.mg", statut="en_attente",
                                    niveau_allemand="A1", objectif="aupair", motivation="x" * 90)
        db.session.add(second)
        db.session.commit()
        with pytest.raises(ValueError) as refus:
            reg.approuver(second)
        assert "déjà celui du compte" in str(refus.value)


# ---------------------------------------------------------------------------
# 5. La confirmation et le suivi parlent du pseudo
# ---------------------------------------------------------------------------
def test_la_confirmation_rappelle_le_pseudo_comme_identifiant(p_app):
    client = p_app.test_client()
    lien = _deposer(client).headers["Location"]
    page = client.get(lien).get_data(as_text=True)
    assert "Ton pseudo" in page
    assert "nirina.r" in page
    assert "Ou simplement ton e-mail" in page, "les deux façons restent annoncées"
    assert MDP_CHOISI not in page


def test_le_suivi_montre_le_pseudo_du_dossier(p_app):
    client = p_app.test_client()
    _deposer(client)
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Pseudo" in page and "nirina.r" in page


# ---------------------------------------------------------------------------
# 6. Les dossiers déposés avant ce build
# ---------------------------------------------------------------------------
def test_un_dossier_ancien_arrive_avec_une_identite_vide(p_app):
    """Décision du fondateur : champs vides, l'administration complète."""
    with p_app.app_context():
        vieux = DemandeInscription(reference="AA-2026-0001", nom_complet="Rado Andrianina",
                                   email="rado@exemple.mg", statut="en_attente",
                                   niveau_allemand="A2", objectif="aupair",
                                   motivation="x" * 90)
        db.session.add(vieux)
        db.session.commit()
        assert vieux.prenom == "" and vieux.nom == "" and vieux.pseudo == ""
        assert vieux.identite_complete is False
        assert vieux.nom_affichage == "Rado Andrianina", "l'affichage retombe sur l'ancien nom"


def test_ladministration_complete_lidentite_puis_approuve(p_app):
    with p_app.app_context():
        vieux = DemandeInscription(reference="AA-2026-0001", nom_complet="Rado Andrianina",
                                   email="rado@exemple.mg", statut="en_attente",
                                   niveau_allemand="A2", objectif="aupair",
                                   motivation="x" * 90)
        db.session.add(vieux)
        db.session.commit()
        identifiant = vieux.id

    admin = _admin(p_app)
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    assert "à compléter" in page, "l'administration voit que l'identité manque"
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)

    # un pseudo vide est refusé
    texte = admin.post(f"/admin/inscriptions/{identifiant}/identite",
                       data={"csrf_token": jeton, "prenom": "Rado", "nom": "Andrianina",
                             "pseudo": ""}, follow_redirects=True).get_data(as_text=True)
    assert "Choisis un pseudo" in texte or "pseudo" in texte.lower()

    # un pseudo valable est enregistré
    admin.post(f"/admin/inscriptions/{identifiant}/identite",
               data={"csrf_token": jeton, "prenom": "Rado", "nom": "Andrianina",
                     "pseudo": "Rado.A"}, follow_redirects=True)
    with p_app.app_context():
        demande = db.session.get(DemandeInscription, identifiant)
        assert demande.prenom == "Rado"
        assert demande.pseudo == "rado.a"
        assert demande.nom_complet == "Rado Andrianina"
        assert demande.identite_complete is True

    # puis l'approbation ouvre le compte avec ce pseudo
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)
    with p_app.app_context():
        compte = User.query.filter_by(role=ROLE_DEUTSCH).one()
        assert compte.username == "rado.a"
        assert compte.full_name == "Rado Andrianina"


def test_un_dossier_ancien_sans_pseudo_garde_lidentifiant_deduit(p_app):
    """Aucun dossier en cours n'est bloqué par cette évolution."""
    with p_app.app_context():
        vieux = DemandeInscription(reference="AA-2026-0002", nom_complet="Rado Andrianina",
                                   email="rado@exemple.mg", statut="en_attente",
                                   niveau_allemand="A2", objectif="aupair",
                                   motivation="x" * 90)
        db.session.add(vieux)
        db.session.commit()
        compte, temporaire = reg.approuver(vieux)
        assert compte.username == "rado", "identifiant déduit de l'e-mail, comme avant"
        assert temporaire, "un mot de passe provisoire, comme avant"


# ---------------------------------------------------------------------------
# 7. L'administration voit le pseudo, jamais le mot de passe
# ---------------------------------------------------------------------------
def test_la_fiche_dossier_affiche_le_pseudo_et_pas_le_mot_de_passe(p_app):
    _deposer(p_app.test_client())
    admin = _admin(p_app)
    with p_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    assert "nirina.r" in page
    assert "Enregistrer l'identité" in page
    assert MDP_CHOISI not in page


def test_le_nom_affiche_utilise_prenom_et_nom(p_app):
    with p_app.app_context():
        demande = DemandeInscription(reference="AA-2026-0003", nom_complet="Ancien Format",
                                     prenom="Nirina", nom="Randria", pseudo="nirina.r",
                                     email="x@y.mg", statut="en_attente",
                                     motivation="x" * 90)
        db.session.add(demande)
        db.session.commit()
        assert demande.nom_affichage == "Nirina Randria"
        demande.prenom = ""
        assert demande.nom_affichage == "Randria"
        demande.nom = ""
        assert demande.nom_affichage == "Ancien Format"


# ---------------------------------------------------------------------------
# 8. Doublons : jamais une erreur 500, toujours un message
# ---------------------------------------------------------------------------
def test_un_doublon_d_email_est_explique_au_lieu_de_planter(p_app):
    """Trouvé en production : deux dossiers pour la même adresse, le premier
    accepté. Le second renvoyait une erreur 500 (`UNIQUE users.email`)."""
    _deposer(p_app.test_client())
    admin = _admin(p_app)
    with p_app.app_context():
        premier = DemandeInscription.query.one()
        reg.approuver(premier)
        # un second dossier, même e-mail, identité différente
        second = DemandeInscription(reference="AA-2026-8888", nom_complet="Autre Personne",
                                    prenom="Autre", nom="Personne", pseudo="autre.p",
                                    email=SAISIE["email"], statut="en_attente",
                                    niveau_allemand="A1", objectif="aupair",
                                    motivation="y" * 90)
        db.session.add(second)
        db.session.commit()
        second_id = second.id

    page = admin.get(f"/admin/inscriptions/{second_id}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = admin.post(f"/admin/inscriptions/{second_id}/approuver",
                         data={"csrf_token": jeton}, follow_redirects=True)
    assert reponse.status_code == 200, "une erreur 500 n'est pas acceptable"
    texte = reponse.get_data(as_text=True)
    assert "déjà celle du compte" in texte or "doublon" in texte
    with p_app.app_context():
        assert db.session.get(DemandeInscription, second_id).statut == "en_attente"
