# Phase « Diagnostic pédagogique » — build 1.028.0

**Date** : 12 novembre 2026 · **Version** : V3.6 build 1.028.0
**Nom** : *Diagnostic pédagogique : ce que l'élève doit revoir, ce que la classe ne comprend pas*

> Demande du fondateur : « Chercher une autre amélioration pour que le site soit très important au sein de l'éducation. »

---

## Le problème réel

La plateforme corrigeait **question par question** et n'utilisait cette richesse que pour
produire une note globale. Elle ne répondait donc pas aux deux questions qui font la valeur
d'un outil pédagogique :

* **à l'élève** : « qu'est-ce que je rate précisément, et que dois-je faire maintenant ? » ;
* **au professeur** : « quelle notion ma classe ne comprend pas, et qui décroche ? ».

Les données existaient déjà (`answers`, `attempts`, `lesson_progress`, `users.last_seen_at`).
**Aucune table, aucune colonne, aucune migration** : cette phase est entièrement un travail de
lecture et de mise en mots justes.

---

## 1. Pour l'élève — « Ce que je dois revoir »

Dans `/ma-progression`, une carte unique répond en trois gestes concrets :

| Ordre | Action | Source réelle |
|---|---|---|
| 1 | **Refaire** l'exercice échoué le plus récent, avec son dernier score | dernier `Attempt` corrigé sous le seuil de réussite |
| 2 | **Relire** le cours où sa moyenne est la plus faible | moyenne de ses `Attempt` par module |
| 3 | **Lire** la prochaine leçon non lue | `LessonProgress` manquants |

Puis un dépliant « N questions à revoir, avec la correction » : chaque question ratée
(au moins une fois) apparaît avec **l'explication déjà saisie par le professeur** et un lien
direct pour refaire l'exercice.

En tête, une mesure honnête : « 33 % en moyenne · 0 évaluation réussie sur 1 ».
Deux notions distinctes, jamais confondues : la **moyenne** des scores et le **nombre
d'évaluations au-dessus de la barre de réussite**.

Quand rien n'est mesuré, la carte le dit — elle n'affiche jamais un chiffre inventé :

> « Tout est à jour : aucune leçon en retard, aucun exercice échoué à reprendre. »

## 2. Pour le professeur et le fondateur — deux blocs neufs

Dans `/admin/statistiques`, sous les résultats existants :

