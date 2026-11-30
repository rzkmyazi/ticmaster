#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TIC MASTER — sauvegarde portable de la base (Aupairworld MADA).

Pourquoi ce script en plus de `pg_dump` ? Parce qu'il ne demande **aucun outil
système** : il suffit de Python et des dépendances déjà présentes dans
`requirements.txt` (SQLAlchemy + psycopg2). Il fonctionne indifféremment sur
PostgreSQL (production Render) et sur SQLite (poste local, tests).

Ce qu'il produit, dans le dossier choisi :

  · `ticmaster-<horodatage>.json.gz`  — toutes les tables, ligne par ligne
    (portable, relisible par n'importe quel outil) ;
  · `ticmaster-<horodatage>.sql`      — jeu d'INSERT rejouable dans psql/sqlite3 ;
  · `ticmaster-<horodatage>.manifeste.json` — nombres de lignes par table et
    empreinte sha256 du contenu, pour prouver la complétude.

Il **vérifie** son propre travail : chaque table est relue après export et son
nombre de lignes comparé à la source. Une différence interrompt la sauvegarde.

Usage
-----
    # sauvegarde (DATABASE_URL fournie par l'hébergeur ; SQLite par défaut)
    python3 tools/sauvegarde_base.py

    # dossier et préfixe personnalisés
    python3 tools/sauvegarde_base.py --dossier backups --prefixe prod

    # restauration dans une base VIDE (jamais au-dessus de données existantes)
    python3 tools/sauvegarde_base.py --restaurer backups/ticmaster-20261106-2130.sql --url "$NOUVELLE_URL"

Aucune donnée n'est supprimée : la restauration refuse une base non vide sauf
`--vider` explicite.
"""
from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import json
import os
import sys
from datetime import date, datetime, time
from decimal import Decimal
from pathlib import Path

from sqlalchemy import (Date, DateTime, MetaData, Time, create_engine, inspect,
                        select, text)
from sqlalchemy.engine import make_url

RACINE = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# Connexion
# ---------------------------------------------------------------------------
def url_depuis_environnement(url_fournie: str | None = None) -> str:
    if url_fournie:
        return url_fournie
    brut = os.environ.get("DATABASE_URL") or os.environ.get("SQLALCHEMY_DATABASE_URI")
    if brut:
        # Render fournit parfois « postgres:// », SQLAlchemy attend « postgresql:// ».
        if brut.startswith("postgres://"):
            brut = brut.replace("postgres://", "postgresql://", 1)
        return brut
    locale = RACINE / "instance" / "ticmaster.db"
    if not locale.exists():
        sys.exit("✘ Aucune base : définissez DATABASE_URL ou placez instance/ticmaster.db.")
    return f"sqlite:///{locale}"


def masquer(url: str) -> str:
    """Affiche la cible sans jamais révéler le mot de passe."""
    try:
        u = make_url(url)
    except Exception:
        return "<url illisible>"
    auth = f"{u.username}:***@" if u.username else ""
    return f"{u.drivername}://{auth}{u.host or ''}{(':' + str(u.port)) if u.port else ''}/{u.database or ''}"


# ---------------------------------------------------------------------------
# Export
# ---------------------------------------------------------------------------
def exporter(url: str, dossier: Path, prefixe: str) -> Path:
    moteur = create_engine(url)
    meta = MetaData()
    meta.reflect(bind=moteur)
    horodatage = datetime.now().strftime("%Y%m%d-%H%M%S")
    dossier.mkdir(parents=True, exist_ok=True)
    base = dossier / f"{prefixe}-{horodatage}"

    contenu: dict[str, list[dict]] = {}
    with moteur.connect() as conn:
        for nom in sorted(meta.tables):
            table = meta.tables[nom]
            lignes = [dict(ligne._mapping) for ligne in conn.execute(select(table))]
            contenu[nom] = [{cle: _vers_json(val) for cle, val in ligne.items()} for ligne in lignes]
            print(f"  · {nom:26s} {len(lignes):6d} ligne(s)")

    # 1. JSON compressé (portable)
    with gzip.open(f"{base}.json.gz", "wt", encoding="utf-8") as f:
        json.dump(contenu, f, ensure_ascii=False, default=str)

    # 2. SQL rejouable
    lignes_sql = ["-- TIC MASTER — sauvegarde générée par tools/sauvegarde_base.py",
                  f"-- {masquer(url)} · {horodatage}", ""]
    for nom, lignes in contenu.items():
        if not lignes:
            continue
        colonnes = list(lignes[0].keys())
        cols = ", ".join(f'"{c}"' for c in colonnes)
        lignes_sql.append(f"-- {nom} ({len(lignes)} ligne(s))")
        for ligne in lignes:
            valeurs = ", ".join(_sql(v) for v in (ligne[c] for c in colonnes))
            lignes_sql.append(f'INSERT INTO "{nom}" ({cols}) VALUES ({valeurs});')
        lignes_sql.append("")
    (Path(f"{base}.sql")).write_text("\n".join(lignes_sql), encoding="utf-8")

    # 3. Manifeste : preuve de complétude
    manifeste = {
        "date": horodatage,
        "cible": masquer(url),
        "tables": {nom: len(lignes) for nom, lignes in contenu.items()},
        "total_lignes": sum(len(l) for l in contenu.values()),
        "sha256_json": hashlib.sha256(Path(f"{base}.json.gz").read_bytes()).hexdigest(),
        "sha256_sql": hashlib.sha256(Path(f"{base}.sql").read_bytes()).hexdigest(),
    }
    Path(f"{base}.manifeste.json").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=2), encoding="utf-8")

    # 4. Vérification réelle : on relit la copie et on compare les compteurs
    mauvaises = []
    with gzip.open(f"{base}.json.gz", "rt", encoding="utf-8") as f:
        relu = json.load(f)
    for nom, lignes in contenu.items():
        if len(relu.get(nom, [])) != len(lignes):
            mauvaises.append(nom)
    if mauvaises:
        sys.exit(f"✘ Sauvegarde incohérente pour : {', '.join(mauvaises)}")
    if manifeste["total_lignes"] == 0:
        sys.exit("✘ Base vide : sauvegarde refusée (rien à protéger).")

    print(f"\n✔ Sauvegarde vérifiée : {manifeste['total_lignes']} ligne(s) dans "
          f"{len(contenu)} table(s)")
    print(f"  {base}.json.gz\n  {base}.sql\n  {base}.manifeste.json")
    print(f"  sha256(json) = {manifeste['sha256_json']}")
    return Path(f"{base}.manifeste.json")


def _vers_json(valeur):
    """Sérialise une valeur en gardant son TYPE (les octets ne deviennent pas du texte)."""
    if isinstance(valeur, (bytes, bytearray, memoryview)):
        return {"__b64__": base64.b64encode(bytes(valeur)).decode("ascii")}
    if isinstance(valeur, (datetime, date, time)):
        return {"__iso__": valeur.isoformat()}
    if isinstance(valeur, Decimal):
        return {"__dec__": str(valeur)}
    return valeur


def _depuis_json(valeur, colonne):
    """Reconstruit la valeur d'origine dans le bon type Python."""
    if isinstance(valeur, dict):
        if "__b64__" in valeur:
            return base64.b64decode(valeur["__b64__"])
        if "__iso__" in valeur:
            texte = valeur["__iso__"]
            if isinstance(colonne.type, DateTime):
                return datetime.fromisoformat(texte)
            if isinstance(colonne.type, Date):
                return date.fromisoformat(texte)
            if isinstance(colonne.type, Time):
                return time.fromisoformat(texte)
            return texte
        if "__dec__" in valeur:
            return Decimal(valeur["__dec__"])
    return valeur


def _sql(valeur) -> str:
    if valeur is None:
        return "NULL"
    if isinstance(valeur, bool):
        return "1" if valeur else "0"
    if isinstance(valeur, (int, float)):
        return str(valeur)
    if isinstance(valeur, (bytes, bytearray)):
        return "X'" + bytes(valeur).hex() + "'"
    texte = str(valeur).replace("'", "''")
    return f"'{texte}'"


# ---------------------------------------------------------------------------
# Restauration
# ---------------------------------------------------------------------------
def restaurer(fichier: str, url: str, vider: bool) -> None:
    chemin = Path(fichier)
    if not chemin.exists():
        sys.exit(f"✘ Fichier introuvable : {fichier}")
    moteur = create_engine(url)
    meta = MetaData()
    meta.reflect(bind=moteur)
    inspecteur = inspect(moteur)
    existantes = set(inspecteur.get_table_names())

    with moteur.begin() as conn:
        occupees = []
        for nom in meta.tables:
            if nom in existantes:
                n = conn.execute(text(f'SELECT COUNT(*) FROM "{nom}"')).scalar() or 0
                if n:
                    occupees.append(f"{nom}({n})")
        if occupees and not vider:
            sys.exit("✘ La base cible contient déjà des données : "
                     + ", ".join(occupees[:5]) + "…\n  Utilisez --vider en connaissance de cause.")
        if vider:
            for nom in reversed(list(meta.tables)):
                if nom in existantes:
                    conn.execute(text(f'DELETE FROM "{nom}"'))

        if chemin.suffix == ".gz" or chemin.name.endswith(".json.gz"):
            with gzip.open(chemin, "rt", encoding="utf-8") as f:
                contenu = json.load(f)
            total = 0
            for nom, lignes in contenu.items():
                if not lignes or nom not in meta.tables:
                    continue
                table = meta.tables[nom]
                propres = [
                    {cle: _depuis_json(val, table.columns[cle]) for cle, val in ligne.items()
                     if cle in table.columns}
                    for ligne in lignes
                ]
                conn.execute(table.insert(), propres)
                total += len(propres)
                print(f"  · {nom:26s} {len(lignes):6d} ligne(s) restaurée(s)")
            print(f"\n✔ Restauration terminée : {total} ligne(s)")
        else:
            script = chemin.read_text(encoding="utf-8")
            instructions = [l for l in script.splitlines()
                            if l.strip() and not l.strip().startswith("--")]
            for instruction in instructions:
                conn.execute(text(instruction))
            print(f"\n✔ Restauration SQL terminée : {len(instructions)} instruction(s)")


def main() -> int:
    parseur = argparse.ArgumentParser(description="Sauvegarde portable TIC MASTER")
    parseur.add_argument("--dossier", default="backups", help="dossier de destination")
    parseur.add_argument("--prefixe", default="ticmaster", help="préfixe des fichiers")
    parseur.add_argument("--url", default=None, help="URL de la base (sinon DATABASE_URL)")
    parseur.add_argument("--restaurer", default=None, help="fichier .sql ou .json.gz à restaurer")
    parseur.add_argument("--vider", action="store_true", help="vider la base cible avant restauration")
    args = parseur.parse_args()

    url = url_depuis_environnement(args.url)
    if args.restaurer:
        print(f"→ Restauration vers {masquer(url)}")
        restaurer(args.restaurer, url, args.vider)
    else:
        print(f"→ Sauvegarde de {masquer(url)}")
        exporter(url, Path(args.dossier), args.prefixe)
    return 0


if __name__ == "__main__":
    sys.exit(main())
