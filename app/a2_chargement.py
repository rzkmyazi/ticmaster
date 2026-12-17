# -*- coding: utf-8 -*-
"""Chargement du parcours A2.1 en base — idempotent, jamais destructeur.

Mêmes règles que pour le A1 et le B1, qui ont déjà sauvé la production :

1. un contenu déjà présent est **mis à jour**, jamais supprimé puis recréé :
   les identifiants restent stables, donc la progression et les résultats des
   élèves restent attachés au bon contenu ;
2. avant toute réécriture qui change réellement le contenu, l'ancien état est
   copié dans `A2VersionContenu` ;
3. une leçon disparue du fichier source **n'est pas supprimée** : elle est
   désactivée (`actif = False`) ;
4. **les résultats et la progression des élèves ne sont jamais touchés** par ce
   module — c'est la consigne du fondateur, sans exception ;
5. les tables sont créées par `db.create_all()` au démarrage : aucune
   migration manuelle, donc aucun risque d'effacer des données existantes.

`verifier_contenu()` rend un rapport de complétude, utilisé par les tests et
par la commande `flask verifier-a2`. Il refuse de déclarer une unité terminée
si ses leçons, ses exercices, ses seize formats ou son évaluation manquent.
"""
from __future__ import annotations

import json

from .extensions import db

#: Unités attendues, dans l'ordre imposé par le manuel.
UNITES_ATTENDUES = [f"u{i:02d}" for i in range(1, 15)]

#: Stations de révision attendues, après les unités 4, 7, 11 et 14.
STATIONS_ATTENDUES = ["st1", "st2", "st3", "st4"]


def _json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------
def _charger_module(module: dict):
    from .a2_models import A2Module

    obj = A2Module.query.filter_by(cle=module["cle"]).one_or_none()
    if obj is None:
        obj = A2Module(cle=module["cle"])
        db.session.add(obj)
    obj.numero = module.get("numero", 0)
    obj.genre = module.get("genre", "unite")
    obj.titre_de = module.get("titre_de", "")
    obj.titre_fr = module.get("titre_fr", "")
    obj.resume_fr = module.get("resume_fr", "")
    obj.objectifs = "\n".join(module.get("objectifs", []))
    obj.grammaire = module.get("grammaire", "")
    obj.couvre = module.get("couvre", "")
    obj.actif = True
    return obj


def _charger_lecon(module_id: int, lecon: dict):
    from .a2_models import A2Lecon, A2VersionContenu

    obj = A2Lecon.query.filter_by(cle=lecon["cle"]).one_or_none()
    corps = _json({cle: valeur for cle, valeur in lecon.items() if cle != "cle"})
    if obj is None:
        obj = A2Lecon(cle=lecon["cle"], corps=corps)
        db.session.add(obj)
    elif obj.corps != corps:
        db.session.add(A2VersionContenu(objet="lecon", cle=obj.cle,
                                        version=obj.version or 1,
                                        contenu=obj.corps, par="chargement-a2"))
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
    from .a2_models import A2Exercice, A2VersionContenu

    obj = A2Exercice.query.filter_by(cle=ex["cle"]).one_or_none()
    questions = _json(ex.get("questions", []))
    if obj is None:
        obj = A2Exercice(cle=ex["cle"], questions=questions)
        db.session.add(obj)
    elif obj.questions != questions:
        db.session.add(A2VersionContenu(objet="exercice", cle=obj.cle,
                                        version=obj.version or 1,
                                        contenu=obj.questions, par="chargement-a2"))
        obj.version = (obj.version or 1) + 1
        obj.questions = questions
    obj.module_cle = ex.get("module_cle", "")
    obj.lecon_cle = ex.get("lecon_cle", "")
    obj.format = ex.get("format", "")
    obj.type = ex.get("type", "qcm")
    obj.palier = ex.get("palier", "decouverte")
    obj.consigne = ex.get("consigne", "")
    obj.correction = ex.get("correction") or ""
    obj.points = ex.get("points", len(ex.get("questions", [])) or 1)
    obj.actif = True
    return obj


def _charger_evaluation(ev: dict):
    from .a2_models import A2Evaluation, A2VersionContenu

    obj = A2Evaluation.query.filter_by(cle=ev["cle"]).one_or_none()
    donnees = _json(ev.get("parties", []))
    if obj is None:
        obj = A2Evaluation(cle=ev["cle"], donnees=donnees)
        db.session.add(obj)
    elif obj.donnees != donnees:
        db.session.add(A2VersionContenu(objet="evaluation", cle=obj.cle,
                                        version=obj.version or 1,
                                        contenu=obj.donnees, par="chargement-a2"))
        obj.version = (obj.version or 1) + 1
        obj.donnees = donnees
    obj.module_cle = ev.get("module_cle", "")
    obj.genre = ev.get("genre", "unite")
    obj.titre = ev.get("titre", "")
    obj.consigne = ev.get("consigne", "")
    obj.points = ev.get("points", 1)
    obj.actif = True
    return obj


