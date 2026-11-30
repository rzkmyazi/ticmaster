# -*- coding: utf-8 -*-
"""Build 1.042.4 — « Mon cap départ » : toutes les améliorations de la route.

**Votre demande (19/11/2026)** : « Chercher une amélioration dans la zone route
vers Allemagne », puis, devant la liste : « Faire tous les modifications ».

Ce que ces tests verrouillent, et pourquoi :

1. **le calendrier est en haut** — il était à 5 110 px, six écrans plus bas,
   alors que le bouton d'en-tête promettait de le calculer ;
2. **la date de départ est mémorisée** sur le compte (plus de re-tapage) ;
3. **le rythme d'allemand est mesuré**, jamais inventé, et il ne juge pas sur
   une seule leçon ;
4. **une seule action** est proposée, et elle ne contredit pas le verdict ;
5. **le dossier d'inscription** est rappelé au bon endroit ;
6. **la progression du dossier de visa** se voit, sans être recalculée côté
   serveur (aucun chiffre inventé) ;
7. **le cap suit la personne** : il réapparaît sur l'accueil de l'espace.

Lancement : pytest -q tests/test_v10424_cap.py
"""
from __future__ import annotations

import re
import tempfile
from datetime import date, timedelta

import pytest

from app import allemagne_cap as cap
from app import allemagne_demarches as demarches
from app import create_app
from app.extensions import db
from app.models import (DemandeInscription, DeutschLecon, ROLE_DEUTSCH,
                        STATUS_ACTIVE, User, utcnow)

# La date suit le calendrier : le calcul porte sur une fenêtre glissante de
# 8 semaines. Figée au 19/11/2026, elle sortait de la fenêtre quelques jours
# plus tard et faisait échouer un code pourtant juste. (Constaté le 30/11/2026.)
AUJOURD_HUI = date.today()


@pytest.fixture()
def c_app():
    dossier = tempfile.mkdtemp(prefix="tm10424_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False
    with application.app_context():
        db.drop_all()
        db.create_all()
        eleve = User(username="nina.r", full_name="Nina Randria", first_name="Nina",
                     last_name="Randria", pseudo="nina.r", email="nina@exemple.mg",
                     role=ROLE_DEUTSCH, status=STATUS_ACTIVE, deutsch_level="A1",
                     must_change_password=False, study_level="")
        eleve.set_password("Ranto2026!")
        db.session.add(eleve)
        db.session.flush()
        # Un rythme réel : 7 leçons sur les 3 dernières semaines.
        for i, semaines in enumerate((3, 3, 2, 2, 1, 1, 0)):
            db.session.add(DeutschLecon(user_id=eleve.id, lecon=f"a1-0{i + 1}",
                                        score=85,
                                        termine_le=utcnow() - timedelta(weeks=semaines)))
        db.session.commit()
    application.extensions.pop("_inscriptions_ip", None)
    yield application


def _connecte(application):
    client = application.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": "nina.r",
                                         "password": "Ranto2026!"})
    return client


def _jeton(client, url="/allemagne/demarches"):
    page = client.get(url).get_data(as_text=True)
    return re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)


# ---------------------------------------------------------------------------
# 1. Le rythme d'allemand : mesuré, jamais inventé
# ---------------------------------------------------------------------------
def test_le_rythme_se_mesure_sur_les_dates_reelles():
    dates = [AUJOURD_HUI - timedelta(weeks=s) for s in (3, 3, 2, 2, 1, 1, 0)]
    vue = cap.rythme_allemand(dates, faites=7, total_lecons=51, semaines_restantes=78)
    assert vue["rythme"] is not None
    assert 2.0 <= vue["rythme"] <= 3.5, vue["rythme"]
    assert vue["part"] == 14, "7 leçons sur 51 font 14 %"
    assert vue["verdict"] in ("assez", "juste", "insuffisant")


