# TIC MASTER — Audit technique avant modernisation « V2 »
**Aupairworld MADA · plateforme éducative** · audit daté du **6 novembre 2026**
Version en production au moment de l'audit : **V3.6 — build 1.005.4**
Sites contrôlés : `https://ticmaster.onrender.com` (Render, PostgreSQL) et `https://aupairworldmada.pythonanywhere.com` (PythonAnywhere).

> **Méthode.** Toutes les valeurs de ce document ont été **mesurées sur le code réellement présent** dans le dépôt et, quand c'est indiqué, **sur les deux sites en production**. Aucune technologie n'a été supposée. Les commandes de reproduction figurent en annexe (§13). Les points non testés sont signalés comme tels.

---

## 1. Synthèse — le verdict en dix lignes

1. **La plateforme n'est pas un prototype.** 34 156 lignes de Python, 116 gabarits, 208 routes, 36 tables, 90 index, **549 tests automatisés verts**, deux hébergeurs en production.
2. **Le backend est déjà celui que la mission demande** : Python + **Flask 3.1.3**, SQLAlchemy 2.1.6, **PostgreSQL en production** (Render), Gunicorn 2×4. React, Node et PHP ne sont **pas** présents — et n'ont pas à l'être.
3. **Le frontend n'est pas React** : Jinja2 + **JavaScript vanilla (8 fichiers, 5 165 lignes)** + un **design system par jetons CSS** (7 208 lignes). C'est ce système qui a permis de livrer les 7 univers visuels du build 1.005.4 en remplaçant des variables, pas des pages.
4. **La sécurité de base est déjà solide** : CSP à nonce, HSTS, Argon2id, sessions en base avec jetons hachés, CSRF global, journal d'audit, rôles vérifiés côté serveur, uploads validés. Ce que j'ai vérifié en production est plus complet que ce que la mission suppose absent.
5. **Les vrais manques sont ailleurs** : limitation de débit **absente sur 34 routes d'ACTUALITÉS** (publications, commentaires, réactions), **notification par interrogation toutes les 2 secondes** (coût serveur), **aucune recherche globale**, fichiers Python monolithiques (`admin.py` = 2 995 lignes), **pas de migrations versionnées** (schéma idempotent maison), **pas de supervision d'erreurs**.
6. **Une réécriture React/TypeScript/Tailwind violerait la consigne n°3** (« interdiction de reconstruire ») pour un gain nul en fonctionnalités : 116 gabarits + 208 routes devraient être doublés, et les 549 tests existants ne protègeraient plus rien.
7. **PostgreSQL est déjà en place** (Render `ticmaster-db`, `DATABASE_URL` injectée par `render.yaml`) ; SQLite ne sert qu'au développement local et aux tests.
8. **Le temps réel existe déjà, mais par interrogation.** Passer à WebSocket exigerait de changer de modèle d'exécution Gunicorn ; je propose **SSE + interrogation adaptative** (mesuré, réversible) plutôt qu'un chantier de réécriture.
9. **Les gains les plus rentables sont mesurables** : cache statique versionné, limitation de débit étendue, interrogation intelligente, index ciblés, découpage des gros modules.
10. **Aucune donnée, aucun compte, aucune permission ne sera modifié** par ce plan : tout est additif, testé et réversible.

---

## 2. Architecture réelle détectée

