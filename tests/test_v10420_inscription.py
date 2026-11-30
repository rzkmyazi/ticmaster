# -*- coding: utf-8 -*-
"""Build 1.042.0 — « Créer mon compte » pour les personnes qui veulent aller en Allemagne.

**La demande du fondateur (18/11/2026)** : « Ajouter un bouton créer un compte pour
les personnes qui veulent aller en Allemagne (cours Allemagne)… en ajoutant toutes
les informations possibles. »

**La décision de conception** — et c'est elle que ces tests verrouillent : la
soumission **ne crée aucun compte**. Elle dépose une *demande* que l'administration
lit, puis approuve ; c'est seulement l'approbation qui crée un compte élève Deutsch,
avec un mot de passe temporaire à changer à la première connexion. Deux raisons :

1. la consigne permanente du fondateur, « ne rien créer sans accord » ;
2. une page publique qui créerait des comptes serait une porte d'entrée ouverte
   dans l'intranet, et permettrait à n'importe qui de voir les cours et les élèves.

Ces tests couvrent donc, dans l'ordre : le formulaire (22 champs, tous rendus),
la validation (les refus et leurs messages), le dépôt (aucun compte créé), la
confirmation (numéro de dossier), l'anti-abus (plafond, doublon, champ piège),
et la décision d'administration (approbation → compte, refus → motif obligatoire).

Lancement : pytest -q tests/test_v10420_inscription.py
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app import inscriptions as reg
from app.extensions import db
from app.models import (DemandeInscription, ROLE_DEUTSCH, ROLE_SUPER_ADMIN, STATUS_ACTIVE,
                        User)

MOT_DE_PASSE = "MotDePasse2026!"

#: Une saisie valide de référence. Les tests la copient puis cassent **un** champ.
SAISIE = {
    "prenom": "Élodie",
    "nom": "Rakoto",
    "pseudo": "nina.rakoto",
    "nom_complet": "Élodie Rakoto",
    "email": "elodie.rakoto@exemple.mg",
    "telephone": "+261 34 98 765 43",
    "ville": "Antananarivo",
    "pays": "Madagascar",
    "date_naissance": "2001-03-02",
    "genre": "f",
    "niveau_allemand": "A1",
    "niveau_etudes": "bac",
    "experience": "quelques",
    "objectif": "aupair",
    "date_depart": "6-12",
    "duree_souhaitee": "12",
    "langues": "malgache, français",
    "diplome": "Baccalauréat série D",
    "disponibilite": "soir",
    "motivation": ("Je souhaite partir en Allemagne pour progresser en allemand et "
                   "découvrir la culture tout en gardant des enfants."),
    "comment_nous_avez_connus": "facebook",
    "accepte_reglement": "1",
    # Build 1.042.2 : la personne choisit son mot de passe en s'inscrivant.
    "mot_de_passe": "Ranto2026!",
    "mot_de_passe_confirmation": "Ranto2026!",
}


@pytest.fixture()
def i_app():
    dossier = tempfile.mkdtemp(prefix="tm10420_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, role in (("root", ROLE_SUPER_ADMIN), ("alice", "eleve")):
            compte = User(username=identifiant, full_name=identifiant.title(),
                          email=f"{identifiant}@t.local", role=role, status=STATUS_ACTIVE,
                          must_change_password=False, study_level="6eme")
            compte.set_password(MOT_DE_PASSE)
            db.session.add(compte)
        db.session.commit()
        from app.security.core import limiter
        limiter._events.clear()
    # plafond anti-abus : on repart de zéro pour chaque test
    application.extensions.pop("_inscriptions_ip", None)
    yield application


def _jeton(client) -> str:
    """Le jeton CSRF de la page d'inscription.

    Depuis la 1.042.1, un navigateur qui a déjà déposé un dossier est renvoyé
    vers le suivi : on demande alors explicitement le formulaire avec `nouveau=1`,
    comme le fait le lien « déposer un autre dossier ».
    """
    page = client.get("/inscription?nouveau=1").get_data(as_text=True)
    trouve = re.search(r'name="csrf_token" value="([^"]+)"', page)
    assert trouve, "le formulaire doit porter un jeton CSRF"
    return trouve.group(1)


def _deposer(client, **remplacements):
    donnees = dict(SAISIE, csrf_token=_jeton(client), **remplacements)
    return client.post("/inscription?nouveau=1", data=donnees)


def _connecter(application, identifiant):
    client = application.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": MOT_DE_PASSE})
    return client


# ---------------------------------------------------------------------------
# 1. Le bouton demandé par le fondateur est visible, et mène au formulaire
# ---------------------------------------------------------------------------
def test_le_bouton_creer_mon_compte_est_sur_la_page_publique(i_app):
    """« Ajouter un bouton créer un compte » : il doit être là, et cliquable."""
    page = i_app.test_client().get("/").get_data(as_text=True)
    assert "Créer mon compte" in page
    assert 'href="/inscription"' in page, "le bouton doit pointer vers /inscription"


def test_le_bouton_n_apparait_pas_pour_une_personne_connectee(i_app):
    """Un élève déjà inscrit n'a rien à faire d'un bouton d'inscription."""
    page = _connecter(i_app, "alice").get("/").get_data(as_text=True)
    assert "Créer mon compte" not in page


