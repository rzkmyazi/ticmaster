# -*- coding: utf-8 -*-
"""Petites fabriques de contenu — le programme A2.1.

Tout le contenu du parcours A2.1 est rédigé à la main, en français pour les
explications et en allemand pour les exemples, les dialogues et les questions.
Ces fonctions ne font que **mettre en forme** : elles garantissent qu'une leçon
possède toujours les sept parties exigées (A → G) et qu'un exercice possède
toujours une consigne, des questions et une correction expliquée.

Aucun texte du manuel *Pluspunkt Deutsch – Leben in Deutschland* n'est
reproduit : les situations, les personnages et les phrases sont originaux.
"""
from __future__ import annotations

# ---------------------------------------------------------------------------
# Les seize formats d'exercice exigés par le cahier des charges
# ---------------------------------------------------------------------------
#: (cle, libellé affiché, type de correction, palier)
FORMATS_EXERCICE = (
    ("vocab-de-fr", "Vocabulaire allemand-français", "appariement", "decouverte"),
    ("vocab-fr-de", "Vocabulaire français-allemand", "appariement", "decouverte"),
    ("articles-pluriels", "Articles et pluriels", "qcm", "decouverte"),
    ("conjugaison", "Conjugaison", "complete", "decouverte"),
    ("grammaire", "Grammaire", "qcm", "entrainement"),
    ("completion", "Phrases à compléter", "complete", "entrainement"),
    ("ordre", "Remise en ordre", "ordre", "entrainement"),
    ("traduction-de-fr", "Traduction allemand-français", "traduction", "entrainement"),
    ("traduction-fr-de", "Traduction français-allemand", "traduction", "entrainement"),
    ("comprehension-ecrite", "Compréhension écrite", "qcm", "entrainement"),
    ("comprehension-orale", "Compréhension orale", "dictee", "entrainement"),
    ("dialogue-complet", "Dialogues à compléter", "complete", "consolidation"),
    ("expression-ecrite", "Expression écrite", "redaction", "consolidation"),
    ("expression-orale", "Expression orale", "oral", "consolidation"),
    ("mise-en-situation", "Mise en situation réelle", "situation", "consolidation"),
    ("mini-evaluation", "Mini-évaluation", "evaluation", "consolidation"),
)

#: Libellé des trois paliers.
PALIERS = {
    "decouverte": "A2.1 · Découverte et acquisition",
    "entrainement": "A2.1 · Entraînement",
    "consolidation": "A2.1 · Consolidation",
}

#: Libellé des quatre compétences évaluées.
COMPETENCES = (
    ("HOREN", "HÖREN", "Compréhension orale"),
    ("LESEN", "LESEN", "Compréhension écrite"),
    ("SCHREIBEN", "SCHREIBEN", "Expression écrite"),
    ("SPRECHEN", "SPRECHEN", "Expression orale"),
)


# ---------------------------------------------------------------------------
# Leçon — structure A → G
# ---------------------------------------------------------------------------
def lecon(cle, ordre, minutes, titre_de, titre_fr, objectifs, intro,
          grammaire, vocabulaire, dialogues, prononciation=None,
          erreurs=None, resume="", essentiel=None, expressions=None):
    """Construit une leçon complète (espace LEÇON).

    A. `titre_de` / `titre_fr` / `objectifs` — présentation ;
    B. `intro` — introduction en français ;
    C. `vocabulaire` — tableau allemand / article / pluriel / français / exemple ;
    D. `grammaire` — règles, tableaux, exemples traduits, erreurs fréquentes ;
    E. `dialogues` — au moins deux dialogues originaux ;
    F. `prononciation` + `expressions` ;
    G. `resume` + `essentiel`.

    **Aucun exercice** n'entre dans cette structure.
    """
    return {
        "cle": cle,
        "ordre": ordre,
        "minutes": minutes,
        "titre_de": titre_de,
        "titre_fr": titre_fr,
        "objectifs": list(objectifs),
        "intro": intro,
        "grammaire": list(grammaire),
        "vocabulaire": list(vocabulaire),
        "dialogues": list(dialogues),
        "prononciation": prononciation or [],
        "expressions": list(expressions or []),
        "erreurs": list(erreurs or []),
        "resume": resume,
        "essentiel": list(essentiel or []),
    }


def grammaire(titre, texte, tableau=None, exemples=None, erreurs=None,
              comparaison=None, conseil=None):
    """Un point de grammaire expliqué en français.

    `tableau` : `{"entetes": [...], "lignes": [[...], ...]}`.
    `exemples` : liste de `[allemand, français, remarque]`.
    `erreurs` : liste de `[faux, juste, pourquoi]`.
    """
    return {
        "titre": titre,
        "texte": texte,
        "tableau": tableau,
        "exemples": list(exemples or []),
        "erreurs": list(erreurs or []),
        "comparaison": comparaison,
        "conseil": conseil,
    }


