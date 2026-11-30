# Architecture — TIC MASTER

## 1. Vue d'ensemble

Application **monolithe modulaire Flask** (pattern application factory + blueprints), volontairement
simple à déployer et à maintenir par un développeur débutant, sans sacrifier la sécurité.

```
┌──────────────────────────────────────────────────────────────────┐
│                         Navigateur (mobile / desktop)            │
│  HTML sémantique · CSS design system · JS vanilla (aucune dep.)  │
└───────────────┬──────────────────────────────────────────────────┘
                │ HTTPS · cookie de session HttpOnly + Secure
┌───────────────▼──────────────────────────────────────────────────┐
│                            Flask                                 │
│  before_request : chargement utilisateur · CSRF · garde examen   │
│  after_request  : CSP · X-Frame-Options · HSTS · Cache-Control   │
│                                                                  │
│  Blueprints                                                     │
│   auth · public · user · learning · exam · social · admin        │
│                                                                  │
│  Couche sécurité (app/security)                                 │
│   hashing Argon2id · sessions serveur · rate limiting · audit    │
└───────────────┬──────────────────────────────┬───────────────────┘
                │ SQLAlchemy ORM               │ fichiers
        ┌───────▼────────┐             ┌───────▼──────────────┐
        │ SQLite /       │             │ instance/uploads      │
        │ PostgreSQL     │             │ (noms aléatoires,     │
        │ 20 tables      │             │ accès authentifié)    │
        └────────────────┘             └───────────────────────┘
```

## 2. Choix technologiques

| Choix | Justification |
|---|---|
| **Flask 3** | Courbe d'apprentissage douce, écosystème mature, déploiement économique |
| **SQLAlchemy 2 + Flask-SQLAlchemy** | ORM ⇒ requêtes paramétrées par défaut (anti-injection SQL), migration SQLite → PostgreSQL sans changement de code |
| **SQLite (dev) / PostgreSQL (prod)** | Prototype immédiat, production robuste et sauvegardable |
| **Jinja2** | Échappement automatique HTML (anti-XSS), héritage de templates |
| **JS vanilla** | Zéro dépendance CDN : chargement rapide, aucune surface d'attaque tierce, compatible CSP stricte |
| **Gunicorn** | Serveur WSGI de production, compatible Render / PythonAnywhere |
| **Argon2id** | Recommandation OWASP pour le stockage des mots de passe (repli scrypt si indisponible) |

## 3. Organisation du code

```
requête HTTP
   │
   ├─ before_request  (app/__init__.py)
   │    1. génération du nonce CSP
   │    2. chargement de l'utilisateur depuis le cookie serveur
   │    3. validation CSRF (toute méthode mutante)
   │    4. redirection si changement de mot de passe obligatoire
   │
   ├─ before_app_request (blueprints/exam.py) : garde anti-fraude
   │    — uniquement si un examen est « in_progress »
   │
   ├─ vue du blueprint
   │    ├─ décorateurs : @login_required, @admin_required, @super_admin_required
   │    ├─ validation des entrées (serveur)
   │    ├─ opérations ORM
   │    └─ log_audit() pour les actions sensibles
   │
   └─ after_request : en-têtes de sécurité + nonce
```

### Répartition des blueprints

| Blueprint | Préfixe | Contenu |
|---|---|---|
| `auth` | `/auth` | connexion, déconnexion, mot de passe oublié/reset, changement |
| `public` | `/` | **accueil avec connexion intégrée**, `/decouvrir`, **à propos (Aupairworld MADA)**, `/sante`, manifest, service worker |
| `user` | `/espace`… | tableau de bord apprenant, profil, historique, présence |
| `learning` | `/cours` `/exercices` | catalogue, leçons, progression, exercices, résultats, ressources |
| `exam` | `/examens` | examens trimestriels, heartbeat, violations, correction |
| `social` | `/messages` `/battle` | messagerie, battles solo/groupe |
| `admin` | `/admin` | utilisateurs, rôles, contenus, annonces, supervision, audit, paramètres |

## 4. Flux d'authentification

