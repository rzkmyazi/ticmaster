# -*- coding: utf-8 -*-
"""Calcul des notes d'examen blanc — Goethe B1 et telc B1.

La différence essentielle entre les deux examens tient dans **une seule
règle**, et c'est celle que ce module applique sans exception :

* **Goethe** : quatre modules indépendants, 100 points chacun, 60 = réussi.
  Aucune compensation possible. Un module raté reste raté, même si les trois
  autres sont parfaits.
* **telc** : 300 points, mais deux **parties** seulement — l'écrit (225) et
  l'oral (75). Il faut 60 % dans chacune : 135 et 45. À l'intérieur de
  l'écrit, en revanche, les sous-tests se compensent : un excellent Lesen
  peut sauver un Schreiben faible.

Aucun chiffre n'est saisi à la main : tout est calculé à partir des points
accordés module par module.
"""
from __future__ import annotations

import json

from .b1_contenu import examen_goethe, examen_telc

EXAMENS = {
    "goethe-b1": examen_goethe.EXAMEN,
    "telc-b1": examen_telc.EXAMEN,
}

#: Ordre d'affichage des modules/parties.
ORDRE = ["lesen", "sprachbausteine", "hoeren", "schreiben", "sprechen"]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
#: Traduction des prédicats officiels. Le libellé allemand est celui qui fait
#: foi (c'est lui qui figure sur le certificat) ; le français est une aide.
#: On indexe sur le **code allemand**, jamais sur la position dans la liste :
#: un seuil ajouté ou reordonné ne peut donc pas décaler les traductions.
_PREDICATS_FR = {
    "sehr gut": "très bien",
    "gut": "bien",
    "befriedigend": "satisfaisant",
    "ausreichend": "suffisant — réussi",
    "nicht bestanden": "non réussi",
}


def _predicat(seuils: list, points: float) -> tuple[str, str]:
    """Rend (libellé allemand, traduction française) du prédicat atteint."""
    for seuil, de, fr in seuils:
        if points >= seuil:
            # On préfère notre table ; à défaut, le français du fichier de
            # contenu ; en dernier recours, le libellé allemand tel quel.
            return de, _PREDICATS_FR.get(de) or fr
    return "nicht bestanden", _PREDICATS_FR["nicht bestanden"]


def _predicat_goethe(points: int) -> tuple[str, str]:
    return _predicat(examen_goethe.BAREME["predicats"], points)


def _note_telc(total: float) -> tuple[str, str]:
    return _predicat(examen_telc.BAREME["notes"], total)


def bareme_du(cle: str) -> dict:
    if cle not in EXAMENS:
        raise KeyError(cle)
    return EXAMENS[cle]["bareme"]


# ---------------------------------------------------------------------------
# Goethe — quatre modules, pas de compensation
# ---------------------------------------------------------------------------
def noter_goethe(points: dict) -> dict:
    """`points` : {"lesen": 24, "hoeren": 30, "schreiben": 40, "sprechen": 0}

    Les valeurs peuvent être des items bruts (Lesen, Hören : sur 30) ou des
    points déjà convertis (Schreiben, Sprechen : sur 100). On normalise tout
    sur 100 avant de juger.
    """
    detail = []
    reussis = 0
    total = 0

    for cle in ("lesen", "hoeren", "schreiben", "sprechen"):
        brut = int(points.get(cle) or 0)
        # Lesen et Hören : 30 items → ×3,33, arrondi, plafonné à 100.
        if cle in ("lesen", "hoeren"):
            sur100 = min(100, round(brut * 3.33))
            brut_affiche = f"{brut}/30 items"
        else:
            sur100 = max(0, min(100, brut))
            brut_affiche = f"{sur100}/100 points"

        reussi = sur100 >= 60
        de, fr = _predicat_goethe(sur100)
        if reussi:
            reussis += 1
        total += sur100

        detail.append({
            "cle": cle,
            "nom": cle.upper(),
            "brut": brut_affiche,
            "points": sur100,
            "sur": 100,
            "reussi": reussi,
            "predicat_de": de,
            "predicat_fr": fr,
        })

    return {
        "examen": "goethe-b1",
        "detail": detail,
        "modules_reussis": reussis,
        "modules_total": 4,
        "moyenne": round(total / 4) if detail else 0,
        "reussi": reussis == 4,
        "regle_fr": (
            "Les quatre modules doivent être réussis séparément. "
            "Aucune compensation n'est possible."
        ),
    }