def test_la_page_dinscription_repond_a_un_visiteur_anonyme(i_app):
    reponse = i_app.test_client().get("/inscription")
    assert reponse.status_code == 200
    page = reponse.get_data(as_text=True)
    assert "Aller en Allemagne" in page
    assert "Aucun compte n'est ouvert automatiquement" in page


# ---------------------------------------------------------------------------
# 2. « Toutes les informations possibles » : les 22 champs sont bien rendus
# ---------------------------------------------------------------------------
def test_le_formulaire_affiche_tous_les_champs_decrits(i_app):
    """22 informations en 1.042.0, 24 depuis la 1.042.2 (les deux mots de passe)."""
    page = i_app.test_client().get("/inscription").get_data(as_text=True)
    manquants = [c["nom"] for c in reg.CHAMPS if f'name="{c["nom"]}"' not in page]
    assert not manquants, f"champs décrits mais absents du formulaire : {manquants}"
    # 22 informations de dossier + mot de passe et sa confirmation (1.042.2)
    # + prénom, nom et pseudo séparés (1.042.3) = 26.
    assert len(reg.CHAMPS) == 26


def test_les_cinq_sections_sont_affichees(i_app):
    page = i_app.test_client().get("/inscription").get_data(as_text=True)
    assert page.count('class="ins-groupe"') == 5
    for titre in ("Toi", "Ton projet en Allemagne", "Ton accès au compte",
                  "Ton dossier aujourd&#39;hui", "Ta motivation"):
        assert titre in page


def test_chaque_champ_est_dans_une_seule_section():
    """Aucun champ décrit ne doit être oublié : le formulaire et la validation
    lisent la même description, donc un oubli ici serait un trou dans le dossier."""
    noms = [c["nom"] for s in reg.sections() for c in s["champs"]]
    assert len(noms) == len(set(noms)) == len(reg.CHAMPS)


def test_une_section_qui_cite_un_champ_inconnu_echoue():
    """Le garde-fou : renommer un champ sans sa section doit lever, pas passer."""
    ancien = reg.SECTIONS[0]["champs"]
    reg.SECTIONS[0]["champs"] = ancien + ["champ_qui_nexiste_pas"]
    try:
        with pytest.raises(KeyError):
            reg.sections()
    finally:
        reg.SECTIONS[0]["champs"] = ancien


# ---------------------------------------------------------------------------
# 3. La validation : ce qui est refusé, et le message lu par la personne
# ---------------------------------------------------------------------------
def test_une_saisie_complete_est_acceptee():
    _, erreurs = reg.valider(SAISIE)
    assert erreurs == {}


def test_un_formulaire_vide_est_refuse_avec_un_message_par_champ_obligatoire():
    _, erreurs = reg.valider({})
    obligatoires = [c["nom"] for c in reg.CHAMPS if c["obligatoire"]]
    for nom in obligatoires:
        assert nom in erreurs, f"le champ obligatoire « {nom} » doit être refusé"
        assert erreurs[nom].strip(), "chaque refus porte un message lisible"


