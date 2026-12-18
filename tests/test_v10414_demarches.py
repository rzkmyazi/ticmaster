# -*- coding: utf-8 -*-
"""Build 1.041.4 — « Aller en Allemagne » : visa et démarches vérifiés.

Le fondateur a demandé « une mise à jour top » de l'espace Allemagne. Une
mise à jour top n'est pas une page de plus : c'est une page dont chaque
chiffre peut être vérifié, et qui ne promet rien qu'elle ne tienne.

Ces tests protègent ça :

1. le module `app/allemagne_demarches.py` reste cohérent (pièces uniques,
   sources présentes, dates valides) ;
2. les chiffres affichés sont ceux de la fiche officielle, pas des arrondis
   inventés ;
3. la page `/allemagne/demarches` répond, avec un accès connecté seulement ;
4. le calendrier calcule juste, et refuse une date passée ;
5. les deux pages enrichies (accueil, Au Pair) pointent bien vers les
   démarches, sans lien mort ;
6. rien n'a été cassé : les onglets, les leçons et les autres routes vivent.

Lancement :  pytest -q tests/test_v10414_demarches.py
"""
from __future__ import annotations

import re
from datetime import date, timedelta
from pathlib import Path

import pytest

from app import allemagne_demarches as demarches
from app import create_app
from app.extensions import db
from app.models import ROLE_USER, STATUS_ACTIVE, User

RACINE = Path(__file__).resolve().parents[1]
GABARITS = RACINE / "app" / "templates" / "allemagne"


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def d_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def d_client(d_app):
    return d_app.test_client()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


@pytest.fixture()
def inscrit(d_app, d_client):
    """Un élève connecté, comme celui qui ouvre « Aller en Allemagne »."""
    with d_app.app_context():
        user = User(username="miora", full_name="Miora", role=ROLE_USER,
                    status=STATUS_ACTIVE, must_change_password=False)
        user.set_password("MotDePasse2026!")
        db.session.add(user)
        db.session.commit()
    d_client.get("/auth/connexion")
    with d_client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    r = d_client.post("/auth/connexion",
                      data={"csrf_token": jeton, "identifier": "miora",
                            "password": "MotDePasse2026!"},
                      follow_redirects=False)
    assert r.status_code in (302, 303)
    return d_client


# ---------------------------------------------------------------------------
# 1. Le module de données : cohérent, complet, daté
# ---------------------------------------------------------------------------
def test_le_module_est_date_et_relu():
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", demarches.MISE_A_JOUR)
    assert date.fromisoformat(demarches.MISE_A_JOUR) <= date.today()


def test_les_huit_demarches_sont_completes():
    assert len(demarches.DEMARCHES) == 8
    cles = [d["cle"] for d in demarches.DEMARCHES]
    assert len(set(cles)) == 8
    for d in demarches.DEMARCHES:
        assert d["titre"] and d["resume"] and d["pourquoi"]
        assert len(d["etapes"]) >= 3, d["cle"]
        assert len(d["a_savoir"]) >= 2, d["cle"]
        assert d["sources"], d["cle"]


def test_les_quinze_pieces_du_dossier_sont_la():
    """La fiche d'Antananarivo (10/2026) liste ces pièces : aucune ne manque."""
    cles = {p["cle"] for p in demarches.PIECES}
    attendues = {"videx", "photo", "passeport", "contrat", "questionnaire", "domicile",
                 "cv", "lettre", "diplome", "allemand", "assurance", "fiche", "frais"}
    assert attendues <= cles, attendues - cles
    assert len(demarches.PIECES) == 15
    for p in demarches.PIECES:
        assert p["nom"] and p["detail"], p["cle"]


