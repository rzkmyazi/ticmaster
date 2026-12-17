# -*- coding: utf-8 -*-
"""Accès au parcours A2.1 — la décision vient du serveur, jamais du navigateur.

Le cahier des charges est une restriction absolue : le programme A2.1 est
réservé aux élèves dont le niveau enregistré est **A2**. Ni un élève A1, ni
un élève B1 ne doivent pouvoir ouvrir une leçon, un exercice ou une évaluation
A2 — pas même en tapant l'URL à la main ni en appelant l'API directement.

Ce module ne modifie **aucun** rôle existant et ne touche à aucune autre
fonctionnalité :

* les administrateurs et super-administrateurs conservent leurs droits ;
* un étudiant Deutsch de niveau A2 obtient l'accès complet ;
* une autorisation exceptionnelle (`DeutschPermission`, kind `niveau` ou
  `lecon`) accorde un accès supplémentaire, comme pour les autres parcours ;
* tout le reste reçoit un 403, en HTML pour une page et en JSON pour une API.
"""
from __future__ import annotations

from flask import abort, g, jsonify, render_template, request

from .models import (DeutschPermission, ROLE_ADMIN, ROLE_DEUTSCH, ROLE_SUPER_ADMIN,
                     User)

#: Le niveau exigé par ce parcours.
NIVEAU_A2 = "A2"

#: Message affiché sur une page A2 refusée.
MESSAGE_TITRE = "🔒 Dieser Kurs ist gesperrt !"
MESSAGE_TEXTE = (
    "Ce cours de niveau A2 est réservé aux élèves dont le niveau enregistré "
    "est A2. Ton compte est au niveau {niveau} : ce programme ne t'est pas "
    "encore ouvert. Contacte ton administrateur si tu penses que c'est une "
    "erreur."
)


def _role(user) -> str:
    return (getattr(user, "role", "") or "").strip()


def est_admin(user) -> bool:
    """Les administrateurs et super-administrateurs gardent leurs droits."""
    return _role(user) in (ROLE_ADMIN, ROLE_SUPER_ADMIN)


def est_etudiant_deutsch(user) -> bool:
    return _role(user) == ROLE_DEUTSCH


def niveau_de(user) -> str:
    return (getattr(user, "deutsch_level", "") or "").strip().upper()


def permissions_actives(user) -> list[DeutschPermission]:
    if user is None or getattr(user, "id", None) is None:
        return []
    return (DeutschPermission.query
            .filter(DeutschPermission.user_id == user.id,
                    DeutschPermission.revoked_at.is_(None))
            .order_by(DeutschPermission.created_at.desc())
            .all())


def autorise_niveau(user) -> bool:
    """Le compte peut-il ouvrir l'ensemble du parcours A2.1 ?"""
    if user is None or getattr(user, "id", None) is None:
        return False
    if est_admin(user):
        return True
    if not est_etudiant_deutsch(user):
        return False
    if niveau_de(user) == NIVEAU_A2:
        return True
    # Autorisation exceptionnelle « niveau A2 » ( Super Admin ).
    return any(p.kind == "niveau" and (p.target or "").strip().upper() == NIVEAU_A2
               for p in permissions_actives(user))


def autorise_lecon(user, cle: str) -> bool:
    """Le compte peut-il ouvrir CETTE leçon A2 ?

    Même règle que pour le parcours entier, plus l'autorisation exceptionnelle
    de chapitre : un accès nommé ne doit jamais ouvrir les autres leçons.
    """
    if not cle:
        return False
    if autorise_niveau(user):
        return True
    if user is None or not est_etudiant_deutsch(user):
        return False
    return any(p.kind == "lecon" and (p.target or "").strip().lower() == cle.lower()
               for p in permissions_actives(user))


def autorise_exercice(user, ex) -> bool:
    """Un exercice s'ouvre avec la leçon dont il dépend (jamais seul)."""
    if autorise_niveau(user):
        return True
    lecon_cle = getattr(ex, "lecon_cle", "") or ""
    return autorise_lecon(user, lecon_cle) if lecon_cle else False


# ---------------------------------------------------------------------------
# La garde : une requête interdite n'atteint jamais la vue
# ---------------------------------------------------------------------------
def reponse_refus(espace: str = "Parcours A2.1"):
    """403 lisible pour une page, 403 JSON pour une API."""
    veut_json = ("/api/" in request.path
                 or (request.accept_mimetypes.best or "").startswith("application/json")
                 or request.is_json)
    niveau = niveau_de(getattr(g, "user", None)) or "inconnu"
    if veut_json:
        return jsonify({
            "ok": False,
            "error": "Accès non autorisé : le parcours A2.1 est réservé aux élèves A2.",
            "espace": espace,
            "niveau_requis": NIVEAU_A2,
        }), 403
    return render_template(
        "allemagne/a2/refus.html", espace=espace, niveau=niveau,
        titre=MESSAGE_TITRE,
        message=MESSAGE_TEXTE.format(niveau=niveau or "inconnu")), 403


def garde_parcours(user) -> bool:
    """Vrai si la requête courante peut entrer dans le parcours A2.1."""
    return autorise_niveau(user)


def garde_lecon(user, cle: str) -> bool:
    return autorise_lecon(user, cle)


def abort_si_non_autorise(user, cle: str = "") -> None:
    """Petit utilitaire de vue : 403 immédiat si le compte n'a pas le droit."""
    if cle:
        if not garde_lecon(user, cle):
            abort(403)
    elif not garde_parcours(user):
        abort(403)
