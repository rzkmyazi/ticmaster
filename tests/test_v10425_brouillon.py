# -*- coding: utf-8 -*-
"""Build 1.042.5 — « Mon formulaire se souvient de moi ».

Ce que ces tests protègent, et pourquoi :

Le formulaire d'inscription demande 26 informations, dont 17 obligatoires, sur
une seule page. Jusqu'à ce build, une coupure de connexion ou un onglet fermé
faisait tout perdre. Ces tests vérifient que :

1. le décompte affiché vient bien de `inscriptions.CHAMPS` — la même source que
   le formulaire — et jamais d'un chiffre écrit à la main ;
2. **les mots de passe ne sont jamais proposés à la sauvegarde**, sans
   exception : c'est la règle de confidentialité, elle ne se discute pas ;
3. la sauvegarde est purement locale : aucune donnée d'inscription n'est écrite
   côté serveur avant l'envoi du dossier ;
4. le formulaire continue de fonctionner exactement comme avant (les 26 champs,
   la validation, le dépôt) : rien de l'existant n'a été retiré.
"""
import re

import pytest

from app import inscription_brouillon as brouillon
from app import inscriptions
from app.extensions import db


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def b_app():
    """Une application isolée : ces tests ne doivent dépendre d'aucun état."""
    import tempfile

    from app import create_app
    from app.extensions import db

    dossier = tempfile.mkdtemp(prefix="tm10425_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
    return application


@pytest.fixture()
def b_client(b_app):
    return b_app.test_client()


@pytest.fixture()
def page(b_client):
    """Le formulaire tel qu'un visiteur le reçoit, sans compte ni session."""
    reponse = b_client.get("/inscription")
    assert reponse.status_code == 200
    return reponse.get_data(as_text=True)


# ---------------------------------------------------------------------------
# 1. Le moteur : les chiffres viennent du formulaire, pas d'une constante
# ---------------------------------------------------------------------------
def test_le_total_vient_de_la_description_du_formulaire():
    """17 obligatoires : le chiffre est déduit, pas écrit à la main."""
    etat = brouillon.etat_progression(inscriptions.CHAMPS, {})
    attendus = [c["nom"] for c in inscriptions.CHAMPS if c.get("obligatoire")]
    assert etat["total"] == len(attendus)
    assert etat["total"] > 0
    assert etat["faits"] == 0
    assert etat["pourcent"] == 0
    assert etat["complet"] is False


def test_le_total_suit_un_changement_du_formulaire(monkeypatch):
    """Si un champ devient obligatoire demain, le décompte suit tout seul."""
    champs = [dict(c) for c in inscriptions.CHAMPS]
    avant = brouillon.etat_progression(champs, {})["total"]
    for champ in champs:
        if not champ.get("obligatoire"):
            champ["obligatoire"] = True
            break
    apres = brouillon.etat_progression(champs, {})["total"]
    assert apres == avant + 1


def test_un_champ_rempli_compte_et_un_champ_vide_ne_compte_pas():
    etat = brouillon.etat_progression(
        inscriptions.CHAMPS, {"prenom": "Soa", "nom": "  ", "ville": "Antananarivo"})
    assert etat["faits"] == 2, "les espaces seuls ne sont pas une réponse"
    assert "nom" in etat["restants"]
    assert "prenom" not in etat["restants"]


def test_la_case_a_cocher_n_est_remplie_que_si_cochee():
    """La case des conditions vaut « 1 » quand elle est cochée, rien sinon."""
    vide = brouillon.etat_progression(inscriptions.CHAMPS, {"accepte_reglement": ""})
    plein = brouillon.etat_progression(inscriptions.CHAMPS, {"accepte_reglement": "1"})
    assert plein["faits"] == vide["faits"] + 1


def test_tout_rempli_donne_cent_pour_cent():
    valeurs = {c["nom"]: "rempli" for c in inscriptions.CHAMPS if c.get("obligatoire")}
    etat = brouillon.etat_progression(inscriptions.CHAMPS, valeurs)
    assert etat["complet"] is True
    assert etat["pourcent"] == 100
    assert etat["restants"] == []


# ---------------------------------------------------------------------------
# 2. La confidentialité : le mot de passe n'est JAMAIS proposé à la sauvegarde
# ---------------------------------------------------------------------------
def test_les_mots_de_passe_ne_sont_jamais_sauvegardes():
    sauvegardables = brouillon.champs_sauvegardables(inscriptions.CHAMPS)
    assert "mot_de_passe" not in sauvegardables
    assert "mot_de_passe_confirmation" not in sauvegardables


def test_aucun_champ_de_type_mot_de_passe_n_est_sauvegardable():
    """La règle porte sur le type, pas sur deux noms : un futur champ
    « mot de passe » serait exclu automatiquement."""
    faux_champs = [
        {"nom": "prenom", "type": "texte"},
        {"nom": "secret_bis", "type": "motdepasse"},
        {"nom": "confirmation", "type": "motdepasse"},
    ]
    assert brouillon.champs_sauvegardables(faux_champs) == ["prenom"]


def test_la_liste_sauvegardable_couvre_tout_le_reste():
    """Tout ce qui n'est pas un mot de passe doit survivre à une coupure."""
    sauvegardables = brouillon.champs_sauvegardables(inscriptions.CHAMPS)
    attendus = [c["nom"] for c in inscriptions.CHAMPS if c.get("type") != "motdepasse"]
    assert sauvegardables == attendus


# ---------------------------------------------------------------------------
# 3. La page : ce que le serveur transmet au navigateur
# ---------------------------------------------------------------------------
def test_la_page_portal_la_cle_et_la_duree_de_vie(page):
    assert f'data-brouillon-cle="{brouillon.CLE_BROUILLON}"' in page
    assert f'data-brouillon-jours="{brouillon.DUREE_BROUILLON_JOURS}"' in page


def test_la_page_ne_transmet_que_les_champs_autorises(page):
    """Le navigateur ne reçoit que la liste autorisée : il ne peut pas
    décider seul de garder un mot de passe."""
    trouve = re.search(r'data-brouillon-champs="([^"]*)"', page)
    assert trouve, "la liste des champs sauvegardables est absente"
    noms = [n for n in trouve.group(1).split(",") if n]
    assert "mot_de_passe" not in noms
    assert "mot_de_passe_confirmation" not in noms
    assert "prenom" in noms
    assert len(noms) == len(inscriptions.CHAMPS) - 2


def test_chaque_champ_obligatoire_est_marque_pour_le_compteur(page):
    """Un marqueur par champ obligatoire, sur le contrôle lui-même.

    Deux marqueurs pour un même champ feraient compter double : c'est
    exactement le défaut qui a été trouvé et corrigé pendant la construction.
    """
    marques = page.count('data-obligatoire="1"')
    attendus = len([c for c in inscriptions.CHAMPS if c.get("obligatoire")])
    assert marques == attendus, f"{marques} marqueurs pour {attendus} champs obligatoires"


def test_la_page_affiche_la_phrase_d_avancement(page):
    assert "data-avancement-texte" in page
    assert "information" in page and "obligatoire" in page


def test_la_page_affiche_une_jauge_accessibles(page):
    assert 'role="progressbar"' in page
    assert "aria-valuenow" in page
    assert "data-avancement-barre" in page


def test_la_page_explique_que_le_mot_de_passe_n_est_pas_garde(page):
    """La personne doit le savoir : ce n'est pas une note technique cachée."""
    assert "jamais conservé" in page


def test_le_script_de_sauvegarde_est_charge(page):
    assert "inscription_brouillon.js" in page


# ---------------------------------------------------------------------------
# 4. Le brouillon est local : rien n'est écrit chez nous
# ---------------------------------------------------------------------------
def test_aucune_table_de_brouillon_n_existe():
    """Choix assumé : le brouillon vit dans le navigateur de la personne.
    Un brouillon serveur demanderait une session et une purge, pour un
    service qui se rend aussi bien chez elle."""
    from app.models import db as _db
    noms = set(_db.metadata.tables.keys())
    assert not [n for n in noms if "brouillon" in n.lower()]


def test_un_get_du_formulaire_n_ecrit_rien_en_base(b_client, b_app):
    """Ouvrir le formulaire ne dépose aucun dossier."""
    from app.models import DemandeInscription
    with b_app.app_context():
        avant = DemandeInscription.query.count()
    b_client.get("/inscription")
    with b_app.app_context():
        assert DemandeInscription.query.count() == avant


# ---------------------------------------------------------------------------
# 5. Rien de l'existant n'a été retiré
# ---------------------------------------------------------------------------
def test_les_vingt_six_champs_sont_toujours_la(page):
    for champ in inscriptions.CHAMPS:
        assert f'name="{champ["nom"]}"' in page, f"champ perdu : {champ['nom']}"


def test_le_formulaire_postule_toujours_au_meme_endroit(page):
    assert 'action="/inscription"' in page
    assert 'method="post"' in page


def test_le_champ_piege_est_toujours_la(page):
    """La protection anti-robot n'a pas été emportée par la refonte."""
    assert 'name="site_web"' in page


def test_les_mots_de_passe_ne_sont_jamais_reecrits_dans_la_page(b_client, b_app):
    """Après une erreur de validation, les mots de passe ne reviennent pas."""
    jeton = re.search(r'name="csrf_token" value="([^"]+)"',
                      b_client.get("/inscription").get_data(as_text=True)).group(1)
    reponse = b_client.post("/inscription", data={
        "csrf_token": jeton, "site_web": "",
        "prenom": "Soa", "nom": "Rakoto", "pseudo": "soarakoto",
        "email": "soa@example.mg", "telephone": "+261 34 12 345 67",
        "ville": "Antananarivo", "date_naissance": "2001-04-12",
        "mot_de_passe": "MotDePasse2026!",
        "mot_de_passe_confirmation": "MotDePasse2026",  # faute voulue
        "niveau_allemand": "A1", "niveau_etudes": "bac",
        "experience": "quelques", "objectif": "aupair",
        "date_depart": "12-18", "disponibilite": "immediate",
        "motivation": "Je veux partir en Allemagne pour apprendre la langue. " * 2,
        "accepte_reglement": "1",
    })
    page = reponse.get_data(as_text=True)
    assert "MotDePasse2026" not in page, "le mot de passe a été réécrit dans la page"


def test_une_erreur_conserve_les_autres_reponses(b_client, b_app):
    """Se tromper sur un champ ne doit pas faire perdre les autres."""
    jeton = re.search(r'name="csrf_token" value="([^"]+)"',
                      b_client.get("/inscription").get_data(as_text=True)).group(1)
    reponse = b_client.post("/inscription", data={
        "csrf_token": jeton, "site_web": "", "prenom": "Soa", "nom": "Rakoto",
        "pseudo": "soarakoto", "email": "pas-un-email",  # erreur ici
        "telephone": "+261 34 12 345 67", "ville": "Antananarivo",
        "date_naissance": "2001-04-12",
        "mot_de_passe": "MotDePasse2026!",
        "mot_de_passe_confirmation": "MotDePasse2026!",
        "niveau_allemand": "A1", "niveau_etudes": "bac",
        "experience": "quelques", "objectif": "aupair",
        "date_depart": "12-18", "disponibilite": "immediate",
        "motivation": "Je veux partir en Allemagne pour apprendre la langue. " * 2,
        "accepte_reglement": "1",
    })
    page = reponse.get_data(as_text=True)
    assert 'value="Soa"' in page
    assert 'value="Antananarivo"' in page


def test_l_avancement_est_recalcule_apres_une_erreur():
    """Après un refus, le décompte repart des réponses déjà données."""
    etat = brouillon.etat_progression(
        inscriptions.CHAMPS, {"prenom": "Soa", "nom": "Rakoto"})
    assert etat["faits"] == 2
    phrase = brouillon.libelle_avancement(etat)
    assert phrase.startswith("2 sur ")
    assert "prenom" not in etat["restants"]


# ---------------------------------------------------------------------------
# 6. Les phrases sont en français correct (règle du fondateur : pas de « (s) »)
# ---------------------------------------------------------------------------
def test_aucune_forme_entre_parentheses_dans_les_phrases():
    etats = [
        brouillon.etat_progression(inscriptions.CHAMPS, {}),
        brouillon.etat_progression(inscriptions.CHAMPS, {"prenom": "Soa"}),
        brouillon.etat_progression(
            inscriptions.CHAMPS,
            {"prenom": "Soa", "nom": "R", "pseudo": "abc", "email": "a@b.mg",
             "telephone": "1", "ville": "A", "date_naissance": "2001-01-01"}),
        brouillon.etat_progression(
            inscriptions.CHAMPS,
            {c["nom"]: "x" for c in inscriptions.CHAMPS if c.get("obligatoire")}),
    ]
    for etat in etats:
        phrase = brouillon.libelle_avancement(etat)
        assert "(s)" not in phrase
        assert "(e)" not in phrase


def test_la_phrase_au_singulier_est_juste(monkeypatch):
    """« il reste 1 information », jamais « 1 informations »."""
    valeurs = {c["nom"]: "x" for c in inscriptions.CHAMPS if c.get("obligatoire")}
    valeurs.pop("prenom")
    phrase = brouillon.libelle_avancement(
        brouillon.etat_progression(inscriptions.CHAMPS, valeurs))
    assert "1 information obligatoire" in phrase
    assert "1 informations" not in phrase


def test_la_phrase_finale_ne_parle_pas_de_manque():
    valeurs = {c["nom"]: "x" for c in inscriptions.CHAMPS if c.get("obligatoire")}
    phrase = brouillon.libelle_avancement(
        brouillon.etat_progression(inscriptions.CHAMPS, valeurs))
    assert "tu peux envoyer" in phrase
    assert "reste" not in phrase


# ---------------------------------------------------------------------------
# 7. Le brouillon vieillit et s'efface
# ---------------------------------------------------------------------------
def test_un_brouillon_a_une_duree_de_vie():
    assert brouillon.DUREE_BROUILLON_JOURS > 0
    assert brouillon.DUREE_BROUILLON_JOURS <= 365


def test_la_cle_du_brouillon_est_versionnee():
    """Changer de clé, c'est laisser les vieux brouillons incompatibles
    derrière soi plutôt que de les relire de travers."""
    assert brouillon.CLE_BROUILLON.endswith(".v1")