def test_les_chiffres_officiels_sont_ceux_qui_sont_ecrits():
    """Pas d'arrondi maison : les montants sont ceux des sources.

    280 € d'argent de poche et 70 € de cours viennent de la Bundesagentur für
    Arbeit ; 75 € et « 8 à 12 semaines » de la fiche de l'ambassade.
    """
    valeurs = {c["cle"]: c["valeur"] for c in demarches.CHIFFRES}
    assert valeurs["taschengeld"] == "280 €/mois"
    assert valeurs["sprachkurs"] == "70 €/mois"
    assert valeurs["visa"] == "75 €"
    assert valeurs["heures"] == "30 h/semaine"
    assert valeurs["jours_libres"] == "1,5 jour/semaine"
    assert valeurs["duree"] == "6 à 12 mois"
    assert valeurs["age"] == "18 à 26 ans"
    assert valeurs["allemand"] == "A1 minimum"


def test_chaque_chiffre_cite_sa_source():
    for c in demarches.CHIFFRES:
        assert c["source"], c["cle"]
        assert len(c["source"]) > 8, c["cle"]


def test_le_traitement_du_visa_reste_dans_la_fourchette_officielle():
    phases = {p["cle"]: p for p in demarches.PHASES}
    assert phases["traitement"]["min"] == 8
    assert phases["traitement"]["max"] == 12
    # Le rendez-vous est le vrai goulot : il doit rester le plus long.
    assert phases["rdv"]["max"] >= max(p["max"] for p in demarches.PHASES)


def test_les_sources_publices_sont_officielles():
    urls = [s["url"] for s in demarches.SOURCES]
    assert len(urls) >= 3
    for url in urls:
        assert url.startswith("https://"), url
        assert any(domaine in url for domaine in
                   ("diplo.de", "auswaertiges-amt.de", "arbeitsagentur.de")), url


# ---------------------------------------------------------------------------
# 2. Le calcul du calendrier : honnête, jamais optimiste
# ---------------------------------------------------------------------------
def test_le_total_sans_rendez_vous_couvre_tout_le_projet():
    total = demarches.delai_total()
    assert total["min"] >= 40, "un départ au-pair depuis Madagascar ne prend pas 6 mois"
    assert total["max"] >= total["min"]
    assert 9 <= total["mois_min"] <= 12
    assert total["max"] == demarches.TOTAL_MAX
    # le total rapide est bien la fin de la dernière fenêtre
    assert max(fin for _, fin in demarches.FENETRES.values()) == demarches.TOTAL_MIN


def test_un_rendez_vous_obtenu_raccourcit_le_calcul():
    sans = demarches.delai_total()
    avec = demarches.delai_total(12)
    assert avec["max"] < sans["max"]
    assert avec["min"] <= avec["max"]


def test_le_retroplanning_ne_rend_jamais_un_calendrier_absurde():
    """Deux phases peuvent courir en même temps (allemand + famille), jamais
    trois : la fenêtre du dossier ne chevauche qu'une des deux."""
    for semaines in (20, 45, 80, 120):
        etapes = demarches.retroplanning(semaines)
        assert etapes, semaines
        actuelles = [e for e in etapes if e["etat"] == "maintenant"]
        assert len(actuelles) <= 2, (semaines, actuelles)
        for e in etapes:
            assert e["etat"] in ("retard", "maintenant", "bientot", "a_venir")
            # la fenêtre se termine après son début : il reste donc moins de
            # semaines avant la fin qu'avant le début
            assert e["reste_min"] < e["reste"], e["cle"]


def test_les_fenetres_ne_sont_pas_des_etapes_mises_bout_a_bout():
    """L'allemand et la famille se font en même temps, et le total reste juste."""
    f = demarches.FENETRES
    assert f["langue"][0] == f["famille"][0] == 0        # démarrent ensemble
    assert f["dossier"][0] < f["langue"][1]              # dossier avant la fin de l'allemand
    assert f["rdv"][0] >= f["dossier"][1]                # on dépose quand le dossier est prêt
    assert f["traitement"][0] == f["rdv"][1]             # traitement juste après le dépôt
    assert f["traitement"][1] == demarches.TOTAL_MIN


