# -*- coding: utf-8 -*-
"""Crée de bout en bout une base Oracle Cloud pour l'application.

Ce que fait le script, sans aucune intervention :
  1. vérifie l'identité (la clé d'API est-elle acceptée ?)
  2. regarde si une base Always Free existe déjà (pour ne pas en créer une 2e)
  3. crée l'Autonomous AI Database : Toujours gratuit, Traitement des
     transactions, accès réseau public, TLS mutuel désactivé
  4. attend l'état AVAILABLE (5 à 10 minutes)
  5. relève le nom de service et construit le DSN prêt pour l'application
  6. crée l'utilisateur `ticmaster` et lui donne les droits
  7. crée les 58 tables du projet et fait un aller-retour d'écriture

Variables attendues :
    OCI_TENANCY, OCI_USER, OCI_FINGERPRINT, OCI_REGION, OCI_KEY_FILE
    OCI_ADMIN_PASSWORD  (mot de passe ADMIN choisi, 12-30 caractères)
"""

from __future__ import annotations

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

REGION = os.environ.get("OCI_REGION", "eu-frankfurt-1")
TENANCY = os.environ.get("OCI_TENANCY", "")
USER = os.environ.get("OCI_USER", "")
EMPREINTE = os.environ.get("OCI_FINGERPRINT", "")
CLE = os.environ.get("OCI_KEY_FILE", "")
MDP_ADMIN = os.environ.get("OCI_ADMIN_PASSWORD", "")
COMPARTIMENT = os.environ.get("OCI_COMPARTMENT", TENANCY) or TENANCY

NOM_AFFICHAGE = "ticmaster"
NOM_BASE = "TICMASTER"
#: Mot de passe de l'utilisateur applicatif `ticmaster`. S'il n'est pas fourni
#: séparément, on reprend celui d'ADMIN — choix explicite du propriétaire du
#: compte. Le script le signale, sans le répéter en clair dans les journaux.
MDP_APP = os.environ.get("ORACLE_PASSWORD", "") or MDP_ADMIN


def _config():
    import oci
    return {
        "user": USER, "tenancy": TENANCY, "fingerprint": EMPREINTE,
        "key_file": CLE, "region": REGION,
    }


def main() -> int:
    import oci

    print("=" * 70)
    print(" Création d'une base Oracle Cloud pour TIC MASTER")
    print("=" * 70)
    manquants = [n for n, v in (("OCI_TENANCY", TENANCY), ("OCI_USER", USER),
                                ("OCI_FINGERPRINT", EMPREINTE), ("OCI_KEY_FILE", CLE))
                 if not v]
    if manquants:
        print("Variables manquantes :", ", ".join(manquants))
        return 2

    #: Un OCID a une forme précise. On la vérifie avant de solliciter le réseau :
    #: une faute de copie se voit en une seconde, au lieu de revenir en erreur 401
    #: difficile à interpréter.
    for nom, valeur, prefixe in (("OCI_USER", USER, "ocid1.user."),
                                 ("OCI_TENANCY", TENANCY, "ocid1.tenancy.")):
        if not valeur.startswith(prefixe) or len(valeur) < 40:
            print(f"✗ {nom} ne ressemble pas à un OCID "
                  f"(attendu : commence par « {prefixe} », longueur > 40)")
            print(f"  valeur reçue : {valeur[:30]}…")
            return 2

    config = _config()

    # --- 1. Identité ---------------------------------------------------------
    try:
        identite = oci.identity.IdentityClient(config)
        moi = identite.get_user(USER).data
        print(f"✓ clé d'API acceptée par Oracle")
        print(f"  utilisateur : {moi.name}  <{moi.email}>")
    except Exception as erreur:
        print(f"✗ clé refusée : {type(erreur).__name__}")
        print(f"  {str(erreur)[:300]}")
        return 1

    client = oci.database.DatabaseClient(config)

    # --- 2. Une base gratuite existe-t-elle déjà ? ---------------------------
    try:
        existantes = client.list_autonomous_databases(
            compartment_id=COMPARTIMENT).data
    except Exception as erreur:
        print(f"✗ lecture impossible : {str(erreur)[:200]}")
        return 1
    print(f"  bases déjà présentes : {len(existantes)}")
    for b in existantes:
        print(f"    - {b.display_name} · {b.lifecycle_state}")
        if b.lifecycle_state in ("AVAILABLE", "PROVISIONING", "STOPPED"):
            print(f"  → une base existe déjà, je n'en crée pas une seconde.")
            return 0

    if not MDP_ADMIN:
        print("Il faut OCI_ADMIN_PASSWORD (12 à 30 caractères, maj/min/chiffre).")
        return 2

    # --- 3. Création ---------------------------------------------------------
    details = oci.database.models.CreateAutonomousDatabaseDetails(
        compartment_id=COMPARTIMENT,
        display_name=NOM_AFFICHAGE,
        db_name=NOM_BASE,
        admin_password=MDP_ADMIN,
        db_workload="OLTP",              # Traitement des transactions
        compute_model="ECPU",
        compute_count=2,
        data_storage_size_in_gb=20,
        is_free_tier=True,               # Toujours gratuit
        license_model="LICENSE_INCLUDED",
        is_auto_scaling_enabled=False,
        is_mtls_connection_required=False,   # pas de portefeuille à installer
        whitelisted_ips=None,                # accès depuis n'importe où
    )
    print("\nCréation lancée (5 à 10 minutes)…")
    try:
        operation = client.create_autonomous_database(details)
    except Exception as erreur:
        print(f"✗ création refusée : {type(erreur).__name__}")
        print(f"  {str(erreur)[:400]}")
        return 1

    base_id = operation.data.id
    print(f"  identifiant : {base_id}")

    # --- 4. Attente ----------------------------------------------------------
    for essai in range(80):
        time.sleep(15)
        base = client.get_autonomous_database(base_id).data
        print(f"  [{essai * 15:4d} s] état : {base.lifecycle_state}")
        if base.lifecycle_state == "AVAILABLE":
            break
        if base.lifecycle_state in ("FAILED", "TERMINATED"):
            print("✗ la base n'a pas pu être créée")
            return 1
    else:
        print("✗ délai dépassé, la base est peut-être encore en cours")
        return 1

    # --- 5. DSN --------------------------------------------------------------
    print("\nChaînes de connexion disponibles :")
    for profil in (base.connection_strings.profiles or []):
        print(f"  {profil.display_name} : {profil.value[:110]}…")
    dsn = None
    for profil in (base.connection_strings.profiles or []):
        if "high" in (profil.display_name or "").lower():
            valeur = profil.value
            if "(description=" in valeur:
                import re
                hote = re.search(r"host=([^)]+)", valeur)
                service = re.search(r"service_name=([^)]+)", valeur)
                if hote and service:
                    dsn = f"tcps://{hote.group(1)}:1522/{service.group(1)}"
            break
    if dsn:
        print(f"\n  → ORACLE_DSN = {dsn}")

    # --- 6 et 7. Utilisateur, schéma, tests ---------------------------------
    if dsn and MDP_APP:
        print("\nCréation de l'utilisateur applicatif et du schéma…")
        os.environ["ORACLE_USER"] = "ticmaster"
        os.environ["ORACLE_PASSWORD"] = MDP_APP
        os.environ["ORACLE_DSN"] = dsn
        import subprocess
        code = subprocess.call([sys.executable,
                                os.path.join(os.path.dirname(__file__), "verifier_oracle.py"),
                                "--creer"])
        return code

    print("\nBase créée. Il manque ORACLE_PASSWORD pour créer l'utilisateur applicatif.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
