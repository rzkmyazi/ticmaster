# -*- coding: utf-8 -*-
"""Rend les clés primaires auto-incrémentées compatibles Oracle.

Sur SQLite et PostgreSQL, un entier en clé primaire reçoit sa valeur tout seul :
la base la fabrique. **Oracle non** — il faut le déclarer, sinon chaque insertion
échoue avec `ORA-01400: cannot insert NULL into ("SCHEMA"."TABLE"."ID")`.

On ajoute donc `IDENTITY` aux colonnes concernées, et seulement quand le moteur
est Oracle. Les autres moteurs ne voient aucune différence : le projet continue
de fonctionner exactement comme avant sur SQLite et PostgreSQL.

Appelé une seule fois, avant `create_all()`, au démarrage de l'application.
"""

from __future__ import annotations


def preparer_identites(moteur: str) -> int:
    """Ajoute IDENTITY aux clés primaires entières. Retourne le nombre modifié."""
    if moteur != "oracle":
        return 0

    from sqlalchemy import Identity, Integer
    from .extensions import db

    modifiees = 0
    for table in db.metadata.sorted_tables:
        for colonne in table.primary_key.columns:
            if not isinstance(colonne.type, Integer):
                continue
            if colonne.identity is not None:
                continue
            # `Identity()` sans argument : Oracle choisit un compteur croissant.
            colonne.identity = Identity()
            modifiees += 1
    return modifiees
