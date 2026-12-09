# -*- coding: utf-8 -*-
"""Banque d'exercices complète — concaténation des deux fichiers."""
from __future__ import annotations

from .exercices_modules import EXERCICES as _E1
from .exercices_modules_2 import EXERCICES as _E2
from .exercices_complement import EXERCICES as _E3

EXERCICES: list[dict] = list(_E1) + list(_E2) + list(_E3)
