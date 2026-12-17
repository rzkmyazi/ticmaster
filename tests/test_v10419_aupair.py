# -*- coding: utf-8 -*-
"""Build 1.041.9 — l'onglet « Parcours Au Pair » ne plante plus.

**Le défaut signalé par le fondateur** : erreur 500 sur l'onglet Parcours Au Pair.

Après reproduction, la cause exacte :

```python
niveau = next(n for n in etat["niveaux"] if n["meta"]["cle"] == "AUP")
```

`next()` sans valeur par défaut lève `StopIteration` quand aucun bloc « AUP »
n'existe. Et `_etat()` en retire justement un : il ne garde que les niveaux
ouverts au compte. Or le parcours Au Pair n'est pas un **niveau scolaire**
(`NIVEAUX_DEUTSCH` = A1, A2, B1, B2) : `acces_de()` ne l'accorde jamais
explicitement. Un étudiant Deutsch ne l'avait donc jamais dans sa liste →
**500 pour A1, A2, B1 et B2**.

Pourquoi les tests de 1.040.0 ne l'avaient pas vu : ils naviguaient avec des
comptes `user` et `admin`, pour lesquels `acces.complet` est vrai et où le bloc
AUP existe toujours. Et mon contrôle visuel de 1.041.8 utilisait `alice`, une
élève normale. Personne n'avait ouvert la page avec le rôle qui la casse.

Ces tests couvrent désormais **chaque niveau du rôle Deutsch**, et balaient
toutes les pages de l'espace allemand pour tous les rôles : la classe de bug
« une page casse pour un rôle et pas pour un autre » ne doit plus passer.

Lancement : pytest -q tests/test_v10419_aupair.py
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app.extensions import db
from app.models import (ROLE_ADMIN, ROLE_DEUTSCH, ROLE_SUPER_ADMIN, ROLE_USER,
                        STATUS_ACTIVE, User)

MOT_DE_PASSE = "MotDePasse2026!"

#: Toutes les pages de l'espace « Aller en Allemagne ».
PAGES_ALLEMAGNE = [
    "/allemagne/",
    "/allemagne/deutsch",          # alias historique du tableau de bord
    "/allemagne/cours",
    "/allemagne/phrases",
    "/allemagne/vocabulaire",
    "/allemagne/ecoute",
    "/allemagne/exercices",
    "/allemagne/evaluations",
    "/allemagne/progression",
    "/allemagne/aupair",
    "/allemagne/demarches",
    "/allemagne/assistante",
    "/allemagne/parametres",
    "/allemagne/espace",
    "/allemagne/api/calendrier",   # JSON : doit répondre sans planter aussi
    "/allemagne/api/assistante/sans-reponse",   # admin seulement, mais pas de 500
    # Build 1.043.0 — PROGRAMME B1 : ses pages entrent dans le balayage, elles
    # sont donc vérifiées pour les sept rôles comme les autres.
    "/allemagne/b1/",
    "/allemagne/b1/lecons",
    "/allemagne/b1/exercices",
    "/allemagne/b1/competences",
    "/allemagne/b1/progression",
    # Build 1.044.0 — EXAMENS BLANCS Goethe B1 et telc B1.
    "/allemagne/b1/examens",
    "/allemagne/b1/examen/goethe-b1",
    "/allemagne/b1/examen/telc-b1",
    "/allemagne/b1/examens/historique",
    # Build 1.056.0 — PARCOURS A1 : ses pages entrent dans le balayage, elles
    # sont donc vérifiées pour les sept rôles comme les autres.
    "/allemagne/a1/",
    "/allemagne/a1/lecons",
    "/allemagne/a1/exercices",
    "/allemagne/a1/progression",
    "/allemagne/a1/favoris",
    # Build 1.062.0 — PARCOURS A2.1 : ses pages entrent dans le balayage, elles
    # sont donc vérifiées pour les sept rôles comme les autres. Un compte qui
    # n'a pas le niveau A2 reçoit un 403 lisible (jamais un 500) ; les pages à
    # clé (`/lecon/<cle>`, `/exercice/<cle>`…) restent hors liste, comme pour
    # le B1 et le A1, et sont couvertes par `tests/test_a2_1062.py`.
    "/allemagne/a2/",
    "/allemagne/a2/lecons",
    "/allemagne/a2/exercices",
    "/allemagne/a2/evaluations",
    "/allemagne/a2/progression",
    "/allemagne/a2/favoris",
    "/allemagne/a2/revisions",
    "/allemagne/a2/phonetique",
]


@pytest.fixture()
def a_app():
    dossier = tempfile.mkdtemp(prefix="tm10419_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    application.config["PROPAGATE_EXCEPTIONS"] = False   # on veut voir le 500, pas l'exception
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role, niveau in (
            ("root", "Root Fondateur", ROLE_SUPER_ADMIN, None),
            ("prof", "M. Rakoto", ROLE_ADMIN, None),
            ("alice", "Alice Andria", ROLE_USER, None),
            ("deA1", "Nina A1", ROLE_DEUTSCH, "A1"),
            ("deA2", "Tom A2", ROLE_DEUTSCH, "A2"),
            ("deB1", "Lena B1", ROLE_DEUTSCH, "B1"),
            ("deB2", "Klaus B2", ROLE_DEUTSCH, "B2"),
        ):
            compte = User(username=identifiant, full_name=nom, email=f"{identifiant}@t.local",
                          role=role, deutsch_level=niveau, status=STATUS_ACTIVE,
                          must_change_password=False, study_level="6eme")
            compte.set_password(MOT_DE_PASSE)
            db.session.add(compte)
        db.session.commit()
        from app.security.core import limiter
        limiter._events.clear()
    yield application


def _client(a_app, identifiant):
    client = a_app.test_client()
    client.get("/auth/connexion")
    with client.session_transaction() as sess:
        jeton = sess.get("csrf_token")
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": MOT_DE_PASSE})
    return client


# ---------------------------------------------------------------------------
# 1. Le défaut signalé : chaque niveau Deutsch ouvre l'onglet Au Pair
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant", ["deA1", "deA2", "deB1", "deB2"])
def test_le_parcours_aupair_ne_plante_pas(a_app, identifiant):
    reponse = _client(a_app, identifiant).get("/allemagne/aupair")
    assert reponse.status_code == 200, (
        f"{identifiant} reçoit {reponse.status_code} sur /allemagne/aupair "
        "(c'était l'erreur 500 signalée)")


@pytest.mark.parametrize("identifiant", ["deA1", "deA2", "deB1", "deB2"])
def test_le_parcours_montre_les_neuf_modules(a_app, identifiant):
    """Le contenu réel s'affiche, même quand le parcours est verrouillé."""
    html = _client(a_app, identifiant).get("/allemagne/aupair").get_data(as_text=True)
    assert "Deutsch für" in html or "Au-pair" in html
    assert "9 modules" in html or "/9" in html
    # les noms des 9 modules viennent de cours.lecons_du_niveau("AUP")
    assert html.count("de-lecon") >= 9 or "module" in html.lower()


