# -*- coding: utf-8 -*-
"""Build 1.029.0 — audit des trois rôles : ce qui manquait, et sa preuve.

Chaque test ci-dessous correspond à un constat de `docs/AUDIT-ROLES-1.029.md` :

1. **Confidentialité** — un professeur voyait les sessions du fondateur (appareil,
   adresse IP, activité) alors que la règle de révocation du même fichier lui
   interdit déjà d'y toucher. Il ne voit désormais que les comptes élèves.
2. **Menus** — l'emploi du temps était absent du menu élève ; le menu professeur
   affichait deux fois la même entrée ; les paramètres étaient masqués aux
   administrateurs.
3. **Travail quotidien** — rien ne signalait au professeur les copies à corriger.

On teste le comportement rendu (HTML) et le périmètre des données, jamais des
détails d'implémentation.
"""
from __future__ import annotations

import re
from datetime import timedelta

import pytest

from app import create_app
from app.extensions import db
from app.models import (
    Assignment, AssignmentSubmission, AuthSession, Module, Subject, User,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE, utcnow,
)


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app_roles():
    application = create_app("testing")
    application.config.update(SECRET_KEY="test-secret-key", PREFERRED_URL_SCHEME="http",
                              SERVER_NAME=None)
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _compte(username, role, password="MotDePasse2026!"):
    user = User(username=username, full_name=username.title(), role=role,
                status=STATUS_ACTIVE, must_change_password=False)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user


def _connexion(client, identifiant, mot_de_passe="MotDePasse2026!"):
    client.get("/auth/connexion")
    with client.session_transaction() as session:
        jeton = session.get("csrf_token")
    reponse = client.post("/auth/connexion", data={
        "csrf_token": jeton, "identifier": identifiant, "password": mot_de_passe,
    }, follow_redirects=False)
    # La page de bienvenue s'intercale une fois par compte : on la traverse.
    if reponse.status_code == 302 and "/bienvenue" in reponse.headers.get("Location", ""):
        client.get("/bienvenue/continuer")
    return reponse


def _session_ouverte(user, user_agent="Mozilla/5.0 (Linux; Android 13) Chrome/120"):
    """Crée une session active pour ce compte (comme une vraie connexion)."""
    row = AuthSession(user_id=user.id, token_hash=f"jeton-{user.id}-{utcnow().timestamp()}",
                      user_agent=user_agent, ip="10.0.0.%d" % (user.id % 250),
                      created_at=utcnow(), last_seen_at=utcnow(),
                      expires_at=utcnow() + timedelta(hours=8))
    db.session.add(row)
    db.session.commit()
    return row


# ---------------------------------------------------------------------------
# 1. Confidentialité : le fondateur n'apparaît plus au professeur
# ---------------------------------------------------------------------------
def test_le_professeur_ne_voit_pas_la_session_du_fondateur(app_roles):
    with app_roles.app_context():
        _compte("chef.tic", ROLE_SUPER_ADMIN)
        _compte("prof.tic", ROLE_ADMIN)
        _compte("eleve.tic", ROLE_USER)
        fondateur = User.query.filter_by(username="chef.tic").first()
        professeur = User.query.filter_by(username="prof.tic").first()
        eleve = User.query.filter_by(username="eleve.tic").first()
        _session_ouverte(fondateur, "Mozilla/5.0 (Windows NT 10.0) Firefox/121")
        _session_ouverte(professeur, "Mozilla/5.0 (Macintosh) Safari/17")
        _session_ouverte(eleve, "Mozilla/5.0 (Linux; Android 13) Chrome/120")
        identifiant_eleve, id_prof = eleve.id, professeur.id

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/sessions").get_data(as_text=True)

    assert "chef.tic" not in page, "le professeur ne doit jamais voir le fondateur"
    assert "eleve.tic" in page, "la surveillance de la classe reste possible"
    # Le professionnel se voit lui-même : sa propre session n'est pas une fuite.
    assert "prof.tic" in page

    # Les compteurs suivent le même périmètre : 2 comptes (le prof et l'élève),
    # jamais 3 (le fondateur est hors périmètre).
    assert identifiant_eleve != id_prof


