# -*- coding: utf-8 -*-
"""Mise à niveau automatique du schéma (sans outil de migration externe).

`db.create_all()` crée les tables manquantes mais **n'ajoute jamais une
colonne** à une table existante. Ce module complète donc le schéma des bases
déjà en service (PostgreSQL sur Render, SQLite sur PythonAnywhere) :

* création des tables absentes (fil d'actualité, réactions, commentaires) ;
* ajout des colonnes manquantes sur `users` (dossier scolaire de l'élève).

Les opérations sont idempotentes : relancer l'application ne change rien.
"""
from __future__ import annotations

from flask import current_app
from sqlalchemy import inspect, text

from .extensions import db

#: Colonnes ajoutées après la première mise en production : nom → type SQL.
USER_COLUMNS = {
    "last_name": "VARCHAR(80)",
    "first_name": "VARCHAR(80)",
    "pseudo": "VARCHAR(64)",
    "class_number": "INTEGER",
    "study_level": "VARCHAR(60)",
    "gender": "VARCHAR(12)",
    "class_group": "INTEGER",
    "avatar_filename": "VARCHAR(255)",
    "avatar_data": "BLOB",          # traduit en BYTEA sur PostgreSQL (voir _type_sql)
}


#: Colonnes ajoutées aux autres tables (messages : remise et transfert).
TABLE_COLUMNS = {
    "messages": {
        "delivered_at": "DATETIME",
        "forwarded_from_id": "INTEGER",
        # V3.3 build 03 : pièce jointe (messages privés) et autocollant
        "attachment_kind": "VARCHAR(12)",
        "attachment_name": "VARCHAR(160)",
        "attachment_mime": "VARCHAR(120)",
        "attachment_size": "INTEGER",
        "attachment_data": "BLOB",
        "attachment_expires_at": "DATETIME",
        "sticker": "VARCHAR(40)",
        "gift": "VARCHAR(40)",
        # Build 1.033.0 : réponse citée (nullable — aucun message existant touché).
        "reply_to_id": "INTEGER",
        # Build 1.037.0 : destinataires précis d'un message de classe.
        # Valeur par défaut "" = toute la classe (aucun message existant perdu).
        "audience": "VARCHAR(400)",
    },
    # V2.2 : déduplication des notifications (une annonce = une notification).
    "notifications": {
        "dedupe_key": "VARCHAR(120)",
    },
    # Build 1.042.2 : mot de passe choisi par le candidat à l'inscription.
    # NULL pour tous les dossiers déposés avant ce build — ils continuent de
    # fonctionner avec le mot de passe temporaire (aucune donnée perdue).
    "demandes_inscription": {
        "mot_de_passe_hash": "VARCHAR(255)",
        "identifiant_souhaite": "VARCHAR(32)",
        # Build 1.042.3 : prénom et nom séparés + pseudo (le pseudo est le login).
        # Valeur par défaut "" : les dossiers déjà déposés restent lisibles et
        # l'administration les complète à l'approbation.
        "prenom": "VARCHAR(80)",
        "nom": "VARCHAR(80)",
        "pseudo": "VARCHAR(32)",
    },
    # V2.3 : préférences d'affichage par compte (thème, bannières).
    # V3.1 : matière (rôle) du professeur, nommée par le super administrateur.
    "users": {
        "prefs": "TEXT",
        "professor_subject_id": "INTEGER",
        # Build 1.040.0 : niveau principal d'un étudiant Deutsch (A1, A2, B1, B2).
        # NULL pour tous les autres comptes — leur comportement ne change pas.
        "deutsch_level": "VARCHAR(4)",
    },
    # V2.4 : matière de rattachement d'un module (TIC, Histoire-Géographie…).
    # La table `subjects` est créée par `db.create_all()` (voir ensure_schema).
    # V2.6 : icône image du cours (emoji ou envoi).
    "modules": {
        "subject_id": "INTEGER",
        "icon_data": "BLOB",
        "icon_mime": "VARCHAR(40)",
    },
    # V2.5 : matière d'une battle (les élèves choisissent le thème).
    # Build 1.039.0 : arène de la battle (« etudiants » ou « allemagne »).
    # Les salles déjà en service reçoivent « etudiants » (voir
    # `_normaliser_v39`) : aucune ne change de camp.
    "battle_rooms": {
        "subject_id": "INTEGER",
        "universe": "VARCHAR(20)",
    },
    # V2.8 : matière d'une catégorie (« Histoire » pour Histoire-Géographie…).
    "categories": {
        "subject_id": "INTEGER",
    },
    # V2.6 : icônes personnalisées (emoji ou image envoyée par le fondateur).
    "subjects": {
        "icon_data": "BLOB",
        "icon_mime": "VARCHAR(40)",
    },
    # V3.6 — réseau social « Actualités » : type, épinglage, masquage, lien.
    "posts": {
        "kind": "VARCHAR(20)",
        "pinned": "BOOLEAN",
        "hidden": "BOOLEAN",
        "link_url": "VARCHAR(400)",
        "edited_at": "DATETIME",
        "pinned_at": "DATETIME",
        "moderated_by_id": "INTEGER",
        "moderated_reason": "VARCHAR(200)",
    },
    # V3.6 — réponses aux commentaires et modification.
    "post_comments": {
        "parent_id": "INTEGER",
        "edited_at": "DATETIME",
    },
    # V3.3 build 01 : réactions emoji aux messages.
    "message_reactions": {
        "message_id": "INTEGER",
        "user_id": "INTEGER",
        "kind": "VARCHAR(12)",
        "created_at": "DATETIME",
    },
}