def test_sans_historique_suffisant_on_ne_juge_pas():
    """Une seule leçon ne fait pas un rythme : on encourage, on ne condamne pas."""
    vue = cap.rythme_allemand([AUJOURD_HUI], faites=1, total_lecons=51,
                              semaines_restantes=78)
    assert vue["rythme"] is None
    assert vue["verdict"] == "inconnu"
    assert "je ne juge pas" in vue["phrase"]


def test_un_rythme_insuffisant_est_dit_avec_le_nombre_qui_manque():
    # 3 leçons étalées sur 8 semaines, 45 restantes, 20 semaines avant le départ
    dates = [AUJOURD_HUI - timedelta(weeks=s) for s in (8, 7, 6)]
    vue = cap.rythme_allemand(dates, faites=6, total_lecons=51, semaines_restantes=20)
    assert vue["verdict"] == "insuffisant"
    assert "n'arriveront pas avant le départ" in vue["phrase"]
    assert vue["par_semaine_requis"] > vue["rythme"]


def test_un_parcours_termine_ne_produit_aucune_alerte():
    vue = cap.rythme_allemand([AUJOURD_HUI], faites=51, total_lecons=51,
                              semaines_restantes=30)
    assert vue["part"] == 100
    assert vue["verdict"] == "assez"


# ---------------------------------------------------------------------------
# 2. Une seule action, cohérente avec le verdict
# ---------------------------------------------------------------------------
def test_un_retard_passe_avant_tout_le_reste():
    phases = demarches.retroplanning(20)          # tout est en retard
    action = cap.prochaine_action(phases, {"verdict": "assez"})
    assert action["urgence"] == "haute"
    assert action["titre"].startswith("Rattraper")


def test_une_action_ne_contredit_jamais_le_verdict_de_l_allemand():
    """Régression vue à l'écran : « ton rythme suffit » suivi de « fais tes
    leçons d'allemand » en action principale."""
    phases = demarches.retroplanning(78)          # aucun retard
    action = cap.prochaine_action(phases, {"verdict": "assez", "phrase": ""})
    assert action["cle"] != "allemand"
    assert "Allemand" not in action["titre"]

    action_faible = cap.prochaine_action(phases, {"verdict": "insuffisant", "phrase": "trop lent"})
    assert action_faible["cle"] == "allemand"


def test_quand_tout_va_bien_l_action_est_l_entretien():
    phases = demarches.retroplanning(104)
    phases = [p for p in phases if p["etat"] == "a_venir"]
    action = cap.prochaine_action(phases, {"verdict": "assez"})
    assert action["cle"] == "entretien"


# ---------------------------------------------------------------------------
# 3. Le cap : compte à rebours, retards, message
# ---------------------------------------------------------------------------
def test_le_cap_calcule_le_compte_a_rebours():
    depart = AUJOURD_HUI + timedelta(weeks=78)
    vue = cap.cap_depart(depart, AUJOURD_HUI, None, {"verdict": "assez"})
    assert vue["defini"] is True
    assert vue["semaines"] == 78
    assert vue["jours"] == 78 * 7
    assert vue["depart_txt"] == depart.strftime("%d/%m/%Y")
    assert vue["derive"] is False
    assert "78 semaines" in vue["message"]


def test_un_depart_trop_proche_est_signale_comme_derive():
    depart = AUJOURD_HUI + timedelta(weeks=20)
    vue = cap.cap_depart(depart, AUJOURD_HUI)
    assert vue["derive"] is True
    assert vue["retards"], "des étapes doivent être signalées en retard"
    assert vue["action"]["urgence"] == "haute"


def test_sans_date_enregistree_le_calendrier_prend_un_an():
    vue = cap.cap_depart(None, AUJOURD_HUI)
    assert vue["defini"] is False
    assert "scénario d'un an" in vue["message"]
    assert len(vue["phases"]) == 5, "le calendrier reste affiché"


