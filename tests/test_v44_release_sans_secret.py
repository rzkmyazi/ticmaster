# -*- coding: utf-8 -*-
"""Build 1.020.0 — aucune release ne doit contenir de secret.

L'archive de release est publiée à une URL **publique** (`/static/releases/…`)
et sert de source de déploiement à Render. Le 10/11/2026, l'ajout de
`.env.local` (chaîne de connexion Neon) a montré que l'ancienne commande
`tar --exclude=.env` **ne l'excluait pas** : le mot de passe de la base aurait
été publié. `tools/construire_release.sh` corrige cela et **relit** l'archive
avant de la livrer.

Ces tests vérifient les deux faces : l'archive propre est acceptée, et une
archive contenant un secret est refusée (et supprimée).
"""
from __future__ import annotations

import subprocess
import tarfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
SCRIPT = RACINE / "tools" / "construire_release.sh"
RELEASES = RACINE / "app" / "static" / "releases"


@pytest.fixture()
def nom_archive():
    """Nom d'archive jetable, nettoyé à la fin."""
    noms = []

    def fabriquer(etiquette: str) -> str:
        nom = f"v36b-test-{etiquette}"
        noms.append(RELEASES / f"ticmaster-{nom}.tar.gz")
        return nom

    yield fabriquer
    for chemin in noms:
        chemin.unlink(missing_ok=True)


def _lancer(nom: str) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(SCRIPT), nom], cwd=RACINE,
                          capture_output=True, text=True, timeout=120)


def test_l_archive_ne_contient_aucun_fichier_d_environnement(nom_archive):
    nom = nom_archive("propre")
    resultat = _lancer(nom)
    assert resultat.returncode == 0, resultat.stderr

    archive = RELEASES / f"ticmaster-{nom}.tar.gz"
    assert archive.exists()
    with tarfile.open(archive) as tar:
        noms = tar.getnames()
    environnement = [n for n in noms if "/.env" in n or n.startswith("./.env")]
    # Seul `.env.example` (sans aucune valeur) est autorisé.
    assert environnement == ["./.env.example"], environnement


def test_l_archive_ne_contient_ni_base_ni_sauvegarde_locale(nom_archive):
    nom = nom_archive("sansinstance")
    assert _lancer(nom).returncode == 0
    archive = RELEASES / f"ticmaster-{nom}.tar.gz"
    with tarfile.open(archive) as tar:
        noms = tar.getnames()
    assert not [n for n in noms if n.startswith("./instance")], "base locale ou sauvegardes"
    assert not [n for n in noms if n.endswith(".db")], "fichier SQLite"
    assert "./.neon" not in noms, "identifiants de projet Neon"


def test_un_secret_glisse_dans_l_archive_est_refuse(nom_archive):
    """Le garde-fou doit refuser **et** supprimer l'archive fautive."""
    nom = nom_archive("piege")
    fichier_piege = RACINE / "piege_secret_test.py"
    # Le faux secret est assemblé à l'exécution : écrit en clair, il serait
    # lui-même présent dans ce fichier de test… donc dans l'archive, et le
    # garde-fou le détecterait à juste titre (l'archive contient les tests).
    prefixe = "np" + "g_"
    aleatoire = "abc" + "defghijklmnopqrstuvwxyz"
    faux_mot_de_passe = prefixe + aleatoire
    hote = "ep-test-1234.eu-central-1.aws." + "neon.tech"
    # Même précaution pour le gabarit : le préfixe est assemblé ici aussi, sinon
    # ce fichier de test déclencherait le garde-fou qu'il est censé tester.
    gabarit = "postgres" + "ql://neondb_owner:{}@{}/neondb"
    fichier_piege.write_text(
        'URL = "' + gabarit.format(faux_mot_de_passe, hote) + '"\n',
        encoding="utf-8",
    )
    try:
        resultat = _lancer(nom)
        assert resultat.returncode == 1, "une archive contenant un secret doit être refusée"
        assert "REFUS" in resultat.stderr
        # le script ne doit pas laisser d'archive piégée derrière lui
        assert not (RELEASES / f"ticmaster-{nom}.tar.gz").exists()
        # et le secret ne doit jamais être recraché en clair dans le terminal
        assert faux_mot_de_passe not in resultat.stderr, "le secret ne doit jamais être réaffiché"
    finally:
        fichier_piege.unlink(missing_ok=True)


def test_le_script_existe_et_est_executable():
    assert SCRIPT.exists()
    assert SCRIPT.stat().st_mode & 0o111, "le script doit être exécutable"


def test_l_archive_publiee_ne_contient_aucun_secret():
    """L'angle mort du 12/11/2026 : les tests ci-dessus contrôlaient le
    *script*, pas l'archive réellement téléversée. Une archive fabriquée à la
    main a publié `.env` (SECRET_KEY, mot de passe fondateur), `.env.local`
    (chaîne Neon) et 18 sauvegardes de la base réelle sur une URL publique.

    On contrôle donc l'artefact lui-même. Absent (instance Render construite
    depuis l'archive), le test est simplement ignoré.
    """
    archives = sorted(RELEASES.glob("ticmaster-v36b*.tar.gz"),
                      key=lambda p: p.stat().st_mtime)
    if not archives:
        pytest.skip("aucune archive de release sur cette instance")
    derniere = archives[-1]
    with tarfile.open(derniere) as tar:
        noms = tar.getnames()
    fautifs = [n for n in noms
               if (n.startswith("./.env") and n != "./.env.example")
               or n.startswith("./instance")
               or n.startswith("./.pytest_cache")
               or n.startswith("./.neon")]
    assert fautifs == [], f"{derniere.name} publie des fichiers privés : {fautifs[:5]}"
