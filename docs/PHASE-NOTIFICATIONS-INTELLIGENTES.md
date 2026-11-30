# Phase P4 — Notifications intelligentes (« veille ») · build 1.010.0

**Version** : V3.6 · **Build** : 1.010.0 · **Date** : 9 novembre 2026
**État** : développé, testé, **déployé sur les deux sites** (PythonAnywhere + Render).

---

## 1. Ce qui a été construit — et ce que ce n'est pas

Une **veille** qui prévient l'élève au bon moment, **sans intelligence artificielle**.
Le moteur est un ensemble de **règles explicites**, écrites à l'avance, calculées
sur les données réelles de la plateforme. Aucun modèle, aucune API externe,
**aucune donnée envoyée à un tiers** — conformément à la consigne « ne pas
prétendre qu'une fonctionnalité IA fonctionne si son API n'est pas réellement
connectée ». L'interface le dit elle-même à l'élève, en toutes lettres.

## 2. Les quatre règles

| Type | Quand | Garde-fous |
|---|---|---|
| `echeance` | devoir publié et **non rendu**, échéance dans moins de 24 h | **un seul rappel par jour** (clé de déduplication contenant la date) ; les rendus sont exclus par `Assignment.rendu_de()` |
| `cours` | créneau de l'emploi du temps **du niveau de l'élève** commençant dans **60 min** ou moins | ignore les créneaux d'un autre niveau ; un élève sans niveau ne reçoit que les créneaux sans niveau |
| `nouveaute` | ressource de bibliothèque publiée depuis moins de 48 h | **désactivée par défaut** (opt-in explicite) |
| `resume` | résumé de la journée, **un seul par jour** | uniquement s'il y a un cours ou un devoir à signaler — jamais de résumé vide |

## 3. Garde-fous communs

- **Heures calmes 22 h → 6 h** (heure locale, `TZ_OFFSET`) : aucune alerte la nuit,
  **sauf** une échéance à moins de 3 h — le passage de minuit est géré.
- **Plafond de 8 alertes par jour** et par personne : la veille ne noie pas la cloche.
- **Anti-rebond mémoire de 10 minutes** par personne (`DELAI_ANALYSE_S`, `oublier_cache()`) :
  le calcul ne se déclenche pas à chaque requête du navigateur.
- **Déduplication permanente** (`dedupe_hours=None`) : la même alerte n'est jamais
  créée deux fois le même jour.

## 4. Où se règlent les préférences

`GET/POST /notifications/reglages` — l'élève choisit : activer/désactiver la veille,
les quatre règles, les heures calmes, le délai du rappel d'échéance (3 à 72 h),
le préavis de cours (15 à 120 min) et le plafond quotidien.

**Aucune migration, aucune table, aucun compte touché** : les préférences vivent
dans le champ JSON `users.prefs`, clé `notifications_veille`, via
`User.get_pref()` / `User.set_pref()` — déjà présents dans le modèle.

## 5. Déclenchement

- **Paresseux** : dans `GET /api/notifications` (interrogé par le navigateur toutes
  les 25 s) et dans `GET /notifications`. Aucun robot externe, aucun cron payant.
- **À la demande** : `POST /admin/notifications/veille`, réservé au **super_admin**
  (403 pour tout autre rôle, vérifié en production), acte **audité**
  (`log_audit("veille.lancer", …)`), avec un message clair :
  « Veille exécutée : N alerte(s) créée(s) pour M élève(s) ».

## 6. Fichiers

| Fichier | Nature |
|---|---|
| `app/notifications_intelligentes.py` | **nouveau** — moteur (règles, garde-fous, préférences) |
| `app/templates/user/notifications_reglages.html` | **nouveau** — page de réglages |
| `tests/test_notifications_intelligentes.py` | **nouveau** — 16 tests |
| `app/notifications.py` | 4 types ajoutés à `KINDS` |
| `app/blueprints/notifications.py` | veille dans `api_list` et `index`, 2 routes ajoutées |
| `app/templates/user/notifications.html` | bandeau de veille + ligne dédiée aux alertes de veille |
| `app/static/css/app.css` | bloc `veille-*` |
| `app/version.py`, `tools/verify.py` | build 1.010.0 |

## 7. Tests

- `tests/test_notifications_intelligentes.py` : **16 passed**.
- Suite complète : **702 passed** en 323 s.
- Rendu navigateur (Chromium/Playwright) : `/notifications` et
  `/notifications/reglages`, **320 / 360 / 375 / 390 / 430 px** → **0 px de
  débordement**, aucune icône vide, aucune erreur console.
- Deux défauts d'affichage trouvés **et corrigés** grâce à ces captures :
  1. bandeau de veille haut de 340 px sur mobile — `flex-basis: 260px` s'applique
     en **hauteur** en colonne ; remplacé par une grille icône + texte ;
  2. liste « Comment ça marche » : les `<strong>` étaient éclatés en colonnes par
     le `display: flex` ; chaque texte est désormais dans un `<span>`.
- Un test **préexistant** et instable a été rendu déterministe :
  `test_04_export_reproductible` comparait deux exports horodatés à la seconde et
  échouait au changement de seconde (défaut du test, pas de l'export) → horloge
  figée par `monkeypatch`.

## 8. Déploiement

| Étape | Résultat |
|---|---|
| Sauvegardes avant déploiement | PA 19 361 lignes / 41 tables · Render 17 787 lignes / 41 tables |
| Archive | `app/static/releases/ticmaster-v36b11.tar.gz` (2 042 030 o, 339 fichiers) |
| PythonAnywhere | 9 fichiers envoyés, **sha256 identique au dépôt**, reload OK |
| Render | `buildCommand` repointé sur v36b11, deploy `dep-dboss16i0phs73ensu1g` → **live en 80 s** |
| `/sante` | PA **1.010.0** · Render **1.010.0** |
| Élève réel | pages 200, bandeau présent, formulaire fonctionnel, enregistrement confirmé |
| Sécurité | `POST /admin/notifications/veille` en élève → **403** ; réglages sans CSRF → **400** |
| `tools/verify.py` | PA **tout conforme** · Render **1 échec connu** (univers « manga » en aperçu actif — faux positif, ne pas « corriger » la sécurité) |

## 9. Pourquoi 0 alerte en production aujourd'hui

Le fondateur a lancé la veille sur les deux sites : **0 alerte créée**
(10 puis 12 élèves sur PA, 3 sur Render). Ce n'est pas une panne : la production
ne contient **encore aucun devoir, aucun créneau d'emploi du temps et aucune
ressource de bibliothèque** (vérifié sur les deux sauvegardes restaurées en local :
`devoirs : 0 | créneaux : 0 | ressources : 0`). Le moteur s'exécute et répond :
« Veille exécutée : 0 alerte(s) créée(s) pour 12 élève(s) ».
Dès qu'un professeur publiera un devoir, un créneau ou une ressource, les rappels
correspondants apparaîtront — c'est exactement le comportement attendu.

Essai sur données réelles de dév (compte `miora`, devoir à +6 h, créneau à +40 min) :
**3 alertes**
> « Devoir à rendre : Exercice : le poste de travail — il reste 5 h. »
> « Cours dans 40 min : Repères d'histoire et de géographie — 17h03 – 18h03 — Salle informatique »
> « Votre journée en un coup d'œil — 2 cours aujourd'hui (dès 08h00) · 1 devoir à rendre cette semaine »

## 10. Reste à faire (phases suivantes, non commencées)

P5 Intégration et tests → XP, niveaux, badges, récompenses, Battle.
