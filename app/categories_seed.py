# -*- coding: utf-8 -*-
"""Catégories de cours par matière — V2.8.

Chaque matière a ses propres catégories : « Histoire » n'a de sens qu'en
Histoire-Géographie, « Grammaire » qu'en Anglais. Ce module contient la liste
proposée par défaut et la fonction qui l'installe, sans jamais supprimer ni
renommer une catégorie existing.

Règles :
* une catégorie déjà présente (même nom) n'est **pas** recréée ;
* une catégorie TIC créée avant la V2.8 (sans matière) est **rattachée** à TIC ;
* un cours sans catégorie reçoit la catégorie par défaut de sa matière ;
* rien n'est supprimé, aucun cours n'est déplacé d'une matière à l'autre.
"""
from __future__ import annotations

import unicodedata

from .extensions import db
from .icons import clean_emoji
from .models import Category, Module, Subject

# (nom, emoji, description courte)
CATEGORIES_PAR_MATIERE: dict[str, list[tuple[str, str, str]]] = {
    "tic": [
        ("Introduction aux TIC", "💻", "Découvrir l'ordinateur, ses usages et son vocabulaire"),
        ("Bureautique", "📊", "Traitement de texte, tableur et présentations"),
        ("Internet et sécurité", "🔐", "Rechercher, communiquer et se protéger en ligne"),
        ("Algorithmique et code", "🧮", "Raisonner comme un programme, écrire ses premiers algorithmes"),
        ("Réseaux et matériel", "🌐", "Comment les machines communiquent entre elles"),
    ],
    "histoire-geographie": [
        ("Histoire", "📜", "Dates, événements et grandes périodes"),
        ("Géographie", "🗺️", "Territoires, populations et ressources"),
        ("Cartographie", "🧭", "Lire et construire une carte"),
        ("Patrimoine et cultures", "🏛️", "Monuments, traditions et identité malgache"),
    ],
    "eps": [
        ("Athlétisme", "🏃", "Course, saut et lancer"),
        ("Sports collectifs", "⚽", "Football, handball, basket : jouer ensemble"),
        ("Gymnastique et souplesse", "🤸", "Équilibre, motricité et souplesse"),
        ("Santé et bien-être", "🩺", "Hygiène, alimentation et endurance"),
    ],
    "anglais": [
        ("Grammaire", "✏️", "Temps, structures et règles de la phrase anglaise"),
        ("Vocabulaire", "📖", "Mots et expressions du quotidien"),
        ("Compréhension écrite", "📝", "Lire et comprendre un texte court"),
        ("Conversation", "🗣️", "Parler, se présenter, dialoguer"),
    ],
    "philosophie": [
        ("Éthique et morale", "⚖️", "Bien, mal, justice et responsabilité"),
        ("Logique et argumentation", "🧩", "Raisonner, démontrer, repérer un sophisme"),
        ("Auteurs et textes", "📚", "Lire les philosophes et comprendre leurs idées"),
    ],
    "svt": [
        ("Biologie humaine", "🧬", "Corps, santé et reproduction"),
        ("Écologie et environnement", "🌿", "Écosystèmes, climat et biodiversité"),
        ("Géologie", "🪨", "Roches, sols et histoire de la Terre"),
    ],
    "physique-chimie": [
        ("Mécanique", "⚙️", "Forces, mouvement et énergie"),
        ("Électricité", "⚡", "Circuits, tension et intensité"),
        ("Chimie", "🧪", "Atomes, réactions et mélanges"),
        ("Optique et lumière", "🔭", "Lentilles, couleurs et vision"),
    ],
}

# Catégorie proposée aux cours qui n'en ont pas encore.
CATEGORIE_PAR_DEFAUT = {
    "tic": "Introduction aux TIC",
    "histoire-geographie": "Histoire",
    "eps": "Santé et bien-être",
    "anglais": "Vocabulaire",
    "philosophie": "Logique et argumentation",
    "svt": "Biologie humaine",
    "physique-chimie": "Mécanique",
}


def cle_categorie(nom: str) -> str:
    """Nom comparable : sans accent, en minuscules, espaces réduits.

    « Éthique et morale » et « ethique et morale » donnent la même clé : le
    doublon est reconnu même si l'accent manque dans la comparaison SQL
    (`lower()` n'abaisse pas les majuscules accentuées sous SQLite).
    """
    plat = unicodedata.normalize("NFKD", nom or "").encode("ascii", "ignore").decode()
    return " ".join(plat.lower().split())


