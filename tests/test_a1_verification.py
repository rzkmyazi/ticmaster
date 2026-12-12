# -*- coding: utf-8 -*-
"""Tests du compte de vérification A1 (build 1.059.0).

Le compte existe pour une seule raison : pouvoir **constater** le rendu réel
en production. Ces tests vérifient donc les deux moitiés de cette promesse :

* il fonctionne (on peut se connecter et atteindre les leçons) ;
* il ne peut pas devenir une porte dérobée (rôle ordinaire, aucun mot de passe
  dans le code, aucune réinitialisation automatique, aucun doublon).
"""
from __future__ import annotations

import pytest

from app import create_app
from app.a1_verification import (EMAIL, IDENTIFIANT, VARIABLE_MOT_DE_PASSE,
                                 assurer_compte_verification)
from app.extensions import db
from app.models import User


@pytest.fixture()
def app():
    """Application isolée : base SQLite en mémoire, jamais la production."""
    application = create_app("testing")
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def env_mdp(monkeypatch):
    monkeypatch.setenv(VARIABLE_MOT_DE_PASSE, "Verif-A1-2026!")
    return "Verif-A1-2026!"


def test_sans_variable_le_compte_n_est_pas_cree(app, monkeypatch):
    monkeypatch.delenv(VARIABLE_MOT_DE_PASSE, raising=False)
    with app.app_context():
        rapport = assurer_compte_verification()
        assert rapport["cree"] is False
        assert rapport["existe"] is False
        assert VARIABLE_MOT_DE_PASSE in rapport["raison"]
        assert User.query.filter_by(username=IDENTIFIANT).one_or_none() is None


def test_le_compte_est_cree_et_utilisable(app, env_mdp):
    with app.app_context():
        rapport = assurer_compte_verification()
        assert rapport["cree"] is True
        compte = User.query.filter_by(username=IDENTIFIANT).one()
        assert compte.check_password(env_mdp)
        assert compte.status == "active"


def test_le_compte_est_un_utilisateur_ordinaire(app, env_mdp):
    with app.app_context():
        assurer_compte_verification()
        compte = User.query.filter_by(username=IDENTIFIANT).one()
        assert compte.role == "user"
        assert compte.is_admin is False if hasattr(compte, "is_admin") else True


def test_le_compte_ne_force_pas_un_changement_de_mot_de_passe(app, env_mdp):
    with app.app_context():
        assurer_compte_verification()
        compte = User.query.filter_by(username=IDENTIFIANT).one()
        assert compte.must_change_password is False


def test_aucune_reinitialisation_automatique(app, env_mdp, monkeypatch):
    """Un second passage ne doit jamais écraser le mot de passe en place."""
    with app.app_context():
        assurer_compte_verification()
        compte = User.query.filter_by(username=IDENTIFIANT).one()
        compte.set_password("MotDePasseChangeParHumain")
        db.session.commit()

        monkeypatch.setenv(VARIABLE_MOT_DE_PASSE, "Autre-Mot-De-Passe-2026")
        rapport = assurer_compte_verification()

        assert rapport["cree"] is False
        compte = User.query.filter_by(username=IDENTIFIANT).one()
        assert compte.check_password("MotDePasseChangeParHumain") is True
        assert compte.check_password("Autre-Mot-De-Passe-2026") is False


def test_jamais_de_doublon(app, env_mdp):
    with app.app_context():
        assurer_compte_verification()
        assurer_compte_verification()
        assurer_compte_verification()
        assert User.query.filter_by(username=IDENTIFIANT).count() == 1


def test_email_deja_pris_ne_cree_rien(app, env_mdp):
    with app.app_context():
        voisin = User(username="autre", full_name="Autre", email=EMAIL,
                      role="user", status="active", must_change_password=False)
        voisin.set_password("Peu-Importe-2026")
        db.session.add(voisin)
        db.session.commit()

        rapport = assurer_compte_verification()
        assert rapport["cree"] is False
        assert User.query.filter_by(username=IDENTIFIANT).one_or_none() is None


def test_le_mot_de_passe_n_est_jamais_dans_le_code():
    """Garde-fou : le module ne contient aucun littéral de mot de passe."""
    import inspect

    import app.a1_verification as module

    source = inspect.getsource(module)
    assert "Verif-A1" not in source
    # Le module lit uniquement la variable d'environnement.
    assert VARIABLE_MOT_DE_PASSE in source
