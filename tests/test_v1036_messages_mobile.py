# -*- coding: utf-8 -*-
"""Build 1.036.0 — le champ d'écriture reste visible, et tout se défile.

Demande du fondateur (15/11/2026) :

> « Dans l'onglet Message on ne voit pas la case d'écriture pour le message et
>   on ne peut pas scroller vers le bas. Je veux que tu corriges ce bug. Je veux
>   qu'on peut aussi scroller au début pour voir à qui on peut envoyer un
>   message. »

Ce que ces tests protègent :

1. **Le composeur est dans le flux.** Sur téléphone, il n'est plus `fixed` à
   une distance devinée du bas : il est le dernier enfant de la colonne et
   occupe donc toujours la place qui reste, juste au-dessus des onglets.
   C'est ce qui garantit qu'il est visible quelle que soit la hauteur de
   l'en-tête (bandeau événementiel, barre d'adresse, encoche).
2. **Un seul défilement.** Le document ne défile plus sur la page messagerie :
   c'est le fil qui défile (jusqu'au dernier message) et la liste des
   conversations qui défile (jusqu'au dernier contact).
3. **On peut revenir choisir un destinataire.** Le bouton retour de la
   conversation est libellé « Conversations », blanc sur le bandeau bleu, et
   visible dès 301 px de large.
4. **Aucune régression au bureau** : au-delà de 900 px, la mise en page
   d'origine (deux colonnes, liste à gauche) est intacte.
"""

from __future__ import annotations

import re
import tempfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
CSS = RACINE / "app" / "static" / "css" / "app.css"
JS = RACINE / "app" / "static" / "js" / "chat.js"
GABARIT = RACINE / "app" / "templates" / "user" / "messages.html"


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
@pytest.fixture()
def app():
    """Application de test sur une base SQLite temporaire (jamais la production)."""
    from app import create_app
    from app.extensions import db
    from app.models import User

    dossier = tempfile.mkdtemp(prefix="tm1036_")
    application = create_app("testing")
    application.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{dossier}/test.db"
    application.config["UPLOAD_FOLDER"] = f"{dossier}/uploads"
    with application.app_context():
        db.drop_all()
        db.create_all()
        for identifiant, nom, role in (("miora", "Miora", "user"),
                                       ("fanja", "Fanja", "user"),
                                       ("prof", "Prof", "admin")):
            personne = User(username=identifiant, full_name=nom,
                            email=f"{identifiant}@t.local", role=role,
                            status="active", must_change_password=False)
            personne.set_password("MotDePasse2026!")
            db.session.add(personne)
        db.session.commit()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(autouse=True)
def _limiteur_vide():
    from app.security.core import limiter
    limiter._events.clear()
    yield
    limiter._events.clear()


