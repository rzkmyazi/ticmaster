# -*- coding: utf-8 -*-
"""Chargement du programme B1 en base — idempotent, jamais destructeur.

Règles (cahier des charges, Partie 13) :

1. Un contenu déjà présent est **mis à jour**, jamais supprimé puis recréé :
   les identifiants restent stables.
2. Avant toute réécriture qui change réellement le contenu, l'ancien état est
   copié dans `B1VersionContenu`. Rien ne se perd.
3. Une leçon absente du fichier source **n'est pas supprimée** : elle est
   désactivée (`actif = False`), ses résultats et sa progression restent.
4. Les résultats des apprenants ne sont jamais touchés par ce module.

Le chargement est appelé au démarrage si `AUTO_CREATE_SCHEMA` est actif, et
peut être relancé à la main : `flask charger-b1`.
"""
from __future__ import annotations

import json

from .extensions import db
from .models import utcnow

#: Clés des leçons déjà connues — sert au contrôle de non-perte.
_CLES_VUES: set[str] = set()


def _json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------
def _charger_module(module: dict) -> "B1Module":
    from .b1_models import B1Module

    obj = B1Module.query.filter_by(cle=module["cle"]).one_or_none()
    if obj is None:
        obj = B1Module(cle=module["cle"])
        db.session.add(obj)
    obj.numero = module.get("numero", 0)
    obj.titre_de = module.get("titre_de", "")
    obj.titre_fr = module.get("titre_fr", "")
    obj.resume_fr = module.get("resume_fr", "")
    obj.chapitre_manuel = module.get("chapitre_manuel", "")
    obj.grammaire = module.get("grammaire", "")
    obj.actif = True
    return obj


def _charger_lecon(module_id: int, lecon: dict) -> None:
    from .b1_models import B1Lecon, B1VersionContenu

    _CLES_VUES.add(lecon["cle"])
    corps = _json(lecon)
    objectifs = "\n".join(lecon.get("objectifs", []))

    obj = B1Lecon.query.filter_by(cle=lecon["cle"]).one_or_none()
    if obj is None:
        obj = B1Lecon(cle=lecon["cle"], corps=corps)
        db.session.add(obj)
        obj.version = 1
    elif obj.corps != corps:
        # Réécriture réelle : on archive l'ancien état avant d'écraser.
        db.session.add(B1VersionContenu(
            objet="lecon", cle=obj.cle, version=obj.version,
            contenu=obj.corps, par="chargement b1_contenu",
        ))
        obj.version = (obj.version or 1) + 1
        obj.corps = corps

    obj.module_id = module_id
    obj.ordre = lecon.get("ordre", 0)
    obj.titre_de = lecon.get("titre_de", "")
    obj.titre_fr = lecon.get("titre_fr", "")
    obj.objectifs = objectifs
    obj.minutes = lecon.get("minutes", 25)
    obj.actif = True
    obj.maj_le = utcnow()


def _charger_exercice(ex: dict) -> None:
    from .b1_models import B1Exercice, B1VersionContenu

    questions = ex.get("questions", [])
    donnees = _json(questions)
    correction = _json([
        {"bonne": q.get("bonne"), "explication": q.get("explication", "")}
        for q in questions
    ])

    obj = B1Exercice.query.filter_by(cle=ex["cle"]).one_or_none()
    if obj is None:
        obj = B1Exercice(cle=ex["cle"], donnees=donnees, correction=correction)
        db.session.add(obj)
        obj.version = 1
    elif obj.donnees != donnees or obj.correction != correction:
        db.session.add(B1VersionContenu(
            objet="exercice", cle=obj.cle, version=obj.version,
            contenu=_json({"donnees": obj.donnees, "correction": obj.correction}),
            par="chargement b1_contenu",
        ))
        obj.version = (obj.version or 1) + 1
        obj.donnees = donnees
        obj.correction = correction

    obj.module_cle = ex.get("module_cle", "")
    obj.lecon_cle = ex.get("lecon_cle", "")
    obj.type = ex.get("type", "qcm")
    obj.difficulte = ex.get("difficulte", "facile")
    obj.consigne = ex.get("consigne", "")
    obj.points = ex.get("points", 1)
    obj.actif = True


def charger_module01() -> dict:
    """Charge le Module 1. Retourne un compte-rendu chiffré, jamais inventé."""
    from .b1_models import B1Lecon

    _CLES_VUES.clear()
    from .b1_contenu import competences01, exercices01
    from .b1_contenu import module01

    module = _charger_module(module01.MODULE)
    db.session.flush()

    for lecon in module01.LECONS:
        _charger_lecon(module.id, lecon)

    for ex in exercices01.EXERCICES:
        _charger_exercice(ex)

    # Leçons disparues de la source : désactivées, jamais supprimées.
    desactivees = 0
    for obj in B1Lecon.query.filter_by(module_id=module.id, actif=True).all():
        if obj.cle not in _CLES_VUES:
            obj.actif = False
            desactivees += 1

    db.session.commit()

    return {
        "module": module.cle,
        "lecons": len(module01.LECONS),
        "exercices": len(exercices01.EXERCICES),
        "desactivees": desactivees,
        "competences": sorted(competences01.COMPETENCES.get("m01", {}).keys()),
    }


def verifier_integrite() -> list[str]:
    """Contrôles de non-perte. Retourne la liste des anomalies (vide = tout va bien).

    Appelé par les tests et affiché sur le tableau de bord administrateur :
    un programme incomplet doit se voir, pas se supposer.
    """
    from .b1_models import B1Exercice, B1Lecon, B1Module

    anomalies: list[str] = []

    if B1Module.query.count() == 0:
        anomalies.append("Aucun module chargé.")
        return anomalies

    for module in B1Module.query.filter_by(actif=True).all():
        if B1Lecon.query.filter_by(module_id=module.id, actif=True).count() == 0:
            anomalies.append(f"{module.cle} : aucune leçon active.")

    lecons = {l.cle for l in B1Lecon.query.filter_by(actif=True).all()}
    for ex in B1Exercice.query.filter_by(actif=True).all():
        if ex.lecon_cle and ex.lecon_cle not in lecons:
            anomalies.append(
                f"{ex.cle} : renvoie à la leçon {ex.lecon_cle}, absente ou "
                "désactivée (exercice orphelin — conservé, à rebrancher)."
            )
    return anomalies