def slug_categorie(matiere_slug: str, nom: str) -> str:
    """« eps » + « Santé et bien-être » → « eps-sante-et-bien-etre »."""
    from .utils import slugify

    base = f"{matiere_slug}-{slugify(nom)}"[:130].strip("-")
    return base or slugify(nom)[:130] or "categorie"


def _slug_libre(slug: str) -> str:
    """Ajoute -2, -3… si le slug est déjà pris (colonne unique en base)."""
    candidat, n = slug, 2
    while Category.query.filter_by(slug=candidat).first() is not None:
        candidat = f"{slug}-{n}"
        n += 1
    return candidat


def ensure_categories() -> list[str]:
    """Installe les catégories par matière. Idempotent, ne supprime rien.

    Retourne la liste des catégories créées (« eps-sports-collectifs »…).
    """
    creees: list[str] = []
    matieres = {m.slug: m for m in Subject.query.all()}
    if not matieres:
        return creees
    # Une seule lecture des catégories : la comparaison des noms se fait en
    # Python, sans accent et sans majuscule (fiable sur SQLite comme PostgreSQL).
    existantes = {cle_categorie(c.name): c for c in Category.query.all()}

    ordre = 0
    for matiere_slug, entrees in CATEGORIES_PAR_MATIERE.items():
        matiere = matieres.get(matiere_slug)
        if matiere is None:
            continue
        for nom, emoji, description in entrees:
            ordre += 1
            existante = existantes.get(cle_categorie(nom))
            if existante is not None:
                # Catégorie créée avant la V2.8 : on lui donne sa matière.
                if existante.subject_id is None:
                    existante.subject_id = matiere.id
                # Icône : les anciennes catégories portaient un nom d'icône SVG
                # (« chip », « file »…). Tout ce qui n'est pas un emoji est
                # remplacé par l'emoji prévu, pour un affichage identique partout.
                if not clean_emoji(existante.icon or ""):
                    existante.icon = emoji
                continue
            categorie = Category(
                name=nom,
                slug=_slug_libre(slug_categorie(matiere_slug, nom)),
                description=description,
                icon=emoji,
                order_index=ordre,
                subject_id=matiere.id,
            )
            db.session.add(categorie)
            db.session.flush()
            creees.append(categorie.slug)
    db.session.commit()

    # Catégories créées avant la V2.8, sans matière. On identifie leur origine
    # par l'usage réel : si **tous** leurs cours sont dans une seule matière,
    # elles appartiennent à cette matière. Une catégorie utilisée par plusieurs
    # matières (ou par aucun cours) reste générale : rien n'est supprimé.
    for categorie in Category.query.filter(Category.subject_id.is_(None)).all():
        matieres_utilisees = {m.subject_id for m in categorie.modules}
        if len(matieres_utilisees) == 1 and None not in matieres_utilisees:
            categorie.subject_id = matieres_utilisees.pop()
        # Icône lisible : un ancien nom d'icône SVG devient un livre.
        if not clean_emoji(categorie.icon or ""):
            categorie.icon = "📘"
    db.session.commit()

    # Un cours sans catégorie reçoit celle de sa matière (jamais un cours d'une
    # autre matière, jamais un cours déjà classé).
    for matiere_slug, nom_categorie in CATEGORIE_PAR_DEFAUT.items():
        matiere = matieres.get(matiere_slug)
        if matiere is None:
            continue
        categorie = Category.query.filter(
            Category.subject_id == matiere.id,
            db.func.lower(Category.name) == nom_categorie.lower(),
        ).first()
        if categorie is None:
            continue
        for module in Module.query.filter_by(subject_id=matiere.id, category_id=None).all():
            module.category_id = categorie.id
    db.session.commit()
    return creees


def categories_par_matiere(inclure_generales: bool = True) -> dict:
    """Catégories regroupées par matière, pour l'affichage dans l'administration.

    Retourne `{matiere: [categorie, …]}` dans l'ordre des matières, les
    catégories sans matière (anciennes ou générales) en dernier sous la clé
    `None`.
    """
    groupes: dict = {}
    for categorie in Category.query.order_by(Category.order_index, Category.name).all():
        groupes.setdefault(categorie.subject_id, []).append(categorie)
    if not inclure_generales:
        groupes.pop(None, None)
    return groupes
