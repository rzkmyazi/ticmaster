# -*- coding: utf-8 -*-
"""V3.5 — Sous-catégories intelligentes, menus déroulants et icônes cohérentes.

Demande du fondateur (31/10/2026) :

> « Il vaut mieux créer des sous-catégories intelligentes, avec des menus
>   déroulants et des icônes cohérentes. L'objectif est de conserver une
>   interface futuriste, élégante et facile à utiliser sur téléphone. »

Ce que la suite vérifie :

1. **Icônes cohérentes** : les catégories livrées avec la plateforme affichent
   l'icône au trait de leur thème (et non un emoji de style variable) ; une
   catégorie créée par le fondateur garde **son** emoji ; une icône SVG choisie
   explicitement est respectée.
2. **Sous-catégories intelligentes** : le nombre de cours est calculé sur ce que
   la personne peut réellement ouvrir (niveau, matière active, recherche).
3. **Menus déroulants** : matière → sous-catégorie, servis par `<details>`
   (donc utilisables sans JavaScript), avec l'option courante marquée.
4. **Regroupement** : sans matière choisie, les cours sont rangés par matière ;
   avec une matière, par sous-catégorie ; les cours sans catégorie restent
   visibles (« Autres cours »).
5. **Menu latéral repliable** : chaque groupe a son bouton, son icône, son
   compteur, et la section de la page courante reste ouverte.
6. **Aucune régression** : les onglets de matières des exercices et des examens
   restent en place (`subject-tabs`), les filtres `?q=` et `?cat=` fonctionnent.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Category, Module, Subject, User, ROLE_SUPER_ADMIN, ROLE_USER,
)
from app.navigation import grouper_par_categorie, grouper_par_matiere, icone_categorie


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username="miora", role=ROLE_USER, niveau="Terminale", groupe=1):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status="active", must_change_password=False,
                 study_level=niveau, class_group=groupe)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        return u.id


def _connexion(app, identifiant="miora", mdp="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion")
    tok = re.search(r'name="csrf_token" value="([^"]+)"', page.get_data(as_text=True)).group(1)
    client.post("/auth/connexion", data={"csrf_token": tok, "identifier": identifiant, "password": mdp})
    return client


def _matiere(app, nom, slug, ordre=1, icon="cpu", actif=True):
    """Crée la matière, ou reprend celle installée au démarrage (TIC…)."""
    with app.app_context():
        m = Subject.query.filter_by(slug=slug).first()
        if m is None:
            m = Subject(name=nom, slug=slug, icon=icon, order_index=ordre, is_active=actif)
            db.session.add(m)
        else:
            m.name, m.icon, m.order_index, m.is_active = nom, icon, ordre, actif
        db.session.commit()
        return m.id


def _categorie(app, nom, slug, subject_id, icon="chip", ordre=1):
    """Crée la catégorie, ou reprend celle installée au démarrage."""
    with app.app_context():
        c = Category.query.filter_by(slug=slug).first()
        if c is None:
            c = Category(name=nom, slug=slug, subject_id=subject_id, icon=icon, order_index=ordre)
            db.session.add(c)
        else:
            c.name, c.subject_id, c.icon, c.order_index = nom, subject_id, icon, ordre
        db.session.commit()
        return c.id


def _module(app, titre, slug, subject_id, category_id=None, niveau=""):
    with app.app_context():
        if Module.query.filter_by(slug=slug).first() is not None:
            return Module.query.filter_by(slug=slug).first().id
        m = Module(title=titre, slug=slug, summary=f"Résumé de {titre}",
                   subject_id=subject_id, category_id=category_id,
                   level=niveau, status="published", order_index=1)
        db.session.add(m)
        db.session.commit()
        return m.id


def _monde(app):
    tic = _matiere(app, "TIC", "tic", 1)
    hg = _matiere(app, "Histoire-Géographie", "histoire-geographie", 2, icon="map")
    bureautique = _categorie(app, "Bureautique", "bureautique", tic, "📊", 1)
    reseaux = _categorie(app, "Réseaux et matériel", "tic-reseaux-et-materiel", tic, "🌐", 2)
    histoire = _categorie(app, "Histoire", "histoire-geographie-histoire", hg, "📜", 3)
    _module(app, "Bureautique avancée", "bureautique-avancee", tic, bureautique, niveau="Terminale")
    _module(app, "Introduction TIC", "introduction-tic", tic, bureautique, niveau="Terminale")
    _module(app, "Repères historiques", "reperes-historiques", hg, histoire, niveau="Terminale")
    _module(app, "Cours sans catégorie", "cours-sans-categorie", tic, None, niveau="Terminale")
    _module(app, "Cours d'un autre niveau", "cours-autre-niveau", tic, reseaux, niveau="6ème")
    return {"tic": tic, "hg": hg, "bureautique": bureautique,
            "reseaux": reseaux, "histoire": histoire}


# --------------------------------------------------------------------------- #
# 1. Icônes cohérentes
# --------------------------------------------------------------------------- #
def test_les_categories_livrees_ont_une_icone_au_trait(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        bureautique = db.session.get(Category, monde["bureautique"])
        histoire = db.session.get(Category, monde["histoire"])
        reseaux = db.session.get(Category, monde["reseaux"])

    # Une catégorie livrée avec la plateforme : SVG au trait, pas d'emoji.
    assert "#i-" in str(icone_categorie(bureautique, 16))
    assert "📊" not in str(icone_categorie(bureautique, 16))
    assert "#i-history" in str(icone_categorie(histoire, 16))
    assert "#i-wifi" in str(icone_categorie(reseaux, 16))


def test_une_categorie_creee_par_le_fondateur_garde_son_emoji(v_app):
    _monde(v_app)
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 9)
    ident = _categorie(v_app, "Géométrie", "mathematiques-geometrie", maths, "📐")
    with v_app.app_context():
        categorie = db.session.get(Category, ident)
        rendu = str(icone_categorie(categorie, 16))
    assert "📐" in rendu
    assert "ic-emoji" in rendu


def test_une_icone_svg_choisie_explicitement_est_respectee(v_app):
    _monde(v_app)
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 9)
    ident = _categorie(v_app, "Algèbre", "mathematiques-algebre", maths, "chart")
    with v_app.app_context():
        categorie = db.session.get(Category, ident)
        assert "#i-chart" in str(icone_categorie(categorie, 16))


def test_une_categorie_sans_icone_recoit_une_icone_deduite_du_nom(v_app):
    _monde(v_app)
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 9)
    ident = _categorie(v_app, "Grammaire avancée", "maths-grammaire", maths, "")
    with v_app.app_context():
        categorie = db.session.get(Category, ident)
        assert "#i-edit" in str(icone_categorie(categorie, 16))


# --------------------------------------------------------------------------- #
# 2. Sous-catégories intelligentes : les comptes
# --------------------------------------------------------------------------- #
def test_les_comptes_de_sous_categories_suivent_le_niveau(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)

    page = client.get("/cours?matiere=tic").get_data(as_text=True)
    # « Bureautique » contient 2 cours de Terminale ; « Réseaux » n'a qu'un
    # cours de 6ème, donc 0 pour cet élève.
    bloc = re.search(r'id="dd-categorie".*?</details>', page, re.S).group(0)
    items = dict(re.findall(r'<span class="dd-name">([^<]+)</span>\s*<span class="dd-count">(\d+)</span>', bloc))
    assert items["Bureautique"] == "2"
    assert items["Réseaux et matériel"] == "0"


def test_les_comptes_de_matieres_suivent_le_niveau(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours").get_data(as_text=True)
    bloc = re.search(r'id="dd-matiere".*?</details>', page, re.S).group(0)
    items = dict(re.findall(r'<span class="dd-name">([^<]+)</span>\s*<span class="dd-count">(\d+)</span>', bloc))
    assert items["TIC"] == "3"          # dont le cours sans catégorie
    assert items["Histoire-Géographie"] == "1"


def test_une_matiere_sans_cours_est_annoncee_comme_vide(v_app):
    """Une matière encore vide reste visible (aucune donnée cachée), mais elle
    affiche « 0 » et un style discret : elle ne trouble pas la lecture."""
    _monde(v_app)
    _matiere(v_app, "Musique", "musique", 9)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours").get_data(as_text=True)
    bloc = re.search(r'id="dd-matiere".*?</details>', page, re.S).group(0)
    ligne = re.search(r'<a class="dd-item is-vide"[^>]*href="/cours\?matiere=musique".*?</a>', bloc, re.S)
    assert ligne and '<span class="dd-count">0</span>' in ligne.group(0)


# --------------------------------------------------------------------------- #
# 3. Menus déroulants
# --------------------------------------------------------------------------- #
def test_le_catalogue_propose_deux_menus_deroulants(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours").get_data(as_text=True)

    assert page.count('class="dd"') == 2
    assert 'id="dd-matiere"' in page and 'id="dd-categorie"' in page
    # <details> : le menu fonctionne même sans JavaScript
    assert page.count("<details") >= 2 and page.count("<summary") >= 2
    assert 'role="listbox"' in page and 'role="option"' in page
    assert 'aria-selected="true"' in page


def test_le_menu_deroulant_marque_le_choix_courant(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours?matiere=tic&cat=bureautique").get_data(as_text=True)
    bloc = re.search(r'id="dd-categorie".*?</details>', page, re.S).group(0)
    actif = re.search(r'class="dd-item is-active[^"]*"\s*role="option"\s*aria-selected="true"\s*href="([^"]+)"', bloc)
    assert actif and "cat=bureautique" in actif.group(1)


def test_les_filtres_sont_rappelés_et_effaçables(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours?matiere=tic&cat=bureautique&q=intro").get_data(as_text=True)
    assert "explorer-filters" in page
    assert "Tout effacer" in page
    assert "Bureautique" in page and "Intro" in page.replace("intro", "Intro")


# --------------------------------------------------------------------------- #
# 4. Regroupement intelligent
# --------------------------------------------------------------------------- #
def test_sans_matiere_les_cours_sont_groupes_par_matiere(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours").get_data(as_text=True)
    titres = re.findall(r'<strong>([^<]+)</strong>\s*<small>', page)
    assert "TIC" in titres and "Histoire-Géographie" in titres


def test_avec_une_matiere_les_cours_sont_groupes_par_sous_categorie(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours?matiere=tic").get_data(as_text=True)
    titres = re.findall(r'<strong>([^<]+)</strong>\s*<small>', page)
    assert "Bureautique" in titres
    assert "Autres cours" in titres          # le cours sans catégorie reste visible
    assert "TIC" not in titres


def test_le_regroupement_garde_tous_les_cours(v_app):
    monde = _monde(v_app)
    with v_app.app_context():
        modules = Module.query.all()
        categories = Category.query.all()
        groupes = grouper_par_categorie(modules, categories)
        assert sum(len(g["cours"]) for g in groupes) == len(modules)

        sujets = Subject.query.all()
        groupes = grouper_par_matiere(modules, sujets)
        assert sum(len(g["cours"]) for g in groupes) == len(modules)


# --------------------------------------------------------------------------- #
# 5. Menu latéral repliable
# --------------------------------------------------------------------------- #
def test_chaque_section_du_menu_a_son_bouton_et_son_icone(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/espace").get_data(as_text=True)

    boutons = re.findall(r'<button type="button" class="nav-title-btn" data-nav-toggle', page)
    assert len(boutons) >= 4
    assert 'aria-controls="nav-sec-' in page
    assert 'class="nav-title-ic"' in page and 'class="nav-title-count"' in page
    # la section de la page courante est signalée
    assert "has-active" in page or "nav-link is-active" in page


def test_les_sections_du_menu_sont_repliables_sans_casser_les_liens(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/espace").get_data(as_text=True)
    # tous les liens d'origine sont toujours là, simplement dans un conteneur
    assert page.count('class="nav-link') >= 10
    assert page.count('class="nav-links"') == page.count("data-nav-toggle")


# --------------------------------------------------------------------------- #
# 6. Aucune régression
# --------------------------------------------------------------------------- #
def test_les_onglets_de_matieres_des_exercices_et_examens_restent(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    for url in ("/exercices", "/examens"):
        page = client.get(url).get_data(as_text=True)
        assert "subject-tabs" in page, url


def test_la_recherche_et_le_filtre_par_categorie_fonctionnent_encore(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)

    par_mot = client.get("/cours?q=introduction").get_data(as_text=True)
    assert "Introduction TIC" in par_mot
    assert "Bureautique avancée" not in par_mot

    par_cat = client.get("/cours?matiere=tic&cat=bureautique").get_data(as_text=True)
    assert "Bureautique avancée" in par_cat
    assert "Cours sans catégorie" not in par_cat


def test_le_catalogue_reste_lisible_sans_javascript(v_app):
    """Sans JavaScript, tous les cours et tous les liens sont présents."""
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours?matiere=tic").get_data(as_text=True)
    for titre in ("Bureautique avancée", "Introduction TIC", "Cours sans catégorie"):
        assert titre in page, titre
    assert page.count('class="module-card') == 3


def test_la_palette_trouve_aussi_les_sous_categories(v_app):
    _monde(v_app)
    _utilisateur(v_app)
    client = _connexion(v_app)
    resultats = client.get("/api/palette?q=bureautique").get_json()["results"]
    groupes = {r["group"] for r in resultats}
    assert "Sous-catégories" in groupes, resultats
    assert any("cat=bureautique" in r["href"] for r in resultats)


def test_la_palette_ne_propose_pas_une_sous_categorie_vide(v_app):
    _monde(v_app)                       # « Réseaux » ne contient qu'un cours de 6ème
    _utilisateur(v_app)                 # élève de Terminale
    client = _connexion(v_app)
    resultats = client.get("/api/palette?q=réseaux").get_json()["results"]
    assert not [r for r in resultats if "cat=tic-reseaux" in r["href"]], resultats


def test_un_eleve_ne_voit_aucune_matiere_masquee(v_app):
    _monde(v_app)
    cachee = _matiere(v_app, "Musique", "musique", 9, actif=False)
    _categorie(v_app, "Chant", "musique-chant", cachee, "🎵")
    _module(v_app, "Chorale", "chorale", cachee, None, niveau="Terminale")
    _utilisateur(v_app)
    client = _connexion(v_app)
    page = client.get("/cours").get_data(as_text=True)
    assert "Chorale" not in page
    assert 'matiere=musique' not in page
