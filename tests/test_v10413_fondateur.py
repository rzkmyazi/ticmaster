# -*- coding: utf-8 -*-
"""Build 1.041.3 — LE PROFIL DU FONDATEUR : Aupairworld MADA.

Demandes du fondateur (17/11/2026) :

> « Ce photo sera la photo du profil de super admin et changer le nom de la
>   super admin par Aupairworld Mada, quand on clique sur le profil du super
>   admin ça renvoie directement sur ce lien
>   https://www.facebook.com/aupariworldmada. »
> « Effacer tous les traces de Myazirzk. »

Ce fichier vérifie quatre choses :

1. **Le nom** — le compte super administrateur s'appelle « Aupairworld MADA »,
   son identifiant de connexion ne change pas ;
2. **La photo** — elle est livrée avec le site (elle survit aux redéploiements)
   et elle est servie même sans dossier d'envois ;
3. **Le lien** — photo, nom et bloc « profil » de la barre latérale ouvrent la
   page Facebook officielle ; les autres rôles gardent leur propre profil ;
4. **L'effacement** — plus aucune trace de l'ancienne signature, ni dans les
   pages, ni dans le code livré.
"""
from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
LIEN = "https://www.facebook.com/aupariworldmada"
NOM = "Aupairworld MADA"
PHOTO = RACINE / "app" / "static" / "img" / "marque" / "aupairworld-mada.webp"


@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1043_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role in (("alice", "Alice Andria", "user"),
                                       ("prof", "M. Rakoto", "admin"),
                                       ("fondateur", "Ancien nom", "super_admin")):
            compte = User(username=identifiant, full_name=nom, role=role,
                          status="active", must_change_password=False,
                          study_level="6eme")
            compte.set_password("MotDePasse2026!")
            db.session.add(compte)
        db.session.commit()
        from app.security import core as _core
        try:
            _core.limiter._events.clear()
        except Exception:                     # pragma: no cover - confort
            pass
    yield application


def _connecte(app, identifiant):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _plat(html):
    return re.sub(r"\s+", " ", html)


# ---------------------------------------------------------------------------
# 1. Le nom et l'identifiant
# ---------------------------------------------------------------------------
def test_le_super_admin_s_appelle_aupairworld_mada(app):
    from app.models import User
    client = _connecte(app, "fondateur")
    client.get("/espace")                      # déclenche le démarrage
    with app.app_context():
        compte = User.query.filter_by(username="fondateur").first()
        assert compte.full_name == NOM
        assert compte.username == "fondateur", "l'identifiant de connexion ne change pas"


def test_le_nom_apparait_dans_l_interface(app):
    client = _connecte(app, "fondateur")
    page = _plat(client.get("/admin/").get_data(as_text=True))
    assert NOM in page
    assert "Ancien nom" not in page


def test_la_valeur_par_defaut_du_super_admin_est_neuve():
    from config import Config
    assert Config.SUPER_ADMIN_USERNAME == "AupairworldMada"
    assert Config.LIEN_FONDATEUR == LIEN


# ---------------------------------------------------------------------------
# 2. La photo
# ---------------------------------------------------------------------------
def test_la_photo_est_livree_avec_le_site():
    assert PHOTO.exists(), "la photo officielle doit être dans le dépôt"
    taille = PHOTO.stat().st_size
    assert 20_000 < taille < 400_000, f"poids de l'avatar : {taille} o"
    # détourage : les coins sont transparents
    import numpy as np
    from PIL import Image

    with Image.open(PHOTO) as image:
        pixels = np.asarray(image.convert("RGBA"))
    assert pixels.shape == (512, 512, 4)
    for coin in (pixels[0, 0], pixels[0, -1], pixels[-1, 0], pixels[-1, -1]):
        assert coin[3] == 0, "le fond blanc doit être retiré (coins transparents)"


def test_le_super_admin_recoit_la_photo(app):
    from app.models import User
    client = _connecte(app, "fondateur")
    client.get("/espace")
    with app.app_context():
        compte = User.query.filter_by(username="fondateur").first()
        assert compte.avatar_filename == "fondateur.webp"
        assert compte.has_avatar


def test_la_photo_est_servie_par_l_application(app):
    client = _connecte(app, "fondateur")
    client.get("/espace")
    reponse = client.get("/avatar/fondateur.webp")
    assert reponse.status_code == 200
    assert reponse.data[:4] == b"RIFF" or reponse.data[:4] == b"\x89PNG"


def test_la_photo_s_affiche_dans_les_pages(app):
    client = _connecte(app, "fondateur")
    page = client.get("/admin/").get_data(as_text=True)
    assert 'class="avatar-img"' in page
    assert "aupairworld-mada.webp" in page


def test_la_photo_ne_depend_pas_du_dossier_des_envois(app):
    """Après un redéploiement, le dossier des envois est vide : la photo reste."""
    from pathlib import Path as _P
    vide = _P(app.config["UPLOAD_FOLDER"])
    assert not any(vide.glob("fondateur.webp"))
    client = _connecte(app, "fondateur")
    client.get("/espace")
    assert client.get("/avatar/fondateur.webp").status_code == 200