def test_une_date_passee_n_est_pas_prise_pour_un_cap():
    assert cap.semaines_avant(AUJOURD_HUI - timedelta(days=3), AUJOURD_HUI) is None


def test_les_scenarios_portent_leur_date():
    scenarios = cap.scenarios_dates(AUJOURD_HUI)
    assert len(scenarios) == 4
    for sc in scenarios:
        attendu = (AUJOURD_HUI + timedelta(weeks=sc["semaines"])).isoformat()
        assert sc["date_iso"] == attendu


# ---------------------------------------------------------------------------
# 4. La page : le calendrier en haut, le cap en tête
# ---------------------------------------------------------------------------
def test_le_calendrier_passe_avant_les_chiffres_et_les_demarches(c_app):
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    position_cap = page.index('id="cap"')
    position_calendrier = page.index('id="calendrier"')
    position_dossier = page.index('id="dossier"')
    assert position_cap < position_calendrier < position_dossier
    # et le bloc du cap vient avant les chiffres
    assert position_cap < page.index("Les chiffres qui comptent")


def test_la_page_affiche_le_cap_le_rythme_et_une_action(c_app):
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    assert "Mon cap départ" in page
    assert "À faire maintenant" in page
    assert "Enregistrer mon cap" in page
    assert "de-cap-jauge" in page
    assert "rythme mesuré" in page


def test_les_quatre_scenarios_sont_proposes_avec_leur_date(c_app):
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    assert page.count("data-cap-semaines") == 4
    for libelle in ("Le plus tôt possible", "Dans un an", "Dans un an et demi",
                    "Dans deux ans"):
        assert libelle in page


# ---------------------------------------------------------------------------
# 5. La date est mémorisée
# ---------------------------------------------------------------------------
def test_le_cap_s_enregistre_sur_le_compte_et_se_relit(c_app):
    client = _connecte(c_app)
    depart = (date.today() + timedelta(weeks=78)).isoformat()
    reponse = client.post("/allemagne/demarches",
                          data={"csrf_token": _jeton(client), "depart": depart, "rdv": "12"},
                          follow_redirects=True)
    assert reponse.status_code == 200
    assert "Cap enregistré" in reponse.get_data(as_text=True)
    with c_app.app_context():
        eleve = User.query.filter_by(username="nina.r").one()
        assert eleve.get_pref(cap.CLE_PREFS) == {"depart": depart, "rdv": 12.0}
    # une visite suivante le relit sans rien retaper
    page = client.get("/allemagne/demarches").get_data(as_text=True)
    assert depart in page
    assert "Cap enregistré sur ton compte" in page


def test_une_date_illisible_n_est_pas_enregistree(c_app):
    client = _connecte(c_app)
    reponse = client.post("/allemagne/demarches",
                          data={"csrf_token": _jeton(client), "depart": "hier"},
                          follow_redirects=True)
    texte = reponse.get_data(as_text=True)
    assert "pas lisible" in texte
    with c_app.app_context():
        assert User.query.filter_by(username="nina.r").one().get_pref(cap.CLE_PREFS) in (None, {})


def test_une_date_passee_est_refusee(c_app):
    client = _connecte(c_app)
    hier = (date.today() - timedelta(days=1)).isoformat()
    texte = client.post("/allemagne/demarches",
                        data={"csrf_token": _jeton(client), "depart": hier},
                        follow_redirects=True).get_data(as_text=True)
    assert "déjà passée" in texte


def test_effacer_la_date_ramene_au_scenario(c_app):
    client = _connecte(c_app)
    depart = (date.today() + timedelta(weeks=78)).isoformat()
    client.post("/allemagne/demarches",
                data={"csrf_token": _jeton(client), "depart": depart})
    texte = client.post("/allemagne/demarches",
                        data={"csrf_token": _jeton(client), "depart": ""},
                        follow_redirects=True).get_data(as_text=True)
    assert "Date effacée" in texte
    with c_app.app_context():
        assert User.query.filter_by(username="nina.r").one().get_pref(cap.CLE_PREFS) == {}


