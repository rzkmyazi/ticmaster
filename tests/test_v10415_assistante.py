# -*- coding: utf-8 -*-
"""Build 1.041.5 — l'assistante virtuelle « Aupair ».

Une assistante n'a de valeur que si elle ne ment pas. Ces tests protègent
exactement cela :

1. **le moteur** : il trouve la bonne fiche, il ne mélange pas les sujets, et
   il refuse de répondre quand il ne sait pas ;
2. **la base de connaissances** : chaque fiche a une source ou est une fiche
   interne assumée, chaque chiffre affiché est celui qui a été vérifié ;
3. **la page et l'API** : connecté seulement, question vide refusée, question
   trop longue refusée, trace enregistrée sans donnée personnelle ;
4. **le widget** : présent partout sauf sur sa propre page, branché, et il ne
   déborde pas ;
5. **les garde-fous du module** : pas de nouveau `100vw`, pas de régression.

Lancement :  pytest -q tests/test_v10415_assistante.py
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from app import allemagne_assistante as assistante
from app import allemagne_savoirs as savoirs
from app import create_app
from app.extensions import db
from app.models import ROLE_USER, STATUS_ACTIVE, AupairQuestion, User

RACINE = Path(__file__).resolve().parents[1]
GABARITS = RACINE / "app" / "templates" / "allemagne"


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def s_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def s_client(s_app):
    return s_app.test_client()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _compte(app, username="miora"):
    with app.app_context():
        user = User(username=username, full_name=username.title(), role=ROLE_USER,
                    status=STATUS_ACTIVE, must_change_password=False)
        user.set_password("MotDePasse2026!")
        db.session.add(user)
        db.session.commit()


def _connecter(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    r = client.post("/auth/connexion",
                    data={"csrf_token": jeton, "identifier": "miora",
                          "password": "MotDePasse2026!"},
                    follow_redirects=False)
    assert r.status_code in (302, 303)
    return client


@pytest.fixture()
def inscrit(s_app, s_client):
    _compte(s_app)
    return _connecter(s_client)


def _poser(client, question):
    client.get("/auth/connexion")           # garantit un jeton CSRF en session
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    return client.post("/allemagne/api/assistante", json={"question": question},
                       headers={"X-CSRF-Token": jeton})


# ---------------------------------------------------------------------------
# 1. Le moteur : il trouve, il ne mélange pas, il refuse d'inventer
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("question,fiche", [
    ("Quels documents faut-il pour le visa au-pair ?", "dossier"),
    ("Combien gagne un au-pair en Allemagne ?", "argent"),
    ("Combien de temps prend le visa ?", "delais"),
    ("Quel niveau d'allemand faut-il ?", "allemand"),
    ("Comment trouver une famille d'accueil ?", "famille"),
    ("Que faire en cas de problème avec la famille ?", "probleme"),
    ("Puis-je faire une Ausbildung en Allemagne ?", "formation"),
    ("C'est quoi la Chancenkarte ?", "chancenkarte"),
    ("Quel âge faut-il pour être au-pair ?", "visa"),
    ("Que faire en arrivant en Allemagne ?", "arrivee"),
    ("Quelles sont les autres façons d'aller en Allemagne ?", "autres_voies"),
])
def test_chaque_question_trouve_sa_fiche(question, fiche):
    reponse = assistante.repondre(question)
    assert reponse["ok"] is True, question
    assert fiche in reponse["fiches"], (question, reponse["fiches"])
    # la fiche attendue est la première : on ne répond pas à côté
    assert reponse["fiches"][0] == fiche, (question, reponse["fiches"])


def test_une_question_hors_sujet_est_refusee_franchement():
    for question in ("Quelle est la recette du koba ?",
                     "Qui a gagné la coupe du monde 1998 ?",
                     "Comment réparer une moto ?"):
        reponse = assistante.repondre(question)
        assert reponse["ok"] is False, question
        assert "inventer" in reponse["texte"] or "vérifiée" in reponse["texte"]
        # même sans réponse, on propose des sujets : la personne n'est pas bloquée
        assert reponse["suggestions"]


def test_les_accents_et_la_ponctuation_ne_changent_rien():
    avec = assistante.repondre("Combien gagne un au-pair ?")
    sans = assistante.repondre("combien GAGNE un aupair")
    assert avec["fiches"] == sans["fiches"]


def test_une_question_vide_demande_une_question():
    reponse = assistante.repondre("   ")
    assert reponse["ok"] is False
    assert "question" in reponse["texte"].lower()


def test_une_question_trop_longue_est_tronquee_sans_planter():
    reponse = assistante.repondre("visa " * 300)
    assert isinstance(reponse["texte"], str)
    assert len(reponse["texte"]) > 20


def test_la_reponse_cite_toujours_une_source_et_une_date():
    reponse = assistante.repondre("Combien gagne un au-pair ?")
    assert reponse["sources"], "une réponse chiffrée doit citer sa source"
    for source in reponse["sources"]:
        assert source["url"].startswith("https://")
    assert reponse["verifie_le"] == savoirs.MISE_A_JOUR


def test_le_score_ne_rameute_pas_des_fiches_hors_sujet():
    """« documents » ne doit pas ramener « argent » : la précision compte."""
    reponse = assistante.repondre("Quels documents faut-il pour le visa ?")
    assert len(reponse["fiches"]) <= 2, reponse["fiches"]


def test_toutes_les_suggestions_d_ouverture_ont_une_reponse():
    for suggestion in savoirs.SUGGESTIONS:
        reponse = assistante.repondre(suggestion["question"])
        assert reponse["ok"] is True, suggestion["question"]
        assert suggestion["cle"] in reponse["fiches"], suggestion["question"]


# ---------------------------------------------------------------------------
# 2. La base de connaissances : sourcée, datée, honnête
# ---------------------------------------------------------------------------
def test_chaque_fiche_a_une_source_ou_se_declare_interne():
    for fiche in savoirs.FICHES:
        assert "sources" in fiche, fiche["cle"]
        if fiche["cle"] == "espace":
            assert fiche["sources"] == [], "la fiche « espace » décrit le site : pas de source externe"
        else:
            assert fiche["sources"], fiche["cle"]


def test_chaque_source_existe_dans_le_catalogue():
    urls = {s["url"] for s in savoirs.SOURCES}
    for fiche in savoirs.FICHES:
        for source in fiche["sources"]:
            assert source["url"] in urls, fiche["cle"]


def test_les_liens_de_source_sont_officiels():
    for source in savoirs.SOURCES:
        assert source["url"].startswith("https://")
        assert any(domaine in source["url"] for domaine in
                   ("diplo.de", "arbeitsagentur.de", "make-it-in-germany.com",
                    "bva.bund.de", "auswaertiges-amt.de")), source["url"]


def test_les_chiffres_verifies_sont_ceux_qui_sont_ecrits():
    argent = next(f for f in savoirs.FICHES if f["cle"] == "argent")
    texte = " ".join(argent["chiffres"])
    assert "280 €/mois" in texte and "70 €/mois" in texte

    visa = next(f for f in savoirs.FICHES if f["cle"] == "visa")
    assert any("75 €" in p for p in visa["points_cles"])
    assert any("18 à 26 ans" in p for p in visa["points_cles"])

    delais = next(f for f in savoirs.FICHES if f["cle"] == "delais")
    assert "8 à 12 semaines" in delais["resume"]


def test_la_fiche_formation_distingue_les_niveaux_de_langue():
    """B1 pour 2 ans et plus, B2 pour la santé, A2 pour moins de 2 ans."""
    fiche = next(f for f in savoirs.FICHES if f["cle"] == "formation")
    points = " ".join(fiche["points_cles"])
    assert "B1" in points and "B2" in points and "A2" in points


def test_la_fiche_chancenkarte_donne_les_bons_seuils():
    fiche = next(f for f in savoirs.FICHES if f["cle"] == "chancenkarte")
    points = " ".join(fiche["points_cles"])
    assert "6 points" in points
    assert "1 091 €" in points
    assert "A1" in points and "B2" in points


def test_la_fiche_spataussiedler_ne_promet_rien():
    fiche = next(f for f in savoirs.FICHES if f["cle"] == "spataussiedler")
    assert "Madagascar n'en fait pas partie" in fiche["resume"]
    assert "1993" in fiche["resume"]
    vigilance = " ".join(fiche["vigilance"])
    assert "Seul le BVA décide" in vigilance


def test_aucune_fiche_ne_promet_un_delai_garanti():
    interdits = ("garantie", "garanti", "100 %", "toujours accepté", "sûr d'obtenir")
    for fiche in savoirs.FICHES:
        corpus = " ".join(str(fiche.get(cle, "")) for cle in
                          ("resume", "points_cles", "etapes", "delais", "vigilance", "conseils"))
        for mot in interdits:
            assert mot not in corpus.lower(), (fiche["cle"], mot)


def test_chaque_fiche_est_datee_globalement():
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", savoirs.MISE_A_JOUR)
    from datetime import date
    assert date.fromisoformat(savoirs.MISE_A_JOUR) <= date.today()


# ---------------------------------------------------------------------------
# 3. La page et l'API
# ---------------------------------------------------------------------------
def test_la_page_exige_une_connexion(s_client):
    r = s_client.get("/allemagne/assistante")
    assert r.status_code in (301, 302, 401)


def test_la_page_repond_et_affiche_les_suggestions(inscrit):
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    assert "Aupairworld Mada" in html
    assert "Quels documents faut-il pour le visa au-pair ?" in html
    assert "data-de-chat" in html
    assert html.count('class="de-puce-suggestion"') >= len(savoirs.SUGGESTIONS)


def test_la_page_n_affiche_aucun_lien_mort(inscrit):
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    for lien in set(re.findall(r'href="(/allemagne/[^"#?]*)"', html)):
        assert inscrit.get(lien).status_code in (200, 301, 302, 403), lien


def test_l_api_exige_une_connexion(s_client):
    """Sans session : refus. (Le CSRF répond 400 avant la redirection, et c'est
    un refus légitime — aucun contenu n'est servi.)"""
    r = s_client.post("/allemagne/api/assistante", json={"question": "visa ?"})
    assert r.status_code in (301, 302, 400, 401, 403)
    assert b"280" not in r.data


def test_l_api_repond_et_trace_la_question(inscrit, s_app):
    r = _poser(inscrit, "Combien gagne un au-pair ?")
    assert r.status_code == 200
    data = r.get_json()
    assert data["ok"] is True and data["reponse"] is True
    assert "280 €/mois" in data["texte"]
    assert data["sources"]
    with s_app.app_context():
        trace = AupairQuestion.query.one()
        assert trace.question == "Combien gagne un au-pair ?"
        assert trace.repondu is True
        assert "argent" in trace.fiches
        assert trace.user_id is not None


def test_l_api_accepte_une_question_sans_reponse_sans_mentir(inscrit, s_app):
    data = _poser(inscrit, "Quelle est la capitale du Pérou ?").get_json()
    assert data["ok"] is True          # l'appel a réussi…
    assert data["reponse"] is False    # …mais l'assistante n'a pas de fiche
    with s_app.app_context():
        assert AupairQuestion.query.one().repondu is False


def test_l_api_refuse_une_question_vide(inscrit):
    r = _poser(inscrit, "   ")
    assert r.status_code == 400
    assert "question" in r.get_json()["error"].lower()


def test_l_api_refuse_une_question_trop_longue(inscrit):
    r = _poser(inscrit, "visa " * 200)
    assert r.status_code == 400
    assert "400" in r.get_json()["error"]


def test_l_api_joint_le_csrf(inscrit):
    """Sans le jeton, la requête est refusée : l'assistante n'est pas ouverte au web."""
    r = inscrit.post("/allemagne/api/assistante", json={"question": "visa ?"})
    assert r.status_code in (400, 403)


def test_les_questions_sans_reponse_sont_reservees_a_l_equipe(inscrit):
    r = inscrit.get("/allemagne/api/assistante/sans-reponse")
    assert r.status_code == 403


# ---------------------------------------------------------------------------
# 4. Le widget : partout, sauf sur sa page
# ---------------------------------------------------------------------------
def test_le_widget_est_sur_toutes_les_pages_de_l_espace(inscrit):
    for chemin in ("/allemagne/", "/allemagne/deutsch", "/allemagne/aupair",
                   "/allemagne/demarches", "/allemagne/phrases"):
        html = inscrit.get(chemin).get_data(as_text=True)
        assert "data-assistante" in html, chemin
        assert "data-assistante-bouton" in html, chemin


def test_le_widget_s_efface_sur_sa_propre_page(inscrit):
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    assert "data-de-chat" in html
    assert 'class="de-assistante"' not in html


def test_le_widget_ne_charge_rien_avant_le_clic(inscrit):
    html = inscrit.get("/allemagne/").get_data(as_text=True)
    assert "data-assistante-panneau hidden" in html


def test_l_onglet_assistante_est_dans_la_navigation():
    html = (GABARITS / "_onglets.html").read_text(encoding="utf-8")
    assert "allemagne.assistante_page" in html
    # Build 1.043.0 : douzième entrée, « Programme B1 » (route réelle).
    # Build 1.063.0 : treizième entrée, « Cours A2.1 » (route réelle).
    assert len(re.findall(r'class="de-onglet\{\{', html)) == 13


def test_le_script_de_l_assistante_est_branche():
    script = (RACINE / "app" / "static" / "js" / "assistante.js").read_text(encoding="utf-8")
    for attendu in ("[data-de-chat]", "[data-assistante]", "de-msg--charge",
                    "allemagne/api/assistante", "csrf", "versHtml"):
        assert attendu in script, attendu


def test_le_widget_se_pose_au_dessus_de_la_barre_mobile():
    """Sur téléphone, il ne doit jamais recouvrir les onglets du bas (z-index 45)."""
    css = (RACINE / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    bloc = css[css.index("ASSISTANTE « Aupair »"):]
    assert "78px" in bloc                  # hauteur de la barre mobile
    assert "z-index: 46" in bloc
    assert "100vw" not in bloc


# ---------------------------------------------------------------------------
# 5. Rien n'a bougé ailleurs
# ---------------------------------------------------------------------------
def test_les_pages_de_l_espace_vivent_encore(inscrit):
    for url in ("/allemagne/", "/allemagne/deutsch", "/allemagne/cours",
                "/allemagne/aupair", "/allemagne/demarches", "/allemagne/assistante",
                "/allemagne/phrases", "/allemagne/vocabulaire", "/allemagne/progression"):
        assert inscrit.get(url).status_code == 200, url


def test_le_module_n_utilise_toujours_pas_overflow_x_hidden():
    css = (RACINE / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    assert "overflow-x: hidden" not in css

def test_la_page_affiche_la_date_des_fiches_de_l_assistante(inscrit):
    """La date affichée est celle des fiches de l'assistante (18/11), pas celle
    des démarches (17/11) : deux sources, deux dates."""
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    attendue = savoirs.MISE_A_JOUR.split("-")
    assert f"{attendue[2]}/{attendue[1]}/{attendue[0]}" in html
    assert "Fiches relues le" in html


def test_une_question_de_suivi_sans_mot_du_domaine_reste_traitee():
    """« Faut-il une assurance ? » n'a aucun mot « Allemagne », mais c'est une
    vraie question de séjour : elle doit trouver sa fiche."""
    reponse = assistante.repondre("Faut-il une assurance ?")
    assert reponse["ok"] is True
    assert "assurance" in reponse["fiches"]


def test_le_widget_n_est_jamais_charge_deux_fois():
    """Un script chargé deux fois exécute le code deux fois : deux conversations."""
    page = (GABARITS / "assistante.html").read_text(encoding="utf-8")
    assert "js/assistante.js" not in page
    base = (GABARITS / "_base.html").read_text(encoding="utf-8")
    assert base.count("js/assistante.js") == 1


def test_l_accueil_de_l_assistante_n_est_pas_injecte_brut(inscrit):
    """Le markdown de l'accueil (**gras**) est converti par le JS, jamais posé
    avec |safe : la bulle part vide du serveur et se remplit côté navigateur.
    (Le nom « Aupair » de l'en-tête, lui, est du HTML statique normal.)"""
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    assert 'data-de-accueil="' in html
    assert "**Aupairworld Mada**" in html, "le texte brut doit rester en attribut (échappé)"
    # la bulle d'accueil ne doit pas déjà contenir le texte
    debut = html.index('data-de-accueil="')
    bulle = html[debut:debut + 900]
    assert "<strong>Aupairworld Mada</strong>, l" not in bulle