def test_un_depart_dans_dix_semaines_est_perdu_et_le_dit():
    """Départ dans dix semaines : le visa seul en demande huit à douze après
    le dépôt. Aucune étape ne peut être « à venir » — le message doit être dur.
    """
    etapes = demarches.retroplanning(10)
    assert not any(e["etat"] == "a_venir" for e in etapes)
    assert sum(e["etat"] == "retard" for e in etapes) >= 3


def test_l_ordre_d_affichage_met_les_retards_devant():
    etapes = demarches.retroplanning(60)
    rangs = {"retard": 0, "maintenant": 1, "bientot": 2, "a_venir": 3}
    assert [rangs[e["etat"]] for e in etapes] == sorted(rangs[e["etat"]] for e in etapes)


def test_un_depart_trop_proche_est_signale_comme_retard():
    etapes = demarches.retroplanning(30)          # trente semaines : impossible
    assert any(e["etat"] == "retard" for e in etapes)


def test_un_depart_lointain_ne_signale_aucun_retard():
    etapes = demarches.retroplanning(160)
    assert not any(e["etat"] == "retard" for e in etapes)


def test_les_lettres_existent_dans_les_deux_langues():
    for modele in (demarches.LETTRE_DE, demarches.LETTRE_FR):
        texte = "\n".join(modele)
        assert "{nom}" in texte
        assert len(modele) >= 8
    assert "Sehr geehrte" in "\n".join(demarches.LETTRE_DE)
    assert "Chère" in "\n".join(demarches.LETTRE_FR)


# ---------------------------------------------------------------------------
# 3. La page /allemagne/demarches
# ---------------------------------------------------------------------------
def test_la_page_exige_une_connexion(d_client):
    r = d_client.get("/allemagne/demarches")
    assert r.status_code in (301, 302, 401)
    assert "/allemagne/demarches" in r.headers.get("Location", "")


def test_la_page_repond_et_affiche_les_vraies_donnees(inscrit):
    html = inscrit.get("/allemagne/demarches").get_data(as_text=True)
    assert "Visa & démarches" in html
    assert "280 €/mois" in html and "75 €" in html
    assert "8 à 12 semaines" in html
    # Les quinze pièces, dans l'ordre officiel.
    assert html.index("Formulaire VIDEX") < html.index("75 € de frais de visa")
    assert html.count('class="de-check"') == 15


def test_la_page_n_affiche_aucun_lien_mort(inscrit):
    """Chaque bouton de la page mène à une route qui existe."""
    html = inscrit.get("/allemagne/demarches").get_data(as_text=True)
    liens = set(re.findall(r'href="(/allemagne/[^"#?]*)"', html))
    assert liens, "la page doit renvoyer vers l'espace"
    for lien in liens:
        # 403 = une leçon encore verrouillée : le lien est valide, la page
        # existe, c'est la progression qui décide. Aucun 404.
        assert inscrit.get(lien).status_code in (200, 301, 302, 403), lien


def test_la_page_cite_ses_sources_et_sa_date(inscrit):
    html = inscrit.get("/allemagne/demarches").get_data(as_text=True)
    assert "antananarivo.diplo.de" in html
    assert "arbeitsagentur.de" in html
    assert "17/11/2026" in html


def test_la_page_ne_donne_aucun_prix_d_examen_d_allemand(inscrit):
    """Le tarif Goethe n'est pas publié pour Madagascar : on n'en invente pas."""
    html = inscrit.get("/allemagne/demarches").get_data(as_text=True)
    assert not re.search(r"Goethe[^.]{0,80}\d+\s*(€|EUR|Ar|ariary)", html)


def test_la_page_reste_lisible_sur_une_date_imposee(inscrit):
    depart = (date.today() + timedelta(weeks=90)).isoformat()
    html = inscrit.get(f"/allemagne/demarches?depart={depart}").get_data(as_text=True)
    assert "90 semaines" in html or "semaines" in html