def _type_sql(sql_type: str) -> str:
    """Adapte un type générique au moteur en service (SQLite / PostgreSQL)."""
    if sql_type == "BLOB" and db.engine.dialect.name != "sqlite":
        return "BYTEA"
    if sql_type == "DATETIME" and db.engine.dialect.name != "sqlite":
        return "TIMESTAMP"
    return sql_type


def ensure_schema(app=None) -> list[str]:
    """Crée les tables manquantes et ajoute les colonnes absentes.

    Retourne la liste des modifications appliquées (vide si tout était à jour).
    """
    applied: list[str] = []

    # Oracle n'auto-incrémente pas un entier en clé primaire sans déclaration
    # explicite. La préparation est neutre sur SQLite et PostgreSQL.
    from .oracle_identite import preparer_identites
    identites = preparer_identites(db.engine.dialect.name)
    if identites:
        app = app or current_app
        app.logger.info("%s clés primaires marquées IDENTITY (Oracle)", identites)

    # Oracle n'a pas de chaîne vide : `''` y vaut `NULL`, ce qui fait échouer
    # les 88 colonnes `NOT NULL` dont le défaut est `""`. La substitution
    # `''` <-> `' '` est branchée au niveau du pilote, uniquement sur Oracle.
    from .oracle_texte import installer as installer_texte_oracle
    if installer_texte_oracle(db.engine.dialect.name):
        app = app or current_app
        app.logger.info("Chaîne vide traduite en espace (Oracle)")

    db.create_all()

    inspector = inspect(db.engine)
    tables = set(inspector.get_table_names())
    if "users" not in tables:
        return applied

    existing = {column["name"] for column in inspector.get_columns("users")}
    for name, sql_type in USER_COLUMNS.items():
        if name in existing:
            continue
        try:
            db.session.execute(text(f"ALTER TABLE users ADD COLUMN {name} {_type_sql(sql_type)}"))
            db.session.commit()
            applied.append(name)
        except Exception:  # colonne ajoutée par un autre worker : on ignore
            db.session.rollback()

    # Autres tables modifiées après la mise en production
    for table, columns in TABLE_COLUMNS.items():
        if table not in tables:
            continue
        presentes = {column["name"] for column in inspector.get_columns(table)}
        for name, sql_type in columns.items():
            if name in presentes:
                continue
            try:
                db.session.execute(text(f"ALTER TABLE {table} ADD COLUMN {name} {_type_sql(sql_type)}"))
                db.session.commit()
                applied.append(f"{table}.{name}")
            except Exception:
                db.session.rollback()

    applied.extend(_normaliser_v36())
    applied.extend(_normaliser_v39())
    applied.extend(_normaliser_v40())
    applied.extend(_elargir_b1_v1044())
    return applied


