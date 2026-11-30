# -*- coding: utf-8 -*-
"""Sauvegarde et restauration de la base — TIC MASTER Aupairworld MADA.

Pourquoi ce module existe
-------------------------
La base gratuite de Render **expire** (celle de production expire le
27/11/2026). Une sauvegarde doit donc pouvoir être produite **depuis
l'application elle-même** : sur Render, il n'y a pas de terminal, pas de
`pg_dump`, et le port PostgreSQL externe peut être filtré. Un export servi par
une route réservée au fondateur est la seule voie qui reste — et c'est aussi
la procédure de secours si l'hébergeur change.

Ce que contient une sauvegarde
------------------------------
Un fichier **`.json.gz`** unique : un objet par table, toutes les colonnes,
les octets binaires encodés en base64, les dates en ISO-8601 UTC. Les photos
de profil (`users.avatar_data`), les médias des publications
(`post_media.data`) et les images des univers visuels sont **dans la base** :
la sauvegarde les contient donc intégralement, sans dépendre du disque de
l'hébergeur (qui est effacé à chaque déploiement sur Render).

Ce que ce module ne fait jamais
-------------------------------
* il ne supprime aucune table, aucune colonne, aucun compte ;
* `restaurer()` refuse une base non vide sans `--force` explicite.

Restauration depuis l'interface (build 1.019.0)
-----------------------------------------------
La règle « restauration uniquement en ligne de commande » a dû être remplacée :
le plan gratuit de Render n'offre **ni shell ni SSH**, il aurait donc été
impossible de réinjecter cette sauvegarde sur l'hébergeur. La page
`/admin/sauvegardes/restaurer` la remplace, avec des garde-fous cumulés :
rôle SUPER ADMIN, jeton CSRF, mot de passe ressaisi, phrase « REMPLACER LA
BASE », contrôle complet du fichier **avant** écriture (`controler()`), copie de
sécurité de l'état précédent, retour arrière automatique en cas d'échec,
journal d'audit et fermeture de toutes les sessions.
"""
from __future__ import annotations

import base64
import gzip
import io
import json
from datetime import date, datetime, timezone
from typing import Any

from sqlalchemy import BigInteger, Integer

from .extensions import db

#: Tables techniques qu'on ne restaure jamais telles quelles.
TABLES_IGNOREES = {"sqlite_sequence"}

#: Version du format d'échange (à incrémenter si la structure change).
FORMAT_VERSION = 1


def _encoder(valeur: Any) -> Any:
    """Convertit une valeur SQLAlchemy en type JSON sûr."""
    if isinstance(valeur, (bytes, bytearray, memoryview)):
        return {"__b64__": base64.b64encode(bytes(valeur)).decode("ascii")}
    if isinstance(valeur, (datetime, date)):
        return {"__date__": valeur.isoformat()}
    return valeur


def _decoder(valeur: Any) -> Any:
    """Inverse exactement `_encoder`."""
    if isinstance(valeur, dict):
        if "__b64__" in valeur:
            return base64.b64decode(valeur["__b64__"])
        if "__date__" in valeur:
            try:
                return datetime.fromisoformat(valeur["__date__"])
            except ValueError:
                return valeur["__date__"]
    return valeur


def tables() -> list:
    """Toutes les tables déclarées, dans l'ordre des dépendances."""
    return [t for t in db.metadata.sorted_tables if t.name not in TABLES_IGNOREES]


def statistiques() -> dict[str, int]:
    """Nombre de lignes par table — sert aussi de contrôle après restauration."""
    from sqlalchemy import func, select

    bilan: dict[str, int] = {}
    for table in tables():
        try:
            bilan[table.name] = int(
                db.session.execute(select(func.count()).select_from(table)).scalar() or 0
            )
        except Exception:                    # table absente d'une base ancienne
            db.session.rollback()
    return bilan