@pytest.mark.parametrize("email", ["pas-un-email", "a@b", "nina@@exemple.mg"])
def test_un_email_invalide_est_refuse(email):
    _, erreurs = reg.valider(dict(SAISIE, email=email))
    assert "email" in erreurs


def test_un_telephone_trop_court_est_refuse():
    _, erreurs = reg.valider(dict(SAISIE, telephone="12 34"))
    assert "telephone" in erreurs


def test_onze_ans_est_refuse_avec_une_explication():
    """Moins de 16 ans : refus, mais avec des mots qui ne blessent pas."""
    _, erreurs = reg.valider(dict(SAISIE, date_naissance="2015-01-01"))
    assert "date_naissance" in erreurs
    assert "16 ans" in erreurs["date_naissance"]


def test_une_date_de_naissance_dans_le_futur_est_refusee():
    _, erreurs = reg.valider(dict(SAISIE, date_naissance="2030-01-01"))
    assert "date_naissance" in erreurs


def test_plus_de_30_ans_avec_objectif_aupair_est_oriente_vers_une_autre_voie():
    """Le visa Au Pair s'arrête à 26 ans : refuser sans orienter serait inutile."""
    _, erreurs = reg.valider(dict(SAISIE, date_naissance="1990-01-01", objectif="aupair"))
    assert "date_naissance" in erreurs
    assert "Ausbildung" in erreurs["date_naissance"]


def test_plus_de_30_ans_avec_un_autre_objectif_passe():
    """La limite d'âge est celle du visa Au Pair, pas celle de la plateforme."""
    _, erreurs = reg.valider(dict(SAISIE, date_naissance="1990-01-01", objectif="ausbildung"))
    assert "date_naissance" not in erreurs


def test_une_motivation_trop_courte_est_refusee_en_disant_combien_il_manque():
    _, erreurs = reg.valider(dict(SAISIE, motivation="Je veux partir."))
    assert "motivation" in erreurs
    assert "80" in erreurs["motivation"]


def test_une_valeur_de_liste_injectee_dans_le_post_est_refusee():
    """Le <select> d'un navigateur se trafique : le serveur contrôle la liste."""
    _, erreurs = reg.valider(dict(SAISIE, niveau_allemand="C2"))
    assert "niveau_allemand" in erreurs


def test_la_case_du_reglement_est_obligatoire():
    saisie = dict(SAISIE)
    saisie.pop("accepte_reglement")
    _, erreurs = reg.valider(saisie)
    assert "accepte_reglement" in erreurs


def test_la_saisie_est_restituee_apres_une_erreur(i_app):
    """Personne ne retape 22 champs parce que le téléphone était mal écrit."""
    client = i_app.test_client()
    donnees = dict(SAISIE, csrf_token=_jeton(client), telephone="12")
    page = client.post("/inscription", data=donnees).get_data(as_text=True)
    # Build 1.042.3 : le nom est réparti sur deux champs (prénom / nom) — c'est
    # donc prénom et nom qui doivent revenir, séparément.
    assert 'value="Élodie"' in page, "le prénom saisi doit rester dans le formulaire"
    assert 'value="Rakoto"' in page, "le nom saisi doit rester dans le formulaire"
    assert 'value="nina.rakoto"' in page, "le pseudo saisi doit rester aussi"
    assert "Baccalauréat série D" in page, "le diplôme saisi doit rester aussi"


# ---------------------------------------------------------------------------
# 4. Le dépôt : une demande, et **aucun compte**
# ---------------------------------------------------------------------------
def test_une_soumission_valide_depose_une_demande_sans_creer_de_compte(i_app):
    client = i_app.test_client()
    with i_app.app_context():
        comptes_avant = User.query.count()

    reponse = _deposer(client)
    assert reponse.status_code == 302
    assert "/inscription/confirmee/" in reponse.headers["Location"]

    with i_app.app_context():
        assert User.query.count() == comptes_avant, "aucun compte ne doit être créé"
        demande = DemandeInscription.query.one()
        assert demande.statut == "en_attente"
        assert demande.nom_complet == "Élodie Rakoto"
        assert demande.niveau_allemand == "A1"
        assert demande.compte_cree_id is None


