# -*- coding: utf-8 -*-
"""Devoirs — publication par les professeurs, rendu par les élèves.

Règles appliquées par ce module (aucune n'est laissée au hasard côté client) :

* **Un professeur ne publie que sur ses propres cours** (`can_manage_module`).
  Le fondateur peut tout gérer ; un élève ne crée rien.
* **Un élève ne voit que les devoirs publiés de son niveau** (`restrict_modules`),
  et jamais ceux des autres.
* **Un élève ne peut pas modifier une note** : il n'existe aucune route qui
  accepte un score venant d'un élève. La notation passe par `noter_rendu`,
  réservée au professeur propriétaire du cours ou au fondateur.
* **Un seul rendu par élève et par devoir** : contrainte d'unicité en base et
  mise à jour de la ligne existante au lieu d'en créer une seconde.
* **Aucun fichier n'est exécuté** : extensions limitées, nom aléatoire sur le
  disque, service en pièce jointe.
"""
from __future__ import annotations

import secrets
from datetime import datetime
from pathlib import Path

from flask import current_app

from .extensions import db
from .models import (
    Assignment, AssignmentSubmission, EXTENSIONS_RENDU, TAILLE_MAX_RENDU, utcnow,
)
from .notifications import notify_many
from .security.core import log_audit


# ---------------------------------------------------------------------------
# Lecture / contrôle d'accès
# ---------------------------------------------------------------------------
def devoirs_visibles(user, inclure_archives: bool = False):
    """Requête des devoirs que cette personne peut consulter.

    - fondateur : tout ;
    - professeur : les devoirs de ses cours ;
    - élève : les devoirs **publiés** des cours de son niveau.
    """
    from .ownership import sees_everything
    from .levels import restrict_modules

    requete = Assignment.query.join(Assignment.module)
    if sees_everything(user):
        pass
    elif getattr(user, "is_admin", False):
        from .ownership import owned_module_ids

        ids = owned_module_ids(user) or set()
        requete = requete.filter(Assignment.module_id.in_(ids))
    else:
        from .models import Module

        sous_requete = restrict_modules(db.session.query(Module.id), user).subquery()
        requete = requete.filter(Assignment.module_id.in_(db.session.query(sous_requete.c.id)))
        requete = requete.filter(Assignment.status == "publie")

    if not inclure_archives:
        requete = requete.filter(Assignment.status != "archive")
    return requete


def peut_voir_devoir(user, devoir: Assignment) -> bool:
    """Contrôle fin : l'élève ne doit jamais ouvrir un brouillon."""
    from .ownership import can_manage_module, sees_everything

    if sees_everything(user) or getattr(user, "is_admin", False):
        return can_manage_module(user, devoir.module) or sees_everything(user)
    if devoir.status != "publie":
        return False
    from .levels import may_study

    return may_study(user, devoir.module)


def peut_noter(user, devoir: Assignment) -> bool:
    """Seul le professeur propriétaire du cours (ou le fondateur) note."""
    from .ownership import can_manage_module, sees_everything

    return sees_everything(user) or can_manage_module(user, devoir.module)