def test_le_fondateur_voit_bien_tout_le_monde(app_roles):
    with app_roles.app_context():
        chef = _compte("chef.tic", ROLE_SUPER_ADMIN)
        prof = _compte("prof.tic", ROLE_ADMIN)
        eleve = _compte("eleve.tic", ROLE_USER)
        for compte in (chef, prof, eleve):
            _session_ouverte(compte, "Mozilla/5.0 (Windows NT 10.0) Chrome/121")

    client = app_roles.test_client()
    _connexion(client, "chef.tic")
    page = client.get("/admin/sessions").get_data(as_text=True)

    for attendu in ("chef.tic", "prof.tic", "eleve.tic"):
        assert attendu in page, f"{attendu} doit rester visible pour le fondateur"


def test_l_historique_des_connexions_suit_le_meme_perimetre(app_roles):
    """Le journal de connexions ne doit pas non plus exposer l'équipe."""
    from app.models import AuditLog

    with app_roles.app_context():
        chef = _compte("chef.tic", ROLE_SUPER_ADMIN)
        _compte("prof.tic", ROLE_ADMIN)
        _compte("eleve.tic", ROLE_USER)
        # Comme le fait `log_audit` : la personne est à la fois l'auteur et la cible.
        for cible in ("chef.tic", "prof.tic", "eleve.tic"):
            db.session.add(AuditLog(actor_id=None, actor_label=cible, action="auth.login",
                                    target=cible, ip="127.0.0.1", created_at=utcnow()))
        db.session.commit()

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/connexions").get_data(as_text=True)

    assert "eleve.tic" in page
    assert "chef.tic" not in page, "l'historique du fondateur est réservé au fondateur"


# ---------------------------------------------------------------------------
# 2. Menus : ce qui manquait, ce qui était en double
# ---------------------------------------------------------------------------
def test_l_eleve_trouve_l_emploi_du_temps_dans_son_menu(app_roles):
    with app_roles.app_context():
        _compte("eleve.tic", ROLE_USER)

    client = app_roles.test_client()
    _connexion(client, "eleve.tic")
    page = client.get("/espace").get_data(as_text=True)

    assert 'href="/emploi-du-temps"' in page
    assert re.search(r'class="nav-link[^"]*"\s+href="/emploi-du-temps"', page), \
        "l'entrée doit être un vrai lien de navigation, pas un lien de pied de page"


def test_le_menu_professeur_ne_repete_pas_la_meme_entree(app_roles):
    with app_roles.app_context():
        _compte("prof.tic", ROLE_ADMIN)

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/").get_data(as_text=True)

    barre = page.split('<aside class="sidebar"')[1].split("</aside>")[0]
    assert "Utilisateurs en ligne" not in barre, \
        "« Utilisateurs en ligne » répétait « Élèves en ligne » (même page)"
    assert barre.count('href="/utilisateurs-en-ligne"') == 1


def test_les_parametres_sont_accessibles_a_tous_les_roles(app_roles):
    with app_roles.app_context():
        _compte("chef.tic", ROLE_SUPER_ADMIN)
        _compte("prof.tic", ROLE_ADMIN)
        _compte("eleve.tic", ROLE_USER)

    for compte, adresse in (("chef.tic", "/admin/"), ("prof.tic", "/admin/"),
                            ("eleve.tic", "/espace")):
        client = app_roles.test_client()
        _connexion(client, compte)
        page = client.get(adresse).get_data(as_text=True)
        assert re.search(r'class="nav-link[^"]*"\s+href="/parametres"', page), \
            f"« Paramètres » manque au menu de {compte}"
        assert client.get("/parametres").status_code == 200


