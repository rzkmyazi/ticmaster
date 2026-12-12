# -*- coding: utf-8 -*-
"""Contenu du parcours d'allemand A1 — original, progressif, séparé.

Deux dossiers, une seule règle :
  * `lecons`  — la théorie, en français, avec l'allemand en contexte ;
  * `exercices` — les activités, avec correction et explication.

Chaque chapitre est un fichier. `MODULES` les assemble dans l'ordre imposé :
chapitre 1 → 12, puis les quatre plateformes de révision.

**Tout le contenu est rédigé ici.** La progression grammaticale suit celle du
manuel de référence Netzwerk neu A1, mais aucun texte, aucun dialogue et aucun
exercice n'en est reproduit : les situations, les personnages et les phrases
sont originaux.
"""
from __future__ import annotations

from . import ch01, ch02, ch03
from . import ch04, ch05, ch06
from . import ch07, ch08, ch09
from . import ch10, ch11, ch12
from . import revisions

#: Les modules, dans l'ordre d'affichage. Les chapitres d'abord, les
#: plateformes de révision ensuite — jamais mélangés.
MODULES = (
    ch01.MODULE + ch02.MODULE + ch03.MODULE
    + ch04.MODULE + ch05.MODULE + ch06.MODULE
    + ch07.MODULE + ch08.MODULE + ch09.MODULE
    + ch10.MODULE + ch11.MODULE + ch12.MODULE
    + revisions.MODULES
)