```
POST /            (formulaire de l'accueil)   ou   POST /auth/connexion
  └─ même fonction serveur `attempt_login()` (app/blueprints/auth.py)
  1. limitation par IP (compteur mémoire)  ──► 429 si dépassement
  2. recherche par identifiant OU e-mail
  3. si compte inconnu : vérification d'un hash factice (temps constant)
  4. si compte verrouillé : message temporisé
  5. vérification Argon2id ; échec ⇒ failed_attempts++
       ≥ 5 échecs ⇒ locked_until = now + 15 min
  6. succès ⇒ création d'une ligne auth_sessions :
       - jeton aléatoire 256 bits envoyé au client (cookie HttpOnly)
       - SHA-256 du jeton stocké en base (jamais le jeton en clair)
       - expires_at = now + AUTH_SESSION_HOURS (8 h)
         ou + AUTH_REMEMBER_HOURS (30 j) si « Se souvenir de moi » est coché
  7. régénération du jeton CSRF (anti-fixation de session)
  8. redirection : /admin (admin) ou /espace (utilisateur)
```

Chaque requête suivante : `load_current_user()` valide le cookie, la session (non révoquée, non
expirée) et le statut du compte, puis met à jour `last_seen_at` (présence).

**Révocation** : `revoke_all_sessions()` invalide toutes les sessions d'un utilisateur (suspension,
réinitialisation de mot de passe, changement de mot de passe, action admin).

## 5. Modèle de permissions

| Action | Super Admin | Admin | Utilisateur |
|---|:--:|:--:|:--:|
| Créer / masquer une **matière** (TIC, Histoire-Géo., EPS, Anglais, Philo.) | ✅ | ❌ | ❌ |
| Créer / modifier des cours, modules, leçons | ✅ | ✅ | ❌ |
| Créer des exercices et examens | ✅ | ✅ | ❌ |
| Créer des comptes élèves | ✅ | ✅ | ❌ |
| Créer / modifier des comptes ADMIN (`/admin/administrateurs`) | ✅ | ❌ | ❌ |
| Attribuer le rôle SUPER ADMIN | ❌ jamais | ❌ | ❌ |
| Modifier / suspendre / supprimer le compte du fondateur | ❌ | ❌ | ❌ |
| Voir tous les messages (`/admin/messages-utilisateurs`) | ✅ | ❌ | ❌ |
| Réaffecter un examen éliminé | ✅ | ❌ | ❌ |
| Journal d'audit / sessions / sauvegardes / paramètres généraux | ✅ | ❌ | ❌ |
| Progression et résultats **de la classe** | ✅ | ✅ | ❌ |
| Consultations **personnelles** : `/ma-progression`, `/classement` | ❌ | ❌ | ✅ |
| Battle : participer | ❌ | ❌ | ✅ |
| Battle : accepter une demande, modifier les questions | ✅ | ✅ | ❌ |
| Cours, exercices, examens : lecture / passation | ❌ (il gère) | ❌ (il gère) | ✅ |

Application : décorateurs côté serveur **et** vérifications d'appartenance sur les ressources
(`_own_attempt`, `can_access_room`, `can_manage_user`). L'interface masque les entrées non
autorisées, mais **le serveur refuse toujours l'action** même si l'URL est saisie directement.

**V2.3 — trois interfaces, trois menus.** `app/templates/base.html` contient trois blocs
`{% if current_user.is_super_admin %} / {% elif current_user.is_admin %} / {% else %}` qui ne
partagent aucune entrée (barre latérale **et** onglets Android). Les nouvelles pages suivent la
même règle : `/classement`, `/ma-progression`, `/parametres` sont réservées aux élèves (le
personnel est redirigé vers ses vues de classe) ; `/admin/administrateurs` est réservé au
fondateur (`@super_admin_required`), `/admin/cours` et `/admin/progression` aux deux niveaux de
gestion (`@admin_required`). Le rôle SUPER ADMIN n'est jamais attribuable depuis l'interface :
`POST /admin/administrateurs/<id>/promouvoir` n'accepte que `admin` ou `user` (400 sinon) et
renvoie 403 sur un compte `super_admin`. Détail complet : [`V2.3-INTERFACES.md`](V2.3-INTERFACES.md).

## 6. Anti-fraude des examens

Trois couches complémentaires :

1. **Client** (`static/js/exam.js`) : `visibilitychange`, `pagehide` (`sendBeacon`), sortie du
   plein écran, clic sur un lien, `popstate`, `beforeunload`, battement de cœur toutes les 15 s.
2. **Serveur — API** : `POST /api/exam/<id>/violation` et `POST /api/exam/<id>/heartbeat`
   incrémentent `attempt.tab_violations` ; au-delà de `exercise.max_tab_violations` ⇒
   `status = eliminated`.
3. **Serveur — navigation** : `before_app_request` détecte toute navigation HTML hors de
   `/examens` pendant une tentative active ⇒ violation. Les fichiers techniques (statiques,
   favicon, manifest, service worker, `/sante`) et les API sont explicitement exemptés pour éviter
   les faux positifs.