def test_le_parcours_reste_verrouille_pour_un_debutant(a_app):
    """A1 sans progression : la page s'ouvre, mais le parcours est fermé."""
    html = _client(a_app, "deA1").get("/allemagne/aupair").get_data(as_text=True)
    assert "s'ouvre bientôt" in html or "🔒" in html


def test_un_eleve_normal_garde_la_page(a_app):
    """Un élève du site garde exactement le comportement d'avant : page servie.

    Attention : « compte complet » ne veut pas dire « parcours déverrouillé ».
    Le parcours Au Pair s'ouvre à la moitié du niveau A1 ; une élève qui n'a
    rien commencé le voit donc **verrouillé**, et c'est normal. Ce test vérifie
    qu'elle voit la page et les 9 modules, pas qu'elle peut les ouvrir.
    """
    html = _client(a_app, "alice").get("/allemagne/aupair").get_data(as_text=True)
    assert "Deutsch für" in html
    assert "9 modules" in html
    assert "Au Pair" in html


def test_le_parcours_fabrique_n_utilise_aucune_donnee_inventee(a_app):
    """Le bloc de secours vient de `cours.lecons_du_niveau`, pas d'une liste écrite à la main."""
    from app import deutsch
    vraies = {lecon["cle"] for lecon in deutsch.lecons_du_niveau("AUP")}
    with a_app.app_context():
        from app.blueprints.allemagne import _niveau_aupair
        from app.models import User
        bloc = _niveau_aupair({"niveaux": []}, User.query.filter_by(username="deA1").first())
    assert {x["lecon"]["cle"] for x in bloc["lecons"]} == vraies
    assert bloc["total"] == len(vraies) == 9
    assert bloc["ouvert"] is False
    assert all(x["disponible"] is False for x in bloc["lecons"])


def test_le_bloc_de_secours_est_identique_au_bloc_reel(a_app):
    """Si le bloc AUP existe déjà, on le renvoie tel quel (pas de doublon)."""
    with a_app.app_context():
        from app.blueprints.allemagne import _etat, _niveau_aupair
        from app.models import User
        alice = User.query.filter_by(username="alice").first()
        etat = _etat(alice.id)
        reel = next(n for n in etat["niveaux"] if n["meta"]["cle"] == "AUP")
        assert _niveau_aupair(etat, alice) is reel


# ---------------------------------------------------------------------------
# 2. La classe de bug : chaque rôle ouvre chaque page
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant", ["root", "prof", "alice", "deA1", "deA2", "deB1", "deB2"])
@pytest.mark.parametrize("url", PAGES_ALLEMAGNE)
def test_aucune_page_de_l_espace_allemand_ne_plante(a_app, identifiant, url):
    """Aucun 500, quel que soit le rôle. Une redirection (302/303) est acceptable."""
    code = _client(a_app, identifiant).get(url).status_code
    assert code < 500, f"{url} → {code} pour {identifiant}"


def test_le_balayage_couvre_bien_toutes_les_routes_allemagne(a_app):
    """Si une page est ajoutée à l'espace, ce test le rappelle."""
    with a_app.app_context():
        routes = {
            str(regle) for regle in a_app.url_map.iter_rules()
            if str(regle).startswith("/allemagne/") and "<" not in str(regle)
            and "GET" in regle.methods and not str(regle).endswith((".ics", ".xml",
                                                                    ".webmanifest"))
        }
    non_couvertes = routes - set(PAGES_ALLEMAGNE)
    assert not non_couvertes, f"pages non testées dans l'espace allemand : {sorted(non_couvertes)}"


# ---------------------------------------------------------------------------
# 3. L'onglet lui-même : il est bien dans la barre, et il mène au parcours
# ---------------------------------------------------------------------------
def test_l_onglet_aupair_est_present_dans_la_barre(a_app):
    html = _client(a_app, "deA1").get("/allemagne/").get_data(as_text=True)
    assert 'href="/allemagne/aupair"' in html
    assert "Parcours Au Pair" in html


def test_cliquer_l_onglet_ne_casse_rien_depuis_chaque_page(a_app):
    """On part de chaque page, on suit le lien de l'onglet, et on vérifie."""
    client = _client(a_app, "deB2")
    for depart in PAGES_ALLEMAGNE:
        html = client.get(depart).get_data(as_text=True)
        liens = re.findall(r'href="(/allemagne/aupair)"', html)
        if liens:
            assert client.get(liens[0]).status_code == 200, depart