```
                        Navigateur (Android / iPhone / tablette / ordinateur)
                     ┌──────────────────────────────────────────────────────┐
                     │ Jinja2 rendu serveur  +  JS vanilla (fetch)          │
                     │ design system CSS : 11 feuilles, jetons --bg…--shadow│
                     │ 7 univers visuels : html[data-event="<clé>"]         │
                     └───────────────┬──────────────────────────────────────┘
                                     │ HTTPS (CSP nonce, HSTS, CSRF)
                     ┌───────────────▼──────────────────────────────────────┐
                     │ Gunicorn 2 workers × 4 threads  (SyncWorker)         │
                     │   Flask 3.1.3 · 12 blueprints · 208 routes           │
                     │   app/security/core.py : CSRF, sessions, rôles,      │
                     │   limitation de débit, journal d'audit               │
                     └───────────────┬──────────────────────────────────────┘
                                     │ SQLAlchemy 2.1.6
        ┌────────────────────────────┴──────────────────────────────┐
        │                                                            │
┌───────▼────────┐                                        ┌──────────▼─────────┐
│ PostgreSQL     │  Render, plan gratuit, région Frankfurt│ SQLite (dev/tests) │
│ 36 tables      │  328 colonnes · 90 index               │ instance/*.db 11 Mo│
└───────┬────────┘                                        └────────────────────┘
        │
┌───────▼──────────────────────────────────────────────────────────────────────┐
│ Stockage de fichiers « en base » : avatars (LargeBinary), pièces jointes,     │
│ images du fil, images des univers visuels — survit à chaque redéploiement.    │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Points structurants à connaître avant toute modification**

| Sujet | Réalité du code |
|---|---|
| Rendu | 100 % serveur (Jinja). 90 gabarits héritent de `base.html` (75), `base_public.html` (13) ou `base_exam.html` (2) ; 26 partiels/autonomes. |
| Interactions | `fetch()` + JSON sur **21 points d'entrée `/api/…`** ; aucune SPA. |
| État client | `localStorage` (thème clair/sombre, préférences) + `User.prefs` en base. |
| Temps réel | **Interrogation périodique** : messages 2 s, fil 4 s, bandeau 20 s, notifications 25 s, univers visuel 40 s, filigrane 60 s. |
| Migrations | `app/schema.py` : `create_all` + `ALTER TABLE` idempotents au démarrage (**pas d'Alembic**). |
| Sauvegardes | Copie de `instance/ticmaster.db` avant chaque lot (dépôt `backups/`), + `pg_dump` à faire pour Render. |
| Veille | Module `app/veille.py` qui réveille Render toutes les 5 min (visible sur `/sante`). |

---

## 3. Technologies réellement utilisées (vérifiées dans `requirements.txt` et le code)

| Couche | Technologie | Version | Preuve |
|---|---|---|---|
| Langage serveur | Python | 3.12.6 (Render) | `render.yaml` → `PYTHON_VERSION` |
| Framework | **Flask** | 3.1.3 | `requirements.txt` |
| ORM | SQLAlchemy / Flask-SQLAlchemy | 2.1.6 / 3.1.1 | idem |
| Moteur de gabarits | Jinja2 | 3.1.6 | idem |
| Serveur WSGI | Gunicorn | 26.2.0 | `render.yaml` : `--workers 2 --threads 4` |
| Base production | **PostgreSQL** | psycopg2-binary 2.9.10 | `DATABASE_URL fromDatabase` |
| Base locale/tests | SQLite | stdlib | `config.py` |
| Mots de passe | **Argon2id** (`argon2-cffi` 25.1.0), repli `scrypt` | — | `app/security/hashing.py` |
| Sessions | Table `auth_sessions`, **jeton haché**, cookie `tic_auth` HttpOnly/SameSite=Lax/Secure | — | `app/security/core.py` |
| Frontend | HTML5 + **CSS3** (jetons) + **JS vanilla** (aucun framework) | — | 11 CSS / 8 JS |
| Tests | pytest | 549 cas | `tests/` (25 fichiers) |
| Déploiement | Render (Blueprint `render.yaml`) + PythonAnywhere (API REST) | — | mesuré |

**Absents du dépôt (vérifié)** : React, TypeScript, Node.js, npm, Tailwind, Webpack/Vite, Socket.IO, Elasticsearch, PHP, Drupal, Alembic, Redis.

---

## 4. Inventaire mesuré

| Indicateur | Valeur |
|---|---|
| Fichiers Python | 77 · **34 156 lignes** |
| Gabarits HTML | 116 · **69 295 lignes** |
| JavaScript | 8 fichiers · **5 165 lignes** |
| CSS | 11 fichiers · **7 208 lignes** |
| Routes | **208** (109 GET, 118 POST, 1 DELETE) |
| Blueprints applicatifs | **12** — admin 78 · actualités 34 · social 19 · événements 16 · learning 15 · user 12 · public 9 · notifications 9 · exam 7 · auth 6 · palette 1 · pièces jointes 1 |
| Points d'entrée JSON | **21** sous `/api/…` |
| Tables | **36** · 328 colonnes · **90 index explicites** |
| Tests automatisés | **549** (25 fichiers) |
| Contrôles d'intégration `tools/verify.py` | **545** en local, **544** sur chaque site de production |
| Recette navigateur (Chromium) | 38 vérifications · 24 captures des 7 univers |

**Fichiers les plus volumineux** (candidats au découpage, sans réécriture) :

| Fichier | Lignes |
|---|---|
| `app/blueprints/admin.py` | 2 995 |
| `app/seed_content.py` | 1 512 |
| `app/blueprints/actualites.py` | 1 483 |
| `app/models.py` | 1 295 |
| `app/blueprints/social.py` | 1 294 |
| `app/visual_events.py` | 1 287 |

---

## 5. Sécurité — mesurée, pas supposée

### 5.1 Ce qui est déjà en place (vérifié en production)

| Mesure | État | Preuve |
|---|---|---|
| Content-Security-Policy | **Oui**, `script-src 'self' 'nonce-…'`, `frame-ancestors 'self'`, `base-uri 'self'` | en-tête relevé sur les 2 sites |
| Strict-Transport-Security | **Oui**, `max-age=31536000; includeSubDomains` | mesuré sur les 2 sites (HTTPS) |
| X-Frame-Options / nosniff / Referrer-Policy / Permissions-Policy | **Oui** | en-têtes relevés |
| CSRF | **Global**, jeton de session validé avant toute route POST (`validate_csrf`) | `app/__init__.py` l.163 |
| Injection SQL | **Aucune requête métier en SQL brut** ; 6 `text()` cantonnés à `schema.py` (DDL interne) et à un `SELECT 1` de santé ; **0 filtre construit par f-string** | `grep` exhaustif |
| XSS | **0 usage de `|safe`** dans les 116 gabarits ; auto-échappement Jinja partout | `grep` |
| Mots de passe | Argon2id (repli scrypt), **jamais de texte clair**, politique de complexité | `hashing.py`, `password_errors()` |
| Sessions | Jeton aléatoire **haché en base**, expiration 8 h, révocation par appareil, **jamais de déconnexion imposée par une autre connexion** | `create_auth_session`, `revoke_*` |
| Rôles | Vérification **côté serveur** (`super_admin_required`, `roles_required`, `can_manage_user`), 403 tracé au journal | `security/core.py` l.266-310 |
| Limitation de débit | Connexion (8 essais/heure par compte + seuil par IP), messages (20/min), réinitialisation (8/h) | `auth.py`, `social.py` |
| Uploads | Extension + **vérification du contenu réel** (`is_real_image`), 30 Mo max, stockage hors racine web | `utils.py`, `MAX_CONTENT_LENGTH` |
| Journal d'audit | `audit_logs` (8 colonnes, 3 index), actions sensibles tracées | `log_audit` |
| Secrets | **Aucun secret dans le dépôt** ; `.env` exclu ; `SECRET_KEY` généré par Render | `render.yaml`, `.gitignore` |
| Inscription publique | **Désactivée** (conforme à la consigne) | routes `auth` : aucune inscription |
| En-têtes sur erreurs | Les pages 403/404/500 passent par `base_public` et reçoivent la CSP | recette navigateur |

### 5.2 Ce qui manque réellement

| # | Faiblesse mesurée | Risque | Correctif proposé |
|---|---|---|---|
| S1 | **Limitation de débit absente sur `actualites.py` (34 routes)** : publication, commentaire, réaction, signalement, partage | Spam / déni de service applicatif | Réutiliser `limiter.hit()` déjà présent, par utilisateur et par action (ex. 10 publications/10 min, 30 commentaires/5 min) |
| S2 | Limitation absente sur `learning`, `exam`, `notifications`, `user` | Bourrage de réponses, sondages massifs | Mêmes seuils, configurables dans `settings` |
| S3 | Pas de **verrou optimiste** sur les réactions/compteurs | Doubles comptages en concurrence | `SELECT … FOR UPDATE` ciblé ou `UPDATE … WHERE value = ancien` |
| S4 | Pas de **supervision d'erreurs** (ni Sentry, ni agrégation de logs) | Une 500 en production passe inaperçue | Journalisation structurée + alerte e-mail simple, sans dépendance payante |
| S5 | Migrations **non versionnées** (`schema.py` idempotent) | Risque d'écart entre environnements | Registre de migrations numérotées, testé, sans Alembic destructeur |
| S6 | Pas de **rotation de `SECRET_KEY`** documentée | Compromission non réparable | Procédure documentée + invalidation propre des sessions |
| S7 | `MAX_CONTENT_LENGTH` 30 Mo global, pas de quota par utilisateur | Remplissage de la base (fichiers en base) | Quota par compte + purge |

> **Aucune faille critique ouverte n'a été trouvée.** Les points S1–S7 sont des durcissements, pas des brèches.

---

## 6. Performance — mesures réelles

### 6.1 Coût serveur par page (base de test, données réelles de structure)

| Page | Statut | Requêtes SQL | Temps | Poids HTML |
|---|---|---|---|---|
| `/espace` (accueil élève) | 200 | **20** | 148 ms (à froid, compilation Jinja incluse) | 48,7 Ko |
| `/actualites` | 200 | **22** | 96 ms | 59,2 Ko |
| `/api/notifications` | 200 | 8 | 7,8 ms | 0,1 Ko |
| `/api/messages` | 200 | 7 | 8,6 ms | 0,1 Ko |
| `/api/posts` | 200 | 7 | 17,2 ms | 0,3 Ko |

**Lecture** : aucune requête N+1 massive ; le budget de 20–22 requêtes est correct pour une page connectée. Le coût dominant n'est pas la base, c'est **le volume transféré** et **la fréquence d'interrogation**.

### 6.2 Poids réseau (mesuré en production)

| Ressource | Poids brut | Compression | Cache |
|---|---|---|---|
| `app.css` | **216,5 Ko** | **br** sur Render, **gzip** sur PythonAnywhere (fournie par l'hébergeur) | `Cache-Control: no-cache` → **revalidation à chaque visite** |
| `actualites.js` | 81,4 Ko | idem | idem |
| `actualites.css` | 59,4 Ko | idem | idem |
| `app.js` | 54,1 Ko | idem | idem |
| Feuille d'effets d'un univers | ~2 Ko | idem | idem |

**Temps de réponse mesurés depuis un client externe** : `/` 0,42–0,46 s · `/auth/connexion` 0,25–0,27 s · `/a-propos` 0,29–0,60 s.

> **Correction importante par rapport à mes hypothèses de départ** : la compression **est** active en production (Render en Brotli, PythonAnywhere en gzip) et **HSTS est bien émis** sur les deux sites. Ce sont les hébergeurs qui les fournissent — il ne faut donc **pas** ajouter Flask-Compress (gain nul, risque de double compression).

### 6.3 Goulots d'étranglement réels

| # | Constat | Impact |
|---|---|---|
| P1 | Interrogation des messages **toutes les 2 s** par client connecté | Sur un plan gratuit Render, 30 élèves = 900 requêtes/minute pour du vide |
| P2 | Pas d'interrogation **adaptative** : les intervalles ne s'allongent pas quand l'onglet est caché ou inactif | Batterie Android, données mobiles |
| P3 | Fichiers statiques **non empreintés** (`app.css` sans `?v=`) → impossible de mettre un cache long | Revalidation à chaque navigation |
| P4 | Aucune image en `loading="lazy"` sauf 9 occurrences | Téléchargement inutile sur mobile |
| P5 | `app.css` monolithique de 216 Ko chargé sur **toutes** les pages | ~50 Ko compressés inutiles sur les pages publiques |
| P6 | Absence de cache mémoire pour `Setting`/matières/univers (déjà partiellement fait pour les événements) | Quelques requêtes répétées par page |

---

## 7. Décisions sur la liste technologique demandée

La mission demande d'adopter « selon leur pertinence et leur compatibilité ». Voici les décisions, motivées par les mesures ci-dessus.

| Technologie demandée | Décision | Justification |
|---|---|---|
| **React** | **NON** (refusée) | Réécrire 116 gabarits et 208 routes en SPA = **reconstruction complète**, interdite par la consigne n°3 et par les instructions permanentes (« ne pas reconstruire la plateforme »). Le rendu serveur actuel est plus rapide à froid (0,25 s TTFB) et n'a ni écran blanc ni `hydration`. Les 549 tests protègent le serveur, pas un front parallèle. |
| **TypeScript** | **NON** pour l'instant | Le JS représente 5 165 lignes ; le porter en TS imposerait une chaîne Node/Vite, un double build et une régression du déploiement Render (commandes actuelles : `pip install`). Bénéfice nul côté utilisateur. |
| **Tailwind CSS** | **NON** (refusée) | Le design system par **jetons CSS** déjà en place fait exactement le travail de Tailwind et a prouvé sa puissance : les 7 univers visuels se sont appliqués à **toutes** les pages en remplaçant des variables. Ajouter Tailwind créerait un **second système rival** — explicitement interdit. |
| **Node.js** | **NON** | Backend Flask fonctionnel, testé, déployé, en Argon2id et PostgreSQL. Le remplacer serait un suicide opérationnel. |
| **PHP / Drupal** | **NON** | Aucune intégration Drupal n'existe dans le code (vérifié). La mission elle-même la conditionne à une « véritable intégration justifiée ». |
| **PostgreSQL** | **DÉJÀ FAIT** | `render.yaml` provisionne `ticmaster-db` et injecte `DATABASE_URL`. Rien à migrer. **Action** : index ciblés + sauvegardes `pg_dump`. |
| **API REST** | **DÉJÀ, à compléter** | 21 points d'entrée JSON existants. **Action** : contrat JSON homogène (`{ok, data, error}`), codes HTTP corrects, limitation de débit, versionnage `/api/v1` en conservant les anciennes URL. |
| **WebSocket / Socket.IO** | **DIFFÉRÉ — SSE d'abord** | Gunicorn en `SyncWorker` (2×4 threads) : un WebSocket maintiendrait un thread occupé par client (~8 clients maximum). Socket.IO exigerait `gevent` + Redis, donc **changement d'architecture d'exécution** et risque sur Render gratuit. **Solution mesurable et réversible** : (a) interrogation **adaptative** (pause si onglet caché, recul exponentiel, reprise au retour), (b) **SSE** (`text/event-stream`) pour notifications et messages, derrière un interrupteur, activable quand le trafic le justifie. |
| **Elasticsearch** | **NON** | 36 tables, base de 11 Mo, quelques milliers de lignes. PostgreSQL `ILIKE` + index trigram (`pg_trgm`) donnent des résultats < 20 ms. Elasticsearch ajouterait un serveur, de la mémoire et une panne de plus. |
| **Cache intelligent** | **OUI — ciblé** | Cache mémoire par requête (déjà prouvé sur les univers visuels : 12 → 1 requête), en-têtes `Cache-Control` avec empreinte de build pour les statiques, cache court (10 s) sur les compteurs publics. |
| **Recherche avancée** | **OUI — sans Elasticsearch** | Une page `/recherche` unifiée (élèves, cours, exercices, résultats, messages, actualités) avec filtres par rôle et index `pg_trgm`. |

**Architecture cible retenue** : *Flask 3 + Jinja2 + design system par jetons + PostgreSQL + API JSON + SSE progressive*. **Aucune reconstruction**, uniquement des ajouts et des durcissements testés.

---

## 8. Risques et contraintes d'hébergement

| Risque | Réalité | Parade |
|---|---|---|
| Render gratuit : mise en veille | Déjà neutralisée par `app/veille.py` (`/sante` l'expose) | Conserver ; documenter |
| Render gratuit : mémoire 512 Mo | Gunicorn 2×4 : OK aujourd'hui | Surveiller si ajout de SSE (1 thread par flux) |
| PostgreSQL gratuit Render | **Expire le 27/11/2026** | Sauvegarder (`pg_dump`) **avant** cette date, prévoir l'offre payante ou l'export |
| PythonAnywhere 40 req/min (API) | Contrainte du **déploiement**, pas du site | Les scripts de mise à jour attendent déjà entre les appels |
| Déploiement double | Deux hébergeurs, deux modes de livraison (archive tar pour Render, API REST pour PA) | Maintenir `tools/verify.py` sur les **deux** après chaque lot (déjà en place) |
| Fichiers en base | Avatars et médias en `LargeBinary` | Sauvegarde de la base = sauvegarde des fichiers : cohérent, mais la base grossit |
| Pas de migrations versionnées | `schema.py` idempotent | Registre de migrations testé (lot D) |

---

## 9. Plan de modernisation progressif (builds 1.005.5 → 1.006.0)

Chaque lot est **additif**, testé, réversible, sauvegardé avant, et déployé sur **les deux** sites. Aucun lot ne touche aux données existantes ni aux permissions.

### Lot A — Durcissement et performance immédiate *(build 1.005.5)* — risque faible
- Limitation de débit sur ACTUALITÉS, cours, examens, notifications (seuils en base, réglables par le super admin).
- Interrogation **adaptative** : pause automatique onglet caché, recul progressif, reprise immédiate au retour (messages 2 s → 15 s quand inactif, notifications 25 s → 60 s).
- Cache statique avec empreinte de build (`?v=1.005.5`) + `Cache-Control: public, max-age=31536000, immutable` sur les ressources versionnées.
- `loading="lazy"` + `decoding="async"` généralisés sur les images non critiques.
- Journalisation structurée des erreurs 500 (sans donnée personnelle) + compteur `/sante` enrichi.
- **Tests** : nouveaux cas de limitation, mesure avant/après des requêtes/minute, `pytest` complet, `verify.py` sur les 2 sites.

### Lot B — Recherche globale *(build 1.005.6)* — risque faible
- Page `/recherche` unifiée : élèves, cours, exercices, résultats, messages, actualités.
- Filtres par rôle (un élève ne voit que ce à quoi il a droit — contrôle serveur), tri, pagination.
- Index `pg_trgm` sur `users`, `modules`, `lessons`, `posts` (créés par `schema.py`, ignorés sur SQLite).
- **Tests** : 12 cas de permissions et de pertinence.

### Lot C — Temps réel progressif *(build 1.005.7)* — risque moyen
- **SSE** pour notifications et messages (`/api/events`), avec repli automatique sur l'interrogation si le flux tombe.
- Interrupteur en base (`settings.realtime`), désactivé par défaut : activation testée puis généralisée.
- **Batterie de tests** : 20 connexions simultanées, coupure réseau, reconnexion, absence de fuite mémoire.

### Lot D — Dette et robustesse *(build 1.005.8)* — risque moyen
- Découpage de `admin.py` (2 995 lignes) en modules thématiques **sans changer une seule URL** (blueprints conservés, routes ré-exportées).
- Registre de migrations numérotées (remplace `schema.py` à terme, cohabitation d'abord).
- Quotas d'upload par compte, purge des fichiers orphelins.
- **Tests** : les 549 existants doivent rester verts **sans modification** — c'est la garantie du découpage.

### Lot E — Expérience premium *(build 1.005.9)* — risque faible
- Composants communs manquants (squelettes de chargement, états vides, modales, toasts homogènes).
- Accessibilité : contrastes vérifiés, focus visible, libellés ARIA, navigation clavier.
- Tableaux de bord par rôle enrichis (graphiques légers en SVG, sans bibliothèque).

### Lot F — Tableau de bord de supervision *(build 1.006.0)* — risque faible
- Page super admin : requêtes/minute, temps de réponse moyen, erreurs 500, connexions actives, taille de la base.
- Alertes e-mail simple (sans service payant).

---

## 10. Ce qui ne sera **pas** fait (et pourquoi)

| Élément | Raison |
|---|---|
| Réécriture React / SPA | Reconstruction complète — interdite par la mission elle-même (§3) et les consignes permanentes |
| Remplacement de Flask ou de PostgreSQL | Le backend fonctionne, est testé (549 cas) et déployé ; le remplacer serait une régression garantie |
| Tailwind | Second design system rival du système par jetons existant |
| Elasticsearch | Volume de données insuffisant ; `pg_trgm` suffit |
| Suppression des données, comptes, rôles, permissions | Interdiction absolue ; **aucune** migration destructive |
| « Données de démonstration » présentées comme réelles | Interdiction explicite ; chaque fonctionnalité livrée est testée sur les 2 sites |
| WebSocket en production immédiate | Le modèle Gunicorn ne le supporte pas sans changement d'exécution ; SSE d'abord, mesuré |

---

## 11. Déploiement — instructions exactes (état vérifié au 6/11/2026)

**Render** (`srv-dbh6u7jbc2fs73fohv20`, plan gratuit, Frankfurt)
```
buildCommand : curl -fsSL https://aupairworldmada.pythonanywhere.com/static/releases/ticmaster-v36b4.tar.gz \
               -o /tmp/tm.tgz && tar -xzf /tmp/tm.tgz -C . && rm -f /tmp/tm.tgz \
               && pip install -r requirements.txt
