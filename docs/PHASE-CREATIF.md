# Refonte visuelle « tableau de bord créatif » — build 1.008.0

**Date** : 9 novembre 2026 · **Version** : V3.6 (figée) · **Build** : 1.008.0
**Commit** : `c9eeec4` · **Suite de tests** : 663 passed

---

## 1. Ce qui a été demandé

Reproduire la maquette jointe (fond crème, accents mandarine, mascotte chiot,
cartes pastel) **y compris ses icônes**, sans rien casser du reste de la
plateforme, et en restant **réellement connecté** aux données.

## 2. Ce qui a été livré

### Une page, pas un remplacement

| Élément | Détail |
|---|---|
| Route nouvelle | `GET /tableau-de-bord-creatif` (`creatif.tableau`), une seule route |
| Routes supprimées | **aucune** |
| Tableau de bord historique | `/espace` inchangé, toujours accessible |
| Retour arrière | bouton « lune » de l'en-tête et paramètre `?style=classique` → `/espace` |
| Menu | entrée « Vue créative » : élève (Mon espace), professeur (Espace professeur), fondateur (Pilotage) |

### La maquette, section par section

| Section de l'image | Implémentation | Source de la donnée |
|---|---|---|
| Barre latérale (logo, avatar, nom, rôle, LEARNING/ACCOUNT, sortie) | `.cr-nav` — sections « Apprentissage » / « Compte », entrée active surlignée avec `aria-current` | compte connecté |
| En-tête (titre, recherche, cloche, lune) | `.cr-entete` | notifications non lues, profil |
| « Hello » + mascotte + bulle | `.cr-accueil` + `#cr-chien` | série de jours réelle |
| 4 cartes XP / Niveau / Série / Rang | `.cr-stats` | `_student_scores()` (base) |
| Course Progress (visuel, barre, %, bouton) | `.cr-cours` + SVG `#cr-etude` | `LessonProgress` du module en cours |
| Today's Challenge + mascotte | `.cr-defi` | premier exercice publié **non réussi**, filtré par niveau |
| Learning Efficiency (donut + légende) | `.cr-eff` (donut SVG calculé) | `Attempt` corrigés : `passed / notées` |
| Monthly Activity (calendrier) | `.cr-cal` aligné lundi → dimanche | `Attempt`, `LessonProgress`, `last_seen_at` |
| Leaderboard (podium + rangs, ma ligne en avant) | `.cr-podium` + `.cr-rang-ligne` | `_student_scores()` |

### Icônes et mascottes

29 symboles SVG écrits à la main dans `app/templates/creatif/_sprite.html`
(chiot et chiot-mini, gemme, flamme, rang, pièce XP, trophée, cible, puzzle,
livre, graphique, calendrier, médaille, éclair, bureau-étude, 10 icônes de
navigation, flèche, lecture). **Aucune image externe, aucun emoji à la place
d'un dessin** : tout est vectoriel, net à toutes les tailles et sur écran
Android.

### Polices

`Baloo 2` et `Pacifico` sont **servies par la plateforme**
(`app/static/fonts/*.woff2`, 33 Ko + 32 Ko) : plus aucune requête vers Google,
donc pas de fuite d'IP vers un tiers et un rendu identique hors ligne — ce qui
compte pour l'usage mobile à connexion faible.

## 3. Garanties demandées et vérifiées

| Exigence | Vérification |
|---|---|
| Ne rien casser | `/espace`, `/cours`, `/devoirs`, `/actualites` → **200**, 0 px de débordement, 0 erreur console |
| Pas de données fictives | XP, niveau, série, efficacité, défi = **lignes réelles** ; base vide → « 0 XP », « pas encore mesurable », « aucun cours commencé » |
| Professeur / fondateur | page servie, **aucun classement élève inventé** (bloc masqué, rang « — ») |
| Mobile Android d'abord | 320 / 360 / 390 / 430 px : **0 px de débordement** ; navigation en barre horizontale défilante sous 900 px |
| Accessibilité | `role="progressbar"` + `aria-valuenow`, `aria-current`, libellés de boutons, contrastes du thème crème |
| Rien d'inventé sur les notes | aucun calcul de note dans cette page : seules les évaluations corrigées comptent |

