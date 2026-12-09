# -*- coding: utf-8 -*-
"""Tests du programme d'allemand B1 — refonte 12 modules (build 1.045.0).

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
        from app.b1_chargement import charger_programme
        db.create_all()
        charger_programme()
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
def test_douze_modules_charges(app):
    """La refonte couvre les 12 chapitres du sommaire du manuel."""
    with app.app_context():
        from app.b1_models import B1Module
        modules = B1Module.query.filter_by(actif=True).order_by(B1Module.numero).all()
        assert [m.cle for m in modules] == [f"m{i:02d}" for i in range(1, 13)]
        assert [m.numero for m in modules] == list(range(1, 13))
        assert all(m.titre_de and m.titre_fr and m.grammaire for m in modules)


def test_chaque_module_a_ses_lecons_numerotees(app):
    """Les leçons d'un module sont numérotées 1..n sans trou."""
    with app.app_context():
        from app.b1_models import B1Lecon, B1Module
        for module in B1Module.query.filter_by(actif=True).all():
            lecons = (B1Lecon.query.filter_by(module_id=module.id, actif=True)
                      .order_by(B1Lecon.ordre).all())
            assert lecons, f"{module.cle} : aucune leçon"
            assert [l.ordre for l in lecons] == list(range(1, len(lecons) + 1))
            assert all(l.cle.startswith(module.cle + "-") for l in lecons)


def test_le_programme_couvre_les_douze_chapitres(app):
    """Chaque chapitre du manuel est représenté par un module."""
    from app.b1_contenu import MODULES
    attendus = ["Gute Reise!", "Das ist ja praktisch!", "Veränderungen",
                "Arbeitswelt", "Umweltfreundlich?", "Blick nach vorn",
                "Zwischenmenschliches", "Rund um Körper und Geist",
                "Kunststücke", "Miteinander", "Stadt, Land, Fluss",
                "Geld regiert die Welt?"]
    assert [m["titre_de"] for m in MODULES] == attendus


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
        from app.b1_contenu.exercices_modules_all import EXERCICES
        assert B1Exercice.query.filter_by(actif=True).count() == len(EXERCICES)
        assert len(EXERCICES) >= 100, "un exercice par leçon au minimum"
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
    variantes = [[False, True, True, False], [0, 1, 1, 0],
                 ["faux", "vrai", "vrai", "faux"]]
    for reponses in variantes:
        corps = _post(client, "/allemagne/b1/api/exercice/m01-l01-ex05/corriger",
                      {"reponses": reponses}).get_json()
        assert corps["score"] == 4, f"variante refusée : {reponses}"


def test_traduction_accepte_variantes(client):
    """Accents, majuscules et ponctuation finale ne doivent pas pénaliser."""
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l04-ex03/corriger",
                  {"reponses": [
                      "die landschaft hat mir sehr gefallen",
                      "Wir waren zwei Wochen am Meer",
                      "Obwohl das Hotel teuer ist, gefällt es mir.",
                      "ich kann ihnen diese region empfehlen"]}).get_json()
    assert corps["score"] == 4


def test_reponse_fausse_refusee(client):
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l04-ex03/corriger",
                  {"reponses": ["Ich habe die Landschaft gemocht.",
                                "Wir bleiben zwei Wochen am Meer.",
                                "Das Hotel ist teuer, aber es gefällt mir.",
                                "Ich empfehle diese Region."]}).get_json()
    assert corps["score"] == 0, "une autre formulation n'est pas la traduction attendue"


def test_reponse_lisible_dans_la_correction(client):
    corps = _post(client, "/allemagne/b1/api/exercice/m01-l03-ex01/corriger",
                  {"reponses": [0, 1, 2, 1]}).get_json()
    assert corps["detail"][0]["donnee_texte"] == "Obwohl"
    assert corps["detail"][2]["bonne_texte"] == "Trotz"
    assert corps["detail"][3]["juste"] is False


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
    """Les quatre compétences restent disponibles dans « Compréhension »."""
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
        from app.b1_chargement import charger_programme, verifier_integrite
        from app.b1_models import B1Exercice, B1Lecon
        avant = (B1Lecon.query.count(), B1Exercice.query.count())
        charger_programme()
        charger_programme()
        apres = (B1Lecon.query.count(), B1Exercice.query.count())
        assert avant == apres
        assert avant[0] >= 42 and avant[1] >= 104
        assert verifier_integrite() == []