Une élimination ne concerne **que** la tentative de l'étudiant concerné. Seul le **super
administrateur** peut réaffecter : `status → in_progress`, compteurs remis à zéro, chronomètre
relancé, réponses supprimées, action journalisée.

## 6 bis. Matières et cours (V2.4)

`Subject` (matières) → `Module` (cours) → `Lesson` → `Exercise`. Les cinq matières
(TIC, Histoire-Géographie, EPS, Anglais, Philosophie) sont installées une seule fois par
`app/subjects_seed.py` ; les cours antérieurs sont rattachés à **TIC**. Seul le SUPER ADMIN crée
une matière (`/admin/cours/ajouter`, `@super_admin_required`) ; le personnel crée, modifie et
publie les cours à l'intérieur de ces matières. Une matière `is_active = False` disparaît de
l'espace élève **sans suppression** de données. Détail : [`V2.4-MATIERES.md`](V2.4-MATIERES.md).

## 6 ter. Toutes les matières (V2.5)

Le filtrage par matière est **une seule règle appliquée partout** : `Module.subject_id`.

| Écran | Route | Filtre |
|---|---|---|
| Cours | `/cours?matiere=<slug>` | `Module.subject_id == subject.id` |
| Exercices | `/exercices?matiere=<slug>` | jointure `Exercise → Module`, exercices publiés `kind=exercise` |
| Examens | `/examens?matiere=<slug>` | même jointure, `kind=exam` |
| Battle | `POST /api/battle/create {"subject": "<slug>"}` | `_question_pool(subject_id=…)` : questions des exercices de la matière |
| Progression | `/ma-progression` | regroupement des modules par `subject_id` |
| Résultats | `/resultats` | regroupement des tentatives remises par matière du module |

Trois garde-fous :

1. un slug inconnu **ou masqué** (`is_active = False`) renvoie « Matière inconnue » (HTTP 400) à la
   création de battle ; les onglets, eux, retombent sur « Toutes » ;
2. une matière sans au moins `BATTLE_QUESTIONS = 5` questions est **refusée côté serveur**
   (« Pas encore assez de questions en <matière> (n sur 5) »), jamais seulement grisée ;
3. `battle_rooms.subject_id` mémorise la matière choisie (colonne nullable, ajoutée par
   `ensure_schema()`), pour l'affichage et l'audit.

Le programme des matières non-TIC vit dans `app/seed_subjects_content.py` et s'installe via
`python seed.py seed-subjects` (appelé par `bootstrap`) : il ne remplit que les matières encore
vides, ne modifie rien d'existant. Détail : [`V2.5-MULTIMATIERES.md`](V2.5-MULTIMATIERES.md).

## 6 quater. Icônes des matières et des cours (V2.6)

Un seul point d'affichage pour tous les gabarits : la fonction globale **`icone(entity, size)`**
(`app/icons.py`, enregistrée comme `template_global`). Elle choisit selon la valeur stockée :

```
Subject.icon = "cpu"      → <svg><use href="#i-cpu">          (jeu SVG de la plateforme)
Subject.icon = "🧪"       → <span class="ic-emoji">🧪</span>   (texte échappé)
Subject.icon = "upload"   → <img src="/icone/matiere/<id>>    (image en base)
```

- **Enregistrement** : `read_icon_upload()` vérifie l'extension, la **signature binaire** et la
  taille (512 Ko) avant d'écrire l'image dans `icon_data` (`BYTEA` sur PostgreSQL).
- **Service** : `GET /icone/matiere/<id>` et `GET /icone/cours/<id>` renvoient les octets avec
  `Cache-Control: public, max-age=300` ; 404 si la matière n'a pas d'image.
- **Pourquoi la base** : le disque de Render est éphémère — même choix que les photos de profil.
- **Saisie** : un emoji ne peut contenir ni lettre, ni chiffre, ni `< > & " '` ; sinon l'icône par
  défaut est utilisée. Aucune balise ne peut donc entrer par ce champ.

## 6 quinquies. Identifier une personne à la connexion (V2.7)

Un seul point d'entrée : `_find_user()` dans `app/blueprints/auth.py`, utilisé par la page de
connexion, le formulaire de l'accueil et « Mot de passe oublié ».

```
1. écriture exacte, en minuscules :  username  ·  email  ·  pseudo  ·  full_name
2. écriture libre d'un nom :         normalize_identifier()  +  identifier_words()
                                     (accents, espaces, ponctuation, ordre des mots)
3. résultat : un compte, ou aucun si l'écriture désigne 2 personnes ou plus
```