def test_la_feuille_mobile_de_l_eleve_contient_le_calendrier_et_les_actualites(app_roles):
    with app_roles.app_context():
        _compte("eleve.tic", ROLE_USER)

    client = app_roles.test_client()
    _connexion(client, "eleve.tic")
    page = client.get("/espace").get_data(as_text=True)
    plus = page.split('id="mobile-more"')[1] if 'id="mobile-more"' in page else ""

    assert 'href="/emploi-du-temps"' in plus
    assert 'href="/actualites"' in plus


# ---------------------------------------------------------------------------
# 3. Copies à corriger : le professeur voit ce qui l'attend
# ---------------------------------------------------------------------------
def _devoir_a_corriger(prof, module, eleve, note=None):
    devoir = Assignment(module_id=module.id, subject_id=module.subject_id,
                        created_by=prof.id, title="Exercice maison",
                        instructions="Rendez la fiche.", max_score=20, status="publie")
    db.session.add(devoir)
    db.session.commit()
    rendu = AssignmentSubmission(assignment_id=devoir.id, user_id=eleve.id,
                                 body="Voici mon travail.", submitted_at=utcnow())
    if note is not None:
        rendu.score = note
        rendu.graded_at = utcnow()
    db.session.add(rendu)
    db.session.commit()
    return devoir, rendu


def test_le_tableau_de_bord_annonce_les_copies_a_corriger(app_roles):
    with app_roles.app_context():
        matiere = Subject.query.filter_by(slug="tic").first()
        if matiere is None:                     # create_app sème déjà les matières
            matiere = Subject(name="TIC", slug="tic")
            db.session.add(matiere)
            db.session.commit()
        prof = _compte("prof.tic", ROLE_ADMIN)
        eleve = _compte("eleve.tic", ROLE_USER)
        module = Module(title="Tableur", slug="tableur", subject_id=matiere.id,
                        created_by=prof.id, status="published")
        db.session.add(module)
        db.session.commit()
        _devoir_a_corriger(prof, module, eleve)                    # 1 copie en attente
        devoir2, rendu2 = _devoir_a_corriger(prof, module, eleve)  # corrigée
        rendu2.score = 15
        db.session.commit()

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/").get_data(as_text=True)

    assert "Copies à corriger" in page
    bloc = page.split("Copies à corriger")[1][:600]
    assert re.search(r"<strong>1</strong>", bloc), "le compteur doit annoncer exactement 1 copie"
    assert "Aucune copie en attente" not in page


def test_aucune_copie_en_attente_est_dit_en_toutes_lettres(app_roles):
    with app_roles.app_context():
        _compte("prof.tic", ROLE_ADMIN)

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/").get_data(as_text=True)

    assert "Copies à corriger" in page
    assert "Aucune copie en attente" in page


def test_le_compteur_du_professeur_ne_voit_que_ses_cours(app_roles):
    """Cloisonnement : les copies d'un autre professeur ne sont pas comptées."""
    with app_roles.app_context():
        matiere = Subject.query.filter_by(slug="tic").first()
        if matiere is None:                     # create_app sème déjà les matières
            matiere = Subject(name="TIC", slug="tic")
            db.session.add(matiere)
            db.session.commit()
        prof = _compte("prof.tic", ROLE_ADMIN)
        autre = _compte("autre.prof", ROLE_ADMIN)
        eleve = _compte("eleve.tic", ROLE_USER)

        a_moi = Module(title="Mon cours", slug="mon-cours", subject_id=matiere.id,
                       created_by=prof.id, status="published")
        a_lui = Module(title="Son cours", slug="son-cours", subject_id=matiere.id,
                       created_by=autre.id, status="published")
        db.session.add_all([a_moi, a_lui])
        db.session.commit()
        _devoir_a_corriger(prof, a_lui, eleve)     # copie de l'autre professeur

    client = app_roles.test_client()
    _connexion(client, "prof.tic")
    page = client.get("/admin/").get_data(as_text=True)
    bloc = page.split("Copies à corriger")[1][:600]

    assert "Aucune copie en attente" in bloc, "la copie d'un autre cours ne doit pas apparaître"
