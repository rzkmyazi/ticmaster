# -*- coding: utf-8 -*-
"""Build 1.031.0 — accessibilité de tout le site (WCAG 2.1 AA).

Sept défauts mesurés en production avec axe-core 4.10.2, un test par défaut :

1. cartes de session terminées délavées par une `opacity` (3,72:1 sur 192 textes) ;
2. `.badge--danger` sans correctif de thème clair (1,55:1) ;
3. raccourci « Ctrl K » à 2,54:1 en thème clair ;
4. champ de fichier de la messagerie sans étiquette ;
5. lien « modifier la leçon » réduit à une icône, sans nom accessible ;
6. `role="tablist"` invalide sur les sessions ;
7. deux titres de niveau 1 sur l'aperçu de bannière.

Plus deux cibles tactiles autonomes sous 24 px (WCAG 2.2, critère 2.5.8).
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from app import create_app

RACINE = Path(__file__).resolve().parents[1]


def _css(nom="app.css") -> str:
    return (RACINE / "app" / "static" / "css" / nom).read_text(encoding="utf-8")


def _gabarit(chemin: str) -> str:
    return (RACINE / "app" / "templates" / chemin).read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. Les cartes de session terminées ne sont plus voilées
# ---------------------------------------------------------------------------
def test_les_cartes_de_session_terminees_ne_sont_plus_delavees():
    css = _css()
    for etat in ("expired", "revoked"):
        bloc = css.split(f".session-card--{etat} {{")[1][:160]
        assert "opacity" not in bloc, (
            f".session-card--{etat} ne doit plus réduire l'opacité : cela fait "
            "tomber tout le texte sous 4,5:1 (WCAG 1.4.3)"
        )
        assert "border-left-color" in bloc, "l'état doit rester signalé"


def test_les_cartes_de_session_gardent_leur_signal_visuel():
    """On ne supprime pas l'information : elle change de support."""
    css = _css()
    assert ".session-card--online { border-left-color: #34d399; }" in css
    assert ".session-card--revoked { border-left-color: #f87171;" in css


# ---------------------------------------------------------------------------
# 2. Toutes les variantes de badge ont un correctif de thème clair
# ---------------------------------------------------------------------------
def test_toutes_les_variantes_de_badge_sont_lisibles_en_theme_clair():
    css = _css()
    variantes = ["badge-success", "badge-warning", "badge-danger", "badge-info",
                 "badge-pink", "badge--danger"]
    for variante in variantes:
        motif = re.compile(
            r'\[data-theme="light"\][^{]*\.' + re.escape(variante) + r'\s*[,{]')
        assert motif.search(css), f".{variante} n'a pas de correctif de thème clair"


def test_le_badge_danger_double_tiret_utilise_une_couleur_lisible():
    css = _css()
    assert '[data-theme="light"]:not([data-event]) .badge--danger { color: #b91c1c; }' in css, \
        "#fca5a5 sur fond crème donne 1,55:1"


# ---------------------------------------------------------------------------
# 3. Le raccourci clavier est lisible en thème clair
# ---------------------------------------------------------------------------
def test_le_raccourci_ctrl_k_a_un_fond_clair_en_theme_clair():
    css = _css()
    assert '[data-theme="light"]:not([data-event]) .cmdk-trigger-kbd {' in css
    bloc = css.split('[data-theme="light"]:not([data-event]) .cmdk-trigger-kbd {')[1][:160]
    assert "background: var(--surface-2)" in bloc
    assert "rgba(2, 8, 23, .35)" not in bloc


# ---------------------------------------------------------------------------
# 4. Le champ de fichier est étiqueté
# ---------------------------------------------------------------------------
def test_le_champ_de_fichier_de_la_messagerie_est_etiquete():
    gabarit = _gabarit("user/messages.html")
    bloc = gabarit.split('id="chat-file"')[1][:220]
    assert "aria-label=" in bloc, (
        "un <input type=file> sans étiquette est annoncé sans nom (WCAG 4.1.2)"
    )


# ---------------------------------------------------------------------------
# 5. Les liens réduits à une icône ont un nom accessible
# ---------------------------------------------------------------------------
def test_le_lien_modifier_la_lecon_a_un_nom_accessible():
    gabarit = _gabarit("admin/module_edit.html")
    index = gabarit.index("admin.lesson_edit")
    bloc = gabarit[index:index + 320]
    assert "aria-label=" in bloc
    assert "Modifier la leçon" in bloc


def test_aucun_lien_ne_contient_une_icone_seule_sans_nom():
    """Balayage de tous les gabarits : un <a> dont le seul contenu est une
    icône doit porter un aria-label ou un title."""
    motif = re.compile(r"<a\b([^>]*)>(.*?)</a>", re.S)
    fautifs = []
    for fichier in (RACINE / "app" / "templates").rglob("*.html"):
        texte = fichier.read_text(encoding="utf-8")
        for m in motif.finditer(texte):
            attrs, corps = m.group(1), m.group(2)
            if "aria-label" in attrs or "title=" in attrs:
                continue
            nu = re.sub(r"\{\{.*?\}\}|\{%.*?%\}|<svg.*?</svg>|\s+", "", corps, flags=re.S)
            if not nu:  # rien d'autre qu'une icône ou une variable
                reste = re.sub(r"\{\{\s*icon\([^}]*\}\}", "", corps).strip()
                reste = re.sub(r"<svg.*?</svg>", "", reste, flags=re.S).strip()
                if not reste:
                    ligne = texte[:m.start()].count("\n") + 1
                    fautifs.append(f"{fichier.relative_to(RACINE)}:{ligne}")
    assert not fautifs, "liens sans nom accessible : " + ", ".join(fautifs)