- Le mot de passe est vérifié **après** l'identification (Argon2id), et seul un mot de passe
  correct ouvre la session — la tolérance d'écriture ne contourne jamais cette étape.
- `identifier_words()` (`app/security/core.py`) renvoie un ensemble de mots normalisés :
  `Rakoto Miora` et `Miora Rakoto` donnent le même ensemble, mais `Miora` seul ne donne pas
  le même ensemble — un nom tronqué est donc refusé.
- Aucune requête `LIKE`, aucun `%` : la comparaison est exacte après normalisation, ce qui
  évite qu'un fragment de nom ouvre un compte.

## 6 sexies. Catégories propres à chaque matière (V2.8)

`Category.subject_id` rattache chaque catégorie à une matière ; `app/categories_seed.py` installe
la liste par défaut (27 catégories) **une seule fois** et ne supprime rien.

```
ensure_categories()
  ├─ pour chaque matière présente en base et chaque (nom, emoji, description) du programme :
  │     existe déjà ? → on lui donne sa matière et un emoji
  │     sinon          → création avec slug = « <matiere>-<nom> »
  └─ les cours sans catégorie reçoivent la catégorie par défaut de leur matière
```

- Le catalogue (`/cours`) ne charge que les catégories de la matière demandée : aucune fuite
  d'une matière vers une autre.
- `POST /admin/categories/nouvelle` est ouvert aux rôles ADMIN **et** SUPER ADMIN
  (`@admin_required`) ; `POST /admin/categories/<id>/supprimer` est réservé au fondateur et
  détache les cours au lieu de les supprimer.
- Comparaison des noms sans accent ni majuscule (`cle_categorie()`), car `lower()` de SQLite
  n'abaisse pas les majuscules accentuées (« Éthique » ≠ « éthique » en SQL).

## 7. Contenus pédagogiques

- `Module` → `Lesson` (contenu Markdown simplifié rendu **100 % échappé**) → `Resource`
  (fichier ou lien) et `Exercise` (`kind=exercise|exam`) → `Question` → `Option` (une correcte).
- La correction est **toujours** effectuée côté serveur ; les bonnes réponses ne sont jamais
  envoyées au navigateur avant validation.
- `LessonProgress` alimente la progression (leçon terminée / total publié) et les statistiques.
- `seed_content.py` contient 12 modules, 69 questions d'exercices, 3 examens trimestriels et 3 annonces.

## 8. Présence et messagerie

- `last_seen_at` mis à jour à chaque requête (throttle 20 s) ; « en ligne » = vu dans les 120 s.
- Messages stockés avec `room` : `general` ou `dm:<min>:<max>` ; l'accès à une conversation privée
  est validé par appartenance. Le super administrateur voit toutes les conversations dans
  `/admin/messages-utilisateurs`.
- Le client interroge `/api/messages` toutes les 4 s (polling simple, sans WebSocket).

## 9. Battle

- `BattleRoom` (mode solo/groupe, code à 6 caractères, questions tirées au hasard),
  `BattleMember` (score, index de question répondu).
- Avancement des questions **autoritaire côté serveur** : à chaque `/api/battle/state`, si le délai
  est écoulé, l'index est incrémenté. Impossible de accélérer ou de tricher côté client.
- Le nom d'un battle solo est forcément le nom de l'utilisateur ; seul un groupe peut être renommé.
- **V2.5** : la matière est choisie par l'élève ; les questions sont tirées **uniquement** dans son
  programme (`_question_pool(subject_id=…)`) et la matière est enregistrée dans la salle.

## 10. Performance

- Aucune ressource externe (CSS/JS/polices) ⇒ pas de blocage réseau tiers.
- En-têtes `Cache-Control: no-store` sur le HTML, cache long sur les statiques (via proxy).
- Index SQL sur les colonnes filtrées (`username`, `role`, `status`, `created_at`, `room`…).
- Requêtes agrégées pour les statistiques du tableau de bord.
- Rendu serveur : première peinture rapide, pas de framework JS à télécharger.

## 11. Évolutions possibles

- Redis + `flask-limiter` pour un rate limiting multi-instances.
- WebSocket (Socket.IO) pour la messagerie et les battles en temps réel.
- Stockage objet (S3 / Cloudflare R2) pour les fichiers.
- 2FA TOTP pour les administrateurs.
- Migration Alembic pour les évolutions de schéma.