def _normaliser_v40() -> list[str]:
    """Build 1.040.0 — un étudiant Deutsch a toujours un niveau lisible.

    Aucune ligne existante n'est modifiée : la correction ne concerne que les
    comptes de rôle `deutsch` créés sans niveau (cas limite d'un import). Ils
    reçoivent A1, le niveau d'entrée, plutôt que de rester sans accès.
    """
    corrections: list[str] = []
    try:
        resultat = db.session.execute(text(
            "UPDATE users SET deutsch_level = 'A1' "
            "WHERE role = 'deutsch' AND (deutsch_level IS NULL OR deutsch_level = '')"))
        db.session.commit()
        if resultat.rowcount:
            corrections.append(f"users.deutsch_level ({resultat.rowcount})")
    except Exception:              # colonne absente sur une base très ancienne
        db.session.rollback()
    return corrections


def _normaliser_v39() -> list[str]:
    """Build 1.039.0 — les battles existantes appartiennent à l'arène Étudiants.

    La colonne `battle_rooms.universe` est arrivée après coup : les lignes
    créées avant la séparation valent `NULL`. On ne touche qu'à ces valeurs
    manquantes — aucune salle, aucun score, aucun historique n'est modifié.
    """
    corrections: list[str] = []
    try:
        resultat = db.session.execute(text(
            "UPDATE battle_rooms SET universe = 'etudiants' WHERE universe IS NULL"))
        db.session.commit()
        if resultat.rowcount:
            corrections.append(f"battle_rooms.universe ({resultat.rowcount})")
    except Exception:              # table absente sur une base très ancienne
        db.session.rollback()
    return corrections


def _normaliser_v36() -> list[str]:
    """V3.6 — remplit les colonnes ajoutées sur les publications existantes.

    Les colonnes ajoutées à une table déjà en service valent `NULL` pour les
    anciennes lignes : on leur donne la valeur « normale » (publication
    générale, non épinglée, non masquée). Aucune ligne n'est supprimée ni
    déplacée ; l'opération ne touche que les valeurs manquantes.
    """
    #: Oracle ne connaît pas les littéraux TRUE / FALSE : ses booléens sont des
    #: nombres. On écrit donc 0, que SQLAlchemy relit comme « faux » sur tous
    #: les moteurs — la correction reste identique, la syntaxe devient valable.
    corrections: list[str] = []
    for table, colonne, valeur in (
        ("posts", "kind", "'general'"),
        ("posts", "pinned", "0"),
        ("posts", "hidden", "0"),
        ("post_comments", "parent_id", "NULL"),
    ):
        try:
            resultat = db.session.execute(text(
                f"UPDATE {table} SET {colonne} = {valeur} WHERE {colonne} IS NULL"))
            db.session.commit()
            if resultat.rowcount:
                corrections.append(f"{table}.{colonne} ({resultat.rowcount})")
        except Exception:          # table absente sur une base très ancienne
            db.session.rollback()
    return corrections


# ---------------------------------------------------------------------------
# Index de performance (vague 15) — sessions nombreuses, requêtes rapides
# ---------------------------------------------------------------------------
#: Index ajoutés après coup : (table, colonne). `IF NOT EXISTS` est accepté par
#: SQLite et PostgreSQL, l'opération est donc sans risque et rejouable.
EXTRA_INDEXES = (
    ("auth_sessions", "last_seen_at"),
    ("auth_sessions", "expires_at"),
    ("auth_sessions", "revoked_at"),
    ("audit_logs", "created_at"),
    ("notifications", "dedupe_key"),
    # V3.1 : retrouver les professeurs d'une matière.
    ("users", "professor_subject_id"),
    # V2.8 : retrouver vite les catégories d'une matière.
    ("categories", "subject_id"),
    # V3.3 build 03 : purger les grosses pièces jointes arrivées à échéance.
    ("messages", "attachment_expires_at"),
    # V3.3 build 01 : compter les réactions d'un message.
    ("message_reactions", "message_id"),
    # V3.6 build 1.005.2 — réponses aux stories.
    ("story_replies", "story_id"),
    # V3.6 — fil d'actualité : épinglage, types, médias, stories, signalements.
    ("posts", "pinned"),
    ("posts", "kind"),
    ("post_media", "post_id"),
    ("stories", "expires_at"),
    ("post_reports", "status"),
    # V3.6 build 1.005.7 — retrouver d'un coup l'image en ligne, le brouillon
    # et les archives de la bannière d'accueil.
    ("hero_images", "status"),
    # Build 1.039.0 — lister les salles d'une arène (Étudiants / Allemagne).
    ("battle_rooms", "universe"),
)