**« Notions que la classe ne comprend pas »** — questions triées par taux d'échec réel, avec
module, nombre de réponses, nombre d'élèves concernés, l'explication du professeur et deux
liens (l'exercice, le cours). Un garde-fou affiché à l'écran : *« Une notion apparaît à partir
de 3 réponses : une seule erreur ne fait pas une lacune. »*

**« À relancer : plus de 14 jours sans venir »** — les élèves dont la dernière trace
d'activité (connexion, leçon lue, évaluation) remonte à plus de deux semaines. Ce bloc
**complète** sans le doubler le bloc « Élèves à soutenir » déjà présent, qui regarde la
moyenne : un élève peut très bien réussir et avoir cessé de venir.

## 3. Périmètre, sécurité, honnêteté

| Règle | Mise en œuvre |
|---|---|
| Un professeur ne voit que **ses** cours | `owned_module_ids()` — la règle de propriété unique du site (`modules.created_by`) |
| Le fondateur voit l'établissement | `module_ids=None` |
| Un élève ne voit que **ses** réponses | identifiant pris dans la session, jamais dans l'URL |
| Aucune donnée inventée | un taux n'existe que s'il y a des réponses ; sinon `None`, affiché en toutes lettres |
| Aucune écriture | le module `app/diagnostic.py` ne contient **aucun** `db.session.add/commit/delete` |
| Aucune note modifiée | aucun accès en écriture aux `Attempt` |
| Pas de prédiction | on décrit le passé mesuré, on n'invente pas l'avenir |

## 4. Vérifications

* `pytest tests` : **872 tests** verts, dont **5 nouveaux** dédiés au diagnostic
  (seuil et minimum des notions fragiles, périmètre du professeur, cloisonnement entre élèves,
  mesure du décrochage, rendu des deux pages).
* `tools/verify.py` : 7 contrôles ajoutés sur les deux écrans.
* Playwright (1440 px et 390 px) : `0 px` de débordement, `0` cible tactile sous 24 px,
  côté élève comme côté professeur et fondateur.
* Rendu vérifié avec de vraies données : 4 élèves, 1 exercice à 3 questions —
  « 100 % d'échec · 4 réponses · 4 élèves » remonté correctement.

## 5. Ce que la phase n'a pas touché

Aucune table, aucune colonne, aucun fichier, aucun compte, aucune fonctionnalité supprimés.
Aucun rôle ni permission modifiés. La peau crème/mandarine, le thème sombre et la navigation
mobile restent identiques ; le bloc reprend simplement les jetons de couleur du site
(`--texte-accent`, `--muted`, `--cr-mandarine`).

## 6. Suite proposée (non engagée)

**Assiduité** (feuille de présence par créneau d'emploi du temps, justificatifs, taux par élève) :
c'est le prochain manque réel d'un établissement, mais il demande **deux tables** et une
migration compatible — à décider explicitement.

## 7. Mise en ligne et vérification des deux instances

| Instance | Build | `tools/verify.py` |
|---|---|---|
| PythonAnywhere — `aupairworldmada.pythonanywhere.com` | **1.028.0** | **tout est conforme ✔** |
| Render — `ticmaster.onrender.com` | **1.028.0** | 9 échecs, tous liés aux **données de démonstration** de cette base |

Sur Render, les 9 contrôles restants ne mettent pas en cause le code déployé (le même
code passe intégralement sur PythonAnywhere) :

* `/cours/introduction-aux-tic/lecon/1` → 404 : la leçon n'existe pas dans cette base ;
* réactions, commentaires, zone de saisie → 0 publication de démonstration à inspecter ;
* message privé 403 et notification non reçue → le compte destinataire (`chef`) n'y existe pas ;
* bannière et gestion des images → le compte élève de démonstration (`eleve2`) n'y existe pas.

Ces écrans ont été ouverts à la main sur Render et fonctionnent : `/admin/statistiques` = 200 avec
les deux nouveaux blocs, connexions fondateur et administrateur normales.

### Correction d'un contrôle trop dépendant des données

Le contrôle « un administrateur ne peut pas modifier un super administrateur » supposait que
l'utilisateur `id = 1` était le fondateur. Sur une base où les comptes ont été créés dans un
autre ordre, `id = 1` est un élève et le contrôle passait à côté de la règle (il obtenait 200).
`tools/verify.py` lit désormais les identifiants dans « Gestion des administrateurs » et vérifie
le refus sur les trois premiers. Règle confirmée en production Render : `403` sur un autre
administrateur **et** sur le fondateur, `admin.demo` ne peut ni les voir en écriture ni les modifier.

## 8. Incident corrigé en fin de phase : secrets dans l'archive publique

**Constat.** Les archives `v36b35` et `v36b36` avaient été fabriquées **à la main** avec une
liste d'exclusions incomplète, alors que `tools/construire_release.sh` existe justement pour
cela. Elles contenaient donc, à une URL publique (`/static/releases/`) :

| Fichier | Ce qui fuyait |
|---|---|
| `.env` | `SECRET_KEY` (signature des sessions), `SUPER_ADMIN_PASSWORD` |
| `.env.local` | `DATABASE_URL` / `DATABASE_URL_UNPOOLED` (Neon, mot de passe inclus) |
| `instance/sauvegardes/*.json.gz` | 18 sauvegardes de la base réelle (données d'élèves) |
| `.pytest_cache` | traces locales |

Les six archives précédentes (`v36b29` → `v36b34`) sont **propres** : l'erreur est récente.

**Correction immédiate.** `v36b36` reconstruite par le script officiel puis republiée :
**400 entrées, 13 238 979 octets, aucun `.env`, aucun `instance/`, aucun cache** — vérifié en
téléchargeant l'URL publique elle-même. Le build servi reste `1.028.0` (`/sante` = ok).

**Angle mort fermé.** Les tests existants contrôlaient le *script*, jamais l'artefact publié.
Nouveau test `test_l_archive_publiee_ne_contient_aucun_secret` : la **dernière archive réelle**
est relue et le test échoue si un `.env`, un `instance/`, un `.pytest_cache` ou un `.neon`
s'y trouve. Suite complète : **873 tests** verts.

**Reste à décider par le propriétaire** (rien n'a été supprimé ni changé sans accord) :
retrait de `v36b35` (toujours publique et contaminée) et **rotation** des trois secrets exposés.

## 9. Rotation des secrets (12/11/2026) et intégrité de l'arbre

**Rotation appliquée**, sur décision du propriétaire :

| Secret | PythonAnywhere | Render |
|---|---|---|
| `SECRET_KEY` | `.env` réécrit — sessions invalidées | variable `SECRET_KEY` mise à jour + redéploiement |
| Mot de passe fondateur | changé par le parcours officiel du site | réinitialisé sur la base Neon par `tools/reinitialiser_acces.py` (sessions fermées, verrouillage remis à zéro, journal d'audit) |
| `SUPER_ADMIN_PASSWORD` (repli de démarrage) | aligné | aligné |

Les deux instances acceptent le nouveau mot de passe ; les anciens sont refusés. Le nouveau
mot de passe n'est écrit que dans `.env` (jamais dans une release, jamais dans le code).

**Reste à faire par le propriétaire** : la **rotation du mot de passe PostgreSQL/Neon**.
Elle demande le tableau de bord Neon (aucune clé d'API Neon n'est présente dans le projet, et
je n'en crée pas). Dès que la nouvelle chaîne est disponible, il suffit de remplacer la variable
`DATABASE_URL` du service Render — l'application ne change pas.

**Intégrité de l'arbre — deuxième panne du 12/11/2026.** En cours de session, l'espace de
travail a été restauré sur un état ancien : 67 fichiers absents (dont
`app/blueprints/bienvenue.py`, `creatif.py`, `devoirs.py`, polices, images) et 61 fichiers au
contenu périmé — l'application ne démarrait plus (`create_app` → `ModuleNotFoundError`) et
133 tests échouaient. Le serveur, lui, était intact : l'arbre local a été réaligné sur
PythonAnywhere (375 fichiers comparés : 314 identiques, 61 restaurés, 0 échec), puis
`pytest` est repassé à **872 tests + 1 contrôle d'archive** = 873, tous verts.

**Garde-fou ajouté** : `tools/verifier_arbre.py` compare l'arbre local au serveur par
empreinte SHA-256, dans les deux sens, sans jamais lire les secrets (`.env` exclus par
principe). `--reparer` réaligne le local, `--reparer --envoyer` pousse ce qui n'a jamais été
déployé. C'est la réponse aux deux pannes réelles de la journée : le déploiement ciblé qui
laisse des gabarits périmés, et la restauration d'arbre incomplète.

**Correction d'un mode d'échec de `verify.py`** : le contrôle « un administrateur ne peut pas
modifier un super administrateur » supposait `id = 1`. Sur la base Render, `id = 1` est un
élève : le contrôle obtenait 200 et signalait à tort une faille. Il lit désormais les
identifiants dans « Gestion des administrateurs » ; la règle est confirmée en production
(403 sur un autre administrateur comme sur le fondateur).

## 10. Deuxième perte de fichiers et réparation (12/11/2026)

**Constat.** Pendant la session, l'espace de travail a de nouveau été rendu sur un état
partiel : `app/blueprints/` avait perdu 6 fichiers (dont `bienvenue.py`, `creatif.py`,
`devoirs.py`), 6 feuilles de style, 2 polices et des images — 125 fichiers au total étaient
absents **ou périmés** par rapport au serveur, et l'application ne démarrait plus.
La production n'a jamais été affectée : elle servait toujours le build complet.

**Réparation.** `tools/verifier_arbre.py --reparer` a téléchargé **125 fichiers** depuis
PythonAnywhere, sans rien supprimer. Contrôle final :

```
serveur : 373 fichiers | local : 373
absents en local      : 0
contenu différent     : 0
jamais déployés       : 0
✔ arbre local identique au serveur
```

`create_app()` reconstruit 18 blueprints ; `pytest tests` → **872 passed, 1 skipped**
(le contrôle d'archive est ignoré uniquement quand l'archive n'est pas présente localement ;
elle a été récupérée ensuite et le fichier de tests repasse à 5/5).

**Procédure désormais obligatoire avant tout déploiement** :

1. `python3 tools/verifier_arbre.py` → doit afficher « arbre local identique au serveur » ;
2. `pytest tests` → doit être entièrement vert ;
3. `bash tools/construire_release.sh v36bNN` → refuse toute archive contenant un secret ;
4. envoi, puis `verify.py` sur **les deux** instances.

Aucun fichier, aucune table, aucun compte supprimés ; aucune fonctionnalité modifiée.
