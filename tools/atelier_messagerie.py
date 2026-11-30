# -*- coding: utf-8 -*-
"""Atelier local isolé pour travailler sur l'onglet Message.

Pourquoi cet outil existe
-------------------------
`config.py` charge `.env.local` qui contient la chaîne de connexion de
**production**, et `override=True` : lancer le serveur depuis `ticmaster/`
revient donc à écrire dans la vraie base. Cet atelier crée une base SQLite
à part, sous `tools/_atelier/`, et n'ouvre jamais la production.

Usage
-----
    python tools/atelier_messagerie.py            # prépare la base puis sert sur :5056
    python tools/atelier_messagerie.py --reset    # repart d'une base neuve
    python tools/atelier_messagerie.py --port 5060

Comptes créés (mot de passe `MotDePasse2026!`) :
    root       super administrateur (panneau Deutsch)
    prof       administrateur (professeur, groupe 6)
    alice      élève (classe de 6e), bob, carol, dave
    deA1, deA2, deB1, deB2   étudiants Deutsch des quatre niveaux (build 1.040.0)
"""
from __future__ import annotations

import argparse
import os
import random
import sys
from datetime import timedelta
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

ATELIER = Path(__file__).resolve().parent / "_atelier"
BASE = ATELIER / "atelier.db"
UPLOADS = ATELIER / "uploads"
MOT_DE_PASSE = "MotDePasse2026!"


def _preparer_config() -> None:
    """Force toutes les classes de configuration vers la base de l'atelier.

    On intervient APRÈS l'import de `config` (qui charge `.env.local`) mais
    AVANT `create_app()` : les classes sont lues à ce moment-là par
    `from_object`. Aucune écriture ne peut donc viser la production.
    """
    ATELIER.mkdir(parents=True, exist_ok=True)
    # Neutralise aussi les variables d'environnement, au cas où.
    os.environ["DATABASE_URL"] = f"sqlite:///{BASE}"
    os.environ["FLASK_ENV"] = "development"
    os.environ["SITE_ENV"] = "atelier"

    import config as cfg

    for classe in (cfg.Config, cfg.DevConfig, cfg.ProdConfig):
        classe.SQLALCHEMY_DATABASE_URI = f"sqlite:///{BASE}"
        classe.SQLALCHEMY_ENGINE_OPTIONS = {}
        classe.UPLOAD_FOLDER = str(UPLOADS)
        classe.SECRET_KEY = "atelier-local-uniquement"
        classe.COOKIE_SECURE = False
        classe.AUTO_CREATE_SCHEMA = True
        classe.MAIL_ENABLED = False


def _comptes() -> list[dict]:
    return [
        {"username": "prof", "full_name": "M. Rakoto", "role": "admin", "group": 1,
         "email": "prof@atelier.local"},
        {"username": "alice", "full_name": "Alice Andria", "role": "user", "group": 1,
         "email": "alice@atelier.local"},
        {"username": "bob", "full_name": "Bob Razafy", "role": "user", "group": 1,
         "email": "bob@atelier.local"},
        {"username": "carol", "full_name": "Carol Naivo", "role": "user", "group": 1,
         "email": "carol@atelier.local"},
        {"username": "dave", "full_name": "Dave Rasoanaivo", "role": "user", "group": 1,
         "email": "dave@atelier.local"},
        # Build 1.040.0 — terrain des rôles Deutsch : un super administrateur
        # (seul habilité à ouvrir des accès) et un compte par niveau.
        {"username": "root", "full_name": "Fondateur TIC MASTER", "role": "super_admin",
         "group": 1, "email": "root@atelier.local"},
        {"username": "deA1", "full_name": "Nina A1", "role": "deutsch", "group": 1,
         "email": "deA1@atelier.local", "level": "A1"},
        {"username": "deA2", "full_name": "Otto A2", "role": "deutsch", "group": 1,
         "email": "deA2@atelier.local", "level": "A2"},
        {"username": "deB1", "full_name": "Lena B1", "role": "deutsch", "group": 1,
         "email": "deB1@atelier.local", "level": "B1"},
        {"username": "deB2", "full_name": "Klaus B2", "role": "deutsch", "group": 1,
         "email": "deB2@atelier.local", "level": "B2"},
    ]


