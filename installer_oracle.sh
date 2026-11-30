# ============================================================================
# TIC MASTER — installation sur un serveur Oracle Cloud « Always Free »
#
# POURQUOI CE FICHIER
#   PythonAnywhere expire au bout d'un mois d'inactivité (c'est ce qui vient
#   d'arriver : expiry 2026-11-28). Render endort le service après 15 minutes
#   et efface le disque à chaque redéploiement. Aucun des deux ne convient pour
#   un logiciel qui garde des comptes, des dossiers et des pièces jointes.
#
#   Oracle Cloud « Always Free » est le seul hébergement gratuit qui :
#     - n'expire pas (2 OCPU Arm + 12 Go de RAM, à vie de la tenancy) ;
#     - garde un disque de 200 Go : la base et les fichiers ne disparaissent pas ;
#     - ne s'endort pas.
#   Vérifié le 30/11/2026 : Oracle a réduit l'offre le 15/06/2026 (de 4 vCPU /
#   24 Go à 2 vCPU / 12 Go), sans prévenir — le chiffre ci-dessus est le bon.
#
#   Contrepartie honnête : Oracle demande une carte bancaire à l'inscription
#   (vérification d'identité, pas facturation) et récupère une instance qui
#   reste inactive 7 jours d'affilée (CPU, réseau et mémoire sous 20 % au
#   95e centile). Un site qui reçoit des visiteurs n'est jamais dans ce cas.
#
# UTILISATION
#   Sur la VM Oracle (Ubuntu 22.04 ou 24.04), en root :
#       bash installer_oracle.sh
#   Le script installe Docker, récupère le code depuis GitHub, construit
#   l'image, démarre le site sur le port 80 et le relance tout seul après un
#   redémarrage de la machine.
# ============================================================================
set -euo pipefail

DEPOT="${TIC_DEPOT:-https://github.com/rzkmyazi/ticmaster}"
DOSSIER="${TIC_DOSSIER:-/opt/ticmaster}"
PORT="${TIC_PORT:-80}"

echo "=============================================================="
echo " TIC MASTER — installation sur Oracle Cloud Always Free"
echo " dépôt   : $DEPOT"
echo " dossier : $DOSSIER"
echo " port    : $PORT"
echo "=============================================================="

# --- 1. Les paquets de base ------------------------------------------------
# `git` pour le code, `docker.io` pour l'image, `openssl` pour le secret.
echo "→ 1/6 Mise à jour du système et installation des paquets…"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq git docker.io openssl curl ca-certificates >/dev/null
systemctl enable --now docker >/dev/null 2>&1 || true

# --- 2. Le code ------------------------------------------------------------
echo "→ 2/6 Récupération du code…"
if [ -d "$DOSSIER/.git" ]; then
    git -C "$DOSSIER" pull --ff-only
else
    git clone --depth 1 "$DEPOT" "$DOSSIER"
fi

# --- 3. Le secret de session ----------------------------------------------
# Un secret neuf, propre à cette machine, jamais écrit dans le dépôt.
# Il est conservé dans /opt/ticmaster/.env, lisible par root seulement.
ENV_FILE="$DOSSIER/.env"
if [ ! -f "$ENV_FILE" ]; then
    echo "→ 3/6 Création du fichier de configuration…"
    SECRET="$(openssl rand -hex 32)"
    cat > "$ENV_FILE" <<CONF
# Généré par installer_oracle.sh le $(date -u +%Y-%m-%dT%H:%M:%SZ)
# Ne jamais versionner ce fichier : il contient le secret de session.
FLASK_ENV=production
SECRET_KEY=$SECRET
PORT=$PORT
COOKIE_SECURE=0
AUTH_SESSION_HOURS=8
LOGIN_MAX_ATTEMPTS=8
LOGIN_LOCK_MINUTES=15
LOGIN_IP_MAX_ATTEMPTS=40
LOGIN_IP_WINDOW_MINUTES=10
PRESENCE_ONLINE_SECONDS=120
MAX_CONTENT_MB=30
SITE_NAME=TIC MASTER
SUPER_ADMIN_USERNAME=Aupairworld Mada
# Base SQLite et fichiers envoyés : dans le volume monté sur /data, qui
# survit aux redémarrages ET aux reconstructions de l'image.
DATABASE_URL=sqlite:////data/instance/ticmaster.db
UPLOAD_FOLDER=/data/uploads
CONF
    chmod 600 "$ENV_FILE"
else
    echo "→ 3/6 Configuration déjà présente, conservée telle quelle."
fi

# --- 4. L'image ------------------------------------------------------------
echo "→ 4/6 Construction de l'image (quelques minutes la première fois)…"
cd "$DOSSIER"
docker build -t ticmaster:latest . >/dev/null

# --- 5. Le volume des fichiers envoyés ------------------------------------
# Les pièces jointes vivent hors du conteneur : reconstruire l'image ne doit
# jamais effacer un devoir rendu ou une photo de passeport.
mkdir -p "$DOSSIER/donnees/instance" "$DOSSIER/donnees/uploads"
# Même disposition que sur Northflank : demarrer.sh range base et fichiers
# envoyés sous /data quand un volume est présent.


# --- 6. Le démarrage -------------------------------------------------------
echo "→ 5/6 Démarrage du site…"
docker rm -f ticmaster >/dev/null 2>&1 || true
docker run -d \
    --name ticmaster \
    --restart always \
    --env-file "$ENV_FILE" \
    -p "${PORT}:${PORT}" \
    -v "$DOSSIER/donnees:/data" \
    ticmaster:latest >/dev/null

# Le pare-feu d'Ubuntu : sans cela, le site répond en local et nulle part
# ailleurs — c'est le piège classique sur Oracle.
echo "→ 6/6 Ouverture du port ${PORT} dans le pare-feu local…"
if command -v ufw >/dev/null 2>&1; then
    ufw allow "${PORT}/tcp" >/dev/null 2>&1 || true
fi
iptables -I INPUT -p tcp --dport "${PORT}" -j ACCEPT 2>/dev/null || true

# --- Contrôle --------------------------------------------------------------
echo
echo "→ Attente du démarrage…"
for i in $(seq 1 30); do
    sleep 2
    if curl -fsS "http://127.0.0.1:${PORT}/sante" >/dev/null 2>&1; then
        echo
        echo "✅ Le site répond."
        curl -s "http://127.0.0.1:${PORT}/sante" | head -c 300
        echo
        echo
        echo "Adresse publique : http://<IP-PUBLIQUE-DE-LA-VM>/"
        echo "  → l'IP se lit dans la console Oracle, colonne « Public IP »."
        echo
        echo "⚠️  N'oubliez pas la règle d'entrée dans la console Oracle :"
        echo "    Networking → VCN → Security Lists → Add Ingress Rule"
        echo "    source 0.0.0.0/0, protocole TCP, port ${PORT}."
        echo "    Sans elle, la page ne s'ouvrira pas depuis Internet."
        exit 0
    fi
done

echo "❌ Le site ne répond pas. Voici les dernières lignes du conteneur :"
docker logs --tail 40 ticmaster
exit 1
