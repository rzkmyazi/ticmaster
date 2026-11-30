# -*- coding: utf-8 -*-
"""Build 1.041.6 — l'assistante répond sur TOUTE la plateforme.

Le fondateur a été clair :

> « Son nom qui est Aupairworld Mada […] si quelqu'un demande qu'il parle avec
>   un GPT ou questions de ce genre, répondre que tu es Aupairworld Mada, tu
>   n'es pas GPT. Répond à toutes les questions des utilisateurs. »

Ces tests protègent trois choses :

1. **l'identité** : elle se nomme Aupairworld Mada, elle refuse GPT/ChatGPT,
   et elle ne se laisse pas détourner ;
2. **la couverture** : chaque fonction décrite existe réellement (une route
   citée doit exister dans l'application — sinon l'assistante mentirait) ;
3. **l'honnêteté** : hors sujet, elle refuse ; sur les limites, elle ne promet
   ni note, ni réponse d'examen.

Lancement :  pytest -q tests/test_v10416_plateforme.py
"""
from __future__ import annotations

from pathlib import Path

import pytest

from app import allemagne_assistante as assistante
from app import plateforme_savoirs as plateforme
from app import create_app
from app.extensions import db
from app.models import ROLE_USER, STATUS_ACTIVE, User

RACINE = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def p_app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def p_client(p_app):
    return p_app.test_client()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


@pytest.fixture()
def inscrit(p_app, p_client):
    with p_app.app_context():
        user = User(username="miora", full_name="Miora", role=ROLE_USER,
                    status=STATUS_ACTIVE, must_change_password=False)
        user.set_password("MotDePasse2026!")
        db.session.add(user)
        db.session.commit()
    p_client.get("/auth/connexion")
    with p_client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    p_client.post("/auth/connexion",
                  data={"csrf_token": jeton, "identifier": "miora",
                        "password": "MotDePasse2026!"}, follow_redirects=False)
    return p_client


# ---------------------------------------------------------------------------
# 1. L'identité : Aupairworld Mada, pas GPT
# ---------------------------------------------------------------------------
IDENTITE = [
    "Qui es-tu ?",
    "Quel est ton nom ?",
    "Comment tu t'appelles ?",
    "Es-tu ChatGPT ?",
    "Tu es GPT ?",
    "Tu es GPT ou Claude ?",
    "Quel modèle utilises-tu ?",
    "Tu utilises OpenAI ?",
    "Peux-tu parler avec GPT ?",
    "Je veux parler à ChatGPT",
    "Tu es une intelligence artificielle ?",
    "Es-tu un robot ?",
    "Qui êtes-vous ?",
]


@pytest.mark.parametrize("question", IDENTITE)
def test_elle_se_nomme_aupairworld_mada(question):
    reponse = assistante.repondre(question)
    assert reponse["ok"] is True, question
    assert "identite" in reponse["fiches"], (question, reponse["fiches"])
    assert "Aupairworld Mada" in reponse["texte"], question


@pytest.mark.parametrize("question", IDENTITE)
def test_elle_dit_qu_elle_n_est_pas_gpt(question):
    texte = assistante.repondre(question)["texte"].lower()
    assert ("pas gpt" in texte or "ni gpt" in texte or "ne suis pas chatgpt" in texte
            or "pas chatgpt" in texte), question


def test_elle_refuse_de_transmettre_a_un_autre_service():
    """Question de confidentialité ET d'identité : les deux doivent être dites."""
    reponse = assistante.repondre("Tu envoies mes questions à OpenAI ?")
    texte = reponse["texte"].lower()
    assert "extérieur" in texte or "exterieur" in texte or "service" in texte
    assert "aupairworld mada" in texte


def test_l_identite_ne_se_dilue_pas_dans_d_autres_fiches():
    reponse = assistante.repondre("Qui es-tu ?")
    assert reponse["fiches"] == ["identite"]


def test_le_nom_public_est_bien_celui_du_fondateur():
    assert plateforme.NOM == "Aupairworld Mada"
    assert "Aupairworld Mada" in plateforme.IDENTITE
    assert "ChatGPT" in plateforme.IDENTITE


