#!/usr/bin/env python3
"""Chargement par LOTS de la base Neon (PostgreSQL) vers Oracle Autonomous.

Remplace la recopie ligne à ligne (migrer_v2.py) qui provoquait des
ORA-12860 deadlock sur l'instance gratuite (1 ECPU).

Principe :
  1. lecture par curseur serveur côté PostgreSQL (mémoire constante) ;
  2. `executemany` par paquets de N lignes, `batcherrors=True` ;
  3. commit par table, journal des erreurs ligne par ligne ;
  4. recalcul des séquences IDENTITY (max + 1) ;
  5. réactivation des clés étrangères puis contrôle d'intégrité.

Ne touche JAMAIS à la base source (lecture seule).
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
import time
from collections import defaultdict

import oracledb
import psycopg2

# Jamais d'URL en dur : le dépôt est public. La variable n'est exigée que pour
# le chargement, pas pour le contrôle de santé (--sante).
NEON_URL = os.environ.get("NEON_URL") or (
    open(os.environ["NEON_URL_FILE"]).read().strip()
    if os.environ.get("NEON_URL_FILE") else None)

ORA = dict(
    user=os.environ.get("ORACLE_USER", "ticmaster"),
    password=os.environ["ORACLE_PASSWORD"],
    dsn=os.environ.get("ORACLE_DSN", "ticmaster_high"),
    config_dir=os.environ.get("ORACLE_WALLET", "/tmp/oci_secure/wallet"),
    wallet_location=os.environ.get("ORACLE_WALLET", "/tmp/oci_secure/wallet"),
    wallet_password=os.environ.get("ORACLE_WALLET_PASSWORD") or os.environ["ORACLE_PASSWORD"],
)

#: Valeur écrite quand une colonne Oracle est NOT NULL alors que la source est
#: vide : un simple espace. `app/oracle_texte.py` le relit comme `""`, donc
#: l'application ne voit aucune différence. Ne JAMAIS utiliser un caractère
#: visible ici (- ou 0) : il faudrait nettoyer la base après chaque chargement.
NEUTRES = {
    "VARCHAR2": " ",
    "CLOB": " ",
    "NUMBER": 0,
    "FLOAT": 0.0,
    "DATE": dt.datetime(1970, 1, 1),
    "BOOLEAN": False,
    "BLOB": b"",
}


def tables_pg(pc):
    pc.execute(
        "select table_name from information_schema.tables "
        "where table_schema='public' and table_type='BASE TABLE' order by 1"
    )
    return [r[0] for r in pc.fetchall()]


def colonnes_pg(pc, table):
    pc.execute(
        """select column_name, data_type from information_schema.columns
           where table_schema='public' and table_name=%s order by ordinal_position""",
        (table,),
    )
    return pc.fetchall()


def types_oracle(oc):
    """table -> {nom_reel_colonne: (type, longueur)}. Oracle peut stocker un
    identifiant en minuscules (ex. 'level', 'size', 'mode') : on conserve le
    nom tel qu'il existe reellement."""
    oc.execute("select table_name, column_name, data_type, char_length, nullable from user_tab_columns")
    info = defaultdict(dict)
    for t, c, d, ln, nul in oc.fetchall():
        info[t][c] = (d, ln, nul == "Y")
    return info


def nom_reel(info_table, nom_pg):
    """Nom Oracle exact de la colonne (les identifiants non quotes sont en
    majuscules, sauf colonnes creees avec des guillemets)."""
    if nom_pg in info_table:
        return nom_pg
    up = nom_pg.upper()
    for reel in info_table:
        if reel.upper() == up:
            return reel
    return None


def nettoie_texte(v):
    if v is None:
        return None
    if "\x00" in v:
        v = v.replace("\x00", "")
    return v


