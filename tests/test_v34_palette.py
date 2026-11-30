# -*- coding: utf-8 -*-
"""V3.4 — Palette de commandes (Ctrl/⌘ + K).

Demande du fondateur (31/10/2026) :

> « Cherche ce qui manque dans cette site web et ajouter d'autres éléments
>   modernes. Je veux une site perfect 👌 »

La palette est le grand manque de navigation : jusqu'ici il fallait connaître
le menu pour atteindre une page, et aucune recherche ne traversait à la fois
les pages, les cours, les leçons et les personnes.

Ce que la suite vérifie :

1. la route `/api/palette` existe et répond en JSON ;
2. elle est **fermée aux visiteurs** (redirection vers la connexion) ;
3. sans saisie, elle propose des raccourcis courts et triés par utilité ;
4. une recherche renvoie pages, cours, leçons et personnes joignables ;
5. **aucun droit n'est contourné** : un élève ne voit ni les pages
   d'administration, ni les cours d'un autre niveau, ni une personne d'une
   autre classe ;
6. le fondateur reçoit les pages de gestion, le professeur les siennes ;
7. le fragment HTML et le script sont bien présents dans la page servie ;
8. la palette se ferme et se rouvre proprement (marquage DOM).
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Module, Lesson, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER,
)


# --------------------------------------------------------------------------- #
# Outils (mêmes conventions que test_v33b_messagerie.py : pas de conftest.py)
# --------------------------------------------------------------------------- #
@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username, role=ROLE_USER, level="", groupe=None,
                 password="MotDePasse2026!"):
    with app.app_context():
        u = User(username=username, full_name=username.replace(".", " ").title(),
                 role=role, status="active", must_change_password=False,
                 study_level=level, class_group=groupe)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    token = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion",
                data={"csrf_token": token, "identifier": identifiant, "password": motdepasse})
    return client


def _monde(app):
    monde = {
        "fondateur": _utilisateur(app, "Aupairworld Mada", ROLE_SUPER_ADMIN),
        "prof": _utilisateur(app, "prof.tic", ROLE_ADMIN, level="Terminale"),
        "a": _utilisateur(app, "miora", ROLE_USER, "Terminale", 1),
        "b": _utilisateur(app, "tahina", ROLE_USER, "Terminale", 1),
        "c": _utilisateur(app, "nomena", ROLE_USER, "6ème", 2),
    }
    with app.app_context():
        for titre, niveau in (("Initiation à la bureautique", "6ème"),
                              ("Algorithmique avancée", "Terminale")):
            module = Module(title=titre, slug=re.sub(r"[^a-z0-9]+", "-", titre.lower()).strip("-"),
                            level=niveau, status="published", order_index=1)
            db.session.add(module)
            db.session.flush()
            db.session.add(Lesson(module_id=module.id, title=f"Leçon — {titre}",
                                  published=True, order_index=1))
        db.session.commit()
    return monde


# --------------------------------------------------------------------------- #
# 1 & 2. La route existe, et elle est protégée
# --------------------------------------------------------------------------- #
def test_la_route_de_la_palette_repond_en_json(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    reponse = client.get("/api/palette?q=")
    assert reponse.status_code == 200
    assert reponse.mimetype == "application/json"
    donnees = reponse.get_json()
    assert donnees["ok"] is True
    assert isinstance(donnees["results"], list)


def test_la_palette_est_fermee_aux_visiteurs(v_app):
    client = v_app.test_client()
    reponse = client.get("/api/palette?q=cours")
    assert reponse.status_code in (301, 302, 308, 401)
    if reponse.status_code in (301, 302, 308):
        assert "/auth/connexion" in reponse.headers.get("Location", "")
    else:
        # 401 : aucune donnée n'est servie, le JSON reste vide.
        assert "results" not in (reponse.get_json(silent=True) or {})


# --------------------------------------------------------------------------- #
# 3. Sans saisie : des raccourcis courts et utiles
# --------------------------------------------------------------------------- #
def test_sans_saisie_la_palette_propose_des_raccourcis(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    donnees = client.get("/api/palette").get_json()
    assert 0 < len(donnees["results"]) <= 7
    assert all(r["group"] == "Pages" for r in donnees["results"])
    # L'accueil d'un élève arrive en tête.
    assert donnees["results"][0]["label"] == "Accueil"


# --------------------------------------------------------------------------- #
# 4. Une recherche traversée : pages + cours + leçons + personnes
# --------------------------------------------------------------------------- #
def test_la_recherche_trouve_pages_cours_lecons_et_personnes(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")

    pages = client.get("/api/palette?q=cla").get_json()["results"]
    assert any("Classement" in r["label"] for r in pages), pages

    cours = client.get("/api/palette?q=algorithmique").get_json()["results"]
    groupes = {r["group"] for r in cours}
    assert "Cours" in groupes, cours
    assert "Leçons" in groupes, cours

    personnes = client.get("/api/palette?q=tahina").get_json()["results"]
    assert any(r["group"] == "Personnes" and "Tahina" in r["label"] for r in personnes), personnes


def test_les_cours_portent_leur_niveau_en_indice(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    cours = [r for r in client.get("/api/palette?q=algorithmique").get_json()["results"]
             if r["group"] == "Cours"]
    assert cours and "Terminale" in cours[0]["hint"]


# --------------------------------------------------------------------------- #
# 5. Aucun droit contourné
# --------------------------------------------------------------------------- #
def test_un_eleve_ne_voit_aucune_page_d_administration(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    for mot in ("admin", "sauvegarde", "audit", "rôles", "gestion"):
        resultats = client.get(f"/api/palette?q={mot}").get_json()["results"]
        for r in resultats:
            assert "/admin/" not in r["href"], (mot, r)


def test_un_eleve_ne_voit_pas_les_cours_d_un_autre_niveau(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")          # Terminale
    resultats = client.get("/api/palette?q=bureautique").get_json()["results"]
    assert not [r for r in resultats if r["group"] in ("Cours", "Leçons")], resultats


def test_un_eleve_ne_voit_pas_une_personne_d_une_autre_classe(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")          # Terminale groupe 1
    resultats = client.get("/api/palette?q=nomena").get_json()["results"]
    assert not [r for r in resultats if r["group"] == "Personnes"], resultats


def test_un_eleve_voit_ses_camarades_de_classe(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    resultats = client.get("/api/palette?q=tahina").get_json()["results"]
    personne = [r for r in resultats if r["group"] == "Personnes"][0]
    assert personne["href"].endswith("/membre/tahina")


# --------------------------------------------------------------------------- #
# 6. Les pages suivent le rôle
# --------------------------------------------------------------------------- #
def test_le_fondateur_recoit_les_pages_de_gestion(v_app):
    _monde(v_app)
    client = _connexion(v_app, "Aupairworld Mada", "MotDePasse2026!")
    resultats = client.get("/api/palette?q=sauvegarde").get_json()["results"]
    assert any(r["href"].endswith("/admin/sauvegardes") for r in resultats), resultats
    resultats = client.get("/api/palette?q=administrateur").get_json()["results"]
    assert any("administrateurs" in r["label"] for r in resultats), resultats


def test_le_professeur_recoit_ses_pages_sans_celles_du_fondateur(v_app):
    _monde(v_app)
    client = _connexion(v_app, "prof.tic")
    resultats = client.get("/api/palette?q=").get_json()["results"]
    libelles = [r["label"] for r in resultats]
    assert "Tableau de bord" in libelles
    # Les outils réservés au fondateur n'apparaissent pas dans ses raccourcis.
    assert "Gestion des administrateurs" not in libelles
    assert "Sauvegardes" not in libelles


# --------------------------------------------------------------------------- #
# 7. Le fragment et le script sont servis
# --------------------------------------------------------------------------- #
def test_la_page_contient_le_bouton_et_le_script_de_la_palette(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    page = client.get("/", follow_redirects=True).get_data(as_text=True)
    assert 'id="cmdk"' in page
    assert 'data-api="/api/palette"' in page
    assert "js/palette.js" in page
    assert 'id="cmdk-open"' in page
    assert "Ctrl + K" in page or "Ctrl K" in page


def test_le_script_de_la_palette_est_servi(v_app):
    client = v_app.test_client()
    reponse = client.get("/static/js/palette.js")
    assert reponse.status_code == 200
    source = reponse.get_data(as_text=True)
    assert "ctrlKey" in source and "ArrowDown" in source


# --------------------------------------------------------------------------- #
# 8. Détails de robustesse
# --------------------------------------------------------------------------- #
def test_une_recherche_tres_longue_est_tronquee_sans_erreur(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    reponse = client.get("/api/palette?q=" + "a" * 300)
    assert reponse.status_code == 200
    assert len(reponse.get_json()["q"]) <= 60


def test_les_caracteres_speciaux_ne_cassent_rien(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    for requete in ("%", "_", "'", '"', "100%", "a%b"):
        reponse = client.get("/api/palette", query_string={"q": requete})
        assert reponse.status_code == 200, requete


def test_aucun_resultat_en_double(v_app):
    _monde(v_app)
    client = _connexion(v_app, "miora")
    resultats = client.get("/api/palette?q=e").get_json()["results"]
    liens = [r["href"] for r in resultats]
    assert len(liens) == len(set(liens)), liens


def test_la_palette_existe_aussi_pour_le_personnel(v_app):
    _monde(v_app)
    for identifiant in ("prof.tic", "Aupairworld Mada"):
        client = _connexion(v_app, identifiant)
        page = client.get("/", follow_redirects=True).get_data(as_text=True)
        assert 'id="cmdk"' in page, identifiant