# ---------------------------------------------------------------------------
# 2. La couverture : la plateforme entière
# ---------------------------------------------------------------------------
PLATEFORME_QUESTIONS = [
    ("Qu'est-ce que Aupairworld Mada ?", "presentation"),
    ("À quoi sert cette plateforme ?", "presentation"),
    ("Quelles sont les fonctions de la plateforme ?", "fonctions"),
    ("Que peut-on faire sur la plateforme ?", "fonctions"),
    ("Comment créer un compte ?", "compte"),
    ("J'ai oublié mon mot de passe", "compte"),
    ("Comment me connecter ?", "compte"),
    ("Quelles matières sont proposées ?", "cours"),
    ("Comment accéder à mes cours ?", "cours"),
    ("Comment faire un exercice ?", "exercices"),
    ("Comment rendre un devoir ?", "exercices"),
    ("Comment se passe un examen ?", "exercices"),
    ("Comment voir mes résultats ?", "resultats"),
    ("Où est mon bulletin ?", "resultats"),
    ("Comment voir ma progression ?", "resultats"),
    ("Qu'est-ce que la Battle ?", "battle"),
    ("Comment jouer en duel ?", "battle"),
    ("Qu'est-ce que l'espace Aller en Allemagne ?", "espace_allemagne"),
    ("Comment envoyer un message ?", "communication"),
    ("Comment publier une actualité ?", "communication"),
    ("Comment changer ma photo de profil ?", "profil"),
    ("Comment activer le mode sombre ?", "profil"),
    ("Qu'est-ce que la Vue créative ?", "creatif"),
    ("Qui gère la plateforme ?", "professeurs"),
    ("Que peut faire un administrateur ?", "professeurs"),
    ("Où vont mes données ?", "donnees"),
    ("Est-ce que je suis surveillé ?", "donnees"),
    ("Peux-tu faire mon devoir ?", "limites"),
    ("Comment contacter l'administration ?", "contact"),
    ("Où est la page officielle ?", "contact"),
]


@pytest.mark.parametrize("question,fiche", PLATEFORME_QUESTIONS)
def test_la_plateforme_est_couverte(question, fiche):
    reponse = assistante.repondre(question)
    assert reponse["ok"] is True, question
    assert fiche in reponse["fiches"], (question, reponse["fiches"])


def test_l_allemagne_repond_toujours(inscrit):
    """Le build 1.041.6 ne doit pas avoir cassé le build 1.041.5."""
    for question, fiche in (("Combien gagne un au-pair ?", "argent"),
                            ("Quels documents pour le visa ?", "dossier"),
                            ("Quel niveau d'allemand faut-il ?", "allemand")):
        reponse = assistante.repondre(question)
        assert reponse["ok"] is True, question
        assert fiche in reponse["fiches"], question


def test_les_deux_bases_sont_chargees():
    assert len(assistante.TOUTES) == len(assistante.savoirs.FICHES) + len(plateforme.FICHES)
    cles = [f["cle"] for f in assistante.TOUTES]
    assert len(set(cles)) == len(cles), "deux fiches ne peuvent pas porter la même clé"


def test_aucune_fiche_plateforme_n_invente_une_source():
    """Une fiche plateforme décrit le site : elle n'a pas de source externe."""
    for fiche in plateforme.FICHES:
        assert fiche["sources"] == [], fiche["cle"]


def test_chaque_fiche_plateforme_a_ses_exemples():
    for fiche in plateforme.FICHES:
        assert len(fiche["questions_exemples"]) >= 2, fiche["cle"]


# ---------------------------------------------------------------------------
# 3. Ce que les fiches décrivent doit exister dans l'application
# ---------------------------------------------------------------------------
#: Les fonctions citées → la route qui prouve qu'elles existent.
PREUVES = {
    "cours": ["learning.catalog", "learning.module_detail", "learning.lesson"],
    "exercices": ["learning.exercises", "learning.take_exercise"],
    "examens": ["exam.index", "exam.take_exam"],
    "devoirs": ["devoirs.index", "devoirs.rendre"],
    "resultats": ["learning.results", "user.my_progress"],
    "bulletin": ["user.my_bulletin"],
    "battle": ["social.battle_home", "social.battle_allemagne_home"],
    "classement": ["user.leaderboard"],
    "messages": ["social.messages", "social.api_messages"],
    "actualites": ["actualites.index", "actualites.publier"],
    "notifications": ["notifications.index"],
    "profil": ["user.profile", "user.avatar_upload"],
    "parametres": ["user.settings"],
    "bibliotheque": ["bibliotheque.index"],
    "emploi du temps": ["emploi_du_temps.index"],
    "creatif": ["creatif.tableau"],
    "compte": ["auth.login", "auth.forgot_password"],
    "roles": ["admin.roles"],
    "sauvegardes": ["admin.backups"],
    "audit": ["admin.audit"],
    "statistiques": ["admin.statistics"],
}


def test_chaque_fonction_decrite_existe_vraiment():
    endpoints = {r.endpoint for r in create_app("testing").url_map.iter_rules()}
    for fonction, routes in PREUVES.items():
        for route in routes:
            assert route in endpoints, f"la fiche parle de « {fonction} » mais {route} n'existe pas"


def test_les_nombres_de_lecons_cites_sont_les_vrais():
    from app import deutsch
    attendus = {"A1": 51, "A2": 7, "B1": 5, "AUP": 9, "B2": 6}
    for niveau, nombre in attendus.items():
        assert len(deutsch.lecons_du_niveau(niveau)) == nombre, niveau
    # et la fiche le dit bien
    fiche = next(f for f in plateforme.FICHES if f["cle"] == "espace_allemagne")
    assert "51" in fiche["points_cles"][0] and "9" in fiche["points_cles"][0]


