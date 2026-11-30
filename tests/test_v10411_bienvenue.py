# -*- coding: utf-8 -*-
"""Build 1.041.1 — LA PAGE DE BIENVENUE SANS SIGNATURE.

Demande du fondateur (17/11/2026) :

> « Effacer Aupairworld MADA sur la message de Bienvenue »

La page `/bienvenue` est l'affiche personnalisée du rôle, affichée juste après
la connexion. Dans les trois affiches (étudiant, professeur, super
administrateur), la signature « Aupairworld MADA » était **peinte dans l'image**,
sur une deuxième ligne sous « TIC MASTER ».

Ce fichier vérifie que :

1. les douze fichiers servis (3 affiches × png/jpg/webp + vignette 720 px) ne
   contiennent plus aucun pixel de la signature dans son ancienne zone ;
2. le reste de l'affiche est intact : logo, pastille du rôle, titre « TIC
   MASTER », illustration, textes, bouton « Continuer » ;
3. la page elle-même ne contient aucune signature, pour aucun rôle.
"""
from __future__ import annotations

import re
import tempfile
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

AFFICHES = ("etudiants", "professeurs", "super-administrateur")

#: Zone de l'ancienne signature, en proportion de l'affiche
#: (x0, x1) mesurés sur chaque fichier pleine taille ; la bande y est commune.
ZONES_X = {
    "etudiants": (0.2514, 0.5647),
    "professeurs": (0.2439, 0.5102),
    "super-administrateur": (0.2153, 0.4644),
}
ZONE_Y = (0.0706, 0.1004)

FICHIERS = [(nom, ext) for nom in AFFICHES
            for ext in (".png", ".jpg", ".webp", "-720.webp")]

PAVE = Path(__file__).resolve().parents[1] / "app" / "static" / "img" / "bienvenue"


@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm10411_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role, niveau in (
            ("root", "Root Fondateur", "super_admin", None),
            ("prof", "M. Rakoto", "admin", None),
            ("alice", "Alice Andria", "user", None),
            ("deA1", "Nina A1", "deutsch", "A1"),
        ):
            compte = User(username=identifiant, full_name=nom,
                          email=f"{identifiant}@t.local", role=role,
                          deutsch_level=niveau, status="active",
                          must_change_password=False, study_level="6eme")
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        from app.security import core as _core
        try:
            _core.limiter._events.clear()
        except Exception:          # pragma: no cover - confort
            pass
    yield application


def _connecte(app, identifiant, mot_de_passe="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton,
                                         "identifier": identifiant,
                                         "password": mot_de_passe})
    return client


# ---------------------------------------------------------------------------
# 1. Les images : plus aucun pixel de signature
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("nom,extension", FICHIERS)
def test_la_signature_a_disparu_de_l_affiche(nom, extension):
    chemin = PAVE / f"{nom}{extension}"
    assert chemin.exists(), chemin
    with Image.open(chemin) as image:
        pixels = np.asarray(image.convert("RGB")).astype(int)
    hauteur, largeur = pixels.shape[:2]
    x0, x1 = ZONES_X[nom]
    zone = pixels[int(ZONE_Y[0] * hauteur):int(ZONE_Y[1] * hauteur),
                  int(x0 * largeur):int(x1 * largeur)]
    clairs = int((zone.min(axis=2) > 105).sum())
    assert clairs == 0, f"{chemin.name} : la signature est encore là ({clairs} px)"


@pytest.mark.parametrize("nom,extension", FICHIERS)
def test_le_titre_et_le_role_sont_intacts(nom, extension):
    """« TIC MASTER » et la pastille du rôle restent : on n'efface que la ligne 2."""
    chemin = PAVE / f"{nom}{extension}"
    with Image.open(chemin) as image:
        pixels = np.asarray(image.convert("RGB")).astype(int)
    hauteur, largeur = pixels.shape[:2]
    # le titre, au-dessus de la bande nettoyée
    titre = pixels[int(0.040 * hauteur):int(0.064 * hauteur),
                   int(0.25 * largeur):int(0.50 * largeur)]
    assert int((titre.min(axis=2) > 150).sum()) > 500, "le titre a été abîmé"
    # la pastille du rôle, à droite : elle contient du texte clair
    role = pixels[int(0.035 * hauteur):int(0.105 * hauteur),
                  int(0.58 * largeur):int(0.94 * largeur)]
    assert int((role.min(axis=2) > 150).sum()) > 500, "la pastille du rôle a été abîmée"


def test_le_reste_de_l_affiche_n_a_pas_ete_ecrase():
    """Le fond reconstruit reste un dégradé, pas un aplat : plusieurs centaines de teintes."""
    with Image.open(PAVE / "etudiants.png") as image:
        pixels = np.asarray(image.convert("RGB")).astype(int)
    hauteur, largeur = pixels.shape[:2]
    bande = pixels[int(0.0706 * hauteur):int(0.1004 * hauteur),
                   int(0.2514 * largeur):int(0.5647 * largeur)]
    teintes = len({tuple(p) for p in bande.reshape(-1, 3)[::7]})
    assert teintes > 100, f"le fond reconstruit est trop plat ({teintes} teintes)"


# ---------------------------------------------------------------------------
# 2. La page elle-même
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant", ["alice", "prof", "root", "deA1"])
def test_la_page_de_bienvenue_n_affiche_aucune_signature(app, identifiant):
    html = _connecte(app, identifiant).get("/bienvenue").get_data(as_text=True)
    assert "Aupairworld Mada" not in html and "by_My" + "azirzk" not in html, identifiant
    assert "Bienvenue" in html, identifiant
    assert "TIC MASTER" in html, identifiant


@pytest.mark.parametrize("identifiant,image", [
    ("alice", "etudiants"),
    ("prof", "professeurs"),
    ("root", "super-administrateur"),
])
def test_chaque_role_recoit_son_affiche(app, identifiant, image):
    html = _connecte(app, identifiant).get("/bienvenue").get_data(as_text=True)
    assert f'data-affiche="{image}"' in html, identifiant


def test_le_bouton_continuer_est_toujours_la(app):
    html = _connecte(app, "alice").get("/bienvenue").get_data(as_text=True)
    assert 'href="/bienvenue/continuer"' in html
    assert "Continuer" in html
    assert 'rel="manifest"' in html
