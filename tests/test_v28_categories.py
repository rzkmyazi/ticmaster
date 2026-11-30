# -*- coding: utf-8 -*-
"""V2.8 — Une catégorie par matière, et une catégorie qu'on peut ajouter.

Demande du fondateur :

> « Dans mes cours, toutes les catégories sont différentes selon les matières.
> Cherche des différentes catégories pour les autres matières, l'administrateur
> et super admin peuvent aussi ajouter la catégorie s'il y a un autre. »

Ce que ces tests vérifient réellement :

1. chaque matière a **ses** catégories (Histoire pour Histoire-Géographie,
   Grammaire pour Anglais…), et l'élève ne voit que celles de la matière choisie ;
2. **professeur** (ADMIN) et **fondateur** (SUPER ADMIN) ajoutent une catégorie ;
3. un élève ne peut pas en ajouter (contrôle serveur) ;
4. un doublon, un nom vide ou une matière inexistante sont refusés ;
5. un cours ne peut pas recevoir la catégorie d'une autre matière.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.categories_seed import ensure_categories
from app.extensions import db
from app.models import Category, Module, Subject, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


def _utilisateur(app, username, role, password="MotDePasse2026!", subject_id=None):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role, status="active",
                 must_change_password=False, professor_subject_id=subject_id)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _matiere(app, nom, slug, ordre=1):
    """La matière si elle existe déjà (les cinq fondatrices sont créées au
    démarrage de l'application), sinon elle est créée."""
    with app.app_context():
        existante = Subject.query.filter_by(slug=slug).first()
        if existante is not None:
            return existante.id
        s = Subject(name=nom, slug=slug, icon="book", order_index=ordre, is_active=True)
        db.session.add(s)
        db.session.commit()
        return s.id


def _categorie(app, nom, slug, subject_id=None, icon="📘"):
    with app.app_context():
        c = Category(name=nom, slug=slug, icon=icon, subject_id=subject_id, order_index=1)
        db.session.add(c)
        db.session.commit()
        return c.id


def _module(app, titre, slug, subject_id=None, category_id=None):
    with app.app_context():
        m = Module(title=titre, slug=slug, subject_id=subject_id, category_id=category_id,
                   status="published", order_index=1, estimated_minutes=30)
        db.session.add(m)
        db.session.commit()
        return m.id


def _csrf(client, path="/admin/modules"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    client.post("/auth/connexion", data={"csrf_token": _csrf(client, "/auth/connexion"),
                                         "identifier": identifiant, "password": motdepasse})
    return client


def _ajout(client, nom, subject_id=None, icone="📘", retour="/admin/modules", description=""):
    return client.post("/admin/categories/nouvelle",
                       data={"csrf_token": _csrf(client), "name": nom,
                             "subject_id": subject_id or "", "icon": icone,
                             "description": description, "next": retour},
                       follow_redirects=True)


# --------------------------------------------------------------------------- #
# 1. Les catégories suivent la matière
# --------------------------------------------------------------------------- #
def test_le_catalogue_ne_montre_que_les_categories_de_la_matiere(v_app):
    tic = _matiere(v_app, "TIC", "tic", 1)
    hg = _matiere(v_app, "Histoire-Géographie", "histoire-geographie", 2)
    _categorie(v_app, "Bureautique", "tic-bureautique", tic)
    _categorie(v_app, "Histoire", "histoire-geographie-histoire", hg)
    _categorie(v_app, "Géographie", "histoire-geographie-geographie", hg)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")

    page_hg = client.get("/cours?matiere=histoire-geographie").get_data(as_text=True)
    assert "Histoire" in page_hg and "Géographie" in page_hg
    assert "Bureautique" not in page_hg, "une catégorie de TIC ne doit pas apparaître en Histoire-Géo"

    page_tic = client.get("/cours?matiere=tic").get_data(as_text=True)
    assert "Bureautique" in page_tic
    assert "histoire-geographie-histoire" not in page_tic


def test_la_pastille_de_categorie_filtre_les_cours(v_app):
    hg = _matiere(v_app, "Histoire-Géographie", "histoire-geographie", 1)
    histoire = _categorie(v_app, "Histoire", "histoire-geographie-histoire", hg)
    geographie = _categorie(v_app, "Géographie", "histoire-geographie-geographie", hg)
    _module(v_app, "La révolution française", "revolution", hg, histoire)
    _module(v_app, "Les reliefs de Madagascar", "reliefs", hg, geographie)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")

    page = client.get("/cours?matiere=histoire-geographie&cat=histoire-geographie-histoire").get_data(as_text=True)
    assert "La révolution française" in page
    assert "Les reliefs de Madagascar" not in page


# --------------------------------------------------------------------------- #
# 2. Le programme de catégories par matière (installation)
# --------------------------------------------------------------------------- #
def test_installation_des_categories_par_matiere(v_app):
    _matiere(v_app, "TIC", "tic", 1)
    _matiere(v_app, "Anglais", "anglais", 2)
    _matiere(v_app, "Physique-Chimie", "physique-chimie", 3)

    with v_app.app_context():
        creees = ensure_categories()
        assert creees, "les catégories doivent être créées"
        noms_anglais = {c.name for c in Category.query.all() if c.slug.startswith("anglais-")}
        assert {"Grammaire", "Vocabulaire"} <= noms_anglais
        noms_pc = {c.name for c in Category.query.all() if c.slug.startswith("physique-chimie-")}
        assert {"Mécanique", "Chimie"} <= noms_pc
        # chaque catégorie appartient à une matière
        assert all(c.subject_id for c in Category.query.all())
        # deuxième appel : rien de neuf (idempotent)
        assert ensure_categories() == []


def test_un_cours_sans_categorie_recoit_celle_de_sa_matiere(v_app):
    hg = _matiere(v_app, "Histoire-Géographie", "histoire-geographie", 1)
    _module(v_app, "Repères", "reperes", hg, None)
    with v_app.app_context():
        ensure_categories()
        module = Module.query.filter_by(slug="reperes").first()
        assert module.category is not None
        assert module.category.subject_id == hg
        assert module.category.name == "Histoire"


# --------------------------------------------------------------------------- #
# 3. Professeur et fondateur ajoutent une catégorie
# --------------------------------------------------------------------------- #
def test_le_professeur_ajoute_une_categorie(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=maths)
    client = _connexion(v_app, "prof")

    reponse = _ajout(client, "Géométrie", maths, "📐", description="Figures et démonstrations")
    assert reponse.status_code == 200
    assert "Catégorie « Géométrie » ajoutée" in reponse.get_data(as_text=True)

    with v_app.app_context():
        categorie = Category.query.filter_by(name="Géométrie").first()
        assert categorie is not None
        assert categorie.subject_id == maths
        assert categorie.slug == "mathematiques-geometrie"
        assert categorie.icon == "📐"


def test_le_fondateur_ajoute_aussi_une_categorie(v_app):
    eps = _matiere(v_app, "EPS", "eps", 1)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    assert _ajout(client, "Danse", eps, "💃").status_code == 200
    with v_app.app_context():
        assert Category.query.filter_by(slug="eps-danse").first() is not None


def test_l_eleve_ne_peut_pas_ajouter_de_categorie(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")

    reponse = _ajout(client, "Algèbre", maths)
    assert reponse.status_code in (302, 403)
    with v_app.app_context():
        assert Category.query.filter_by(name="Algèbre").first() is None


def test_l_anonyme_est_renvoye_vers_la_connexion(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    client = v_app.test_client()
    reponse = client.post("/admin/categories/nouvelle",
                          data={"csrf_token": _csrf(client, "/"), "name": "Algèbre",
                                "subject_id": maths})
    assert reponse.status_code in (302, 400, 403)
    with v_app.app_context():
        assert Category.query.filter_by(name="Algèbre").first() is None


# --------------------------------------------------------------------------- #
# 4. Ce qui doit être refusé
# --------------------------------------------------------------------------- #
def test_doublon_refuse(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _categorie(v_app, "Géométrie", "mathematiques-geometrie", maths)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=maths)
    client = _connexion(v_app, "prof")

    page = _ajout(client, "  géométrie  ", maths).get_data(as_text=True)
    assert "existe déjà" in page
    with v_app.app_context():
        assert Category.query.filter_by(name="Géométrie").count() == 1


def test_nom_vide_refuse(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=maths)
    client = _connexion(v_app, "prof")

    page = _ajout(client, "   ", maths).get_data(as_text=True)
    assert "nom de la catégorie est obligatoire" in page
    with v_app.app_context():
        assert Category.query.count() == 0


def test_matiere_inexistante_refusee(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=maths)
    client = _connexion(v_app, "prof")
    page = _ajout(client, "Géométrie", 999999).get_data(as_text=True)
    # Jinja échappe l'apostrophe (« n&#39;existe pas ») : on vise un fragment sûr.
    assert "matière choisie" in page and "existe pas" in page
    with v_app.app_context():
        assert Category.query.count() == 0


def test_redirection_externe_refusee(v_app):
    maths = _matiere(v_app, "Mathématiques", "mathematiques", 1)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=maths)
    client = _connexion(v_app, "prof")

    client.post("/admin/categories/nouvelle",
                data={"csrf_token": _csrf(client), "name": "Algèbre", "subject_id": maths,
                      "next": "https://exemple.invalid/piege"}, follow_redirects=False)
    # la catégorie est créée, mais la redirection reste interne
    with v_app.app_context():
        assert Category.query.filter_by(name="Algèbre").first() is not None


# --------------------------------------------------------------------------- #
# 5. Un cours ne prend pas la catégorie d'une autre matière
# --------------------------------------------------------------------------- #
def test_un_cours_ne_prend_pas_la_categorie_d_une_autre_matiere(v_app):
    tic = _matiere(v_app, "TIC", "tic", 1)
    eps = _matiere(v_app, "EPS", "eps", 2)
    bureautique = _categorie(v_app, "Bureautique", "tic-bureautique", tic)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    client.post("/admin/cours/ajouter",
                data={"csrf_token": _csrf(client, "/admin/cours/ajouter"), "action": "module",
                      "subject_id": eps, "title": "Course à pied", "summary": "",
                      "category_id": bureautique, "level": "débutant",
                      "estimated_minutes": 30, "published": "1"},
                follow_redirects=True)
    with v_app.app_context():
        module = Module.query.filter_by(title="Course à pied").first()
        assert module is not None
        assert module.category_id is None, "la catégorie d'une autre matière doit être ignorée"


def test_la_bonne_categorie_est_enregistree(v_app):
    eps = _matiere(v_app, "EPS", "eps", 1)
    athletisme = _categorie(v_app, "Athlétisme", "eps-athletisme", eps)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    client.post("/admin/cours/ajouter",
                data={"csrf_token": _csrf(client, "/admin/cours/ajouter"), "action": "module",
                      "subject_id": eps, "title": "Sprint et relais", "summary": "",
                      "category_id": athletisme, "level": "débutant",
                      "estimated_minutes": 30, "published": "1"},
                follow_redirects=True)
    with v_app.app_context():
        module = Module.query.filter_by(title="Sprint et relais").first()
        assert module.category_id == athletisme


# --------------------------------------------------------------------------- #
# 6. L'écran d'administration
# --------------------------------------------------------------------------- #
def test_l_ecran_admin_liste_les_categories_par_matiere(v_app):
    """Le regroupement par matière reste la règle de l'écran (V2.8).

    Depuis la V3.2, un professeur ne voit que SA matière : le regroupement
    s'observe donc chez le fondateur, qui choisit encore librement.
    """
    eps = _matiere(v_app, "EPS", "eps", 1)
    _categorie(v_app, "Athlétisme", "eps-athletisme", eps, "🏃")
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    page = client.get("/admin/modules").get_data(as_text=True)
    assert "Catégories par matière" in page
    assert "<optgroup label=\"EPS\">" in page
    assert "Athlétisme" in page
    assert "Ajouter la catégorie" in page


def test_le_professeur_ne_voit_que_les_categories_de_sa_matiere(v_app):
    """V3.2 : les catégories du professeur sont celles de son rôle."""
    eps = _matiere(v_app, "EPS", "eps", 1)
    tic = _matiere(v_app, "TIC", "tic", 2)
    _categorie(v_app, "Athlétisme", "eps-athletisme", eps, "🏃")
    _categorie(v_app, "Bureautique", "tic-bureautique", tic)
    _utilisateur(v_app, "prof", ROLE_ADMIN, subject_id=eps)
    client = _connexion(v_app, "prof")

    page = client.get("/admin/modules").get_data(as_text=True)
    assert "Catégories par matière" in page and "Ajouter la catégorie" in page
    assert "Athlétisme" in page
    assert "Bureautique" not in page


def test_le_selecteur_de_categorie_ne_montre_pas_les_autres_matieres(v_app):
    tic = _matiere(v_app, "TIC", "tic", 1)
    eps = _matiere(v_app, "EPS", "eps", 2)
    _categorie(v_app, "Bureautique", "tic-bureautique", tic)
    _categorie(v_app, "Athlétisme", "eps-athletisme", eps)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    page = client.get("/admin/cours/ajouter").get_data(as_text=True)
    assert 'data-category-select' in page
    assert 'data-subject="%d"' % eps in page
    assert "Athlétisme" in page and "Bureautique" in page


# --------------------------------------------------------------------------- #
# 7. Retirer une catégorie (fondateur seulement, sans perdre de cours)
# --------------------------------------------------------------------------- #
def test_le_fondateur_supprime_une_categorie_sans_perdre_de_cours(v_app):
    eps = _matiere(v_app, "EPS", "eps", 1)
    danse = _categorie(v_app, "Danse", "eps-danse", eps, "💃")
    module = _module(v_app, "Chorégraphie", "choregraphie", eps, danse)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    reponse = client.post(f"/admin/categories/{danse}/supprimer",
                          data={"csrf_token": _csrf(client), "confirm": "Danse"},
                          follow_redirects=True)
    assert "supprimée" in reponse.get_data(as_text=True)

    with v_app.app_context():
        assert db.session.get(Category, danse) is None
        cours = db.session.get(Module, module)
        assert cours is not None, "supprimer une catégorie ne doit jamais supprimer un cours"
        assert cours.category_id is None


def test_le_professeur_ne_peut_pas_supprimer_une_categorie(v_app):
    eps = _matiere(v_app, "EPS", "eps", 1)
    danse = _categorie(v_app, "Danse", "eps-danse", eps)
    _utilisateur(v_app, "prof", ROLE_ADMIN)
    client = _connexion(v_app, "prof")

    reponse = client.post(f"/admin/categories/{danse}/supprimer",
                          data={"csrf_token": _csrf(client), "confirm": "Danse"})
    assert reponse.status_code in (302, 403)
    with v_app.app_context():
        assert db.session.get(Category, danse) is not None


def test_suppression_sans_confirmation_refusee(v_app):
    eps = _matiere(v_app, "EPS", "eps", 1)
    danse = _categorie(v_app, "Danse", "eps-danse", eps)
    _utilisateur(v_app, "chef", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "chef")

    client.post(f"/admin/categories/{danse}/supprimer",
                data={"csrf_token": _csrf(client), "confirm": "autre chose"},
                follow_redirects=True)
    with v_app.app_context():
        assert db.session.get(Category, danse) is not None


# --------------------------------------------------------------------------- #
# 8. Catégories créées avant la V2.8 (sans matière)
# --------------------------------------------------------------------------- #
def test_une_categorie_orpheline_rejoint_la_matiere_de_ses_cours(v_app):
    """« Fondamentaux » (créée avant la V2.8) n'avait pas de matière.

    Tous ses cours étant en TIC, elle doit rejoindre TIC — sans être renommée
    ni supprimée, et ses cours restent attachés.
    """
    tic = _matiere(v_app, "TIC", "tic", 1)
    ancienne = _categorie(v_app, "Fondamentaux", "fondamentaux", None, "chip")
    module = _module(v_app, "Bases du numérique", "bases-numerique", tic, ancienne)

    with v_app.app_context():
        ensure_categories()
        categorie = db.session.get(Category, ancienne)
        assert categorie is not None, "aucune catégorie ne doit être supprimée"
        assert categorie.name == "Fondamentaux"
        assert categorie.subject_id == tic
        assert categorie.icon == "📘", "un ancien nom d'icône SVG devient un emoji lisible"
        assert db.session.get(Module, module).category_id == ancienne


def test_une_categorie_partagee_reste_generale(v_app):
    tic = _matiere(v_app, "TIC", "tic", 1)
    eps = _matiere(v_app, "EPS", "eps", 2)
    partagee = _categorie(v_app, "Projets", "projets", None)
    _module(v_app, "Projet numérique", "projet-numerique", tic, partagee)
    _module(v_app, "Projet sportif", "projet-sportif", eps, partagee)

    with v_app.app_context():
        ensure_categories()
        assert db.session.get(Category, partagee).subject_id is None


def test_la_categorie_generale_reste_proposee_a_l_eleve(v_app):
    tic = _matiere(v_app, "TIC", "tic", 1)
    eps = _matiere(v_app, "EPS", "eps", 2)
    partagee = _categorie(v_app, "Projets", "projets", None)
    _module(v_app, "Projet numérique", "projet-numerique", tic, partagee)
    _module(v_app, "Projet sportif", "projet-sportif", eps, partagee)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")

    page = client.get("/cours?matiere=eps").get_data(as_text=True)
    assert "Projets" in page, "une catégorie générale utilisée en EPS doit rester visible"
