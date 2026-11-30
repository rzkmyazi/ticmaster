# -*- coding: utf-8 -*-
"""Build 1.042.1 — « Mon dossier » : le suivi par le numéro de téléphone.

**La demande du fondateur (18/11/2026)** : « Enregistrer le téléphone qui a déjà
fait une inscription et quand il clique sur créer mon compte, cela affiche
(votre compte est en cours de validation), sinon (votre compte ne peut pas être
accepté, contacter l'administrateur). »

Deux exigences, donc :

1. **se souvenir** du téléphone de celui qui a déposé un dossier ;
2. **afficher l'état** quand il revient, au lieu du formulaire vide.

Et une exigence de sécurité que j'ajoute de moi-même, parce qu'elle protège les
intéressés : un numéro qui ne correspond à aucun dossier ne doit **jamais**
afficher un statut. Sinon n'importe qui pourrait sonder des numéros pour savoir
qui a demandé à partir en Allemagne.

Lancement : pytest -q tests/test_v10421_suivi.py
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app import inscriptions as reg
from app.extensions import db
from app.models import DemandeInscription, ROLE_SUPER_ADMIN, STATUS_ACTIVE, User

MOT_DE_PASSE = "MotDePasse2026!"
EMAIL_ADMIN = "aupairworldmada@exemple.mg"

SAISIE = {
    "prenom": "Fanja",
    "nom": "Rasoanaivo",
    "pseudo": "nina.rakoto",
    "nom_complet": "Fanja Rasoanaivo",
    "email": "fanja.rasoanaivo@exemple.mg",
    "telephone": "+261 34 12 345 67",
    "ville": "Antananarivo",
    "date_naissance": "2002-04-04",
    "niveau_allemand": "A1",
    "niveau_etudes": "bac",
    "experience": "quelques",
    "objectif": "aupair",
    "date_depart": "6-12",
    "duree_souhaitee": "12",
    "disponibilite": "soir",
    "motivation": ("Je veux partir en Allemagne pour apprendre la langue et garder des "
                   "enfants au quotidien, et je suis patiente."),
    "accepte_reglement": "1",
    # Build 1.042.2 : la personne choisit son mot de passe en s'inscrivant.
    "mot_de_passe": "Ranto2026!",
    "mot_de_passe_confirmation": "Ranto2026!",
}


@pytest.fixture()
def s_app():
    dossier = tempfile.mkdtemp(prefix="tm10421_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
        admin = User(username="root", full_name="Aupairworld Mada", email=EMAIL_ADMIN,
                     role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE,
                     must_change_password=False, study_level="6eme")
        admin.set_password(MOT_DE_PASSE)
        db.session.add(admin)
        db.session.commit()
    application.extensions.pop("_inscriptions_ip", None)
    return application


def _jeton(client, chemin="/inscription"):
    page = client.get(chemin).get_data(as_text=True)
    trouve = re.search(r'name="csrf_token" value="([^"]+)"', page)
    assert trouve, f"jeton CSRF absent de {chemin}"
    return trouve.group(1)


def _deposer(client, **remplacements):
    donnees = dict(SAISIE, csrf_token=_jeton(client), **remplacements)
    return client.post("/inscription", data=donnees)


# ---------------------------------------------------------------------------
# 1. Le téléphone est enregistré, et le retour mène au suivi
# ---------------------------------------------------------------------------
def test_le_telephone_est_retenu_apres_le_depot(s_app):
    client = s_app.test_client()
    _deposer(client)
    with client.session_transaction() as sess:
        assert sess.get("inscription_telephone") == "+261 34 12 345 67"


def test_recliquer_sur_creer_mon_compte_affiche_letat_au_lieu_du_formulaire(s_app):
    """La demande exacte du fondateur."""
    client = s_app.test_client()
    _deposer(client)
    reponse = client.get("/inscription")
    assert reponse.status_code == 302
    assert reponse.headers["Location"].endswith("/inscription/suivi")
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Votre compte est en cours de validation" in page


def test_le_formulaire_reste_accessible_si_on_le_demande(s_app):
    """« nouveau=1 » : quelqu'un qui veut déposer un second dossier (autre personne)."""
    client = s_app.test_client()
    _deposer(client)
    assert client.get("/inscription?nouveau=1").status_code == 200


def test_un_visiteur_sans_dossier_voit_le_formulaire(s_app):
    assert s_app.test_client().get("/inscription").status_code == 200


# ---------------------------------------------------------------------------
# 2. Les deux messages exacts demandés
# ---------------------------------------------------------------------------
def test_dossier_en_attente_affiche_votre_compte_est_en_cours_de_validation(s_app):
    client = s_app.test_client()
    _deposer(client)
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Votre compte est en cours de validation" in page
    assert "AA-" in page, "le numéro de dossier doit être rappelé"


def test_dossier_refuse_affiche_votre_compte_ne_peut_pas_etre_accepte_et_renvoie_a_ladmin(s_app):
    client = s_app.test_client()
    _deposer(client)
    with s_app.app_context():
        demande = DemandeInscription.query.one()
        reg.refuser(demande, note="L'accord de la famille d'accueil manque au dossier.")
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Votre compte ne peut pas être accepté" in page
    assert "Contactez l'administrateur" in page or "Contacter l'administrateur" in page
    # Le contact réel de l'administration est proposé, pas une adresse inventée.
    assert EMAIL_ADMIN in page
    # Et le motif écrit par l'administration est affiché.
    assert "accord de la famille" in page