def test_rechargement_conserve_les_resultats(client, app):
    _post(client, "/allemagne/b1/api/exercice/m01-l01-ex01/corriger",
          {"reponses": [0, 1, 0, 1]})
    with app.app_context():
        from app.b1_chargement import charger_programme
        from app.b1_models import B1Resultat
        avant = B1Resultat.query.count()
        charger_programme()
        assert B1Resultat.query.count() == avant, "un rechargement efface des résultats"


def test_modification_archive_l_ancienne_version(app):
    """Réécrire une leçon doit copier son ancien état dans le journal."""
    with app.app_context():
        from app.b1_chargement import _charger_lecon, charger_programme
        from app.b1_models import B1Lecon, B1VersionContenu
        charger_programme()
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


# ---------------------------------------------------------------------------
# NON-RÉGRESSION — le programme vide en production (build 1.044.1)
# ---------------------------------------------------------------------------
# Le build 1.043.0 a été déployé avec succès et a servi un programme **vide**
# pendant que les 1 857 tests restaient au vert. Cause : `difficulte` était
# déclaré `String(12)` et la valeur « intermédiaire » en fait 13. SQLite ne
# vérifie pas la longueur d'un VARCHAR, PostgreSQL la refuse. L'INSERT
# échouait, l'exception était journalisée puis ignorée, et la table restait
# vide. Ces tests vérifient désormais la longueur, pas seulement la présence.
def test_aucune_valeur_ne_depasse_sa_colonne(app):
    """Toute chaîne écrite doit tenir dans la colonne qui la reçoit."""
    from app.b1_chargement import verifier_longueurs
    with app.app_context():
        anomalies = verifier_longueurs()
        assert anomalies == [], (
            "des valeurs dépassent leur colonne : PostgreSQL refusera l'INSERT "
            "là où SQLite laisse passer\n  " + "\n  ".join(anomalies))


def test_la_difficulte_intermediaire_tient_dans_sa_colonne(app):
    """Le cas exact du bug : « intermédiaire » fait 13 caractères."""
    from app.b1_models import B1Exercice
    with app.app_context():
        longueur = B1Exercice.__table__.columns["difficulte"].type.length
        assert longueur is not None and longueur >= len("intermédiaire"), (
            f"difficulte est String({longueur}) : « intermédiaire » (13 "
            "caractères) ne peut pas être inséré sur PostgreSQL")


def test_le_controle_de_longueur_detecte_vraiment_une_erreur(app):
    """Un garde-fou qui ne détecte rien ne protège de rien : on le piège."""
    from app.b1_chargement import verifier_longueurs
    from app.b1_models import B1Exercice
    with app.app_context():
        colonne = B1Exercice.__table__.columns["difficulte"]
        ancien = colonne.type.length
        try:
            colonne.type.length = 12          # l'état fautif du build 1.043.0
            anomalies = verifier_longueurs()
            assert anomalies, "le contrôle aurait dû signaler le dépassement"
            assert any("intermédiaire" in a for a in anomalies)
        finally:
            colonne.type.length = ancien


def test_le_chargement_refuse_un_contenu_incoherent_avant_ecriture(app):
    """Un contenu refusé ne doit laisser aucune trace partielle en base."""
    from app.b1_chargement import charger_programme
    from app.b1_models import B1Exercice
    from app.extensions import db as _db
    with app.app_context():
        colonne = B1Exercice.__table__.columns["difficulte"]
        ancien = colonne.type.length
        try:
            colonne.type.length = 12
            with pytest.raises(ValueError) as err:
                charger_programme()
            assert "refusé avant écriture" in str(err.value)
        finally:
            colonne.type.length = ancien
            _db.session.rollback()
    # Le contenu reste intact et rechargeable.
    with app.app_context():
        historique = charger_programme()
        assert historique["lecons"] == historique["lecons_attendues"]
        assert historique["exercices"] == historique["exercices_attendus"]


