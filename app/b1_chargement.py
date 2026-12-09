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


def _decouper_replique(ligne: str, separateurs: tuple[str, ...]) -> tuple[str, str]:
    """Sépare « Qui : texte » en (qui, texte). Le nom reste tel quel."""
    for sep in separateurs:
        if sep in ligne:
            qui, _, texte = ligne.partition(sep)
            if qui.strip() and len(qui) <= 30:
                return qui.strip(), texte.strip()
    return "", ligne.strip()


def _normaliser_dialogue(dialogue: dict) -> dict:
    """Met le dialogue au format attendu par le gabarit : `lignes` = [qui, de, fr].

    Les fichiers de contenu écrivent le dialogue en deux listes parallèles
    (`de` et `fr`) — plus lisible à rédiger et à relire. Le gabarit, lui,
    affiche des répliques appariées. La conversion se fait ici, une fois,
    plutôt que dans les 42 leçons.
    """
    if not isinstance(dialogue, dict):
        return {"titre": "", "presentation": "", "lignes": [], "notes": []}
    if dialogue.get("lignes"):
        normalise = dict(dialogue)
        normalise.setdefault("notes", [])
        return normalise

    de = dialogue.get("de") or []
    fr = dialogue.get("fr") or []
    lignes = []
    for i, replique_de in enumerate(de):
        qui_de, texte_de = _decouper_replique(replique_de, (": ", ":"))
        texte_fr = fr[i] if i < len(fr) else ""
        qui_fr, texte_fr = _decouper_replique(texte_fr, (" : ", ": ", ":"))
        lignes.append([qui_de or qui_fr or "", texte_de, texte_fr])

    return {"titre": dialogue.get("titre", ""),
            "presentation": dialogue.get("presentation", ""),
            "lignes": lignes,
            "notes": dialogue.get("notes", [])}


def _normaliser_lecon(lecon: dict) -> dict:
    """Copie de la leçon prête pour la base, sans modifier la source."""
    normalisee = dict(lecon)
    normalisee["dialogue"] = _normaliser_dialogue(lecon.get("dialogue"))
    return normalisee


def _charger_lecon(module_id: int, lecon: dict) -> None:
    from .b1_models import B1Lecon, B1VersionContenu

    _CLES_VUES.add(lecon["cle"])
    lecon = _normaliser_lecon(lecon)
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


def charger_programme() -> dict:
    """Charge **tout** le programme B1. Retourne un compte-rendu chiffré.

    Le programme est découpé en fichiers (`modules_01_03`, `modules_04_06`…) et
    les exercices vivent dans leur propre fichier. On itère sur `MODULES` :
    ajouter un module ne demande donc aucun changement ici.
    """
    from .b1_models import B1Lecon

    _CLES_VUES.clear()
    from .b1_contenu import MODULES
    from .b1_contenu.exercices_modules_all import EXERCICES

    for module in MODULES:
        obj = _charger_module(module)
        db.session.flush()
        for lecon in module.get("lecons", []):
            _charger_lecon(obj.id, lecon)

    for ex in EXERCICES:
        _charger_exercice(ex)

    # Leçons disparues de la source : désactivées, jamais supprimées. On
    # parcourt **tous** les modules, pas seulement le dernier chargé.
    desactivees = 0
    from .b1_models import B1Module

    for mod in B1Module.query.all():
        for obj in B1Lecon.query.filter_by(module_id=mod.id, actif=True).all():
            if obj.cle not in _CLES_VUES:
                obj.actif = False
                desactivees += 1

    # Exercices disparus de la source : désactivés eux aussi. Sans ce contrôle,
    # un ancien exercice resterait affiché dans « Exercices B1 » alors que sa
    # leçon a été remplacée ou supprimée — c'est exactement ce qui est arrivé à
    # la refonte : trois exercices du programme précédent sont restés visibles.
    # Les résultats déjà enregistrés restent en base, intacts.
    from .b1_models import B1Exercice

    cles_exercices = {ex["cle"] for ex in EXERCICES}
    exercices_desactives = 0
    for obj in B1Exercice.query.filter_by(actif=True).all():
        if obj.cle not in cles_exercices:
            obj.actif = False
            exercices_desactives += 1

    # On vérifie AVANT de valider, et on refuse de valider un contenu
    # incohérent. Un chargement à moitié appliqué laisserait la plateforme
    # dans un état pire que vide : des leçons sans leurs exercices.
    anomalies = verifier_longueurs()
    if anomalies:
        db.session.rollback()
        raise ValueError(
            "Contenu B1 refusé avant écriture (aucune trace en base) : "
            + " | ".join(anomalies))

    db.session.commit()

    # Compte-rendu **mesuré en base**, pas déduit des fichiers sources : c'est
    # la seule façon de voir qu'un INSERT a échoué. La version précédente
    # annonçait « 4 leçons, 20 exercices » alors que la table était vide.
    from .b1_models import B1Exercice, B1Lecon
    return {
        "module": MODULES[0]["cle"] if MODULES else "",
        "modules": B1Module.query.filter_by(actif=True).count(),
        "lecons": B1Lecon.query.filter_by(actif=True).count(),
        "exercices": B1Exercice.query.filter_by(actif=True).count(),
        "modules_attendus": len(MODULES),
        "lecons_attendues": sum(len(m.get("lecons", [])) for m in MODULES),
        "exercices_attendus": len(EXERCICES),
        "desactivees": desactivees,
        "exercices_desactives": exercices_desactives,
        "competences": [],
    }


