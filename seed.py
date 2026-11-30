#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'installation et d'amorçage — TIC MASTER Aupairworld MADA

Exemples :
    python seed.py bootstrap          # tout-en-un, idempotent (production)
    python seed.py init --with-demo
    python seed.py superadmin --username AupairworldMada
    python seed.py seed
    python seed.py demo
    python seed.py reset-demo
"""
from __future__ import annotations

import argparse
import getpass
import os
import secrets
import sys

from app import create_app
from app.extensions import db
from app.models import (
    Announcement, Attempt, Category, Exercise, Lesson, Message, Module, Option, Question,
    Setting, Subject, User, ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, STATUS_ACTIVE,
)
from app.security.core import password_errors, password_ok, generate_password
from app.utils import slugify
from app.seed_content import ANNOUNCEMENTS, CATEGORIES, EXAMS, MODULES


def get_app():
    return create_app()


# ---------------------------------------------------------------------------
def cmd_init(args):
    app = get_app()
    with app.app_context():
        db.create_all()
        defaults = {
            "site_name": "TIC MASTER",
            "site_tagline": "Plateforme de formation aux Technologies de l'Information et de la Communication",
            "support_email": "support@ticmaster.local",
            "maintenance": "0",
            "maintenance_message": "",
        }
        for k, v in defaults.items():
            if not Setting.get(k):
                Setting.set(k, v)
        db.session.commit()
        print("✔ Base de données initialisée :", app.config["SQLALCHEMY_DATABASE_URI"].split("@")[-1])
    if args.with_demo:
        cmd_demo(args)


# ---------------------------------------------------------------------------
def cmd_superadmin(args):
    app = get_app()
    username = args.username or os.environ.get("SUPER_ADMIN_USERNAME", "AupairworldMada")
    password = os.environ.get("SUPER_ADMIN_PASSWORD") or args.password
    if not password:
        password = getpass.getpass("Mot de passe du SUPER ADMIN : ")
        confirm = getpass.getpass("Confirmez le mot de passe : ")
        if password != confirm:
            print("✘ Les mots de passe ne correspondent pas.")
            sys.exit(1)
    if not password_ok(password):
        print("✘ Mot de passe trop faible : il faut " + ", ".join(password_errors(password)) + ".")
        sys.exit(1)
    with app.app_context():
        db.create_all()
        existing = User.query.filter_by(username=username).first()
        if existing:
            existing.set_password(password)
            existing.role = ROLE_SUPER_ADMIN
            existing.status = STATUS_ACTIVE
            existing.must_change_password = False
            db.session.commit()
            print(f"✔ Mot de passe du SUPER ADMIN « {username} » mis à jour.")
            return
        user = User(username=username, full_name=args.full_name or "Aupairworld MADA",
                    email=args.email, role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE,
                    must_change_password=False, bio=args.bio or "Administrateur et fondateur de la plateforme TIC MASTER.")
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print(f"✔ SUPER ADMIN « {username} » créé avec succès.")
        print("  Aucune inscription publique n'existe : les comptes suivants seront créés par l'administration.")


# ---------------------------------------------------------------------------
def cmd_seed(args):
    app = get_app()
    with app.app_context():
        db.create_all()
        cats = {}
        for i, (name, desc, icon) in enumerate(CATEGORIES, start=1):
            # Build 1.027.0 — idempotence réelle : la V2.8 crée une catégorie
            # par matière (« Bureautique » porte alors le slug
            # ``tic-bureautique``). Chercher uniquement par slug réinsérait un
            # doublon et faisait échouer ``bootstrap`` sur la contrainte
            # d'unicité du nom. On reconnaît donc la catégorie par son slug
            # OU par son nom : rien n'est créé, renommé ni supprimé deux fois.
            slug = slugify(name)
            cat = Category.query.filter(
                db.or_(Category.slug == slug, Category.name == name)).first()
            if not cat:
                cat = Category(name=name, slug=slug, description=desc, icon=icon, order_index=i)
                db.session.add(cat)
                db.session.flush()
            cats[name] = cat

        icons = ["sparkles", "cpu", "settings", "file", "grid", "presentation",
                 "globe", "mail", "shield", "wifi", "code", "sparkles"]
        admin = User.query.filter(User.role.in_([ROLE_SUPER_ADMIN, ROLE_ADMIN])).order_by(User.id).first()
        # V2.5 : tout le programme de seed_content est un programme TIC. Sans ce
        # rattachement, les modules crees sur une base neuve resteraient sans
        # matiere et n'apparaitraient dans aucun onglet.
        tic = Subject.query.filter_by(slug="tic").first()
        created_modules = created_questions = 0
        for order, data in enumerate(MODULES, start=1):
            slug = slugify(data["title"])
            if Module.query.filter_by(slug=slug).first():
                continue
            module = Module(
                title=data["title"], slug=slug, summary=data.get("summary", ""),
                description=data.get("description", ""), level=data.get("level", ""),
                category_id=cats[data["category"]].id if data.get("category") in cats else None,
                order_index=order, status="published",
                icon=data.get("icon") or icons[(order - 1) % len(icons)],
                estimated_minutes=data.get("estimated_minutes", 60),
                subject_id=tic.id if tic else None,
                created_by=admin.id if admin else None,
            )
            db.session.add(module)
            db.session.flush()
            for li, (title, content) in enumerate(data["lessons"], start=1):
                lesson = Lesson(
                    module_id=module.id, title=title, content=content,
                    order_index=li, estimated_minutes=max(10, data.get("estimated_minutes", 60) // len(data["lessons"])),
                    published=True,
                )
                db.session.add(lesson)
            ex_data = data.get("exercise")
            if ex_data:
                ex = Exercise(title=ex_data["title"], description=ex_data.get("description", ""),
                              module_id=module.id, kind="exercise", duration_minutes=15,
                              pass_score=50, published=True, created_by=admin.id if admin else None)
                db.session.add(ex)
                db.session.flush()
                for qi, (text, options, correct, explanation) in enumerate(ex_data["questions"], start=1):
                    q = Question(exercise_id=ex.id, text=text, explanation=explanation, points=1, order_index=qi)
                    db.session.add(q)
                    db.session.flush()
                    for oi, opt_text in enumerate(options, start=1):
                        db.session.add(Option(question_id=q.id, text=opt_text,
                                              is_correct=(oi == correct), order_index=oi))
                    created_questions += 1
            created_modules += 1

        for ex_data in EXAMS:
            if Exercise.query.filter_by(title=ex_data["title"]).first():
                continue
            exam = Exercise(title=ex_data["title"], description=ex_data.get("description", ""),
                            kind="exam", term=ex_data["term"],
                            duration_minutes=ex_data["duration_minutes"],
                            pass_score=ex_data.get("pass_score", 50),
                            max_tab_violations=1, published=True, created_by=admin.id if admin else None)
            db.session.add(exam)
            db.session.flush()
            for qi, (text, options, correct, explanation) in enumerate(ex_data["questions"], start=1):
                q = Question(exercise_id=exam.id, text=text, explanation=explanation, points=1, order_index=qi)
                db.session.add(q)
                db.session.flush()
                for oi, opt_text in enumerate(options, start=1):
                    db.session.add(Option(question_id=q.id, text=opt_text,
                                          is_correct=(oi == correct), order_index=oi))
                created_questions += 1

        for title, body, published in ANNOUNCEMENTS:
            if not Announcement.query.filter_by(title=title).first():
                db.session.add(Announcement(title=title, body=body, published=published,
                                            created_by=admin.id if admin else None))

        db.session.commit()
        print(f"✔ Contenu pédagogique : {created_modules} module(s) créé(s), {created_questions} question(s).")
        print(f"  Modules disponibles : {Module.query.count()} | Exercices/examens : {Exercise.query.count()}")


# ---------------------------------------------------------------------------
def cmd_demo(args):
    app = get_app()
    with app.app_context():
        db.create_all()
        demo_admin = User.query.filter_by(username="admin.demo").first()
        if not demo_admin:
            demo_admin = User(username="admin.demo", full_name="Administrateur Démonstration",
                              email="admin.demo@ticmaster.local", role=ROLE_ADMIN, status=STATUS_ACTIVE,
                              must_change_password=False, avatar_color="#3b82f6",
                              bio="Compte de démonstration illustrant le rôle ADMIN (gestion des utilisateurs et des contenus).")
            demo_admin.set_password("AdminDemo2026!")
            db.session.add(demo_admin)

        demo_user = User.query.filter_by(username="apprenant").first()
        if not demo_user:
            demo_user = User(username="apprenant", full_name="Apprenant Démonstration",
                             email=None, role=ROLE_USER, status=STATUS_ACTIVE, must_change_password=False,
                             avatar_color="#22d3ee", study_level="Terminale",
                             bio="Compte de démonstration illustrant l'espace utilisateur.")
            demo_user.set_password("Apprenant2026!")
            db.session.add(demo_user)
        db.session.commit()
        print("✔ Comptes de démonstration prêts :")
        print("   • admin.demo / AdminDemo2026!      (ADMIN)")
        print("   • apprenant / Apprenant2026!       (UTILISATEUR — niveau Terminale)")
        print("  ⚠ À supprimer avant toute mise en production réelle.")


def cmd_reset_demo(args):
    app = get_app()
    with app.app_context():
        for username in ("admin.demo", "apprenant"):
            user = User.query.filter_by(username=username).first()
            if user:
                Attempt.query.filter_by(user_id=user.id).delete()
                Message.query.filter_by(sender_id=user.id).delete()
                db.session.delete(user)
        db.session.commit()
        print("✔ Comptes de démonstration supprimés.")



# ---------------------------------------------------------------------------
# Amorçage automatique (Render, conteneurs, premier démarrage)
# ---------------------------------------------------------------------------
def _wait_for_db(app, attempts: int = 12, delay: int = 5):
    """Sur Render, la base peut être indisponible quelques secondes au démarrage."""
    import time
    from sqlalchemy import text
    last = None
    for i in range(attempts):
        try:
            with app.app_context():
                db.session.execute(text("SELECT 1"))
                db.session.remove()
            return True
        except Exception as exc:  # pragma: no cover
            last = exc
            print(f"  … base indisponible (tentative {i + 1}/{attempts}) : {type(exc).__name__}")
            time.sleep(delay)
    print(f"✘ Base injoignable : {last}")
    return False


def cmd_bootstrap(args):
    """Idempotent : tables + paramètres + SUPER ADMIN + contenu pédagogique.

    Conçu pour être exécuté à chaque démarrage du conteneur (commande de start).
    - Ne modifie jamais le mot de passe d'un compte existant.
    - Ne crée les comptes de démonstration que si TIC_DEMO=1.
    - N'échoue pas si la base est momentanément indisponible.
    """
    app = get_app()
    if not _wait_for_db(app):
        print("✘ Amorçage abandonné (base indisponible).")
        return

    with app.app_context():
        db.create_all()
        for k, v in {
            "site_name": "TIC MASTER",
            "site_tagline": "Plateforme de formation aux Technologies de l'Information et de la Communication",
            "support_email": "support@ticmaster.local",
            "maintenance": "0",
            "maintenance_message": "",
        }.items():
            if not Setting.get(k):
                Setting.set(k, v)
        db.session.commit()

    # --- Super administrateur (jamais modifié s'il existe) ------------------
    username = os.environ.get("SUPER_ADMIN_USERNAME", "AupairworldMada").strip() or "AupairworldMada"
    with app.app_context():
        existing = User.query.filter_by(username=username).first()
    if existing:
        print(f"OK SUPER ADMIN « {username} » deja present - mot de passe inchange.")
    else:
        password = os.environ.get("SUPER_ADMIN_PASSWORD", "").strip()
        generated = False
        if password and not password_ok(password):
            print("!! SUPER_ADMIN_PASSWORD trop faible : generation automatique.")
            password = ""
        if not password:
            password = generate_password()
            generated = True
        with app.app_context():
            user = User(username=username, full_name=os.environ.get("SUPER_ADMIN_FULLNAME", "Aupairworld MADA"),
                        email=os.environ.get("SUPER_ADMIN_EMAIL") or None,
                        role=ROLE_SUPER_ADMIN, status=STATUS_ACTIVE, must_change_password=False,
                        bio="Administrateur et fondateur de la plateforme TIC MASTER.")
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
        print(f"OK SUPER ADMIN « {username} » cree.")
        if generated:
            print("  " + "=" * 58)
            print(f"  MOT DE PASSE INITIAL : {password}")
            print("  Notez-le, puis changez-le depuis « Mon profil ».")
            print("  " + "=" * 58)

    # --- Contenu pédagogique (idempotent) ----------------------------------
    class _Args:
        pass
    cmd_seed(_Args())

    # --- V2.5 : programme des autres matieres (idempotent) ------------------
    cmd_seed_subjects(_Args())

    # --- Comptes de démonstration (facultatif) -----------------------------
    if os.environ.get("TIC_DEMO", "0") == "1":
        cmd_demo(_Args())

    print("OK Amorçage termine.")


def cmd_sauvegarde(args):
    """P0 (audit 8/11/2026) : export complet de la base, sans terminal distant.

    Sur Render il n'y a ni `pg_dump` ni shell : cette commande produit un
    fichier `.json.gz` unique qui contient **toutes** les tables, y compris les
    images stockées en base. Elle est aussi disponible depuis l'interface
    (Administration → Sauvegarde) pour le fondateur.
    """
    from app.backup import exporter, nom_de_fichier

    app = get_app()
    with app.app_context():
        octets, rapport = exporter()
        chemin = args.sortie or nom_de_fichier()
        with open(chemin, "wb") as flux:
            flux.write(octets)
        print(f"✔ Sauvegarde écrite : {chemin}")
        print(f"  {rapport['lignes_total']} lignes, {rapport['tables']} tables, "
              f"{rapport['octets'] / 1024:.0f} Ko")
        vides = [t for t, n in rapport["detail"].items() if not n]
        if vides:
            print(f"  Tables vides (normal) : {', '.join(vides)}")


def cmd_restaurer(args):
    """Restaure une sauvegarde. Refuse d'écraser une base non vide sans --force."""
    from app.backup import restaurer

    app = get_app()
    with app.app_context():
        try:
            bilan = restaurer(args.source, forcer=args.force)
        except (RuntimeError, ValueError) as erreur:
            print(f"✘ {erreur}")
            sys.exit(1)
        total = sum(bilan.values())
        print(f"✔ Restauration terminée : {total} lignes dans {len(bilan)} tables.")
        for nom, nombre in sorted(bilan.items()):
            if nombre:
                print(f"   {nom:<26}{nombre:>7}")