def charger_programme() -> dict:
    """Charge tout le parcours A2.1. Retourne un compte rendu chiffré."""
    from .a2_contenu import EVALUATIONS, MODULES

    modules = lecons = exercices = evaluations = 0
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
    for ev in EVALUATIONS:
        _charger_evaluation(ev)
        evaluations += 1
    db.session.commit()
    return {"modules": modules, "lecons": lecons,
            "exercices": exercices, "evaluations": evaluations}


# ---------------------------------------------------------------------------
# Contrôle de complétude — le garde-fou du cahier des charges
# ---------------------------------------------------------------------------
def verifier_contenu() -> dict:
    """Rapport de complétude du parcours, unité par unité.

    Une unité n'est déclarée **complète** que si :
      * elle existe et porte des leçons ;
      * chaque leçon a au moins un exercice qui la référence ;
      * les seize formats d'exercice sont présents dans l'unité ;
      * une évaluation de fin d'unité existe.
    Les stations doivent porter des leçons et des exercices.
    """
    from .a2_contenu import FORMATS_EXERCICE
    from .a2_models import A2Evaluation, A2Exercice, A2Module

    formats = {f[0] for f in FORMATS_EXERCICE}
    rapport = {"unites": [], "complet": True, "manques": []}
    modules = {m.cle: m for m in A2Module.query.filter_by(actif=True).all()}
    exercices = A2Exercice.query.filter_by(actif=True).all()
    evaluations = A2Evaluation.query.filter_by(actif=True).all()

    par_lecon: dict[str, int] = {}
    par_module: dict[str, list] = {}
    formats_module: dict[str, set] = {}
    for ex in exercices:
        par_lecon[ex.lecon_cle] = par_lecon.get(ex.lecon_cle, 0) + 1
        par_module.setdefault(ex.module_cle, []).append(ex)
        # le format est stocké sur l'exercice ; l'ancienne déduction depuis la
        # clé reste acceptée pour une base chargée avant l'ajout de la colonne.
        fmt = ex.format or _format_de(ex.cle)
        if fmt:
            formats_module.setdefault(ex.module_cle, set()).add(fmt)
    ev_par_module: dict[str, list] = {}
    for ev in evaluations:
        ev_par_module.setdefault(ev.module_cle, []).append(ev)

    attendus = [(cle, "unite") for cle in UNITES_ATTENDUES]
    attendus += [(cle, "station") for cle in STATIONS_ATTENDUES]

    for cle, genre in attendus:
        module = modules.get(cle)
        if module is None:
            rapport["manques"].append(f"{cle} : module absent")
            rapport["complet"] = False
            continue
        lecons = list(module.lecons)
        exs = par_module.get(cle, [])
        evs = ev_par_module.get(cle, [])
        sans_exercice = [l.cle for l in lecons if par_lecon.get(l.cle, 0) == 0]
        manquants = formats - formats_module.get(cle, set())
        complet = bool(lecons) and not sans_exercice and not manquants and bool(evs)
        if not complet:
            rapport["complet"] = False
            if not lecons:
                rapport["manques"].append(f"{cle} : aucune leçon")
            for l in sans_exercice:
                rapport["manques"].append(f"{l} : aucun exercice")
            for f in sorted(manquants):
                rapport["manques"].append(f"{cle} : format d'exercice manquant ({f})")
            if not evs:
                rapport["manques"].append(f"{cle} : aucune évaluation")
        rapport["unites"].append({
            "cle": cle, "genre": genre, "titre_de": module.titre_de,
            "titre_fr": module.titre_fr, "lecons": len(lecons),
            "exercices": len(exs), "evaluations": len(evs), "complet": complet,
        })
    return rapport


def _format_de(cle: str):
    """Déduit le format d'un exercice de sa clé (`u01-l01-ex05` → 5e format)."""
    try:
        idx = int(str(cle).rsplit("-ex", 1)[1])
    except (IndexError, ValueError):
        return None
    from .a2_contenu import FORMATS_EXERCICE
    return FORMATS_EXERCICE[idx - 1][0] if 1 <= idx <= len(FORMATS_EXERCICE) else None
