# -*- coding: utf-8 -*-
"""Tests du contenu et du rendu du parcours d'allemand A1.

Ces tests vérifient ce que les contrôles 200 ne voient pas : la forme des
leçons, l'identité des deux versions de chaque dialogue, l'absence de
séquences d'échappement écrites par erreur, et le rendu des tableaux.

Ils parcourent **tout** le contenu : un chapitre ajouté est contrôlé sans
rien avoir à écrire de plus.
"""
from __future__ import annotations

import sys

import pytest

sys.path.insert(0, "/home/user/livraison")

from app.a1_contenu import MODULES
from app.a1_markdown import rendre

TOUTES_LES_LECONS = [lecon for module in MODULES for lecon in module["lecons"]]
TOUS_LES_EXERCICES = [ex for module in MODULES for ex in module["exercices"]]


# ---------------------------------------------------------------------------
# 1. Aucune séquence d'échappement écrite par erreur
# ---------------------------------------------------------------------------
def _chaines(valeur):
    """Toutes les chaînes de caractères d'une structure imbriquée."""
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
def test_aucune_sequence_echappee_dans_le_contenu(module):
    """Un « \\\\n » littéral dans le contenu casse le rendu des tableaux.

    C'est arrivé au chapitre 10 : les sauts de ligne étaient écrits en double
    barre oblique inversée, si bien que le texte contenait les deux caractères
    « \\ » et « n » au lieu d'un vrai saut de ligne. Les tableaux s'affichaient
    d'un seul tenant, sans aucune erreur.
    """
    fautes = [s for s in _chaines(module) if "\\n" in s or "\\t" in s]
    assert not fautes, (f"{module['cle']} : {len(fautes)} chaîne(s) contiennent "
                        f"une séquence échappée, par exemple {fautes[0][:80]!r}")


# ---------------------------------------------------------------------------
# 2. Forme d'une leçon
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("lecon", TOUTES_LES_LECONS, ids=lambda l: l["cle"])
def test_forme_de_la_lecon(lecon):
    """Chaque leçon garde la forme validée au chapitre 1."""
    assert len(lecon["explication"]) >= 5, "au moins cinq parties de grammaire"
    assert len(lecon["prononciation"]["points"]) >= 5, "au moins cinq points de prononciation"
    assert len(lecon["vocabulaire"]["entrees"]) >= 20, "au moins vingt entrées de vocabulaire"
    assert 4 <= len(lecon["erreurs"]) <= 7, "entre quatre et sept erreurs fréquentes"
    assert lecon["objectifs"] and lecon["resume"] and lecon["essentiel"]


@pytest.mark.parametrize("lecon", TOUTES_LES_LECONS, ids=lambda l: l["cle"])
def test_vocabulaire_complet(lecon):
    """Aucune entrée de vocabulaire sans exemple ni traduction."""
    for entree in lecon["vocabulaire"]["entrees"]:
        for champ in ("de", "fr", "exemple", "exemple_fr"):
            assert entree.get(champ), f"{lecon['cle']} : {entree.get('de')!r} sans {champ}"


@pytest.mark.parametrize("lecon", TOUTES_LES_LECONS, ids=lambda l: l["cle"])
def test_chaque_erreur_explique_pourquoi(lecon):
    for erreur in lecon["erreurs"]:
        assert erreur.get("faux") and erreur.get("juste") and erreur.get("pourquoi")


# ---------------------------------------------------------------------------
# 3. Les deux versions du dialogue sont identiques
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("lecon", TOUTES_LES_LECONS, ids=lambda l: l["cle"])
def test_deux_dialogues_par_lecon(lecon):
    dialogues = lecon.get("dialogues") or []
    assert len(dialogues) == 2, f"{lecon['cle']} : {len(dialogues)} dialogue(s)"
    for dialogue in dialogues:
        assert len(dialogue["lignes"]) >= 8, f"{dialogue['titre']!r} trop court"
        assert dialogue["explications"], f"{dialogue['titre']!r} sans explications"


@pytest.mark.parametrize("lecon", TOUTES_LES_LECONS, ids=lambda l: l["cle"])
def test_version_singuliere_identique_a_la_liste(lecon):
    """`dialogue` (secours) doit être la copie exacte d'un bloc de `dialogues`.

    Le piège a été rencontré six fois : la liste était recopiée en abrégé.
    Le rendu priorise la liste, mais la version courte donnerait une leçon
    amputée si elle devenait prioritaire.
    """
    singulier = lecon.get("dialogue")
    if not singulier:
        return
    jumeaux = [d for d in (lecon.get("dialogues") or [])
               if d["titre"] == singulier["titre"]]
    assert jumeaux, f"{lecon['cle']} : {singulier['titre']!r} absent de la liste"
    jumeau = jumeaux[0]
    assert jumeau["lignes"] == singulier["lignes"], f"{lecon['cle']} : répliques différentes"
    assert jumeau["presentation"] == singulier["presentation"], f"{lecon['cle']} : présentation"
    assert jumeau["explications"] == singulier["explications"], f"{lecon['cle']} : explications"


