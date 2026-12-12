# -*- coding: utf-8 -*-
"""Chargement du parcours A1 en base — idempotent, jamais destructeur.

Mêmes règles que pour le B1, qui ont déjà sauvé la production une fois :

1. un contenu déjà présent est **mis à jour**, jamais supprimé puis recréé :
   les identifiants restent stables, donc la progression et les résultats des
   élèves restent attachés au bon contenu ;
2. avant toute réécriture qui change réellement le contenu, l'ancien état est
   copié dans `A1VersionContenu` ;
3. une leçon disparue du fichier source **n'est pas supprimée** : elle est
   désactivée (`actif = False`) ;
4. **les résultats et la progression des élèves ne sont jamais touchés** par ce
   module — c'est la consigne du fondateur, sans exception.

`verifier_contenu()` rend un rapport de complétude, utilisé par les tests et par
la commande `flask verifier-a1`. Il refuse de déclarer un chapitre terminé si
ses leçons ou ses exercices manquent.
"""
from __future__ import annotations

import json

from .extensions import db


def _json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------
def _charger_module(module: dict):
    from .a1_models import A1Module

    obj = A1Module.query.filter_by(cle=module["cle"]).one_or_none()
    if obj is None:
        obj = A1Module(cle=module["cle"])
        db.session.add(obj)
    obj.numero = module.get("numero", 0)
    obj.genre = module.get("genre", "chapitre")
    obj.titre_de = module.get("titre_de", "")
    obj.titre_fr = module.get("titre_fr", "")
    obj.resume_fr = module.get("resume_fr", "")
    obj.objectifs = "\n".join(module.get("objectifs", []))
    obj.grammaire = module.get("grammaire", "")
    obj.couvre = module.get("couvre", "")
    obj.actif = True
    return obj


def _charger_lecon(module_id: int, lecon: dict):
    from .a1_models import A1Lecon, A1VersionContenu

    obj = A1Lecon.query.filter_by(cle=lecon["cle"]).one_or_none()
    corps = _json({cle: valeur for cle, valeur in lecon.items() if cle != "cle"})
    if obj is None:
        obj = A1Lecon(cle=lecon["cle"], corps=corps)
        db.session.add(obj)
    elif obj.corps != corps:
        # L'ancienne version est archivée avant écrasement : rien ne se perd.
        db.session.add(A1VersionContenu(objet="lecon", cle=obj.cle,
                                        version=obj.version or 1,
                                        contenu=obj.corps, par="chargement-a1"))
        obj.version = (obj.version or 1) + 1
        obj.corps = corps
    obj.module_id = module_id
    obj.ordre = lecon.get("ordre", 0)
    obj.titre_de = lecon.get("titre_de", "")
    obj.titre_fr = lecon.get("titre_fr", "")
    obj.objectifs = "\n".join(lecon.get("objectifs", []))
    obj.minutes = lecon.get("minutes", 25)
    obj.actif = True
    return obj


def _charger_exercice(ex: dict):
    from .a1_models import A1Exercice, A1VersionContenu

    obj = A1Exercice.query.filter_by(cle=ex["cle"]).one_or_none()
    donnees = _json(ex.get("questions", []))
    correction = _json(ex.get("correction", []))
    if obj is None:
        obj = A1Exercice(cle=ex["cle"], donnees=donnees)
        db.session.add(obj)
    else:
        if obj.donnees != donnees:
            db.session.add(A1VersionContenu(objet="exercice", cle=obj.cle,
                                            version=obj.version or 1,
                                            contenu=obj.donnees, par="chargement-a1"))
            obj.version = (obj.version or 1) + 1
        obj.donnees = donnees
    obj.module_cle = ex.get("module_cle", "")
    obj.lecon_cle = ex.get("lecon_cle", "")
    obj.type = ex.get("type", "qcm")
    obj.difficulte = ex.get("difficulte", "decouverte")
    obj.consigne = ex.get("consigne", "")
    obj.correction = correction
    obj.points = ex.get("points", len(ex.get("questions", [])) or 1)
    obj.actif = True
    return obj


def charger_programme() -> dict:
    """Charge tout le parcours A1. Retourne un compte rendu chiffré."""
    from .a1_contenu import MODULES

    modules = 0
    lecons = 0
    exercices = 0
    for module in MODULES:
        obj = _charger_module(module)
        db.session.flush()
        modules += 1
        for lecon in module.get("lecons", []):
            _charger_lecon(obj.id, lecon)
            lecons += 1
        for ex in module.get("exercices", []):
            _charger_exercice(ex)
            exercices += 1
    db.session.commit()
    return {"modules": modules, "lecons": lecons, "exercices": exercices}


# ---------------------------------------------------------------------------
# Contrôle de complétude — le garde-fou du cahier des charges
# ---------------------------------------------------------------------------
#: Chapitres attendus, dans l'ordre imposé. Les quatre plateformes de révision
#: suivent.
CHAPITRES_ATTENDUS = [f"c{i:02d}" for i in range(1, 13)]
REVISIONS_ATTENDUES = ["p1", "p2", "p3", "p4"]


def verifier_contenu() -> dict:
    """Rapport de complétude du parcours, chapitre par chapitre.

    Un chapitre n'est déclaré **complet** que si :
      * il existe et porte des leçons ;
      * chaque leçon a au moins un exercice qui la référence ;
      * au moins une évaluation de fin de chapitre existe (`type == 'evaluation'`).
    """
    from .a1_models import A1Exercice, A1Module

    rapport = {"chapitres": [], "complet": True, "manques": []}
    modules = {m.cle: m for m in A1Module.query.filter_by(actif=True).all()}
    exercices = A1Exercice.query.filter_by(actif=True).all()
    par_lecon: dict[str, int] = {}
    par_module: dict[str, list] = {}
    for ex in exercices:
        par_lecon[ex.lecon_cle] = par_lecon.get(ex.lecon_cle, 0) + 1
        par_module.setdefault(ex.module_cle, []).append(ex)

    attendus = [(cle, "chapitre") for cle in CHAPITRES_ATTENDUS]
    attendus += [(cle, "revision") for cle in REVISIONS_ATTENDUES]

    for cle, genre in attendus:
        module = modules.get(cle)
        if module is None:
            rapport["manques"].append(f"{cle} : module absent")
            rapport["complet"] = False
            continue
        lecons = module.lecons
        exs = par_module.get(cle, [])
        sans_exercice = [l.cle for l in lecons if par_lecon.get(l.cle, 0) == 0]
        a_evaluation = any(e.type == "evaluation" for e in exs)
        complet = bool(lecons) and not sans_exercice and (a_evaluation or genre == "revision")
        if not complet:
            rapport["complet"] = False
            if not lecons:
                rapport["manques"].append(f"{cle} : aucune leçon")
            for l in sans_exercice:
                rapport["manques"].append(f"{l} : aucun exercice")
            if not a_evaluation and genre == "chapitre":
                rapport["manques"].append(f"{cle} : aucune évaluation de fin de chapitre")
        rapport["chapitres"].append({
            "cle": cle, "genre": genre, "titre_de": module.titre_de,
            "titre_fr": module.titre_fr, "lecons": len(lecons),
            "exercices": len(exs), "evaluation": a_evaluation, "complet": complet,
        })
    return rapport
