# -*- coding: utf-8 -*-
"""Battle Allemagne — la banque de questions du parcours « Aller en Allemagne ».

Build 1.039.0 — le Battle se divise en deux arènes :

* **Battle Étudiants** : la banque historique (`Question` + `Option` en base,
  rattachées à un exercice publié d'une matière) — inchangée.
* **Battle Allemagne** : les questions viennent des exercices du module
  d'allemand (`app/deutsch.py`) : langue A1/A2/B1 et parcours Au Pair.

Pourquoi un module à part ? Les exercices d'allemand ne sont pas des lignes
`Question` en base : ils vivent dans le contenu éditorial. Sans ce module, le
pool du Battle ne les verrait jamais. On ne duplique rien en base : chaque
question porte un jeton stable ``<clé de leçon>:<index d'exercice>`` (par
exemple ``a1-11:0``), et la correction reste côté serveur — le navigateur ne
reçoit jamais la bonne réponse avant d'avoir répondu.

Seuls les exercices à choix multiples (au moins deux propositions) peuvent
devenir une question de battle : un exercice à saisie libre n'a pas
d'options à cliquer.
"""
from __future__ import annotations

import random

from . import deutsch

#: Nombre de questions d'une battle (règle commune aux deux arènes).
BATTLE_QUESTIONS = 5


def _normaliser(texte: str) -> str:
    return " ".join(str(texte or "").split()).strip().lower()


def _construire() -> list[dict]:
    """Construit la banque à partir des leçons, sans doublon de question."""
    questions: list[dict] = []
    deja_vues: set[str] = set()
    for lecon in deutsch.lecons_ordonnees():
        for index, exercice in enumerate(lecon.get("exercices") or []):
            if exercice.get("type") != "qcm":
                continue
            choix = [str(texte).strip() for texte in (exercice.get("choix") or [])]
            if len(choix) < 2 or any(not choix for choix in choix):
                continue
            bonne = exercice.get("bonne")
            if not isinstance(bonne, int) or not 0 <= bonne < len(choix):
                continue
            texte = " ".join(str(exercice.get("question") or "").split())
            if not texte:
                continue
            signature = _normaliser(texte)
            if signature in deja_vues:      # même question dans deux leçons
                continue
            deja_vues.add(signature)
            questions.append({
                "token": f"{lecon['cle']}:{index}",
                "text": texte,
                "options": choix,
                "correct": bonne,
                "explanation": str(exercice.get("explication") or ""),
                "lecon": lecon["titre"],
                "lecon_cle": lecon["cle"],
                "niveau": lecon["niveau"],
            })
    return questions


#: Banque complète, dans l'ordre du programme.
QUESTIONS: list[dict] = _construire()
PAR_TOKEN: dict[str, dict] = {question["token"]: question for question in QUESTIONS}

#: Identifiants d'options envoyés au navigateur. Ils sont fabriqués à partir
#: du rang de la question : deux questions n'ont jamais le même identifiant,
#: donc une réponse tardive ne peut pas être prise pour celle de la question
#: suivante. La valeur de départ est au-dessus des identifiants de la base
#: (qui restent petits) pour qu'aucune confusion ne soit possible.
BASE_OPTION = 1_000_000
ORDRE = {question["token"]: rang for rang, question in enumerate(QUESTIONS, start=1)}


def option_ids(item: dict) -> list[int]:
    """Identifiants des propositions d'une question, dans l'ordre affiché."""
    base = BASE_OPTION + ORDRE[item["token"]] * 10
    return [base + index for index in range(len(item["options"]))]


def identifiant_correct(item: dict) -> int:
    return BASE_OPTION + ORDRE[item["token"]] * 10 + item["correct"]

#: Les niveaux proposés dans l'arène, dans l'ordre d'affichage.
NIVEAUX = tuple(deutsch.NIVEAUX)


def niveaux_disponibles() -> list[dict]:
    """Niveaux jouables avec le nombre de questions réellement disponible."""
    compte = {}
    for question in QUESTIONS:
        compte[question["niveau"]] = compte.get(question["niveau"], 0) + 1
    return [
        {"cle": niveau["cle"], "nom": niveau["nom"], "couleur": niveau["couleur"],
         "questions": compte.get(niveau["cle"], 0),
         "jouable": compte.get(niveau["cle"], 0) >= BATTLE_QUESTIONS,
         "resume": niveau.get("resume", "")}
        for niveau in NIVEAUX
    ]


def par_niveau(niveau: str = "") -> list[dict]:
    """Questions d'un niveau (toutes si `niveau` est vide ou inconnu)."""
    if not niveau:
        return list(QUESTIONS)
    return [question for question in QUESTIONS if question["niveau"] == niveau]


def par_token(token: str):
    return PAR_TOKEN.get((token or "").strip())


def question(joueurs: int = BATTLE_QUESTIONS, niveau: str = "", rng=None) -> list[dict]:
    """Tire `joueurs` questions au hasard — la sélection reste côté serveur."""
    disponibles = par_niveau(niveau)
    if len(disponibles) < joueurs:
        return []
    generateur = rng or random
    return generateur.sample(disponibles, joueurs)


def compter(niveau: str = "") -> int:
    return len(par_niveau(niveau))


def resume() -> dict:
    """Chiffres affichés sur la page d'accueil de l'arène."""
    return {
        "total": len(QUESTIONS),
        "lecons": len({question["lecon_cle"] for question in QUESTIONS}),
        "niveaux": len([n for n in niveaux_disponibles() if n["jouable"]]),
    }


# Sanity check au chargement : une banque mal formée doit se voir tout de suite.
assert len(PAR_TOKEN) == len(QUESTIONS), "jeton de question en doublon"
assert len(QUESTIONS) >= BATTLE_QUESTIONS, "banque Allemagne insuffisante"
for _q in QUESTIONS:
    assert 0 <= _q["correct"] < len(_q["options"]), _q["token"]
    assert len(set(_q["options"])) == len(_q["options"]), _q["token"]