def test_le_compte_rendu_est_mesure_en_base(app):
    """Le rapport annonce ce qui est **en base**, pas ce que disent les fichiers.

    L'ancienne version annonçait « 4 leçons, 20 exercices » alors que la table
    était vide : impossible de voir l'échec dans les journaux.
    """
    from app.b1_chargement import charger_programme
    from app.b1_models import B1Exercice, B1Lecon
    with app.app_context():
        bilan = charger_programme()
        assert bilan["lecons"] == B1Lecon.query.filter_by(actif=True).count()
        assert bilan["exercices"] == B1Exercice.query.filter_by(actif=True).count()
        from app.b1_contenu import MODULES
        from app.b1_contenu.exercices_modules_all import EXERCICES
        assert bilan["lecons_attendues"] == sum(len(m["lecons"]) for m in MODULES)
        assert bilan["exercices_attendus"] == len(EXERCICES)
        assert bilan["modules_attendus"] == len(MODULES)
        # Les deux compteurs coïncident quand tout va bien.
        assert bilan["lecons"] == bilan["lecons_attendues"]
        assert bilan["exercices"] == bilan["exercices_attendus"]


def test_les_trois_difficultes_sont_bien_chargees(app):
    """« intermédiaire » (13 caractères) est la valeur qui faisait échouer l'INSERT."""
    from app.b1_models import B1Exercice
    with app.app_context():
        for niveau in ("facile", "intermédiaire", "avancé"):
            n = B1Exercice.query.filter_by(difficulte=niveau, actif=True).count()
            assert n > 0, f"{niveau} : aucun exercice chargé"
        total = B1Exercice.query.filter_by(actif=True).count()
        assert sum(B1Exercice.query.filter_by(difficulte=n, actif=True).count()
                   for n in ("facile", "intermédiaire", "avancé")) == total


def test_une_reponse_mal_formee_ne_produit_pas_d_erreur_500(app):
    """Un formulaire défaillant doit donner une correction, pas un écran blanc."""
    c = app.test_client()
    c.get("/auth/connexion")
    with c.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    c.post("/auth/connexion", data={"csrf_token": jeton,
                                    "identifier": "b1apprenant",
                                    "password": "MotDePasse2026!"})
    c.get("/allemagne/b1/")
    with c.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    for forme in ({"0": "a", "1": "b"}, "texte", 42, None, [[1, 2]]):
        r = c.post("/allemagne/b1/api/exercice/m01-l01-ex01/corriger",
                   json={"reponses": forme, "csrf_token": jeton},
                   headers={"X-CSRFToken": jeton})
        assert r.status_code == 200, f"forme {forme!r} → {r.status_code}"
        assert r.get_json()["ok"] is True


def test_les_notes_d_examen_tiennent_dans_leur_colonne(app):
    """Second cas du même piège : le message d'écart telc fait 67 caractères.

    « Il manque 60 point(s) à l'écrit — un très bon oral ne compense pas. » ne
    tenait pas dans `note` (String(40)). Sur PostgreSQL, enregistrer une
    tentative telc ratée aurait donc échoué — la note perdue, sans message.
    """
    from app.b1_examens import noter_goethe, noter_telc
    from app.b1_models import B1ExamenTentative
    with app.app_context():
        borne = B1ExamenTentative.__table__.columns["note"].type.length
        assert borne and borne >= 67

        # On recalcule toutes les notes possibles et on mesure la plus longue.
        plus_longue = 0
        for oral in range(0, 76):
            r = noter_telc({"lesen": 0, "sprachbausteine": 0, "hoeren": 0,
                            "schreiben": 0, "sprechen": oral})
            for note in (r["note_fr"], r["ecart_fr"]):
                if note:
                    plus_longue = max(plus_longue, len(note))
        assert plus_longue <= borne, (
            f"la note d'écart la plus longue ({plus_longue}) dépasse la "
            f"colonne ({borne})")


def test_une_tentative_telc_ratee_s_enregistre(app):
    """Le parcours complet : écrire une tentative non réussie, sans erreur."""
    import json
    from app.b1_examens import enregistrer_tentative
    from app.b1_models import B1ExamenTentative
    with app.app_context():
        uid = app.config["B1_UID"]
        avant = B1ExamenTentative.query.filter_by(user_id=uid).count()
        ligne = enregistrer_tentative(uid, "telc-b1", {
            "lesen": 10, "sprachbausteine": 5, "hoeren": 10,
            "schreiben": 5, "sprechen": 20})
        assert ligne.reussi is False
        assert ligne.note == "non réussi"
        # Le détail complet, lui, est conservé sans limite dans `bilan`.
        bilan = json.loads(ligne.bilan)
        assert "oral" in bilan["ecart_fr"].lower()
        assert B1ExamenTentative.query.filter_by(user_id=uid).count() == avant + 1


