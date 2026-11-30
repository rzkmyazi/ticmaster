# -*- coding: utf-8 -*-
"""V2.9 — Protection des captures d'écran + bulletin personnel de l'élève.

Demandes du fondateur :

> « Super Admin : dans paramètre ajouter une section qui peuvent activer et
> désactiver la capture d'écran dans l'administrateur et Utilisateurs(élève) »
> « On ne peut pas capture l'écran quand c'est activer. »
> « Dans la section Étudiants, ajouter une onglet Bulletin de ses propres notes
> et son rang, et ajouter tous ce qui existe dans un bulletin. »

Ce que ces tests vérifient réellement :

1. les **deux interrupteurs** (administrateurs / élèves) sont indépendants ;
2. la protection ne s'applique qu'au rôle concerné, et jamais aux visiteurs ;
3. les pages protégées portent bien l'attribut et chargent le script ;
4. le **bulletin personnel** affiche les vraies notes, le rang et la mention ;
5. un élève ne peut pas lire le bulletin d'un autre (identifiant de session) ;
6. un administrateur est renvoyé vers les bulletins de classe ;
7. le bulletin et les listes de classe restent **imprimables** malgré la protection.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db
from app.models import (Attempt, AuditLog, Exercise, Module, Setting, Subject, User,
                        ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER)


@pytest.fixture()
def v_app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
def _utilisateur(app, username, role, password="MotDePasse2026!"):
    with app.app_context():
        u = User(username=username, full_name=username.title(), role=role,
                 status="active", must_change_password=False)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        return u.id


def _classe(app):
    """Une matière, un cours, un exercice — et deux copies remises."""
    with app.app_context():
        matiere = Subject.query.filter_by(slug="tic").first()
        if matiere is None:
            matiere = Subject(name="TIC", slug="tic", icon="book", order_index=1, is_active=True)
            db.session.add(matiere)
            db.session.flush()
        module = Module(title="Bureautique", slug="v29-bureautique", subject_id=matiere.id,
                        status="published", order_index=1, estimated_minutes=30)
        db.session.add(module)
        db.session.flush()
        exercice = Exercise(module_id=module.id, title="Quiz tableur", kind="exercise",
                            published=True, pass_score=50, created_by=1)
        db.session.add(exercice)
        db.session.flush()
        notes = {"apprenant": (15, 20), "camarade": (9, 20)}
        for username, (score, bareme) in notes.items():
            eleve = User.query.filter_by(username=username).first()
            if eleve is None:  # la classe se crée au besoin, comme dans une vraie promo
                eleve = User(username=username, full_name=username.title(), role=ROLE_USER,
                             status="active", must_change_password=False, class_group="1")
                eleve.set_password("MotDePasse2026!")
                db.session.add(eleve)
                db.session.flush()
            db.session.add(Attempt(user_id=eleve.id, exercise_id=exercice.id,
                                   score=score, max_score=bareme, status="submitted"))
        db.session.commit()
        return matiere.id


def _csrf(client, path="/auth/connexion"):
    client.get(path)
    with client.session_transaction() as sess:
        return sess.get("csrf_token") or ""


def _connexion(app, identifiant, motdepasse="MotDePasse2026!"):
    client = app.test_client()
    client.post("/auth/connexion", data={"csrf_token": _csrf(client),
                                         "identifier": identifiant, "password": motdepasse})
    return client


def _enfants(app, username, role):
    """Un élève et un professeur prêts à l'emploi."""
    return (_utilisateur(app, username, role) if role else None)


def _reglages(client, admin=False, eleve=False, chemin="/admin/parametres"):
    return client.post(chemin, data={
        "csrf_token": _csrf(client, "/admin/parametres"),
        "section": "capture",
        "capture_admin": "1" if admin else "",
        "capture_user": "1" if eleve else "",
    }, follow_redirects=True)


# --------------------------------------------------------------------------- #
# 1. Les deux interrupteurs sont indépendants
# --------------------------------------------------------------------------- #
def test_par_defaut_aucune_protection(v_app):
    from app.settings_service import capture_guard_active, capture_guard_admin, capture_guard_user

    with v_app.app_context():
        assert capture_guard_admin() is False
        assert capture_guard_user() is False
        assert capture_guard_active("user") is False
        assert capture_guard_active("admin") is False
        assert capture_guard_active("super_admin") is False
        assert capture_guard_active(None) is False


def test_le_fondateur_active_les_eleves_seulement(v_app):
    from app.settings_service import capture_guard_active

    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    _reglages(client, admin=False, eleve=True)

    with v_app.app_context():
        assert Setting.get("capture_guard_user") == "1"
        assert Setting.get("capture_guard_admin") == "0"
        assert capture_guard_active("user") is True
        assert capture_guard_active("admin") is False
        assert capture_guard_active("super_admin") is False