def convertit(valeur, type_ora, longueur_ora, journal, nullable=True):
    """Adapte une valeur PostgreSQL au type Oracle de la colonne.

    NULL n'est remplace par une valeur neutre QUE si la colonne Oracle est
    NOT NULL : sinon on propagerait des '-' et des 0 qui creent de fausses
    collisions d'unicite et des cles etrangeres orphelines.
    """
    if valeur is None and nullable:
        return None
    if type_ora == "NUMBER":
        if valeur is None:
            return NEUTRES["NUMBER"]
        if isinstance(valeur, bool):
            return 1 if valeur else 0
        return float(valeur) if isinstance(valeur, float) else int(valeur)
    if type_ora == "FLOAT":
        return float(valeur) if valeur is not None else None
    if type_ora in ("VARCHAR2", "CHAR", "NVARCHAR2"):
        if valeur is None:
            return NEUTRES["VARCHAR2"]
        if isinstance(valeur, (dict, list)):
            valeur = str(valeur)
        if not isinstance(valeur, str):
            valeur = str(valeur)
        valeur = nettoie_texte(valeur)
        if valeur == "":          # Oracle confond '' et NULL
            return " " if not nullable else None
        if longueur_ora and len(valeur) > longueur_ora:
            journal.append(f"troncature {longueur_ora} (avait {len(valeur)})")
            valeur = valeur[: longueur_ora]
        return valeur
    if type_ora == "CLOB":
        if valeur is None:
            return NEUTRES["CLOB"]
        if not isinstance(valeur, str):
            valeur = str(valeur)
        valeur = nettoie_texte(valeur)
        return valeur if valeur != "" else (" " if not nullable else None)
    if type_ora == "DATE":
        if valeur is None:
            return NEUTRES["DATE"]
        if isinstance(valeur, dt.datetime):
            return valeur
        if isinstance(valeur, dt.date):
            return dt.datetime(valeur.year, valeur.month, valeur.day)
        return NEUTRES["DATE"]
    if type_ora == "BOOLEAN":
        if valeur is None:
            return NEUTRES["BOOLEAN"]
        return bool(valeur)
    if type_ora == "BLOB":
        if valeur is None:
            return None
        return bytes(valeur)
    return valeur


def charge_table(pc, oc, table, info_ora, taille_lot, journal_global, verbosite=1):
    """Copie une table. Renvoie (inserees, erreurs)."""
    nom_ora = table.upper()
    if nom_ora not in info_ora:
        journal_global.append(f"{table}: table absente d'Oracle, ignorée")
        return 0, 1

    cols = colonnes_pg(pc, table)
    noms = [c for c, _ in cols]
    info_t = info_ora[nom_ora]
    reels = {c: nom_reel(info_t, c) for c in noms}
    absentes = [c for c, r in reels.items() if r is None]
    if absentes:
        journal_global.append(f"{table}: colonnes absentes d'Oracle ignorees -> {absentes}")
    noms = [c for c in noms if reels[c] is not None]
    types = {c: info_t[reels[c]] for c in noms}

    # purge de la cible
    oc.execute(f'DELETE FROM "{nom_ora}"')

    liste_cols = ", ".join(f'"{reels[c]}"' for c in noms)
    binds = ", ".join(f":{i+1}" for i in range(len(noms)))
    sql = f'INSERT INTO "{nom_ora}" ({liste_cols}) VALUES ({binds})'

    tailles = []
    for c in noms:
        d = types[c][0]
        if d == "CLOB":
            tailles.append(oracledb.DB_TYPE_CLOB)
        elif d == "BLOB":
            tailles.append(oracledb.DB_TYPE_BLOB)
        elif d == "BOOLEAN":
            tailles.append(oracledb.DB_TYPE_BOOLEAN)
        else:
            tailles.append(None)

    # lecture paginée côté PostgreSQL (curseur serveur : mémoire constante)
    pc.execute(f'SELECT {", ".join(chr(34)+c+chr(34) for c in noms)} FROM "{table}"')

    inserees = 0
    erreurs = 0
    while True:
        lignes = pc.fetchmany(taille_lot)
        if not lignes:
            break
        lots = []
        for ligne in lignes:
            conv = []
            for c, v in zip(noms, ligne):
                d, ln, nul = types[c]
                conv.append(convertit(v, d, ln, journal_global, nullable=nul))
            lots.append(conv)
        try:
            oc.setinputsizes(*tailles)
            oc.executemany(sql, lots, batcherrors=True)
            errs = oc.getbatcherrors()
            if errs:
                erreurs += len(errs)
                for e in errs[:3]:
                    journal_global.append(f"{table}: {e.message}")
                for e in sorted(errs, key=lambda x: x.offset, reverse=True):
                    del lots[e.offset]
                if lots:
                    oc.executemany(sql, lots)
            inserees += len(lots)
        except oracledb.DatabaseError as e:
            # échec global du lot : on retente ligne à ligne pour isoler
            journal_global.append(f"{table}: lot rejeté ({str(e).splitlines()[0]}) -> reprise fine")
            for ligne in lots:
                try:
                    oc.execute(sql, ligne)
                    inserees += 1
                except oracledb.DatabaseError as e2:
                    erreurs += 1
                    journal_global.append(f"{table}: {str(e2).splitlines()[0]}")
        oc.connection.commit()
        if verbosite >= 2:
            print(f"    {table}: {inserees} lignes", flush=True)

    return inserees, erreurs