Détail du calcul de l'efficacité : `réussies / évaluations notées`. S'il n'y a
aucune évaluation corrigée, la jauge affiche « — » et la page écrit
« aucune évaluation corrigée : le taux apparaîtra à votre premier résultat ».
Elle n'affiche jamais un pourcentage inventé.

## 4. Tests

`tests/test_creatif.py` — **12 tests** :

1. paliers de niveau (0, 99, 100, 350, 300, 599, plafond) ;
2. série réelle, tolérance du jour même, rupture de série ;
3. accès refusé sans connexion ;
4. les écrans historiques existent toujours ;
5. professeur et fondateur : accès sans classement inventé ;
6. retour vers le tableau de bord classique ;
7. XP et niveau calculés sur des lignes réellement insérées (12 XP attendus) ;
8. aucune valeur inventée quand la base est vide ;
9. série et calendrier issus des dates réelles ;
10. défi = exercice réel non réussi ;
11. page autonome, sans ressource externe ;
12. sections de la maquette présentes + repères d'accessibilité.

**Suite complète : 663 passed en 210 s.**

Un test de 2026 (`test_v36b2_actualites.py`) figeait le build en `1.005.x` :
il a été aligné sur la règle du fondateur (« V3.6 figée, seul le build monte »)
et accepte désormais tout build ≥ 1.005.2 au format `X.Y.Z`.

## 5. Incident rencontré pendant la séance (transparence)

Le dossier de travail a **perdu plusieurs fichiers et en a fait régresser
d'autres** (gabarits de devoirs absents, `security/core.py`, `app.js`,
`actualites.*`, `backups.html` revenus à un état antérieur). Diagnostic :
comparaison fichier par fichier avec l'archive de référence
`restauration/v36b9.tar.gz` (273 fichiers) → 5 fichiers manquants, 29 modifiés.

Réparation : restauration depuis la référence, puis réapplication de tout ce
qui avait été livré (bloc `models.py`, type de notification `devoir`,
enregistrement des blueprints, 4 entrées de menu, 4 gabarits de devoirs,
CSS des devoirs, build 1.008.0). **Aucune fonctionnalité n'a été supprimée** ;
les tests des deux phases repassent (29/29) et la suite complète est verte.

Une copie de sécurité du dépôt sain est enregistrée hors du dossier de travail :
`hors-depot/ticmaster-build-1.008.0-20261109-1132.tar.gz`
(sha256 `71e159e6…4ef5d33b46`).

## 6. Ce qui n'est pas fait — et pourquoi

| Point | État |
|---|---|
| **Déploiement Render / PythonAnywhere** | **non effectué** : la mise en ligne de la phase 1 (devoirs) est encore en attente de votre accord |
| Phase 2 (emploi du temps) | non commencée : une phase à la fois, et la question P3 (bibliothèque ou PDF) reste ouverte |
| Export PDF des bulletins (P3) | à trancher avec vous |
| Base PostgreSQL Render | **expire le 27/11/2026** — destination à décider |
| Rotation du mot de passe fondateur / comptes `sess.*` | toujours en attente de votre décision |

## 7. Comment voir la page

- En local : `python3 run.py` puis `/tableau-de-bord-creatif` une fois connecté.
- En ligne : après votre accord de déploiement.
- Captures : `apercu-creatif-desktop.png`, `apercu-creatif-mobile.png`,
  `apercu-creatif-prof.png` (hors dépôt, à la racine du poste de travail).

## 8. Données de démonstration

`tools/demo_creatif.py` crée **uniquement en local** (base SQLite de
développement) 6 élèves, 8 leçons, 3 exercices et des résultats, pour que la
page ait de la matière à afficher. Ce script **n'est jamais appelé par
l'application** : la production n'est pas concernée, et la page ne contient
aucune donnée en dur.
