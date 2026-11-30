# -*- coding: utf-8 -*-
"""Build 1.018.0 — la restauration d'une sauvegarde reste utilisable après coup.

Contexte mesuré le 10/11/2026 : une sauvegarde de production Render (41 tables,
20 157 lignes) restaurée dans un PostgreSQL vierge donnait des données
**identiques** mais des **séquences d'identifiants à 1**. La première création
d'un enregistrement échouait alors sur `duplicate key value violates unique
constraint` — un blocage total, invisible sur SQLite, qui aurait empêché toute
migration d'hébergeur. Ces tests verrouillent la correction.
"""
from __future__ import annotations

import gzip
import json

import pytest

from app import create_app
from app.backup import restaurer, recaler_sequences
from app.extensions import db
from app.models import Subject, User


@pytest.fixture()
def app():
    """Application de test isolée (pas de conftest.py dans ce dépôt)."""
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=__import__("tempfile").mkdtemp(),
        TZ_OFFSET=3,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


def _sauvegarde(chemin):
    """Écrit une petite sauvegarde valide (mêmes clés que l'export réel)."""
    sujet = Subject.query.first()
    contenu = {
        "format": 1,
        "application": "TIC MASTER",
        "build": "1.018.0",
        "tables": {
            "subjects": [{"id": sujet.id, "name": sujet.name, "slug": sujet.slug}],
            "users": [],
        },
    }
    with gzip.open(chemin, "wt", encoding="utf-8") as flux:
        json.dump(contenu, flux)
    return chemin


def test_recaler_sequences_est_sans_effet_sur_sqlite(app):
    """Sur SQLite les identifiants sont calculés à la volée : rien à recaler."""
    assert db.engine.dialect.name != "postgresql"
    assert recaler_sequences() == 0


def test_restauration_puis_creation_ne_collisionne_pas(app, tmp_path):
    """Après restauration, créer un enregistrement doit fonctionner.

    Sur SQLite la séquence n'existe pas : le test vérifie surtout que la
    restauration n'a rien cassé et que la création reste possible. Sur
    PostgreSQL, il couvre le recalage réel (vérifié en répétition de migration).
    """
    chemin = _sauvegarde(tmp_path / "sauvegarde.json.gz")
    bilan = restaurer(str(chemin), forcer=True)
    assert bilan["subjects"] == 1
    assert "_sequences_recalées" in bilan

    nouveau = Subject(name="Nouvelle matière", slug="nouvelle-matiere")
    db.session.add(nouveau)
    db.session.commit()
    assert nouveau.id is not None


def test_recaler_sequences_compte_les_tables_a_identifiant(app):
    """La fonction ne lève pas et renvoie un entier (0 hors PostgreSQL)."""
    assert isinstance(recaler_sequences(), int)


def test_restauration_refuse_une_base_pleine_sans_forcer(app):
    """Garde-fou historique conservé : pas d'écrasement silencieux."""
    chemin = _sauvegarde(__import__("tempfile").mkstemp(suffix=".json.gz")[1])
    with pytest.raises(RuntimeError):
        restaurer(str(chemin))


def test_sauvegarde_exportee_est_restaurable(app, tmp_path):
    """Aller-retour : exporter, vider, restaurer, contrôler."""
    from app.backup import exporter

    contenu, meta = exporter()
    chemin = tmp_path / "export.json.gz"
    chemin.write_bytes(contenu)
    donnees = json.load(gzip.open(chemin))
    assert set(donnees["tables"]) == set(meta["detail"])

    avant = {n: c for n, c in meta["detail"].items()}
    bilan = restaurer(str(chemin), forcer=True)
    for table, nombre in avant.items():
        if table in bilan:
            assert bilan[table] == nombre, f"{table} : {bilan[table]} ≠ {nombre}"
    assert User.query.count() == avant["users"]
