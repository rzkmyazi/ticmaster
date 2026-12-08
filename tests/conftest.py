# -*- coding: utf-8 -*-
"""
Fixtures partagées — TIC MASTER

Un seul nom est défini ici, et il est unique : `app_bouclier`. Les fichiers de
test existants définissent chacun leur propre fixture `app`, avec des réglages
qui leur sont propres. Un conftest qui redéfinirait `app` entrerait en conflit
avec eux et casserait des tests qui passaient — c'est arrivé pendant la mise
au point du bouclier, d'où ce fichier volontairement étroit.
"""
from __future__ import annotations

import pytest

from app import create_app
from app.extensions import db


@pytest.fixture()
def app_bouclier():
    """Application isolée pour les tests du bouclier."""
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_URL_SCHEME="http",
        SERVER_NAME=None,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()
