# Sauvegarde et restauration PostgreSQL — TIC MASTER

**Aupairworld MADA** · procédure à lire **avant** d'en avoir besoin.

> La base gratuite Render (`ticmaster-db`, plan *free*) **expire le 27 novembre 2026**. Passé cette date, la base est suspendue puis supprimée par l'hébergeur. Cette procédure permet de sauvegarder maintenant, de vérifier la sauvegarde, puis de restaurer sur une nouvelle base sans perdre une seule donnée.

---

## 1. Ce qu'il faut savoir

| Élément | Détail |
|---|---|
| Base de production | PostgreSQL Render, région Frankfurt, plan gratuit |
| Variable lue par l'application | `DATABASE_URL` (Render l'injecte depuis `render.yaml`) |
| Fichiers de l'application | **stockés dans la base** (avatars, médias, images des univers) → **une sauvegarde de la base sauvegarde aussi les fichiers** |
| Sauvegarde locale SQLite | `instance/ticmaster.db` (développement/tests) — sans rapport avec la production |
| Format recommandé | `pg_dump -Fc` (compressé, restaurable table par table) |

---

## 2. Sauvegarder

```bash
# 1) récupérer la chaîne de connexion
#    Render → service « ticmaster » → Environment → DATABASE_URL
#    (utiliser l'« Internal Database URL » depuis un shell Render,
#     ou l'« External Database URL » depuis un poste de travail)
export DATABASE_URL="postgresql://utilisateur:motdepasse@hote:5432/ticmaster"

# 2) sauvegarder + vérifier + rotation
bash tools/sauvegarde_postgres.sh backups 10
```

Le script :
1. refuse de tourner sans `DATABASE_URL` (aucune valeur par défaut, aucun secret en clair) ;
2. écrit `backups/ticmaster-postgres-AAAAMMJJ-HHMMSS.dump` ;
3. **relit l'archive** (`pg_restore --list`) pour prouver qu'elle est exploitable ;
4. affiche l'empreinte `sha256` (à conserver dans le journal des livraisons) ;
5. supprime les sauvegardes au-delà des 10 plus récentes.

**À faire** : copier le fichier hors du serveur (disque externe, cloud privé). Une sauvegarde qui ne vit que sur le serveur sauvegardé n'est pas une sauvegarde.

---

## 2 bis. Sauvegarde portable, sans `pg_dump`

`tools/sauvegarde_base.py` fait le même travail **avec les seules dépendances déjà
installées** (SQLAlchemy + psycopg2). Il fonctionne sur PostgreSQL **et** sur SQLite.

```bash
export DATABASE_URL="postgresql://…"
python3 tools/sauvegarde_base.py --dossier backups --prefixe prod
```

Il produit trois fichiers horodatés :

| Fichier | Contenu |
|---|---|
| `prod-AAAAMMJJ-HHMMSS.json.gz` | toutes les tables, **types préservés** (dates, binaires en base64, décimaux) |
| `prod-AAAAMMJJ-HHMMSS.sql` | `INSERT` rejouables dans `psql` ou `sqlite3` |
| `prod-AAAAMMJJ-HHMMSS.manifeste.json` | nombre de lignes par table + empreintes `sha256` |

**Garantie de complétude** : le script relit sa propre copie, compare les compteurs
table par table et **s'arrête** au moindre écart. Il refuse aussi de sauvegarder une
base vide.

**Restauration vérifiée** (mode `--restaurer`) : refuse une base cible non vide sans
`--vider`, reconstruit les dates et les images binaires dans leur type d'origine.

> **Ce qui a réellement été testé** : export et restauration effectués sur la base
> locale (`instance/ticmaster.db`) — **31 852 lignes, 36 tables, aucun écart**, dates
> et binaires identiques. En revanche, **la sauvegarde de la base Render n'a pas pu
> être exécutée depuis l'environnement de développement** : l'URL fournie par Render
> utilise un hôte interne (`dpg-…-a`) qui n'est joignable que depuis Render. Lancez
> la commande depuis un shell Render, depuis un poste disposant de l'URL **externe**,
> ou via une tâche planifiée hébergée.

## 3. Restaurer sur une base neuve

```bash
# 1) créer la nouvelle base PostgreSQL (Render → New → PostgreSQL)
export NOUVELLE_URL="postgresql://…/ticmaster_nouveau"

# 2) restaurer
pg_restore --dbname="$NOUVELLE_URL" --no-owner --no-privileges \
           backups/ticmaster-postgres-20261106-210000.dump

# 3) vérifier quelques tables critiques
psql "$NOUVELLE_URL" -c "SELECT count(*) AS comptes FROM users;"
psql "$NOUVELLE_URL" -c "SELECT count(*) AS publications FROM posts;"
psql "$NOUVELLE_URL" -c "SELECT count(*) AS messages FROM messages;"
psql "$NOUVELLE_URL" -c "SELECT count(*) AS visuels FROM visual_themes;"
```

Le schéma et les données sont restaurés **ensemble** : aucune migration n'est nécessaire après une restauration.

---

## 4. Basculer l'application sur la nouvelle base

1. Render → service `ticmaster` → **Environment** → modifier `DATABASE_URL` (nouvelle chaîne).
2. `Manual Deploy` → *Clear build cache & deploy*.
3. Vérifier :
   ```bash
   curl -s https://ticmaster.onrender.com/sante
   ```
   Attendu : `{"status": "ok", "database": true, "version": {"libelle": "V3.6 build 1.005.5"}}`.
4. Se connecter avec le compte fondateur et vérifier : cours, actualités, messages, bulletins.
5. Conserver l'ancienne base **en lecture seule** au moins 7 jours avant de la supprimer.

---

## 5. Calendrier recommandé avant le 27/11/2026

| Date | Action |
|---|---|
| **Immédiatement** | Première sauvegarde + copie hors serveur + `sha256` noté |
| J-15 (12/11) | Deuxième sauvegarde, **test de restauration complet** sur une base jetable |
| J-7 (20/11) | Créer la base de remplacement (payante ou autre hébergeur) et y restaurer |
| J-3 (24/11) | Basculer `DATABASE_URL`, vérifier `/sante` et le parcours élève |
| J-1 (26/11) | Sauvegarde finale de l'ancienne base, gel des écritures pendant la bascule |

---

## 6. Ce que ce dispositif ne couvre pas

- **Pas de sauvegarde automatique planifiée** : le plan gratuit Render ne fournit pas de sauvegardes managées. Le script est prévu pour être lancé manuellement ou par une tâche planifiée externe (cron d'un poste, GitHub Actions, PythonAnywhere).
- **Pas de restauration à chaud** : la bascule demande quelques minutes d'indisponibilité.
- **Pas de sauvegarde des variables d'environnement** : consigner `SECRET_KEY` et `DATABASE_URL` dans un coffre-fort, pas dans le dépôt.

---

*Document lié : [`AUDIT-V2.md`](AUDIT-V2.md) §8 (risques d'hébergement) et [`V3.6-DURCISSEMENT.md`](V3.6-DURCISSEMENT.md).*
