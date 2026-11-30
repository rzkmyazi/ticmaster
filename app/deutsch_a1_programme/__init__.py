# -*- coding: utf-8 -*-
"""Programme A1 complet — assemblage des sept parties.

Le fondateur a remis le sommaire officiel du cours d'allemand A1 :

      A1(1) : se présenter · alphabet et chiffres · langues et pays ·
              personnes et loisirs · travail et lieu de travail · temps libre ·
              hôtel · plan de la ville · nourriture et restaurant
              + grammaire : pronoms et présent · der/die/das · verbes ·
              négation · prépositions de lieu · pronoms à l'accusatif
      A1(2) : routine · stress au bureau · ordinateur · rendez-vous ·
              saisons et météo · voyages · transports · logement et
              ameublement · santé · excuses
              + grammaire : verbes · prépositions de temps · conjonctions ·
              groupe nominal · indicateurs de lieu · adjectifs

Chaque sous-titre a donné **une leçon complète** : un cours écrit en
plusieurs parties, des tableaux de grammaire, des exemples traduits, du
vocabulaire avec prononciation, des phrases utiles et une douzaine
d'exercices corrigés côté serveur.

Aucune leçon existante n'a été modifiée : ces 31 leçons s'ajoutent à la
suite du niveau A1 (a1-21 → a1-51).
"""
from __future__ import annotations

from . import (
    partie_01,
    partie_02,
    partie_03,
    partie_04,
    partie_05,
    partie_06,
    partie_07,
)

PARTIES = (
    partie_01,
    partie_02,
    partie_03,
    partie_04,
    partie_05,
    partie_06,
    partie_07,
)

#: Les 31 leçons, dans l'ordre du sommaire (ordre 21 à 51).
LECONS = [lecon for partie in PARTIES for lecon in partie.LECONS]

#: Le découpage du sommaire, pour la documentation et les tests.
BLOCS = (
    {"titre": "A1(1) — thèmes", "cles": [f"a1-{i:02d}" for i in range(21, 30)]},
    {"titre": "A1(1) — grammaire", "cles": [f"a1-{i:02d}" for i in range(30, 36)]},
    {"titre": "A1(2) — thèmes", "cles": [f"a1-{i:02d}" for i in range(36, 46)]},
    {"titre": "A1(2) — grammaire", "cles": [f"a1-{i:02d}" for i in range(46, 52)]},
)


def verifier() -> list[str]:
    """Contrôles de cohérence exécutés au chargement et par les tests.

    Une leçon incomplète doit se voir immédiatement, pas en production.
    """
    problemes: list[str] = []
    cles = set()
    for lecon in LECONS:
        cle = lecon.get("cle", "?")
        if cle in cles:
            problemes.append(f"{cle} : clé en double")
        cles.add(cle)
        for champ in ("titre", "objectif", "explication", "cours",
                      "vocabulaire", "phrases", "exercices"):
            if not lecon.get(champ):
                problemes.append(f"{cle} : « {champ} » manquant")
        for partie in lecon.get("cours") or []:
            if not partie.get("titre"):
                problemes.append(f"{cle} : une partie de cours sans titre")
            if not (partie.get("paragraphes") or partie.get("exemples")
                    or partie.get("puces") or partie.get("tableau")):
                problemes.append(f"{cle} : partie de cours vide")
        for mot in lecon.get("vocabulaire") or []:
            if len(mot) != 3:
                problemes.append(f"{cle} : mot sans prononciation ({mot[0]!r})")
        for exercice in lecon.get("exercices") or []:
            genre = exercice.get("type")
            if genre not in ("qcm", "traduction", "complete"):
                problemes.append(f"{cle} : type d'exercice inconnu ({genre!r})")
            elif genre == "qcm":
                choix = exercice.get("choix") or []
                bonne = exercice.get("bonne")
                if len(choix) < 2 or not isinstance(bonne, int) or not 0 <= bonne < len(choix):
                    problemes.append(f"{cle} : QCM mal formé ({exercice.get('question')!r})")
            elif not exercice.get("reponses"):
                problemes.append(f"{cle} : exercice sans réponse acceptée")
    return problemes


assert not verifier(), "programme A1 incohérent : " + " ; ".join(verifier())
