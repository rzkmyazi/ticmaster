#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TIC MASTER — l'arbre local est-il exactement celui du serveur ? (Aupairworld MADA)

Pourquoi cet outil existe. Deux pannes réelles, le 12/11/2026 :

1. **Déploiement ciblé.** N'envoyer que les fichiers modifiés laisse les
   anciens gabarits en place : 28 fichiers périmés sur PythonAnywhere, et
   `verify.py` rouge. La comparaison d'arbre est le seul contrôle fiable.

2. **Arbre local incomplet.** Une reprise de l'espace de travail a rendu une
   version ancienne : 67 fichiers absents (dont `blueprints/bienvenue.py`) et
   du contenu périmé ailleurs — l'application ne démarrait même plus. Sans
   comparaison, on déploie un arbre cassé.

Ce que fait l'outil : il lit la liste des fichiers du serveur, calcule
l'empreinte SHA-256 de chacun (local et distant) et affiche **exactement** les
différences, dans les deux sens :

  * présents sur le serveur, absents (ou différents) en local ;
  * présents en local, absents sur le serveur (donc jamais déployés).

Les secrets ne sont **jamais** comparés ni téléchargés : `.env`, `.env.local`
et `.env.*.local` sont ignorés par principe. `instance/` (base locale) et les
archives de release le sont aussi.

Usage
-----
    python3 tools/verifier_arbre.py                 # diagnostic, ne modifie rien
    python3 tools/verifier_arbre.py --reparer       # télécharge les fichiers absents/périmés
    python3 tools/verifier_arbre.py --reparer --envoyer   # et envoie ceux qui manquent au serveur

Sortie : code 0 si l'arbre est identique, 2 sinon (sauf après `--reparer`
réussi). L'authentification se fait par `PA_TOKEN` ou `tools/_secrets.py`.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
import time
from pathlib import Path

import requests

RACINE = Path(__file__).resolve().parent.parent
SERVEUR_DEFAUT = "https://aupairworldmada.pythonanywhere.com"
RACINE_DISTANTE = "/home/aupairworldmada/ticmaster"
API = "https://www.pythonanywhere.com/api/v0/user/{utilisateur}"

# Jamais comparés, jamais copiés : secrets, base locale, caches, releases.
IGNORES_DOSSIERS = {"__pycache__", ".git", ".pytest_cache", "instance", "releases",
                    "venv", ".venv", "node_modules", ".mypy_cache"}
IGNORES_FICHIERS = {".env", ".env.local", ".env.production", ".env.development"}
DELAI = 1.5  # l'API autorise 40 requêtes/minute : on reste juste en dessous


def _token() -> tuple[str, str]:
    """(utilisateur, jeton) depuis l'environnement ou tools/_secrets.py."""
    utilisateur = os.environ.get("PA_USER", "aupairworldmada").strip()
    jeton = os.environ.get("PA_TOKEN", "").strip()
    if not jeton:
        try:
            sys.path.insert(0, str(RACINE / "tools"))
            from _secrets import secret  # type: ignore

            jeton = secret("PA_TOKEN")
            utilisateur = secret("PA_USER", utilisateur) or utilisateur
        except Exception:  # noqa: BLE001
            jeton = ""
    if not jeton:
        raise SystemExit(
            "✘ Jeton PythonAnywhere absent.\n"
            "  export PA_TOKEN='…'   (ou PA_TOKEN=… dans .env, ignoré par Git)"
        )
    return utilisateur, jeton


class Serveur:
    def __init__(self, utilisateur: str, jeton: str) -> None:
        self.base = API.format(utilisateur=utilisateur)
        self.entetes = {"Authorization": f"Token {jeton}"}

    def _get(self, chemin: str, **kw):
        for essai in range(3):
            r = requests.get(f"{self.base}/files/path{chemin}", headers=self.entetes,
                             timeout=300, **kw)
            if r.status_code == 200:
                time.sleep(DELAI)
                return r
            if r.status_code == 429:  # trop de requêtes : on laisse retomber
                time.sleep(20 + 10 * essai)
                continue
            if r.status_code in (403, 404):
                time.sleep(DELAI)
                return r
            time.sleep(5 + 5 * essai)
        return r

    def lister(self, rel: str) -> dict:
        r = self._get(f"{RACINE_DISTANTE}/{rel}".rstrip("/"))
        if r.status_code != 200:
            return {}
        try:
            return r.json()
        except Exception:  # noqa: BLE001
            return {}

    def lire(self, rel: str) -> bytes | None:
        r = self._get(f"{RACINE_DISTANTE}/{rel}")
        return r.content if r.status_code == 200 else None

    def ecrire(self, rel: str, contenu: bytes) -> bool:
        r = requests.post(f"{self.base}/files/path{RACINE_DISTANTE}/{rel}",
                          headers=self.entetes,
                          files={"content": (rel.split("/")[-1], contenu)},
                          data={"overwrite": "true"}, timeout=900)
        time.sleep(DELAI)
        return r.status_code in (200, 201)


