#!/usr/bin/env bash
# Bascule l'application sur Oracle Cloud (ou revient en arrière).
#
#   ./outils/basculer_oracle.sh activer   "UTILISATEUR" "MOT_DE_PASSE" "DSN"
#   ./outils/basculer_oracle.sh verifier
#   ./outils/basculer_oracle.sh annuler
#
# « annuler » supprime les trois variables : l'application revient
# immédiatement sur sa base actuelle, sans redéploiement de code.
set -u

SERVICE="srv-dbh6u7jbc2fs73fohv20"
ACTION="${1:-verifier}"
: "${RENDER_TOKEN:?Définir RENDER_TOKEN avant avant de lancer ce script}"
API="https://api.render.com/v1/services/$SERVICE"

lister() {
  curl -s "$API/env-vars?limit=100" -H "Authorization: Bearer $RENDER_TOKEN" > /tmp/_envs.json
  python3 - "$@" <<'PY'
import json, sys
try:
    donnees = json.load(open('/tmp/_envs.json'))
except Exception:
    print('  (réponse illisible)'); raise SystemExit(0)
trouve = False
for e in donnees:
    v = e.get('envVar', {})
    k = v.get('key', '')
    if k.startswith('ORACLE_'):
        trouve = True
        val = v.get('value') or ''
        print(f"  {k} = " + '*' * min(8, len(val)))
if not trouve:
    print('  aucune variable ORACLE_* définie (base actuelle conservée)')
PY
}

case "$ACTION" in
  activer)
    U="${2:?utilisateur manquant}"; P="${3:?mot de passe manquant}"; D="${4:?DSN manquant}"
    curl -s -X PUT "$API/env-vars" \
      -H "Authorization: Bearer $RENDER_TOKEN" -H "Content-Type: application/json" \
      -d "[{\"key\":\"ORACLE_USER\",\"value\":\"$U\"},
           {\"key\":\"ORACLE_PASSWORD\",\"value\":\"$P\"},
           {\"key\":\"ORACLE_DSN\",\"value\":\"$D\"}]" -o /dev/null -w "  variables définies : HTTP %{http_code}\n"
    curl -s -X POST "$API/deploys" -H "Authorization: Bearer $RENDER_TOKEN" \
      -H "Content-Type: application/json" -d '{"clearCache":"do_not_clear"}' \
      -o /dev/null -w "  redéploiement lancé : HTTP %{http_code}\n"
    ;;
  annuler)
    curl -s -X DELETE "$API/env-vars/ORACLE_USER"     -H "Authorization: Bearer $RENDER_TOKEN" -o /dev/null -w "  ORACLE_USER supprimé : HTTP %{http_code}\n"
    curl -s -X DELETE "$API/env-vars/ORACLE_PASSWORD" -H "Authorization: Bearer $RENDER_TOKEN" -o /dev/null -w "  ORACLE_PASSWORD supprimé : HTTP %{http_code}\n"
    curl -s -X DELETE "$API/env-vars/ORACLE_DSN"      -H "Authorization: Bearer $RENDER_TOKEN" -o /dev/null -w "  ORACLE_DSN supprimé : HTTP %{http_code}\n"
    ;;
  verifier)
    echo "Variables Oracle actuellement définies :"
    lister
    echo
    echo "Base réellement utilisée par l application :"
    curl -s "https://ticmaster.onrender.com/api/sante" 2>/dev/null | head -c 300 || echo "  (point de santé indisponible)"
    ;;
  *)
    echo "Action inconnue : $ACTION (attendu : activer, verifier, annuler)"; exit 2;;
esac
