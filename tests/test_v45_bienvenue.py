# -*- coding: utf-8 -*-
"""Build 1.022.0 — page de bienvenue : l'affiche du rôle.

Ce que ces tests garantissent :
  • chaque rôle voit **son** affiche et aucune autre (élève / professeur / fondateur) ;
  • le bouton « Continuer » est posé aux coordonnées mesurées de chaque image
    et mène exactement à la destination décidée par le serveur — depuis le
    build 1.035.0, **les Actualités** pour tous les rôles (demande du
    fondateur : « quand j'ouvre le site c'est pas le Dashboard qui s'ouvre en
    premier, mais l'actualité »). Le tableau de bord reste accessible par le
    menu de chaque espace ;
  • un `?next=` ne peut pas emmener quelqu'un hors de son périmètre
    (un élève ne sera jamais déposé dans `/admin/…`, l'inverse non plus) ;
  • la page ne s'affiche qu'après connexion, ne s'écrit pas en base et reste
    accessible (un seul titre, texte de l'affiche lisible par les lecteurs d'écran) ;
  • les affiches sont réellement servies, en WebP et en repli JPEG.
"""
from __future__ import annotations

import re

import pytest

from app import create_app
from app.extensions import db
from app.models import ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, User


MOT_DE_PASSE = "Bienvenue2026!"


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_URL_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _utilisateur(application, identifiant, role, nom=None, mot_de_passe=MOT_DE_PASSE,
                 changer_mdp=False):
    with application.app_context():
        u = User(username=identifiant, full_name=nom or identifiant.title(),
                 role=role, status="active", must_change_password=changer_mdp)
        u.set_password(mot_de_passe)
        db.session.add(u)
        db.session.commit()
        return u.id


def _jeton(client):
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        return sess.get("csrf_token")


def _connexion(client, identifiant, mot_de_passe=MOT_DE_PASSE):
    return client.post("/auth/connexion",
                       data={"csrf_token": _jeton(client), "identifier": identifiant,
                             "password": mot_de_passe})


def _ouvrir(application, identifiant, role=ROLE_USER, **kw):
    _utilisateur(application, identifiant, role, **kw)
    client = application.test_client()
    reponse = _connexion(client, identifiant)
    return client, reponse


def _page(client, reponse):
    assert reponse.status_code == 302
    assert reponse.headers["Location"].startswith("/bienvenue")
    return client.get(reponse.headers["Location"]).get_data(as_text=True)


def _cible(page: str) -> str:
    """Lien du bouton : il pointe toujours vers la route serveur `/bienvenue/continuer`."""
    return re.search(r'href="([^"]+)" data-continuer', page).group(1)


def _destination(client, page: str) -> str:
    """Suit le bouton et renvoie la destination réellement décidée par le serveur."""
    bouton = _cible(page)
    assert bouton == "/bienvenue/continuer"
    retour = client.get(bouton)
    assert retour.status_code == 302
    return retour.headers["Location"]


# --------------------------------------------------------------------------- #
# 1. Une affiche par rôle, et une seule
# --------------------------------------------------------------------------- #
def test_l_eleve_voit_l_affiche_des_etudiants(app):
    client, reponse = _ouvrir(app, "eleve")
    page = _page(client, reponse)

    assert 'data-affiche="etudiants"' in page
    assert "img/bienvenue/etudiants" in page
    # la phrase de l'affiche, lisible aussi sans voir l'image
    # l'apostrophe est échappée par Jinja : on vérifie la phrase sans elle
    assert "Bienvenue chers étudiants dans la nouvelle plateforme d&#39;éducation" in page
    assert "ravis de vous trouver parmi nous" in page
    assert "Apprendre • Progresser • Réussir" in page
    # et surtout : aucune affiche d'un autre rôle
    assert "professeurs" not in page
    assert "super-administrateur" not in page


def test_le_professeur_voit_l_affiche_des_professeurs(app):
    client, reponse = _ouvrir(app, "prof", ROLE_ADMIN, nom="Soa Rakoto")
    page = _page(client, reponse)

    assert 'data-affiche="professeurs"' in page
    assert "Chers Professeurs" in page
    assert "nous sommes heureux de vous accueillir" in page
    assert "Enseigner • Accompagner • Inspirer" in page
    assert "etudiants" not in page
    assert "super-administrateur" not in page


def test_le_fondateur_voit_l_affiche_super_administrateur(app):
    client, reponse = _ouvrir(app, "chef", ROLE_SUPER_ADMIN, nom="Le Fondateur")
    page = _page(client, reponse)

    assert 'data-affiche="super-administrateur"' in page
    assert "Chers Super Administrateur" in page
    assert "gérer et faire évoluer TIC MASTER" in page
    assert "Contrôler • Décider • Innover" in page
    assert "etudiants" not in page
    assert "professeurs" not in page