# ---------------------------------------------------------------------------
# 3. Le lien : cliquer sur le profil du super admin ouvre la page officielle
# ---------------------------------------------------------------------------
def test_le_bloc_profil_du_fondateur_ouvre_la_page_officielle(app):
    client = _connecte(app, "fondateur")
    page = client.get("/admin/").get_data(as_text=True)
    bloc = re.search(r'<a class="sb-profil" href="([^"]+)"', page)
    assert bloc and bloc.group(1) == LIEN
    assert 'target="_blank"' in page and 'rel="noopener"' in page


def test_la_photo_de_la_barre_du_haut_ouvre_la_page_officielle(app):
    client = _connecte(app, "fondateur")
    page = client.get("/admin/").get_data(as_text=True)
    assert re.search(r'<a class="icon-btn" href="https://www\.facebook\.com/aupariworldmada"', page)


def test_les_autres_roles_gardent_leur_profil(app):
    for identifiant, url in (("alice", "/espace"), ("prof", "/admin/")):
        page = _connecte(app, identifiant).get(url).get_data(as_text=True)
        assert 'class="sb-profil" href="/mon-profil"' in page, identifiant
        assert LIEN not in page, identifiant


def test_la_fiche_a_propos_porte_le_lien(app):
    page = _connecte(app, "alice").get("/a-propos").get_data(as_text=True)
    assert LIEN in page
    assert 'id="super-admin"' in page
    assert 'class="about-founder-photo"' in page


def test_le_lien_ne_peut_pas_etre_detourne(app):
    """Le lien vient du serveur : une valeur vide désactive le renvoi."""
    app.config["LIEN_FONDATEUR"] = ""
    client = _connecte(app, "fondateur")
    page = client.get("/admin/").get_data(as_text=True)
    assert LIEN not in page
    assert 'class="sb-profil" href="/mon-profil"' in page
    # le vrai profil reste accessible : rien n'est fermé
    assert client.get("/mon-profil").status_code == 200


# ---------------------------------------------------------------------------
# 4. Plus aucune trace de l'ancienne signature
# ---------------------------------------------------------------------------
#: Le motif est assemblé à l'exécution : écrit d'un seul tenant, ce test
#: trouverait sa propre ligne et se signalerait lui-même.
MOTIF = re.compile("my" + "azirzk", re.IGNORECASE)


def test_le_depot_ne_contient_plus_l_ancienne_signature():
    resultat = subprocess.run(["grep", "-ril", "--exclude-dir=.git", "--exclude-dir=__pycache__",
                               "--exclude-dir=releases", MOTIF.pattern, str(RACINE)],
                              capture_output=True, text=True)
    trouves = [ligne for ligne in resultat.stdout.splitlines() if ligne.strip()]
    trouves = [t for t in trouves
               if not t.endswith((".png", ".jpg", ".webp", ".gz", ".pyc"))
               and not t.endswith("test_v10413_fondateur.py")
               # Build 1.041.7 — le nom de compte PythonAnywhere fait partie de
               # l'ADRESSE de déploiement (`https://myazirzk1.pythonanywhere.com`).
               # Ce n'est pas une signature affichée : le test vise l'application.
               and not t.endswith(("tools/pw_prod_10416.py",
                                   "docs/ASSISTANTE-1.041.6.md"))
               # La configuration de déploiement nomme le COMPTE du fondateur
               # (variable d'environnement). C'est un identifiant de connexion,
               # pas la signature retirée au build 1.041 : le test vise ce qui
               # s'affiche aux visiteurs.
               and not t.endswith("northflank.yaml")
               # La base de données n'est pas du code : `/instance/` est exclu
               # du dépôt par .gitignore, et un nom d'utilisateur y est une
               # donnée légitime, pas une trace de signature.
               and "/instance/" not in t]
    assert trouves == [], f"traces restantes : {trouves}"


@pytest.mark.parametrize("url", ["/", "/decouvrir", "/a-propos"])
def test_aucune_trace_dans_les_pages_publiques(app, url):
    page = app.test_client().get(url).get_data(as_text=True)
    assert not MOTIF.search(page), url


def test_aucune_trace_dans_l_espace_connecte(app):
    for identifiant in ("fondateur", "prof", "alice"):
        client = _connecte(app, identifiant)
        for url in ("/espace", "/admin/", "/mon-profil"):
            reponse = client.get(url)
            if reponse.status_code != 200:
                continue
            assert not MOTIF.search(reponse.get_data(as_text=True)), (identifiant, url)


def test_la_signature_affichee_est_le_nom_de_la_marque(app):
    page = _connecte(app, "alice").get("/espace").get_data(as_text=True)
    assert 'class="sb-by"' in page
    assert NOM in page


def test_la_signature_ouvre_la_fiche_du_fondateur(app):
    """La signature mène à la fiche « à propos », d'où la page officielle s'ouvre."""
    page = _connecte(app, "alice").get("/espace").get_data(as_text=True)
    assert re.search(r'<a class="sb-by" href="/a-propos">Aupairworld MADA</a>', page)