def test_le_fondateur_active_les_administrateurs_seulement(v_app):
    from app.settings_service import capture_guard_active

    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    _reglages(client, admin=True, eleve=False)

    with v_app.app_context():
        assert capture_guard_active("admin") is True
        assert capture_guard_active("super_admin") is True
        assert capture_guard_active("user") is False


def test_la_protection_se_coupe_a_nouveau(v_app):
    from app.settings_service import capture_guard_active

    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    _reglages(client, admin=True, eleve=True)
    _reglages(client, admin=False, eleve=False)

    with v_app.app_context():
        assert capture_guard_active("admin") is False
        assert capture_guard_active("user") is False


def test_un_eleve_ne_peut_pas_regler_la_protection(v_app):
    from app.settings_service import capture_guard_active

    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")
    reponse = _reglages(client, admin=True, eleve=True)

    assert reponse.status_code in (302, 403), "la page Paramètres est réservée à l'administration"
    with v_app.app_context():
        assert capture_guard_active("user") is False
        assert Setting.get("capture_guard_user", "0") != "1"


def test_le_changement_est_trace_dans_le_journal(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    _reglages(client, admin=True, eleve=False)

    with v_app.app_context():
        trace = AuditLog.query.filter_by(action="settings.capture_guard").order_by(AuditLog.id.desc()).first()
        assert trace is not None, "chaque changement doit laisser une trace"
        assert "administrateurs=actif" in trace.details
        assert "élèves=inactif" in trace.details


# --------------------------------------------------------------------------- #
# 2. La page Paramètres montre les deux interrupteurs
# --------------------------------------------------------------------------- #
def test_l_onglet_capture_est_visible_pour_le_fondateur(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    page = client.get("/admin/parametres?onglet=capture").get_data(as_text=True)

    assert "Capture d'écran" in page
    assert 'name="capture_admin"' in page and 'name="capture_user"' in page
    assert "Administrateurs" in page and "Utilisateurs (élèves)" in page
    assert 'id="tab-capture"' in page


def test_l_interrupteur_coche_suit_le_reglage(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    client = _connexion(v_app, "Aupairworld Mada")
    _reglages(client, admin=False, eleve=True)
    page = client.get("/admin/parametres?onglet=capture").get_data(as_text=True)

    bloc_admin = page.split('name="capture_admin"')[1].split(">")[0]
    bloc_eleve = page.split('name="capture_user"')[1].split(">")[0]
    assert "checked" not in bloc_admin, "les administrateurs sont restés déprotégés"
    assert "checked" in bloc_eleve, "les élèves sont protégés : la case doit être cochée"


# --------------------------------------------------------------------------- #
# 3. L'effet réel sur les pages
# --------------------------------------------------------------------------- #
def test_la_page_de_l_eleve_protege_est_marquee(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    fondateur = _connexion(v_app, "Aupairworld Mada")
    _reglages(fondateur, admin=False, eleve=True)

    page = _connexion(v_app, "apprenant").get("/espace").get_data(as_text=True)
    assert 'data-capture-guard="1"' in page
    assert "capture-guard.js" in page


def test_la_page_de_l_eleve_non_protege_reste_libre(v_app):
    _utilisateur(v_app, "apprenant", ROLE_USER)
    page = _connexion(v_app, "apprenant").get("/espace").get_data(as_text=True)

    assert 'data-capture-guard="1"' not in page
    assert "capture-guard.js" not in page


def test_les_deux_espaces_sont_proteges_separement(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "prof", ROLE_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)

    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=True, eleve=False)
    admin_page = _connexion(v_app, "prof").get("/admin/").get_data(as_text=True)
    eleve_page = _connexion(v_app, "apprenant").get("/espace").get_data(as_text=True)
    assert 'data-capture-guard="1"' in admin_page
    assert 'data-capture-guard="1"' not in eleve_page

    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=False, eleve=True)
    admin_page = _connexion(v_app, "prof").get("/admin/").get_data(as_text=True)
    eleve_page = _connexion(v_app, "apprenant").get("/espace").get_data(as_text=True)
    assert 'data-capture-guard="1"' not in admin_page
    assert 'data-capture-guard="1"' in eleve_page


def test_les_pages_publiques_ne_sont_jamais_protegees(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=True, eleve=True)

    page = v_app.test_client().get("/").get_data(as_text=True)
    assert 'data-capture-guard="1"' not in page


# --------------------------------------------------------------------------- #
# 4. Le bulletin personnel de l'élève
# --------------------------------------------------------------------------- #
def test_le_bulletin_montre_les_vraies_notes_et_le_rang(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    _utilisateur(v_app, "camarade", ROLE_USER)
    _classe(v_app)

    page = _connexion(v_app, "apprenant").get("/mon-bulletin").get_data(as_text=True)
    assert "Bulletin de notes" in page
    assert "15.0" in page, "la note réelle de l'élève (15/20) doit apparaître"
    # Le numéro de build (« v=1.009.0 ») contient lui aussi « 9.0 » : on le
    # retire avant de vérifier qu'aucune note de camarade n'est affichée.
    import re as _re
    page_sans_version = _re.sub(r"v=\d+\.\d+\.\d+|build \d+\.\d+\.\d+", "", page)
    assert "9.0" not in page_sans_version, "un élève ne voit pas les notes d'un camarade"
    assert "Rang" in page and "1" in page
    assert "Mention" in page
    assert "Appréciation" in page
    assert "Moyenne générale" in page


def test_le_bulletin_est_imprimable_malgre_la_protection(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    _classe(v_app)
    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=True, eleve=True)

    page = _connexion(v_app, "apprenant").get("/mon-bulletin").get_data(as_text=True)
    assert 'data-capture-guard="1"' in page, "l'élève est bien protégé"
    assert 'data-capture-print="1"' in page, "mais son bulletin doit rester imprimable"
    assert "Imprimer" in page


def test_les_listes_de_classe_restent_imprimables(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "admin", ROLE_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    _classe(v_app)
    with v_app.app_context():
        eleve_id = User.query.filter_by(username="apprenant").first().id

    # protection active pour les administrateurs : l'impression reste ouverte
    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=True, eleve=False)
    client = _connexion(v_app, "Aupairworld Mada")
    for chemin in ("/admin/bulletins", "/admin/classe", f"/admin/notes/{eleve_id}"):
        page = client.get(chemin).get_data(as_text=True)
        assert 'data-capture-guard="1"' in page, f"{chemin} est bien protégée"
        assert 'data-capture-print="1"' in page, f"{chemin} doit rester imprimable"


def test_les_pages_ordinaires_ne_sont_pas_imprimables_quand_protegees(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "apprenant", ROLE_USER)
    _reglages(_connexion(v_app, "Aupairworld Mada"), admin=False, eleve=True)

    page = _connexion(v_app, "apprenant").get("/espace").get_data(as_text=True)
    assert 'data-capture-print="0"' in page


def test_un_administrateur_est_renvoye_hors_du_bulletin_personnel(v_app):
    _utilisateur(v_app, "Aupairworld Mada", ROLE_SUPER_ADMIN)
    _utilisateur(v_app, "prof", ROLE_ADMIN)

    # le professeur n'a pas accès à la page « Bulletins » (réservée au fondateur)
    prof = _connexion(v_app, "prof").get("/mon-bulletin")
    assert prof.status_code == 302
    assert prof.headers["Location"].endswith("/admin/utilisateurs")
    assert _connexion(v_app, "prof").get(prof.headers["Location"]).status_code == 200

    # le fondateur, lui, arrive bien sur les bulletins de classe
    fondateur = _connexion(v_app, "Aupairworld Mada").get("/mon-bulletin")
    assert fondateur.status_code == 302
    assert fondateur.headers["Location"].endswith("/admin/bulletins")


def test_le_bulletin_exige_une_connexion(v_app):
    reponse = v_app.test_client().get("/mon-bulletin")
    assert reponse.status_code == 302
    assert "/connexion" in reponse.headers["Location"]


def test_un_eleve_ne_peut_pas_demander_le_bulletin_d_un_autre(v_app):
    _utilisateur(v_app, "apprenant", ROLE_USER)
    _utilisateur(v_app, "camarade", ROLE_USER)
    _classe(v_app)

    client = _connexion(v_app, "apprenant")
    page = client.get("/mon-bulletin?user_id=999999").get_data(as_text=True)
    assert "apprenant" in page.lower()
    assert "Camara" not in page and "camarade" not in page.lower(), \
        "l'identifiant vient de la session, jamais de l'URL"


def test_le_bulletin_d_un_eleve_sans_note_reste_lisible(v_app):
    _utilisateur(v_app, "apprenant", ROLE_USER)
    page = _connexion(v_app, "apprenant").get("/mon-bulletin").get_data(as_text=True)

    assert "Bulletin de notes" in page
    assert "Non évalué" in page or "—" in page, "aucune note inventée"


def test_le_lien_mon_bulletin_est_dans_le_menu_eleve(v_app):
    """Build 1.026.0 — le bulletin reste accessible, dans le menu ET la feuille.

    L'accueil ne lui consacre plus une carte (il remonte ce qui est à faire),
    mais l'accès ne disparaît pas : menu latéral « Suivi » + feuille « Plus ».
    """
    _utilisateur(v_app, "apprenant", ROLE_USER)
    client = _connexion(v_app, "apprenant")
    page = client.get("/espace").get_data(as_text=True)
    assert "/mon-bulletin" in page
    assert "Mon bulletin" in page
    assert client.get("/mon-bulletin").status_code == 200
