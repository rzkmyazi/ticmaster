# -*- coding: utf-8 -*-
"""Vérification complète d'une base Oracle Cloud, depuis la ligne de commande.

Usage :
    ORACLE_USER=... ORACLE_PASSWORD=... ORACLE_DSN=... \
        python3 outils/verifier_oracle.py [--creer]

Sans --creer, le script se contente de lire : version du serveur, schéma courant,
tables déjà présentes. Avec --creer, il crée les 58 tables du projet puis fait un
aller-retour d'écriture et de lecture sur une ligne de test.

Aucune donnée n'est supprimée. Le script n'écrit que dans le schéma de
l'utilisateur fourni.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _masque(valeur: str) -> str:
    if not valeur:
        return "(vide)"
    if len(valeur) <= 3:
        return "*" * len(valeur)
    return valeur[:2] + "*" * (len(valeur) - 4) + valeur[-2:]


def main() -> int:
    creer = "--creer" in sys.argv

    utilisateur = os.environ.get("ORACLE_USER", "").strip()
    mot_de_passe = os.environ.get("ORACLE_PASSWORD", "")
    dsn = os.environ.get("ORACLE_DSN", "").strip()

    print("=" * 68)
    print(" Vérification Oracle Cloud")
    print("=" * 68)
    print(f" utilisateur : {utilisateur or '(absent)'}")
    print(f" mot de passe: {_masque(mot_de_passe)}")
    print(f" DSN         : {dsn or '(absent)'}")
    print()

    if not (utilisateur and mot_de_passe and dsn):
        print("Variables manquantes. Il faut ORACLE_USER, ORACLE_PASSWORD et ORACLE_DSN.")
        return 2

    # --- 1. Connexion directe, avant de passer par SQLAlchemy -----------------
    import oracledb
    try:
        connexion = oracledb.connect(user=utilisateur, password=mot_de_passe,
                                     dsn=dsn, tcp_connect_timeout=25)
    except Exception as erreur:
        print(f"ÉCHEC de connexion : {type(erreur).__name__}")
        print(f"  {str(erreur)[:400]}")
        print()
        print("Pistes : mot de passe erroné, DSN incomplet, base endormie")
        print("(une base Always Free se met en veille : la première tentative")
        print("peut demander 30 à 60 secondes), ou portefeuille requis.")
        return 1

    with connexion.cursor() as cur:
        cur.execute("SELECT banner FROM v$version WHERE ROWNUM = 1")
        version = cur.fetchone()[0]
        cur.execute("SELECT USER, SYS_CONTEXT('USERENV','DB_NAME'), "
                    "SYS_CONTEXT('USERENV','SERVICE_NAME') FROM dual")
        compte, base, service = cur.fetchone()

    print(f"✓ connexion établie")
    print(f"  serveur : {version}")
    print(f"  schéma  : {compte}   base : {base}   service : {service}")
    print()

    # --- 2. Tables déjà présentes --------------------------------------------
    with connexion.cursor() as cur:
        cur.execute("SELECT table_name FROM user_tables ORDER BY table_name")
        existantes = [r[0] for r in cur.fetchall()]
    print(f"Tables déjà présentes dans {compte} : {len(existantes)}")
    if existantes:
        print("  " + ", ".join(existantes[:15]) + ("…" if len(existantes) > 15 else ""))
    print()

    if not creer:
        print("Lecture seule terminée. Relancer avec --creer pour créer le schéma.")
        connexion.close()
        return 0

    # --- 3. Création du schéma du projet -------------------------------------
    print("Création du schéma à partir des modèles de l'application…")
    from app import create_app, db

    app = create_app("dev")
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"oracle+oracledb://{utilisateur}:{mot_de_passe}@{dsn}")

    with app.app_context():
        avant = set(existantes)
        try:
            db.create_all()
        except Exception as erreur:
            print(f"ÉCHEC de création : {type(erreur).__name__}")
            print(f"  {str(erreur)[:500]}")
            connexion.close()
            return 1
        attendues = {t.name.upper() for t in db.metadata.sorted_tables}
        print(f"  {len(attendues)} tables attendues")

    with connexion.cursor() as cur:
        cur.execute("SELECT table_name FROM user_tables ORDER BY table_name")
        apres = {r[0] for r in cur.fetchall()}
    creees = sorted(apres - avant)
    manquantes = sorted(attendues - apres)
    print(f"  ✓ {len(creees)} tables créées")
    if manquantes:
        print(f"  ✗ {len(manquantes)} manquantes : {', '.join(manquantes[:10])}")
    print()

    # --- 4. Aller-retour d'écriture et de lecture ----------------------------
    print("Test d'écriture puis de relecture (une ligne, puis suppression)…")
    test_ok = True
    for table in ("users", "b1_resultats"):
        try:
            with connexion.cursor() as cur:
                if table == "users":
                    cur.execute(
                        "INSERT INTO users (username, email, full_name, password_hash, "
                        "role, status, must_change_password, bio, avatar_color, created_at) "
                        "VALUES ('oracle_test', 't@t.local', 'Test Oracle', 'x', 'admin', "
                        "'active', 0, 'test', '#000000', SYSDATE)")
                    cur.execute("SELECT full_name FROM users WHERE username = 'oracle_test'")
                    lu = cur.fetchone()[0]
                    cur.execute("DELETE FROM users WHERE username = 'oracle_test'")
                    print(f"  ✓ users : écrit puis relu « {lu} », ligne supprimée")
                else:
                    cur.execute("SELECT COUNT(*) FROM b1_resultats")
                    print(f"  ✓ b1_resultats accessible ({cur.fetchone()[0]} ligne(s))")
            connexion.commit()
        except Exception as erreur:
            test_ok = False
            connexion.rollback()
            print(f"  ✗ {table} : {type(erreur).__name__} — {str(erreur)[:200]}")

    connexion.close()
    print()
    print("=" * 68)
    print(" BILAN :", "connexion et schéma opérationnels" if test_ok
          else "connexion OK, mais un test d'écriture a échoué")
    print("=" * 68)
    return 0 if test_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