def cmd_purger(args):
    """P0 (audit 8/11/2026) : purge des journaux au-delà de la rétention.

    Sans `--appliquer`, la commande ne fait que **compter** : c'est une
    simulation. Rien n'est supprimé sans le drapeau explicite.
    """
    from app.backup import purger_journaux, simuler_purge

    app = get_app()
    with app.app_context():
        if not args.appliquer:
            bilan = simuler_purge(args.jours)
            print(f"SIMULATION — rétention {bilan['jours']} jours")
            print(f"  journal d'audit : {bilan['audit_a_purger']} ligne(s) à purger "
                  f"sur {bilan['audit_total']}")
            print(f"  sessions révoquées : {bilan['sessions_a_purger']} sur {bilan['sessions_total']}")
            print("  Rien n'a été supprimé. Relancez avec --appliquer pour exécuter.")
            return
        bilan = purger_journaux(args.jours)
        print(f"✔ Purge à {bilan['jours']} jours : "
              f"{bilan['audit_supprimes']} ligne(s) de journal, "
              f"{bilan['sessions_supprimees']} session(s) révoquée(s) supprimée(s).")
        print(f"  Restent : {bilan['audit_restants']} entrées d'audit, "
              f"{bilan['sessions_restantes']} sessions.")


def cmd_seed_subjects(args):
    """V2.5 : programme des matieres non-TIC (Histoire-Geo, EPS, Anglais, Philosophie).

    Idempotent : chaque matiere ne recoit son cours, son exercice et son examen
    que si elle ne contient encore aucun module. Aucune donnee n'est supprimee.
    """
    app = get_app()
    with app.app_context():
        from app.seed_subjects_content import ensure_subject_content
        from app.subjects_seed import ensure_subjects

        ensure_subjects()          # au cas ou la table serait vide
        crees = ensure_subject_content()
        if crees:
            print("OK Contenu ajoute pour : " + ", ".join(crees))
        else:
            print("OK Contenu des matieres deja present - rien a faire.")


