# -*- coding: utf-8 -*-
"""Build 1.040.0 — accès aux cours d'allemand et espaces réservés.

Trois idées, et une seule règle : **le serveur décide.**

1. **Le niveau principal** d'un étudiant Deutsch vit dans `User.deutsch_level`.
2. **Les autorisations exceptionnelles** vivent dans `DeutschPermission` :
   un niveau entier ou un chapitre précis, avec la date, l'auteur et la
   trace d'un éventuel retrait.
3. **Le reste de l'application lui est fermé** : ses six espaces scolaires
   (cours, devoirs, bibliothèque, modules, examens, Battle Étudiants) sont
   bloqués ici, avant même d'atteindre la vue — une URL tapée à la main ne
   passe pas, un appel d'API non plus.

Ce module ne modifie **aucun** autre rôle : un « Élève », un « Admin » ou un
« Super Admin » obtient `Acces.complet = True` et retrouve exactement le
comportement d'avant.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from flask import abort, g, jsonify, redirect, render_template, request, url_for

from .extensions import db
from .models import (DeutschPermission, NIVEAUX_DEUTSCH, ROLE_DEUTSCH, User)

#: Niveaux « scolaires » du parcours. « AUP » reste un bonus ouvert à part.
NIVEAUX_SCOLAIRES = NIVEAUX_DEUTSCH

#: Préfixes d'URL totalement fermés à un étudiant Deutsch.
ESPACES_FERMES = {
    "learning.": "Mes cours",
    "devoirs.": "Mes devoirs",
    "bibliotheque.": "Bibliothèque",
    "exam.": "Examens trimestriels",
    "emploi_du_temps.": "Emploi du temps",
    "creatif.": "Vue créative",
    "admin.": "Espace d'administration",
}

#: Pages scolaires qui n'ont pas de sens ici : on renvoie vers l'espace allemand.
PAGES_DETOURNEES = {
    "user.my_progress": "allemagne.progression",
    "user.my_bulletin": "allemagne.progression",
    "user.history": "allemagne.progression",
    "user.leaderboard": "allemagne.progression",
    "social.battle_home": "social.battle_allemagne_home",
}

#: Message affiché sur une leçon non autorisée (demandé mot pour mot).
MESSAGE_VERROU_TITRE = "🔒 Dieser Kurs ist gesperrt !"
MESSAGE_VERROU_TEXTE = ("Ce cours est verrouillé ! "
                        "Tu n'as pas encore l'autorisation d'accéder à ce niveau. "
                        "Contacte ton administrateur pour obtenir un accès.")


@dataclass
class Acces:
    """Ce qu'un compte a le droit d'ouvrir dans le parcours allemand."""

    complet: bool = True
    principal: str = ""
    niveaux: set = field(default_factory=set)
    lecons: set = field(default_factory=set)
    permissions: list = field(default_factory=list)

    def niveau_ouvert(self, niveau: str) -> bool:
        return self.complet or niveau in self.niveaux

    def lecon_ouverte(self, cle: str) -> bool:
        """Le chapitre est-il **nommément** offert ? (jamais vrai pour un compte
        complet : lui, tout est déjà ouvert, il n'a pas besoin d'exception.)"""
        return cle in self.lecons


def est_etudiant_deutsch(user) -> bool:
    return bool(user is not None and getattr(user, "role", "") == ROLE_DEUTSCH)


def permissions_actives(user) -> list[DeutschPermission]:
    """Autorisations encore valides, les plus récentes d'abord."""
    if user is None or user.id is None:
        return []
    return (DeutschPermission.query
            .filter(DeutschPermission.user_id == user.id,
                    DeutschPermission.revoked_at.is_(None))
            .order_by(DeutschPermission.created_at.desc())
            .all())


def acces_de(user) -> Acces:
    """Calcule l'accès réel, uniquement à partir de la base."""
    if not est_etudiant_deutsch(user):
        return Acces(complet=True)
    principal = (user.deutsch_level or "A1").upper()
    if principal not in NIVEAUX_SCOLAIRES:
        principal = "A1"
    niveaux = {principal}
    lecons: set[str] = set()
    actives = permissions_actives(user)
    for permission in actives:
        cible = (permission.target or "").strip()
        if permission.kind == "niveau" and cible.upper() in NIVEAUX_SCOLAIRES:
            niveaux.add(cible.upper())
        elif permission.kind == "lecon" and cible:
            lecons.add(cible.lower())
    return Acces(complet=False, principal=principal, niveaux=niveaux,
                 lecons=lecons, permissions=actives)


def peut_ouvrir_lecon(user, cle: str) -> bool:
    """Le chapitre est-il autorisé pour ce compte ? (niveau ou chapitre offert)"""
    acces = acces_de(user)
    if acces.complet:
        return True
    from . import deutsch
    contenu = deutsch.par_cle(cle)
    if contenu is None:
        return False
    if contenu["niveau"] == "AUP":
        # Le parcours Au Pair suit la progression : il n'est pas un niveau
        # scolaire fermé, il reste accessible dès qu'il est déverrouillé.
        return True
    return acces.niveau_ouvert(contenu["niveau"]) or acces.lecon_ouverte(cle)


