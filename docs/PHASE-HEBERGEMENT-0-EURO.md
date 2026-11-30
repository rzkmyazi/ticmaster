# Hébergement à 0 € — rapport technique et plan (10/11/2026)

**Question posée** : « As-tu des solutions pour la base Render et l'API PA ? Je n'ai
pas d'argent pour un hébergement. »

**Réponse courte** : oui. Rien n'oblige à payer. Une seule des deux échéances met
réellement les données en danger (la base Render) ; l'autre se règle par un clic
gratuit. Trois options sont détaillées ci-dessous, chiffrées et classées, avec la
procédure testée pour chacune.

---

## 1. Ce qui expire exactement — vérifié, pas supposé

| Ressource | Échéance réelle | Ce qui se passe si on ne fait rien | Coût pour l'éviter |
|---|---|---|---|
| **Base PostgreSQL Render** (`dpg-dbh6taqfngtc738ie8j0-a`, plan `free`, PG 16, Francfort) | `expiresAt = 27/11/2026 21:52 UTC` | La base devient inaccessible puis, après **14 jours de grâce** (~11/12/2026), Render **supprime définitivement** la base et toutes les données. Aucune sauvegarde automatique sur le plan gratuit. | **0 €** (changer de base, cf. §3) |
| **Application web PythonAnywhere** | `expiry = 28/11/2026` (vérifié sur `/api/v0/user/aupairworldmada/webapps/…`) | L'application s'arrête jusqu'au renouvellement. | **0 €** — bouton « Run until 3 months from today » dans l'onglet *Web*. À refaire tous les 3 mois. |
| **Jeton API PythonAnywhere** | Aucune expiration constatée ; il fonctionne aujourd'hui (comptes, fichiers, webapp, CPU) | — | 0 € — régénérable à tout moment dans *Account → API token*. |
| **Service web Render** | Pas d'expiration (mise en veille après 15 min d'inactivité, réveil ~50 s) | — | 0 € |

Autrement dit : **le « problème PA » n'en est pas un** (un clic gratuit tous les
trois mois) ; **le vrai sujet est la base Render**, qui sera détruite fin 2026 si
rien n'est fait.

**Base actuelle, mesurée ce jour** : 41 tables, **20 157 lignes**, export complet
de 9,37 Mo — donc très loin des quotas gratuits (0,5 à 1 Go).

---

## 2. Ce que contient réellement la base (pour dimensionner sans se tromper)

| Donnée | Volume |
|---|---|
| Journal d'audit | 17 933 lignes |
| Comptes | 6 (1 fondateur, 2 admins, 3 élèves) |
| Messages / réactions / lectures | 458 / 6 / 251 |
| Publications, commentaires, médias | 53 / 135 / 2 |
| Cours, leçons, exercices, questions | 24 / 45 / 25 / 117 |
| Créneaux d'emploi du temps | 7 |
| Matières, thèmes, images d'univers | 7 / 7 / 3 |

Les photos de profil et les médias sont **dans la base** (base64) : une sauvegarde
JSON suffit, il n'y a aucun fichier à déplacer.

---

## 3. Les trois solutions à 0 €

### Option A — Base PostgreSQL gratuite **sans expiration** (recommandée)

**Neon** (Postgres géré, gratuit, sans carte bancaire) : 0,5 à 1 Go par projet,
**100 heures-calcul par mois**, mise en veille automatique après 5 min
d'inactivité, pas d'expiration. Convient parfaitement à 20 000 lignes et à un
trafic scolaire.

- **Ce qu'on garde** : les deux sites en ligne, avec les mêmes données qu'aujourd'hui.
- **Ce que ça change** : `DATABASE_URL` du service Render pointe vers Neon ; le
  site, l'application et le code restent identiques.
- **Coût** : 0 €. **Durée de vie** : illimitée.
- **Contraintes réelles** : mise en veille après 5 min (première requête 1–2 s plus
  lente), 0,5–1 Go de stockage, 100 h de calcul/mois. Si les 100 h sont épuisées,
  la base se met en pause jusqu'au mois suivant (réglable : brider l'unité de calcul
  à 0,25 étend la durée).
- **À faire de votre côté** : créer le compte gratuit (e-mail, pas de carte),
  copier la chaîne de connexion. **5 minutes.** Je fais tout le reste.

Variantes équivalentes, si Neon ne plaît pas : **Supabase** (0,5 Go, mais la base
se met en pause après 7 jours sans activité — à éviter pour un site consulté par
intermittence) ; **Aiven** (1 Go, offre gratuite, carte parfois demandée).

### Option B — Rester chez Render et **recréer la base gratuite tous les 30 jours**

Aucun compte supplémentaire, aucun tiers. Chaque mois :

1. export JSON complet depuis `/admin/sauvegardes/complete.json.gz` (déjà en place) ;
2. suppression de la base arrivée à échéance, création d'une base gratuite neuve ;
3. mise à jour de `DATABASE_URL`, redéploiement ;
4. restauration de la sauvegarde (`python seed.py restaurer`).

- **Coût** : 0 €. **Inconvénient** : ~15–20 min de travail par mois et un risque
  de perte réelle si une rotation est oubliée (la base est supprimée après la grâce).
