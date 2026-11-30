# AUDIT TECHNIQUE COMPLET — TIC MASTER

**Aupairworld MADA** · rapport du **8 novembre 2026**
Périmètre audité : **V3.6 build 1.005.8**, commit `370e941`, en production sur
`https://ticmaster.onrender.com` et `https://aupairworldmada.pythonanywhere.com`.

> **Aucune modification n'a été faite.** L'arbre Git est propre (`git status` vide).
> Ce rapport précède le plan de correction, comme demandé.

---

## 0. Verdict en une page

La plateforme est **solide, cohérente et déjà professionnelle sur le plan sécurité**.
Ce qui manque n'est pas de la « reconstruction » : ce sont **des fonctionnalités
précises** (devoirs, emploi du temps, bibliothèque, assistant, gamification XP) et
**une passe de finition** (contraste, cibles tactiles, focus clavier, requêtes N+1).

| Axe | Note | Constat mesuré |
|---|---|---|
| Architecture backend | **9/10** | 13 blueprints, 218 routes, app factory, SQLAlchemy 2.1 |
| Architecture frontend | **7,5/10** | Jinja + JS vanilla cohérents, mais 347 styles en ligne et 1 `base.html` de 476 lignes |
| Sécurité (prompt 14) | **8,5/10** | Argon2id, CSRF global, CSP à nonce, verrouillage, 0 `|safe`, 0 `except:` nu |
| Permissions | **9/10** | 115 décorateurs, 100 % des routes d'administration protégées, contrôle objet présent |
| Base de données | **7/10** | 37 tables, 90 index, intégrité OK ; 10 tables vides ; aucune table pour devoirs / emploi du temps / bibliothèque |
| UI/UX actuelle | **6,5/10** | Thème bleu nuit déjà bon ; 13 textes sur 40 sous le seuil de contraste |
| Mobile | **8/10** | **0 px de débordement** à 320 px ; quelques cibles < 36 px |
| Performances | **6,5/10** | 378–614 Ko par page ; jusqu'à **80 requêtes SQL** sur l'accueil élève |
| Tests | **9,5/10** | **617 tests**, 29 fichiers, tous verts (286 s) |
| Fonctionnalités demandées | **~45 %** | 8 modules livrés, 6 absents, 4 partiels |

**Trois urgences réelles, avant même les prompts 02–15 :**

1. **La base gratuite Render expire le 27 novembre 2026** (19 jours). Sans migration,
   les données de production sont suspendues puis supprimées. La procédure est écrite
   (`docs/SAUVEGARDE-POSTGRES.md`) mais **n'a pas été exécutée**.
2. **Le mot de passe du fondateur est toujours dans l'historique Git public**
   (retiré de l'arbre au commit `afd4d41`, mais lisible dans les commits `6b60481`,
   `822216f`). Rotation recommandée.
3. **29 120 lignes de journal d'audit et 1 914 sessions** sans purge automatique.

---

## 1. Architecture frontend et backend

### 1.1 Backend — Flask 3.1.3, application factory

```
app/
├── __init__.py            create_app(), hooks (CSRF global, maintenance, en-têtes)
├── models.py      1342 l.  37 modèles SQLAlchemy
├── security/               core.py (sessions, rôles, rate-limit, audit) · hashing.py
├── blueprints/             13 modules, 218 routes
├── schema.py               migrations idempotentes (ALTER TABLE ADD COLUMN)
├── seed*.py                contenus initiaux (7 matières, 10 modules, 18 leçons…)
└── hero.py, visual_events.py, navigation.py, palette.py, reports.py, presence.py…
```

| Élément | Mesure |
|---|---|
| Routes | **218** (113 GET, 124 POST, 1 DELETE, 0 PUT/PATCH côté page) |
| Blueprints | admin **78**, actualites **34**, social **19**, evenements **16**, learning **15**, user **12**, images **10**, public **9**, notifications **9**, exam **7**, auth **6**, attachments **1**, palette **1** |
| Serveur | Gunicorn 2 workers × 4 threads, Render Frankfurt (plan free) |
| Base | PostgreSQL en production, SQLite en développement et sur PythonAnywhere |

### 1.2 Frontend — Jinja2 + JavaScript vanilla, sans étape de build

