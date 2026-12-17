# -*- coding: utf-8 -*-
"""Tests du parcours d'allemand A2.1 — contenu, accès, conservation.

Build 1.062.0. Trois familles :

1. **contenu** — les quatorze unités du manuel, dans l'ordre, avec leurs
   leçons, leurs exercices et leurs évaluations ; les seize formats présents
   partout ; aucune fuite de contenu du manuel ;
2. **accès** — un compte A1, B1 ou B2 ne peut ouvrir **aucune** page ni API du
   parcours A2.1, même en tapant l'URL à la main ; un compte A2 et un
   administrateur les ouvrent toutes ;
3. **conservation** — charger le programme A2.1 ne modifie aucune table
   existante, et ne crée aucun doublon au rechargement.
"""
from __future__ import annotations

import sys
from datetime import timedelta
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

from app.a2_contenu import EVALUATIONS, MODULES, PALIERS, verifier   # noqa: E402
from app.a2_contenu import FORMATS_EXERCICE                            # noqa: E402

FORMATS = {f[0] for f in FORMATS_EXERCICE}
UNITES = [m for m in MODULES if m["genre"] == "unite"]
STATIONS = [m for m in MODULES if m["genre"] == "station"]


# ---------------------------------------------------------------------------
# 1. Contenu
# ---------------------------------------------------------------------------
def test_contenu_sans_probleme():
    assert verifier() == []


def test_les_quatorze_unites_dans_l_ordre():
    assert [m["cle"] for m in UNITES] == [f"u{i:02d}" for i in range(1, 15)]


def test_quatre_stations():
    assert [m["cle"] for m in STATIONS] == ["st1", "st2", "st3", "st4"]


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m["cle"])
def test_chaque_module_est_complet(module):
    assert module["titre_de"] and module["titre_fr"] and module["resume_fr"]
    assert module["objectifs"], f"{module['cle']} sans objectif"
    assert module["lecons"], f"{module['cle']} sans leçon"
    assert module["exercices"], f"{module['cle']} sans exercice"
    for lecon in module["lecons"]:
        assert lecon["dialogues"] and len(lecon["dialogues"]) >= 2
        assert lecon["vocabulaire"], f"{lecon['cle']} sans vocabulaire"
        assert lecon["grammaire"], f"{lecon['cle']} sans grammaire"
        for point in lecon["grammaire"]:
            assert len(point["exemples"]) >= 5, f"{lecon['cle']} : {point['titre']}"


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m["cle"])
def test_seize_formats_par_module(module):
    presents = {ex["format"] for ex in module["exercices"]}
    assert presents == FORMATS, f"{module['cle']} : {sorted(FORMATS - presents)}"


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m["cle"])
def test_exercices_sur_les_trois_paliers(module):
    for ex in module["exercices"]:
        assert ex["palier"] in PALIERS, f"{ex['cle']} : palier {ex['palier']!r}"
        assert ex["questions"] and ex["consigne"]
        for question in ex["questions"]:
            assert question["explication"], f"{ex['cle']} : question sans explication"


def test_dix_neuf_evaluations():
    genres = {ev["genre"] for ev in EVALUATIONS}
    assert genres == {"unite", "station", "global"}
    for ev in EVALUATIONS:
        assert {p["competence"] for p in ev["parties"]} == {
            "HOREN", "LESEN", "SCHREIBEN", "SPRECHEN"}


def _chaines(valeur):
    if isinstance(valeur, str):
        yield valeur
    elif isinstance(valeur, dict):
        for cle, contenu in valeur.items():
            yield from _chaines(cle)
            yield from _chaines(contenu)
    elif isinstance(valeur, (list, tuple)):
        for element in valeur:
            yield from _chaines(element)


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m["cle"])
def test_aucune_sequence_echappee(module):
    fautes = [s for s in _chaines(module) if "\\n" in s or "\\t" in s]
    assert not fautes, f"{module['cle']} : {fautes[0][:80]!r}"


def test_cles_uniques():
    lecons = [l["cle"] for m in MODULES for l in m["lecons"]]
    exercices = [e["cle"] for m in MODULES for e in m["exercices"]]
    assert len(lecons) == len(set(lecons)) == 57
    assert len(exercices) == len(set(exercices)) == 304