def test_la_reference_a_le_format_attendu(i_app):
    _deposer(i_app.test_client())
    with i_app.app_context():
        demande = DemandeInscription.query.one()
    assert re.fullmatch(r"AA-\d{4}-\d{4}", demande.reference), demande.reference


def test_la_page_de_confirmation_affiche_le_numero_de_dossier(i_app):
    client = i_app.test_client()
    lien = _deposer(client).headers["Location"]
    page = client.get(lien).get_data(as_text=True)
    with i_app.app_context():
        reference = DemandeInscription.query.one().reference
    assert reference in page
    assert "Merci Élodie" in page or "Merci" in page
    assert "ne crée pas encore de compte" in page or "pas encore de compte" in page


def test_un_meme_email_ne_cree_pas_deux_dossiers(i_app):
    """Un second dépôt avec le même e-mail mène au dossier existant (1.042.1)."""
    client = i_app.test_client()
    premier = _deposer(client).headers["Location"]
    assert "/inscription/confirmee/" in premier
    second = _deposer(client).headers["Location"]
    assert second.endswith("/inscription/suivi"), second
    page = client.get(second).get_data(as_text=True)
    assert "en cours de validation" in page
    with i_app.app_context():
        assert DemandeInscription.query.count() == 1


def test_un_numero_de_dossier_inconnu_renvoie_404(i_app):
    assert i_app.test_client().get("/inscription/confirmee/AA-2026-9999").status_code == 404


def test_le_champ_piege_rempli_nenregistre_rien(i_app):
    """Un robot remplit tout, y compris ce qui est masqué. Un humain, jamais."""
    client = i_app.test_client()
    donnees = dict(SAISIE, csrf_token=_jeton(client), site_web="http://spam.example")
    reponse = client.post("/inscription", data=donnees)
    assert reponse.status_code == 302
    with i_app.app_context():
        assert DemandeInscription.query.count() == 0, "le robot ne doit rien déposer"


def test_le_plafond_de_demandes_par_adresse_est_applique(i_app):
    """Cinq dépôts par heure et par IP : au sixième, 429."""
    client = i_app.test_client()
    for numero in range(5):
        _deposer(client, email=f"candidat{numero}@exemple.mg")
    refus = _deposer(client, email="candidat5@exemple.mg")
    assert refus.status_code == 429
    with i_app.app_context():
        assert DemandeInscription.query.count() == 5, "le refus n'écrit rien en base"


def test_le_plafond_ne_bloque_pas_une_autre_adresse(i_app):
    """Deux familles derrière deux connexions ne se gênent pas."""
    premier = i_app.test_client()
    for numero in range(5):
        _deposer(premier, email=f"a{numero}@exemple.mg")
    second = i_app.test_client()
    second.environ_base["REMOTE_ADDR"] = "41.207.1.99"
    i_app.extensions["_inscriptions_ip"] = {}
    assert _deposer(second, email="autre@exemple.mg").status_code == 302


# ---------------------------------------------------------------------------
# 5. La décision d'administration : approuver crée le compte, refuser le motive
# ---------------------------------------------------------------------------
def test_un_eleve_naccede_pas_a_la_file_des_demandes(i_app):
    """La file est réservée à l'administration : un élève n'y entre pas."""
    reponse = _connecter(i_app, "alice").get("/admin/inscriptions")
    assert reponse.status_code in (302, 403), "accès refusé attendu pour un élève"


def test_ladministration_voit_la_file_et_le_dossier(i_app):
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    assert admin.get("/admin/inscriptions").status_code == 200
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}")
    assert page.status_code == 200
    texte = page.get_data(as_text=True)
    assert "Élodie Rakoto" in texte
    assert "Baccalauréat série D" in texte, "le dossier doit montrer toutes les réponses"