def niveaux_pour_battle(user):
    """Niveaux autorisés dans la Battle Allemagne (None = tous)."""
    acces = acces_de(user)
    if acces.complet:
        return None
    return set(acces.niveaux)


def niveau_visible(user, niveau: str) -> bool:
    return acces_de(user).niveau_ouvert(niveau)


# ---------------------------------------------------------------------------
# La garde : une requête interdite n'atteint jamais la vue
# ---------------------------------------------------------------------------
def _reponse_refus(espace: str):
    """403 lisible pour une page, 403 JSON pour une API."""
    veut_json = (request.path.startswith("/api/")
                 or (request.accept_mimetypes.best or "").startswith("application/json")
                 or request.is_json)
    if veut_json:
        return jsonify({"ok": False, "error": "Accès non autorisé pour un compte Deutsch.",
                        "espace": espace}), 403
    return render_template("allemagne/refus.html", espace=espace,
                           titre="Espace réservé aux élèves du programme",
                           message=("Ton compte est un compte d'apprentissage de "
                                    "l'allemand : cet espace ne fait pas partie de ton "
                                    "programme. Retourne dans « Aller en Allemagne » "
                                    "pour continuer tes leçons.")), 403


def installer_garde(app) -> None:
    """Branche la garde sur l'application (avant chaque requête)."""

    @app.before_request
    def _garde_deutsch():          # noqa: D401 — nom parlant dans les traces
        utilisateur = getattr(g, "user", None)
        if not est_etudiant_deutsch(utilisateur):
            return None
        point = request.endpoint
        if not point or point == "static" or point.startswith("static."):
            return None

        for prefixe, espace in ESPACES_FERMES.items():
            if point.startswith(prefixe):
                return _reponse_refus(espace)

        if point in PAGES_DETOURNEES:
            return redirect(url_for(PAGES_DETOURNEES[point]))

        # Une salle de battle de l'arène Étudiants reste fermée, même avec le
        # bon code : seule l'arène Allemagne est ouverte à ces comptes.
        if point == "social.battle_room":
            from .models import BattleRoom
            code = (request.view_args or {}).get("code", "")
            salle = BattleRoom.query.filter_by(code=(code or "").upper()).first()
            if salle is not None and (salle.universe or "etudiants") != "allemagne":
                return redirect(url_for("social.battle_allemagne_home"))
        return None


# ---------------------------------------------------------------------------
# Lecture d'une cible saisie par la Super Admin (jamais crue sur parole)
# ---------------------------------------------------------------------------
def cible_valide(kind: str, target: str) -> tuple[str, str]:
    """Normalise une autorisation ; renvoie (kind, target) ou lève ValueError."""
    from . import deutsch

    kind = (kind or "").strip().lower()
    target = (target or "").strip()
    if kind == "niveau":
        cible = target.upper()
        if cible not in NIVEAUX_SCOLAIRES:
            raise ValueError("Niveau inconnu.")
        return kind, cible
    if kind == "lecon":
        contenu = deutsch.par_cle(target.lower())
        if contenu is None:
            raise ValueError("Leçon inconnue.")
        return kind, contenu["cle"]
    raise ValueError("Type d'autorisation inconnu.")


def accorder(user: User, kind: str, target: str, auteur: User, note: str = "") -> DeutschPermission:
    """Pose une autorisation (idempotent : on ne crée pas de doublon)."""
    kind, target = cible_valide(kind, target)
    existante = (DeutschPermission.query
                 .filter_by(user_id=user.id, kind=kind, target=target,
                            revoked_at=None)
                 .first())
    if existante is not None:
        return existante
    permission = DeutschPermission(user_id=user.id, kind=kind, target=target,
                                   note=(note or "")[:200],
                                   granted_by_id=getattr(auteur, "id", None))
    db.session.add(permission)
    db.session.commit()
    return permission


def retirer(permission: DeutschPermission, auteur: User) -> None:
    from .models import utcnow

    if permission is None or permission.revoked_at is not None:
        return
    permission.revoked_at = utcnow()
    permission.revoked_by_id = getattr(auteur, "id", None)
    db.session.commit()


def resume(user: User) -> dict:
    """Résumé pour les tableaux de bord : niveau, niveaux ouverts, nombre de leçons."""
    from . import deutsch

    acces = acces_de(user)
    lecons_autorisees = [
        lecon for lecon in deutsch.lecons_ordonnees()
        if acces.complet or lecon["niveau"] == "AUP"
        or acces.niveau_ouvert(lecon["niveau"]) or acces.lecon_ouverte(lecon["cle"])
    ]
    return {
        "complet": acces.complet,
        "principal": acces.principal,
        "niveaux": sorted(acces.niveaux),
        "lecons": lecons_autorisees,
        "permissions": permissions_actives(user),
    }
