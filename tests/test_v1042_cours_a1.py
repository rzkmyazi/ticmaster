# -*- coding: utf-8 -*-
"""Build 1.041.2 — LE PROGRAMME OFFICIEL A1 (A1.1 et A1.2 « Berlin »).

Demande du fondateur (17/11/2026) :

> « Ajouter plus de cours dans le cours A1 d'allemand et crée beaucoup
>   d'exercices. Voici la liste des sommaires… Je veux un très long cours sur
>   chaque sous-titre et expliquer clairement et expliquer avec des exemples et
>   avec des exercices… je veux une explication plus professionnelle. »

Ce fichier vérifie trois choses :

1. **chaque sous-titre du sommaire** a bien sa leçon — 31 leçons, a1-21 → a1-51 ;
2. **chaque leçon est un vrai cours** : plusieurs parties, tableaux, exemples
   traduits, vocabulaire prononcé, phrases utiles et beaucoup d'exercices ;
3. **rien n'a été cassé** : les 20 leçons historiques sont intactes, la
   correction reste côté serveur, et la page affiche le cours.
"""
from __future__ import annotations

import re
import tempfile

import pytest

MARQUE_COURS = 'class="de-cours-partie"'

#: Les 31 sous-titres du sommaire, tels que le fondateur les a donnés.
SOMMAIRE = {
    # A1(1) — thèmes
    "a1-21": ("se présenter", "pays", "professions"),
    "a1-22": ("alphabet", "chiffres"),
    "a1-23": ("langues", "pays"),
    "a1-24": ("personnes", "loisirs"),
    "a1-25": ("travail", "lieu de travail"),
    "a1-26": ("temps libre",),
    "a1-27": ("hôtel",),
    "a1-28": ("plan de la ville",),
    "a1-29": ("nourriture", "restaurant"),
    # A1(1) — grammaire
    "a1-30": ("pronoms personnels", "présent"),
    "a1-31": ("der, die, das",),
    "a1-32": ("verbes",),
    "a1-33": ("négation",),
    "a1-34": ("prépositions de lieu",),
    "a1-35": ("accusatif",),
    # A1(2) — thèmes
    "a1-36": ("routine",),
    "a1-37": ("stress au bureau",),
    "a1-38": ("ordinateur",),
    "a1-39": ("rendez-vous",),
    "a1-40": ("saisons",),
    "a1-41": ("voyage",),
    "a1-42": ("transports", "transport"),
    "a1-43": ("ameublement", "maison"),
    "a1-44": ("santé", "médecin"),
    "a1-45": ("excuses", "politesse"),
    # A1(2) — grammaire
    "a1-46": ("verbes",),
    "a1-47": ("prépositions de temps",),
    "a1-48": ("conjonctions",),
    "a1-49": ("groupe nominal",),
    "a1-50": ("indicateurs de lieu", "lieu"),
    "a1-51": ("adjectifs",),
}


@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1042_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role in (("alice", "Alice Andria", "user"),
                                       ("deA1", "Nina A1", "deutsch"),
                                       ("prof", "M. Rakoto", "admin")):
            compte = User(username=identifiant, full_name=nom,
                          email=f"{identifiant}@t.local", role=role,
                          status="active", must_change_password=False,
                          study_level="6eme")
            if role == "deutsch":
                compte.deutsch_level = "A1"
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        from app.security import core as _core
        try:
            _core.limiter._events.clear()
        except Exception:                      # pragma: no cover - confort
            pass
    yield application


def _connecte(app, identifiant):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton,
                                         "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _jeton(client):
    page = client.get("/allemagne/deutsch").get_data(as_text=True)
    return re.search(r'name="csrf-token" content="([^"]+)"', page).group(1)


def _terminer(client, cle, score=100):
    jeton = _jeton(client)
    return client.post(f"/allemagne/api/lecon/{cle}/terminer",
                       json={"score": score, "mots": [], "csrf_token": jeton},
                       headers={"X-CSRF-Token": jeton})


def _ouvrir_a1_21(client):
    """Les leçons sont séquentielles : on termine les vingt premières."""
    for i in range(1, 21):
        assert _terminer(client, f"a1-{i:02d}").status_code == 200, f"a1-{i:02d}"
    return client


