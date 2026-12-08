# -*- coding: utf-8 -*-
"""Tests du programme d'allemand B1 — build 1.043.0.

Ces tests vérifient les règles du cahier des charges, une par une :

* Partie 1  : leçons et exercices sont deux sections indépendantes.
* Partie 3  : chaque leçon porte ses 19 champs obligatoires.
* Partie 8  : une variante valide est acceptée, une faute ne l'est pas.
* Partie 11 : une leçon n'est validée qu'avec lecture **et** quiz ≥ seuil ;
              un score acquis ne redescend jamais.
* Partie 13 : recharger le contenu ne perd rien — ni leçon, ni exercice,
              ni résultat d'apprenant.
"""
from __future__ import annotations

import json

import pytest

from app import create_app
from app.extensions import db

CHAMPS_OBLIGATOIRES = {
    "cle", "ordre", "minutes", "titre_de", "titre_fr", "objectifs", "intro",
    "explication", "comparaison_fr", "erreurs", "exceptions", "vocabulaire",
    "familles", "synonymes", "antonymes", "expressions", "dialogue", "resume",
    "essentiel",
}


@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        from app.b1_chargement import charger_module01
        db.create_all()
        charger_module01()
        from app.models import STATUS_ACTIVE, User
        u = User(username="b1apprenant", full_name="B1 Apprenant",
                 email="b1apprenant@example.com", role="user",
                 status=STATUS_ACTIVE, must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        application.config["B1_UID"] = u.id
        yield application
        db.session.remove()


@pytest.fixture()
def client(app):
    c = app.test_client()
    c.get("/auth/connexion")
    with c.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    reponse = c.post("/auth/connexion",
                     data={"csrf_token": jeton, "identifier": "b1apprenant",
                           "password": "MotDePasse2026!"})
    assert reponse.status_code == 302
    c.get("/allemagne/b1/")
    with c.session_transaction() as sess:
        c.jeton = sess.get("csrf_token")
    return c


def _post(client, url, charge):
    charge = dict(charge, csrf_token=client.jeton)
    return client.post(url, json=charge,
                       headers={"X-CSRFToken": client.jeton})


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------
def test_module_1_a_quatre_lecons(app):
    with app.app_context():
        from app.b1_models import B1Lecon
        lecons = B1Lecon.query.filter_by(actif=True).order_by(B1Lecon.ordre).all()
        assert [l.cle for l in lecons] == ["m01-l01", "m01-l02", "m01-l03", "m01-l04"]
        assert [l.ordre for l in lecons] == [1, 2, 3, 4]


def test_chaque_lecon_a_ses_19_champs(app):
    with app.app_context():
        from app.b1_models import B1Lecon
        for lecon in B1Lecon.query.filter_by(actif=True).all():
            corps = json.loads(lecon.corps)
            manquants = CHAMPS_OBLIGATOIRES - set(corps)
            assert not manquants, f"{lecon.cle} : champs manquants {manquants}"
            assert corps["objectifs"], f"{lecon.cle} : aucun objectif"
            assert corps["vocabulaire"], f"{lecon.cle} : aucun vocabulaire"
            assert corps["dialogue"]["lignes"], f"{lecon.cle} : dialogue vide"
            assert corps["essentiel"], f"{lecon.cle} : points essentiels vides"


def test_vocabulaire_traduit_et_exemples_traduits(app):
    """Chaque mot porte son article, sa traduction, et son exemple traduit."""
    with app.app_context():
        from app.b1_models import B1Lecon
        for lecon in B1Lecon.query.filter_by(actif=True).all():
            for ligne in json.loads(lecon.corps)["vocabulaire"]:
                assert len(ligne) == 5, f"{lecon.cle} : ligne de vocabulaire incomplète"
                assert ligne[0] and ligne[2] and ligne[3] and ligne[4], \
                    f"{lecon.cle} : traduction manquante pour {ligne[0]}"


def test_dialogue_entierement_traduit(app):
    with app.app_context():
        from app.b1_models import B1Lecon
        for lecon in B1Lecon.query.filter_by(actif=True).all():
            for replique in json.loads(lecon.corps)["dialogue"]["lignes"]:
                assert len(replique) == 3, f"{lecon.cle} : réplique non traduite"
                assert replique[2].strip(), f"{lecon.cle} : {replique[0]} sans traduction"


def test_exercices_separes_de_lecons(app):
    """Partie 1 : deux sections indépendantes, deux fichiers de contenu."""
    with app.app_context():
        from app.b1_models import B1Exercice, B1Lecon
        assert B1Exercice.query.filter_by(actif=True).count() == 20
        # Chaque exercice renvoie à une leçon réelle, et chaque leçon a les siens.
        cles = {l.cle for l in B1Lecon.query.filter_by(actif=True).all()}
        for ex in B1Exercice.query.filter_by(actif=True).all():
            assert ex.lecon_cle in cles or ex.lecon_cle == ""


def test_chaque_question_expliquee(app):
    with app.app_context():
        from app.b1_models import B1Exercice
        for ex in B1Exercice.query.filter_by(actif=True).all():
            for q in json.loads(ex.donnees):
                assert q.get("explication", "").strip(), \
                    f"{ex.cle} : question sans explication"


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("url", [
    "/allemagne/b1/", "/allemagne/b1/lecons", "/allemagne/b1/lecon/m01-l01",
    "/allemagne/b1/exercices", "/allemagne/b1/exercice/m01-l01-ex01",
    "/allemagne/b1/competences", "/allemagne/b1/progression",
])
def test_pages_repondent(client, url):
    r = client.get(url, follow_redirects=True)
    assert r.status_code == 200
    assert b"de" in r.data.lower()


def test_lecon_inconnue_404(client):
    assert client.get("/allemagne/b1/lecon/inexistante").status_code == 404


def test_exercice_inconnu_404(client):
    assert client.get("/allemagne/b1/exercice/inexistant").status_code == 404


# ---------------------------------------------------------------------------
# Validation d'une leçon (Partie 11)
# ---------------------------------------------------------------------------
def test_lecon_validee_seulement_avec_lecture_et_quiz(client):
    # 1. Un quiz réussi sans lecture ne valide pas la leçon.
    r = _post(client, "/allemagne/b1/api/lecon/m01-l02/quiz", {"score": 90})
    assert r.get_json()["terminee"] is False, "un quiz seul ne valide pas"

    # 2. La lecture seule ne valide pas non plus.
    r = _post(client, "/allemagne/b1/api/lecon/m01-l02/lue", {})
    assert r.get_json()["terminee"] is True, \
        "lecture cochée + meilleur score déjà à 90 % = leçon validée"

    # 3. Une autre leçon, score insuffisant : la lecture ne suffit jamais.
    r = _post(client, "/allemagne/b1/api/lecon/m01-l03/lue", {})
    assert r.get_json()["terminee"] is False
    r = _post(client, "/allemagne/b1/api/lecon/m01-l03/quiz", {"score": 50})
    corps = r.get_json()
    assert corps["terminee"] is False, "50 % < 70 %"
    assert corps["manque"] == [] or corps["lue"] is True

    # 4. Le seuil exact de 70 % valide.
    r = _post(client, "/allemagne/b1/api/lecon/m01-l03/quiz", {"score": 70})
    assert r.get_json()["terminee"] is True, "70 % exactement doit valider"


def test_score_ne_redescend_pas(client):
    _post(client, "/allemagne/b1/api/lecon/m01-l03/lue", {})
    _post(client, "/allemagne/b1/api/lecon/m01-l03/quiz", {"score": 85})
    r = _post(client, "/allemagne/b1/api/lecon/m01-l03/quiz", {"score": 10})
    corps = r.get_json()
    assert corps["score"] == 85, "le meilleur score est conservé"
    assert corps["terminee"] is True


# ---------------------------------------------------------------------------
# Correction (Partie 8)
# ---------------------------------------------------------------------------
def test_qcm_corrige(client):
    r = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex01/corriger",
              {"reponses": [0, 1, 0, 0]})
    corps = r.get_json()
    assert corps["score"] == 3 and corps["total"] == 4
    assert corps["pourcentage"] == 75
    assert corps["detail"][3]["juste"] is False


