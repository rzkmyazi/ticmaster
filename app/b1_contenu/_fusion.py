# -*- coding: utf-8 -*-
"""Fusion des données d'enrichissement dans les leçons.

Les fichiers `modules_*.py` portent la leçon complète ; ce module y ajoute,
**sans rien retirer**, trois choses :

1. `exemples` — quatre phrases expliquées par leçon : découpage mot à mot,
   traduction, cas grammatical justifié et note pédagogique ;
2. `tableaux` — un tableau de déclinaison ou de conjugaison sur les leçons qui
   traitent explicitement les cas ;
3. des **leçons supplémentaires** (grammaire manquante, méthode d'examen).

La fusion est idempotente : l'appeler deux fois donne le même résultat. Elle
signale par une exception toute clé d'exemple qui ne correspondrait à aucune
leçon — une faute de frappe dans `m07-l03` doit se voir au démarrage, pas
disparaître silencieusement.
"""
from __future__ import annotations

from .donnees._ex_m0103 import EXEMPLES as _EX_0103
from .donnees._ex_m0406 import EXEMPLES as _EX_0406
from .donnees._ex_m07 import EXEMPLES as _EX_07
from .donnees._ex_m0812 import EXEMPLES as _EX_0812
from .donnees._lecons_grammaire import LECON_ADJEKTIV, LECON_WECHSEL
from .donnees._lecons_livre import LECONS_LIVRE_86_135
from .donnees._lecons_grammaire2 import LECONS_GRAMMAIRE_2
from .donnees._lecon_banque import LECON_BANQUE
from .donnees._methodes import LECONS_METHODES
from .donnees._tableaux import TABLEAUX

#: Tous les exemples, toutes leçons confondues.
EXEMPLES: dict[str, list[dict]] = {
    **_EX_0103, **_EX_0406, **_EX_07, **_EX_0812,
}

#: Leçons ajoutées, à insérer dans leur module **dans l'ordre de `ordre`**.
LECONS_AJOUTEES: list[dict] = [LECON_WECHSEL, LECON_ADJEKTIV, *LECONS_METHODES,
                               *LECONS_LIVRE_86_135,
                               *LECONS_GRAMMAIRE_2, LECON_BANQUE]


def _verifier_cles(modules: list[dict]) -> None:
    """Toute clé doit exister, et toute leçon doit avoir ses exemples."""
    connues = {l["cle"] for m in modules for l in m["lecons"]}
    orphelines = sorted(set(EXEMPLES) - connues)
    if orphelines:
        raise ValueError(
            "Exemples rattachés à des leçons inexistantes : "
            + ", ".join(orphelines))
    sans_exemples = sorted(connues - set(EXEMPLES))
    if sans_exemples:
        raise ValueError(
            "Leçons sans exemples expliqués : " + ", ".join(sans_exemples))
    tableaux_orphelins = sorted(set(TABLEAUX) - connues)
    if tableaux_orphelins:
        raise ValueError(
            "Tableaux rattachés à des leçons inexistantes : "
            + ", ".join(tableaux_orphelins))


def enrichir(modules: list[dict]) -> list[dict]:
    """Retourne une copie des modules, enrichie. Ne modifie pas la source."""
    _verifier_cles(modules)
    par_cle = {m["cle"]: m for m in modules}
    resultat: list[dict] = []

    for module in modules:
        copie = dict(module)
        lecons = []

        for lecon in module["lecons"]:
            enrichie = dict(lecon)
            if lecon["cle"] in EXEMPLES:
                enrichie["exemples"] = [dict(e) for e in EXEMPLES[lecon["cle"]]]
            if lecon["cle"] in TABLEAUX:
                enrichie["tableaux"] = [dict(TABLEAUX[lecon["cle"]])]
            lecons.append(enrichie)

        for ajout in LECONS_AJOUTEES:
            if ajout["cle"].startswith(module["cle"] + "-"):
                lecons.append(dict(ajout))

        lecons.sort(key=lambda l: (l.get("ordre", 0), l["cle"]))
        copie["lecons"] = lecons
        resultat.append(copie)

    # Une leçon ajoutée doit trouver son module : sinon, elle est perdue.
    places = {m["cle"] for m in resultat}
    for ajout in LECONS_AJOUTEES:
        prefixe = ajout["cle"].split("-")[0]
        if prefixe not in places:
            raise ValueError(
                f"Leçon {ajout['cle']} : le module {prefixe} n'existe pas.")

    return resultat


def stats(modules: list[dict]) -> dict:
    """Volumes du programme enrichi — sert à l'audit et aux tests."""
    lecons = [l for m in modules for l in m["lecons"]]
    return {
        "modules": len(modules),
        "lecons": len(lecons),
        "exemples": sum(len(l.get("exemples", [])) for l in lecons),
        "tableaux": sum(len(l.get("tableaux", [])) for l in lecons),
        "avec_exemples": sum(1 for l in lecons if l.get("exemples")),
        "mots_vocabulaire": sum(len(l.get("vocabulaire", [])) for l in lecons),
    }
