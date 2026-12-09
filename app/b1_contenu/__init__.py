# -*- coding: utf-8 -*-
"""Contenu du programme B1 — 12 modules, 48 leçons.

Séparation stricte, conformément à la demande :

* `modules_XX_YY.py` contient **les leçons** (texte, explication, vocabulaire,
  dialogues, résumé) ;
* `exercices_modules.py` contient **les exercices** (questions, corrections,
  explications), rattachés à une leçon par `lecon_cle` mais rangés dans la
  section « Exercices B1 » de l'application.

Les deux vivent dans des fichiers distincts pour qu'aucune page de leçon ne
charge jamais un exercice, et inversement.
"""
from __future__ import annotations

from .modules_01_03 import MODULES as _MODULES_01_03
from .modules_04_06 import MODULES as _MODULES_04_06
from .modules_07_09 import MODULES as _MODULES_07_09
from .modules_10_12 import MODULES as _MODULES_10_12

from ._fusion import enrichir as _enrichir

#: Tous les modules, dans l'ordre du sommaire du manuel.
#:
#: `_enrichir` ajoute à chaque leçon ses exemples expliqués et ses tableaux,
#: puis insère les leçons supplémentaires (grammaire manquante, méthode
#: d'examen). Les fichiers `modules_*.py` restent la source des leçons : rien
#: n'y est réécrit, tout y est complété au chargement.
MODULES: list[dict] = _enrichir(
    list(_MODULES_01_03) + list(_MODULES_04_06)
    + list(_MODULES_07_09) + list(_MODULES_10_12))

#: Toutes les leçons, à plat — pratique pour les contrôles.
LECONS: list[dict] = [l for m in MODULES for l in m["lecons"]]

__all__ = ["MODULES", "LECONS"]