# ---------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------
def echeance_lisible(devoir: Assignment, maintenant: datetime | None = None) -> dict:
    """État de l'échéance, en clair, pour l'affichage."""
    maintenant = maintenant or utcnow()
    if not devoir.due_at:
        return {"texte": "Sans échéance", "etat": "libre", "restant": None}
    restant = devoir.due_at - maintenant
    secondes = restant.total_seconds()
    if secondes < 0:
        heures = int(-secondes // 3600)
        return {
            "texte": f"Échéance dépassée depuis {heures} h" if heures else "Échéance dépassée",
            "etat": "depassee",
            "restant": int(secondes),
        }
    if secondes < 86400:
        heures = max(1, int(secondes // 3600))
        return {"texte": f"Il reste {heures} h", "etat": "proche", "restant": int(secondes)}
    jours = int(secondes // 86400)
    return {
        "texte": f"Il reste {jours} jour{'s' if jours > 1 else ''}",
        "etat": "ok",
        "restant": int(secondes),
    }


def peut_rendre(devoir: Assignment, rendu, maintenant: datetime | None = None) -> tuple[bool, str]:
    """L'élève peut-il (re)déposer un travail ? (booléen, raison en clair)."""
    maintenant = maintenant or utcnow()
    if not devoir.est_publie:
        return False, "Ce devoir n'est pas ouvert."
    if devoir.est_archive:
        return False, "Ce devoir a été archivé."
    if devoir.echeance_depassee(maintenant) and not devoir.allow_late:
        return False, "L'échéance est dépassée : le dépôt est fermé."
    if rendu is not None and rendu.est_note:
        return False, "Votre travail a été corrigé : il n'est plus modifiable."
    return True, ""


def enregistrer_rendu(devoir: Assignment, eleve, texte: str, fichier) -> tuple[AssignmentSubmission | None, str]:
    """Crée ou met à jour le rendu d'un élève. Retourne (rendu, message d'erreur)."""
    maintenant = utcnow()
    rendu = devoir.rendu_de(eleve.id)
    autorise, raison = peut_rendre(devoir, rendu, maintenant)
    if not autorise:
        return None, raison

    texte = (texte or "").strip()
    if len(texte) > 20000:
        return None, "Votre réponse écrite est trop longue (20 000 caractères maximum)."

    nom_stocke = nom_original = ""
    taille = 0
    if fichier is not None and getattr(fichier, "filename", ""):
        nom_stocke, nom_original, taille, erreur = _enregistrer_fichier(fichier)
        if erreur:
            return None, erreur

    if devoir.require_file and not nom_stocke and not (rendu and rendu.file_stored):
        return None, "Ce devoir exige un fichier : joignez votre travail."
    if not texte and not nom_stocke and not (rendu and (rendu.body or rendu.file_stored)):
        return None, "Ajoutez une réponse écrite ou un fichier."

    tardif = devoir.echeance_depassee(maintenant)
    if rendu is None:
        rendu = AssignmentSubmission(
            assignment_id=devoir.id,
            user_id=eleve.id,
            body=texte,
            file_stored=nom_stocke or None,
            file_name=nom_original or None,
            file_size=taille,
            submitted_at=maintenant,
            late=tardif,
        )
        db.session.add(rendu)
    else:
        # Mise à jour : on ne remplace le fichier que si un nouveau est envoyé.
        rendu.body = texte or rendu.body
        if nom_stocke:
            _supprimer_fichier(rendu.file_stored)
            rendu.file_stored = nom_stocke
            rendu.file_name = nom_original
            rendu.file_size = taille
        rendu.updated_at = maintenant
        rendu.late = tardif or bool(rendu.late)

    db.session.commit()
    log_audit("devoir.rendu", target=eleve.username,
              details=f"devoir={devoir.id} tardif={1 if tardif else 0}")
    return rendu, ""


def noter_rendu(devoir: Assignment, rendu: AssignmentSubmission, score, feedback: str,
                correcteur) -> tuple[bool, str]:
    """Note un rendu. `score` vient **exclusivement** du professeur."""
    try:
        valeur = float(str(score).replace(",", "."))
    except (TypeError, ValueError):
        return False, "La note doit être un nombre."
    maximum = devoir.max_score or 20
    if valeur < 0 or valeur > maximum:
        return False, f"La note doit être comprise entre 0 et {maximum}."
    rendu.score = round(valeur, 2)
    rendu.feedback = (feedback or "").strip()[:4000]
    rendu.graded_at = utcnow()
    rendu.graded_by = getattr(correcteur, "id", None)
    db.session.commit()
    log_audit("devoir.note", target=rendu.student.username if rendu.student else "",
              details=f"devoir={devoir.id} note={rendu.score}/{maximum}")
    from .notifications import notify

    notify(
        rendu.user_id, "note", f"Devoir corrigé : {devoir.title}",
        f"Note : {rendu.score:g}/{maximum}. Consultez le commentaire de votre professeur.",
        url=f"/devoirs/{devoir.id}", actor=correcteur, dedupe_hours=0,
        dedupe_key=f"devoir-note:{devoir.id}:{rendu.id}:{rendu.graded_at}",
    )
    return True, ""


def publier(devoir: Assignment, acteur) -> int:
    """Publie un devoir et prévient les élèves concernés. Retourne le nombre prévenu."""
    if devoir.est_publie:
        return 0
    devoir.status = "publie"
    devoir.published_at = utcnow()
    db.session.commit()
    log_audit("devoir.publier", target=devoir.title, details=f"devoir={devoir.id}")

    destinataires = _eleves_du_module(devoir)
    if not destinataires:
        return 0
    echeance = ""
    if devoir.due_at:
        echeance = f" À rendre avant le {devoir.due_at.strftime('%d/%m/%Y à %H:%M')}."
    return notify_many(
        destinataires, "devoir", f"Nouveau devoir : {devoir.title}",
        f"{devoir.module.title if devoir.module else ''}.{echeance}".strip(". "),
        url=f"/devoirs/{devoir.id}", actor=acteur,
        dedupe_hours=0, dedupe_key=f"devoir:{devoir.id}",
    )


def _eleves_du_module(devoir: Assignment) -> list[int]:
    """Identifiants des élèves qui doivent voir ce devoir."""
    from .models import Module, User, ROLE_USER
    from .levels import open_to_all, student_level

    module = devoir.module or db.session.get(Module, devoir.module_id)
    requete = User.query.filter(User.role == ROLE_USER, User.status == "active")
    if module is not None and not open_to_all():
        niveau = module.level
        if niveau:
            requete = requete.filter(User.study_level == niveau)
    return [u.id for u in requete.all()]


# ---------------------------------------------------------------------------
# Fichiers
# ---------------------------------------------------------------------------
def _enregistrer_fichier(fichier) -> tuple[str, str, int, str]:
    """Valide et enregistre un rendu. Retourne (stocké, original, taille, erreur)."""
    original = (fichier.filename or "").strip()
    extension = original.rsplit(".", 1)[-1].lower() if "." in original else ""
    if extension not in EXTENSIONS_RENDU:
        autorisees = ", ".join(sorted(EXTENSIONS_RENDU))
        return "", "", 0, f"Format non accepté ({extension or 'inconnu'}). Formats autorisés : {autorisees}."

    dossier = Path(current_app.config["UPLOAD_FOLDER"]) / "devoirs"
    dossier.mkdir(parents=True, exist_ok=True)
    stocke = f"{secrets.token_hex(16)}.{extension}"
    cible = dossier / stocke
    fichier.save(cible)
    taille = cible.stat().st_size
    if taille == 0:
        cible.unlink(missing_ok=True)
        return "", "", 0, "Le fichier envoyé est vide."
    if taille > TAILLE_MAX_RENDU:
        cible.unlink(missing_ok=True)
        return "", "", 0, "Fichier trop volumineux (12 Mo maximum)."
    return stocke, original[:255], taille, ""


def chemin_rendu(rendu: AssignmentSubmission):
    """Chemin disque d'un rendu, ou None s'il n'y a pas de fichier."""
    if not rendu or not rendu.file_stored:
        return None
    # Le nom est généré par nous (`token_hex`), mais on refuse toute remontée
    # de répertoire au cas où la valeur viendrait d'une base ancienne.
    if "/" in rendu.file_stored or "\\" in rendu.file_stored or ".." in rendu.file_stored:
        return None
    chemin = Path(current_app.config["UPLOAD_FOLDER"]) / "devoirs" / rendu.file_stored
    return chemin if chemin.exists() else None


def _supprimer_fichier(nom_stocke: str | None) -> None:
    if not nom_stocke or "/" in nom_stocke or ".." in nom_stocke:
        return
    chemin = Path(current_app.config["UPLOAD_FOLDER"]) / "devoirs" / nom_stocke
    try:
        chemin.unlink(missing_ok=True)
    except OSError:
        current_app.logger.warning("Rendu non supprimé : %s", chemin)


def taille_lisible(octets: int | None) -> str:
    octets = octets or 0
    if octets < 1024:
        return f"{octets} o"
    if octets < 1024 * 1024:
        return f"{octets / 1024:.0f} Ko"
    return f"{octets / (1024 * 1024):.1f} Mo"
