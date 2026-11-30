# -*- coding: utf-8 -*-
"""TIC MASTER — build 1.011.0 : barre latérale au style de la vue créative.

La barre latérale de toutes les pages reprend le dessin de la vue créative :
logo manuscrit centré, profil en médaillon rond, sections en petites
capitales, liens arrondis à trait épais, état actif en aplat bordé.

Ces tests protègent trois choses :
1. la structure et l'accessibilité de la nouvelle barre (rôle, cible, ordre) ;
2. la non-régression : **tous** les liens d'origine sont toujours là, pour les
   trois rôles, et les sections restent repliables ;
3. les couleurs ne sont jamais figées en dur dans la barre : elles passent par
   des jetons, sinon les univers visuels (manga, gaming…) seraient écrasés.
"""
from __future__ import annotations

import re
import tempfile

import pytest

from app import create_app
from app.extensions import db
from app.models import User


@pytest.fixture()
def app():
    application = create_app("testing")
    application.config.update(
        SECRET_KEY="test-secret-key",
        PREFERRED_SCHEME="http",
        SERVER_NAME=None,
        WTF_CSRF_ENABLED=False,
        UPLOAD_FOLDER=tempfile.mkdtemp(),
        TZ_OFFSET=3,
    )
    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


# --------------------------------------------------------------------------- #
# Outils
# --------------------------------------------------------------------------- #
def _monde(app):
    """Un élève de plus, sans toucher aux comptes existants."""
    with app.app_context():
        if not User.query.filter_by(username="sb_eleve").first():
            u = User(username="sb_eleve", full_name="Eleve Barre Laterale", role="user",
                     status="active", must_change_password=False)
            u.set_password("MotDePasse2026!")
            db.session.add(u)
            db.session.commit()


def _connexion(app, identifiant, mot_de_passe="MotDePasse2026!"):
    client = app.test_client()
    page = client.get("/auth/connexion").get_data(as_text=True)
    jeton = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', page).group(1)
    client.post(
        "/auth/connexion",
        data={"identifier": identifiant, "password": mot_de_passe, "csrf_token": jeton},
    )
    return client


def _barre(html: str) -> str:
    """Extrait la barre latérale du document."""
    debut = html.find('<aside class="sidebar"')
    fin = html.find("</aside>", debut)
    assert debut != -1 and fin != -1, "barre latérale introuvable"
    return html[debut:fin]


# --------------------------------------------------------------------------- #
# 1. Nouvelle structure
# --------------------------------------------------------------------------- #
def test_la_barre_affiche_le_logo_manuscrit_et_la_signature(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    assert 'class="sb-logo"' in barre, "logo manuscrit absent"
    assert "TIC MASTER</a>" in barre, "le logo doit écrire TIC MASTER en clair"
    assert 'class="sb-by"' in barre and "Aupairworld MADA" in barre


def test_la_barre_affiche_le_profil_en_medaillon(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    assert 'class="sb-profil"' in barre
    assert 'class="sb-avatar"' in barre
    assert 'class="sb-profil-nom"' in barre and "Eleve Barre Laterale" in barre
    assert 'class="sb-profil-role"' in barre


def test_la_deconnexion_reste_un_vrai_formulaire_protege(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    assert 'action="/auth/deconnexion"' in barre
    assert 'name="csrf_token"' in barre, "la déconnexion doit rester protégée par CSRF"
    assert 'class="sb-sortie"' in barre and "Se déconnecter" in barre


def test_lancien_bloc_utilisateur_du_pied_a_disparu_sans_perdre_linformation(app):
    """Le profil est remonté en haut : pas de doublon, pas d'information perdue."""
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))
    assert "user-chip" not in barre
    # le nom apparaît dans le médaillon ; la macro `avatar` le reprend en
    # `title`/`alt` sur l'image pour les lecteurs d'écran — ce n'est pas un doublon visuel
    assert barre.count("Eleve Barre Laterale") <= 2
    assert barre.count('class="sb-profil-nom"') == 1
    assert barre.count('class="sb-profil-role"') == 1


# --------------------------------------------------------------------------- #
# 2. Non-régression : rien n'a été supprimé
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("identifiant, minimum", [("sb_eleve", 12), ("prof", 25)])
def test_tous_les_liens_du_menu_sont_conserves(app, identifiant, minimum):
    _monde(app)
    if identifiant == "prof":
        with app.app_context():
            if not User.query.filter_by(username="prof").first():
                u = User(username="prof", full_name="Prof Test", role="admin",
                         status="active", must_change_password=False)
                u.set_password("MotDePasse2026!")
                db.session.add(u)
                db.session.commit()

    client = _connexion(app, identifiant)
    # /admin redirige en 308 vers /admin/ : on vise directement la bonne URL
    page = client.get("/admin/" if identifiant == "prof" else "/espace").get_data(as_text=True)
    barre = _barre(page)

    assert barre.count('class="nav-link') >= minimum
    assert 'class="nav-section"' in barre
    assert "sidebar-nav" in barre
    # les sections restent repliables et repérables par le script
    assert barre.count("data-nav-toggle") >= 3
    assert 'class="nav-links"' in barre


def test_les_sections_repliables_gardent_leur_structure(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))
    assert barre.count('class="nav-links"') == barre.count("data-nav-toggle")
    assert 'class="nav-title-ic"' in barre and 'class="nav-title-count"' in barre