def _elargir_b1_v1044() -> list[str]:
    """Build 1.044.1 — élargit deux colonnes B1 trop courtes pour leur contenu.

    Le défaut qui a vidé le programme B1 en production tient à un seul chiffre.
    `b1_exercices.difficulte` était déclaré `String(12)` ; la valeur
    « intermédiaire » en compte **13**. SQLite ne vérifie pas la longueur d'un
    VARCHAR, PostgreSQL si : l'INSERT échouait sur chaque exercice de difficulté
    intermédiaire, l'exception était journalisée puis ignorée, et la table
    restait vide. Le site affichait honnêtement « Aucune leçon n'est encore
    ouverte ».

    Même piège pour `b1_examens_tentatives.note` (`String(40)`) : le message
    d'écart telc en fait 67.

    `create_all` ne modifie pas une colonne existante : sans cette migration,
    corriger le modèle ne suffirait pas sur la base déjà en service.

    Les deux élargissements sont traités **séparément** : si l'un est déjà fait,
    l'autre doit quand même s'appliquer. L'opération est sans risque — élargir
    un VARCHAR ne peut rien tronquer — et idempotente.
    """
    if db.engine.dialect.name != "postgresql":
        return []

    applique: list[str] = []

    #: (table, colonne, longueur refusée, longueur cible)
    elargissements = (
        ("b1_exercices", "difficulte", 12, 32),
        ("b1_examens_tentatives", "note", 40, 120),
    )

    for table, colonne, ancienne, cible in elargissements:
        try:
            inspecteur = inspect(db.engine)
            if table not in inspecteur.get_table_names():
                continue
            info = next((c for c in inspecteur.get_columns(table)
                         if c["name"] == colonne), None)
            if info is None:
                continue
            longueur = getattr(info.get("type"), "length", None)
            if longueur != ancienne:
                continue          # déjà élargie, ou d'un type inattendu

            db.session.execute(text(
                f"ALTER TABLE {table} ALTER COLUMN {colonne} "
                f"TYPE VARCHAR({cible})"))
            db.session.commit()
            applique.append(f"{table}.{colonne} élargi à {cible}")
        except Exception:          # droits limités, table absente, déjà fait…
            db.session.rollback()

    return applique


def ensure_indexes() -> list[str]:
    """Crée les index manquants sur les tables les plus sollicitées.

    Deux syntaxes, parce que les moteurs ne s'accordent pas : SQLite et
    PostgreSQL acceptent `CREATE INDEX IF NOT EXISTS`, **Oracle non**. Sur
    Oracle on tente la création simple et on ignore l'erreur « nom déjà
    utilisé » — c'est exactement la garantie recherchée ici.
    """
    applied: list[str] = []
    moteur = db.engine.dialect.name
    for table, colonne in EXTRA_INDEXES:
        nom = f"ix_{table}_{colonne}"
        try:
            if moteur == "oracle":
                db.session.execute(text(
                    f'CREATE INDEX "{nom}" ON {table} ({colonne})'))
            else:
                db.session.execute(text(
                    f'CREATE INDEX IF NOT EXISTS "{nom}" ON {table} ({colonne})'))
            db.session.commit()
            applied.append(nom)
        except Exception:            # index déjà présent / droits limités
            db.session.rollback()
    return applied