#: Ancien nom conservé pour les appels existants (tests, application).
charger_module01 = charger_programme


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

    # Les examens blancs font partie du programme : un barème faux donnerait
    # une note fausse, ce qui est plus grave qu'une page manquante.
    anomalies.extend(verifier_examens())
    return anomalies


# ---------------------------------------------------------------------------
# EXAMENS BLANCS
# ---------------------------------------------------------------------------
#: Clés officielles des examens publiés par la plateforme.
EXAMENS_CLES = ("goethe-b1", "telc-b1")


def charger_examens() -> dict:
    """Charge les deux examens blancs dans `B1ExamenContenu`. Idempotent.

    Le contenu des examens est **immuable par construction** — un sujet
    d'examen ne se met pas à jour en douce. S'il change, l'ancien état est
    archivé dans `B1VersionContenu` avant écrasement, comme pour les leçons.
    """
    from .b1_models import B1ExamenContenu, B1VersionContenu
    from .b1_contenu import examen_goethe, examen_telc

    rapport = {}
    for source in (examen_goethe, examen_telc):
        examen = source.EXAMEN
        cle = examen["cle"]
        contenu = _json(examen)

        obj = B1ExamenContenu.query.filter_by(cle=cle).one_or_none()
        if obj is None:
            obj = B1ExamenContenu(cle=cle, contenu=contenu, version=1)
            db.session.add(obj)
            action = "créé"
        elif obj.contenu != contenu:
            db.session.add(B1VersionContenu(
                objet="examen", cle=cle, version=obj.version,
                contenu=obj.contenu, par="chargement b1_contenu",
            ))
            obj.version = (obj.version or 1) + 1
            obj.contenu = contenu
            action = "mis à jour"
        else:
            action = "inchangé"

        obj.organisme = examen.get("organisme", "")
        obj.nom_de = examen.get("nom_de", "")
        obj.niveau = examen.get("niveau", "B1")
        obj.actif = True
        rapport[cle] = {
            "action": action,
            "version": obj.version,
            "lesen": (examen.get("lesen") or {}).get("items", 0),
            "hoeren": (examen.get("hoeren") or {}).get("items", 0),
            "sprachbausteine": (examen.get("sprachbausteine") or {}).get("items", 0),
        }

    db.session.commit()
    return rapport


def verifier_examens() -> list[str]:
    """Contrôle d'intégrité des examens : totaux et nombre d'items.

    Un bareme faux vaut pire qu'une page absente : il donnerait une note
    trompeuse. Ces contrôles tournent avec les tests.
    """
    from .b1_contenu import examen_goethe, examen_telc

    anomalies: list[str] = []

    # --- Goethe : quatre modules à 100, seuil 60, pas de compensation.
    g = examen_goethe.EXAMEN
    if g["lesen"]["items"] != 30:
        anomalies.append(f"Goethe Lesen : {g['lesen']['items']} items au lieu de 30.")
    if g["hoeren"]["items"] != 30:
        anomalies.append(f"Goethe Hören : {g['hoeren']['items']} items au lieu de 30.")
    if len(g["bareme"]["modules"]) != 4:
        anomalies.append("Goethe : le barème ne décrit pas 4 modules.")
    if g["bareme"]["seuil"] != 60:
        anomalies.append("Goethe : le seuil n'est pas 60.")
    if sum(t["points"] for t in g["schreiben"]["taches"]) != 100:
        anomalies.append("Goethe Schreiben : les trois tâches ne totalisent pas 100.")
    if sum(t["points"] for t in g["sprechen"]["taches"]) + g["sprechen"]["prononciation"]["points"] != 100:
        anomalies.append("Goethe Sprechen : les tâches et la prononciation ne totalisent pas 100.")

    # --- telc : 225 + 75 = 300, seuils 135 et 45.
    t = examen_telc.EXAMEN
    ecrit = (t["lesen"]["points"] + t["sprachbausteine"]["points"]
             + t["hoeren"]["points"] + t["schreiben"]["points"])
    if ecrit != 225:
        anomalies.append(f"telc : l'écrit totalise {ecrit} au lieu de 225.")
    if t["sprechen"]["points"] != 75:
        anomalies.append(f"telc : l'oral totalise {t['sprechen']['points']} au lieu de 75.")
    if ecrit + t["sprechen"]["points"] != 300:
        anomalies.append("telc : le total n'est pas 300.")
    if (t["bareme"]["seuil_ecrit"], t["bareme"]["seuil_oral"]) != (135, 45):
        anomalies.append("telc : les seuils ne sont pas 135 et 45.")

    # --- Cohérence des fichiers audio : on ne déclare pas une piste absente.
    import os
    from flask import current_app
    for nom, ex in (("goethe-b1", g), ("telc-b1", t)):
        for section in ("hoeren",):
            for partie in (ex.get(section) or {}).get("parties", []):
                audio = partie.get("audio")
                if not audio:
                    anomalies.append(f"{nom} : une partie Hören n'a pas d'audio.")
                    continue
                chemin = os.path.join(current_app.static_folder, audio)
                if not os.path.exists(chemin):
                    anomalies.append(f"{nom} : fichier audio manquant — {audio}.")
                if not partie.get("duree_secondes"):
                    anomalies.append(f"{nom} : durée non déclarée pour {audio}.")
    return anomalies