# ---------------------------------------------------------------------------
# 6. La barre de filtres des sessions n'est plus un faux composant à onglets
# ---------------------------------------------------------------------------
def test_la_barre_de_filtres_des_sessions_est_une_navigation():
    gabarit = _gabarit("admin/sessions.html")
    assert 'role="tablist"' not in gabarit
    assert 'aria-label="Filtrer les sessions"' in gabarit
    assert gabarit.count('aria-current="page"') == 5


def test_les_vraies_barres_d_onglets_sont_intactes():
    """Paramètres et Images ont de vrais onglets (rôle explicite sur les
    enfants) : elles ne doivent pas être touchées."""
    for fichier in ("admin/settings.html", "admin/images.html"):
        assert 'role="tablist"' in _gabarit(fichier), f"{fichier} a perdu ses onglets"
        assert 'role="tab"' in _gabarit(fichier)


# ---------------------------------------------------------------------------
# 7. L'aperçu de bannière ne crée pas un second titre de niveau 1
# ---------------------------------------------------------------------------
def test_l_apercu_de_banniere_passe_en_titre_de_niveau_2():
    gabarit = _gabarit("partials/hero_banner.html")
    assert "{% set niveau_titre = 'h2' if apercu_brouillon else 'h1' %}" in gabarit
    assert "<h1 class=\"hero-title\"" not in gabarit, (
        "le niveau doit être dynamique, sinon l'aperçu ajoute un second h1"
    )


def _hero(titre="Bienvenue"):
    from types import SimpleNamespace as N
    image = N(focus_x=50, focus_y=50, zoom=100, focus_x_mobile=50,
              focus_y_mobile=50, zoom_mobile=100, url="", alt="")
    return N(title=titre, subtitle="", overlay="none", text_position="left",
             height=320, height_mobile=220, text_color="#fff",
             image=image, button_label="", button_url="")


def test_la_page_publique_garde_un_vrai_titre_principal():
    application = create_app("testing")
    with application.app_context():
        gabarit = application.jinja_env.get_template("partials/hero_banner.html")
        # `icon()` est fourni par un processeur de contexte : on le remplace
        # ici par un rendu vide, le test ne portant que sur le niveau du titre.
        rendu = gabarit.render(hero=_hero(), apercu_brouillon=False, icon=lambda *a, **k: "")
        apercu = gabarit.render(hero=_hero(), apercu_brouillon=True, icon=lambda *a, **k: "")

    assert "<h1" in rendu and "Bienvenue" in rendu
    assert "<h1" not in apercu, "l'aperçu ne doit pas ajouter un second titre de niveau 1"
    assert "<h2" in apercu


# ---------------------------------------------------------------------------
# 8. Cibles tactiles autonomes
# ---------------------------------------------------------------------------
def test_le_lien_de_carte_battle_atteint_24_px():
    css = _css()
    bloc = css.split(".battle-card-link {")[1][:200]
    assert "min-height: 24px" in bloc


def test_les_pastilles_de_matiere_atteignent_24_px():
    css = _css()
    bloc = css.split(".subject-title {")[1][:240]
    assert "min-height: 24px" in bloc


def test_le_lien_csv_de_la_bibliotheque_est_une_cible_autonome():
    gabarit = _gabarit("admin/bibliotheque.html")
    assert 'class="link-tap"' in gabarit
    css = _css()
    assert ".link-tap {" in css


def test_les_liens_en_ligne_dans_une_phrase_ne_sont_pas_agrandis():
    """WCAG 2.2 exempte les liens en ligne : les exports de l'emploi du temps
    restent tels quels, sous peine de casser la mise en page pour rien."""
    gabarit = _gabarit("admin/emploi_du_temps.html")
    assert "link-tap" not in gabarit


# ---------------------------------------------------------------------------
# 9. Trois contrastes trouvés au second passage (après correction des premiers)
# ---------------------------------------------------------------------------
def test_les_jours_vides_de_l_emploi_du_temps_ne_sont_plus_delaves():
    css = _css()
    bloc = css.split(".edt-jour--vide {")[1][:160]
    assert "opacity" not in bloc, "l'opacité faisait tomber le titre du jour à 2,86:1"
    assert "border-style: dashed" in bloc


def test_la_pastille_de_notification_active_est_lisible():
    css = _css()
    assert '[data-theme="light"]:not([data-event]) .notif-chip.is-active { color: #3b1d05; }' in css, (
        "texte blanc sur orange clair = 1,23:1"
    )
    assert '[data-theme="light"]:not([data-event]) .notif-chip.is-active { color: #fff; }' not in css


def test_le_libelle_sans_niveau_est_lisible_en_theme_clair():
    css = _css()
    assert '[data-theme="light"]:not([data-event]) .level-chip--warn strong { color: #92400e; }' in css


def test_la_pastille_appareil_mobile_est_lisible_en_theme_clair():
    """Défaut vu uniquement sur Render : l'orange vif n'est pas un lien, il
    échappait donc au correctif appliqué aux liens."""
    css = _css()
    assert '[data-theme="light"]:not([data-event]) .device-chip--mobile { color: var(--texte-accent); }' in css