# ---------------------------------------------------------------------------
# telc — écrit et oral, chacun à 60 %
# ---------------------------------------------------------------------------
def noter_telc(points: dict) -> dict:
    """`points` : points bruts par sous-test, dans leur barème officiel.

    lesen : /75 · sprachbausteine : /30 · hoeren : /75 · schreiben : /45
    sprechen : /75 (oral), parfois détaillé en teil1/teil2/teil3.
    """
    b = examen_telc.BAREME
    detail = []

    # Chaque sous-test a son plafond (75, 30, 75, 45). Deux cas se présentent :
    #
    # * un sous-test dépasse son plafond → on écrête à son maximum et l'excédent
    #   est reversé sur les sous-tests qui ont encore de la place, sans jamais
    #   dépasser 225 au total ;
    # * tous les sous-tests sont dans leur plafond → rien n'est touché.
    #
    # Une simple troncature perdrait des points réellement acquis ; une
    # répartition proportionnelle rabaisserait des saisies parfaitement
    # normales. On fait donc l'un et l'autre seulement quand c'est justifié.
    maxima = (("lesen", 75.0), ("sprachbausteine", 30.0),
              ("hoeren", 75.0), ("schreiben", 45.0))
    valeurs = {cle: max(0.0, float(points.get(cle) or 0)) for cle, _ in maxima}

    excedent = 0.0
    for cle, maximum in maxima:
        if valeurs[cle] > maximum:
            excedent += valeurs[cle] - maximum
            valeurs[cle] = maximum
    if excedent > 0:
        # Reverser l'excédent là où il reste de la place, au prorata du trou.
        while excedent > 1e-9:
            trous = {cle: maximum - valeurs[cle]
                     for cle, maximum in maxima if valeurs[cle] < maximum}
            if not trous:
                break
            total_trous = sum(trous.values())
            verse = 0.0
            for cle, trou in trous.items():
                part = min(trou, excedent * trou / total_trous)
                valeurs[cle] += part
                verse += part
            excedent -= verse
            if verse <= 1e-9:
                break

    ecrit = 0.0
    for cle, maximum in maxima:
        brut = min(maximum, valeurs[cle])
        ecrit += brut
        detail.append({
            "cle": cle,
            "nom": next((d["nom"] for d in b["detail_ecrit"] if d["cle"] == cle), cle),
            "points": round(brut, 1),
            "sur": int(maximum),
            "part": round(100 * brut / maximum) if maximum else 0,
            # Pas de « réussi / non réussi » par sous-test : le seuil telc
            # porte sur le TOTAL de l'écrit, pas sur chaque épreuve. Afficher
            # un verdict ici laisserait croire à un échec là où il n'y en a pas.
            "reussi": None,
        })

    oral_brut = max(0, min(75, float(points.get("sprechen") or 0)))

    ecrit_reussi = ecrit >= b["seuil_ecrit"]
    oral_reussi = oral_brut >= b["seuil_oral"]
    reussi = ecrit_reussi and oral_reussi

    total = ecrit + oral_brut
    if reussi:
        note_de, note_fr = _note_telc(total)
    else:
        note_de, note_fr = "nicht bestanden", "non réussi"

    ecart = ""
    if not ecrit_reussi and not oral_reussi:
        ecart = "L'écrit et l'oral sont tous deux sous le seuil."
    elif not ecrit_reussi:
        ecart = (f"Il manque {b['seuil_ecrit'] - ecrit:.0f} point(s) à l'écrit — "
                 f"un très bon oral ne compense pas.")
    elif not oral_reussi:
        ecart = (f"Il manque {b['seuil_oral'] - oral_brut:.0f} point(s) à l'oral — "
                 f"un très bon écrit ne compense pas.")

    return {
        "examen": "telc-b1",
        "detail": detail,
        "ecrit": ecrit,
        "ecrit_sur": b["ecrit_max"],
        "ecrit_seuil": b["seuil_ecrit"],
        "ecrit_reussi": ecrit_reussi,
        "oral": oral_brut,
        "oral_sur": b["oral_max"],
        "oral_seuil": b["seuil_oral"],
        "oral_reussi": oral_reussi,
        "total": total,
        "total_sur": b["points_max"],
        "note_de": note_de,
        "note_fr": note_fr,
        "reussi": reussi,
        "ecart_fr": ecart,
        "regle_fr": b["regle_fr"],
    }


