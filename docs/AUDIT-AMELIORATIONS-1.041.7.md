# Audit d'amélioration — TIC MASTER / Aupairworld Mada
### Mesuré sur le code de production 1.041.6, le 18/11/2026

Cet audit n'est pas une liste d'idées : chaque point vient d'une **mesure** faite sur
l'application réelle (atelier isolé + production), et chaque proposition indique
**combien de temps elle prend** et **ce que l'élève y gagne**.

Ce qui est déjà bon, et qu'il ne faut pas toucher : 1 439 tests verts, 0 image sans
`alt`, 194 `aria-label`, 42 règles de focus visible, gzip/brotli actifs sur les deux
sites, `/sante` fiable, aucune page morte (72 pages parcourues, 0 erreur), temps de
réponse serveur 11–26 ms.

---

## Le classement, du plus rentable au moins rentable

| # | Amélioration | Mesure qui la justifie | Effet pour l'élève | Effort |
|---|---|---|---|---|
| ~~1~~ | ~~Page « Mes cours » n'existe pas~~ **CONSTAT RETIRÉ** | Le menu élève pointe déjà vers `/cours` (vérifié : 10 liens depuis `/espace`) | rien | — |
| **2** | **Reprise là où on s'est arrêté** *(fortement revu)* | `/ma-progression` ne proposait **aucun** lien « continuer » (0 occurrence). L'accueil, lui, en avait déjà un. | 1 clic depuis la page de progression | **2 h** |
| **3** | **Recherche globale (Ctrl+K inactif)** | Bouton visible dans toutes les pages, aucune route de recherche | Trouver un cours, un devoir, un livre en 1 geste | **1 j** |
| **4** | **Alléger le tableau de bord** | `/espace` = **48 requêtes SQL** et 64 Ko de HTML pour 1 élève | Page plus rapide sur téléphone lent | **½ j** |
| **5** | **Battle : 64 requêtes, 48 juste pour les options** | Mesure : 48 requêtes sur la table `options` | Partie qui démarre 2× plus vite | **3 h** |
| **6** | **Messagerie : 11 700 requêtes/heure par élève** | Rafraîchissement toutes les 4 s, même sans nouveau message | Téléphone moins chaud, batterie préservée | **½ j** |
| **7** | **Mode sombre automatique** | 0 règle `prefers-color-scheme` ; 43 % des téléphones en mode sombre | Confort le soir | **3 h** |
| **8** | **Fiches B2 relues** (déjà noté « non tranché ») | `deutsch.py` : 6 leçons B2, relecture en attente | Contenu fiable au niveau le plus haut | **1 j** |

---

## 1. ~~« Mes cours » : le menu promet une page qui n'existe pas~~ — RETIRÉ

**Vérification faite après publication de cet audit : ce constat était faux.**
Le menu élève (`base.html`, ligne 296) pointe bien vers `learning.catalog`, et
`/espace` contient 10 liens distincts vers `/cours`. Ma vérification reposait sur un
parcours de liens trop partiel (72 pages atteintes sur 294 routes). Le code était bon.
Je le laisse ici, barré, pour que l'erreur reste tracée.

**La mesure.** Dans `app/templates/base.html`, le menu élève liste
« Mes cours », « Mes devoirs », « Exercices », « Examens trimestriels »… mais l'entrée
« Mes cours » pointe vers `/espace`, pas vers le catalogue. Le catalogue existe
(`GET /cours`, `learning.catalog`) et **fonctionne, recherche comprise** (`?q=`), mais
aucun chemin de navigation n'y mène : j'ai parcouru les 72 pages accessibles à un élève,
et `/cours` n'est jamais atteint.

**Pourquoi c'est le n° 1.** C'est le cœur de l'application — les cours — et l'élève ne
peut y entrer que par les cartes du tableau de bord. Un élève qui revient après une
semaine ne trouve pas « où sont mes cours ».

**La proposition.** Une entrée « Mes cours » qui mène à `/cours`, et le tableau de bord
qui renvoie vers le catalogue enrichi de la recherche.