def mot(de, fr, exemple="", exemple_fr="", pluriel=""):
    """Une entrée de vocabulaire : article + pluriel visibles dans `de`."""
    return {"de": de, "fr": fr, "exemple": exemple,
            "exemple_fr": exemple_fr, "pluriel": pluriel}


def dialogue(titre, presentation, lignes, explications=None,
             prononciation=None, situation=None):
    """Un dialogue original : allemand, traduction, vocabulaire, situation."""
    return {
        "titre": titre,
        "presentation": presentation,
        "situation": situation or "",
        "lignes": [{"qui": qui, "de": de, "fr": fr} for qui, de, fr in lignes],
        "explications": list(explications or []),
        "prononciation": list(prononciation or []),
    }


# ---------------------------------------------------------------------------
# Exercice — espace EXERCICE
# ---------------------------------------------------------------------------
def exercice(cle, module_cle, lecon_cle, format_cle, consigne, questions,
             points=None, palier=None):
    """Construit un exercice ; `format_cle` est une clé de FORMATS_EXERCICE."""
    infos = {f[0]: f for f in FORMATS_EXERCICE}.get(format_cle)
    if infos is None:
        raise ValueError(f"Format d'exercice inconnu : {format_cle!r}")
    _, libelle, type_, defaut = infos
    if palier is None:
        palier = defaut
    if points is None:
        points = len(questions) or 1
    return {
        "cle": cle,
        "module_cle": module_cle,
        "lecon_cle": lecon_cle,
        "format": format_cle,
        "libelle": libelle,
        "type": type_,
        "palier": palier,
        "consigne": consigne,
        "questions": list(questions),
        "points": points,
    }


def qcm(q, choix, bonne, explication, aide=""):
    return {"q": q, "type": "qcm", "choix": list(choix), "bonne": int(bonne),
            "explication": explication, "aide": aide}


def vrai_faux(q, bonne, explication):
    return {"q": q, "type": "vrai_faux", "bonne": bool(bonne),
            "explication": explication}


def completion(q, reponses, explication, aide=""):
    return {"q": q, "type": "complete", "reponses": list(reponses),
            "explication": explication, "aide": aide}


def ordre(q, reponses, explication):
    return {"q": q, "type": "ordre", "reponses": list(reponses),
            "explication": explication}


def traduction(q, reponses, explication):
    return {"q": q, "type": "traduction", "reponses": list(reponses),
            "explication": explication}


def appariement(q, couples, explication):
    """`couples` : liste de `[gauche, droite]` ; la correction accepte l'un ou
    l'autre sens et les deux formes d'un mot."""
    return {"q": q, "type": "appariement", "couples": [list(c) for c in couples],
            "explication": explication}


def dictee(q, reponses, explication, aide=""):
    return {"q": q, "type": "dictee", "reponses": list(reponses),
            "explication": explication, "aide": aide}


def production(q, modele, mots_cles, explication, aide=""):
    """Expression libre : correction indicatif par mots-clés + modèle.

    `mots_cles` : liste de `[mot, poids]` ou de mots simples (poids 1).
    """
    return {"q": q, "type": "production", "modele": modele,
            "mots_cles": [list(m) if isinstance(m, (list, tuple)) else [m, 1]
                          for m in mots_cles],
            "explication": explication, "aide": aide}


# ---------------------------------------------------------------------------
# Module (unité ou station)
# ---------------------------------------------------------------------------
def module(cle, numero, genre, titre_de, titre_fr, resume_fr, objectifs,
           grammaire, lecons, exercices, couvre="", evaluations=None):
    return {
        "cle": cle,
        "numero": numero,
        "genre": genre,
        "titre_de": titre_de,
        "titre_fr": titre_fr,
        "resume_fr": resume_fr,
        "objectifs": list(objectifs),
        "grammaire": grammaire,
        "lecons": list(lecons),
        "exercices": list(exercices),
        "couvre": couvre,
        "evaluations": list(evaluations or []),
    }


# ---------------------------------------------------------------------------
# Évaluation
# ---------------------------------------------------------------------------
def evaluation(cle, module_cle, genre, titre, consigne, parties, points=None):
    """Une évaluation découpée par compétence.

    `parties` : liste de `{"competence": "HOREN"|…, "titre": …, "questions": […]}`.
    """
    total = sum(len(p.get("questions", [])) for p in parties) or 1
    return {
        "cle": cle,
        "module_cle": module_cle,
        "genre": genre,
        "titre": titre,
        "consigne": consigne,
        "parties": list(parties),
        "points": points or total,
    }
