# -*- coding: utf-8 -*-
"""Build 1.064.0 — chaque élève ne voit que les cours de son niveau.

Règle du fondateur : un élève A1 ne voit ni A2.1, ni A2, ni B1 ; un élève A2
ne voit que A2.1 et A2 (ni B1, ni A1) ; un élève B1 ne voit ni A1, ni A2, ni
A2.1 ; un élève B2 ne voit que B2. Les **entrées** seulement sont masquées —
carte « Parcours A1 » et onglet « Programme B1 » ; les pages restent ouvertes
à l'URL. L'Au Pair reste visible pour tous, et les comptes sans niveau
(élève du site, administrateur) voient tout.

Lancement : pytest -q tests/test_v1064_niveaux_visibles.py
"""
from __future__ import annotations

import re
import tempfile
from datetime import timedelta
from pathlib import Path

import pytest

from app import create_app
from app.extensions import db
from app.models import (AuthSession, DeutschPermission, ROLE_ADMIN,
                        ROLE_DEUTSCH, ROLE_USER, STATUS_ACTIVE, User, utcnow)
from app.security.core import _hash_token

RACINE = Path(__file__).resolve().parents[1]
GABARITS = RACINE / "app" / "templates" / "allemagne"


@pytest.fixture()
def espace():
    """Six comptes, base vide : les pages de l'espace rendent sans contenu."""
    dossier = tempfile.mkdtemp(prefix="tm1064_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        import app.a2_models  # noqa: F401  — tables A2 présentes dès create_all
        db.drop_all()
        db.create_all()
        jetons, identifiants = {}, {}
        for nom, niveau, role in (("a1", "A1", ROLE_DEUTSCH),
                                  ("a2", "A2", ROLE_DEUTSCH),
                                  ("b1", "B1", ROLE_DEUTSCH),
                                  ("b2", "B2", ROLE_DEUTSCH),
                                  ("alice", "", ROLE_USER),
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
            identifiants[nom] = compte.id
        db.session.commit()
        application.config["_jetons"] = jetons
        application.config["_identifiants"] = identifiants
        yield application
        db.session.remove()
        db.drop_all()


def _page(application, nom, chemin):
    """La page rendue pour un compte (200 exigé : aucune de ces pages n'est
    censée changer de code — on ne masque que des entrées)."""
    client = application.test_client()
    client.set_cookie("tic_auth", application.config["_jetons"][nom],
                      domain="localhost")
    reponse = client.get(chemin)
    assert reponse.status_code == 200, (nom, chemin, reponse.status_code)
    return reponse.get_data(as_text=True)


def _onglet(html, href):
    """L'ancre de la barre menant à `href`, ou `None` si elle n'y est pas."""
    trouve = re.search(r'<a class="de-onglet[^"]*" href="'
                       + re.escape(href) + r'".*?</a>', html, re.S)
    return trouve.group(0) if trouve else None


# ---------------------------------------------------------------------------
# 1. La matrice complète : un élève ne voit que les cours de son niveau
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("niveau,attendu", [
    # (carte A1, carte A2.1, onglet B1, onglet A2.1, blocs de Mes cours)
    ("a1", {"carte_a1": True, "carte_a21": False,
            "b1": False, "a21": False, "sections": ["A1"]}),
    ("a2", {"carte_a1": False, "carte_a21": True,
            "b1": False, "a21": True, "sections": ["A2"]}),
    ("b1", {"carte_a1": False, "carte_a21": False,
            "b1": True, "a21": False, "sections": ["B1"]}),
    ("b2", {"carte_a1": False, "carte_a21": False,
            "b1": False, "a21": False, "sections": ["B2"]}),
])
def test_un_eleve_ne_voit_que_les_cours_de_son_niveau(espace, niveau, attendu):
    """La carte A1, l'onglet B1, l'onglet A2.1 et les blocs suivent le niveau."""
    cours = _page(espace, niveau, "/allemagne/cours")
    assert ('class="a1-entree"' in cours) is attendu["carte_a1"], \
        f"{niveau} : carte « Parcours A1 »"
    assert ("a2-entree" in cours) is attendu["carte_a21"], \
        f"{niveau} : carte « Parcours A2.1 »"
    assert re.findall(r'id="niveau-([A-Z0-9]+)"', cours) == attendu["sections"], \
        f"{niveau} : blocs de « Mes cours »"

    nav = _page(espace, niveau, "/allemagne/deutsch")
    assert (_onglet(nav, "/allemagne/b1/") is not None) is attendu["b1"], \
        f"{niveau} : onglet « Programme B1 »"
    assert (_onglet(nav, "/allemagne/a2/") is not None) is attendu["a21"], \
        f"{niveau} : onglet « Cours A2.1 »"


# ---------------------------------------------------------------------------
# 2. Les comptes sans niveau : rien ne bouge
# ---------------------------------------------------------------------------
def test_l_eleve_du_site_voit_tout_sans_le_a2_1(espace):
    """Pas de niveau enregistré : ni A1, ni B1 ne lui sont masqués — mais
    l'A2.1 reste réservé (règle du build 1.062.0 : A2 ou administrateur)."""
    cours = _page(espace, "alice", "/allemagne/cours")
    assert 'class="a1-entree"' in cours
    assert "a2-entree" not in cours
    assert re.findall(r'id="niveau-([A-Z0-9]+)"', cours) == \
        ["A1", "A2", "B1", "B2", "AUP"]
    nav = _page(espace, "alice", "/allemagne/deutsch")
    assert _onglet(nav, "/allemagne/b1/") is not None
    assert _onglet(nav, "/allemagne/a2/") is None


def test_l_admin_voit_tout_y_compris_le_a2_1(espace):
    cours = _page(espace, "admin", "/allemagne/cours")
    assert 'class="a1-entree"' in cours
    assert "a2-entree" in cours
    assert re.findall(r'id="niveau-([A-Z0-9]+)"', cours) == \
        ["A1", "A2", "B1", "B2", "AUP"]
    nav = _page(espace, "admin", "/allemagne/deutsch")
    assert _onglet(nav, "/allemagne/b1/") is not None
    assert _onglet(nav, "/allemagne/a2/") is not None


# ---------------------------------------------------------------------------
# 3. L'Au Pair n'est pas un niveau : il reste visible pour tous
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("niveau", ["a1", "a2", "b1", "b2"])
def test_le_parcours_au_pair_reste_visible_pour_tous(espace, niveau):
    nav = _page(espace, niveau, "/allemagne/deutsch")
    assert _onglet(nav, "/allemagne/aupair") is not None, niveau
    assert _page(espace, niveau, "/allemagne/aupair")  # page ouverte (200)


# ---------------------------------------------------------------------------
# 4. Une exception de la Super Admin rouvre l'entrée
# ---------------------------------------------------------------------------
def test_une_autorisation_niveau_rouvre_l_entree_b1(espace):
    """Un élève A1 à qui l'on accorde « niveau B1 » revoit l'onglet B1 et le
    bloc B1 : la visibilité suit `acces_de` (niveau + autorisations), jamais
    le seul `deutsch_level`."""
    with espace.app_context():
        db.session.add(DeutschPermission(user_id=espace.config["_identifiants"]["a1"],
                                         kind="niveau", target="B1"))
        db.session.commit()
    nav = _page(espace, "a1", "/allemagne/deutsch")
    assert _onglet(nav, "/allemagne/b1/") is not None, \
        "l'autorisation « niveau B1 » doit rouvrir l'onglet"
    cours = _page(espace, "a1", "/allemagne/cours")
    assert re.findall(r'id="niveau-([A-Z0-9]+)"', cours) == ["A1", "B1"]


# ---------------------------------------------------------------------------
# 5. Les deux garde-fous sont bien dans les gabarits
# ---------------------------------------------------------------------------
def test_les_entrees_sont_sous_garde_dans_les_gabarits():
    cours = (GABARITS / "cours.html").read_text(encoding="utf-8")
    carte = cours.index('class="a1-entree"')
    assert cours.rindex("{% if 'A1' in niveaux_visibles %}") < carte \
        < cours.index("{% endif %}", carte), "la carte A1 doit être sous garde"

    onglets = (GABARITS / "_onglets.html").read_text(encoding="utf-8")
    b1 = onglets.index("b1.accueil")
    assert onglets.rindex("{% if 'B1' in niveaux_visibles %}") < b1 \
        < onglets.index("{% endif %}", b1), "l'onglet B1 doit être sous garde"
    # L'ordre des onglets n'a pas bougé : B1 avant l'onglet A2.1.
    assert b1 < onglets.index("a2.accueil")