def noter(cle: str, points: dict) -> dict:
    """Point d'entrée unique : choisit la bonne règle selon l'examen."""
    if cle == "goethe-b1":
        return noter_goethe(points)
    if cle == "telc-b1":
        return noter_telc(points)
    raise KeyError(cle)


# ---------------------------------------------------------------------------
# Lecture des parties d'examen pour l'affichage
# ---------------------------------------------------------------------------
def parties_interactives(examen: dict) -> list[dict]:
    """Liste les parties où l'apprenant répond à des questions fermées.

    Lesen et Hören des deux examens : ce sont les seules parties corrigeables
    automatiquement. Schreiben et Sprechen passent par une grille humaine —
    la plateforme ne prétend pas noter une rédaction libre.
    """
    blocs = []
    for section in ("lesen", "hoeren"):
        contenu = examen.get(section) or {}
        for i, partie in enumerate(contenu.get("parties") or []):
            questions = partie.get("questions") or []
            if not questions:
                continue
            blocs.append({
                "section": section,
                "index": i,
                "cle": f"{examen['cle']}-{section}-{i + 1}",
                "titre_de": partie.get("titre_de", ""),
                "titre_fr": partie.get("titre_fr", ""),
                "consigne": partie.get("consigne_fr", ""),
                "texte": partie.get("texte"),
                "rubriques": partie.get("rubriques"),
                "annonces": partie.get("annonces"),
                "audio": partie.get("audio"),
                "duree_secondes": partie.get("duree_secondes", 0),
                "ecoutes": partie.get("ecoutes", 1),
                "transcription": partie.get("transcription") or [],
                "questions": questions,
                "nb": len(questions),
            })
    return blocs


def annonces_du_bloc(bloc: dict) -> dict:
    """Indexe les annonces d'une partie telc Lesen Teil 3 : « a » → texte.

    Le corrigé y est une lettre ; sans ce dictionnaire, on afficherait « a »
    au lieu de l'annonce que cette lettre désigne.
    """
    return {str(a.get("cle", "")).lower(): a.get("texte", "")
            for a in (bloc.get("annonces") or [])}


def charger_tentatives(user_id: int, cle: str, limite: int = 20) -> list:
    """Les passations d'examen d'une personne, la plus récente d'abord."""
    from .b1_models import B1ExamenTentative
    return (B1ExamenTentative.query
            .filter_by(user_id=user_id, examen_cle=cle)
            .order_by(B1ExamenTentative.fait_le.desc())
            .limit(limite).all())


def enregistrer_tentative(user_id: int, cle: str, points: dict) -> "B1ExamenTentative":
    """Corrige, calcule et conserve la passation. Une ligne par tentative."""
    from .b1_models import B1ExamenTentative
    from .extensions import db
    from .models import utcnow

    bilan = noter(cle, points)
    # La note doit dire quelque chose de plus que « réussi / non réussi »,
    # sinon l'historique affiche deux fois la même information. En cas
    # d'échec, on écrit donc ce qui manque, en clair.
    if cle == "goethe-b1":
        note = (bilan.get("note_fr")
                if bilan.get("reussi")
                else f"{bilan['modules_reussis']}/4 modules réussis")
    else:
        note = bilan.get("note_fr") or ""
        if not bilan.get("reussi") and bilan.get("ecart_fr"):
            # Cette phrase est stockée dans `note` (String(40)). Un message
            # détaillé peut la dépasser — PostgreSQL refuserait l'INSERT et la
            # tentative serait perdue. On enregistre donc un libellé court, et
            # le détail complet reste dans `bilan` (Text, sans limite).
            note = "non réussi"
    ligne = B1ExamenTentative(
        user_id=user_id,
        examen_cle=cle,
        points=json.dumps(points, ensure_ascii=False),
        bilan=json.dumps(bilan, ensure_ascii=False, default=str),
        note=note,
        reussi=bool(bilan["reussi"]),
        fait_le=utcnow(),
    )
    db.session.add(ligne)
    db.session.commit()
    return ligne