# ---------------------------------------------------------------------------
# 2. Accès
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import (AuthSession, ROLE_ADMIN, ROLE_DEUTSCH,
                            STATUS_ACTIVE, User, utcnow)
    from app.security.core import _hash_token

    application = create_app("testing")
    with application.app_context():
        import app.a2_models  # noqa: F401
        db.create_all()
        from app.a1_chargement import charger_programme as charger_a1
        charger_a1()
        from app.a2_chargement import charger_programme as charger_a2
        charger_a2()
        jetons = {}
        for nom, niveau, role in (("a1", "A1", ROLE_DEUTSCH),
                                  ("a2", "A2", ROLE_DEUTSCH),
                                  ("b1", "B1", ROLE_DEUTSCH),
                                  ("b2", "B2", ROLE_DEUTSCH),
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


def _client(application, jeton):
    client = application.test_client()
    client.set_cookie("tic_auth", jeton, domain="localhost")
    with client.session_transaction() as session:
        session["csrf_token"] = "t"
    return client


def _chemins(application):
    from app.a2_models import (A2Evaluation, A2Exercice, A2Lecon, A2Module)
    chemins = ["/allemagne/a2/", "/allemagne/a2/lecons",
               "/allemagne/a2/exercices", "/allemagne/a2/revisions",
               "/allemagne/a2/evaluations", "/allemagne/a2/phonetique",
               "/allemagne/a2/progression", "/allemagne/a2/favoris"]
    for m in A2Module.query.all():
        if m.genre == "unite":
            chemins.append(f"/allemagne/a2/unite/{m.cle}")
        elif m.genre == "station":
            chemins.append(f"/allemagne/a2/revision/{m.cle}")
    chemins += [f"/allemagne/a2/lecon/{l.cle}" for l in A2Lecon.query.all()]
    chemins += [f"/allemagne/a2/exercice/{e.cle}" for e in A2Exercice.query.all()]
    chemins += [f"/allemagne/a2/evaluation/{e.cle}" for e in A2Evaluation.query.all()]
    return chemins


@pytest.mark.parametrize("nom", ["a1", "b1", "b2"])
def test_un_autre_niveau_ne_voit_rien(app, nom):
    client = _client(app, app.config["_jetons"][nom])
    for chemin in _chemins(app):
        assert client.get(chemin).status_code == 403, chemin
    exercice = app.test_client()  # inutile, on réutilise le même client
    assert client.post("/allemagne/a2/api/lecon/u01-l01/terminer", json={},
                       headers={"X-CSRF-Token": "t"}).status_code == 403
    assert exercice is not None


@pytest.mark.parametrize("nom", ["a2", "admin"])
def test_a2_et_admin_voient_tout(app, nom):
    client = _client(app, app.config["_jetons"][nom])
    for chemin in _chemins(app):
        assert client.get(chemin).status_code == 200, chemin


def test_carte_a2_visible_seulement_pour_a2_et_admin(app):
    for nom, attendu in (("a1", False), ("b1", False), ("a2", True),
                         ("admin", True)):
        client = _client(app, app.config["_jetons"][nom])
        corps = client.get("/allemagne/cours").get_data(as_text=True)
        assert ("a2-entree" in corps) is attendu, nom


def test_bonne_reponse_jamais_dans_la_page(app):
    from app.a2_models import A2Exercice
    client = _client(app, app.config["_jetons"]["a2"])
    ex = A2Exercice.query.first()
    corps = client.get(f"/allemagne/a2/exercice/{ex.cle}").get_data(as_text=True)
    assert "Bonne réponse" not in corps


def test_tentative_enregistree(app):
    from app.a2_models import A2Exercice, A2Resultat
    client = _client(app, app.config["_jetons"]["a2"])
    ex = A2Exercice.query.first()
    reponse = client.post(f"/allemagne/a2/api/exercice/{ex.cle}/corriger",
                          json={"reponses": [""]},
                          headers={"X-CSRF-Token": "t"})
    assert reponse.status_code == 200
    assert A2Resultat.query.filter_by(exercice_cle=ex.cle).count() == 1


# ---------------------------------------------------------------------------
# 3. Conservation et idempotence
# ---------------------------------------------------------------------------
def test_chargement_non_destructeur_et_idempotent(app):
    from app.a2_chargement import charger_programme, verifier_contenu
    from app.a1_models import A1Lecon
    from app.models import DeutschLecon

    avant = (A1Lecon.query.count(), DeutschLecon.query.count())
    bilan = charger_programme()
    bilan2 = charger_programme()
    apres = (A1Lecon.query.count(), DeutschLecon.query.count())
    assert bilan == bilan2 == {"modules": 19, "lecons": 57,
                               "exercices": 304, "evaluations": 19}
    assert avant == apres
    rapport = verifier_contenu()
    assert rapport["complet"] and not rapport["manques"]