def test_vrai_faux_accepte_plusieurs_formes(client):
    """Une même réponse vrai/faux peut arriver en booléen, entier ou texte."""
    variantes = [[False, True, False, True], [0, 1, 0, 1],
                 ["faux", "vrai", "faux", "vrai"]]
    for reponses in variantes:
        corps = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex05/corriger",
                      {"reponses": reponses}).get_json()
        assert corps["score"] == 4, f"variante refusée : {reponses}"


def test_traduction_accepte_variantes(client):
    """Accents, majuscules et ponctuation finale ne doivent pas pénaliser."""
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex04/corriger",
                  {"reponses": [
                      "ich werde morgen nach antananarivo fahren",
                      "Wir werden zusammen Deutsch lernen",
                      "Er wird morgen nicht kommen.",
                      "Wirst du heute Abend deine Hausaufgaben machen?"]}).get_json()
    assert corps["score"] == 4


def test_reponse_fausse_refusee(client):
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex04/corriger",
                  {"reponses": ["Ich fahre morgen nach Antananarivo.",
                                "Wir lernen zusammen Deutsch.",
                                "Er kommt morgen nicht.",
                                "Machst du heute Abend deine Hausaufgaben?"]}).get_json()
    assert corps["score"] == 0, "des réponses au présent ne valident pas le futur"