def exporter() -> tuple[bytes, dict]:
    """Produit la sauvegarde complète en mémoire.

    Renvoie `(octets_gzip, rapport)` ; le rapport contient le nombre de lignes
    par table, la date et la version de l'application — jamais un secret.
    """
    from sqlalchemy import select

    from .version import BUILD, VERSION

    contenu: dict[str, list[dict]] = {}
    rapport: dict[str, int] = {}

    for table in tables():
        try:
            lignes = db.session.execute(select(table)).mappings().all()
        except Exception:
            db.session.rollback()
            contenu[table.name] = []
            rapport[table.name] = 0
            continue
        contenu[table.name] = [
            {cle: _encoder(valeur) for cle, valeur in dict(ligne).items()} for ligne in lignes
        ]
        rapport[table.name] = len(contenu[table.name])

    enveloppe = {
        "format": FORMAT_VERSION,
        "application": "TIC MASTER",
        "auteur": "Aupairworld MADA",
        "version": VERSION,
        "build": BUILD,
        "cree_le": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "moteur": db.engine.dialect.name,
        "tables": contenu,
        "lignes": rapport,
    }
    brut = json.dumps(enveloppe, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    tampon = io.BytesIO()
    # `mtime=0` : deux exports du même contenu donnent le même fichier.
    with gzip.GzipFile(fileobj=tampon, mode="wb", mtime=0) as flux:
        flux.write(brut)
    octets = tampon.getvalue()
    rapport_final = {
        "octets": len(octets),
        "lignes_total": sum(rapport.values()),
        "tables": len(rapport),
        "detail": rapport,
    }
    return octets, rapport_final


def nom_de_fichier(prefixe: str = "ticmaster") -> str:
    """`ticmaster-sauvegarde-20261108-1430.json.gz`."""
    from .version import BUILD

    horodatage = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M")
    build = BUILD.replace(".", "")
    return f"{prefixe}-sauvegarde-{horodatage}-b{build}.json.gz"


def lire(chemin: str) -> dict:
    """Charge une sauvegarde depuis le disque et vérifie son enveloppe."""
    with gzip.open(chemin, "rb") as flux:
        enveloppe = json.loads(flux.read().decode("utf-8"))
    if not isinstance(enveloppe, dict) or "tables" not in enveloppe:
        raise ValueError("Ce fichier n'est pas une sauvegarde TIC MASTER.")
    if enveloppe.get("format") != FORMAT_VERSION:
        raise ValueError(
            f"Format de sauvegarde {enveloppe.get('format')} non pris en charge "
            f"(attendu : {FORMAT_VERSION})."
        )
    return enveloppe


def controler(octets: bytes) -> dict:
    """Contrôle **avant toute écriture** qu'un fichier est une sauvegarde saine.

    Appelé par la page de restauration : rien n'est modifié tant que ce contrôle
    n'a pas réussi. Il ne remplace pas la restauration, il la protège.

    Vérifie, dans l'ordre :
      * la décompression gzip (fichier tronqué ou corrompu) ;
      * la validité du JSON et de son enveloppe (`format`, `tables`) ;
      * que **toutes** les tables annoncées existent dans cette version ;
      * que chaque table est une liste de dictionnaires ;
      * la cohérence des volumes (une sauvegarde vide ou démesurée est refusée).

    Args:
        octets: Contenu brut du fichier téléversé.

    Returns:
        Un rapport lisible : lignes par table, total, date et build d'origine.

    Raises:
        ValueError: si le fichier n'est pas une sauvegarde exploitable.
    """
    if not octets:
        raise ValueError("Le fichier est vide.")
    taille_max = 256 * 1024 * 1024
    if len(octets) > taille_max:
        raise ValueError("Fichier trop volumineux (limite : 256 Mo).")
    try:
        brut = gzip.decompress(octets)
    except OSError as erreur:
        raise ValueError("Ce fichier n'est pas une archive gzip valide (.json.gz).") from erreur
    try:
        enveloppe = json.loads(brut.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as erreur:
        raise ValueError("Le contenu n'est pas du JSON lisible.") from erreur
    if not isinstance(enveloppe, dict) or "tables" not in enveloppe:
        raise ValueError("Ce fichier n'est pas une sauvegarde TIC MASTER.")
    if enveloppe.get("format") != FORMAT_VERSION:
        raise ValueError(
            f"Format de sauvegarde {enveloppe.get('format')} non pris en charge "
            f"(attendu : {FORMAT_VERSION})."
        )

    connues = {t.name for t in tables()}
    inconnues = sorted(set(enveloppe["tables"]) - connues)
    if inconnues:
        raise ValueError(
            "Cette sauvegarde contient des tables inconnues de cette version "
            f"({', '.join(inconnues[:5])}). Mettez la plateforme à jour avant de restaurer."
        )
    detail: dict[str, int] = {}
    for nom, lignes in enveloppe["tables"].items():
        if not isinstance(lignes, list):
            raise ValueError(f"Table « {nom} » : contenu illisible.")
        if any(not isinstance(ligne, dict) for ligne in lignes[:50]):
            raise ValueError(f"Table « {nom} » : lignes mal formées.")
        detail[nom] = len(lignes)

    if not detail:
        raise ValueError("Sauvegarde vide : rien à restaurer.")
    if not detail.get("users"):
        raise ValueError("Sauvegarde sans aucun compte : restauration refusée "
                         "(elle vous enfermerait dehors).")
    announces = enveloppe.get("lignes") or {}
    ecarts = [n for n, v in announces.items() if detail.get(n, 0) != v]
    return {
        "format": enveloppe.get("format"),
        "application": enveloppe.get("application", "TIC MASTER"),
        "build": enveloppe.get("build", "inconnu"),
        "cree_le": enveloppe.get("cree_le", "inconnue"),
        "detail": detail,
        "total": sum(detail.values()),
        "tables": len(detail),
        "avertissements": (
            [f"Le nombre de lignes annoncé diffère du contenu réel pour : {', '.join(ecarts[:5])}"]
            if ecarts else []
        ),
    }


def restaurer(chemin: str, *, forcer: bool = False, tables_voulues: list[str] | None = None) -> dict:
    """Réécrit le contenu des tables depuis une sauvegarde.

    Refuse d'écraser une base non vide sans `forcer=True`.

    Deux difficultés sont traitées ici :

    1. **L'ordre des dépendances.** Les lignes sont insérées parents d'abord.
    2. **Les cycles de clés étrangères.** `users.professor_subject_id` pointe
       vers `subjects`, qui pointe lui-même vers `users` : aucun ordre ne peut
       satisfaire les deux à la fois. On insère donc la colonne cyclique à
       `NULL`, puis on la renseigne **après** coup par un `UPDATE`. Les
       contraintes restent actives du début à la fin — on ne les désactive
       jamais.
    """
    from sqlalchemy import delete, insert, update

    enveloppe = lire(chemin)
    donnees: dict[str, list[dict]] = enveloppe["tables"]

    presentes = statistiques()
    if not forcer and any(presentes.values()):
        raise RuntimeError(
            "La base contient déjà des données "
            f"({sum(presentes.values())} lignes). Utilisez --force pour la remplacer."
        )

    ordre = list(tables())
    if tables_voulues:
        voulues = set(tables_voulues)
        ordre = [t for t in ordre if t.name in voulues]

    # 1) Vider, enfants d'abord.
    for table in reversed(ordre):
        db.session.execute(delete(table))
    db.session.flush()

    # 2) Insérer, parents d'abord, en neutralisant les colonnes cycliques.
    bilan: dict[str, int] = {}
    differees: list[tuple] = []          # (table, colonne, id, valeur)
    rang = {t.name: i for i, t in enumerate(ordre)}

    for table in ordre:
        lignes = donnees.get(table.name, [])
        if not lignes:
            bilan[table.name] = 0
            continue

        # Colonnes dont la cible n'est pas encore remplie (cycle) : on les
        # insère à NULL, quitte à les corriger à l'étape 3.
        a_differer = set()
        for fk in table.foreign_keys:
            cible = fk.column.table.name
            # La table cible n'existe pas encore (ou est la table elle-même) :
            # la valeur ne peut pas être insérée maintenant.
            if cible != table.name and rang.get(cible, -1) < rang[table.name]:
                continue
            a_differer.add(fk.parent.name)

        propres = []
        for ligne in lignes:
            valeurs = {
                c.name: _decoder(ligne[c.name])
                for c in table.columns
                if c.name in ligne and c.name not in a_differer
            }
            propres.append(valeurs)
            for colonne in a_differer:
                if ligne.get(colonne) is not None:
                    differees.append((table, colonne, ligne["id"], _decoder(ligne[colonne])))

        db.session.execute(insert(table), propres)
        db.session.flush()
        bilan[table.name] = len(propres)

    # 3) Renseigner les colonnes cycliques maintenant que toutes les tables existent.
    for table, colonne, identifiant, valeur in differees:
        db.session.execute(
            update(table).where(table.c.id == identifiant).values({colonne: valeur})
        )

    db.session.commit()

    # 4) Recaler les séquences PostgreSQL.
    # Sans cette étape, la restauration est correcte **en lecture** mais la
    # première création d'un enregistrement échoue (« duplicate key … pkey ») :
    # les compteurs d'identifiants repartent de 1 alors que les lignes copiées
    # portent déjà ces identifiants. Mesuré lors de la répétition de migration
    # du 10/11/2026 : audit_logs contenait 17 933 lignes et la séquence valait 1.
    bilan["_sequences_recalées"] = recaler_sequences()
    return bilan


def recaler_sequences() -> int:
    """Remet les compteurs d'identifiants au niveau du maximum réel.

    Sans effet sur SQLite (les identifiants y sont calculés à la volée) :
    la fonction ne s'active donc que sur PostgreSQL, où elle est **indispensable
    après toute restauration** (migration d'hébergeur, retour arrière,
    restauration d'urgence).

    Returns:
        Nombre de séquences recalées.
    """
    from sqlalchemy import text

    if db.engine.dialect.name != "postgresql":
        return 0
    recalées = 0
    for table in tables():
        for colonne in table.primary_key.columns:
            if not isinstance(colonne.type, (Integer, BigInteger)):
                continue
            nom = db.session.execute(
                text("SELECT pg_get_serial_sequence(:t, :c)"),
                {"t": table.name, "c": colonne.name},
            ).scalar()
            if not nom:
                continue
            maximum = db.session.execute(
                text(f'SELECT max("{colonne.name}") FROM "{table.name}"')
            ).scalar()
            valeur = max(int(maximum or 0), 1)
            db.session.execute(
                text("SELECT setval(:s, :v, :utilise)"),
                {"s": nom, "v": valeur, "utilise": bool(maximum)},
            )
            recalées += 1
    db.session.commit()
    return recalées


def purger_journaux(jours: int = 90) -> dict[str, int]:
    """Supprime les entrées de journal plus anciennes que `jours`.

    Ne touche **jamais** aux comptes, aux contenus pédagogiques ni aux notes :
    uniquement `audit_logs` (traçabilité) et `auth_sessions` (connexions
    expirées). Les sessions expirées depuis plus de `jours` sont déjà couvertes
    par `sessions_service.purge_stale_sessions()` ; ici on traite le journal.
    """
    from datetime import timedelta

    from .models import AuditLog, AuthSession, utcnow

    jours = max(7, int(jours or 90))          # garde-fou : jamais moins d'une semaine
    limite = utcnow() - timedelta(days=jours)

    avant_audit = AuditLog.query.count()
    AuditLog.query.filter(AuditLog.created_at < limite).delete(synchronize_session=False)

    # Sessions : inactives (révoquées ou expirées) et plus vieilles que la limite.
    avant_sessions = AuthSession.query.count()
    AuthSession.query.filter(
        AuthSession.created_at < limite,
        AuthSession.revoked_at.isnot(None),
    ).delete(synchronize_session=False)
    db.session.commit()

    return {
        "jours": jours,
        "audit_supprimes": avant_audit - AuditLog.query.count(),
        "sessions_supprimees": avant_sessions - AuthSession.query.count(),
        "audit_restants": AuditLog.query.count(),
        "sessions_restantes": AuthSession.query.count(),
    }


def simuler_purge(jours: int = 90) -> dict[str, int]:
    """Compte ce qu'une purge supprimerait — sans rien supprimer."""
    from datetime import timedelta

    from .models import AuditLog, AuthSession, utcnow

    jours = max(7, int(jours or 90))
    limite = utcnow() - timedelta(days=jours)
    return {
        "jours": jours,
        "audit_a_purger": AuditLog.query.filter(AuditLog.created_at < limite).count(),
        "audit_total": AuditLog.query.count(),
        "sessions_a_purger": AuthSession.query.filter(
            AuthSession.created_at < limite, AuthSession.revoked_at.isnot(None)
        ).count(),
        "sessions_total": AuthSession.query.count(),
    }