def test_le_role_vient_du_serveur_pas_de_l_url(app):
    """Manipuler l'URL ne change pas l'affiche : elle vient de la session."""
    _utilisateur(app, "eleve", ROLE_USER)
    client = app.test_client()
    _connexion(client, "eleve")
    page = client.get("/bienvenue?role=super_admin&affiche=professeurs&next=/admin/").get_data(as_text=True)

    assert 'data-affiche="etudiants"' in page
    assert "super-administrateur" not in page


# --------------------------------------------------------------------------- #
# 2. Le bouton « Continuer » et la géométrie
# --------------------------------------------------------------------------- #
def test_le_bouton_est_pose_sur_la_pastille_mesuree(app):
    """Les coordonnées sont celles de l'image : le bouton ne peut pas flotter."""
    client, reponse = _ouvrir(app, "eleve")
    page = _page(client, reponse)

    assert "--g: 28.14%" in page       # bord gauche de la pastille dessinée
    assert "--t: 80.35%" in page       # son bord haut
    assert "--l: 45.5%" in page        # sa largeur
    assert "--hh: 7.0%" in page        # sa hauteur
    # et le cadre garde le ratio exact de l'image
    assert "--rr: 1066 / 1842" in page


def test_le_bouton_mene_a_l_espace_de_l_eleve(app):
    client, reponse = _ouvrir(app, "eleve")
    page = _page(client, reponse)

    assert _destination(client, page) == "/actualites"
    assert client.get("/actualites").status_code == 200
    assert client.get("/espace").status_code == 200      # le tableau de bord reste ouvert


def test_le_bouton_mene_a_l_administration_pour_un_professeur(app):
    client, reponse = _ouvrir(app, "prof", ROLE_ADMIN)
    page = _page(client, reponse)

    assert _destination(client, page) == "/actualites"
    assert client.get("/admin/").status_code == 200      # l'administration reste ouverte


def test_le_bouton_mene_a_l_administration_pour_le_fondateur(app):
    client, reponse = _ouvrir(app, "chef", ROLE_SUPER_ADMIN)
    page = _page(client, reponse)

    assert _destination(client, page) == "/actualites"
    assert client.get("/admin/").status_code == 200


# --------------------------------------------------------------------------- #
# 3. Sécurité des redirections
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("piege", ["https://exemple.test/pirate", "//exemple.test", "exemple.test"])
def test_next_externe_est_ignore(app, piege):
    client, _ = _ouvrir(app, "eleve")
    page = client.get(f"/bienvenue?next={piege}").get_data(as_text=True)
    assert _destination(client, page) == "/actualites"
    assert "exemple.test" not in _cible(page)


def test_un_eleve_ne_peut_pas_etre_envoye_dans_l_admin(app):
    """Le `?next=` est borné au périmètre du rôle, dès la fabrication du lien."""
    client, _ = _ouvrir(app, "eleve")
    page = client.get("/bienvenue?next=/admin/utilisateurs").get_data(as_text=True)
    assert _destination(client, page) == "/actualites"


def test_un_administrateur_ne_peut_pas_etre_envoye_dans_l_espace_eleve(app):
    client, _ = _ouvrir(app, "prof", ROLE_ADMIN)
    page = client.get("/bienvenue?next=/espace").get_data(as_text=True)
    assert _destination(client, page) == "/actualites"


def test_aucun_parametre_ne_deplace_la_destination(app):
    """Même un `next` interne (ex. `/actualites`) ne change pas la destination.

    Build 1.023.0 — le bouton « Continuer » ne suit jamais le paramètre.
    Build 1.035.0 — sa destination est désormais l'actualité, pour tous.
    """
    client, _ = _ouvrir(app, "eleve")
    for piege in ("/bibliotheque", "/admin/utilisateurs", "/creatif"):
        page = client.get(f"/bienvenue?next={piege}").get_data(as_text=True)
        assert _destination(client, page) == "/actualites", piege


def test_la_page_exige_une_connexion(app):
    client = app.test_client()
    reponse = client.get("/bienvenue")
    assert reponse.status_code == 302
    assert "/auth/connexion" in reponse.headers["Location"]


def test_un_lien_profond_est_respecte_des_la_connexion(app):
    _utilisateur(app, "eleve", ROLE_USER)
    client = app.test_client()
    reponse = client.post("/auth/connexion?next=/espace",
                          data={"csrf_token": _jeton(client), "identifier": "eleve",
                                "password": MOT_DE_PASSE})
    assert reponse.status_code == 302
    assert reponse.headers["Location"] == "/espace"


# --------------------------------------------------------------------------- #
# 4. Le parcours : une fois, puis on circule librement
# --------------------------------------------------------------------------- #
def test_la_page_ne_bloque_pas_le_tableau_de_bord(app):
    client, _ = _ouvrir(app, "eleve")

    espace = client.get("/espace")
    assert espace.status_code == 200
    assert "/bienvenue" not in espace.headers.get("Location", "")

    client.get("/auth/deconnexion")
    reponse = _connexion(client, "eleve")
    assert reponse.headers["Location"].startswith("/bienvenue")