def verifier_longueurs() -> list[str]:
    """Contrôle de longueur de chaque valeur avant écriture en base.

    **Pourquoi ce contrôle existe.** SQLite ne vérifie pas la longueur d'un
    `VARCHAR(n)` ; PostgreSQL la refuse. Une valeur trop longue passe donc tous
    les tests locaux et échoue en production — c'est exactement ce qui est
    arrivé au build 1.043.0 : `difficulte = 'intermédiaire'` (13 caractères)
    dans une colonne `String(12)`. L'INSERT a échoué sur chaque exercice, la
    transaction a été annulée, et la plateforme a servi un programme vide
    pendant que les tests restaient au vert.

    Ce contrôle parcourt le contenu réel et compare chaque chaîne à la
    longueur déclarée par le modèle. Il tourne avec les tests : désormais, une
    valeur trop longue se voit avant le déploiement, pas après.
    """
    from .b1_contenu import MODULES, examen_goethe, examen_telc
    from .b1_contenu.exercices_modules_all import EXERCICES
    from .b1_models import (B1Exercice, B1ExamenContenu, B1ExamenTentative,
                            B1Lecon, B1Module, B1ProgressionLecon, B1Resultat,
                            B1VersionContenu)

    modeles = {m.__tablename__: m for m in (
        B1Module, B1Lecon, B1Exercice, B1ProgressionLecon, B1Resultat,
        B1VersionContenu, B1ExamenContenu, B1ExamenTentative)}

    def limites(table: str) -> dict[str, int]:
        model = modeles[table]
        return {c.name: c.type.length for c in model.__table__.columns
                if c.type.__class__.__name__ == "String" and c.type.length}

    anomalies: list[str] = []

    def controler(table: str, valeurs: dict) -> None:
        bornes = limites(table)
        for champ, valeur in valeurs.items():
            if champ in bornes and isinstance(valeur, str) and len(valeur) > bornes[champ]:
                anomalies.append(
                    f"{table}.{champ} : « {valeur} » fait {len(valeur)} "
                    f"caractères pour une colonne {bornes[champ]}.")

    for module in MODULES:
        controler("b1_modules", {
            "cle": module["cle"],
            "titre_de": module.get("titre_de", ""),
            "titre_fr": module.get("titre_fr", ""),
            "chapitre_manuel": module.get("chapitre_manuel", ""),
        })
        for lecon in module.get("lecons", []):
            controler("b1_lecons", {
                "cle": lecon["cle"],
                "titre_de": lecon.get("titre_de", ""),
                "titre_fr": lecon.get("titre_fr", ""),
            })
    for ex in EXERCICES:
        controler("b1_exercices", {
            "cle": ex["cle"],
            "module_cle": ex.get("module_cle", ""),
            "lecon_cle": ex.get("lecon_cle", ""),
            "type": ex.get("type", ""),
            "difficulte": ex.get("difficulte", ""),
        })
    for source in (examen_goethe, examen_telc):
        examen = source.EXAMEN
        controler("b1_examens", {
            "cle": examen["cle"],
            "organisme": examen.get("organisme", ""),
            "nom_de": examen.get("nom_de", ""),
            "niveau": examen.get("niveau", ""),
        })

    # Les notes calculées sont écrites dans `b1_examens_tentatives.note`.
    # On les fait toutes calculer, sur toute la plage de points possible : un
    # message d'écart trop long ferait échouer l'enregistrement d'une
    # tentative — exactement le défaut corrigé au build 1.044.1.
    from .b1_examens import noter_goethe, noter_telc

    bornes = limites("b1_examens_tentatives").get("note", 0)
    plus_longue, exemple = 0, ""
    for points_module in range(0, 101):
        r = noter_goethe({"lesen": 30, "hoeren": 30,
                          "schreiben": points_module, "sprechen": 100})
        note = f"{r['modules_reussis']}/4 modules réussis"
        if len(note) > plus_longue:
            plus_longue, exemple = len(note), note
    for lesen in (0, 37, 75):
        for oral in range(0, 76):
            r = noter_telc({"lesen": lesen, "sprachbausteine": 30, "hoeren": 30,
                            "schreiben": 15, "sprechen": oral})
            for note in (r["note_fr"], r["ecart_fr"]):
                if note and len(note) > plus_longue:
                    plus_longue, exemple = len(note), note
    if bornes and plus_longue > bornes:
        anomalies.append(
            f"b1_examens_tentatives.note : la note calculée la plus longue "
            f"fait {plus_longue} caractères pour une colonne {bornes} "
            f"(« {exemple} »).")
    return anomalies
