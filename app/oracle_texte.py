# -*- coding: utf-8 -*-
"""Compatibilité Oracle : la chaîne vide n'existe pas.

Oracle considère `''` (chaîne vide) comme `NULL`. PostgreSQL et SQLite, eux,
distinguent les deux. Cette différence casse des insertions qui, ailleurs,
fonctionnent parfaitement :

    ORA-01400: cannot insert NULL into ("TICMASTER"."USERS"."BIO")

…parce que le modèle déclare `bio = db.Column(db.Text, nullable=False, default="")`
et que la valeur envoyée est `''`, donc `NULL`, refusée par une colonne NOT NULL.

**La correction est une substitution de type, à l'échelle du pilote** : quand le
moteur est Oracle, toute chaîne vide écrite en base devient un espace `" "`, et
tout espace seul relu redevient `""`. L'application ne voit aucune différence —
elle écrit `""`, elle relit `""`. Le stockage intermédiaire, lui, est conforme à
Oracle.

Propriétés :
  * **Aucune modification des modèles** : 88 colonnes concernées, aucun risque
    d'en oublier une.
  * **Aucun impact sur MySQL, PostgreSQL, SQLite** : le moteur n'est touché que
    si le dialecte est Oracle.
  * **Idempotent** : appeler `installer()` deux fois ne change rien.

Les modules déjà présents en base avec `'-'` (valeurs neutres écrites par
l'ancien chargeur) sont remis à blanc par `nettoyer_valeurs_neutres()`.
"""
from __future__ import annotations

from sqlalchemy import String, Text, event

#: Valeur écrite à la place de la chaîne vide : Oracle n'accepte pas `''`.
ESPACE = " "


def _est_colonne_texte(type_) -> bool:
    """Vrai pour les types qui transportent du texte."""
    if isinstance(type_, (String, Text)):
        return True
    # Types découverts dynamiquement (ex. VARCHAR de dialecte) : on se rabat sur
    # le nom de classe, sans dépendre d'un import de dialecte.
    nom = type(type_).__name__.lower()
    return "char" in nom or nom in ("text", "string", "clob", "nvarchar", "nchar")


def _textes(valeur):
    """Renvoie les chaînes contenues dans une valeur (tuple ou scalaire)."""
    if isinstance(valeur, (list, tuple)):
        for element in valeur:
            if isinstance(element, str):
                yield element
    elif isinstance(valeur, str):
        yield valeur


def normaliser_ecriture(valeur):
    """`''` -> `' '` (récursif sur les conteneurs, jamais sur les octets)."""
    if isinstance(valeur, str):
        return ESPACE if valeur == "" else valeur
    if isinstance(valeur, (list, tuple)):
        return type(valeur)(normaliser_ecriture(v) for v in valeur)
    if isinstance(valeur, dict):
        return {cle: normaliser_ecriture(v) for cle, v in valeur.items()}
    return valeur


def restaurer_lecture(valeur):
    """`' '` -> `''` (ce que l'application avait écrit)."""
    if isinstance(valeur, str):
        return "" if valeur == ESPACE else valeur
    return valeur


def _corriger_booleens():
    """Oracle ne comprend pas `messages.deleted IS 0`.

    Le compilateur du dialecte Oracle est **codé en dur** :

        def visit_true(self, expr, **kw):  return "1"
        def visit_false(self, expr, **kw): return "0"

    Pour `colonne.is_(False)`, SQLAlchemy produit donc `colonne IS 0`, que
    Oracle refuse (`ORA-00908`). Or les colonnes booléennes d'Oracle 23ai+ sont
    de vrais `BOOLEAN`, et `IS FALSE` / `IS TRUE` y sont valides.

    On rétablit donc les mots-clés SQL — uniquement : rien d'autre n'est touché,
    ni les opérateurs, ni les autres dialectes.
    """
    from sqlalchemy.dialects.oracle.base import OracleCompiler

    if getattr(OracleCompiler, "_aupair_booleens", False):
        return

    OracleCompiler.visit_true = lambda self, expr, **kw: "TRUE"
    OracleCompiler.visit_false = lambda self, expr, **kw: "FALSE"
    OracleCompiler._aupair_booleens = True


def installer(moteur: str) -> bool:
    """Branche les adaptations Oracle. Retourne True si actif."""
    if moteur != "oracle":
        return False

    _corriger_booleens()

    from .extensions import db

    ecouteur = getattr(db.engine.dialect, "_aupair_espaces", False)
    if ecouteur:
        return True

    garde = {"actif": False}

    @event.listens_for(db.engine, "before_cursor_execute", retval=True)
    def _avant_execution(conn, cursor, statement, parameters, context, executemany):
        # `garde` empêche toute ré-entrance si un écouteur déclenche un SELECT.
        if context is None or garde["actif"]:
            return statement, parameters
        compiled = getattr(context, "compiled", None)
        if compiled is None:
            return statement, parameters  # SQL brut : on ne touche à rien
        if executemany:
            return statement, [normaliser_ecriture(p) for p in parameters]
        return statement, normaliser_ecriture(parameters)

    # --- relecture : `' '` redevient `''` --------------------------------
    # Attention : SQLAlchemy duplique le type d'une colonne
    # (`impl = self.adapt(type(self))`) avant de demander un processeur. Un
    # attribut posé sur l'instance serait donc perdu. On patche la CLASSE, une
    # seule fois, et le patch est inerte hors Oracle.
    from sqlalchemy import String

    if not getattr(String, "_aupair_patche", False):
        original = String.result_processor

        def result_processor(self, dialect, coltype, _original=original):
            suite = _original(self, dialect, coltype)
            if dialect.name != "oracle":
                return suite

            def traiter(valeur):
                if suite is not None:
                    valeur = suite(valeur)
                return restaurer_lecture(valeur)

            return traiter

        String.result_processor = result_processor
        String._aupair_patche = True

    db.engine.dialect._aupair_espaces = True
    return True


def nettoyer_valeurs_neutres(seuil_colonnes: int | None = None) -> int:
    """Remet à blanc les `'-'` écrits par l'ancien chargeur de migration.

    Ne touche QUE les colonnes qui valent exactement `'-'` **et** dont le modèle
    déclare `""` comme défaut : aucune donnée réelle n'est visée.
    Retourne le nombre de colonnes nettoyées.
    """
    from sqlalchemy import text

    from .extensions import db

    if db.engine.dialect.name != "oracle":
        return 0

    nettoyees = 0
    for table in db.metadata.sorted_tables:
        for colonne in table.columns:
            if not _est_colonne_texte(colonne.type):
                continue
            if colonne.nullable or colonne.primary_key:
                continue
            defaut = getattr(colonne.default, "arg", None) if colonne.default is not None else None
            if defaut != "":
                continue
            try:
                r = db.session.execute(
                    text(
                        f'UPDATE "{table.name.upper()}" SET "{colonne.name.upper()}" = \' \' '
                        f'WHERE "{colonne.name.upper()}" = \'-\''
                    )
                )
                if r.rowcount:
                    nettoyees += r.rowcount
                db.session.commit()
            except Exception:
                db.session.rollback()
    return nettoyees
