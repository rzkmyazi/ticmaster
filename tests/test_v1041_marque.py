# -*- coding: utf-8 -*-
"""Build 1.041.0 — LA MARQUE : « Deutsch by Aupairworld MADA » et l'accueil sans signature.

Décision du fondateur (17/11/2026) :

> « Les étudiants qui ont le rôle d'étudiant Deutsch : ce sera Deutsch by
>   Aupairworld MADA, mais pas TIC Aupairworld MADA. Dans la page d'accueil (login et
>   à-propos), effacer tous les By Aupairworld Mada. »

Ce fichier vérifie les deux promesses, et surtout la troisième, implicite :
**les autres rôles ne perdent rien**. Un élève, un professeur, un administrateur
et le super administrateur continuent de voir « TIC MASTER · Aupairworld MADA »
là où ils le voyaient avant.
"""
from __future__ import annotations

import re
import tempfile

import pytest

MARQUE = "Deutsch by Aupairworld MADA"
NOM_ASSISTANTE = "Aupairworld Mada"
PAGES_PUBLIQUES = ("/", "/auth/connexion", "/a-propos", "/decouvrir")


def _sans_assistante(html: str) -> str:
    """Le HTML privé du widget de l'assistante.

    Build 1.041.6 — le fondateur a nommé l'assistante « Aupairworld Mada » et
    veut qu'elle réponde sur toutes les pages. Ce nom est **son identité**, pas
    une signature de marque : il ne doit donc pas compter comme une atteinte à
    « Deutsch by Aupairworld MADA » (qui reste la seule marque du site pour un
    étudiant Deutsch, dans la barre, le pied et les métadonnées).
    """
    from html.parser import HTMLParser

    class _SansWidget(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False)
            self.morceaux, self.profondeur = [], 0

        def handle_starttag(self, tag, attrs):
            attributs = " ".join(f"{c}={v or ''}" for c, v in attrs)
            if self.profondeur:
                self.profondeur += 1
            elif "data-assistante" in attributs:
                self.profondeur = 1
            else:
                self.morceaux.append(self.get_starttag_text() or "")

        def handle_startendtag(self, tag, attrs):
            if not self.profondeur:
                self.morceaux.append(self.get_starttag_text() or "")

        def handle_endtag(self, tag):
            if self.profondeur:
                self.profondeur -= 1
            else:
                self.morceaux.append(f"</{tag}>")

        def handle_data(self, data):
            if not self.profondeur:
                self.morceaux.append(data)

        def handle_entityref(self, name):
            if not self.profondeur:
                self.morceaux.append(f"&{name};")

        def handle_charref(self, name):
            if not self.profondeur:
                self.morceaux.append(f"&#{name};")

    parseur = _SansWidget()
    parseur.feed(html)
    return "".join(parseur.morceaux)


@pytest.fixture()
def app():
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1041_")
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
            ("deB2", "Klaus B2", "deutsch", "B2"),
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
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": mot_de_passe})
    return client


def _page(client, url):
    return client.get(url).get_data(as_text=True)


def _titre(html):
    trouve = re.search(r"<title>(.*?)</title>", html, re.S)
    return re.sub(r"\s+", " ", trouve.group(1)).strip() if trouve else ""


# ---------------------------------------------------------------------------
# 1. Accueil, connexion, à-propos : plus aucune signature « Aupairworld MADA »
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("url", PAGES_PUBLIQUES)
def test_aucune_signature_sur_les_pages_publiques(app, url):
    html = _page(app.test_client(), url)
    assert "Aupairworld Mada" not in html and "by_My" + "azirzk" not in html, url
    assert "TIC MASTER" in html, url


def test_l_a_propos_ne_garde_ni_signe_ni_lien_d_auteur(app):
    html = _page(app.test_client(), "/a-propos")
    assert "Aupairworld Mada" not in html and "by_My" + "azirzk" not in html
    assert "conçu et développé par" not in html
    assert "À propos —" in _titre(html)


def test_la_carte_de_connexion_n_affiche_plus_de_signature(app):
    html = _page(app.test_client(), "/auth/connexion")
    assert "Bienvenue sur" in html and "TIC MASTER" in html
    assert "Aupairworld Mada" not in html and "by_My" + "azirzk" not in html


# ---------------------------------------------------------------------------
# 2. Étudiant Deutsch : la marque « Deutsch by Aupairworld MADA »
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("url", ["/allemagne/espace", "/allemagne/cours",
                                 "/allemagne/evaluations", "/allemagne/progression",
                                 "/battle/allemagne", "/cours"])
def test_l_etudiant_deutsch_ne_voit_que_sa_marque(app, url):
    html = _page(_connecte(app, "deA1"), url)
    assert MARQUE in html, url            # la marque apparaît (barre latérale + pied)
    assert "TIC MASTER" not in html, url  # jamais celle du site
    # 1.041.6 : le nom de l'assistante est son identité, pas une signature.
    hors_widget = _sans_assistante(html)
    assert NOM_ASSISTANTE not in hors_widget, url
    assert "by_My" + "azirzk" not in html, url