def test_les_deux_elargissements_sont_independants(app):
    """Un élargissement déjà fait ne doit pas empêcher le second.

    Défaut réellement commis en écrivant la migration : un `return` précoce
    quand `difficulte` était déjà élargi sautait l'élargissement de `note`. La
    correction d'un problème en masquait un autre.
    """
    from app import schema
    import inspect as _inspect

    source = _inspect.getsource(schema._elargir_b1_v1044)
    # Les deux colonnes doivent être décrites dans la même table de couples,
    # et non dans deux blocs successifs dont le premier peut interrompre le second.
    assert "b1_exercices" in source and "difficulte" in source
    assert "b1_examens_tentatives" in source and "note" in source
    assert "for table, colonne, ancienne, cible in" in source, (
        "les élargissements doivent être traités en boucle, indépendamment")


# ---------------------------------------------------------------------------
# REFONTE 1.045.0 — remplacement total du programme
# ---------------------------------------------------------------------------
def test_chaque_module_a_sa_page_de_lecon(client, app):
    """Les 12 modules sont réellement consultables, pas seulement chargés."""
    with app.app_context():
        from app.b1_models import B1Lecon, B1Module
        attendus = []
        for module in B1Module.query.filter_by(actif=True).all():
            lecon = (B1Lecon.query.filter_by(module_id=module.id, actif=True)
                     .order_by(B1Lecon.ordre).first())
            attendus.append(lecon.cle)
    assert len(attendus) == 12
    for cle in attendus:
        r = client.get(f"/allemagne/b1/lecon/{cle}", follow_redirects=True)
        assert r.status_code == 200, f"page inaccessible : {cle}"


def test_chaque_lecon_a_un_exercice_dans_la_section_exercices(client, app):
    """Aucune leçon sans exercice : la section Exercices couvre tout le programme."""
    with app.app_context():
        from app.b1_models import B1Exercice, B1Lecon
        lecons = {l.cle for l in B1Lecon.query.filter_by(actif=True).all()}
        couvertes = {e.lecon_cle for e in B1Exercice.query.filter_by(actif=True).all()}
        assert lecons <= couvertes, f"leçons sans exercice : {sorted(lecons - couvertes)}"


def test_les_anciens_exercices_sont_desactives(app):
    """Remplacement total : aucun exercice hors du fichier source ne reste actif.

    À la première refonte, trois exercices du programme précédent
    (`m01-l02-ex05`, `m01-l04-ex05`, `m01-test`) sont restés visibles dans la
    section Exercices parce que la désactivation ne portait que sur les leçons.
    """
    from app.b1_contenu.exercices_modules_all import EXERCICES
    with app.app_context():
        from app.b1_chargement import charger_programme
        from app.b1_models import B1Exercice
        charger_programme()
        attendus = {e["cle"] for e in EXERCICES}
        actifs = {e.cle for e in B1Exercice.query.filter_by(actif=True).all()}
        assert actifs == attendus, (
            "exercices actifs hors source : " + str(sorted(actifs - attendus)))


def test_aucune_lecon_orpheline_de_module(app):
    """Chaque leçon appartient à un module actif et porte sa clé préfixée."""
    with app.app_context():
        from app.b1_models import B1Lecon, B1Module
        actifs = {m.id: m.cle for m in B1Module.query.filter_by(actif=True).all()}
        for lecon in B1Lecon.query.filter_by(actif=True).all():
            assert lecon.module_id in actifs, f"{lecon.cle} : module absent"
            assert lecon.cle.startswith(actifs[lecon.module_id] + "-"), \
                f"{lecon.cle} : clé incohérente avec son module"


def test_le_dialogue_est_affiche_en_deux_langues(app):
    """Le format `de`/`fr` des fichiers est converti en répliques appariées."""
    with app.app_context():
        from app.b1_models import B1Lecon
        for lecon in B1Lecon.query.filter_by(actif=True).all():
            dialogue = json.loads(lecon.corps)["dialogue"]
            assert dialogue["lignes"], f"{lecon.cle} : dialogue vide"
            for replique in dialogue["lignes"]:
                assert len(replique) == 3, f"{lecon.cle} : réplique mal formée"
                assert replique[0].strip(), f"{lecon.cle} : locuteur manquant"
                assert replique[1].strip() and replique[2].strip(), \
                    f"{lecon.cle} : réplique non traduite"
