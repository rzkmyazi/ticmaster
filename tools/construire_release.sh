#!/usr/bin/env bash
# TIC MASTER — construire une archive de release **sans aucun secret**.
#
# Pourquoi ce script existe : l'archive est publiée à une URL publique
# (`/static/releases/…tar.gz`) et sert de source de déploiement à Render.
# Une seule variable sensible qui s'y glisse est donc publiée au monde entier.
# Mesuré le 10/11/2026 : `--exclude=.env` n'écartait **pas** `.env.local`, qui
# contenait la chaîne de connexion Neon — le mot de passe aurait été public.
#
# Le script construit l'archive, puis la **relit** et échoue (code 1) si elle
# contient un fichier d'environnement ou une chaîne de connexion.
#
# Usage :
#   tools/construire_release.sh          → app/static/releases/ticmaster-v36bXX.tar.gz
#   tools/construire_release.sh v36b24   → nom imposé
set -euo pipefail

RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RACINE"

DEST="app/static/releases"
mkdir -p "$DEST"

# Numéro : on incrémente le dernier présent (v36b23 → v36b24).
if [ $# -ge 1 ]; then
  NOM="$1"
else
  DERNIER=$(ls "$DEST"/ticmaster-v36b*.tar.gz 2>/dev/null | sed -E 's/.*v36b([0-9]+)\.tar\.gz/\1/' | sort -n | tail -1)
  NOM="v36b$(( ${DERNIER:-0} + 1 ))"
fi
ARCHIVE="$DEST/ticmaster-$NOM.tar.gz"

# --- Ce qui ne doit JAMAIS entrer dans une release -------------------------
EXCLUSIONS=(
  --exclude=./.env
  --exclude=./.env.local
  --exclude=./.env.*.local
  --exclude=./.env.development
  --exclude=./.env.production
  --exclude=./.git
  --exclude=./.github
  --exclude=./node_modules
  --exclude=./.venv
  --exclude=./venv
  --exclude=./instance          # base SQLite locale + sauvegardes de restauration
  --exclude=./.neon             # identifiants de projet Neon
  --exclude=./neon.ts
  --exclude=./.pytest_cache
  --exclude=./app/static/releases  # jamais d'archive dans une archive
  --exclude=./tools/_atelier       # atelier local de tests (base + fichiers)
  --exclude=*.tar.gz --exclude=*.tgz
  --exclude=./instance
  --exclude=__pycache__
  --exclude='*.pyc'
  --exclude='*.db'
  --exclude='*.sqlite3'
  --exclude='*.log'
)

# `.env.example` est conservé : il ne contient aucune valeur, seulement les noms.
tar czf "$ARCHIVE" "${EXCLUSIONS[@]}" .

# --- Contrôle 1 : aucun fichier d'environnement ----------------------------
SUSPECTS=$(tar tzf "$ARCHIVE" | grep -E '(^|/)\.env($|\.)' | grep -v '^\./\.env\.example$' || true)
if [ -n "$SUSPECTS" ]; then
  echo "REFUS : l'archive contient un fichier d'environnement :" >&2
  echo "$SUSPECTS" >&2
  rm -f "$ARCHIVE"
  exit 1
fi

# --- Contrôle 2 : aucune chaîne de connexion ni clé dans le contenu --------
# On ignore les fichiers de démonstration et la documentation.
# Motifs **réellement** dangereux : une clé API Neon, un mot de passe de base
# assez long pour être un vrai secret, ou un hôte Neon. Les exemples de la
# documentation (`utilisateur:motdepasse@hote`, `postgresql://…`) ne doivent
# pas déclencher d'alerte : ils ne contiennent aucun secret.
INTRUS=$(tar xzOf "$ARCHIVE" --wildcards '*.py' '*.html' '*.js' '*.json' '*.md' '*.txt' '*.sh' 2>/dev/null \
  | grep -aE 'napi_[A-Za-z0-9]{20,}|npg_[A-Za-z0-9]{12,}|[a-z0-9-]+\.neon\.tech|postgres(ql)?(\+[a-z0-9]+)?://[^:/@ "'"'"' <]+:[^@ "'"'"' <]{16,}@' \
  | grep -vE 'MASQU|motdepasse|utilisateur:motdepasse|user:password' | head -5 || true)
if [ -n "$INTRUS" ]; then
  echo "REFUS : l'archive contient une chaîne de connexion ou une clé :" >&2
  echo "$INTRUS" | sed -E 's#://[^ ]+#://***MASQUÉ***#g' >&2
  rm -f "$ARCHIVE"
  exit 1
fi

OCTETS=$(stat -c%s "$ARCHIVE")
FICHIERS=$(tar tzf "$ARCHIVE" | wc -l)
echo "archive : $ARCHIVE"
echo "octets  : $OCTETS"
echo "entrées : $FICHIERS"
echo "secrets : aucun ✔"