# ---------------------------------------------------------------------------
# 6. Le cap suit la personne sur l'accueil
# ---------------------------------------------------------------------------
def test_le_cap_apparait_sur_l_accueil_de_l_espace(c_app):
    client = _connecte(c_app)
    depart = (date.today() + timedelta(weeks=78)).isoformat()
    client.post("/allemagne/demarches", data={"csrf_token": _jeton(client), "depart": depart})
    page = client.get("/allemagne/").get_data(as_text=True)
    assert "MON CAP DÉPART" in page.upper()
    assert "78 semaines" in page
    assert "Ouvrir mon cap" in page


def test_sans_cap_l_accueil_ne_montre_aucun_bandeau_inutile(c_app):
    page = _connecte(c_app).get("/allemagne/").get_data(as_text=True)
    assert "Ouvrir mon cap" not in page


# ---------------------------------------------------------------------------
# 7. Le dossier d'inscription, au bon endroit
# ---------------------------------------------------------------------------
def test_le_dossier_d_inscription_est_rappele_avec_son_statut(c_app):
    with c_app.app_context():
        db.session.add(DemandeInscription(reference="AA-2026-0011",
                                          nom_complet="Nina Randria", prenom="Nina",
                                          nom="Randria", pseudo="nina.r",
                                          email="nina@exemple.mg", statut="en_attente",
                                          niveau_allemand="A1", objectif="aupair",
                                          motivation="x" * 90))
        db.session.commit()
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    assert "AA-2026-0011" in page
    assert "en cours de validation" in page
    assert "/inscription/suivi" in page


def test_sans_dossier_on_propose_d_en_deposer_un(c_app):
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    assert "Pas encore de dossier d'inscription" in page
    assert "/inscription" in page


# ---------------------------------------------------------------------------
# 8. La progression du dossier de visa
# ---------------------------------------------------------------------------
def test_le_compteur_des_pieces_est_visible_et_relie_aux_cases(c_app):
    page = _connecte(c_app).get("/allemagne/demarches").get_data(as_text=True)
    assert 'id="de-check-compte"' in page
    assert 'id="de-check-barre-fill"' in page
    assert "data-de-check-reset" in page
    assert page.count("data-de-checklist") == 1


def test_la_navigation_porte_une_pastille_pour_les_pieces(c_app):
    page = _connecte(c_app).get("/allemagne/deutsch").get_data(as_text=True)
    assert "data-de-pieces-pastille" in page


# ---------------------------------------------------------------------------
# 9. Rien ne casse ailleurs
# ---------------------------------------------------------------------------
def test_les_autres_pages_allemandes_vivent_encore(c_app):
    client = _connecte(c_app)
    for url in ("/allemagne/", "/allemagne/deutsch", "/allemagne/cours",
                "/allemagne/aupair", "/allemagne/phrases", "/allemagne/vocabulaire",
                "/allemagne/progression", "/allemagne/evaluations",
                "/allemagne/parametres", "/allemagne/demarches"):
        assert client.get(url).status_code == 200, url


def test_les_donnees_verifiees_ne_sont_pas_modifiees():
    """Cette évolution ne touche à aucun chiffre officiel."""
    assert demarches.MISE_A_JOUR == "2026-11-17"
    assert len(demarches.PIECES) == 15
    assert len(demarches.DEMARCHES) == 8
    assert demarches.TOTAL_MIN == 48 and demarches.TOTAL_MAX == 88


def test_l_api_du_calendrier_repond_toujours(c_app):
    client = _connecte(c_app)
    depart = (date.today() + timedelta(weeks=60)).isoformat()
    data = client.get(f"/allemagne/api/calendrier?depart={depart}").get_json()
    assert data["ok"] is True
    assert 59 <= data["semaines"] <= 61
    assert len(data["etapes"]) == 5
