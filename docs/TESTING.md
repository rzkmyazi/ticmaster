# Guide de test — TIC MASTER

Deux niveaux : **tests automatisés** (`pytest`) et **recette fonctionnelle et sécurité** à dérouler
manuellement avant mise en production.

---

## 1. Tests automatisés

```bash
pip install -r requirements-dev.txt
pytest -q
```

Base SQLite en mémoire, aucune donnée réelle touchée. Couverture actuelle : **617 tests**
(23 fichiers : socle `test_app.py`, rôles, messagerie, matières, niveaux, puis un fichier par vague
jusqu'à `test_v36b3_commentaires.py`).

| Domaine | Test |
|---|---|
| Démarrage | l'application expose plus de 80 routes, tous les blueprints sont chargés |
| Inscription publique | `/inscription`, `/register`, `/auth/inscription`… renvoient **404** ; la page d'accueil ne contient ni « S'inscrire » ni « Créer un compte » |
| Santé | `/sante` renvoie `{"status": "ok"}` |
| Connexion | succès → redirection `/espace` ; échec → message **générique** ; compte inconnu → message identique ; compte suspendu → refus |
| CSRF | `POST` sans jeton → **400** |
| Déconnexion | la session est révoquée (`/espace` → 302) |
| Permissions | utilisateur → `/admin/` = **403** ; admin → journal, messages, sessions, sauvegardes = **403** ; admin → édition d'un super admin = **403** |
| Mots de passe | empreinte Argon2id, jamais en clair ; politique de robustesse appliquée |
| Force brute | limiteur : blocage au-delà du seuil |
| XSS | `<script>` échappé par le rendu de contenu ; Markdown contrôlé |
| Anti-fraude | violation ⇒ tentative `eliminated`, **aucun autre étudiant affecté** |
| Isolation | un utilisateur ne voit aucune tentative d'un autre |
| Trois interfaces (V2.3) | le menu SUPER ADMIN contient « Gestion des administrateurs », « Journal d'audit », « Paramètres généraux » ; le menu ADMIN contient « Mes élèves », « Progression pédagogique », « Mes cours » **et aucun** des trois précédents ; le menu ÉLÈVE contient « Battle », « Classement », « Ma progression », « Paramètres » et rien de gestion |
| Nouvelles pages (V2.3) | `/classement`, `/ma-progression`, `/parametres` = **200** pour un élève et **redirection** pour un professeur ; `/admin/administrateurs` = **200** pour le fondateur, **403** pour un professeur ; `/admin/cours`, `/admin/progression` = **200** pour les deux |
| Matières (V2.4) | cinq matières installées (TIC, Histoire-Géo., EPS, Anglais, Philosophie) ; installation idempotente ; cours ancien rattaché à TIC ; accueil élève « Choisissez vos cours » ; filtre `?matiere=` ; matière masquée invisible pour l'élève ; « Ajout des cours » 200 pour le fondateur, **403** pour professeur et élève ; création matière + cours de bout en bout ; masquage sans suppression |
| Promotion (V2.3) | élève → professeur, puis retour à élève ; promotion vers `super_admin` = **400** ; action sur le compte du fondateur = **403** |

Ajouter `-v` pour le détail, `--maxfail=1` pour s'arrêter au premier échec.

---

## 2. Recette fonctionnelle

Prérequis : base initialisée (`python seed.py init`, `superadmin`, `seed`, `demo`), serveur lancé.

### 2.1 Accès et authentification

| # | Action | Attendu |
|---|---|---|
| 1 | Ouvrir `/` | Page publique, **aucun bouton « S'inscrire »**, lien bleu `Aupairworld MADA` |
| 2 | Cliquer sur `Aupairworld MADA` | Page « À propos » : super admin + administrateurs |
| 3 | `/auth/connexion` | Champ identifiant/e-mail, mot de passe avec œil, indicateur de chargement, lien « Mot de passe oublié ? » |
| 4 | Mauvais mot de passe | « Identifiant ou mot de passe incorrect. » (aucun indice) |
| 5 | 5 échecs consécutifs | Verrouillage temporaire du compte (message dédié) |
| 6 | Connexion `Aupairworld Mada` | Redirection `/admin/` |
| 7 | Connexion `apprenant` | Redirection `/espace` |
| 8 | Accès direct `/admin/` en tant qu'apprenant | **403** |
| 9 | Déconnexion | Retour à l'accueil, `/espace` inaccessible |

### 2.2 Administration des comptes (super admin)

| # | Action | Attendu |
|---|---|---|
| 10 | `/admin/utilisateurs/nouveau` | Création, mot de passe temporaire affiché **une seule fois** |
| 11 | Se connecter avec ce compte | Redirection forcée vers le changement de mot de passe |
| 12 | Changer le mot de passe | Accès à `/espace` |
| 13 | `/admin/utilisateurs` | Recherche, filtres rôle/statut, tri, pagination |
| 14 | Suspendre un compte | La connexion échoue avec le message générique |
| 15 | Réinitialiser un mot de passe | Nouveau mot de passe temporaire + sessions révoquées |
| 16 | Supprimer un compte (confirmation) | Disparition de la liste, entrée dans le journal d'audit |
| 17 | Admin simple → `/admin/journal` | **403** |
| 18 | Admin simple → création d'un admin | Refus : « Seul le super administrateur… » |

### 2.3 Contenus et apprentissage

| # | Action | Attendu |
|---|---|---|
| 19 | `/cours` | 12 modules, filtres par catégorie, recherche |
| 20 | Ouvrir un module | Leçons listées, progression 0 % |
| 21 | Terminer une leçon | Progression mise à jour, leçon suivante proposée |
| 22 | `/exercices/1` → commencer | QCM affiché ; correction **calculée côté serveur** |
| 23 | Répondre juste | Score 100 %, explications affichées |
| 24 | `/resultats` | Historique des tentatives, moyenne |
| 25 | `/mon-profil` | Informations personnelles, changement de mot de passe |
| 26 | `/annonces` | Annonces publiées par l'administration |
| 27 | `/ressources` | Téléchargements (accès authentifié) |

### 2.4 Examen trimestriel et anti-fraude

| # | Action | Attendu |
|---|---|---|
| 28 | `/examens` → commencer | Bandeau « Examen surveillé », minuteur, plein écran demandé |
| 29 | Changer d'onglet puis revenir | Message d'élimination, tentative `eliminated` |
| 30 | `/examens/resultat/<id>` | Motif d'élimination affiché, aucune note attribuée |
| 31 | `/admin/examens?status=eliminated` | Tentative visible ; bouton « Réaffecter » (super admin uniquement) |
| 32 | Réaffecter | Statut `in_progress`, violations remises à 0 |
| 33 | Vérifier un autre étudiant | Sa tentative est **intacte** |

### 2.5 Messagerie, présence, battle

| # | Action | Attendu |
|---|---|---|
| 34 | `/messages` | Salon général + conversations privées |
| 35 | Envoyer un message | Affiché immédiatement (polling), persisté |
| 36 | Accéder à un DM d'un tiers via l'API | **403** |
| 37 | `/admin/messages-utilisateurs` (super admin) | Tous les messages, icône rose à contour |
| 38 | `/utilisateurs-en-ligne` | Contour **vert** si en ligne, **rouge** sinon |
| 39 | `/battle` → créer une battle solo | Code à 6 caractères, nom = nom de l'utilisateur |
| 40 | Renommer une battle solo | Refus 400 |
| 41 | Créer une battle en groupe | Nom modifiable, participation multiple, classement |

### 2.6 Apparence

| # | Action | Attendu |
|---|---|---|
| 42 | Bouton thème | Bascule sombre ⇄ clair, mémorisée après rechargement |
| 43 | Téléphone Android / iPhone | Menu latéral, tableaux défilants, aucune barre horizontale |
| 44 | Tablette et desktop | Grilles adaptatives, sidebar fixe |
| 45 | `prefers-reduced-motion` | Animations désactivées |

---

## 3. Recette de sécurité

| # | Test | Méthode | Attendu |
|---|---|---|---|
| S1 | CSRF | `curl -X POST https://…/admin/annonces -d "title=x"` | **400** |
| S2 | XSS stocké | Annonce contenant `<script>alert(1)</script>` | Affiché en texte, jamais exécuté |
| S3 | XSS réfléchi | `/cours?q=<script>` | Échappé |
| S4 | Injection SQL | `/cours?q=' OR 1=1 --` | Aucune erreur, résultats normaux |
| S5 | Élévation de privilèges | POST sur `/admin/utilisateurs/<id>/modifier` avec `role=super_admin` en tant qu'admin | **403** |
| S6 | Modification de son rôle | Champ `role` absent du profil utilisateur | Aucun effet |
| S7 | IDOR | `/resultats/<id_d_un_autre>` | **404/403** |
| S8 | Session | Vol de cookie sans `HttpOnly` | Impossible : cookie `HttpOnly` |
| S9 | Révocation | Déconnexion puis réutilisation de l'ancien cookie | **401/302** |
| S10 | Force brute | 13 connexions échouées depuis la même IP | **429** |
| S11 | En-têtes | `curl -I https://…` | CSP, `X-Content-Type-Options`, `X-Frame-Options`, HSTS |
| S12 | Debug | Page d'erreur volontaire | Aucune trace Python exposée |
| S13 | Fichiers | `/fichiers/<nom_aléatoire>` sans session | Redirection vers la connexion |
| S14 | Mot de passe en base | `sqlite3 instance/ticmaster.db "select password_hash from users"` | `$argon2id$…` |
| S15 | Journal d'audit | Actions précédentes | `auth.login`, `auth.failed`, `user.created`, `exam.violation`, `security.forbidden` |

---

## 4. Journal des essais réalisés

| Date | Périmètre | Résultat |
|---|---|---|
| 17/12/2026 | **2810 tests automatisés** — V3.6 **build 1.062.0** : parcours d'allemand **A2.1** (14 unités, 4 stations, prononciation ; 19 modules, 57 leçons, 304 exercices, 19 évaluations), accès réservé au niveau A2, intégration non destructive (`pytest tests/ -q`) | **2810/2810** (+ 1 test ignoré) |
| 17/12/2026 | Parcours A2.1 seul : `pytest tests/test_a2_1062.py -q` | **90/90** |
| 17/12/2026 | `tools/verifier_integration_a2.py` (base en mémoire, 65 tables existantes relevées avant/après) | **VERDICT OK** |
| 28/10/2026 | 19 tests automatisés (première version) | **19/19** |
| 30/10/2026 | **167 tests automatisés** (`pytest -q`) | **167/167** |
| 30/10/2026 | `tools/verify.py` sur l'instance locale | **281 contrôles, 0 échec** |
| 30/10/2026 | Trois interfaces, captures Playwright Android 412×915 | menus distincts, 0 débordement horizontal |
| 30/10/2026 | **178 tests automatisés** + `verify.py` local **296 contrôles** (V2.4) | **178/178**, **296 ✔** |
| 30/10/2026 | **196 tests automatisés** + `verify.py` local **319 contrôles** (V2.5) | **196/196**, **319 ✔** |
| 30/10/2026 | **207 tests automatisés** + `verify.py` local **327 contrôles** (V2.6, icônes) | **207/207**, **327 ✔** |
| 30/10/2026 | `verify.py` en production après la V2.6 (icônes) | PythonAnywhere **328 ✔**, Render **328 ✔** |
| 30/10/2026 | **223 tests automatisés** + `verify.py` local **335 contrôles** (V2.7, connexion souple) | **223/223**, **335 ✔** |
| 30/10/2026 | **245 tests automatisés** + `verify.py` local **344 contrôles** (V2.8, catégories par matière) | **245/245**, **344 ✔** |
| 30/10/2026 | **266 tests automatisés** + `verify.py` local **358 contrôles** (V2.9, capture d'écran et bulletin de l'élève) | **266/266**, **358 ✔** |
| 30/10/2026 | **307 tests automatisés** + `verify.py` local **389 contrôles** (V3.1, matière/rôle des administrateurs nommée par le fondateur) | **307/307**, **389 ✔** |
| 30/10/2026 | V3.1 en production : `verify.py` sur PythonAnywhere et sur Render | **390 ✔** et **390 ✔** |
| 30/10/2026 | **324 tests automatisés** + `verify.py` local **399 contrôles** (V3.2, la matière du module est le rôle du professeur) | **324/324**, **399 ✔** |
| 30/10/2026 | **359 tests automatisés** + `verify.py` local **420 contrôles** (V3.3, niveaux scolaires 6ème → Terminale) | **359/359**, **420 ✔** |
| 30/10/2026 | V3.3 en production : `verify.py` sur PythonAnywhere et sur Render | **421 ✔** et **421 ✔** |
| 30/10/2026 | **385 tests automatisés** + `verify.py` local **440 contrôles** (V3.3 build 01, messagerie par classe et réactions) | **385/385**, **440 ✔** |
| 30/10/2026 | **400 tests automatisés** + `verify.py` local **447 contrôles** (V3.3 build 02, connexion par identifiant **ou pseudo**) | **400/400**, **447 ✔** |
| 31/10/2026 | **426 tests automatisés** + `verify.py` local **460 contrôles** (V3.3 build 03, pièces jointes, autocollants, cadeaux, tiroir) | **426/426**, **460 ✔** |
| 31/10/2026 | **426 tests** + `verify.py` local **460 ✔** (V3.3 build 04 : bandeau « Élèves en ligne » supprimé, vérifié sur 4 tailles d'écran) | **426/426**, **460 ✔** |
| 31/10/2026 | **454 tests automatisés** + `verify.py` local **477 contrôles** (V3.4 : palette Ctrl+K, retour en haut, robots/sitemap, Open Graph, thème système) | **454/454**, **477 ✔** |
| 31/10/2026 | **497 tests automatisés** + `verify.py` local **508 contrôles** (V3.6 : réseau social ACTUALITÉS — stories, 8 réactions, commentaires, partages, signalements, modération) | **497/497**, **508 ✔** |
| 01/11/2026 | **505 tests automatisés** + `verify.py` local **513 contrôles** (V3.6 **build 1.005.2** : refonte ACTUALITÉS 2.0 — fil « Pour vous », lecteur de stories avec appui prolongé centralisé, gestes, feuille mobile, éditeur, 32 routes) | **505/505**, **513 ✔** |
| 01/11/2026 | Lecteur de stories, Playwright Chromium Android (tactile CDP) : lecture auto, pause à l'appui, reprise à la même position, **10 cycles**, navigation, fermeture, résilience (`blur`, onglet masqué) | **20/20 vérifications** |
| 01/11/2026 | Recette tactile complète du lecteur et du fil (`/tmp/pw_stories2.py`, vrais événements tactiles CDP) : pause/reprise **10 cycles**, `blur`, `touchcancel`, onglet masqué puis retour, réponses, réactions et commentaires sans rechargement, filtre « Populaires », 0 débordement à 390 px | **30/30 vérifications** |
| 01/11/2026 | V3.6 build 1.005.2 en production : `verify.py` sur PythonAnywhere et sur Render | **512 ✔** et **512 ✔** |
| 01/11/2026 | **524 tests automatisés** + `verify.py` local **527 contrôles** (V3.6 **build 1.005.3** : commentaires compacts, réponses imbriquées sans limite, chargement progressif, permissions ACTUALITÉS identiques pour tous, profil sans fil) | **524/524**, **527 ✔** |
| 01/11/2026 | Recette navigateur des commentaires (`/tmp/pw_b3.py`, publication 29, Android 390 px + bureau 1440 px) : 2 commentaires visibles puis dépliage, profondeurs 1 → 2 → 3, « Répondre à … » automatique, annulation, modification, suppression, permissions d'un administrateur, profil nettoyé, 0 erreur JavaScript | **35/35 vérifications** |
| 01/11/2026 | V3.6 build 1.005.3 en production : `verify.py` sur PythonAnywhere puis sur Render | **526 ✔** et **526 ✔** |
| 01/11/2026 | Imbrication profonde en `test_client` : 10 niveaux successifs (profondeurs 0 → 9) rendus, réponse du mauvais parent → **404**, modification/suppression d'autrui par un administrateur **et** par le super admin → **403** | conforme |
| 01/11/2026 | **549 tests automatisés** + `verify.py` local **545 contrôles** (V3.6 **build 1.005.4** : GLOBAL THEME EVENTS — 7 univers visuels, activation globale, programmation par l'horloge du serveur, personnalisation, images en base, API de synchronisation) | **549/549**, **545 ✔** |
| 06/11/2026 | **571 tests automatisés** + `verify.py` local **554 contrôles** (V3.6 **build 1.005.6** : fenêtre des salons corrigée — 120 messages les plus récents, fichiers sans mot de passe, outil de réinitialisation d'accès) | **571/571**, **554 ✔** |
| 06/11/2026 | **597 tests automatisés** + `verify.py` **571 contrôles**, vérifié aussi sur les deux sites (V3.6 **build 1.005.7** : bannière d'accueil — téléversement, cadrage ordinateur/téléphone, publication, archives, stockage PostgreSQL, sécurité super administrateur) | **597/597**, **571 ✔** PA et **571 ✔** Render |
| 06/11/2026 | **617 tests automatisés** + `verify.py` (V3.6 **build 1.005.8** : Actualités 2.1 — palette de réactions bornée par la carte, sept réactions, commentaires compacts, réponses repliables, champ auto-extensible) | **617/617** |
| 06/11/2026 | **564 tests automatisés** + `verify.py` local **554 contrôles** (V3.6 **build 1.005.5** : limitation de débit sur 21 actions sensibles, rafraîchissement adaptatif, ressources statiques empreintées, erreurs 500 référencées, `/sante` versionné) | **564/564**, **554 ✔** |
| 01/11/2026 | Contrôle des deux sites en production (`tools/verify.py` sur `aupairworldmada.pythonanywhere.com` et `ticmaster.onrender.com`) : tableau de bord, 7 univers, activation/désactivation, programmation, bandeau, image de fond, API de synchronisation, sécurité élève, feuilles servies | **544 ✔ / 0 ✘** sur chaque site |
| 06/11/2026 | Recette navigateur du durcissement (`/tmp/pw_b5.py`, Chromium) : `TIC.rythme` exposé, 1 sondage en 30 s onglet visible, **0 en 55 s onglet caché**, reprise immédiate, cache immuable, images paresseuses, 0 erreur JavaScript | **8/8 vérifications** |
| 01/11/2026 | Recette navigateur des univers visuels (`/tmp/pw_evt.py`, Chromium) : application sur `base.html`, `base_public.html` et `base_exam.html`, préférence clair neutralisée, bascule manga → galaxy **sans rechargement**, restauration en direct, jeton d'aperçu signé, Android 390 px sans débordement, 0 erreur JavaScript / CSP | **38/38 vérifications**, 10 captures |
| 31/10/2026 | **475 tests automatisés** + `verify.py` local **488 contrôles** (V3.5 : sous-catégories intelligentes, menus déroulants, icônes cohérentes, menu dépliable) | **475/475**, **488 ✔** |
| 30/10/2026 | V3.2 en production : `verify.py` sur PythonAnywhere et sur Render | **400 ✔** et **400 ✔** |
| 30/10/2026 | **292 tests automatisés** + `verify.py` local **374 contrôles** (V3.0, chaque professeur a ses propres cours) | **292/292**, **374 ✔** |
| 30/10/2026 | `verify.py` en production (V2.5) | **PythonAnywhere 320 ✔**, **Render 320 ✔** |
| 30/10/2026 | Matières : création SVT → cours → visible élève → masquée → réaffichée | conforme |
| 28/10/2026 | 21 pages `user/*` + 18 pages `admin/*` | **200 OK** |
| 28/10/2026 | Permissions (utilisateur, admin, super admin) | 403 conformes |
| 28/10/2026 | Exercice corrigé, examen + fraude, réaffectation | conformes |
| 28/10/2026 | Création de compte → mot de passe forcé → accès | conforme |
| 28/10/2026 | CSRF, XSS, DM interdit, renommage battle solo | conformes |

---

## 5. Scénario de bout en bout (script)

```bash
BASE=http://127.0.0.1:5000
# 1. Page publique
curl -s $BASE/ | grep -c "S'inscrire"        # → 0
# 2. En-têtes de sécurité
curl -sI $BASE/ | grep -i "content-security-policy"
# 3. Inscription publique impossible
curl -s -o /dev/null -w "%{http_code}\n" $BASE/inscription   # → 404
# 4. Santé
curl -s $BASE/sante
```