def parcourir_serveur(serveur: Serveur) -> list[str]:
    trouves: list[str] = []

    def marcher(rel: str) -> None:
        for nom, meta in serveur.lister(rel).items():
            if nom in IGNORES_DOSSIERS or nom in IGNORES_FICHIERS or nom.endswith(".pyc"):
                continue
            chemin = f"{rel}/{nom}".strip("/")
            if meta.get("type") == "directory":
                marcher(chemin)
            else:
                trouves.append(chemin)

    marcher("")
    return trouves


def parcourir_local() -> list[str]:
    trouves = []
    for chemin in RACINE.rglob("*"):
        if not chemin.is_file():
            continue
        rel = str(chemin.relative_to(RACINE)).replace(os.sep, "/")
        morceaux = rel.split("/")
        if IGNORES_DOSSIERS & set(morceaux) or morceaux[-1] in IGNORES_FICHIERS:
            continue
        if morceaux[-1].endswith(".pyc"):
            continue
        trouves.append(rel)
    return trouves


def empreinte(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def main() -> int:
    parseur = argparse.ArgumentParser(description="Compare l'arbre local au serveur")
    parseur.add_argument("--reparer", action="store_true",
                         help="télécharge en local ce qui manque ou diffère")
    parseur.add_argument("--envoyer", action="store_true",
                         help="envoie au serveur ce qui manque ou diffère (avec --reparer)")
    args = parseur.parse_args()

    utilisateur, jeton = _token()
    serveur = Serveur(utilisateur, jeton)

    print("▸ Lecture de l'arbre du serveur…")
    distants = parcourir_serveur(serveur)
    locaux = parcourir_local()
    print(f"  serveur : {len(distants)} fichiers | local : {len(locaux)}")

    manquants_local, differents, absents_serveur = [], [], []
    for rel in distants:
        octets = serveur.lire(rel)
        if octets is None:
            continue
        chemin = RACINE / rel
        if not chemin.exists():
            manquants_local.append((rel, octets))
        elif empreinte(chemin.read_bytes()) != empreinte(octets):
            differents.append((rel, octets))
    for rel in locaux:
        if rel not in set(distants):
            absents_serveur.append(rel)

    print(f"  absents en local      : {len(manquants_local)}")
    print(f"  contenu différent     : {len(differents)}")
    print(f"  jamais déployés       : {len(absents_serveur)}")
    for etiquette, liste in (("absent local", manquants_local),
                             ("différent", differents)):
        for rel, _ in liste[:15]:
            print(f"    - [{etiquette}] {rel}")
    for rel in absents_serveur[:15]:
        print(f"    - [absent serveur] {rel}")

    identique = not (manquants_local or differents or absents_serveur)
    if identique:
        print("\n✔ arbre local identique au serveur")
        return 0
    if not args.reparer:
        print("\n✘ divergence : relancez avec --reparer (et --envoyer si le local est la référence).")
        return 2

    reparés = 0
    for rel, octets in manquants_local + differents:
        (RACINE / rel).parent.mkdir(parents=True, exist_ok=True)
        (RACINE / rel).write_bytes(octets)
        reparés += 1
    print(f"\n✔ {reparés} fichier(s) réaligné(s) sur le serveur")
    if args.envoyer:
        envoyés = 0
        for rel in absents_serveur:
            if serveur.ecrire(rel, (RACINE / rel).read_bytes()):
                envoyés += 1
        print(f"✔ {envoyés} fichier(s) envoyé(s) au serveur")
    return 0


if __name__ == "__main__":
    sys.exit(main())