def _connecte(app, identifiant="miora"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
    client.post("/auth/connexion", data={"csrf_token": jeton, "identifier": identifiant,
                                         "password": "MotDePasse2026!"})
    return client


def _bloc_mobile(css: str) -> str:
    """Le bloc `@media (max-width: 900px)` de la messagerie (section 49.8)."""
    depart = css.index("49.8 TÉLÉPHONE")
    fin = css.index("@media (max-width: 300px)", depart)
    return css[depart:fin]


def _regle(bloc: str, selecteur: str) -> str:
    """Corps de la règle CSS correspondant exactement au sélecteur demandé."""
    motif = re.escape(selecteur) + r"\s*\{([^}]*)\}"
    trouve = re.search(motif, bloc)
    assert trouve, f"règle absente : {selecteur}"
    return trouve.group(1)


# ---------------------------------------------------------------------------
# 1. Le composeur est dans le flux, plus jamais hors de l'écran
# ---------------------------------------------------------------------------
def test_le_composeur_mobile_n_est_plus_fixe():
    bloc = _bloc_mobile(CSS.read_text(encoding="utf-8"))
    corps = _regle(bloc, ".mz--fil .mz-composer")
    assert "position: static" in corps
    # Aucune distance « devinée » ne doit subsister sur le composeur mobile.
    assert "bottom: auto" in corps
    assert "left: auto" in corps
    assert "right: auto" in corps
    assert not re.search(r"bottom:\s*calc", corps)


def test_le_fil_et_le_composeur_partagent_une_colonne_flexible():
    bloc = _bloc_mobile(CSS.read_text(encoding="utf-8"))
    chat = _regle(bloc, ".mz--fil .mz-chat")
    assert "display: flex" in chat
    assert "flex-direction: column" in chat
    assert "min-height: 0" in chat
    fil = _regle(bloc, ".mz--fil .mz-thread")
    assert "flex: 1 1 auto" in fil


def test_le_document_ne_defile_plus_sur_la_page_messagerie():
    bloc = _bloc_mobile(CSS.read_text(encoding="utf-8"))
    corps = _regle(bloc, "body.page-messages")
    assert "overflow: hidden" in corps
    assert "var(--mz-vh" in corps


def test_la_barre_d_onglets_est_mesuree_pas_devinee():
    script = JS.read_text(encoding="utf-8")
    assert "mesurerEcran" in script
    assert "--mz-tabs-h" in script
    assert "--mz-vh" in script
    assert "visualViewport" in script


# ---------------------------------------------------------------------------
# 2. Tout se défile : le fil jusqu'au dernier message, la liste jusqu'au
#    dernier destinataire
# ---------------------------------------------------------------------------
def test_le_fil_defile_jusqu_au_dernier_message():
    css = CSS.read_text(encoding="utf-8")
    bloc = _bloc_mobile(css)
    assert "overflow-y: auto" in _regle(css[css.index(".mz-thread {"):css.index(".mz-thread {") + 900], ".mz-thread")
    assert "flex: 1 1 auto" in _regle(bloc, ".mz--fil .mz-thread")


def test_la_liste_des_conversations_defile():
    css = CSS.read_text(encoding="utf-8")
    corps = _regle(css[css.index(".mz-rooms {"):css.index(".mz-rooms {") + 200], ".mz-rooms")
    assert "overflow-y: auto" in corps
    assert "flex: 1 1 auto" in corps
    # La liste elle-même ne réserve plus deux fois la hauteur des onglets :
    # c'est `.main` qui s'en charge, sinon les derniers contacts sont coupés.
    bloc = _bloc_mobile(css)
    liste = _regle(bloc, ".mz--liste .mz-list")
    assert "var(--mz-tabs-h, 66px) + 16px" not in liste


def test_le_script_ne_force_plus_une_hauteur_calculee_sur_le_fil():
    script = JS.read_text(encoding="utf-8")
    debut = script.index("function ajusterFil()")
    fonction = script[debut:script.index("function scrollDown()", debut)]
    assert "body.style.maxHeight = \"\"" in fonction
    assert "maxHeight = hauteur" not in fonction


def test_un_redimensionnement_ne_ramene_plus_de_force_en_bas():
    script = JS.read_text(encoding="utf-8")
    assert 'addEventListener("resize", function () { ajusterFil(); if (stickBottom) scrollDown(); });' in script


# ---------------------------------------------------------------------------
# 3. Revenir choisir un destinataire
# ---------------------------------------------------------------------------
def test_le_retour_de_la_conversation_est_libelle():
    gabarit = GABARIT.read_text(encoding="utf-8")
    assert 'class="mz-back-lbl">Conversations<' in gabarit
    assert 'aria-label="Revenir à la liste des conversations"' in gabarit


def test_le_libelle_du_retour_est_visible_sur_un_telephone_de_353_px():
    css = CSS.read_text(encoding="utf-8")
    assert re.search(r"\.mz-back-lbl\s*\{[^}]*display:\s*inline", css)
    # Le seuil qui masque le libellé doit rester sous 353 px (largeur du
    # téléphone du fondateur) sans pour autant descendre sous 300 px.
    seuil = re.search(r"@media \(max-width: (\d+)px\) \{\s*\.mz-back-lbl \{ display: none; \}", css)
    assert seuil, "le seuil de repli du libellé est introuvable"
    assert int(seuil.group(1)) < 353
    assert int(seuil.group(1)) >= 300


def test_le_retour_reste_blanc_sur_le_bandeau_bleu():
    css = CSS.read_text(encoding="utf-8")
    assert "body.page-messages .mz-chat-head .mz-back" in css
    assert re.search(r"body\.page-messages \.mz-chat-head \.mz-back[^{]*\{[^}]*color: #fff", css)


# ---------------------------------------------------------------------------
# 4. La page répond toujours, et le bureau n'a pas bougé
# ---------------------------------------------------------------------------
def test_la_page_messages_affiche_le_libelle_retour(app):
    client = _connecte(app)
    page = client.get("/messages?room=general")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    assert "mz-back-lbl" in html
    assert "Conversations" in html


def test_la_liste_des_conversations_repond(app):
    client = _connecte(app)
    page = client.get("/messages")
    assert page.status_code == 200
    html = page.get_data(as_text=True)
    assert "mz-list" in html and "mz-rooms" in html


def test_l_envoi_de_message_fonctionne_toujours(app):
    client = _connecte(app)
    page = client.get("/messages?room=general").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token" value="([^"]+)"', page)
    entetes = {"X-Requested-With": "XMLHttpRequest"}
    if jeton:
        entetes["X-CSRF-Token"] = jeton.group(1)
    reponse = client.post("/api/messages", data={"room": "general", "body": "Bonjour à tous"},
                          headers=entetes)
    assert reponse.status_code in (200, 201)
    fil = client.get("/api/messages?room=general").get_json()
    assert "Bonjour à tous" in str(fil)


def test_le_bureau_garde_ses_deux_colonnes():
    css = CSS.read_text(encoding="utf-8")
    # Hors du bloc mobile, `.mz-body` est toujours une grille à deux colonnes.
    debut = css.index(".mz-body {")
    corps = css[debut:debut + 400]
    assert "grid" in corps
    assert "minmax(280px" in corps