| Élément | Mesure |
|---|---|
| Gabarits | **94 fichiers, 12 428 lignes** ; `base.html` = 476 l., socle unique des 3 interfaces |
| Composants réutilisables | `macros.html` (icon, avatar, badge, progress, stat, empty, pagination, alert, score_ring, icon_picker…) |
| Icônes | **86** symboles SVG maison dans `_sprite.html` (aucune police d'icônes externe) |
| JavaScript | **9 fichiers, 5 555 lignes**, IIFE vanilla, aucun framework |
| CSS | **5 fichiers, 7 885 lignes** ; `app.css` 1 642 règles, `actualites.css` 463 |
| CSP | `script-src 'self' 'nonce-…'` — **0 script en ligne sans nonce** (vérifié) |
| PWA | `manifest`, `service-worker.js`, métadonnées Android/iOS |

**Poids réel d'une page élève** (mesuré, brotli actif) : HTML 58–95 Ko,
CSS 226 Ko, JS 69 Ko → **378–414 Ko** ; la page Actualités monte à **614 Ko**
et Notifications à **559 Ko** (240 Ko de HTML seulement). 7 à 9 requêtes statiques.

---

## 2. « Composants React existants » — constat factuel

**Il n'y a aucun React dans TIC MASTER, et il n'y en a jamais eu.**

Preuves : aucun `.jsx` / `.tsx`, aucun `package.json`, aucun `node_modules`,
aucune étape de compilation, aucun CDN dans les gabarits, et la CSP
n'autoriserait de toute façon aucun script externe. Le JavaScript est écrit en
IIFE vanilla dans `app/static/js/`.

Ce n'est pas un défaut : c'est conforme à la consigne du fondateur (« ne pas
migrer vers React »). Les prompts 02 et 03 qui parlent de « composants React »
seront donc réalisés **en Jinja + CSS + JS vanilla**, dans l'architecture actuelle.

---

## 3. Routes API

Les 218 routes se répartissent en trois familles :

* **Pages rendues** (GET) : 113 ;
* **Mutations de formulaire et d'API** (POST) : 124 — dont 21 protégées par un
  limiteur de débit ;
* **Suppression REST** (DELETE) : 1 (`/api/notifications/<id>`).

Exemples de routes d'API existantes, toutes authentifiées :

| Domaine | Routes |
|---|---|
| Actualités | `GET /actualites/api/fil`, `/api/stories`, `/api/salons`, `/api/nouveautes`, `POST /actualites/<id>/reagir|commenter|partager|signaler` |
| Commentaires | `POST /actualites/commentaire/<id>/modifier|supprimer|reagir`, `GET /actualites/commentaire/<id>/reponses` |
| Messagerie | `GET/POST /api/messages`, `POST /api/messages/<id>/react`, `/api/messages/forward` |
| Notifications | `GET /api/notifications`, `/ping`, `POST /api/notifications/<id>/lue`, `/tout-lire` |
| Battle | `POST /api/battle/create|join|start|answer|rename`, `GET /api/battle/state` |
| Examen | `POST /api/exam/<id>/heartbeat`, `/violation` |

**Deux dettes repérées (aucune suppression sans votre accord) :**

1. `GET /api/posts` renvoie `partials/feed.html`, **qu'aucun gabarit n'inclut** :
   route orpheline. `POST /api/posts` fait doublon avec `/actualites/publier`
   (deux modèles de publication, un seul utilisé par l'interface).
2. `auth.legacy_login` est une route héritée conservée par prudence.

---

## 4. Base de données et relations

**37 tables, 90 index, `PRAGMA integrity_check` = ok.** Les suppressions en
cascade sont déclarées (`ondelete="CASCADE"` sur les contenus liés à un compte).

### 4.1 Volumétrie réelle (base locale, copie de la structure de production)

| Table | Lignes | Table | Lignes |
|---|---:|---|---:|
| audit_logs | **29 120** | post_comments | 176 |
| auth_sessions | **1 914** | lessons / exercises | 18 / 18 |
| notifications | 998 | users | 15 |
| messages | 392 | questions / options | 79 / 314 |
| posts | 64 | modules / subjects | 10 / 7 |

**Tables vides (10)** : `announcements`, `battle_rooms`, `battle_members`,
`hero_images`, `lesson_progress`, `password_reset_requests`, `post_blocks`,
`post_reports`, `post_shares`, `resources`.

Conséquence concrète et vérifiée : le tableau de bord affiche **0 % de
progression** et une **moyenne de 0**, parce que `lesson_progress` est vide et
que les 2 seules tentatives (utilisateur 3) valent 0/6. Ce n'est pas un bug :
c'est le reflet exact de la base. C'est précisément pourquoi le prompt 03 exige
des **états vides** soignés — ils seront visibles tous les jours.

### 4.2 Relations principales

```
users 1─n posts ─1n post_media / post_reactions / post_comments (auto-référent: parent_id)
              └─ post_shares / post_reports / post_blocks / stories ─ story_views / story_replies
subjects 1─n categories ─n modules 1─n lessons 1─n lesson_progress
                                 └─n exercises 1─n questions 1─n options
                                              └─n attempts 1─n answers
users 1─n messages (expéditeur) ─n message_reads · message_reactions
users 1─n notifications (kind, dedupe_key, read_at)
users 1─n battle_members ─n battle_rooms
```

### 4.3 Ce qui manque structurellement

Aucune table pour : **devoirs et rendus**, **emploi du temps / calendrier**,
**bibliothèque documentaire** (filtres matière/niveau/classe/année, favoris,
historique de consultation), **XP / niveaux / badges / récompenses**,
**objectifs hebdomadaires**, **préférences de notifications**.

La table `resources` existe (modules → fichiers) mais reste vide et ne porte ni
niveau, ni classe, ni année, ni type : elle ne suffit pas pour la bibliothèque
du prompt 08.

---

## 5. Rôles réels

**Il y a trois rôles stockés**, pas quatre :

| Valeur en base | Libellé | Comptes | Ce qu'il peut faire |
|---|---|---|---|
| `super_admin` | Super Administrateur | **1** (Aupairworld Mada) | tout l'établissement, nomination des professeurs, bulletins de classe |
| `admin` | Administrateur / **Professeur** | **1** (`admin.demo`, matière 1) | ses propres cours, ses élèves, ses exercices, ses résultats |
| `user` | Élève | **13** (dont 5 comptes de test `sess.*`) | son apprentissage, ses résultats, son bulletin |

Le **« Professeur » n'est pas un quatrième rôle** : c'est un administrateur dont
la matière est nommée par le fondateur (`users.professor_subject_id`,
`docs/V3.1-ROLE-PROFESSEUR.md`). Le cloisonnement par matière est appliqué
(38 occurrences de portée matière dans `admin.py`, `can_manage_module`,
`can_manage_exercise`, `owned_module_ids`).

**Comptes à nettoyer (5)** : `sess.absql`, `sess.bbsql`, `sess.cbsql`,
`sess.zzzz`, `sess.yyyy` — résidus de tests, sans contenu. **Je ne les
supprimerai pas sans votre accord explicite.**

---

## 6. Authentification

| Contrôle | État mesuré |
|---|---|
| Hachage | **Argon2id** (19 Mio, t=2, p=2 — recommandation OWASP #2), repli scrypt ; rehachage à la connexion |
| Sessions | **côté serveur** (table `auth_sessions`), cookie `tic_session` + jeton `tic_auth` haché, révocation individuelle possible |
| Cookies | `HttpOnly`, `SameSite=Lax`, `Secure` en production, 8 h (30 j si « se souvenir ») |
| Anti-force brute | 8 échecs → verrouillage 15 min par compte **et** 40 échecs / 10 min par IP (une classe derrière une IP reste utilisable) |
| CSRF | **global** : toute requête non-GET est validée dans `before_request` (JSON → 400) |
| Mot de passe | politique de robustesse, changement forcé (`must_change_password`), réinitialisation par jeton à durée de vie limitée |
| Sessions suspectes | détection de changement d'appareil, page de surveillance, révocation en masse |
| Journal | `audit_logs` : 29 120 entrées (action, cible, IP, acteur) |

---

## 7. Permissions et restrictions d'accès

**Un contrôle par route, mesuré sur les 218 routes** :

| Blueprint | Routes protégées | Exceptions (toutes légitimes) |
|---|---|---|
| admin | **78 / 78** | — |
| actualites | **34 / 34** | — |
| social | **19 / 19** | — |
| learning | 13 / 15 | icônes de matière/module (images publiques) |
| evenements | 14 / 16 | `asset`, `api_etat` (thème visuel public) |
| images | 9 / 10 | `image_publique` (bannière) |
| notifications | **9 / 9** | — |
| exam | **7 / 7** | — |
| user | **12 / 12** | — |
| auth | 1 / 6 | connexion, déconnexion, mot de passe oublié, réinitialisation |
| public | 0 / 9 | accueil, à-propos, santé, manifest, service worker |

**Sondes réelles, connecté en élève** : `/admin/`, `/admin/utilisateurs`,
`/admin/utilisateurs/4`, `/admin/bulletins`, `/admin/sessions`,
`/admin/parametres` → **403** ; `/admin/resultats` → 404 ;
`/static/../instance/ticmaster.db` et `/fichiers/../../etc/passwd` → **404**.

**Contrôle objet** : `learning.result_detail` applique
`if attempt.user_id != g.user.id and not g.user.is_admin: abort(403)`.
`/mon-bulletin` et `/ma-progression` **ignorent** `?user_id=` (paramètre sans
effet, vérifié : même page rendue) — donc **aucune fuite**, et aucune requête
inter-élève possible par l'URL.

---

## 8. Menu latéral et navigation mobile

### 8.1 Contenu réel

| Interface | Entrées | Sections | Onglets bas |
|---|---:|---:|---:|
| Élève | **30** | 5 | 7 (Accueil, Cours, Exercices, Bulletin, Battle, Messages, Profil) |
| Administrateur | 30 | 4 | 3 |
| Super administrateur | **43** | 5 | 3 |

Sections actuelles (élève) : Mon espace · Compétition · Suivi · Communauté · Mon compte.

### 8.2 Ce qui fonctionne déjà (vérifié)

Sections **pliables** (`data-nav-toggle`, `aria-expanded`, mémorisation),
**page active** surlignée, compteur de notifications non lues dans l'entrée
« Notifications », **profil fixé en bas** (`sidebar-footer`), fermeture au clic
sur l'arrière-plan (`#sidebar-overlay`), fermeture après sélection d'une page
sur mobile, fermeture par `Échap`, fermeture au retour en desktop,
**aucun débordement horizontal** (0 px à 320 et 390 px).

### 8.3 Écarts avec le prompt 04 (à corriger)

| Demande | État | Détail |
|---|---|---|
| 6 catégories (Mon espace, Apprentissage, Compétition, Mon suivi, Communauté, Mon compte) | **5 sur 6** | pas de section « Apprentissage » distincte ; « Mon espace » ne contient que Accueil + Mes cours |
| Emploi du temps, Mes devoirs, Bibliothèque, Assistant TIC | **absents** | fonctionnalités inexistantes (prompts 05, 06, 08, 11) |
| Mes récompenses, Mes objectifs | **absents** | gamification et objectifs inexistants |
| **Bouton de fermeture visible sur mobile** | **absent** | aucun `[data-sidebar-close]` dans le tiroir (seulement l'overlay) |
| **Navigation clavier** | **partielle** | `Échap` OK, focus au 1er lien OK, **mais pas de piège de focus** : la tabulation sort du tiroir vers la page masquée ; le focus n'est pas rendu au bouton d'ouverture à la fermeture |
| Défilement indépendant | à confirmer visuellement | la barre est en `overflow-y: auto` mais sans indicateur |
| Aucun doublon | **OK** | une seule entrée par destination |

---

## 9. Tableau de bord élève : ce qui existe réellement

Route : **`/espace`** (et `/`). 228 lignes de gabarit, données 100 % issues de la base.

| Élément demandé (prompt 03) | État | Source réelle |
|---|---|---|
| Message de bienvenue personnalisé | **présent** | `Bonjour, {{ full_name }}` |
| Nom + avatar | **présent** | `User.full_name`, `avatar` |
| Classe + niveau | **présent** | `study_level`, `class_group` |
| Nombre de cours disponibles | **présent** | modules publiés du niveau (4 TIC, 1 Histoire-Géo…) |
| Modules terminés | **présent** | `module_progress` |
| Exercices réalisés | **présent** | `Attempt` soumis |
| Moyenne générale | **présent** | moyenne des `Attempt.score` |
| Pourcentage de progression | **présent** | anneau + barre |
| Prochain examen | **présent** | prochain `Exercise(kind=exam)` du niveau |
| Devoirs en attente | **absent** | aucune notion de devoir |
| Activités récentes | **partiel** | 6 dernières tentatives seulement |
| Notifications importantes | **partiel** | 3 dernières annonces (table vide aujourd'hui) |
| Classement de l'élève | **absent** | la page Classement existe, le rang n'est pas sur l'accueil |
| Objectifs hebdomadaires | **absent** | — |
| **Graphiques interactifs** | **absent** | aucune bibliothèque (CSP `'self'`) ; rien de dessiné |

**Perf mesurée de cette page : 80 requêtes SQL**, dont 27 sélections de
`lesson_progress` et 20 de `lessons` (boucle par module × par matière).

---

## 10. Fonctionnalités : opérationnelles, incomplètes, défectueuses, absentes

### 10.1 Opérationnelles (vérifiées par test ou par sonde)

Authentification et 3 interfaces · création/gestion des comptes, niveaux, classes ·
matières et catégories (7 matières, 27 catégories) · cours, modules, leçons et
progression · exercices (QCM, correction, tentatives) · examens trimestriels avec
anti-triche (heartbeat, violations, élimination) · résultats détaillés · bulletins
(élève + classe) · ma progression · mon historique · classement · **Battle**
(salles, lobby, questions chronométrées, score calculé **côté serveur**) ·
messagerie (salons, réactions, pièces jointes, accusés) · **Actualités**
(publications, médias, stories, 7 réactions, commentaires imbriqués, réponses
repliables, signalements, modération, salons) · notifications (9 types,
filtres, lu/non lu, tout lire, supprimer, ping) · profil et avatar · paramètres
(thème clair/sombre, préférences) · recherche globale Ctrl+K · bannière d'accueil
gérée depuis l'admin · événements visuels (7 univers) · mode maintenance ·
journal d'audit · surveillance des sessions · PWA.

### 10.2 Incomplètes

| Fonction | Ce qui manque |
|---|---|
| Bibliothèque (`/ressources`) | liste des fichiers des modules seulement ; **0 document** ; pas de recherche, ni filtres niveau/classe/année/type, ni aperçu, ni favoris, ni historique |
| Bulletins | consultation seule ; **aucun export PDF** (aucune bibliothèque de rendu PDF installée) |
| Messagerie | pas de recherche de conversation, pas de pagination visible au-delà du lot initial |
| Notifications | pas de **préférences** par catégorie ; pas de centre d'activité filtrable par date |
| Battle | pas d'XP, ni niveau, ni badge, ni récompense, ni historique de matchs, ni file d'attente publique |
| Profil | avatar et mot de passe OK ; **pas d'historique de sessions côté élève**, pas d'alerte de connexion suspecte visible par l'utilisateur |
| Annonces | fonction complète mais **table vide** : aucun message officiel aujourd'hui |

### 10.3 Défectueuses (mesurées)

| # | Défaut | Mesure | Gravité |
|---|---|---|---|
| D1 | **Contraste insuffisant** | **13 textes sur 40** sous 4,5:1 sur `/espace` et `/cours` | P1 (accessibilité) |
| D2 | **Cibles tactiles trop petites** | `.notif-del` 30×30, `.bubble-forward` 26×26, `chat-room` 35 px, `cmdk-trigger` 37×34, liens `.brand-*` 13–19 px | P1 (Android) |
| D3 | **Pas de piège de focus dans le tiroir** | tabulation possible vers le contenu masqué ; focus non rendu à la fermeture | P1 (clavier) |
| D4 | **Requêtes N+1** | `/espace` **80** requêtes, `/ma-progression` 63, `/actualites` 58, `/exercices` 53 | P1 (perf) |
| D5 | **Journaux sans purge** | 29 120 `audit_logs`, 1 914 `auth_sessions` en local | P2 (exploitation) |
| D6 | **Styles en ligne** | **347** attributs `style="` dans les gabarits + 24 en JS | P2 (maintenabilité) |
| D7 | **`!important`** | 33 dans `app.css`, 3 dans `actualites.css` | P3 |
| D8 | **Route orpheline et doublon** | `GET /api/posts` → `partials/feed.html` non inclus ; `legacy_login` | P3 |

### 10.4 Absentes (à construire)

1. **Mes devoirs** (prompt 06) — aucune table, aucune route, aucun écran.
2. **Emploi du temps / calendrier** (prompt 05) — rien, pas même une table.
3. **Bibliothèque numérique complète** (prompt 08) — coquille vide.
4. **Assistant intelligent TIC** (prompt 11) — aucun service IA, aucune clé, aucun code.
5. **Gamification** (prompt 10) — XP, niveaux, badges, récompenses, historique : absents.
6. **Objectifs hebdomadaires** (prompt 03) — absents.
7. **Graphiques** (prompts 03, 07) — aucun moteur de rendu.
8. **Export PDF des bulletins** (prompt 07) — absent.
9. **Favoris et historique de consultation** (prompt 08) — absents.
10. **Préférences de notifications** (prompt 12) — absentes.

---

## 11. Erreurs JavaScript, CSS et backend

**JavaScript : aucune erreur.** 18 pages élèves parcourues en Chromium (390 px) :
`console.error` = 0, `pageerror` = 0, aucune réponse ≥ 400 hors de mes propres
URL inventées. Les 9 fichiers passent `node --check`.

**CSS : aucun débordement horizontal.** 0 px sur 15 pages à 320 px et à 390 px ;
`scrollWidth = clientWidth` partout. Les seuls éléments « hors écran » sont le
tiroir fermé (attendu, `left: -261px`).

**Backend : discipline de code** — 0 `except:` nu, 0 `TODO/FIXME`, 1 seul
`print()` dans `app/`, aucune requête SQL concaténée (les seuls `text()` sont des
`ALTER TABLE` construits depuis une liste blanche de colonnes).

---

## 12. Performances

| Mesure | Valeur |
|---|---|
| Temps serveur local (page élève) | **16–61 ms** |
| Production `/sante` | Render **262 ms**, PythonAnywhere **760 ms** |
| Production accueil public | Render **706 ms**, PythonAnywhere **959 ms** |
| Poids par page | 378–414 Ko (actualités 614 Ko) |
| Compression | **brotli actif** (225 Ko de CSS → 45 Ko) |
| Cache statique | `immutable` sur `?v=BUILD`, `no-cache` sinon |
| Requêtes SQL | 20 à **80** par page (le point noir) |
| Plan Render | free : 512 Mo, mise en veille après inactivité |

---

## 13. Sécurité (prompt 14) — audit

### 13.1 Conforme

Authentification Argon2id · sessions serveur révocables · cookies durcis ·
CSRF global · CSP stricte à nonce · **0 `|safe`** dans les gabarits (aucune
surface XSS volontaire) · échappement Jinja systématique · `clean_text()` côté
serveur qui retire le balisage · aucune injection SQL possible (ORM partout) ·
validation des entrées (`MAX_CONTENT_LENGTH`, extensions autorisées, vérification
du type réel des images) · fichiers servis uniquement par route authentifiée
(`/fichiers/<nom>`, pas de `send_from_directory` public) · limitation de débit sur
21 points sensibles · verrouillage de compte et d'IP · moindre privilège
(78/78 routes admin protégées) · journal d'audit des actions sensibles.

### 13.2 À corriger

| # | Point | Détail | Gravité |
|---|---|---|---|
| S1 | **Mot de passe du fondateur dans l'historique Git public** | absent de l'arbre (`afd4d41`) mais lisible dans les commits `6b60481` et `822216f` | **P0** |
| S2 | **Base Render expire le 27/11/2026** | sauvegarde + restauration non exécutées | **P0** |
| S3 | Purge des journaux | `audit_logs` / `auth_sessions` croissent sans limite | P2 |
| S4 | Historique de sessions côté élève | existe seulement côté administration | P2 |
| S5 | Alertes de connexion suspecte | détection présente, notification utilisateur partielle | P2 |
| S6 | Secrets d'outils | `tools/_secrets.py` lit `.env` (non versionné) — correct, à documenter comme tel | P3 |

`SUPER_ADMIN_PASSWORD` est bien en `sync: false` dans `render.yaml` : rien de
sensible n'est versionné à cet endroit. `.env.example` ne contient que des
valeurs d'exemple.

---

## 14. Plan de correction priorisé

### P0 — À faire avant toute refonte (≈ 1 lot)

| Action | Prompt | Effort |
|---|---|---|
| Sauvegarder PostgreSQL puis **migrer vers une base qui n'expire pas** (ou prolonger) | 14/15 | 1 h + fenêtre |
| **Faire tourner** le mot de passe super administrateur (historique Git public) | 14 | 15 min |
| Purge automatique des journaux et sessions de plus de 90 jours | 14 | 30 min |

### P1 — Finition et robustesse (1 lot court, sans refonte)

| Action | Prompt | Effort |
|---|---|---|
| Contraste : remonter les 13 textes fautifs au-delà de 4,5:1 | 02 | 2 h |
| Cibles tactiles ≥ 44 px (`.notif-del`, `.bubble-forward`, `chat-room`, `cmdk`, liens d'en-tête) | 02/04 | 2 h |
| Piège de focus + retour du focus + `aria-hidden` quand le tiroir est fermé + bouton de fermeture | 04 | 3 h |
| Supprimer le N+1 de l'accueil élève (80 → ~15 requêtes) et de la progression | 03 | 3 h |

### P2 — Refonte UI/UX de l'espace élève (prompt 02) puis tableau de bord (03)

| Action | Détail |
|---|---|
| Système de design « futuriste premium » | jetons CSS déjà en place (`#060b18`, cyan `#22d3ee`, bleu `#2563eb`, violet `#8b5cf6`) : il faut les **étendre** (échelles typo, élévations, verre, halos dosés *avec* contrôle du contraste) et les appliquer aux 15 pages élèves |
| Graphiques maison | SVG + JS vanilla (barres, courbe, anneau) — aucune dépendance, compatible CSP |
| Tableau de bord | rang, objectifs hebdomadaires, activité récente, devoirs (après prompt 06), états vides et de chargement |
| ⚠️ Note importante | **LEGEND MODE (or) est actif** sur la production (`visual_event_theme = legend`) : c'est vous qui l'avez activé, ce n'est pas un défaut. La refonte se fera sur le thème de **base** (bleu nuit/cyan/violet) ; l'univers visuel restera prioritaire quand il est activé |

### P3 — Fonctionnalités manquantes, dans cet ordre de valeur

| Ordre | Module | Pourquoi d'abord |
|---|---|---|
| 1 | **Devoirs** (06) | le plus attendu pédagogiquement ; 3 tables + 2 écrans |
| 2 | **Emploi du temps** (05) | dépend des mêmes notions de date que les devoirs |
| 3 | **Bulletins PDF** (07) | export + règles de calcul déjà en place |
| 4 | **Notifications** (12) | préférences + centre d'activité (l'existant est à 70 %) |
| 5 | **Profil/sécurité** (13) | sessions élève, alertes, préférences |
| 6 | **Bibliothèque** (08) | nécessite une stratégie de stockage de fichiers |
| 7 | **Gamification** (10) | XP/badges/historique Battle |
| 8 | **Assistant IA** (11) | **bloqué** : aucune API connectée, aucune clé, aucun budget |

### P4 — Dette et industrialisation

Retrait des doublons (`/api/posts`, `legacy_login`) **avec votre accord** ·
extraction des styles en ligne (347) · découpage de `admin.py` (2 995 lignes) ·
CI GitHub (pytest + `verify.py` sur chaque commit) · nettoyage des comptes
`sess.*` **avec votre accord**.

---

## 15. Ce qu'il me faut de vous

1. **Base Render** : je sauvegarde et migre maintenant, ou vous la prolongez ?
2. **Mot de passe super admin** : je prépare la rotation (vous choisissez le
   nouveau mot de passe, je ne le connais pas) ?
3. **Assistant IA** : quelle API (OpenAI, Anthropic, Gemini, ou modèle local) et
   quel plafond mensuel ? Sans clé, je n'écrirai pas une ligne qui prétend
   fonctionner.
4. **Ordre** : je propose **P0 + P1 en un lot** (2 h de travail), puis
   **prompt 02 + 03** en un second lot. Confirmez-vous cette séquence ?

---

## 16. Garanties de ce rapport

* Aucun fichier, table, compte ou fonctionnalité supprimé ou modifié — **arbre Git propre**.
* Toutes les mesures proviennent du code, de la base locale, des deux sites en
  production ou de Chromium ; les estimations sont signalées comme telles.
* Limites de l'audit : **Safari/iOS réel non testé** (seul Chromium est installé
  dans cet environnement), pas de test de charge concurrente, pas de test de
  restauration PostgreSQL réellement exécuté.