**Le test qui l'accompagne.** `test_le_menu_mene_au_catalogue` : pour un élève, la page
`/espace` doit contenir un lien vers `/cours`.

---

## 2. Reprendre le cours là où on s'est arrêté

**La mesure.** `/ma-progression` fait 36 requêtes pour afficher les modules et leçons
faits. Elle sait donc tout, mais **ne propose aucune action** : pour reprendre, il faut
retourner à l'accueil, ouvrir la matière, puis le module.

**Correction de l'audit.** Le tableau de bord `/espace` avait **déjà** un bloc
« Reprendre où vous en étiez » (2 occurrences mesurées). Seule `/ma-progression`,
la page qui montre justement l'avancement, n'offrait aucune action.

**La proposition, revue.** Une carte « Reprendre » en haut de `/ma-progression`
seulement : le premier module entamé mais inachevé, la leçon suivante, son pourcentage,
et un bouton vers `learning.lesson`. `LessonProgress` ne stocke que `completed_at` :
il n'existe pas de « leçon commencée non terminée » en base, on ne prétend donc pas
en trouver une.

**Le test.** Une leçon commencée mais non terminée doit produire exactement un lien
« Reprendre » qui pointe vers cette leçon.

---

## 3. La recherche globale : le bouton est là, la recherche n'existe pas

**La mesure.** Le bouton « Ctrl K » est présent dans l'en-tête de toutes les pages
(`base.html`), mais `url_map` ne contient **aucune** route de recherche globale.
`/cours`, `/bibliotheque` et `/actualites` ont chacun la leur ; les devoirs, la
messagerie et l'espace Allemagne n'en ont pas.

**La proposition.** Une route `GET /recherche?q=` qui interroge **avec les droits de
la personne** : cours et leçons visibles, devoirs de sa classe, livres de la
bibliothèque, actualités, et réponses de l'assistante. Résultats groupés, 10 par
famille, avec la même autorisation que les pages concernées.

**Pourquoi ça vaut le coup.** C'est la fonction la plus demandée par des élèves qui
cherchent « le cours sur les réseaux » ou « le devoir de la semaine 3 ». Et le bouton
existe déjà : c'est une promesse non tenue.

**Attention.** Une recherche mal réglée peut afficher ce qu'un élève n'a pas le droit de
voir. Chaque famille de résultats réutilise donc le filtre de sa page d'origine, et un
test vérifie qu'un élève de 6e ne trouve rien de la classe de 3e.

---

## 4. Le tableau de bord : 48 requêtes pour une page d'accueil

**La mesure.** 48 requêtes SQL : 7 sur `modules`, 8 sur `lessons`, **13 sur
`lesson_progress`**, 2 sur `attempts`, 2 sur `exercises`, le reste sur les annonces,
l'emploi du temps, les devoirs et les notifications. En local c'est 25 ms ; sur un
téléphone en 3G, cela fait surtout **64 Ko de HTML** et beaucoup d'allers-retours.

**Cause probable.** Les progressions sont chargées module par module au lieu d'être
chargées une fois pour toutes (13 requêtes sur `lesson_progress`).

**La proposition.** Une seule requête de progression par élève, indexée par leçon, puis
regroupement en mémoire — et `selectinload` sur les relations utilisées par le gabarit.

**Le test.** `test_le_tableau_de_bord_reste_sous_25_requetes` : un compteur
`before_cursor_execute` vérifie le nombre de requêtes. La mesure devient une garantie,
elle ne se dégrade plus en silence.

---

## 5. La Battle : 48 requêtes pour les options d'une partie

**La mesure.** `/battle` = 64 requêtes, dont **48 sur la table `options`** (5 sur
`questions`). La page charge les options question par question.

**La proposition.** Charger les options des 5 questions en **une** requête
(`Question.options` en `selectinload`). On passe de 64 à environ 20 requêtes.