# ---------------------------------------------------------------------------
# 4. Forme d'un exercice
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("exercice", TOUS_LES_EXERCICES, ids=lambda e: e["cle"])
def test_forme_de_l_exercice(exercice):
    assert exercice["questions"], "aucune question"
    for question in exercice["questions"]:
        assert question.get("q"), f"{exercice['cle']} : question vide"
        assert question.get("explication"), f"{exercice['cle']} : explication manquante"
        assert question.get("bonne") is not None, f"{exercice['cle']} : bonne réponse absente"


@pytest.mark.parametrize("exercice", TOUS_LES_EXERCICES, ids=lambda e: e["cle"])
def test_pas_de_doublon_dans_les_choix(exercice):
    """Deux choix identiques rendent la question insoluble."""
    for question in exercice["questions"]:
        choix = question.get("choix") or []
        assert len(choix) == len(set(choix)), (f"{exercice['cle']} : "
                                               f"{question['q'][:40]!r} a des choix en double")


def test_aucune_cle_d_exercice_en_double():
    """Une clé d'exercice dupliquée écraserait silencieusement l'exercice."""
    cles = [ex["cle"] for ex in TOUS_LES_EXERCICES]
    doublons = {cle for cle in cles if cles.count(cle) > 1}
    assert not doublons, sorted(doublons)


def test_indice_de_bonne_reponse_valide():
    """Un QCM dont la bonne réponse sort de la liste serait impossible."""
    for exercice in TOUS_LES_EXERCICES:
        if exercice["type"] != "qcm":
            continue
        for question in exercice["questions"]:
            choix = question.get("choix") or []
            assert isinstance(question["bonne"], int)
            assert 0 <= question["bonne"] < len(choix), exercice["cle"]


def test_un_exercice_d_evaluation_par_chapitre():
    for module in MODULES:
        if module["genre"] != "chapitre":
            continue
        evaluations = [ex for ex in module["exercices"] if ex["type"] == "evaluation"]
        assert len(evaluations) == 1, module["cle"]


# ---------------------------------------------------------------------------
# 5. Rendu du Markdown léger
# ---------------------------------------------------------------------------
def test_les_tableaux_sont_rendus():
    """Les barres verticales ne doivent jamais parvenir à l'apprenant."""
    html = str(rendre("| Allemand | Français |\n|---|---|\n| **rot** | rouge |"))
    assert "<table>" in html and "<th>Allemand</th>" in html
    assert "|---" not in html
    assert "|" not in html


def test_toutes_les_lignes_du_tableau_sont_rendues():
    html = str(rendre("| a | b |\n|---|---|\n| 1 | 2 |\n| 3 | 4 |"))
    assert html.count("<tr>") == 3


def test_le_contenu_hostile_est_echappe():
    html = str(rendre("<script>alert(1)</script> **gras**"))
    assert "<script>" not in html
    assert "&lt;script&gt;" in html
    assert "<strong>gras</strong>" in html


def test_les_listes_sont_rendues():
    html = str(rendre("- un\n- deux"))
    assert html.count("<li>") == 2


def test_un_texte_vide_ne_produit_rien():
    assert str(rendre("")) == ""
    assert str(rendre(None)) == ""


# ---------------------------------------------------------------------------
# 6. Couverture du programme
# ---------------------------------------------------------------------------
def test_clas_de_chapitre_conformes():
    """Les chapitres suivent le motif cNN, sans trou ni doublon.

    Le programme complet en prévoit douze (c01 → c12), puis quatre plateformes
    de révision. Ce test ne fige pas le nombre — les chapitres arrivent un par
    un — mais il garantit que ceux qui sont livrés sont numérotés sans trou,
    ce qui conditionne l'ordre d'affichage et les liens entre pages.
    """
    chapitres = [m for m in MODULES if m["genre"] == "chapitre"]
    for module in chapitres:
        assert module["cle"] == f"c{module['numero']:02d}", module["cle"]
    assert [m["numero"] for m in chapitres] == list(range(1, len(chapitres) + 1))


def test_numerotation_continue():
    chapitres = [m for m in MODULES if m["genre"] == "chapitre"]
    assert [m["numero"] for m in chapitres] == list(range(1, len(chapitres) + 1))