def test_la_marque_deutsch_est_dans_la_barre_et_le_pied(app):
    html = _page(_connecte(app, "deA1"), "/allemagne/espace")
    assert 'class="sb-logo sb-logo--de"' in html
    assert ">Deutsch<span" in html                    # le drapeau suit le nom
    assert 'class="sb-by sb-by--de"' in html
    assert f"© 2026 {MARQUE}" in html or MARQUE in html


def test_la_marque_suit_le_niveau_de_l_etudiant(app):
    """Un B2 voit la même marque : ce n'est pas une marque « par niveau »."""
    for identifiant in ("deA1", "deB2"):
        html = _page(_connecte(app, identifiant), "/allemagne/espace")
        assert MARQUE in html and "TIC MASTER" not in html, identifiant


def test_le_manifeste_de_l_espace_deutsch_porte_la_marque(app):
    client = _connecte(app, "deA1")
    html = _page(client, "/allemagne/espace")
    assert "/allemagne/manifest.webmanifest" in html
    reponse = client.get("/allemagne/manifest.webmanifest")
    assert reponse.status_code == 200
    assert "application/manifest+json" in reponse.headers["Content-Type"]
    import json
    donnees = json.loads(reponse.get_data(as_text=True))
    assert donnees["name"] == MARQUE
    assert donnees["short_name"] == "Deutsch"
    assert donnees["start_url"].endswith("/allemagne/espace")


def test_le_manifeste_du_site_reste_inchange(app):
    import json
    client = app.test_client()
    donnees = json.loads(client.get("/manifest.webmanifest").get_data(as_text=True))
    assert donnees["short_name"] == "TIC MASTER"


def test_les_meta_de_l_etudiant_deutsch_sont_a_sa_marque(app):
    html = _page(_connecte(app, "deA1"), "/allemagne/espace")
    assert f'<meta property="og:site_name" content="{MARQUE}">' in html
    assert NOM_ASSISTANTE not in _sans_assistante(html) and "by_My" + "azirzk" not in html


# ---------------------------------------------------------------------------
# 3. Les autres rôles ne perdent rien
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("identifiant,url", [("alice", "/espace"),
                                             ("alice", "/actualites"),
                                             ("prof", "/admin/"),
                                             ("root", "/admin/")])
def test_les_autres_roles_gardent_leur_marque(app, identifiant, url):
    html = _page(_connecte(app, identifiant), url)
    assert "TIC MASTER" in html, url
    assert "Aupairworld MADA" in html, url
    assert MARQUE not in html, url


def test_le_site_public_garde_son_nom(app):
    """La page publique garde TIC MASTER : on a retiré la signature, pas le nom."""
    accueil = _page(app.test_client(), "/")
    assert 'class="lm-brand">TIC MASTER</span>' in accueil
    # l'en-tête public (masqué sur la photo d'accueil) garde son nom composé
    decouvrir = _page(app.test_client(), "/decouvrir")
    assert "TIC<span>MASTER</span>" in decouvrir


# ---------------------------------------------------------------------------
# 4. La photo de connexion ne porte plus la signature
# ---------------------------------------------------------------------------
def test_la_photo_de_connexion_ne_porte_plus_la_signature():
    """La signature était peinte dans les photos : elle a été retirée."""
    import numpy as np
    from PIL import Image
    from pathlib import Path

    racine = Path(__file__).resolve().parents[1] / "app" / "static" / "img" / "login"
    portraits = [("connexion.webp", (95, 150, 196, 470)),
                 ("connexion-640.webp", (69, 113, 147, 352)),
                 ("connexion-480.webp", (51, 85, 110, 264))]
    for nom, (y0, y1, x0, x1) in portraits:
        with Image.open(racine / nom) as image:
            pixels = np.asarray(image.convert("RGB")).astype(int)
        bloc = pixels[y0:y1, x0:x1]
        clairs = int((bloc.min(axis=2) > 170).sum())
        assert clairs < 40, f"{nom} : la signature est encore là ({clairs} px)"


def test_le_bloc_du_bas_ne_garde_que_le_nom_du_site():
    """En bas à droite, « TIC MASTER » reste ; « Aupairworld MADA » disparaît."""
    import numpy as np
    from PIL import Image
    from pathlib import Path

    chemin = Path(__file__).resolve().parents[1] / "app" / "static" / "img" / "login" / "connexion.webp"
    with Image.open(chemin) as image:
        pixels = np.asarray(image.convert("RGB")).astype(int)
    # zone cyan de l'ancienne signature, sous le nom du site
    bloc = pixels[1752:1832, 598:818]
    cyan = int(((bloc[:, :, 1] > 140) & (bloc[:, :, 2] > 170)
                & (bloc[:, :, 0] < 130)).sum())
    assert cyan < 40, f"la signature cyan du bas est encore là ({cyan} px)"