def main():
    parser = argparse.ArgumentParser(description="Installation TIC MASTER")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Crée les tables et les paramètres par défaut")
    p_init.add_argument("--with-demo", action="store_true", help="Crée aussi les comptes de démonstration")
    p_init.set_defaults(func=cmd_init)

    p_super = sub.add_parser("superadmin", help="Crée (ou met à jour) le premier SUPER ADMIN")
    p_super.add_argument("--username", help="Identifiant du super administrateur")
    p_super.add_argument("--password", help="Mot de passe (sinon saisie sécurisée ou variable SUPER_ADMIN_PASSWORD)")
    p_super.add_argument("--full-name", dest="full_name")
    p_super.add_argument("--email")
    p_super.add_argument("--bio")
    p_super.set_defaults(func=cmd_superadmin)

    p_seed = sub.add_parser("seed", help="Charge les 11 modules, exercices et examens")
    p_seed.set_defaults(func=cmd_seed)

    p_demo = sub.add_parser("demo", help="Crée les comptes de démonstration")
    p_demo.set_defaults(func=cmd_demo)

    p_seed_subjects = sub.add_parser("seed-subjects",
                                     help="V2.5 : cours, exercices et examens des autres matieres")
    p_seed_subjects.set_defaults(func=cmd_seed_subjects)

    p_boot = sub.add_parser("bootstrap", help="Amorçage complet idempotent (Render, conteneurs)")
    p_boot.set_defaults(func=cmd_bootstrap)

    p_sauv = sub.add_parser("sauvegarde", help="Exporte toute la base dans un fichier .json.gz")
    p_sauv.add_argument("--sortie", help="Chemin du fichier (par défaut : nom horodaté)")
    p_sauv.set_defaults(func=cmd_sauvegarde)

    p_rest = sub.add_parser("restaurer", help="Restaure une sauvegarde (.json.gz)")
    p_rest.add_argument("--source", required=True, help="Fichier de sauvegarde à restaurer")
    p_rest.add_argument("--force", action="store_true",
                        help="Remplace le contenu d'une base qui contient déjà des données")
    p_rest.set_defaults(func=cmd_restaurer)

    p_purge = sub.add_parser("purger", help="Purge les journaux anciens (audit, sessions)")
    p_purge.add_argument("--jours", type=int, default=90, help="Rétention en jours (90 par défaut)")
    p_purge.add_argument("--appliquer", action="store_true",
                         help="Exécute réellement la purge (sinon simulation)")
    p_purge.set_defaults(func=cmd_purger)

    p_reset = sub.add_parser("reset-demo", help="Supprime les comptes de démonstration")
    p_reset.set_defaults(func=cmd_reset_demo)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
