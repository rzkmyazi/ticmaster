# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.005.9 : sauvegarde, restauration et purge (P0).

Ces tests couvrent la sortie de secours du projet : si la base de production
disparaît, il faut pouvoir **la reconstruire**. Ils vérifient donc que :

1. l'export contient **toutes** les tables et les données binaires ;
2. l'export ne contient **aucun secret exploitable** (pas de mot de passe en
   clair — seules les empreintes Argon2id sont en base, et elles le restent) ;
3. l'export est reproductible (même contenu → même fichier) ;
4. la restauration réécrit une base à l'identique, **clés étrangères
   comprises**, y compris le cycle `users ↔ subjects` ;
5. la restauration refuse d'écraser une base non vide sans `--force` ;
6. la purge ne supprime **que** les journaux anciens ;
7. les routes d'administration sont réservées au fondateur.
"""
from __future__ import annotations

import gzip
import io
import json
import os
import re
import sys
import tempfile
from datetime import datetime

import pytest

from app import create_app
from app.backup import (
    FORMAT_VERSION,
    exporter,
    lire,
    nom_de_fichier,
    purger_journaux,
    restaurer,
    simuler_purge,
    statistiques,
    tables,
)
from app.extensions import db
from app.models import AuditLog, AuthSession, Post, PostComment, User


# --------------------------------------------------------------------------- #
@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _remplir(app) -> dict:
    """Quelques données réalistes, dans plusieurs tables liées."""
    with app.app_context():
        u = User(username="miora", full_name="Miora Rakoto", role="user", status="active",
                 study_level="Terminale", must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        post = Post(author_id=u.id, body="Séance de révision sur les réseaux")
        db.session.add(post)
        db.session.commit()
        db.session.add(PostComment(post_id=post.id, author_id=u.id, body="Merci !"))
        db.session.commit()
        return {"user": u.id, "post": post.id}


# --------------------------------------------------------------------------- #
# 1. Contenu de la sauvegarde
# --------------------------------------------------------------------------- #
def test_01_export_contient_toutes_les_tables(app):
    _remplir(app)
    with app.app_context():
        octets, rapport = exporter()
        enveloppe = json.loads(gzip.decompress(octets))
        attendues = {t.name for t in tables()}
        assert set(enveloppe["tables"]) == attendues
        assert enveloppe["format"] == FORMAT_VERSION
        assert rapport["tables"] == len(attendues)
        assert enveloppe["lignes"]["users"] >= 1
        assert enveloppe["lignes"]["posts"] >= 1


def test_02_export_conserve_les_donnees_binaires(app):
    with app.app_context():
        u = User(username="photo", full_name="Photo", role="user", status="active",
                 must_change_password=False)
        u.set_password("MotDePasse2026!")
        u.avatar_data = b"\x89PNG\r\n\x1a\n" + b"x" * 32      # octets non UTF-8
        db.session.add(u)
        db.session.commit()

        octets, _ = exporter()
        enveloppe = json.loads(gzip.decompress(octets))
        ligne = next(x for x in enveloppe["tables"]["users"] if x["username"] == "photo")
        assert isinstance(ligne["avatar_data"], dict) and "__b64__" in ligne["avatar_data"]

        # Et l'aller-retour redonne exactement les mêmes octets.
        from app.backup import _decoder
        assert _decoder(ligne["avatar_data"]) == u.avatar_data


def test_03_aucun_mot_de_passe_en_clair(app):
    _remplir(app)
    with app.app_context():
        octets, _ = exporter()
        brut = gzip.decompress(octets).decode("utf-8")
        assert "MotDePasse2026!" not in brut, "aucun mot de passe en clair ne doit sortir"
        assert "$argon2id$" in brut, "seules les empreintes sont exportées"


class _HorlogeFigee(datetime):
    """Horloge figée : deux exports ne doivent pas dépendre de la seconde."""

    @classmethod
    def now(cls, tz=None):  # noqa: D102
        return datetime(2026, 1, 1, 12, 0, 0, tzinfo=tz)

    @classmethod
    def utcnow(cls):  # noqa: D102
        return datetime(2026, 1, 1, 12, 0, 0)


def test_04_export_reproductible(app, monkeypatch):
    """Deux exports du même contenu donnent exactement le même fichier.

    `cree_le` est horodaté à la seconde : sans horloge figée, le test échoue
    une fois sur cent quand les deux exports tombent de part et d'autre d'une
    seconde (défaut de test, pas de l'export).
    """
    from app import backup as module_backup

    monkeypatch.setattr(module_backup, "datetime", _HorlogeFigee)
    _remplir(app)
    with app.app_context():
        a, _ = exporter()
        b, _ = exporter()
        assert a == b


def test_05_nom_de_fichier_explicite():
    nom = nom_de_fichier()
    assert re.match(r"^ticmaster-sauvegarde-\d{8}-\d{4}-b\d+\.json\.gz$", nom), nom


# --------------------------------------------------------------------------- #
# 2. Restauration
# --------------------------------------------------------------------------- #
def test_06_restauration_a_l_identique(app):
    ids = _remplir(app)
    with app.app_context():
        octets, rapport = exporter()
        avant = statistiques()

        # On casse volontairement les données…
        PostComment.query.delete()
        Post.query.delete()
        User.query.delete()
        db.session.commit()
        assert statistiques()["users"] == 0

        # …puis on restaure un fichier réel.
        with tempfile.NamedTemporaryFile(suffix=".json.gz", delete=False) as tmp:
            tmp.write(octets)
            chemin = tmp.name
        try:
            bilan = restaurer(chemin, forcer=True)
        finally:
            os.unlink(chemin)

    with app.app_context():
        apres = statistiques()
        assert apres["users"] == avant["users"]
        assert apres["posts"] == avant["posts"]
        assert apres["post_comments"] == avant["post_comments"]
        assert bilan["users"] >= 1
        # Les identifiants sont conservés : les liens restent valides.
        assert db.session.get(User, ids["user"]) is not None
        assert db.session.get(PostComment, 1).post_id == ids["post"]


def test_07_restauration_refusee_sans_force(app):
    _remplir(app)
    with app.app_context():
        octets, _ = exporter()
        with tempfile.NamedTemporaryFile(suffix=".json.gz", delete=False) as tmp:
            tmp.write(octets)
            chemin = tmp.name
        try:
            with pytest.raises(RuntimeError) as erreur:
                restaurer(chemin)                      # base déjà remplie
            assert "déjà des données" in str(erreur.value)
        finally:
            os.unlink(chemin)


def test_08_restauration_rejette_un_fichier_etranger(app):
    with app.app_context():
        with tempfile.NamedTemporaryFile(suffix=".json.gz", delete=False) as tmp:
            tmp.write(gzip.compress(b'{"autre": true}'))
            chemin = tmp.name
        try:
            with pytest.raises(ValueError):
                lire(chemin)
        finally:
            os.unlink(chemin)


def test_09_cycle_users_subjects_survit(app):
    """`users.professor_subject_id` → `subjects.created_by_id` : cycle réel."""
    with app.app_context():
        from app.models import Subject

        sujet = Subject.query.first()
        if sujet is None:
            sujet = Subject(name="TIC", slug="tic")
            db.session.add(sujet)
            db.session.commit()
        prof = User(username="prof", full_name="Prof", role="admin", status="active",
                    must_change_password=False, professor_subject_id=sujet.id)
        prof.set_password("MotDePasse2026!")
        db.session.add(prof)
        db.session.commit()

        octets, _ = exporter()
        with tempfile.NamedTemporaryFile(suffix=".json.gz", delete=False) as tmp:
            tmp.write(octets)
            chemin = tmp.name
        try:
            restaurer(chemin, forcer=True)
        finally:
            os.unlink(chemin)

        relu = User.query.filter_by(username="prof").first()
        assert relu is not None
        assert relu.professor_subject_id == sujet.id, "la colonne cyclique doit être rétablie"


# --------------------------------------------------------------------------- #
# 3. Purge des journaux
# --------------------------------------------------------------------------- #
def test_10_purge_ne_touche_que_les_journaux_anciens(app):
    from datetime import timedelta

    from app.models import utcnow

    _remplir(app)
    with app.app_context():
        vieux = utcnow() - timedelta(days=200)
        recent = utcnow() - timedelta(days=2)
        for quand in (vieux, vieux, recent):
            db.session.add(AuditLog(action="test", created_at=quand))
        db.session.commit()
        avant_contenus = (User.query.count(), Post.query.count(), PostComment.query.count())

        bilan = purger_journaux(90)

        assert bilan["audit_supprimes"] == 2
        assert AuditLog.query.count() == 1
        assert (User.query.count(), Post.query.count(), PostComment.query.count()) == avant_contenus


def test_11_purge_garde_un_minimum_d_une_semaine(app):
    with app.app_context():
        bilan = purger_journaux(1)                # demande absurde
        assert bilan["jours"] == 7, "garde-fou : jamais moins de 7 jours"


def test_12_simulation_ne_supprime_rien(app):
    from datetime import timedelta

    from app.models import utcnow

    with app.app_context():
        db.session.add(AuditLog(action="test", created_at=utcnow() - timedelta(days=400)))
        db.session.commit()
        avant = AuditLog.query.count()

        bilan = simuler_purge(90)

        assert bilan["audit_a_purger"] == 1
        assert AuditLog.query.count() == avant, "la simulation ne supprime rien"


def test_13_purge_epargne_les_sessions_actives(app):
    from datetime import timedelta

    from app.models import utcnow

    with app.app_context():
        u = User(username="sess", full_name="S", role="user", status="active",
                 must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
        vieux = utcnow() - timedelta(days=200)
        db.session.add(AuthSession(user_id=u.id, token_hash="a" * 64, created_at=vieux,
                                   last_seen_at=vieux, expires_at=utcnow(),
                                   revoked_at=vieux))
        db.session.add(AuthSession(user_id=u.id, token_hash="b" * 64, created_at=vieux,
                                   last_seen_at=vieux, expires_at=utcnow() + timedelta(days=30)))
        db.session.commit()

        purger_journaux(90)

        restantes = AuthSession.query.all()
        assert len(restantes) == 1, "une session encore valable n'est jamais supprimée"
        assert restantes[0].revoked_at is None


# --------------------------------------------------------------------------- #
# 4. Accès aux routes
# --------------------------------------------------------------------------- #
def _session(app, nom, role):
    with app.app_context():
        u = User(username=nom, full_name=nom, role=role, status="active",
                 must_change_password=False)
        u.set_password("MotDePasse2026!")
        db.session.add(u)
        db.session.commit()
    client = app.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as s:
        jeton = s.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": nom,
                                         "password": "MotDePasse2026!"})
    return client


def test_14_export_complet_reserve_au_fondateur(app):
    _remplir(app)
    eleve = _session(app, "koto", "user")
    assert eleve.get("/admin/sauvegardes/complete.json.gz").status_code in (302, 403)

    prof = _session(app, "prof1", "admin")
    assert prof.get("/admin/sauvegardes/complete.json.gz").status_code in (302, 403)

    chef = _session(app, "chef", "super_admin")
    reponse = chef.get("/admin/sauvegardes/complete.json.gz")
    assert reponse.status_code == 200
    assert reponse.mimetype == "application/gzip"
    assert "attachment" in reponse.headers["Content-Disposition"]
    assert "ticmaster-sauvegarde-" in reponse.headers["Content-Disposition"]
    assert int(reponse.headers["X-Backup-Lines"]) > 0
    # Le fichier téléchargé est une vraie sauvegarde restaurable.
    enveloppe = json.loads(gzip.decompress(reponse.data))
    assert enveloppe["format"] == FORMAT_VERSION
    assert "users" in enveloppe["tables"]


def test_15_page_sauvegardes_affiche_le_volume(app):
    _remplir(app)
    chef = _session(app, "chef2", "super_admin")
    page = chef.get("/admin/sauvegardes")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    assert "Sauvegarde complète" in html
    assert "sauvegardes/complete.json.gz" in html
    assert "Purge des journaux" in html


def test_16_purge_http_exige_le_jeton_csrf(app):
    _remplir(app)
    chef = _session(app, "chef3", "super_admin")
    reponse = chef.post("/admin/sauvegardes/purger", data={"jours": "90"})
    assert reponse.status_code in (400, 403), "sans jeton CSRF, la purge est refusée"


def test_17_purge_http_fonctionne_avec_jeton(app):
    from datetime import timedelta

    from app.models import utcnow

    _remplir(app)
    with app.app_context():
        db.session.add(AuditLog(action="vieux", created_at=utcnow() - timedelta(days=400)))
        db.session.commit()

    chef = _session(app, "chef4", "super_admin")
    with chef.session_transaction() as s:
        jeton = s.get("csrf_token")
    reponse = chef.post("/admin/sauvegardes/purger", data={"jours": "90", "csrf_token": jeton})
    assert reponse.status_code in (200, 302)
    with app.app_context():
        assert AuditLog.query.filter_by(action="vieux").count() == 0
        assert User.query.count() >= 1, "les comptes sont intacts"
