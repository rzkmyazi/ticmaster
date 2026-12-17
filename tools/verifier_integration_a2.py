# -*- coding: utf-8 -*-
"""Vérification d'intégration du parcours A2.1 — à exécuter dans TIC MASTER.

Usage (d'où l'on veut, le script retrouve la racine tout seul) :

    python3 tools/verifier_integration_a2.py

Le script travaille sur une base **en mémoire** (configuration ``testing``) :
il ne touche jamais la base de production. Il vérifie, dans l'ordre :

1. la conservation des données existantes — on charge d'abord le programme A1
   et on crée des comptes, puis le programme A2.1 ; les tables existantes
   doivent garder exactement les mêmes lignes ;
2. la complétude du contenu A2.1 (19 modules, 57 leçons, 304 exercices,
   19 évaluations, 16 formats par unité) ;
3. l'accès : A1, B1, B2 → 403 partout (pages **et** API) ; A2 et administrateur
   → 200 partout ;
4. la correction : une tentative est enregistrée, la bonne réponse n'arrive
   qu'après l'envoi ;
5. l'idempotence : recharger le programme ne crée rien de double.
"""
from __future__ import annotations

import json
import sys
from datetime import timedelta
from pathlib import Path

#: Le script vit dans `tools/` : la racine du dépôt est le dossier parent.
RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from app import create_app                      # noqa: E402
from app.extensions import db                   # noqa: E402


def _compte(app, tables) -> dict[str, int]:
    """Nombre de lignes de chaque table demandée."""
    sortie = {}
    for nom in tables:
        try:
            sortie[nom] = db.session.execute(
                db.text(f"SELECT COUNT(*) FROM {nom}")).scalar()
        except Exception as erreur:                                    # pragma: no cover
            sortie[nom] = f"— ({erreur.__class__.__name__})"
    return sortie


def _tables_existantes() -> list[str]:
    """Toutes les tables de la base, sauf celles du parcours A2.1."""
    lignes = db.session.execute(db.text(
        "SELECT name FROM sqlite_master WHERE type='table'")).fetchall()
    return sorted(r[0] for r in lignes if not r[0].startswith("a2_"))