def test_le_lien_actif_est_toujours_signale(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))
    assert "nav-link is-active" in barre


# --------------------------------------------------------------------------- #
# 3. Thèmes et univers visuels préservés
# --------------------------------------------------------------------------- #
def test_la_barre_ne_fige_aucune_couleur_en_dur_dans_le_gabarit(app):
    """Aucun attribut style avec une couleur : tout passe par les jetons CSS."""
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))
    styles = re.findall(r'style="([^"]*)"', barre)
    couleurs = [s for s in styles if re.search(r"#[0-9a-fA-F]{3,8}|rgb\(", s)]
    assert not couleurs, f"couleur figée dans le gabarit : {couleurs}"


def test_le_css_declare_les_jetons_et_les_deux_themes():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("38. BARRE LATÉRALE"):]
    assert bloc, "le bloc 38 doit exister dans app.css"
    for jeton in ("--sb-fond", "--sb-encre", "--sb-actif-fond", "--sb-actif-trait"):
        assert jeton in bloc, jeton
    # le thème clair reprend le crème et la mandarine, sans toucher aux univers
    assert '[data-theme="light"]:not([data-event]) .sidebar' in bloc
    assert "#fdf8ec" in bloc and "#ffe3c2" in bloc
    # les univers visuels gardent la priorité sur le fond
    assert "var(--sidebar-bg" in bloc


def test_les_polices_sont_embarquees_sans_appel_externe():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    assert "baloo2-latin.woff2" in css and "pacifico-latin.woff2" in css
    assert "fonts.googleapis.com" not in css, "aucun appel à Google Fonts"
    assert Path("app/static/fonts/baloo2-latin.woff2").exists()
    assert Path("app/static/fonts/pacifico-latin.woff2").exists()


# --------------------------------------------------------------------------- #
# 4. Messagerie : la barre des conversations suit le même dessin
# --------------------------------------------------------------------------- #
def test_la_barre_des_conversations_suit_le_meme_dessin(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    page = client.get("/messages").get_data(as_text=True)
    # Build 1.015.0 — la colonne porte désormais plusieurs classes
    # (`msgx-card msgx-side chat-side`) : on vérifie le jeton, pas la chaîne.
    # Build 1.034.0 — la colonne de gauche s'appelle désormais `mz-list`.
    assert "mz-list" in page
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("38.8 Barre latérale de la messagerie"):]
    assert ".chat-room.is-active" in bloc


