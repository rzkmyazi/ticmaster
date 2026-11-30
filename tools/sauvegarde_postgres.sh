#!/usr/bin/env bash
# ============================================================================
# TIC MASTER — sauvegarde PostgreSQL (Aupairworld MADA)
#
# Sauvegarde la base de production (Render) dans un fichier horodaté, vérifie
# que le fichier est lisible, puis ne conserve que les N dernières sauvegardes.
#
# Usage :
#   export DATABASE_URL="postgresql://…"        # fournie par Render
#   bash tools/sauvegarde_postgres.sh [dossier] [nombre_a_garder]
#
# Sans argument : dossier "backups/", 10 sauvegardes conservées.
#
# La restauration est décrite dans docs/SAUVEGARDE-POSTGRES.md — à lire AVANT
# d'en avoir besoin.
# ============================================================================
set -euo pipefail

DOSSIER="${1:-backups}"
GARDER="${2:-10}"
HORODATAGE="$(date +%Y%m%d-%H%M%S)"
CIBLE="${DOSSIER}/ticmaster-postgres-${HORODATAGE}.dump"

if [ -z "${DATABASE_URL:-}" ]; then
  echo "✘ DATABASE_URL n'est pas définie."
  echo "  Render → service ticmaster → Environment → DATABASE_URL (Internal Database URL)."
  exit 1
fi

if ! command -v pg_dump >/dev/null 2>&1; then
  echo "✘ pg_dump est absent. Installez le client PostgreSQL :"
  echo "    Debian/Ubuntu : sudo apt-get install postgresql-client"
  echo "    Termux        : pkg install postgresql"
  exit 1
fi

mkdir -p "$DOSSIER"

# -Fc : format personnalisé, compressé, restaurable table par table.
echo "→ Sauvegarde de la base vers ${CIBLE}"
pg_dump --dbname="$DATABASE_URL" --format=custom --no-owner --no-privileges --file="$CIBLE"

TAILLE="$(wc -c < "$CIBLE")"
if [ "$TAILLE" -lt 4096 ]; then
  echo "✘ Fichier suspect (${TAILLE} octets) : sauvegarde abandonnée."
  rm -f "$CIBLE"
  exit 1
fi

# Vérification réelle : le catalogue de l'archive doit être lisible.
if ! pg_restore --list "$CIBLE" >/dev/null 2>&1; then
  echo "✘ L'archive ne se relit pas : sauvegarde inutilisable."
  exit 1
fi

echo "✔ Sauvegarde vérifiée : ${CIBLE} (${TAILLE} octets)"
sha256sum "$CIBLE" | sed 's/^/  /'

# Rotation : on ne garde que les N plus récentes.
ls -1t "${DOSSIER}"/ticmaster-postgres-*.dump 2>/dev/null | tail -n "+$((GARDER + 1))" | while read -r vieux; do
  echo "  · suppression de l'ancienne sauvegarde ${vieux}"
  rm -f "$vieux"
done

echo
echo "Rappel : copiez ce fichier hors du serveur (il contient toutes les données)."