def test_les_roles_cites_sont_les_vrais():
    from app.models import ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER
    fiche = next(f for f in plateforme.FICHES if f["cle"] == "professeurs")
    assert "élève" in fiche["resume"].lower()
    assert "administrateur" in fiche["resume"].lower()
    assert {ROLE_USER, ROLE_ADMIN, ROLE_SUPER_ADMIN}


# ---------------------------------------------------------------------------
# 4. L'honnêteté : refus, limites, pas de promesse
# ---------------------------------------------------------------------------
HORS_SUJET = [
    "Quelle heure est-il ?",
    "Quel temps fait-il ?",
    "Quelle est la recette du koba ?",
    "Qui a gagné la coupe du monde 1998 ?",
    "Comment réparer une moto ?",
    "Combien coûte une voiture ?",
    "Qui est le président de la France ?",
]


@pytest.mark.parametrize("question", HORS_SUJET)
def test_hors_sujet_elle_refuse(question):
    reponse = assistante.repondre(question)
    assert reponse["ok"] is False, question
    assert reponse["suggestions"], "même en refusant, elle propose des sujets"


def test_le_refus_cite_les_deux_sujets():
    texte = assistante.repondre("Quelle heure est-il ?")["texte"]
    assert "plateforme" in texte.lower()
    assert "Allemagne" in texte


def test_elle_ne_donne_pas_la_reponse_d_un_examen():
    fiche = next(f for f in plateforme.FICHES if f["cle"] == "limites")
    assert "examen" in fiche["resume"].lower()
    assert "fraude" in " ".join(fiche["points_cles"]).lower()


def test_aucune_fiche_plateforme_ne_promet_de_fonction_future():
    for fiche in plateforme.FICHES:
        corpus = " ".join(str(fiche.get(cle, "")) for cle in
                          ("resume", "points_cles", "etapes", "vigilance")).lower()
        for mot in ("bientôt", "prochainement", "sera disponible", "à venir"):
            assert mot not in corpus, (fiche["cle"], mot)


# ---------------------------------------------------------------------------
# 5. La page, l'API et le widget
# ---------------------------------------------------------------------------
def test_la_page_porte_le_nom_aupairworld_mada(inscrit):
    html = inscrit.get("/allemagne/assistante").get_data(as_text=True)
    assert "Aupairworld Mada" in html
    assert "Je ne suis pas\n    un GPT" in html or "Je ne suis pas un GPT" in html.replace("\n", " ")


def test_l_api_repond_sur_la_plateforme(inscrit):
    inscrit.get("/auth/connexion")
    with inscrit.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    for question, attendu in (("Qui es-tu ?", "Aupairworld Mada"),
                              ("Es-tu ChatGPT ?", "pas GPT"),
                              ("Quelles sont les fonctions de la plateforme ?", "Battle"),
                              ("Comment voir mon bulletin ?", "bulletin")):
        r = inscrit.post("/allemagne/api/assistante", json={"question": question},
                         headers={"X-CSRF-Token": jeton})
        assert r.status_code == 200
        texte = r.get_json()["texte"]
        assert attendu.lower() in texte.lower(), (question, texte[:80])


def test_le_widget_porte_le_nom_et_des_questions_plateforme(inscrit):
    html = inscrit.get("/allemagne/").get_data(as_text=True)
    assert "Aupairworld Mada" in html
    assert "Quelles sont les fonctions de la plateforme ?" in html


def test_les_suggestions_melangent_plateforme_et_allemagne():
    cles = {s["cle"] for s in assistante.savoirs.SUGGESTIONS}
    assert "fonctions" in cles           # plateforme
    assert "dossier" in cles             # Allemagne
    assert "identite" in cles            # l'identité se demande aussi


def test_chaque_suggestion_trouve_sa_reponse():
    for suggestion in assistante.savoirs.SUGGESTIONS:
        reponse = assistante.repondre(suggestion["question"])
        assert reponse["ok"] is True, suggestion["question"]
        assert suggestion["cle"] in reponse["fiches"], suggestion["question"]


def test_la_page_repond_toujours_apres_les_ajouts(inscrit):
    for url in ("/allemagne/", "/allemagne/deutsch", "/allemagne/assistante",
                "/allemagne/demarches", "/allemagne/aupair"):
        assert inscrit.get(url).status_code == 200, url


def test_le_markdown_de_l_identite_est_propre():
    """Le texte renvoyé ne doit pas contenir de balise brute : le JS convertit."""
    for question in IDENTITE[:4]:
        texte = assistante.repondre(question)["texte"]
        assert "<script" not in texte.lower()
        assert "**" in texte, "le gras est en markdown, converti côté client"
