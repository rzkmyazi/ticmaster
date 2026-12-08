# -*- coding: utf-8 -*-
"""Tests des examens blancs B1 — Goethe et telc.

Ce qui est vérifié ici n'est pas cosmétique. Une erreur de barème donnerait à
l'apprenant une fausse idée de son niveau, et pire, une fausse idée de la
stratégie à tenir le jour de l'examen. Les deux règles centrales sont donc
testées explicitement :

* **Goethe** ne compense jamais entre modules ;
* **telc** ne compense jamais entre l'écrit et l'oral — mais compense à
  l'intérieur de l'écrit.
"""
from __future__ import annotations

import json

import pytest

from app import create_app
from app.b1_examens import (EXAMENS, annonces_du_bloc, noter, noter_goethe,
                            noter_telc, parties_interactives)
from app.extensions import db


@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        from app.b1_chargement import charger_examens, charger_module01
        db.create_all()
        charger_module01()
        charger_examens()
        from app.models import STATUS_ACTIVE, User
        u = User(username="b1examens", full_name="B1 Examens",
                 email="b1examens@example.com", role="user",
                 status=STATUS_ACTIVE, must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        application.config["B1_UID"] = u.id
        yield application
        db.session.remove()


@pytest.fixture()
def logged_client(app):
    c = app.test_client()
    c.get("/auth/connexion")
    with c.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    reponse = c.post("/auth/connexion",
                     data={"csrf_token": jeton, "identifier": "b1examens",
                           "password": "MotDePasse2026!"})
    assert reponse.status_code == 302
    c.get("/allemagne/b1/")
    with c.session_transaction() as sess:
        c.jeton = sess.get("csrf_token")
    return c


@pytest.fixture()
def client(app):
    return app.test_client()


# ---------------------------------------------------------------------------
# Contenu et intégrité
# ---------------------------------------------------------------------------
class TestContenu:
    def test_deux_examens_presents(self):
        assert set(EXAMENS) == {"goethe-b1", "telc-b1"}

    def test_goethe_lesen_30_items(self):
        assert EXAMENS["goethe-b1"]["lesen"]["items"] == 30
        total = sum(len(p["questions"]) for p in EXAMENS["goethe-b1"]["lesen"]["parties"])
        assert total == 30

    def test_goethe_hoeren_30_items(self):
        assert EXAMENS["goethe-b1"]["hoeren"]["items"] == 30
        total = sum(len(p["questions"]) for p in EXAMENS["goethe-b1"]["hoeren"]["parties"])
        assert total == 30

    def test_goethe_schreiben_totalise_100(self):
        taches = EXAMENS["goethe-b1"]["schreiben"]["taches"]
        assert sum(t["points"] for t in taches) == 100
        assert [t["points"] for t in taches] == [40, 40, 20]

    def test_goethe_sprechen_totalise_100(self):
        sp = EXAMENS["goethe-b1"]["sprechen"]
        assert sum(t["points"] for t in sp["taches"]) + sp["prononciation"]["points"] == 100

    def test_telc_ecrit_225_et_oral_75(self):
        t = EXAMENS["telc-b1"]
        ecrit = (t["lesen"]["points"] + t["sprachbausteine"]["points"]
                 + t["hoeren"]["points"] + t["schreiben"]["points"])
        assert ecrit == 225
        assert t["sprechen"]["points"] == 75
        assert ecrit + t["sprechen"]["points"] == 300

    def test_telc_seuils(self):
        b = EXAMENS["telc-b1"]["bareme"]
        assert (b["seuil_ecrit"], b["seuil_oral"]) == (135, 45)

    @pytest.mark.parametrize("cle", ["goethe-b1", "telc-b1"])
    def test_chaque_partie_hoeren_a_un_audio(self, cle):
        """Un Hören sans son n'est pas un exercice d'écoute."""
        for partie in EXAMENS[cle]["hoeren"]["parties"]:
            assert partie.get("audio"), f"{cle} : partie sans audio"
            assert partie.get("duree_secondes", 0) > 0

    @pytest.mark.parametrize("cle", ["goethe-b1", "telc-b1"])
    def test_chaque_audio_existe_sur_le_disque(self, cle, app):
        import os
        for partie in EXAMENS[cle]["hoeren"]["parties"]:
            chemin = os.path.join(app.static_folder, partie["audio"])
            assert os.path.exists(chemin), f"audio manquant : {partie['audio']}"

    @pytest.mark.parametrize("cle", ["goethe-b1", "telc-b1"])
    def test_chaque_question_a_une_explication(self, cle):
        """Une correction sans explication n'apprend rien."""
        for bloc in parties_interactives(EXAMENS[cle]):
            for i, q in enumerate(bloc["questions"]):
                assert q.get("explication"), \
                    f"{cle} {bloc['cle']} question {i} : explication absente"

    @pytest.mark.parametrize("cle", ["goethe-b1", "telc-b1"])
    def test_chaque_question_a_une_bonne_reponse_exploitable(self, cle):
        for bloc in parties_interactives(EXAMENS[cle]):
            for i, q in enumerate(bloc["questions"]):
                assert "bonne" in q, f"{cle} {bloc['cle']} q{i} : corrigé absent"
                if isinstance(q["bonne"], int) and not isinstance(q["bonne"], bool):
                    if q.get("choix"):
                        assert 0 <= q["bonne"] < len(q["choix"])


# ---------------------------------------------------------------------------
# Goethe : quatre modules, aucune compensation
# ---------------------------------------------------------------------------
class TestGoethe:
    def test_quatre_modules_reussis(self):
        r = noter_goethe({"lesen": 28, "hoeren": 26, "schreiben": 70, "sprechen": 65})
        assert r["reussi"] is True
        assert r["modules_reussis"] == 4

    def test_aucune_compensation_entre_modules(self):
        """Trois modules parfaits ne sauvent pas un quatrième raté."""
        r = noter_goethe({"lesen": 30, "hoeren": 30, "schreiben": 100, "sprechen": 55})
        assert r["reussi"] is False
        assert r["modules_reussis"] == 3

    def test_un_seul_module_rate_suffit(self):
        for rate in ("lesen", "hoeren", "schreiben", "sprechen"):
            points = {"lesen": 30, "hoeren": 30, "schreiben": 100, "sprechen": 100}
            points[rate] = 0
            assert noter_goethe(points)["reussi"] is False, \
                f"un {rate} à zéro doit faire échouer l'examen"

    @pytest.mark.parametrize("items,attendu", [(18, 60), (17, 57), (30, 100), (0, 0)])
    def test_conversion_items_vers_points(self, items, attendu):
        """1 item vaut 10/3 point, arrondi (règle Goethe)."""
        r = noter_goethe({"lesen": items, "hoeren": 0, "schreiben": 0, "sprechen": 0})
        lesen = next(d for d in r["detail"] if d["cle"] == "lesen")
        assert lesen["points"] == attendu

    def test_seuil_exact_est_reussi(self):
        """60 pile, c'est réussi : le seuil est inclusif."""
        r = noter_goethe({"lesen": 18, "hoeren": 18, "schreiben": 60, "sprechen": 60})
        assert r["reussi"] is True

    def test_un_point_sous_le_seuil_echoue(self):
        r = noter_goethe({"lesen": 17, "hoeren": 18, "schreiben": 60, "sprechen": 60})
        assert r["reussi"] is False

    def test_predicats(self):
        """Les prédicats Goethe, à leurs bornes exactes."""
        cas = {100: "sehr gut", 90: "sehr gut", 89: "gut", 80: "gut",
               79: "befriedigend", 70: "befriedigend",
               69: "ausreichend", 60: "ausreichend", 59: "nicht bestanden"}
        for points, attendu in cas.items():
            r = noter_goethe({"lesen": 30, "hoeren": 30,
                              "schreiben": points, "sprechen": 100})
            schreiben = next(d for d in r["detail"] if d["cle"] == "schreiben")
            assert schreiben["predicat_de"] == attendu, \
                f"{points} points devrait donner {attendu}"
            assert schreiben["predicat_fr"] == {
                "sehr gut": "très bien", "gut": "bien",
                "befriedigend": "satisfaisant",
                "ausreichend": "suffisant — réussi",
                "nicht bestanden": "non réussi"}[attendu]

    def test_points_absents_ne_plantent_pas(self):
        r = noter_goethe({})
        assert r["reussi"] is False
        assert r["modules_reussis"] == 0


# ---------------------------------------------------------------------------
# telc : écrit et oral, chacun à 60 %
# ---------------------------------------------------------------------------
class TestTelc:
    def test_reussi_si_les_deux_parties_passent(self):
        r = noter_telc({"lesen": 50, "sprachbausteine": 22, "hoeren": 40,
                        "schreiben": 30, "sprechen": 50})
        assert r["ecrit"] == 142
        assert r["ecrit_reussi"] is True
        assert r["oral_reussi"] is True
        assert r["reussi"] is True

    def test_ecrit_parfait_ne_sauve_pas_un_oral_rate(self):
        r = noter_telc({"lesen": 75, "sprachbausteine": 30, "hoeren": 75,
                        "schreiben": 45, "sprechen": 30})
        assert r["ecrit"] == 225
        assert r["reussi"] is False
        assert "oral" in r["ecart_fr"].lower()

    def test_oral_parfait_ne_sauve_pas_un_ecrit_rate(self):
        r = noter_telc({"lesen": 30, "sprachbausteine": 10, "hoeren": 20,
                        "schreiben": 15, "sprechen": 75})
        assert r["oral"] == 75
        assert r["reussi"] is False
        assert "écrit" in r["ecart_fr"]

    def test_compensation_interne_a_l_ecrit(self):
        """Un Lesen excellent compense un Schreiben faible : même partie."""
        r = noter_telc({"lesen": 75, "sprachbausteine": 30, "hoeren": 75,
                        "schreiben": 0, "sprechen": 75})
        assert r["ecrit"] == 180
        assert r["ecrit_reussi"] is True
        assert r["reussi"] is True, \
            "à l'intérieur de l'écrit, les sous-tests se compensent"

    @pytest.mark.parametrize("ecrit,reussi", [(135, True), (134.5, False)])
    def test_seuil_ecrit(self, ecrit, reussi):
        """Le seuil est inclusif ; un demi-point sous le seuil échoue."""
        # 30 + 30 = 60 fixes ; Lesen complète pour atteindre le total voulu.
        points = {"lesen": ecrit - 60, "sprachbausteine": 30, "hoeren": 30,
                  "schreiben": 0, "sprechen": 75}
        r = noter_telc(points)
        assert r["ecrit"] == ecrit
        assert r["ecrit_reussi"] is reussi

    @pytest.mark.parametrize("oral,reussi", [(45, True), (44, False)])
    def test_seuil_oral(self, oral, reussi):
        points = {"lesen": 75, "sprachbausteine": 30, "hoeren": 75,
                  "schreiben": 45, "sprechen": oral}
        assert noter_telc(points)["oral_reussi"] is reussi

    def test_notes(self):
        """Les notes telc, à leurs bornes : 270 / 240 / 210 / 180."""
        cas = [(300, "sehr gut"), (270, "sehr gut"), (269, "gut"),
               (240, "gut"), (239, "befriedigend"), (210, "befriedigend"),
               (209, "ausreichend"), (180, "ausreichend")]
        for total, attendu in cas:
            # On garde l'oral au seuil (45) et l'écrit prend le reste, de sorte
            # que les deux parties soient réussies — sinon la note n'existe pas.
            ecrit_voulu = min(225.0, total - 45)
            oral = total - ecrit_voulu
            reste = ecrit_voulu
            lesen = min(75, reste); reste -= lesen
            sb = min(30, reste); reste -= sb
            hoeren = min(75, reste); reste -= hoeren
            schreiben = min(45, reste)
            r = noter_telc({"lesen": lesen, "sprachbausteine": sb,
                            "hoeren": hoeren, "schreiben": schreiben,
                            "sprechen": oral})
            assert r["reussi"] is True, f"{total} : les deux parties doivent passer"
            assert r["note_de"] == attendu, f"{total} points devrait donner {attendu}"

    def test_echec_n_a_pas_de_note(self):
        r = noter_telc({"lesen": 0, "sprachbausteine": 0, "hoeren": 0,
                        "schreiben": 0, "sprechen": 0})
        assert r["note_de"] == "nicht bestanden"
        assert r["note_fr"] == "non réussi"

    def test_points_tronques_aux_bornes(self):
        """200 points saisis sur 75 ne doivent pas produire 275."""
        r = noter_telc({"lesen": 200, "sprachbausteine": 30, "hoeren": 75,
                        "schreiben": 45, "sprechen": 100})
        assert r["ecrit"] == 225
        assert r["oral"] == 75
        assert r["total"] == 300


# ---------------------------------------------------------------------------
# Aiguillage
# ---------------------------------------------------------------------------
class TestAiguillage:
    def test_noter_choisit_le_bon_bareme(self):
        assert noter("goethe-b1", {"lesen": 30})["modules_total"] == 4
        assert noter("telc-b1", {})["total_sur"] == 300

    def test_examen_inconnu_leve_une_erreur(self):
        with pytest.raises(KeyError):
            noter("delf-b1", {})

    def test_annonces_indexees(self):
        bloc = {"annonces": [{"cle": "a", "texte": "x"}, {"cle": "b", "texte": "y"}]}
        assert annonces_du_bloc(bloc) == {"a": "x", "b": "y"}
        assert annonces_du_bloc({}) == {}


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
class TestRoutes:
    def test_liste_des_examens(self, logged_client):
        r = logged_client.get("/allemagne/b1/examens")
        assert r.status_code == 200
        corps = r.get_data(as_text=True)
        assert "Goethe-Zertifikat B1" in corps
        assert "telc Deutsch B1" in corps
        # La règle de non-compensation doit être dite explicitement.
        assert "Aucune" in corps or "aucune" in corps

    @pytest.mark.parametrize("cle", ["goethe-b1", "telc-b1"])
    def test_page_de_passation(self, logged_client, cle):
        r = logged_client.get(f"/allemagne/b1/examen/{cle}")
        assert r.status_code == 200
        corps = r.get_data(as_text=True)
        assert "audio/b1/" in corps, "un enregistrement doit être proposé"

    def test_examen_inexistant_404(self, logged_client):
        assert logged_client.get("/allemagne/b1/examen/delf-b1").status_code == 404

    def test_historique(self, logged_client):
        assert logged_client.get("/allemagne/b1/examens/historique").status_code == 200

    def test_correction_renvoie_le_detail(self, logged_client):
        jeton = logged_client.jeton
        r = logged_client.post(
            "/allemagne/b1/api/examen/goethe-b1/corriger",
            json={"reponses": {}, "partie": "goethe-b1-lesen-1",
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        assert r.status_code == 200
        d = r.get_json()
        assert d["ok"] is True
        assert d["total"] == 6, "la correction porte sur la partie demandée"
        assert d["partiel"] is True
        assert len(d["detail"]) == 6

    def test_correction_compte_les_bonnes_reponses(self, logged_client):
        """Les lettres saisies doivent être acceptées face à un corrigé indice."""
        jeton = logged_client.jeton
        p1 = EXAMENS["telc-b1"]["lesen"]["parties"][0]
        lettres = "abcde"
        reponses = {f"telc-b1-lesen-1#{i}": lettres[q["bonne"]]
                    for i, q in enumerate(p1["questions"])}
        r = logged_client.post(
            "/allemagne/b1/api/examen/telc-b1/corriger",
            json={"reponses": reponses, "partie": "telc-b1-lesen-1",
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        d = r.get_json()
        assert d["bons"] == len(p1["questions"]), \
            "une bonne lettre ne doit jamais être comptée fausse"

    def test_notation_goethe_enregistre_une_tentative(self, logged_client, app):
        from app.b1_models import B1ExamenTentative
        from app.extensions import db
        with app.app_context():
            avant = B1ExamenTentative.query.count()
        jeton = logged_client.jeton
        r = logged_client.post(
            "/allemagne/b1/examen/goethe-b1/noter",
            json={"points": {"lesen": 28, "hoeren": 26, "schreiben": 70,
                             "sprechen": 65},
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        d = r.get_json()
        assert d["ok"] is True
        assert d["reussi"] is True
        with app.app_context():
            assert B1ExamenTentative.query.count() == avant + 1

    def test_notation_goethe_non_compensee(self, logged_client):
        jeton = logged_client.jeton
        r = logged_client.post(
            "/allemagne/b1/examen/goethe-b1/noter",
            json={"points": {"lesen": 30, "hoeren": 30, "schreiben": 100,
                             "sprechen": 40},
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        d = r.get_json()
        assert d["reussi"] is False
        assert "3/4" in d["note"]

    def test_notation_telc_oral_insuffisant(self, logged_client):
        jeton = logged_client.jeton
        r = logged_client.post(
            "/allemagne/b1/examen/telc-b1/noter",
            json={"points": {"lesen": 75, "sprachbausteine": 30, "hoeren": 75,
                             "schreiben": 45, "sprechen": 20},
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        d = r.get_json()
        assert d["reussi"] is False
        assert "oral" in d["bilan"]["ecart_fr"].lower()

    def test_notation_points_invalides_ne_plantent_pas(self, logged_client):
        jeton = logged_client.jeton
        r = logged_client.post(
            "/allemagne/b1/examen/telc-b1/noter",
            json={"points": {"lesen": "beaucoup", "hoeren": None},
                  "csrf_token": jeton},
            headers={"X-CSRFToken": jeton})
        assert r.status_code == 200

    def test_la_notation_exige_une_connexion(self, client):
        """Sans session, l'enregistrement est refusé — jamais silencieusement accepté."""
        r = client.post("/allemagne/b1/examen/goethe-b1/noter", json={"points": {}})
        assert r.status_code in (302, 400, 401, 403), \
            f"une notation anonyme ne doit pas passer (reçu {r.status_code})"

    def test_la_correction_exige_une_connexion(self, client):
        r = client.post("/allemagne/b1/api/examen/goethe-b1/corriger",
                        json={"reponses": {}})
        assert r.status_code in (302, 400, 401, 403)


# ---------------------------------------------------------------------------
# Chargement et intégrité
# ---------------------------------------------------------------------------
class TestChargement:
    def test_verifier_examens_sans_anomalie(self, app):
        from app.b1_chargement import verifier_examens
        with app.app_context():
            assert verifier_examens() == []

    def test_charger_examens_est_idempotent(self, app):
        from app.b1_chargement import charger_examens
        from app.b1_models import B1ExamenContenu
        with app.app_context():
            charger_examens()
            premier = B1ExamenContenu.query.count()
            charger_examens()
            assert B1ExamenContenu.query.count() == premier

    def test_le_contenu_est_en_base(self, app):
        from app.b1_chargement import charger_examens
        from app.b1_models import B1ExamenContenu
        with app.app_context():
            charger_examens()
            for cle in ("goethe-b1", "telc-b1"):
                ligne = B1ExamenContenu.query.filter_by(cle=cle).one_or_none()
                assert ligne is not None
                assert json.loads(ligne.contenu)["cle"] == cle
