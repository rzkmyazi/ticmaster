# -*- coding: utf-8 -*-
"""Build 1.042.2 — la personne choisit son propre code d'accès à l'inscription.

**Votre demande (19/11/2026)** : « L'utilisateur crée immédiatement son propre
code d'accès quand il crée son compte, pas besoin de fournir un autre... »

Ce que cela change, et ce que ces tests verrouillent :

1. le formulaire demande **le mot de passe et sa confirmation** ;
2. il est **haché immédiatement** : jamais en clair en base, jamais réaffiché,
   jamais visible de l'administration ;
3. à l'acceptation du dossier, le compte est créé **avec ce mot de passe** :
   la personne se connecte directement, sans mot de passe temporaire à
   transmettre et **sans changement forcé à la première connexion** ;
4. les dossiers déposés **avant** ce build (sans mot de passe choisi) gardent
   l'ancien fonctionnement : aucun dossier en cours n'est cassé.

Lancement : pytest -q tests/test_v10422_motdepasse.py
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app import inscriptions as reg
from app.extensions import db
from app.models import DemandeInscription, ROLE_SUPER_ADMIN, ROLE_DEUTSCH, STATUS_ACTIVE, User

MDP_FONDATEUR = "MotDePasse2026!"
MDP_CHOISI = "Ranto2026!"

SAISIE = {
    "prenom": "Nina",
    "nom": "Rakoto",
    "pseudo": "nina.rakoto",
    "nom_complet": "Nina Rakoto",
    "email": "nina.rakoto@exemple.mg",
    "telephone": "+261 34 12 345 67",
    "ville": "Antananarivo",
    "date_naissance": "2002-05-14",
    "niveau_allemand": "A2",
    "niveau_etudes": "bac",
    "experience": "quelques",
    "objectif": "aupair",
    "date_depart": "6-12",
    "duree_souhaitee": "12",
    "disponibilite": "soir",
    "motivation": ("Je veux partir en Allemagne pour apprendre la langue et garder des "
                   "enfants au quotidien, avec patience et envie."),
    "accepte_reglement": "1",
    "mot_de_passe": MDP_CHOISI,
    "mot_de_passe_confirmation": MDP_CHOISI,
}


@pytest.fixture()
def m_app():
    dossier = tempfile.mkdtemp(prefix="tm10422_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
        admin = User(username="root", full_name="Root", email="root@t.local",
                     role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE,
                     must_change_password=False, study_level="6eme")
        admin.set_password(MDP_FONDATEUR)
        db.session.add(admin)
        db.session.commit()
    application.extensions.pop("_inscriptions_ip", None)
    yield application


def _jeton(client):
    page = client.get("/inscription?nouveau=1").get_data(as_text=True)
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


# ---------------------------------------------------------------------------
# 1. Le formulaire demande le mot de passe
# ---------------------------------------------------------------------------
def test_le_formulaire_demande_le_mot_de_passe_et_sa_confirmation(m_app):
    page = m_app.test_client().get("/inscription").get_data(as_text=True)
    assert 'name="mot_de_passe"' in page
    assert 'name="mot_de_passe_confirmation"' in page
    assert page.count('type="password"') == 2
    assert "Ton accès au compte" in page


def test_le_mot_de_passe_est_un_champ_obligatoire(m_app):
    client = m_app.test_client()
    donnees = dict(SAISIE, csrf_token=_jeton(client))
    donnees.pop("mot_de_passe")
    donnees.pop("mot_de_passe_confirmation")
    page = client.post("/inscription?nouveau=1", data=donnees).get_data(as_text=True)
    assert "ins-erreur" in page
    with m_app.app_context():
        assert DemandeInscription.query.count() == 0


# ---------------------------------------------------------------------------
# 2. Les règles de solidité — celles de toute la plateforme
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("mdp,attendu", [
    ("court", "au moins 10 caractères"),
    ("motdepasse1", "une majuscule"),
    ("MOTDEPASSE1", "une minuscule"),
    ("Motdepasse!", "un chiffre"),
    ("Motdepasse1", "un caractère spécial"),
])
def test_un_mot_de_passe_faible_est_refuse_en_disant_ce_qui_manque(mdp, attendu):
    _, erreurs = reg.valider(dict(SAISIE, mot_de_passe=mdp,
                                  mot_de_passe_confirmation=mdp))
    assert "mot_de_passe" in erreurs
    assert attendu in erreurs["mot_de_passe"], erreurs["mot_de_passe"]


def test_deux_mots_de_passe_differents_sont_refuses():
    _, erreurs = reg.valider(dict(SAISIE, mot_de_passe_confirmation="Autre2026!"))
    assert "mot_de_passe_confirmation" in erreurs
    assert "identiques" in erreurs["mot_de_passe_confirmation"]


def test_un_mot_de_passe_solide_est_accepte():
    _, erreurs = reg.valider(dict(SAISIE))
    assert "mot_de_passe" not in erreurs
    assert "mot_de_passe_confirmation" not in erreurs


# ---------------------------------------------------------------------------
# 3. Jamais en clair, jamais réaffiché, jamais visible de l'administration
# ---------------------------------------------------------------------------
def test_le_mot_de_passe_est_hache_des_le_depot(m_app):
    client = m_app.test_client()
    _deposer(client)
    with m_app.app_context():
        demande = DemandeInscription.query.one()
        assert demande.mot_de_passe_hash
        assert MDP_CHOISI not in demande.mot_de_passe_hash
        assert len(demande.mot_de_passe_hash) > 40, "empreinte, pas le mot de passe"


def test_le_mot_de_passe_nest_jamais_reafiche_apres_une_erreur(m_app):
    client = m_app.test_client()
    # une erreur ailleurs (téléphone trop court) : le reste de la saisie revient,
    # mais JAMAIS les mots de passe.
    page = _deposer(client, telephone="12").get_data(as_text=True)
    assert "ins-erreur" in page
    assert 'value="Ranto2026!"' not in page
    assert MDP_CHOISI not in page.split("Ton accès au compte")[-1]


def test_ladministration_ne_voit_jamais_le_mot_de_passe(m_app):
    _deposer(m_app.test_client())
    admin = _admin(m_app)
    with m_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    assert MDP_CHOISI not in page
    assert "Ton accès au compte" not in page, "la section des mots de passe est masquée"
    assert "mot_de_passe_hash" not in page


def test_les_champs_secrets_sont_exclus_de_la_definition_publique():
    assert "mot_de_passe" in reg.CHAMPS_SECRETS
    assert "mot_de_passe_confirmation" in reg.CHAMPS_SECRETS
    assert "mot_de_passe" in reg.CHAMPS_INTERNES


# ---------------------------------------------------------------------------
# 4. À l'acceptation : le compte s'ouvre avec LE mot de passe choisi
# ---------------------------------------------------------------------------
def test_approbation_recopie_le_mot_de_passe_choisi(m_app):
    _deposer(m_app.test_client())
    with m_app.app_context():
        demande = DemandeInscription.query.one()
        compte, temporaire = reg.approuver(demande)
        assert temporaire == "", "aucun mot de passe temporaire n'est créé"
        assert compte.check_password(MDP_CHOISI)
        assert compte.must_change_password is False, "rien à changer : c'est son choix"
        assert compte.role == ROLE_DEUTSCH


def test_la_personne_se_connecte_avec_le_mot_de_passe_qu_elle_a_choisi(m_app):
    """Le vrai parcours : dépôt, acceptation, puis connexion réelle."""
    client = m_app.test_client()
    _deposer(client)
    admin = _admin(m_app)
    with m_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)

    # 1. avec l'e-mail
    entrant = m_app.test_client()
    jeton = re.search(r'name="csrf_token" value="([^"]+)"',
                      entrant.get("/auth/connexion").get_data(as_text=True)).group(1)
    r = entrant.post("/auth/connexion", data={"csrf_token": jeton,
                                              "identifier": SAISIE["email"],
                                              "password": MDP_CHOISI})
    assert r.status_code == 302 and "/connexion" not in r.headers["Location"]
    assert entrant.get("/allemagne/").status_code == 200

    # 2. avec l'identifiant retenu
    autre = m_app.test_client()
    jeton = re.search(r'name="csrf_token" value="([^"]+)"',
                      autre.get("/auth/connexion").get_data(as_text=True)).group(1)
    r = autre.post("/auth/connexion", data={"csrf_token": jeton,
                                            "identifier": "nina.rakoto",
                                            "password": MDP_CHOISI})
    assert r.status_code == 302 and "/connexion" not in r.headers["location"]


def test_un_mauvais_mot_de_passe_ne_rentre_pas(m_app):
    _deposer(m_app.test_client())
    with m_app.app_context():
        reg.approuver(DemandeInscription.query.one())
    entrant = m_app.test_client()
    jeton = re.search(r'name="csrf_token" value="([^"]+)"',
                      entrant.get("/auth/connexion").get_data(as_text=True)).group(1)
    r = entrant.post("/auth/connexion", data={"csrf_token": jeton,
                                              "identifier": SAISIE["email"],
                                              "password": "Ranto2025!"})
    assert r.status_code == 200, "toujours sur la page de connexion"
    assert entrant.get("/allemagne/").status_code in (302, 403)


def test_la_confirmation_rappelle_l_identifiant_sans_donner_de_mot_de_passe(m_app):
    client = m_app.test_client()
    lien = _deposer(client).headers["Location"]
    page = client.get(lien).get_data(as_text=True)
    assert "nina.rakoto" in page, "l'identifiant à retenir est affiché"
    assert MDP_CHOISI not in page, "le mot de passe n'est jamais réaffiché"
    assert "mot de passe temporaire" not in page.lower()


def test_le_suivi_explique_qu_il_n_y_a_rien_a_recevoir(m_app):
    client = m_app.test_client()
    _deposer(client)
    with m_app.app_context():
        reg.approuver(DemandeInscription.query.one())
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "le mot de passe que vous avez choisi" in page
    assert "temporaire" not in page.lower()


# ---------------------------------------------------------------------------
# 5. Aucun dossier existant n'est cassé
# ---------------------------------------------------------------------------
def test_un_dossier_ancien_sans_mot_de_passe_garde_le_temporaire(m_app):
    """Les dossiers déposés avant ce build n'ont pas de mot de passe choisi."""
    with m_app.app_context():
        propre, _ = reg.valider({k: v for k, v in SAISIE.items()
                                 if k not in ("mot_de_passe", "mot_de_passe_confirmation")})
        demande = reg.creer_demande(propre, ip="127.0.0.1")
        demande.mot_de_passe_hash = None          # comme un dossier de la 1.042.1
        db.session.commit()
        compte, temporaire = reg.approuver(demande)
        assert temporaire, "un provisoire est généré pour ce dossier ancien"
        assert compte.check_password(temporaire)
        assert compte.must_change_password is True


# ---------------------------------------------------------------------------
# 6. Le message affiché à l'administration après acceptation
# ---------------------------------------------------------------------------
def test_le_message_d_acceptation_ne_parle_plus_de_mot_de_passe_a_transmettre(m_app):
    """Régression trouvée en production : le message disait encore « transmets
    le mot de passe temporaire », alors qu'il n'y a plus rien à transmettre."""
    _deposer(m_app.test_client())
    admin = _admin(m_app)
    with m_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    texte = admin.post(f"/admin/inscriptions/{identifiant}/approuver",
                       data={"csrf_token": jeton},
                       follow_redirects=True).get_data(as_text=True)
    assert "Rien à transmettre" in texte
    assert "mot de passe temporaire" not in texte.lower()
    assert "mot de passe provisoire" not in texte.lower()
