# -*- coding: utf-8 -*-
"""Contenu du parcours d'allemand A2.1 — original, progressif, séparé.

Référence pédagogique : **Pluspunkt Deutsch – Leben in Deutschland,
Kursbuch Teilband 1, A2.1** (Jin / Schote, Cornelsen). Le programme suit les
**quatorze unités** du manuel dans l'ordre, avec leurs thèmes, leurs objectifs
et leurs points de grammaire. Les stations de révision reprennent les quatre
haltes du livre (après les unités 4, 7, 11 et 14).

**Contenu original.** Aucun texte, dialogue, illustration ou exercice du manuel
n'est reproduit : les situations, les personnages et les phrases sont écrits
pour TIC MASTER.

Deux espaces, une seule règle :
  * `lecons` — la théorie, en français, avec l'allemand en contexte ;
  * `exercices` — les activités, avec correction et explication.

Chaque unité est un fichier `u01.py` … `u14.py`. Les fichiers `stations.py` et
`phonetique.py` portent les stations de révision et la section
HÖREN UND AUSSPRACHE. Ce module assemble le tout dans l'ordre imposé.
"""
from __future__ import annotations

import importlib

from ._util import COMPETENCES, FORMATS_EXERCICE, PALIERS  # ré-exportés

#: Les unités attendues, dans l'ordre du manuel.
UNITES_ATTENDUES = tuple(f"u{i:02d}" for i in range(1, 15))

#: Les stations de révision attendues.
STATIONS_ATTENDUES = ("st1", "st2", "st3", "st4")

#: Les modules de contenu, dans l'ordre d'affichage.
_MODULES: list = []
_EVALUATIONS: list = []
_ABSENTS: list = []


def _charger(nom: str):
    try:
        return importlib.import_module(f".{nom}", __package__)
    except ImportError:
        return None


for _nom in list(UNITES_ATTENDUES) + ["stations", "phonetique"]:
    _mod = _charger(_nom)
    if _mod is None:
        _ABSENTS.append(_nom)
        continue
    _MODULES.extend(getattr(_mod, "MODULE", []) or getattr(_mod, "MODULES", []))
    _ev = getattr(_mod, "EVALUATION", None)
    if _ev:
        _EVALUATIONS.append(_ev)
    _EVALUATIONS.extend(getattr(_mod, "EVALUATIONS", []) or [])

#: Les modules, dans l'ordre : unités 1 à 14, puis stations, puis écoute.
MODULES: tuple = tuple(_MODULES)

#: Les évaluations : unités, stations, bilan global.
EVALUATIONS: tuple = tuple(_EVALUATIONS)

#: Fichiers de contenu encore absents — le registre d'avancement les suit.
ABSENTS: tuple = tuple(_ABSENTS)


def verifier() -> list[str]:
    """Contrôles de cohérence exécutés au chargement.

    Une leçon incomplète doit se voir immédiatement, pas en production.
    """
    problemes: list[str] = []
    cles_lecons: set[str] = set()
    cles_exos: set[str] = set()
    for module in MODULES:
        cle = module.get("cle", "?")
        for lecon in module.get("lecons", []):
            k = lecon.get("cle", "?")
            if k in cles_lecons:
                problemes.append(f"{k} : clé de leçon en double")
            cles_lecons.add(k)
            for champ in ("titre_de", "titre_fr", "objectifs", "intro",
                          "grammaire", "vocabulaire", "dialogues", "resume"):
                if not lecon.get(champ):
                    problemes.append(f"{k} : « {champ} » manquant")
            if len(lecon.get("dialogues") or []) < 2:
                problemes.append(f"{k} : moins de deux dialogues")
            for g in lecon.get("grammaire") or []:
                if len(g.get("exemples") or []) < 5:
                    problemes.append(f"{k} : moins de cinq exemples dans « {g.get('titre')} »")
        for ex in module.get("exercices", []):
            k = ex.get("cle", "?")
            if k in cles_exos:
                problemes.append(f"{k} : clé d'exercice en double")
            cles_exos.add(k)
            if not ex.get("questions"):
                problemes.append(f"{k} : exercice sans question")
            if not ex.get("consigne"):
                problemes.append(f"{k} : exercice sans consigne")
    return problemes


assert not verifier(), "programme A2.1 incohérent : " + " ; ".join(verifier())