startCommand : python seed.py bootstrap && gunicorn wsgi:app --bind 0.0.0.0:$PORT \
               --workers 2 --threads 4 --timeout 120
healthCheck  : /sante
variables     : SECRET_KEY (générée), DATABASE_URL (fromDatabase), COOKIE_SECURE=1,
                AUTH_SESSION_HOURS=8, FLASK_ENV=production, PYTHON_VERSION=3.12.6
```

**PythonAnywhere** (`aupairworldmada.pythonanywhere.com`) : téléversement par API REST (`tools` hors dépôt), puis `POST /api/v0/user/aupairworldmada/webapps/aupairworldmada.pythonanywhere.com/reload/`.

**Ordre obligatoire d'une mise à jour** : sauvegarde base → tests locaux → téléversement PA → vérification `sha256` de l'archive → rechargement PA → déploiement Render → `verify.py` sur les **deux** sites.

---

## 12. Points à trancher avant le lot A

1. **Confirmez-vous le refus de la réécriture React/TypeScript/Tailwind** au profit du durcissement de l'existant ? (recommandation ferme : oui — c'est la seule voie compatible avec « ne pas reconstruire » et « aucune régression ».)
2. **Temps réel** : SSE progressive (recommandé, réversible) ou statu quo (interrogation seule, mais optimisée) ?
3. **Ordre des lots** : A → B → C → D → E → F (recommandé) ou une priorité différente de votre part ?
4. **PostgreSQL Render expire le 27/11/2026** : faut-il préparer dès maintenant la sauvegarde `pg_dump` et une procédure de repli ?

---

## 13. Annexe — reproductibilité des mesures

```bash
# Inventaire
find . -name "*.py" -not -path "./.git/*" | wc -l
wc -l app/blueprints/*.py app/*.py | sort -rn | head

# Routes
python3 -c "from app import create_app; a=create_app('testing'); print(len(list(a.url_map.iter_rules())))"

# Tables / index
python3 -c "from app import create_app; from app.extensions import db; a=create_app('testing'); print(len(db.metadata.tables))"

# Coût SQL d'une page (compteur before_cursor_execute, voir §6.1)
# En-têtes et compression
curl -s -o /dev/null -D - -H "Accept-Encoding: gzip, br" https://ticmaster.onrender.com/static/css/app.css

# Tests
python3 -m pytest -q          # 549
python3 tools/verify.py       # 545 en local
```

---

*Audit établi par analyse du code réel et mesures en production. Les valeurs non mesurées sont explicitement signalées. Aucun fichier de l'application n'a été modifié pour produire ce document.*
