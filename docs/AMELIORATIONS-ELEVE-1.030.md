# Interface élève — audit et améliorations

**Build 1.030.0 · 13 novembre 2026 · TIC MASTER Aupairworld MADA**

Demande : *« Chercher toujours à améliorer mon site dans l'interface Élève. »*
Comme pour les phases précédentes : mesure d'abord, correctifs ensuite, preuve à la fin.

---

## 1. Ce qui a été mesuré

| Contrôle | Résultat |
|---|---|
| Pages élève visitées | **20** — toutes en **200**, aucune erreur |
| Débordement horizontal | **0 px** en 390 px **et** en 320 px, sur les 20 pages |
| Cibles tactiles < 24 px (WCAG 2.2 AA) | **3 défauts** — voir ci-dessous |
| Titre de niveau 1 (`<h1>`) | **18 pages sur 20 n'en ont aucun** |
| Formulaires, boutons, états vides | cohérents, aucun gabarit « à venir » |

Le socle est donc sain : le problème n'est pas la stabilité, c'est l'**accessibilité** et le
**suivi du travail de l'élève**.

---

## 2. Défauts constatés

### P1 — Aucune page élève n'a de titre de niveau 1

Le titre affiché en haut de page est un `<span class="topbar-title">`. Résultat : un lecteur
d'écran qui ouvre « Mes cours », « Mes résultats » ou « Mon bulletin » n'a **aucun titre de
niveau 1** — le document commence directement par des titres de niveau 2. C'est le critère
WCAG **1.3.1** (information et relations) et **2.4.6** (en-têtes et étiquettes).

À l'inverse, deux pages avaient déjà un `<h1>` : la conversion doit rester **exactement une**
bannière par page, sinon on crée un doublon.

### P2 — Trois cibles tactiles sous le minimum légal

| Page | Élément | Taille mesurée | Minimum |
|---|---|---|---|
| Messages | bouton « transférer » (`.bubble-forward`) | **22 × 20 px** | 24 × 24 |
| Messages | bouton « réagir » (`.reaction-add`) | 22 × 20 px | 24 × 24 |
| Emploi du temps | lien « Ouvrir le cours » | 96 × **19 px** | 24 × 24 |
| Actualités | lien du nom de l'auteur | 245 × **19 px** | 24 × 24 |

Sur 120 messages affichés, cela fait **240 boutons** difficiles à viser au pouce. La cause est
la peau « créative » de la messagerie (`.msgx`), qui a réduit ces boutons pour gagner de la
place — au prix de l'accessibilité.

### P3 — L'élève ne sait pas où il en est dans ses exercices

La liste des exercices affiche le **meilleur score**, mais pas :

* une évaluation **commencée et non terminée** (l'élève voit « Commencer » et croit avoir tout
  perdu, alors que sa tentative est intacte côté serveur) ;
* ce qui reste **à faire** ou **à refaire** — alors que la page « Ma progression » emploie déjà
  ce vocabulaire depuis le build 1.028.0.

Détail révélateur : la vue calcule déjà la dernière tentative (`last`)… et **le gabarit ne s'en
sert pas**. L'information existe, elle n'est simplement jamais montrée.

---

## 3. Plan appliqué

| # | Priorité | Correctif | Preuve |
|---|---|---|---|
| 1 | **P1** | Le titre de la barre supérieure devient le `<h1>` de la page ; l'en-tête d'« Actualités » repasse en `<h2>` pour ne pas créer de doublon | test : **exactement un** `<h1>` sur chacune des 20 pages |
| 2 | **P2** | Boutons de messagerie portés à 24 × 24 px (28 × 28 sur écran tactile) ; liens de l'emploi du temps et du nom d'auteur à 24 px de haut | test + mesure Playwright 390/320 px : **0** cible < 24 px |
| 3 | **P3** | Liste d'exercices : état explicite par exercice — **En cours (reprendre)**, **Réussi**, **À refaire**, **Jamais fait** | test : un exercice commencé affiche « Reprendre » et mène à la tentative en cours |

Aucun écran supprimé, aucune donnée inventée, aucune table, aucune migration, aucun rôle ni
permission modifiés. La peau crème/mandarine et la vue créative restent intactes.

---

## 4. Résultat mesuré après déploiement

Mesure identique à celle de l'audit, rejouée sur la production (Playwright, compte élève réel) :

| Mesure | Avant | Après |
|---|---|---|
| Pages avec **exactement un** `<h1>` | 0 sur 20 (2 pages en avaient deux) | **20 sur 20** |
| Cibles tactiles < 24 px (390 px) | 3 défauts — dont **240 boutons** dans les messages | **0** |
| Cibles tactiles < 24 px (320 px) | 240 boutons dans les messages | **0** |
| Débordement horizontal (390 et 320 px) | 0 px | **0 px** |

Les seuls éléments qui sortent du cadre sont la **barre latérale hors écran** et ses décors :
c'est voulu (elle glisse depuis la gauche au toucher), pas un débordement.

## 5. Ce que la phase n'a pas touché

Aucun écran supprimé, aucun rôle ni permission modifiés, aucune table, aucune migration,
aucune donnée de production réécrite. La peau crème/mandarine, la vue créative, le thème sombre
et la navigation mobile restent identiques ; seuls la structure du titre, quatre règles de
taille et une colonne de tableau ont changé.

**Suite naturelle, non engagée** : le même contrôle (un `<h1>` par page, cibles ≥ 24 px) appliqué
aux espaces **professeur** et **fondateur**, où le titre de page est identique — les 60 pages
concernées n'ont pas encore été mesurées.