def test_on_peut_revoir_l_affiche(app):
    client, _ = _ouvrir(app, "eleve")
    assert client.get("/bienvenue?revoir=1").status_code == 200


def test_un_compte_neuf_passe_par_la_bienvenue_apres_son_mot_de_passe(app):
    """Mot de passe temporaire : la première visite mérite aussi l'affiche."""
    _utilisateur(app, "nouveau", ROLE_USER, nom="Nouveau Venu", changer_mdp=True)
    client = app.test_client()
    reponse = _connexion(client, "nouveau")
    assert reponse.headers["Location"].endswith("/auth/changer-mot-de-passe")

    page = client.get("/auth/changer-mot-de-passe").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    change = client.post("/auth/changer-mot-de-passe", data={
        "csrf_token": jeton, "current_password": MOT_DE_PASSE,
        "new_password": "NouveauMotDePasse2026!", "confirm_password": "NouveauMotDePasse2026!",
    })
    assert change.status_code == 302
    assert change.headers["Location"].startswith("/bienvenue")
    assert "Bienvenue chers étudiants" in client.get(change.headers["Location"]).get_data(as_text=True)


# --------------------------------------------------------------------------- #
# 5. Le rendu : sobre, accessible, sans ressource externe
# --------------------------------------------------------------------------- #
def test_la_page_est_bien_formee(app):
    client, reponse = _ouvrir(app, "eleve", nom="Rado")
    page = _page(client, reponse)

    assert page.count("<h1") == 1                     # un seul titre principal
    assert 'class="bv-a11y"' in page                  # le texte de l'affiche reste lisible
    assert 'alt=""' in page                           # l'affiche est décorative (texte fourni à côté)
    assert 'width="1066" height="1842"' in page        # dimensions connues : aucun saut de mise en page
    assert "css/bienvenue.css" in page
    assert "fetchpriority=\"high\"" in page            # l'affiche est la ressource prioritaire
    # aucune ressource distante : tout vient du site
    assert "http://" not in page.replace("http://localhost", "").replace("http://127.0.0.1", "")
    assert "https://" not in page
    # ni menu, ni pied de page, ni statistiques
    assert "public-header" not in page
    assert "public-footer" not in page


def test_les_affiches_sont_reellement_servies(app):
    client = app.test_client()
    for nom in ("etudiants", "professeurs", "super-administrateur"):
        for suffixe in ("-720.webp", ".webp", ".jpg"):
            r = client.get(f"/static/img/bienvenue/{nom}{suffixe}")
            assert r.status_code == 200, nom + suffixe
            assert len(r.data) > 40_000, nom + suffixe


def test_la_page_n_ecrit_rien_en_base(app):
    client, reponse = _ouvrir(app, "eleve")
    with app.app_context():
        avant = db.session.execute(db.text("SELECT COUNT(*) FROM audit_logs")).scalar()
    client.get(reponse.headers["Location"])
    with app.app_context():
        apres = db.session.execute(db.text("SELECT COUNT(*) FROM audit_logs")).scalar()
    assert avant == apres


# --------------------------------------------------------------------------- #
# 6. La route « Continuer » (build 1.023.0)
# --------------------------------------------------------------------------- #
def test_continuer_exige_une_connexion(app):
    client = app.test_client()
    reponse = client.get("/bienvenue/continuer")
    assert reponse.status_code == 302
    assert "/auth/connexion" in reponse.headers["Location"]


@pytest.mark.parametrize("role,attendu", [(ROLE_USER, "/actualites"),
                                          (ROLE_ADMIN, "/actualites"),
                                          (ROLE_SUPER_ADMIN, "/actualites")])
def test_continuer_choisit_l_espace_du_role(app, role, attendu):
    client, _ = _ouvrir(app, f"compte-{role}", role)
    reponse = client.get("/bienvenue/continuer")
    assert reponse.status_code == 302
    assert reponse.headers["Location"] == attendu


@pytest.mark.parametrize("piege", ["/actualites", "/creatif", "/admin/utilisateurs",
                                   "https://exemple.test", "//exemple.test"])
def test_continuer_ignore_tout_parametre(app, piege):
    """Un `?next=` collé sur la route ne déplace rien : le rôle décide."""
    client, _ = _ouvrir(app, "eleve")
    reponse = client.get(f"/bienvenue/continuer?next={piege}")
    assert reponse.headers["Location"] == "/actualites"


def test_continuer_journalise_la_destination(app):
    from app.models import AuditLog

    client, _ = _ouvrir(app, "prof", ROLE_ADMIN)
    client.get("/bienvenue/continuer")
    with app.app_context():
        entree = AuditLog.query.filter_by(action="bienvenue.continuer").order_by(
            AuditLog.id.desc()).first()
        assert entree is not None
        assert entree.target == "/actualites"
        assert "admin" in (entree.details or "")      # le rôle reste journalisé