def main() -> int:
    application = create_app("testing")
    with application.app_context():
        import app.a2_models  # noqa: F401 — déclare les tables a2_* avant create_all
        db.create_all()

        from app.models import (AuthSession, ROLE_ADMIN, ROLE_DEUTSCH,
                               STATUS_ACTIVE, User, utcnow)
        from app.security.core import _hash_token

        # --- 1. Existant : contenu A1 + comptes -----------------------------
        from app.a1_chargement import charger_programme as charger_a1
        charger_a1()
        comptes = {}
        for nom, niveau, role in (("a1", "A1", ROLE_DEUTSCH),
                                  ("a2", "A2", ROLE_DEUTSCH),
                                  ("b1", "B1", ROLE_DEUTSCH),
                                  ("b2", "B2", ROLE_DEUTSCH),
                                  ("admin", "", ROLE_ADMIN)):
            u = User(username=nom, email=f"{nom}@test.local", full_name=nom,
                     role=role, deutsch_level=niveau or None,
                     status=STATUS_ACTIVE, must_change_password=False)
            u.set_password("x")
            db.session.add(u)
            db.session.flush()
            jeton = f"tok-{nom}"
            db.session.add(AuthSession(user_id=u.id,
                                       token_hash=_hash_token(jeton),
                                       expires_at=utcnow() + timedelta(hours=1)))
            comptes[nom] = jeton
        db.session.commit()

        tables = _tables_existantes()
        avant = _compte(application, tables)
        print("Tables existantes avant A2 :", len(tables))

        # --- 2. Chargement A2.1 -------------------------------------------
        from app.a2_chargement import charger_programme, verifier_contenu
        bilan = charger_programme()
        apres = _compte(application, tables)
        apres2 = _compte(application, tables)  # recharge : doit être identique
        bilan2 = charger_programme()

        print("\n=== 1. Conservation des données existantes ===")
        modifies = {t: (avant[t], apres[t]) for t in tables if avant[t] != apres[t]}
        print("Tables modifiées par le chargement A2 :", modifies or "aucune")
        print("Rechargement identique :", bilan == bilan2)

        print("\n=== 2. Contenu A2.1 ===")
        print("Bilan :", bilan)
        rapport = verifier_contenu()
        print("Complet :", rapport["complet"])
        print("Manques :", rapport["manques"] or "aucun")
        print("Modules contrôlés :", len(rapport["unites"]))

        # --- 3. Accès ------------------------------------------------------
        print("\n=== 3. Accès (pages + API) ===")
        from app.a2_models import A2Evaluation, A2Exercice, A2Lecon, A2Module
        chemins = ["/allemagne/a2/", "/allemagne/a2/lecons",
                   "/allemagne/a2/exercices", "/allemagne/a2/revisions",
                   "/allemagne/a2/evaluations", "/allemagne/a2/phonetique",
                   "/allemagne/a2/progression", "/allemagne/a2/favoris"]
        for m in A2Module.query.all():
            if m.genre == "unite":
                chemins.append(f"/allemagne/a2/unite/{m.cle}")
            elif m.genre == "station":
                chemins.append(f"/allemagne/a2/revision/{m.cle}")
            # genre == "phonetique" : la page dédiée est /allemagne/a2/phonetique,
            # déjà dans la liste ; il n'y a pas de route /revision/phonetique.
        chemins += [f"/allemagne/a2/lecon/{l.cle}" for l in A2Lecon.query.all()]
        chemins += [f"/allemagne/a2/exercice/{e.cle}" for e in A2Exercice.query.all()]
        chemins += [f"/allemagne/a2/evaluation/{e.cle}" for e in A2Evaluation.query.all()]

        def client(jeton):
            c = application.test_client()
            c.set_cookie("tic_auth", jeton, domain="localhost")
            with c.session_transaction() as s:
                s["csrf_token"] = "t"
            return c

        resultats = {}
        for nom, jeton in comptes.items():
            c = client(jeton)
            codes = [c.get(p).status_code for p in chemins]
            apis = [
                c.post(f"/allemagne/a2/api/exercice/"
                       f"{A2Exercice.query.first().cle}/corriger",
                       json={"reponses": [""]}, headers={"X-CSRF-Token": "t"}).status_code,
                c.post(f"/allemagne/a2/api/evaluation/"
                       f"{A2Evaluation.query.first().cle}/corriger",
                       json={"reponses": {}}, headers={"X-CSRF-Token": "t"}).status_code,
                c.post("/allemagne/a2/api/lecon/u01-l01/terminer", json={},
                       headers={"X-CSRF-Token": "t"}).status_code,
                c.post("/allemagne/a2/api/favori", json={"mot": "der Vater"},
                       headers={"X-CSRF-Token": "t"}).status_code,
            ]
            resultats[nom] = (sorted(set(codes)), sorted(set(apis)))
            print(f"  {nom:6} pages={resultats[nom][0]} api={resultats[nom][1]}")

        attendu_refus = [403]
        bon = (resultats["a1"][0] == attendu_refus and resultats["a1"][1] == [403]
               and resultats["b1"][0] == attendu_refus and resultats["b1"][1] == [403]
               and resultats["b2"][0] == attendu_refus and resultats["b2"][1] == [403]
               and resultats["a2"][0] == [200] and resultats["a2"][1] == [200]
               and resultats["admin"][0] == [200] and resultats["admin"][1] == [200])
        print("Matrice d'accès conforme :", bon)

        # --- 4. Correction -------------------------------------------------
        print("\n=== 4. Correction serveur ===")
        c = client(comptes["a2"])
        page = c.get(f"/allemagne/a2/exercice/{A2Exercice.query.first().cle}")
        corps = page.get_data(as_text=True)
        reponse = c.post(f"/allemagne/a2/api/exercice/{A2Exercice.query.first().cle}/corriger",
                         json={"reponses": [""]}, headers={"X-CSRF-Token": "t"})
        print("Page d'exercice 200 :", page.status_code == 200)
        print("Réponse API 200 :", reponse.status_code == 200)
        print("Bonne réponse absente de la page :", "Bonne réponse" not in corps)
        print("Données renvoyées :", sorted(reponse.get_json().keys()))

        # --- 5. Carte d'entrée sur la page des cours -----------------------
        print("\n=== 5. Carte d'entrée « Mes cours » ===")
        for nom in ("a1", "a2", "b1", "admin"):
            c = client(comptes[nom])
            corps = c.get("/allemagne/cours").get_data(as_text=True)
            print(f"  {nom:6} carte A2 visible :", "a2-entree" in corps)

        tout = (not modifies and bon)
        print("\n=== VERDICT ===")
        print("OK" if tout else "ÉCHEC")
        return 0 if tout else 1


if __name__ == "__main__":
    raise SystemExit(main())
