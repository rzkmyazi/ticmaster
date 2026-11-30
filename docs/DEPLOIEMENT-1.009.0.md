# Mise en production — V3.6 build 1.009.0

**Date** : 9 novembre 2026 · **Décision** : « Publie »
**Résultat** : les deux sites sont en ligne en **V3.6 build 1.009.0**, versions
identiques, contrôles passés.

| Site | Version servie | Santé | Contrôles du dépôt |
|---|---|---|---|
| https://aupairworldmada.pythonanywhere.com | **V3.6 build 1.009.0** | `ok`, base connectée | **580 ✔ / 0 ✘** |
| https://ticmaster.onrender.com | **V3.6 build 1.009.0** | `ok`, base connectée | **578 ✔ / 1 ✘** (faux positif documenté) |

Build précédent en ligne : 1.005.9. Ce déploiement apporte **quatre livraisons
d'un coup** :

1. **Devoirs** (1.007.0) — publication, dépôt, correction ;
2. **Tableau de bord créatif** (1.008.0) — le style de votre maquette ;
3. **Bibliothèque numérique** (1.009.0) ;
4. **Emploi du temps** (1.009.0).

---

## 1. Sauvegarde d'abord (règle P0)

Rien n'a été envoyé avant que les deux bases de production soient exportées
intégralement, avec le compte fondateur :

| Hôte | Fichier | Contenu |
|---|---|---|
| PythonAnywhere | `backups/production-pythonanywhere-avant-1.009.0.json.gz` | 3,3 Mo — **18 331 lignes**, 37 tables |
| Render | `backups/production-render-avant-1.009.0.json.gz` | 7,7 Mo — **16 978 lignes**, 37 tables |

Ces exports sont restaurables par `python seed.py restaurer` (format
`/admin/sauvegardes/complete.json.gz`).

## 2. Ordre des opérations

1. **Contrôle de l'arbre** : le dossier de travail avait de nouveau perdu des
   fichiers ; restauration depuis l'archive de sécurité du build 1.009.0, puis
   vérification (300 fichiers, 0 perdu, 101 fichiers Python dans l'archive).
2. **Tests** : 52 tests des quatre modules livrés → **52 passed** avant envoi.
3. **Archive de livraison** : `ticmaster-v36b10.tar.gz` (2,0 Mo).
   Contrôles : **aucun `.env`**, aucune base SQLite, aucun `__pycache__`,
   aucune archive précédente. Version à l'intérieur : `BUILD = "1.009.0"`.
4. **PythonAnywhere** : envoi de **40 fichiers** (aucun échec, quota API
   respecté), puis de l'archive publique dans `app/static/releases/`, puis
   rechargement de l'application.
5. **Render** : sa commande de construction télécharge l'archive publiée sur
   PythonAnywhere ; elle a été pointée sur `ticmaster-v36b10.tar.gz`, puis un
   déploiement a été déclenché.
   → `dep-dbornpbrjlhs73c3pn40` — **live en 70 secondes**.
6. **Contrôles** sur les deux sites.

## 3. Contrôles réels effectués en production

### Parcours de bout en bout (les deux hôtes, résultats identiques)

| Étape | Résultat |
|---|---|
| Dépôt d'un fichier dans la bibliothèque (compte fondateur) | fiche **visible** après dépôt |
| Téléchargement du fichier | **HTTP 200**, `attachment`, contenu intact |
| Aperçu en ligne d'un fichier texte | **404** — refusé, comme prévu |
| Création d'un créneau d'emploi du temps | **1 créneau** créé |
| Deuxième créneau identique (chevauchement) | **refusé**, toujours 1 créneau |
| Suppression des deux éléments de contrôle | **effectuée** — aucun résidu en base |

### Pages et fichiers

| Contrôle | PythonAnywhere | Render |
|---|---|---|
| `/sante` | 200, build 1.009.0 | 200, build 1.009.0 |
| `/bibliotheque`, `/emploi-du-temps` | 200 | 200 |
| `/admin/bibliotheque`, `/admin/emploi-du-temps` | 200 | 200 |
| `/tableau-de-bord-creatif` (style créatif) | 200 | 200 |
| `/devoirs`, `/espace` | 200 | 200 |
| Export `.ics` | 200, `text/calendar` | 200, `text/calendar` |
| Inventaire CSV de la bibliothèque | 200 | 200 |
| Polices embarquées (`baloo2`, `pacifico`) | 200 (33 188 / 32 280 o) | 200 (33 188 / 32 280 o) |
| `creatif.css`, `app.css` | 200 | 200 |

Les deux nouvelles tables (`library_items`, `schedule_slots`) ont été créées
automatiquement au démarrage (`create_all`, idempotent) : **aucune migration
manuelle**, aucune table existante modifiée, aucun compte touché.

## 4. Le seul contrôle en échec — et pourquoi ce n'est pas un défaut

Contrôle : *« un élève ne reçoit jamais un univers en aperçu »*.
Il vérifie qu'un élève qui ajoute `?evenement=manga` à l'URL ne reçoit pas cet
univers. Sur Render, il échoue **parce qu'un univers est réellement actif** :

- `/api/evenement-visuel` répond `key = "manga"`, « MANGA MODE », bannière
  activée — c'est **votre choix**, enregistré dans les réglages ;
- un élève reçoit donc légitimement `data-event="manga"` sur toutes les pages ;
- le commentaire du contrôle prévoit d'ailleurs ce cas.

Preuve que la sécurité tient — un élève qui tente un univers **non actif** :

| Tentative de l'élève | PythonAnywhere | Render |
|---|---|---|
| `?evenement=halloween` | aucun univers appliqué ✔ | reste sur `manga` ✔ |
| `?evenement=legend` | aucun univers appliqué ✔ | reste sur `manga` ✔ |
| `?evenement=gaming` | aucun univers appliqué ✔ | reste sur `manga` ✔ |

Aucun élève ne peut donc imposer un aperçu. Si vous préférez que le contrôle
repasse au vert, il suffit de désactiver MANGA MODE le temps d'un contrôle —
je peux aussi faire évoluer le contrôle pour qu'il tienne compte de l'univers
actif.

## 5. Ce qui n'a pas été fait, volontairement

- **Aucune donnée de démonstration n'a été créée en production.** Les éléments
  de contrôle ont été supprimés immédiatement après vérification.
- **Aucun compte, rôle ou permission n'a été modifié.**
- `.env` n'a jamais quitté le poste de travail ; il n'est ni dans l'archive ni
  sur PythonAnywhere.

## 6. Points de vigilance inchangés

| Sujet | Échéance / état |
|---|---|
| **Base PostgreSQL Render** | **expire le 27/11/2026** — la sauvegarde du jour est le filet de sécurité ; la destination définitive reste à choisir |
| Rotation du mot de passe fondateur | toujours à faire |
| Comptes `sess.*` de test | nettoyage en attente de votre accord |
| Notifications intelligentes (P4) | non commencées |
| XP, niveaux, badges, récompenses, Battle | après P4/P5 |

## 7. Repères techniques

- Archive publiée : `app/static/releases/ticmaster-v36b10.tar.gz` (2 015 684 o)
- Commande de construction Render :
  `curl -fsSL …/static/releases/ticmaster-v36b10.tar.gz -o /tmp/tm.tgz && tar -xzf /tmp/tm.tgz -C . && rm -f /tmp/tm.tgz && pip install -r requirements.txt`
- Déploiement Render : `dep-dbornpbrjlhs73c3pn40`
- Copies de sécurité hors dépôt : `hors-depot/ticmaster-build-1.009.0-deploye-20261109-1257.tar.gz`