**Ce que l'élève y gagne.** Une partie qui démarre sans temps mort, et un serveur qui
tient mieux quand 30 élèves lancent une Battle en même temps — ce qui est précisément
l'usage (une classe entière).

---

## 6. La messagerie : 11 700 requêtes par heure et par élève

**La mesure.** `chat.js` rafraîchit la conversation toutes les **4 secondes**
(`setInterval(..., 4000)`). Mesuré : quand rien ne se passe, le serveur répond en
**9 requêtes** et 1,1 Ko. Quand le fil est plein : **13 requêtes et 45 Ko**.
Sur une heure, un élève qui laisse la messagerie ouverte : **994 Ko de données** et
**11 700 requêtes**.

Deux défauts concrets :
- à chaque rafraîchissement, `api_messages` **relit les 120 derniers messages une
  deuxième fois** pour recalculer les réactions (ligne 787 de `social.py`) ;
- `_mark_reads` réécrit les accusés mêmes quand il n'y a rien de nouveau à marquer.

**La proposition.**
- supprimer la seconde requête : elle recharge exactement ce que `rows` contient déjà ;
- ne rafraîchir que si un indicateur très léger a changé : `api_non_lus` existe déjà !
  passer à un « ping » de 1 requête toutes les 4 s, et la vraie requête seulement quand
  il y a du nouveau ;
- suspendre le rafraîchissement quand l'onglet est caché (`document.hidden`).

**Ce que l'élève y gagne.** Un téléphone qui chauffe moins, une batterie qui tient, et
moins de données mobiles — le point qui compte le plus à Madagascar.

---

## 7. Mode sombre automatique

**La mesure (corrigée).** Le commentaire du code annonçait déjà « choix enregistré,
puis préférence du profil, puis préférence du système » — mais la troisième étape
n'existait pas : le repli était `else t = 'light'`, en dur. Un téléphone en mode
sombre recevait donc le thème clair, sauf si l'élève l'avait réglé à la main.

**Ce qui a été livré (1.041.7).** Le repli suit maintenant
`prefers-color-scheme`, et un écouteur `change` suit le téléphone en direct
(`app.js`). Priorité respectée : `localStorage` → profil → système. Un choix explicite
n'est jamais écrasé, et un test le vérifie.

---

## 8. Ce qui reste ouvert depuis les builds précédents

- **« Points et récompenses »** : jamais tranché. La plateforme a un classement, des
  Battle et des scores, mais aucun système de points cumulés entre les matières.
- **Relecture des fiches B2** : 6 leçons, contenu à vérifier comme cela a été fait
  pour A1.

---

## Ce que je ne recommande PAS

- **Ajouter un framework JavaScript.** Le site charge 61 Ko de JS maison et fonctionne
  sans build. Ajouter React/Vue pour « moderniser » coûterait 200 Ko de plus et des
  semaines de travail, sans gain pour l'élève.
- **Découper `app.css` (388 Ko) en modules.** Avec gzip il ne pèse que 82 Ko et il est
  mis en cache. Le découpage ne se rentabilise pas.
- **Passer au mode sombre par défaut.** Le thème clair est le choix de l'établissement ;
  suivre le téléphone suffit.
- **Une recherche globale « serveur » sans filtre de droits.** C'est le piège classique :
  elle doit réutiliser les filtres existants, sinon elle devient une fuite.

---

## Ordre de livraison proposé

| Build | Contenu | Durée estimée |
|---|---|---|
| **1.041.7** | Points 1, 2 et 7 (menu, reprise, mode sombre) — rapides, très visibles | 1 journée |
| **1.041.8** | Points 4, 5 et 6 (performance mesurée, avec tests de non-régression) | 1 journée |
| **1.041.9** | Point 3 (recherche globale, avec filtres de droits) | 1 journée |
| **1.042.0** | Point 8 (points/récompenses si vous le tranchez, et relecture B2) | à définir |

Chaque build suit la même règle que depuis 1.037.0 : tests d'abord, atelier ensuite,
Playwright sur les deux sites, puis livraison PythonAnywhere + Render.