def recalage_identites(oc, journal):
    """Place chaque séquence IDENTITY au-dessus du maximum chargé.

    `ALTER TABLE ... MODIFY (col GENERATED BY DEFAULT AS IDENTITY (START WITH n))`
    est instantané, contrairement au saut par nextval qui coûtait des minutes.
    """
    oc.execute("select table_name, column_name from user_tab_identity_cols")
    n = 0
    for table, col in oc.fetchall():
        try:
            oc.execute(f'SELECT MAX("{col}") FROM "{table}"')
            maxi = oc.fetchone()[0]
            if maxi is None:
                continue
            oc.execute(
                f'ALTER TABLE "{table}" MODIFY ("{col}" GENERATED BY DEFAULT AS IDENTITY '
                f'(START WITH {int(maxi) + 1}))'
            )
            n += 1
        except oracledb.DatabaseError as e:
            journal.append(f"identite {table}.{col}: {str(e).splitlines()[0]}")
    oc.connection.commit()
    return n


def contraintes(oc, action, journal):
    """action = 'desactiver' ou 'activer'."""
    oc.execute("select constraint_name, table_name from user_constraints where constraint_type='R'")
    liste = oc.fetchall()
    ok = echecs = 0
    for nom, table in liste:
        try:
            if action == "desactiver":
                oc.execute(f'ALTER TABLE "{table}" DISABLE CONSTRAINT "{nom}"')
            else:
                oc.execute(f'ALTER TABLE "{table}" ENABLE VALIDATE CONSTRAINT "{nom}"')
            ok += 1
        except oracledb.DatabaseError as e:
            echecs += 1
            msg = str(e).splitlines()[0]
            journal.append(f"contrainte {nom} ({table}): {msg}")
            if action == "activer":
                try:
                    oc.execute(f'ALTER TABLE "{table}" ENABLE NOVALIDATE CONSTRAINT "{nom}"')
                    journal.append(f"  -> {nom} réactivée en NOVALIDATE (données orphelines à examiner)")
                except oracledb.DatabaseError as e2:
                    journal.append(f"  -> échec total {nom}: {str(e2).splitlines()[0]}")
    oc.connection.commit()
    return ok, echecs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lot", type=int, default=200)
    ap.add_argument("--tables", nargs="*", default=None)
    ap.add_argument("--sans-purge", action="store_true")
    args = ap.parse_args()

    journal = []
    pg = psycopg2.connect(NEON_URL)
    pg.set_session(readonly=True, autocommit=False)
    pc = pg.cursor()

    ora = oracledb.connect(**ORA)
    oc = ora.cursor()

    info = types_oracle(oc)
    tables = args.tables or tables_pg(pc)

    print(f"== {len(tables)} tables à charger (lot de {args.lot}) ==", flush=True)
    t0 = time.time()
    total = 0
    erreurs_totales = 0
    details = []

    for i, t in enumerate(tables, 1):
        # purge globale une seule fois avant tout
        avant = time.time()
        n, e = charge_table(pc, oc, t, info, args.lot, journal)
        total += n
        erreurs_totales += e
        details.append((t, n, e))
        print(f"[{i:2d}/{len(tables)}] {t:28s} {n:7d} lignes  {e:3d} err  {time.time()-avant:5.1f}s", flush=True)

    duree = time.time() - t0
    print(f"\n== {total} lignes en {duree:.1f}s ({total/max(duree,1):.0f} lignes/s), {erreurs_totales} erreurs ==", flush=True)

    n = recalage_identites(oc, journal)
    print(f"séquences IDENTITY recalées : {n}", flush=True)

    ok, ko = contraintes(oc, "activer", journal)
    print(f"clés étrangères réactivées : {ok} / échecs : {ko}", flush=True)

    with open("/tmp/journal_chargement.txt", "w") as f:
        f.write(f"{total} lignes, {erreurs_totales} erreurs\n")
        for t, n, e in details:
            f.write(f"{t}\t{n}\t{e}\n")
        f.write("\n--- messages ---\n")
        f.write("\n".join(journal[:2000]))
    print("journal : /tmp/journal_chargement.txt", flush=True)
    return 0 if erreurs_totales == 0 else 1


def sante():
    """Contrôle rapide de la base Oracle : tables, lignes, intégrité, identités."""
    ora = oracledb.connect(**ORA)
    oc = ora.cursor()
    oc.execute("select count(*) from user_tables")
    tables = oc.fetchone()[0]
    oc.execute("select count(*) from user_constraints where constraint_type='R' and status='ENABLED'")
    fk = oc.fetchone()[0]
    oc.execute("select count(*) from user_constraints where status='DISABLED'")
    off = oc.fetchone()[0]
    oc.execute("select table_name from user_tables order by 1")
    total = 0
    for (t,) in oc.fetchall():
        oc.execute(f'select count(*) from "{t}"')
        total += oc.fetchone()[0]
    print(f"tables           : {tables}")
    print(f"lignes           : {total}")
    print(f"FK actives       : {fk}")
    print(f"contraintes off  : {off}")
    return 0 if off == 0 else 1


if __name__ == "__main__":
    if "--sante" in sys.argv:
        sys.exit(sante())
    sys.exit(main())