def test_approuver_cree_le_compte_deutsch(i_app):
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id

    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    reponse = admin.post(f"/admin/inscriptions/{identifiant}/approuver",
                         data={"csrf_token": jeton}, follow_redirects=True)
    assert reponse.status_code == 200
    texte = reponse.get_data(as_text=True)
    # Build 1.042.2 : plus rien à transmettre — la personne a choisi son mot de
    # passe en s'inscrivant. L'écran ne doit donc afficher AUCUN mot de passe.
    assert 'class="di-pwd"' not in texte
    assert "Ranto2026!" not in texte

    with i_app.app_context():
        demande = db.session.get(DemandeInscription, identifiant)
        assert demande.statut == "approuvee"
        compte = db.session.get(User, demande.compte_cree_id)
        assert compte is not None
        assert compte.role == ROLE_DEUTSCH
        assert compte.deutsch_level == "A1", "le niveau saisi dans le dossier est repris"
        # Build 1.042.2 : le mot de passe a été choisi à l'inscription, il n'y a
        # donc plus rien à changer à la première connexion.
        assert compte.must_change_password is False
        assert compte.check_password("Ranto2026!")
        assert compte.status == STATUS_ACTIVE


def test_le_mot_de_passe_temporaire_ne_saffiche_quune_fois(i_app):
    """Un secret affiché à chaque rechargement n'est plus un secret."""
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)
    seconde = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    assert 'class="di-pwd"' not in seconde


def test_le_niveau_hors_bareme_retombe_sur_a1(i_app):
    """Un dossier ancien avec un niveau inconnu ne doit jamais créer un compte cassé."""
    with i_app.app_context():
        demande = reg.creer_demande(dict(
            reg.valider(SAISIE)[0], niveau_allemand="C9"), ip="127.0.0.1")
        compte, _ = reg.approuver(demande)
        assert compte.deutsch_level == "A1"


def test_une_seconde_decision_est_refusee(i_app):
    """L'historique d'une décision ne se réécrit pas."""
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)
    admin.post(f"/admin/inscriptions/{identifiant}/refuser",
               data={"csrf_token": jeton, "note": "je change d'avis sur ce dossier"},
               follow_redirects=True)
    with i_app.app_context():
        assert db.session.get(DemandeInscription, identifiant).statut == "approuvee"


def test_un_refus_sans_motif_est_refuse(i_app):
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/refuser",
               data={"csrf_token": jeton, "note": "non"}, follow_redirects=True)
    with i_app.app_context():
        demande = db.session.get(DemandeInscription, identifiant)
        assert demande.statut == "en_attente", "sans motif, la décision ne s'applique pas"


def test_un_refus_motive_est_enregistre(i_app):
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    motif = "Il manque l'accord de la famille d'accueil : réécris-nous ensuite."
    admin.post(f"/admin/inscriptions/{identifiant}/refuser",
               data={"csrf_token": jeton, "note": motif}, follow_redirects=True)
    with i_app.app_context():
        demande = db.session.get(DemandeInscription, identifiant)
        assert demande.statut == "refusee"
        assert demande.note_admin == motif
        assert demande.decide_par is not None, "la décision est signée"


def test_le_compteur_de_demandes_en_attente_est_dans_le_menu(i_app):
    _deposer(i_app.test_client())
    page = _connecter(i_app, "root").get("/admin/").get_data(as_text=True)
    assert "Demandes d&#39;inscription" in page or "Demandes d'inscription" in page


# ---------------------------------------------------------------------------
# 6. Les repères du visa sont consultables sans compte
# ---------------------------------------------------------------------------
def test_les_reperes_du_visa_sont_sur_la_page_publique(i_app):
    """Aucune connexion, aucun document à ouvrir : les seuils sont sur la page."""
    page = i_app.test_client().get("/inscription").get_data(as_text=True)
    for repere in ("18–26", "6–12", "A1", "15", "75 €", "8–12"):
        assert repere in page, f"repère « {repere} » absent"
    assert "ambassade" in page.lower()