# ---------------------------------------------------------------------------
# 1. Le sommaire est couvert, leçon par leçon
# ---------------------------------------------------------------------------
def test_le_programme_compte_trente_et_une_lecons(app):
    from app import deutsch as cours
    assert len(cours.lecons_du_niveau("A1")) == 51
    assert cours.total_lecons() == 78
    for cle in SOMMAIRE:
        assert cours.par_cle(cle) is not None, cle


@pytest.mark.parametrize("cle,mots", sorted(SOMMAIRE.items()))
def test_chaque_sous_titre_a_sa_lecon(app, cle, mots):
    from app import deutsch as cours
    lecon = cours.par_cle(cle)
    assert lecon is not None, cle
    assert lecon["niveau"] == "A1"
    texte = (lecon["titre"] + " " + lecon["objectif"] + " " + lecon["explication"]).lower()
    assert any(mot in texte for mot in mots), f"{cle} : {lecon['titre']}"


def test_l_ordre_du_parcours_reste_continu(app):
    from app import deutsch as cours
    a1 = cours.lecons_du_niveau("A1")
    assert [l["ordre"] for l in a1] == list(range(1, 52))
    assert [l["cle"] for l in a1][20:] == [f"a1-{i:02d}" for i in range(21, 52)]


# ---------------------------------------------------------------------------
# 2. Chaque leçon est un vrai cours (long, structuré, professionnel)
# ---------------------------------------------------------------------------
def test_chaque_lecon_porte_un_cours_structure(app):
    from app import deutsch as cours
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        parties = lecon["cours"]
        assert len(parties) >= 4, cle
        for partie in parties:
            assert partie["titre"].strip(), cle
            assert (partie.get("paragraphes") or partie.get("exemples")
                    or partie.get("puces") or partie.get("tableau")), cle


def test_chaque_cours_est_long(app):
    """« Un très long cours sur chaque sous-titre » : au moins 900 caractères."""
    from app import deutsch as cours
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        longueur = sum(len(p) for partie in lecon["cours"]
                       for p in partie.get("paragraphes") or [])
        assert longueur >= 900, f"{cle} : explication trop courte ({longueur})"
        assert len(lecon["explication"]) >= 120, cle


def test_chaque_lecon_a_des_exemples_traduits_et_un_tableau(app):
    from app import deutsch as cours
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        exemples = [e for partie in lecon["cours"] for e in partie.get("exemples") or []]
        assert len(exemples) >= 6, f"{cle} : pas assez d'exemples traduits"
        for exemple in exemples:
            assert len(exemple) >= 2 and exemple[0].strip() and exemple[1].strip(), cle
        tableaux = [partie["tableau"] for partie in lecon["cours"] if partie.get("tableau")]
        assert tableaux, f"{cle} : aucun tableau"
        for tableau in tableaux:
            assert len(tableau["entetes"]) >= 2
            for ligne in tableau["lignes"]:
                assert len(ligne) == len(tableau["entetes"]), cle


def test_chaque_lecon_a_du_vocabulaire_prononce(app):
    from app import deutsch as cours
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        assert len(lecon["vocabulaire"]) >= 12, f"{cle} : vocabulaire trop court"
        for mot in lecon["vocabulaire"]:
            assert len(mot) == 3, cle
            assert mot[0].strip() and mot[1].strip() and mot[2].strip(), cle


def test_chaque_lecon_a_beaucoup_d_exercices(app):
    from app import deutsch as cours
    total = 0
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        nombre = len(lecon["exercices"])
        assert nombre >= 11, f"{cle} : seulement {nombre} exercices"
        total += nombre
    assert total >= 370, f"le programme officiel ne propose que {total} exercices"


def test_les_exercices_sont_valides_et_varies(app):
    from app import deutsch as cours
    for cle in SOMMAIRE:
        lecon = cours.par_cle(cle)
        types = set()
        for exercice in lecon["exercices"]:
            types.add(exercice["type"])
            assert exercice["question"].strip(), cle
            assert exercice.get("explication", "").strip(), cle
            if exercice["type"] == "qcm":
                assert len(exercice["choix"]) >= 2, cle
                assert 0 <= exercice["bonne"] < len(exercice["choix"]), cle
            else:
                assert exercice["reponses"] and all(r.strip() for r in exercice["reponses"]), cle
        assert len(types) >= 2, f"{cle} : un seul type d'exercice"


