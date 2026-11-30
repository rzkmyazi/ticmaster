#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TIC MASTER — réinitialisation d'un accès (Aupairworld MADA).

À quoi cela sert : retrouver l'accès à un compte **sans connaître l'ancien mot
de passe**. C'est le seul moyen prévu pour le compte du fondateur, puisque le
parcours « mot de passe oublié » du site exige… l'accord d'un super
administrateur : si c'est le super administrateur qui est bloqué, personne ne
peut valider la demande.

Ce script s'exécute **sur le serveur** (ou depuis un poste qui a la chaîne de
connexion de la base). Pouvoir le lancer prouve qu'on contrôle l'infrastructure.

Ce qu'il fait, dans l'ordre :

  1. il refuse de tourner sans `--confirmer` (aucune surprise) ;
  2. il génère un mot de passe fort, ou utilise celui fourni ;
  3. il remplace l'empreinte du compte (Argon2id, comme le site) ;
  4. il **ferme toutes les sessions ouvertes** du compte — un mot de passe
     changé doit déconnecter partout, c'est le point ;
  5. il remet à zéro les échecs et le verrouillage éventuel ;
  6. il exige un changement de mot de passe à la prochaine connexion ;
  7. il inscrit l'opération au journal d'audit (`acces.reinitialise`) ;
  8. il **relit la base** pour prouver que le nouveau mot de passe fonctionne.

Usage
-----
    # voir les comptes (aucune modification)
    python3 tools/reinitialiser_acces.py --lister

    # simuler sans écrire
    python3 tools/reinitialiser_acces.py --compte Aupairworld Mada

    # réinitialiser pour de vrai (mot de passe généré)
    python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --confirmer

    # imposer soi-même le nouveau mot de passe
    python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --mot-de-passe 'Nouveau#2026!' --confirmer

    # sur la base de production
    DATABASE_URL="postgresql://…" python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --confirmer
"""
from __future__ import annotations

import argparse
import os
import secrets
import string
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from sqlalchemy import select  # noqa: E402

from app import create_app  # noqa: E402
from app.extensions import db  # noqa: E402
from app.models import AuditLog, AuthSession, User, utcnow  # noqa: E402

SYMBOLES = "!@#$%&*?-_=+"


def mot_de_passe_fort(longueur: int = 18) -> str:
    """Mot de passe aléatoire qui respecte la politique du site."""
    alphabet = string.ascii_letters + string.digits + SYMBOLES
    while True:
        candidat = "".join(secrets.choice(alphabet) for _ in range(longueur))
        if (any(c.islower() for c in candidat) and any(c.isupper() for c in candidat)
                and any(c.isdigit() for c in candidat)
                and any(c in SYMBOLES for c in candidat)):
            return candidat


def masquer(url: str) -> str:
    if "://" not in url:
        return url
    tete, reste = url.split("://", 1)
    if "@" in reste:
        return f"{tete}://***@{reste.split('@', 1)[1]}"
    return url


def lister(app) -> int:
    with app.app_context():
        lignes = db.session.execute(
            select(User.username, User.full_name, User.role, User.status,
                   User.must_change_password, User.last_login_at)
            .order_by(User.role.desc(), User.username)
        ).all()
        print(f"{'IDENTIFIANT':22s} {'RÔLE':13s} {'ÉTAT':10s} {'DERNIÈRE CONNEXION':20s} NOM")
        for username, nom, role, statut, change, derniere in lignes:
            quand = derniere.strftime("%d/%m/%Y %H:%M") if derniere else "—"
            drapeau = " (doit changer)" if change else ""
            print(f"{username:22s} {role:13s} {statut:10s} {quand:20s} {nom}{drapeau}")
        print(f"\n{len(lignes)} compte(s). Aucune donnée n'a été modifiée.")
    return 0


def reinitialiser(app, identifiant: str, nouveau: str | None, confirmer: bool) -> int:
    with app.app_context():
        user = User.query.filter(db.func.lower(User.username) == identifiant.lower()).first()
        if user is None:
            # un identifiant peut aussi être un pseudo ou un e-mail
            user = (User.query.filter(db.func.lower(User.pseudo) == identifiant.lower()).first()
                    or User.query.filter(db.func.lower(User.email) == identifiant.lower()).first())
        if user is None:
            print(f"✘ Aucun compte ne correspond à « {identifiant} ».")
            print("  Utilisez --lister pour afficher les identifiants existants.")
            return 2

        nouveau = nouveau or mot_de_passe_fort()
        sessions = AuthSession.query.filter_by(user_id=user.id).count()

        print(f"Compte        : {user.username} ({user.role}, {user.status})")
        print(f"Nom           : {user.full_name}")
        print(f"Sessions      : {sessions} session(s) ouverte(s) — elles seront fermées")
        print(f"Nouveau mot de passe : {'*' * len(nouveau)}")
        if user.role in ("super_admin", "admin"):
            print("⚠ Compte à privilèges : vérifiez que c'est bien le compte voulu.")

        if not confirmer:
            print("\nSimulation : rien n'a été modifié.")
            print("Relancez avec --confirmer pour appliquer.")
            return 0

        user.set_password(nouveau)
        user.must_change_password = True
        user.password_changed_at = utcnow()
        user.failed_attempts = 0
        user.locked_until = None
        fermees = AuthSession.query.filter_by(user_id=user.id).delete(synchronize_session=False)
        db.session.add(AuditLog(
            actor_id=None,
            actor_label="outil:reinitialiser_acces",
            action="acces.reinitialise",
            target=user.username,
            details=f"sessions fermées={fermees}",
        ))
        db.session.commit()

        # Preuve : on relit la base et on vérifie l'empreinte enregistrée.
        db.session.expire_all()
        relu = db.session.get(User, user.id)
        if not relu.check_password(nouveau):
            print("✘ L'empreinte relue ne correspond pas : opération à refaire.")
            return 3

        print(f"\n✔ Mot de passe réinitialisé pour {relu.username}")
        print(f"  {fermees} session(s) fermée(s), verrouillage et échecs remis à zéro.")
        print(f"  Journal d'audit : acces.reinitialise → {relu.username}")
        print()
        print("  ┌──────────────────────────────────────────────────────────┐")
        print(f"  │  Nouveau mot de passe : {nouveau:<32s}│")
        print("  └──────────────────────────────────────────────────────────┘")
        print("  Notez-le maintenant : il n'est enregistré nulle part en clair.")
        print("  Le site le redemandera une fois (changement obligatoire à la connexion).")
        return 0


def main() -> int:
    parseur = argparse.ArgumentParser(description="Réinitialisation d'un accès TIC MASTER")
    parseur.add_argument("--compte", help="identifiant, pseudo ou e-mail du compte")
    parseur.add_argument("--mot-de-passe", dest="mot_de_passe",
                         help="nouveau mot de passe (sinon, généré aléatoirement)")
    parseur.add_argument("--confirmer", action="store_true",
                         help="applique réellement la réinitialisation")
    parseur.add_argument("--lister", action="store_true", help="affiche les comptes et quitte")
    args = parseur.parse_args()

    os.environ.setdefault("FLASK_ENV", "production")
    app = create_app()

    with app.app_context():
        url = str(db.engine.url)
    print(f"Base de données : {masquer(url)}\n")

    if args.lister:
        return lister(app)
    if not args.compte:
        parseur.print_help()
        return 1
    return reinitialiser(app, args.compte, args.mot_de_passe, args.confirmer)


if __name__ == "__main__":
    sys.exit(main())