# --------------------------------------------------------------------------- #
# 5. Décorations (build 1.012.0)
# --------------------------------------------------------------------------- #
def test_la_barre_porte_des_decorations_dessinees(app):
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    assert 'id="sbd-chien"' in barre and 'id="sbd-etoile"' in barre
    assert 'class="sb-mascotte"' in barre
    assert 'class="sb-gribouillis"' in barre
    assert "sb-deco--trame" in barre and "sb-deco--spirale" in barre


def test_les_decorations_sont_muettes_pour_les_lecteurs_ecran(app):
    """Aucune décoration ne doit être annoncée ni intercepter le clic."""
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    for bloc in re.findall(r'<span class="(sb-deco[^"]*|sb-mascotte|sb-gribouillis)"([^>]*)>', barre):
        assert 'aria-hidden="true"' in bloc[1], f"décoration non masquée : {bloc}"


def test_les_decorations_ne_captent_pas_le_clic():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("39. DÉCORATIONS DE LA BARRE LATÉRALE"):]
    assert "pointer-events: none" in bloc
    assert "prefers-reduced-motion" in bloc, "les animations doivent se couper si demandé"


def test_le_pied_de_barre_reste_lisible_par_dessus_la_navigation():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("39. DÉCORATIONS DE LA BARRE LATÉRALE"):]
    # sans fond, la liste qui défile passerait derrière la mascotte
    assert "background: var(--sb-fond)" in bloc


# --------------------------------------------------------------------------- #
# 6. Sections en cartes créatives (build 1.013.0)
# --------------------------------------------------------------------------- #
def test_chaque_section_du_menu_est_une_carte(app):
    """« Mon espace », « Compétition », « Suivi », « Communauté », « Mon compte »
    doivent être des cartes arrondies, comme dans la vue créative."""
    _monde(app)
    client = _connexion(app, "sb_eleve")
    barre = _barre(client.get("/espace").get_data(as_text=True))

    sections = re.findall(r'<div class="nav-section">', barre)
    assert len(sections) >= 5, f"5 sections attendues pour un élève, vu {len(sections)}"
    # chaque section a son titre et sa pastille
    titres = re.findall(r'<span class="nav-title-txt">([^<]+)</span>', barre)
    for attendu in ("Mon espace", "Compétition", "Suivi", "Communauté", "Mon compte"):
        assert attendu in titres, f"section « {attendu} » absente : {titres}"


def test_les_sections_sont_dessinees_en_cartes_et_non_en_petites_capitales():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("40. SECTIONS DU MENU EN CARTES CRÉATIVES"):]
    assert bloc, "le bloc 40 doit exister"
    assert ".sidebar-nav .nav-section" in bloc
    assert "border: 2px solid var(--sb-carte-trait)" in bloc, "la carte doit avoir un trait épais"
    assert "border-radius: 16px" in bloc
    # le libellé reprend sa casse naturelle, plus de majuscules espacées
    assert "text-transform: none" in bloc
    assert "letter-spacing: .01em" in bloc


def test_les_libelles_longs_ne_sont_plus_tronques():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("40.6 Libellés longs"):]
    assert "white-space: normal" in bloc
    assert "text-overflow: clip" in bloc


def test_la_pastille_du_titre_est_un_carre_arrondi_a_trait_epais():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("40. SECTIONS DU MENU EN CARTES CRÉATIVES"):]
    assert ".nav-title-ic" in bloc
    assert "border-radius: 9px" in bloc
    assert "26px" in bloc


def test_les_cartes_existent_dans_les_deux_themes():
    from pathlib import Path

    css = Path("app/static/css/app.css").read_text(encoding="utf-8")
    bloc = css[css.find("40. SECTIONS DU MENU EN CARTES CRÉATIVES"):]
    assert '[data-theme="light"]:not([data-event]) .sidebar' in bloc
    assert "--sb-carte: #fffdf7" in bloc, "cartes crème en thème clair"
    # et le thème sombre garde sa carte propre (dérivée du thème)
    assert "--sb-carte: var(--surface-2)" in css