def test_une_date_absurde_est_ignoree_sans_planter(inscrit):
    r = inscrit.get("/allemagne/demarches?depart=n-importe-quoi&rdv=abc")
    assert r.status_code == 200


# ---------------------------------------------------------------------------
# 4. L'API du calendrier
# ---------------------------------------------------------------------------
def test_l_api_refuse_une_date_passee(inscrit, d_app):
    passe = (date.today() - timedelta(days=3)).isoformat()
    with d_app.test_request_context():
        pass
    r = inscrit.get(f"/allemagne/api/calendrier?depart={passe}")
    assert r.status_code == 400
    assert "après aujourd" in r.get_json()["error"]


def test_l_api_refuse_une_date_illisible(inscrit):
    r = inscrit.get("/allemagne/api/calendrier?depart=hier")
    assert r.status_code == 400
    assert r.get_json()["ok"] is False


def test_l_api_calcule_et_rend_les_etapes(inscrit):
    depart = (date.today() + timedelta(weeks=60)).isoformat()
    r = inscrit.get(f"/allemagne/api/calendrier?depart={depart}")
    assert r.status_code == 200
    data = r.get_json()
    assert data["ok"] is True
    assert 59 <= data["semaines"] <= 61
    assert data["total"]["max"] >= data["total"]["min"]
    assert len(data["etapes"]) == 5
    assert data["verifie_le"] == demarches.MISE_A_JOUR


def test_l_api_dit_quand_le_delai_ne_suffit_pas(inscrit):
    proche = (date.today() + timedelta(weeks=8)).isoformat()
    data = inscrit.get(f"/allemagne/api/calendrier?depart={proche}").get_json()
    assert data["assez_de_temps"] is False


def test_l_api_accepte_un_rendez_vous_deja_obtenu(inscrit):
    depart = (date.today() + timedelta(weeks=60)).isoformat()
    avec = inscrit.get(f"/allemagne/api/calendrier?depart={depart}&rdv=12").get_json()
    sans = inscrit.get(f"/allemagne/api/calendrier?depart={depart}").get_json()
    assert avec["total"]["max"] < sans["total"]["max"]


def test_l_api_exige_une_connexion(d_client):
    r = d_client.get("/allemagne/api/calendrier?depart=2027-06-01")
    assert r.status_code in (301, 302, 401)


# ---------------------------------------------------------------------------
# 5. Les pages enrichies
# ---------------------------------------------------------------------------
def test_l_onglet_demarches_est_dans_la_navigation():
    html = (GABARITS / "_onglets.html").read_text(encoding="utf-8")
    assert "allemagne.demarches_page" in html
    # Build 1.043.0 : le programme B1 ajoute une entrée « Programme B1 »,
    # qui pointe vers une route réelle (b1.accueil). Onze + une = douze.
    # Build 1.063.0 : l'onglet « Cours A2.1 » (a2.accueil, sous garde
    # `acces_a2`) s'ajoute en treizième position : douze + une = treize.
    assert len(re.findall(r'class="de-onglet\{\{', html)) == 13
    assert "b1.accueil" in html, "l'onglet ajouté doit pointer vers une route réelle"


def test_l_accueil_affiche_les_chiffres_verifies(inscrit):
    html = inscrit.get("/allemagne/").get_data(as_text=True)
    assert "La réalité du départ, en chiffres" in html
    assert "280 €/mois" in html
    assert "Visa &amp; démarches" in html or "Visa & démarches" in html


def test_le_parcours_au_pair_annonce_les_conditions(inscrit):
    html = inscrit.get("/allemagne/aupair").get_data(as_text=True)
    assert "Les conditions réelles" in html
    assert "18 à 26 ans" in html and "30 h/semaine" in html
    assert "Calculer mon calendrier" in html