def preparer(reset: bool = False) -> None:
    _preparer_config()
    if reset:
        for chemin in (BASE, BASE.with_suffix(".db-wal"), BASE.with_suffix(".db-shm")):
            if chemin.exists():
                chemin.unlink()

    from app import create_app
    from app.extensions import db
    from app.models import Message, User, utcnow

    app = create_app("dev")
    with app.app_context():
        db.create_all()
        try:  # garantit les colonnes ajoutées par les builds successifs
            from app.schema import ensure_schema
            ensure_schema(app)
        except Exception as erreur:  # pragma: no cover - confort local
            print("  (schéma : %s)" % erreur)

        faits = 0
        for infos in _comptes():
            compte = User.query.filter_by(username=infos["username"]).first()
            if compte is None:
                compte = User(username=infos["username"], full_name=infos["full_name"],
                              email=infos["email"], role=infos["role"])
                db.session.add(compte)
                faits += 1
            compte.role = infos["role"]
            compte.status = "active"
            compte.must_change_password = False
            compte.class_group = infos["group"]
            compte.study_level = "6eme"
            if infos.get("level"):
                compte.deutsch_level = infos["level"]
            compte.set_password(MOT_DE_PASSE)
        db.session.commit()
        print(f"  comptes prêts ({faits} créés)")

        if Message.query.filter_by(room="general").count() < 100:
            alice = User.query.filter_by(username="alice").one()
            bob = User.query.filter_by(username="bob").one()
            prof = User.query.filter_by(username="prof").one()
            base = utcnow() - timedelta(days=4)
            auteur_et_textes = [
                (alice, "Bonjour tout le monde ! Qui a compris l'exercice de réseau ?"),
                (bob, "Moi j'ai bloqué sur la question 3, le masque de sous-réseau."),
                (alice, "Regarde la leçon 12, il y a un tableau qui explique bien."),
                (prof, "Rappel : devoir de TIC à rendre vendredi avant 18 h."),
                (bob, "Merci professeur !"),
                (alice, "Quelqu'un a la correction de l'exercice 4 ?"),
                (bob, "Je l'ajoute ce soir dans le salon de la classe."),
                (alice, "Super, merci 🙂"),
                (prof, "Le contrôle porte sur les chapitres 1 à 5."),
                (bob, "Est-ce qu'il y aura des questions sur les adresses IP ?"),
            ]
            for i in range(140):
                auteur, texte = auteur_et_textes[i % len(auteur_et_textes)]
                moment = base + timedelta(minutes=37 * i)
                db.session.add(Message(sender_id=auteur.id, room="general",
                                       body=f"{texte} (#{i + 1})",
                                       created_at=moment))
            # quelques messages « aujourd'hui » pour les séparateurs de date
            for i in range(6):
                auteur = (alice, bob, prof)[i % 3]
                db.session.add(Message(sender_id=auteur.id, room="general",
                                       body=f"Message du jour {i + 1}",
                                       created_at=utcnow() - timedelta(minutes=25 * (6 - i))))
            # conversation privée + salle de classe
            alice = User.query.filter_by(username="alice").one()
            bob = User.query.filter_by(username="bob").one()
            dm = f"dm:{min(alice.id, bob.id)}:{max(alice.id, bob.id)}"
            for i in range(8):
                expediteur = (alice, bob)[i % 2]
                db.session.add(Message(sender_id=expediteur.id, room=dm,
                                       recipient_id=(bob.id if expediteur.id == alice.id else alice.id),
                                       body=f"Message privé {i + 1}",
                                       created_at=utcnow() - timedelta(minutes=18 * (8 - i))))
            db.session.add(Message(sender_id=prof.id, room="classe:1",
                                   body="Consignes pour la classe de 6e : relire le chapitre 3.",
                                   created_at=utcnow() - timedelta(hours=5)))
            db.session.commit()
            print("  messages d'exemple ajoutés")
        total = Message.query.count()
        utilisateurs = User.query.count()
    print(f"  base : {BASE} ({total} messages, {utilisateurs} comptes)")
    print(f"  mot de passe commun : {MOT_DE_PASSE}")


def servir(port: int, host: str) -> None:
    _preparer_config()
    from app import create_app

    app = create_app("dev")
    print(f"  atelier : http://127.0.0.1:{port}/  (base {BASE})")
    app.run(host=host, port=port, debug=False, use_reloader=False, threaded=True)


if __name__ == "__main__":
    analyseur = argparse.ArgumentParser(description=__doc__)
    analyseur.add_argument("--reset", action="store_true", help="repartir d'une base neuve")
    analyseur.add_argument("--port", type=int, default=5056)
    analyseur.add_argument("--host", default="0.0.0.0")
    analyseur.add_argument("--preparer-seulement", action="store_true")
    args = analyseur.parse_args()
    random.seed(7)
    preparer(reset=args.reset)
    if not args.preparer_seulement:
        servir(args.port, args.host)
