# -*- coding: utf-8 -*-
"""Build 1.063.0 — l'onglet « Cours A2.1 » dans la navigation de l'espace allemand.

L'onglet rejoint la barre `de-onglets` **après** « Programme B1 » (aucun
onglet existant n'est déplacé), pointe vers la route réelle `a2.accueil`
(`/allemagne/a2/`), et n'existe que pour les comptes autorisés : niveau A2
ou administrateur. Sur les pages du parcours, il prend la main — un seul
`aria-current` dans la barre — sans toucher aux valeurs `onglet` des routes
A2 (ni `data-de-page`, ni les espaces de `a2/_base.html`).

Lancement : pytest -q tests/test_v1063_onglet_a2.py
"""
from __future__ import annotations

import re
import tempfile
from datetime import timedelta
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import (AuthSession, ROLE_ADMIN, ROLE_DEUTSCH, STATUS_ACTIVE,
                        User, utcnow)
from app.security.core import _hash_token

RACINE = Path(__file__).resolve().parents[1]
GABARITS = RACINE / "app" / "templates" / "allemagne"

#: L'ancre de l'onglet dans la barre (l'ancre « a2-entree » de la carte
#: `cours.html` n'a pas cette classe : la regex distingue les deux).
_ONGLET_A2 = re.compile(r'<a class="de-onglet[^"]*" href="/allemagne/a2/".*?</a>',
                        re.S)


@pytest.fixture()
def espace():
    """Quatre comptes, base vide : les pages de l'espace rendent sans contenu."""
    dossier = tempfile.mkdtemp(prefix="tm1063_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        import app.a2_models  # noqa: F401  — tables A2 présentes dès create_all
        db.drop_all()
        db.create_all()
        jetons = {}
        for nom, niveau, role in (("a1", "A1", ROLE_DEUTSCH),
                                  ("a2", "A2", ROLE_DEUTSCH),
                                  ("b1", "B1", ROLE_DEUTSCH),
                                  ("admin", "", ROLE_ADMIN)):
            compte = User(username=nom, full_name=nom, email=f"{nom}@t.local",
                          role=role, deutsch_level=niveau or None,
                          status=STATUS_ACTIVE, must_change_password=False)
            compte.set_password("x")
            db.session.add(compte)
            db.session.flush()
            jeton = f"tok-{nom}"
            db.session.add(AuthSession(user_id=compte.id,
                                       token_hash=_hash_token(jeton),
                                       expires_at=utcnow() + timedelta(hours=1)))
            jetons[nom] = jeton
        db.session.commit()
        application.config["_jetons"] = jetons
        yield application
        db.session.remove()
        db.drop_all()


def _client(application, nom):
    client = application.test_client()
    client.set_cookie("tic_auth", application.config["_jetons"][nom],
                      domain="localhost")
    return client


def _onglet_a2(html):
    """L'ancre « Cours A2.1 » de la barre, ou `None` si le compte ne la voit pas."""
    trouve = _ONGLET_A2.search(html)
    return trouve.group(0) if trouve else None


# ---------------------------------------------------------------------------
# 1. Le gabarit : treize entrées, la nouvelle en dernier, sous garde
# ---------------------------------------------------------------------------
def test_l_entree_cours_a2_1_est_dans_le_gabarit():
    src = (GABARITS / "_onglets.html").read_text(encoding="utf-8")
    # Les douze entrées d'avant + « Cours A2.1 » = treize entrées réelles.
    assert len(re.findall(r'class="de-onglet\{\{', src)) == 13
    assert "Cours A2.1" in src and "📗" in src
    # Après « Programme B1 » : aucun onglet existant n'est déplacé.
    assert src.index("b1.accueil") < src.index("a2.accueil")
    # La nouvelle entrée est sous la garde d'accès (if avant l'ancre,
    # endif après) : les comptes non autorisés ne voient même pas le lien.
    assert src.count("{% if acces_a2 %}") == 1
    assert (src.index("{% if acces_a2 %}") < src.index("a2.accueil")
            < src.rindex("{% endif %}"))
    # L'activation se fait sur les endpoints du parcours A2.1.
    assert "request.endpoint.startswith('a2.')" in src
    assert "onglet == 'a2'" in src


# ---------------------------------------------------------------------------
# 2. Visibilité : les comptes autorisés seulement
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant,visible", [("a2", True), ("admin", True),
                                                 ("a1", False), ("b1", False)])
def test_l_onglet_ne_s_affiche_que_pour_les_comptes_autorises(espace,
                                                              identifiant,
                                                              visible):
    """Niveau A2 ou administrateur voient le lien ; A1 et B1, jamais."""
    html = _client(espace, identifiant).get("/allemagne/deutsch") \
        .get_data(as_text=True)
    assert (_onglet_a2(html) is not None) == visible, identifiant


# ---------------------------------------------------------------------------
# 3. Activation : un seul onglet actif sur les pages du parcours
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("chemin", ["/allemagne/a2/", "/allemagne/a2/exercices"])
def test_l_onglet_est_le_seul_actif_sur_les_pages_du_parcours(espace, chemin):
    """Sur une page A2.1, « Cours A2.1 » prend la main à lui seul.

    Les routes A2 passent encore `cours` / `exercices` : le `set` local du
    gabarit éteint les onglets historiques — un seul `aria-current`.
    """
    reponse = _client(espace, "a2").get(chemin)
    assert reponse.status_code == 200, reponse.status_code
    html = reponse.get_data(as_text=True)
    ancre = _onglet_a2(html)
    assert ancre is not None, "l'onglet doit s'afficher sur les pages de son parcours"
    assert "is-active" in ancre and 'aria-current="page"' in ancre
    # Aucun autre onglet de la barre ne reste allumé.
    assert html.count('class="de-onglet is-active"') == 1


def test_l_onglet_reste_inactif_hors_du_parcours_a2(espace):
    """Vu depuis « Mes cours », l'onglet est présent mais éteint :
    c'est « Mes cours » qui reste l'onglet actif."""
    reponse = _client(espace, "a2").get("/allemagne/cours")
    assert reponse.status_code == 200, reponse.status_code
    html = reponse.get_data(as_text=True)
    ancre = _onglet_a2(html)
    assert ancre is not None, "un compte A2 doit voir l'onglet depuis « Mes cours »"
    assert "is-active" not in ancre and "aria-current" not in ancre
    assert 'class="de-onglet is-active" href="/allemagne/cours"' in html


# ---------------------------------------------------------------------------
# 4. Les onglets A1 et B1 existants ne bougent pas
# ---------------------------------------------------------------------------
def test_l_onglet_mes_cours_rest_actif_pour_le_parcours_a1(espace):
    """La page A1 garde exactement son onglet d'avant — sans lien A2.1."""
    reponse = _client(espace, "a1").get("/allemagne/a1/")
    assert reponse.status_code == 200, reponse.status_code
    html = reponse.get_data(as_text=True)
    assert _onglet_a2(html) is None, "un compte A1 ne doit pas voir l'onglet"
    assert 'class="de-onglet is-active" href="/allemagne/cours"' in html


def test_le_programme_b1_rest_l_onglet_actif_de_ses_pages(espace):
    """La page B1 garde son « Programme B1 » — sans lien A2.1."""
    reponse = _client(espace, "b1").get("/allemagne/b1/")
    assert reponse.status_code == 200, reponse.status_code
    html = reponse.get_data(as_text=True)
    assert _onglet_a2(html) is None, "un compte B1 ne doit pas voir l'onglet"
    assert 'class="de-onglet is-active" href="/allemagne/b1/"' in html