def test_les_nouveaux_gabarits_ne_cassent_pas_la_structure():
    for nom in ("demarches.html", "aupair.html", "accueil.html"):
        html = (GABARITS / nom).read_text(encoding="utf-8")
        assert html.count("{% extends") == 1, nom
        assert html.count("{% block de_contenu %}") == 1, nom
        assert html.count("{% endblock %}") >= html.count("{% block"), nom


def test_aucune_page_allemande_n_utilise_overflow_x_hidden():
    """Consigne du fondateur : on corrige la cause, jamais en masquant.

    Le corps du site a un `overflow-x: hidden` historique (app.css, page de
    connexion) : il n'est pas touché ici. Ce qui compte, c'est que le module
    allemand — celui qui débordait — n'en ajoute aucun.
    """
    texte = (RACINE / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    assert "overflow-x: hidden" not in texte
    for gabarit in GABARITS.glob("*.html"):
        assert "overflow-x" not in gabarit.read_text(encoding="utf-8"), gabarit.name


# ---------------------------------------------------------------------------
# 6. Rien n'a bougé ailleurs
# ---------------------------------------------------------------------------
def test_les_autres_pages_allemandes_vivent_encore(inscrit):
    for url in ("/allemagne/", "/allemagne/espace", "/allemagne/deutsch",
                "/allemagne/cours", "/allemagne/aupair", "/allemagne/phrases",
                "/allemagne/vocabulaire", "/allemagne/progression",
                "/allemagne/evaluations", "/allemagne/parametres"):
        assert inscrit.get(url).status_code == 200, url


def test_les_neuf_modules_au_pair_sont_intacts(inscrit):
    html = inscrit.get("/allemagne/aupair").get_data(as_text=True)
    assert html.count('class="de-bloc" style="min-width:0"') >= 9


def test_le_script_sait_cocher_et_calculer():
    script = (RACINE / "app" / "static" / "js" / "deutsch.js").read_text(encoding="utf-8")
    assert 'page === "demarches"' in script
    assert "allemagne/api/calendrier" in script
    assert "localStorage" in script
    assert "de-check-compte" in script


def test_la_feuille_de_style_couvre_les_nouveaux_composants():
    css = (RACINE / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    for classe in (".de-compteur-valeur", ".de-accordeon-tete", ".de-check-case",
                   ".de-jalon", ".de-lettre", ".de-attention"):
        assert classe in css, classe
    assert "@media (max-width: 620px)" in css

def test_le_message_du_calendrier_est_le_meme_partout():
    """La page et l'API doivent dire exactement la même chose."""
    depart = date.today() + timedelta(weeks=20)
    semaines = 20
    etapes = demarches.retroplanning(semaines)
    total = demarches.delai_total()
    message = demarches.message_calendrier(semaines, etapes, total)
    assert "20 semaines" in message
    assert "décal" in message.lower() or "date" in message.lower()
    # soixante-dix semaines : c'est dans la fourchette, pas un retard
    etapes70 = demarches.retroplanning(70)
    assert not any(e["etat"] == "retard" for e in etapes70)
    msg70 = demarches.message_calendrier(70, etapes70, total)
    assert "fourchette" in msg70 and "70 semaines" in msg70
    del depart


def test_l_api_rend_le_message_affiche(inscrit):
    depart = (date.today() + timedelta(weeks=70)).isoformat()
    data = inscrit.get(f"/allemagne/api/calendrier?depart={depart}").get_json()
    assert data["message"].startswith("70 semaines")
    assert data["assez_de_temps"] is True

def test_les_champs_de_formulaire_ne_s_etirent_pas_sur_mobile():
    """Bug trouvé à l'écran : en colonne, `flex-basis` devient une hauteur
    (144 px pour un champ date). On le garde corrigé.
    """
    css = (RACINE / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    bloc = css[css.index("@media (max-width: 620px)", css.index(".de-sources li")):]
    assert "flex: 0 0 auto" in bloc
    assert "height: 2.75rem" in bloc