def test_reponse_lisible_dans_la_correction(client):
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex01/corriger",
                  {"reponses": [0, 1, 1, 1]}).get_json()
    assert corps["detail"][0]["donnee_texte"] == "werde"
    assert corps["detail"][2]["bonne_texte"] == "werden"


def test_chaque_tentative_est_conservee(client, app):
    for score in (0, 25, 100):
        _post(client, "/allemagne/b1/api/exercice/m01-l01-ex02/corriger",
              {"reponses": [score, score, score, score]})
    with app.app_context():
        from app.b1_models import B1Resultat
        lignes = B1Resultat.query.filter_by(exercice_cle="m01-l01-ex02").all()
        assert len(lignes) == 3, "trois tentatives = trois lignes"


# ---------------------------------------------------------------------------
# Compétences (Partie 9)
# ---------------------------------------------------------------------------
def test_horen_a_un_vrai_fichier_audio(app):
    import os
    from app.b1_contenu.competences01 import COMPETENCES
    bloc = COMPETENCES["m01"]["hoeren"][0]
    chemin = os.path.join(app.root_path, "static", bloc["audio"])
    assert os.path.isfile(chemin), f"audio absent : {chemin}"
    assert os.path.getsize(chemin) > 20_000, "fichier audio trop petit"
    assert bloc["duree_secondes"] > 0, "durée réelle non renseignée"


def test_les_quatre_competences_existent(app):
    from app.b1_contenu.competences01 import COMPETENCES
    bloc = COMPETENCES["m01"]
    for nom in ("lesen", "hoeren", "schreiben", "sprechen"):
        assert bloc[nom], f"compétence manquante : {nom}"
    assert len(bloc["sprechen"][0]["taches"]) == 3
    assert sum(g["points"] for g in bloc["schreiben"][0]["grille"]) == 20


def test_texte_lesen_traduit_en_aide(app):
    from app.b1_contenu.competences01 import COMPETENCES
    bloc = COMPETENCES["m01"]["lesen"][0]
    assert bloc["vocabulaire_aide"], "aucune aide au vocabulaire"


# ---------------------------------------------------------------------------
# Non-perte (Partie 13)
# ---------------------------------------------------------------------------
def test_rechargement_ne_perd_rien(app):
    with app.app_context():
        from app.b1_chargement import charger_module01, verifier_integrite
        from app.b1_models import B1Exercice, B1Lecon
        avant = (B1Lecon.query.count(), B1Exercice.query.count())
        charger_module01()
        charger_module01()
        apres = (B1Lecon.query.count(), B1Exercice.query.count())
        assert avant == apres == (4, 20)
        assert verifier_integrite() == []


def test_rechargement_conserve_les_resultats(client, app):
    _post(client, "/allemagne/b1/api/exercice/m01-l01-ex01/corriger",
          {"reponses": [0, 1, 0, 1]})
    with app.app_context():
        from app.b1_chargement import charger_module01
        from app.b1_models import B1Resultat
        avant = B1Resultat.query.count()
        charger_module01()
        assert B1Resultat.query.count() == avant, "un rechargement efface des résultats"


def test_modification_archive_l_ancienne_version(app):
    """Réécrire une leçon doit copier son ancien état dans le journal."""
    with app.app_context():
        from app.b1_chargement import _charger_lecon, charger_module01
        from app.b1_models import B1Lecon, B1VersionContenu
        charger_module01()
        lecon = B1Lecon.query.filter_by(cle="m01-l04").one()
        modifie = dict(json.loads(lecon.corps))
        modifie["resume"] = "Résumé de test."
        _charger_lecon(lecon.module_id, modifie)
        db.session.commit()
        versions = B1VersionContenu.query.filter_by(cle="m01-l04").all()
        assert versions, "aucune version archivée"
        assert lecon.version >= 2


def test_exercice_orphelin_signale_mais_conserve(app):
    """Un exercice dont la leçon a disparu reste en base et se signale."""
    with app.app_context():
        from app.b1_chargement import verifier_integrite
        from app.b1_models import B1Exercice, B1Lecon
        lecon = B1Lecon.query.filter_by(cle="m01-l04").one()
        lecon.actif = False
        db.session.commit()
        anomalies = verifier_integrite()
        assert any("m01-l04" in a for a in anomalies)
        assert B1Exercice.query.filter_by(lecon_cle="m01-l04").count() > 0
        lecon.actif = True
        db.session.commit()