def test_aucune_question_en_double_dans_tout_l_a1(app):
    from app import deutsch as cours
    vues = {}
    for lecon in cours.lecons_du_niveau("A1"):
        for exercice in lecon["exercices"]:
            cle = exercice["question"].strip().lower()
            assert cle not in vues, f"question en double : {cle} ({lecon['cle']} / {vues[cle]})"
            vues[cle] = lecon["cle"]


def test_le_serveur_corrige_les_nouveaux_exercices(app):
    """Chaque bonne réponse est reconnue, chaque QCM faux est refusé."""
    from app import deutsch as cours
    for cle in ("a1-21", "a1-30", "a1-40", "a1-47", "a1-51"):
        lecon = cours.par_cle(cle)
        for exercice in lecon["exercices"]:
            if exercice["type"] == "qcm":
                assert cours.verifier_exercice(exercice, exercice["bonne"]) is True
                faux = (exercice["bonne"] + 1) % len(exercice["choix"])
                assert cours.verifier_exercice(exercice, faux) is False
            else:
                assert cours.verifier_exercice(exercice, exercice["reponses"][0]) is True
                assert cours.verifier_exercice(exercice, "une réponse qui n'existe pas") is False


# ---------------------------------------------------------------------------
# 3. Rien n'a été cassé
# ---------------------------------------------------------------------------
def test_les_vingt_lecons_historiques_sont_intactes(app):
    from app import deutsch as cours
    for i in range(1, 21):
        lecon = cours.par_cle(f"a1-{i:02d}")
        assert lecon is not None
        assert "cours" not in lecon, f"a1-{i:02d} a été modifiée"
        assert len(lecon["exercices"]) == 5, f"a1-{i:02d}"
        assert len(lecon["explication"]) > 40


def test_le_socle_a1_ouvre_toujours_l_a2(app):
    """10 leçons sur 20 hier = toujours l'A2 aujourd'hui, malgré 51 leçons."""
    from app import deutsch as cours
    from app.blueprints.allemagne import _seuil_du_niveau
    meta = next(n for n in cours.NIVEAUX if n["cle"] == "A1")
    total = len(cours.lecons_du_niveau("A1"))
    seuil = _seuil_du_niveau(meta, total)
    assert round(seuil * total) == 10, "le socle doit rester à dix leçons"


def test_la_page_affiche_le_cours_structure(app):
    client = _ouvrir_a1_21(_connecte(app, "prof"))
    page = client.get("/allemagne/lecon/a1-21").get_data(as_text=True)
    assert page.count(MARQUE_COURS) >= 4
    assert "Le cours" in page
    assert "de-cours-titre" in page and "de-tab" in page and "de-exemples" in page
    assert "Ich heiße Miora" in page                       # un exemple du cours
    assert page.count('class="de-question"') == 14         # les exercices de la leçon


def test_une_ancienne_lecon_garde_son_affichage(app):
    client = _connecte(app, "prof")
    page = client.get("/allemagne/lecon/a1-01").get_data(as_text=True)
    assert "L'explication" in page
    assert MARQUE_COURS not in page


def test_l_etudiant_deutsch_voit_le_programme(app):
    client = _ouvrir_a1_21(_connecte(app, "deA1"))
    assert client.get("/allemagne/lecon/a1-21").status_code == 200
    assert _terminer(client, "a1-21").status_code == 200
    assert client.get("/allemagne/lecon/a1-22").status_code == 200
    page = client.get("/allemagne/cours").get_data(as_text=True)
    assert "51" in page or "Cinquante et une" in page
    assert "Se présenter : identité, pays et professions" in page


def test_la_banque_d_exercices_sert_les_nouveaux(app):
    client = _connecte(app, "prof")
    page = client.get("/allemagne/exercices").get_data(as_text=True)
    assert page.count('class="de-question"') > 100
    assert "a1-21" in page or "Se présenter" in page


def test_le_css_du_cours_est_livre(app):
    from pathlib import Path
    css = (Path(__file__).resolve().parents[1] / "app" / "static" / "css" / "deutsch.css").read_text(encoding="utf-8")
    for selecteur in (".de-cours-partie", ".de-cours-titre", ".de-cours-p",
                      ".de-tab-enveloppe", ".de-exemples", ".de-puces"):
        assert selecteur in css, selecteur
