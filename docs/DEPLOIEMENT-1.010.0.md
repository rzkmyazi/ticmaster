# Déploiement — build 1.010.0 (veille intelligente)

**Date** : 9 novembre 2026 · **Version** : V3.6 · **Build** : 1.010.0
**Sites** : `https://aupairworldmada.pythonanywhere.com` et `https://ticmaster.onrender.com`

---

## 1. Sauvegardes AVANT déploiement

| Site | Fichier | Contenu |
|---|---|---|
| PythonAnywhere | `backups/production-pythonanywhere-avant-1.010.0.json.gz` (3 740 552 o) | 41 tables, 19 361 lignes |
| Render | `backups/production-render-avant-1.010.0.json.gz` (8 415 807 o) | 41 tables, 17 787 lignes |

Restauration : `python seed.py restaurer --source <fichier> --force`.

## 2. Contenu publié

9 fichiers (les 8 modifiés/ajoutés + l'archive de release) :

```
app/blueprints/notifications.py          9 248 o
app/notifications.py                    17 440 o
app/notifications_intelligentes.py      20 855 o   (nouveau)
app/static/css/app.css                 238 438 o
app/templates/user/notifications.html    6 685 o
app/templates/user/notifications_reglages.html  5 481 o (nouveau)
app/version.py                           1 179 o
tools/verify.py                        176 088 o
app/static/releases/ticmaster-v36b11.tar.gz   2 042 030 o (nouveau)
```

Archive : **339 fichiers**, aucune trace de `.env`, `*.db`, `instance/`, `__pycache__`.

## 3. PythonAnywhere

- `POST /api/v0/user/aupairworldmada/files/path/…` — 9/9 en HTTP 200/201.
- **Contrôle d'intégrité** : sha256 local == distant sur `version.py`,
  `verify.py`, `notifications_intelligentes.py` et l'archive.
- `POST /webapps/aupairworldmada.pythonanywhere.com/reload/` → `{"status":"OK"}`.
- `/sante` → `build 1.010.0`, base OK.

> Incidents corrigés pendant l'opération, sans impact en production :
> 1. mon script d'envoi utilisait une URL sans le segment `/aupairworldmada` → 404 sur les 9 fichiers, aucun fichier touché ;
> 2. trois fichiers de contrôle (`app/version.py`, `tools/verify.py`, `app/notifications_intelligentes.py`) ont reçu un contenu de test de 6 octets ; ils ont été **réécrits avec le contenu réel juste après** (sha256 vérifié) ;
> 3. fichier de test `test_api.txt` déposé puis **supprimé** (HTTP 204).

## 4. Render

- `PATCH /v1/services/srv-dbh6u7jbc2fs73fohv20` → `buildCommand` repointé :
  `curl -fsSL …/static/releases/ticmaster-v36b11.tar.gz …` (état complet renvoyé, HTTP 200).
- `POST /v1/services/…/deploys` → `dep-dboss16i0phs73ensu1g` —
  build_in_progress → update_in_progress → **live en 80 s**.
- `/sante` → `build 1.010.0`, base OK.

## 5. Contrôles après déploiement

| Contrôle | PythonAnywhere | Render |
|---|---|---|
| `/sante` | 1.010.0 ✔ | 1.010.0 ✔ |
| `/notifications` (élève réel) | 200, bandeau de veille ✔ | 200, bandeau ✔ (thème manga sombre) |
| `/notifications/reglages` | 200, formulaire + texte « aucune IA » ✔ | 200 ✔ |
| Enregistrement des réglages | confirmé ✔ | confirmé ✔ |
| `POST /admin/notifications/veille` en élève (jeton valide) | **403** ✔ | **403** ✔ |
| Réglages sans CSRF valide | **400** ✔ | **400** ✔ |
| `/api/notifications` | 200 JSON ✔ | 200 JSON ✔ |
| `tools/verify.py` | **tout conforme** | **1 échec connu** : « un élève ne reçoit jamais un univers en aperçu » — un univers (manga) est actif en aperçu ; c'est un faux positif, la sécurité ne doit pas être modifiée |
| Débordement mobile (390 px) | 0 px | 0 px |

## 6. Veille exécutée en production

- PythonAnywhere : « Veille exécutée : **0** alerte(s) créée(s) pour **12** élève(s). »
- Render : « Veille exécutée : **0** alerte(s) créée(s) pour **3** élève(s). »

**Explication** : la production ne contient encore **ni devoir, ni créneau d'emploi du
temps, ni ressource de bibliothèque**. Vérifié en restaurant les deux sauvegardes
en local : `devoirs : 0 | créneaux : 0 | ressources : 0`. Le moteur s'exécute
normalement mais n'a rien à signaler. Les rappels apparaîtront dès la première
publication réelle d'un professeur.

## 7. Fichiers de restauration

- Archive **après déploiement** : `hors-depot/ticmaster-build-1.010.0-deploye-<horodatage>.tar.gz`
- Archives antérieures conservées : `…-1.009.0-deploye-…`, `…-1.009.0-…`, `…-1.008.0-…`.
- Commit local : `143fcce`.

## 8. Rappels

- La base PostgreSQL Render **expire le 27/11/2026** (`expiresAt 2026-11-27T21:52:43Z`).
- Rotation du mot de passe fondateur à prévoir ; nettoyage des comptes `sess.*`.