- **Pourquoi ce n'est pas ma recommandation** : la sécurité des données dépend
  d'un rendez-vous mensuel, et Render annonce lui-même l'expiration comme
  définitive. C'est faisable en secours, pas comme régime permanent.

### Option C — Consolider sur PythonAnywhere uniquement

PythonAnywhere garde sa base **SQLite** dans un espace disque persistant : aucune
expiration de données, un simple clic de renouvellement tous les 3 mois.

- **Coût** : 0 €. **Inconvénient majeur** : il n'y aurait plus qu'**un seul** site
  en ligne avec les données ; le site Render deviendrait une démonstration dont
  les données repartent de zéro à chaque redéploiement (le disque Render est
  éphémère). Or votre consigne est de maintenir **les deux** sites à jour : cette
  option la contredit, elle n'est retenue que comme repli extrême.

### Comparaison

| | Option A (Neon) | Option B (rotation Render) | Option C (PA seul) |
|---|---|---|---|
| Coût | 0 € | 0 € | 0 € |
| Deux sites avec les mêmes données | **oui** | oui | non |
| Risque de perte de données | **très faible** | moyen (oubli = perte) | nul sur PA, total sur Render |
| Travail récurrent | **aucun** | 15–20 min/mois | 1 clic / 3 mois |
| Compte supplémentaire | oui (gratuit, sans carte) | non | non |

---

## 4. Migration : ce qui a été **réellement testé** aujourd'hui

La procédure n'est pas théorique : elle a été exécutée sur la **vraie base de
production Render**, vers un PostgreSQL local vierge.

| Étape | Résultat mesuré |
|---|---|
| Export intégral depuis l'application (`/admin/sauvegardes/complete.json.gz`) | HTTP 200 — 9,37 Mo — 41 tables — 20 157 lignes |
| Création du schéma sur une base PostgreSQL vierge | 41 tables créées par l'application elle-même |
| Restauration (`python seed.py restaurer --source … --force`) | 2,6 s — **20 157 lignes restaurées, 20 157 attendues, aucune table en écart** |
| Comptes après restauration | `Aupairworld Mada` (super_admin), `mamisoa`, `saholy`, `SVT`, `admin.demo`, `apprenant` — tous `active` |
| Connexion réelle après restauration | fondateur **ok** (4 pages admin en 200), élève **ok** (3 pages en 200) |
| Créneaux d'emploi du temps | **7** affichés, comme en production |

### Le test a trouvé un vrai blocage — corrigé

Après restauration, les données étaient identiques mais **les compteurs
d'identifiants PostgreSQL repartaient de 1** : la première création d'un
enregistrement échouait (`duplicate key value violates unique constraint
"audit_logs_pkey"`). Sur SQLite ce défaut est invisible — il n'aurait donc
apparaît qu'**après** la migration, en production.

Correctif livré dans ce build : `app/backup.py` recale désormais **toutes** les
séquences après restauration (`recaler_sequences()`), appelée automatiquement à la
fin de `restaurer()`. Contrôle après correctif : séquence `audit_logs` = 17 933
(= `max(id)`), et la création suivante obtient bien l'identifiant **17 934**.
5 tests dédiés l'accompagnent (`tests/test_v42_restauration_sequences.py`).

---

## 5. Procédure de bascule (quand vous aurez choisi)

1. **Sauvegarde fraîche** des deux sites (JSON gz) + copie hors dépôt.
2. Déploiement du build **1.018.0** (correctif des séquences) sur PA et Render.
3. Sur Render : `DATABASE_URL` ← chaîne Neon, puis redéploiement (l'application
   crée son schéma toute seule sur la base vide).
4. Restauration de la sauvegarde dans Neon par l'application.
5. **Contrôle** : `20 157` lignes attendues, comparaison table par table, connexions
   des trois rôles, affichage de l'emploi du temps, `/sante`, `verify.py`.
6. Retour arrière possible à tout moment : il suffit de remettre l'ancienne
   `DATABASE_URL` (la base Render reste intacte jusqu'à sa suppression).
7. La base Render expirée ne sera **pas** supprimée par nous : elle restera en
   lecture seule jusqu'à sa date de suppression, comme filet de sécurité.

---

## 6. Calendrier à ne pas manquer

| Date | Action | Coût |
|---|---|---|
| **27/11/2026** | Bascule de la base Render (option A) | 0 € |
| **28/11/2026** | Renouvellement de l'application web PythonAnywhere (onglet *Web*) | 0 € |
| ~11/12/2026 | Suppression automatique de l'ancienne base Render par Render | — |
| Tous les 3 mois | Renouvellement PA (un clic) | 0 € |

## 7. Ce que je ne peux pas faire à votre place

Créer le compte Neon (ou Supabase) : l'inscription demande une adresse e-mail et
un mot de passe, et cette étape vous appartient. Tout le reste — export,
restauration, bascule, vérifications, retour arrière possible — est de mon côté.
Le renouvellement PA est un clic dans votre tableau de bord (je ne peux pas agir
sur l'interface web de PythonAnywhere via son API).
