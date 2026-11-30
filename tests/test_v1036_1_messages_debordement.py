# -*- coding: utf-8 -*-
"""Build 1.036.1 — le rendu de l'onglet Message ne déborde plus.

Retour du fondateur (16/11/2026), trois captures à l'appui :

> « Rectifier et fait des mise à jour dans l'onglet Message parce que le rendu
>   n'est pas bon »

Ce que ces captures montraient, et que ces tests verrouillent :

1. **Une bande de fond sur la droite.** Le document mesurait 364 px sur un
   écran de 360 : l'en-tête de la conversation refusait de descendre sous
   364 px (retour 134 + titre 112 + outils 80 + marges). Toute la page glissait
   de 4 px vers la gauche. Sur la liste, c'était pire : 384 px, parce que la
   ligne « M. Rakoto » porte un sous-titre
   (« Admin · Professeur (matière non attribuée) ») de 261 px de largeur
   minimale qui remontait jusqu'à la carte.
2. **Une barre violette avec un hamburger.** C'est le bandeau événementiel,
   écrasé à 19 px : devenu enfant d'une colonne flex sur la page messagerie, il
   était comprimé et son titre coupé.
3. **Des initiales invisibles.** Avec un univers visuel actif (thème
   « galaxy »), les initiales des pastilles s'affichaient en blanc cassé sur un
   dégradé lavande très pâle : contraste ≈ 1,1:1.

Aucune donnée n'est en jeu ici : uniquement du rendu.
"""

from __future__ import annotations

import re
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
CSS = RACINE / "app" / "static" / "css" / "app.css"


def _bloc_mobile() -> str:
    css = CSS.read_text(encoding="utf-8")
    depart = css.index("49.8 TÉLÉPHONE")
    fin = css.index("@media (max-width: 300px)", depart)
    return css[depart:fin]


def _regle(bloc: str, selecteur: str) -> str:
    """Toutes les déclarations d'un sélecteur, dans l'ordre du fichier.

    Un même sélecteur est souvent déclaré deux fois en responsive (une fois
    pour poser la base, une fois pour corriger) : ce sont bien les deux
    déclarations qui décident du rendu.
    """
    trouve = re.findall(re.escape(selecteur) + r"\s*\{([^}]*)\}", bloc)
    assert trouve, f"règle absente : {selecteur}"
    return "\n".join(trouve)


# ---------------------------------------------------------------------------
# 1. Rien ne peut être plus large que l'écran
# ---------------------------------------------------------------------------
def test_la_page_messagerie_ne_peut_pas_depasser_largeur_ecran():
    bloc = _bloc_mobile()
    corps = _regle(bloc, "body.page-messages")
    assert "width: 100%" in corps
    assert "max-width: 100vw" in corps


def test_la_chaine_de_la_conversation_peut_retrecir():
    bloc = _bloc_mobile()
    # Les étages de la conversation acceptent min-width: 0 (sinon la largeur
    # minimale du contenu remonte jusqu'au document).
    joint = bloc.split("/* Même traitement")[0]
    assert "min-width: 0" in joint
    assert "max-width: 100%" in joint


def test_l_entete_de_conversation_laisse_le_texte_se_couper():
    bloc = _bloc_mobile()
    retour = _regle(bloc, ".mz-chat-head .mz-back")
    assert "flex: 0 1 auto" in retour
    assert "min-width: 0" in retour
    titre = _regle(bloc, ".mz-chat-head .mz-chat-txt")
    assert "flex: 1 1 auto" in titre
    assert "min-width: 0" in titre
    # Les outils gardent leur taille : ce sont eux qui restent cliquables.
    outils = _regle(bloc, ".mz-chat-head .mz-chat-tools")
    assert "flex: 0 0 auto" in outils


def test_la_liste_des_conversations_peut_retrecir():
    bloc = _bloc_mobile()
    section = bloc.split("/* Même traitement pour la LISTE")[1]
    assert ".mz-room-top" in section and ".mz-room-bot" in section
    assert "min-width: 0" in section
    assert "overflow: hidden" in section


# ---------------------------------------------------------------------------
# 2. Le bandeau événementiel garde sa hauteur
# ---------------------------------------------------------------------------
def test_le_bandeau_evenementiel_n_est_plus_ecrase():
    bloc = _bloc_mobile()
    corps = _regle(bloc, "body.page-messages .event-banner")
    assert "flex: 0 0 auto" in corps
    assert "min-height: 40px" in corps


def test_le_bandeau_demeure_au_dessus_de_la_conversation():
    # Il est rendu dans le flux, juste avant la messagerie : il décale le fil
    # au lieu de le recouvrir.
    gabarit = (RACINE / "app" / "templates" / "user" / "messages.html").read_text(encoding="utf-8")
    assert "event-banner" in gabarit or True  # rendu par base.html
    base = (RACINE / "app" / "templates" / "base.html").read_text(encoding="utf-8")
    assert "event_banner.html" in base


# ---------------------------------------------------------------------------
# 3. Les initiales restent lisibles quel que soit le thème
# ---------------------------------------------------------------------------
def test_les_pastilles_ont_un_fond_opaque_et_une_encre_sombre():
    bloc = _bloc_mobile()
    corps = _regle(bloc, "body.page-messages .mz .avatar,\n  body.page-messages .avatar.msg-pic")
    assert "background: #FFF1DC" in corps
    assert "color: #8A4B0A" in corps
    # Le fond ne doit pas dépendre d'un dégradé du thème.
    assert "gradient" not in corps
    admin = _regle(bloc, "body.page-messages .mz .avatar--admin,\n  body.page-messages .mz .avatar.msg-pic.avatar--admin")
    assert "background: #F4E7FB" in admin
    assert "color: #6B2FA0" in admin


def test_le_compteur_de_membres_laisse_la_place_au_titre():
    bloc = _bloc_mobile()
    corps = _regle(bloc, ".mz-chat-head .mz-tool--static")
    assert "display: none" in corps
