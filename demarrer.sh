#!/usr/bin/env bash
# ============================================================================
# TIC MASTER — démarrage en production
#
# Ce script fait trois choses, dans cet ordre, et s'arrête à la première erreur :
#   1. il prépare la base si elle est vide (schéma) et applique les colonnes
#      ajoutées par les migrations douces du build ;
#   2. il copie les fichiers envoyés depuis le volume persistant, s'il existe ;
#   3. il lance gunicorn en écoute sur $PORT.
#
# Il ne suppose RIEN de l'environnement : aucune dépendance à PythonAnywhere,
# aucun téléchargement externe au démarrage.
# ============================================================================
set -euo pipefail

PORT="${PORT:-8000}"
WORKERS="${WEB_CONCURRENCY:-2}"
TIMEOUT="${GUNICORN_TIMEOUT:-120}"

echo "── TIC MASTER ─ démarrage sur le port $PORT ─────────────────────────────"

# --- 1. La base --------------------------------------------------------------
# DATABASE_URL désigne l'hébergement de la base. Sans elle, on retombe sur le
# fichier SQLite local (utile pour un essai, jamais pour la production) :
# sur une plateforme conteneurisée le disque est jetable.
if [ -z "${DATABASE_URL:-}" ]; then
  echo "⚠  DATABASE_URL absente : la base SQLite locale sera utilisée."
  echo "   Sur une plateforme conteneurisée, elle sera PERDUE au redéploiement."
  mkdir -p instance
fi

if [ ! -f instance/ticmaster.db ] && [ -z "${DATABASE_URL:-}" ]; then
  echo "→ Base neuve : création du schéma et des données de départ…"
  python3 seed.py || echo "⚠  seed.py a échoué — le site démarrera sur une base vide."
fi

# --- 2. Les fichiers envoyés et la base --------------------------------------
# Les photos, devoirs et pièces jointes ne doivent pas vivre dans l'image :
# ils seraient effacés au redéploiement. La configuration lit UPLOAD_FOLDER ;
# si un volume est monté sur /data, on s'en sert comme emplacement de référence.
# La base SQLite, si elle est utilisée, y est placée pour la même raison : un
# chemin absolu dans DATABASE_URL suffit (quatre barres obliques).
if [ -d /data ]; then
  mkdir -p /data/uploads /data/instance
  if [ -d instance/uploads ] && [ -z "$(ls -A /data/uploads 2>/dev/null)" ]; then
    echo "→ Premier démarrage : reprise des fichiers envoyés dans le volume…"
    cp -a instance/uploads/. /data/uploads/ 2>/dev/null || true
  fi
  export UPLOAD_FOLDER=/data/uploads

  # Base SQLite : dans le volume, pas dans l'image.
  if [ -z "${DATABASE_URL:-}" ]; then
    if [ -f instance/ticmaster.db ] && [ ! -f /data/instance/ticmaster.db ]; then
      echo "→ Premier démarrage : reprise de la base dans le volume…"
      cp -a instance/ticmaster.db /data/instance/ticmaster.db
    fi
    export DATABASE_URL="sqlite:////data/instance/ticmaster.db"
  fi
  echo "→ Fichiers envoyés : /data/uploads (persistant)"
  echo "→ Base            : ${DATABASE_URL} (persistante)"
else
  mkdir -p instance/uploads
  export UPLOAD_FOLDER="${UPLOAD_FOLDER:-instance/uploads}"
  echo "⚠  Aucun volume monté : base et fichiers envoyés seront perdus au redéploiement."
fi

# --- 3. Le serveur -----------------------------------------------------------
echo "→ Lancement de gunicorn ($WORKERS processus, délai $TIMEOUT s)"
exec gunicorn wsgi:application \
  --bind "0.0.0.0:$PORT" \
  --workers "$WORKERS" \
  --timeout "$TIMEOUT" \
  --access-logfile - \
  --error-logfile - \
  --graceful-timeout 30