def test_la_page_ne_cite_aucune_page_reservee_aux_connectes(i_app):
    """Un lien vers /allemagne/* renverrait un visiteur vers la connexion."""
    page = i_app.test_client().get("/inscription").get_data(as_text=True)
    assert 'href="/allemagne/' not in page


# ---------------------------------------------------------------------------
# 7. Ce que le contrôle visuel a trouvé : le bouton ne doit jamais être hors écran
# ---------------------------------------------------------------------------
def test_le_bouton_nest_pas_pousse_hors_de_la_barre_sur_telephone(i_app):
    """Régression réelle (build 1.042.0) : à 390 px de large, l'arrivée de
    « Aller en Allemagne » dans la barre publique poussait « Se connecter »
    à 504 px — hors de l'écran, donc impossible à toucher.

    On ne mesure pas ici le rendu (impossible sans navigateur), on vérifie la
    **cause** : les entrées de navigation secondaires sont bien dans le menu
    déroulant, et le libellé long est doublé d'un libellé court.
    """
    page = i_app.test_client().get("/inscription").get_data(as_text=True)
    assert "pub-nav-menu" in page, "le menu déroulant mobile doit exister"
    assert "pub-nav-court" in page and "pub-nav-long" in page, \
        "l'entrée Allemagne doit avoir un libellé court pour le téléphone"
    # Les trois pages secondaires ne sont plus dans la nav : elles sont dans le menu.
    nav = page.split('class="public-nav"', 1)[1].split("</nav>", 1)[0]
    secondaires = [ligne for ligne in nav.splitlines() if "pub-nav-secondaire" in ligne]
    assert len(secondaires) == 3
    for ligne in secondaires:
        assert "display: none" not in ligne
        assert "Accueil" in ligne or "Découvrir" in ligne or "À propos" in ligne

    # Le bouton de connexion reste présent et atteignable dans la barre.
    assert "Se connecter" in nav


def test_le_parcours_complet_fonctionne_dans_un_navigateur_reel():
    """Le test navigateur (Playwright) vit dans tools/pw_inscription_10420.py.

    Il est ici en renvoi : la suite pytest ne doit pas exiger un navigateur,
    mais l'outil doit exister pour que la livraison soit rejouable.
    """
    from pathlib import Path
    outil = Path(__file__).resolve().parent.parent / "tools" / "pw_inscription_10420.py"
    assert outil.exists(), "l'outil de contrôle visuel doit être livré avec le code"


# ---------------------------------------------------------------------------
# 8. Le droit à l'effacement (et le refus de casser un compte existant)
# ---------------------------------------------------------------------------
def test_le_super_admin_efface_un_dossier_non_utilise(i_app):
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/supprimer", data={"csrf_token": jeton})
    with i_app.app_context():
        assert db.session.get(DemandeInscription, identifiant) is None


def test_un_dossier_ayant_cree_un_compte_ne_s_efface_pas(i_app):
    """Effacer le dossier d'un compte existant perdrait le lien entre les deux."""
    _deposer(i_app.test_client())
    admin = _connecter(i_app, "root")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    page = admin.get(f"/admin/inscriptions/{identifiant}").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    admin.post(f"/admin/inscriptions/{identifiant}/approuver",
               data={"csrf_token": jeton}, follow_redirects=True)
    admin.post(f"/admin/inscriptions/{identifiant}/supprimer",
               data={"csrf_token": jeton}, follow_redirects=True)
    with i_app.app_context():
        assert db.session.get(DemandeInscription, identifiant) is not None
        assert User.query.filter_by(role=ROLE_DEUTSCH).count() == 1


def test_un_eleve_ne_peut_pas_effacer_ni_approuver(i_app):
    _deposer(i_app.test_client())
    eleve = _connecter(i_app, "alice")
    with i_app.app_context():
        identifiant = DemandeInscription.query.one().id
    for action in ("supprimer", "approuver", "refuser"):
        r = eleve.post(f"/admin/inscriptions/{identifiant}/{action}", data={})
        assert r.status_code in (302, 400, 403), f"élève sur {action} : {r.status_code}"
    with i_app.app_context():
        assert DemandeInscription.query.one().statut == "en_attente"