def test_dossier_approuve_affiche_que_le_compte_existe_et_propose_la_connexion(s_app):
    client = s_app.test_client()
    _deposer(client)
    with s_app.app_context():
        reg.approuver(DemandeInscription.query.one())
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Votre compte a été accepté" in page
    assert 'href="/auth/connexion"' in page


# ---------------------------------------------------------------------------
# 3. Retrouver son dossier avec un numéro écrit autrement
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("saisie", [
    "+261 34 12 345 67", "034 12 345 67", "0341234567", "261341234567", "+261341234567",
    "034 12 34 567", " 034-12-345-67 ",
])
def test_le_meme_numero_ecrit_differemment_retrouve_le_dossier(s_app, saisie):
    """Une personne ne tape pas son numéro deux fois de la même façon."""
    _deposer(s_app.test_client())
    client = s_app.test_client()
    jeton = _jeton(client, "/inscription/suivi")
    page = client.post("/inscription/suivi",
                       data={"telephone": saisie, "csrf_token": jeton}).get_data(as_text=True)
    assert "Votre compte est en cours de validation" in page, f"échec pour « {saisie} »"


def test_un_numero_inconnu_n_affiche_aucun_statut(s_app):
    """Ni « en cours », ni « refusé » : on ne confirme pas l'existence d'un dossier."""
    _deposer(s_app.test_client())
    client = s_app.test_client()
    jeton = _jeton(client, "/inscription/suivi")
    page = client.post("/inscription/suivi",
                       data={"telephone": "032 99 99 99", "csrf_token": jeton}).get_data(as_text=True)
    assert "Aucun dossier ne correspond" in page
    assert "en cours de validation" not in page
    assert "ne peut pas être accepté" not in page


def test_un_numero_trop_court_ne_retrouve_rien(s_app):
    _deposer(s_app.test_client())
    assert reg.par_telephone("1234") is None


def test_le_suivi_ne_divulgue_pas_le_motif_dun_autre_dossier(s_app):
    """Deux dossiers, deux téléphones : chacun ne voit que le sien."""
    # Le plafond anti-abus (5 dépôts/heure/IP) est partagé entre tests :
    # on repart d'un compteur vide pour ce scénario à deux dossiers.
    s_app.extensions["_inscriptions_ip"] = {}
    client = s_app.test_client()
    _deposer(client)
    # Second dossier déposé par quelqu'un d'autre : `nouveau=1` pour que le
    # navigateur ne soit pas renvoyé vers le suivi du premier.
    autre = s_app.test_client()
    donnees = dict(SAISIE, nom_complet="Autre Personne", email="autre@exemple.mg",
                   telephone="+261 33 00 00 11")
    donnees["csrf_token"] = _jeton(autre, "/inscription?nouveau=1")
    autre.post("/inscription?nouveau=1", data=donnees)
    with s_app.app_context():
        premier = DemandeInscription.query.filter_by(telephone="+261 34 12 345 67").one()
        reg.refuser(premier, note="Motif confidentiel du premier dossier.")
    seconde = s_app.test_client()
    jeton = _jeton(seconde, "/inscription/suivi")
    page = seconde.post("/inscription/suivi",
                        data={"telephone": "033 00 00 11", "csrf_token": jeton}).get_data(as_text=True)
    assert "Motif confidentiel du premier dossier" not in page
    assert "Votre compte est en cours de validation" in page


# ---------------------------------------------------------------------------
# 4. La page de suivi ne dit rien de plus que ce que la personne a déclaré
# ---------------------------------------------------------------------------
def test_le_suivi_montre_les_informations_declarees_pour_se_reconnaitre(s_app):
    client = s_app.test_client()
    _deposer(client)
    page = client.get("/inscription/suivi").get_data(as_text=True)
    for attendu in ("Fanja Rasoanaivo", "+261 34 12 345 67", "fanja.rasoanaivo@exemple.mg"):
        assert attendu in page


def test_le_suivi_ne_montre_ni_mot_de_passe_ni_donnees_dadministration(s_app):
    client = s_app.test_client()
    _deposer(client)
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "TM-" not in page.replace("TICMASTER", ""), "aucun mot de passe temporaire"
    assert "ip_depose" not in page
    assert "decide_par" not in page


def test_la_recherche_dun_autre_dossier_efface_le_souvenir_du_precedent(s_app):
    """« Ce n'est pas moi » : le numéro mémorisé est oublié, le formulaire revient."""
    client = s_app.test_client()
    _deposer(client)
    client.get("/inscription/suivi?autre=1")
    with client.session_transaction() as sess:
        assert "inscription_telephone" not in sess
    # et la page de recherche s'affiche
    page = client.get("/inscription/suivi").get_data(as_text=True)
    assert "Où en est ma demande" in page


def test_la_page_de_recherche_existe_sans_dossier(s_app):
    page = s_app.test_client().get("/inscription/suivi").get_data(as_text=True)
    assert "Où en est ma demande" in page
    assert 'name="telephone"' in page


# ---------------------------------------------------------------------------
# 5. On trouve le suivi depuis la page d'inscription
# ---------------------------------------------------------------------------
def test_la_page_dinscription_propose_le_suivi_a_qui_a_deja_depose(s_app):
    """Quelqu'un qui revient ne doit pas chercher : le lien est sur la page."""
    page = s_app.test_client().get("/inscription?nouveau=1").get_data(as_text=True)
    assert 'href="/inscription/suivi"' in page
    assert "déjà déposé" in page
