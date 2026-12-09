# -*- coding: utf-8 -*-
"""Banque d'exercices complète — concaténation des deux fichiers."""
from __future__ import annotations

from .exercices_modules import EXERCICES as _E1
from .exercices_modules_2 import EXERCICES as _E2
from .exercices_complement import EXERCICES as _E3
from .exercices_livre import EXERCICES as _E4
from .exercices_grammaire2 import EXERCICES as _E5

EXERCICES: list[dict] = list(_E1) + list(_E2) + list(_E3) + list(_E4) + list(_E5)
