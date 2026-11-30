# Session Élève — rapport technique et plan de correction priorisé

**Date** : 12/11/2026 · **Base auditée** : build **1.025.0** en production
(PythonAnywhere) · compte réel `apprenant` (6ème) · mesures faites dans un
navigateur réel (390 × 844 et 1440 × 900), pas à l'estimation.

**Périmètre** : l'espace Élève uniquement (`/espace`, `/cours`, `/devoirs`,
`/exercices`, `/examens`, `/ma-progression`, `/mon-bulletin`, `/classement`,
`/parametres`, barre d'onglets mobile). **Aucune** modification des dashboards
Professeur et Super Administrateur, aucune migration de base, aucun changement
de rôle ou de permission.

---

## 0. Incident à signaler avant tout

Le workspace a **de nouveau perdu des fichiers** (3ᵉ fois) : `app/blueprints/devoirs.py`,
`bibliotheque.py`, `emploi_du_temps.py`, `app/static/css/login-photo.css`,
`app/templates/devoirs/` — entre autres — avaient disparu, et `app/version.py`
était revenu à `1.024.1`. Le dépôt a été **restauré intégralement** depuis
l'archive de release `ticmaster-v36b32.tar.gz` (téléchargée depuis
`https://aupairworldmada.pythonanywhere.com`, 365 fichiers, build 1.025.0), les
fichiers `.env` remis en place. **Rien n'est perdu : la version en ligne est
intacte.** Le dossier incomplet a été conservé dans `ticmaster_perdu/` (aucune
suppression).

---

## 1. Ce qui fonctionne déjà bien (à ne pas casser)

| Point | Mesure |
|---|---|
| Servi rapidement | `/espace` : **9 requêtes, 40 Ko, 1,0 s** sur PA ; `/cours` 1,1 s |
| Débordement horizontal | **0 px** sur les 9 pages en 390 px |
| Cibles de la barre mobile | 55 × 52 px — au-dessus du minimum |
| Rôle et redirections | apprenant → `/espace`, jamais `/admin/` (vérifié) |
| Données réelles | progression, matières, résultats, annonces : tout vient de la base |
| Cloche, recherche, thème | présents et fonctionnels |

---

## 2. Défauts constatés, du plus grave au moins grave

### D1 — Messages **faux** affichés à l'élève (gravité : haute)
* « Reprendre où vous en étiez » affiche **« Programme terminé ! Vous avez
  parcouru toutes les leçons disponibles »** avec une coche de réussite…
  alors que l'élève en est à **0 leçon terminée sur 44**.
  Cause : le message est le `{% else %}` de la boucle `continue_list` ; quand
  aucun module n'est *en cours*, il s'affiche même si rien n'est commencé.
* Compteurs au singulier/pluriel erroné : « 0 module(s) validé(s) »,
  « 1 évaluation(s) ». Visible sur `/espace` et `/mon-bulletin`.

### D2 — Le tableau de bord enterre ce qui compte (gravité : haute)
Ordre actuel sur téléphone : progression → matières → **4 cartes de cours
(1094 px)** → résultats → emploi du temps → Battle → Messages → Annonces.
* « Derniers résultats » occupe **353 px** pour afficher… « Aucun résultat »,
  et se retrouve **après** 1 094 px de cours.
* Rien sur le tableau de bord ne mène aux **devoirs**, alors que le module
  existe (`/devoirs`) et que le menu latéral le met en avant. Un élève doit
  ouvrir ☰ → « Mes devoirs ».
* La barre d'onglets mobile comporte **7 onglets** (Accueil, Cours, Exercices,
  Bulletin, Battle, Messages, Profil) : **aucun pour les devoirs**.

### D3 — Page trop longue sans repère (gravité : moyenne)
* `/espace` = **3 629 px** de haut sur un écran de 844 px (4,3 écrans).
* `/cours` = **6 726 px** ; `/ma-progression` = **3 280 px** (6 cartes matières
  + 18 modules dépliés, sans filtre ni repli).

### D4 — Accessibilité : contrastes sous le seuil WCAG 2.2 AA (gravité : haute)
Mesures réelles (le seuil est 4,5:1 pour le texte normal, 3:1 pour le grand texte) :

| Couleur | Ratio mesuré | Seuil | Où |
|---|---|---|---|
| Mandarine `#F97316` | **2,5 – 2,8:1** | 4,5 | eyebrows, onglets actifs (`tab-num`), `podium-points`, `dd-count` |
| Encre douce `#8B7F70` | **3,6 – 3,8:1** | 4,5 | `module-num`, « 0/3 leçons », `hint`, `bulletin-sub`, `catalog-summary` |
| Ambre `#FBBF24` | **1,6:1** | 4,5 | `podium-rank` (rang 1) — quasi illisible |

**34 textes** sous le seuil sur les 9 pages auditées (5 sur `/espace`, 11 sur
`/cours`, 5 sur `/classement`, 4 sur `/examens`, 4 sur `/mon-bulletin`…).
Ces couleurs viennent de la peau créative (`--cr-mandarine`) : la correction
touche **toutes** les pages, pas seulement celles de l'élève — à valider.

### D5 — Cibles tactiles trop courtes (gravité : moyenne)
Liens d'action mesurant **18 px de haut** : « Tout voir → », « Toutes les
matières → », « Tout le catalogue → », « Ouvrir le catalogue → », et la
signature `Aupairworld MADA`. Un lien inline « la messagerie » fait **14 × 17 px**.
Recommandation WCAG 2.2 : **24 × 24 px** minimum.

### D6 — Libellés imprécis ou trompeurs (gravité : moyenne)
* « **Autres cours** » présenté comme une **matière** dans « Avancement par
  matière » — c'est une catégorie fourre-tout, pas une matière.
* « **Modules d'étude** » dans le menu mène au **catalogue des cours** : deux
  entrées pour la même destination, sous deux noms différents.
* Deux fois le même appel à l'action dans la même carte : « Tout voir → » et,
  dans la colonne de droite : ✔ « Ouvrir → » pour l'emploi du temps, « Jouer → »
  pour Battle, « Ouvrir → » pour Messages, « Toutes → » pour les Annonces.
* « **Vue créative** » est proposée à l'élève sans explication de ce qu'elle
  change.

### D7 — Micro-copie et détails (gravité : basse)
* Titre de page : « Bonjour, Apprenant » (prénom seul) alors que la carte
  d'identité affiche « Apprenant Démonstration ».
* `/ma-progression` répète deux fois la même information (cartes matières puis
  liste des 18 modules avec les mêmes chiffres).
* « Moyenne 0 % · 0 évaluation » et « En ligne 1 » occupent deux cartes
  entières de la colonne de droite.

---

## 3. Plan de correction priorisé

### P1 — Vérité et hiérarchie *(rapide, fort impact, sans risque)*
1. Corriger le message « Programme terminé » (ne l'afficher que si
   `done == total` et `total > 0`) ; état vide honnête sinon
   (« Commencez votre premier cours »).
2. Pluriels automatiques (« 1 évaluation », « 0 module validé »).
3. Réordonner le tableau de bord : **prochaine action d'abord** (reprendre le
   cours, devoir à rendre, examen à passer), puis résultats, puis le reste ;
   reléguer les blocs vides en bas ou les masquer.
4. **Ajouter les devoirs** : carte sur le tableau de bord + entrée dans la barre
   mobile (voir P3).

### P2 — Accessibilité WCAG 2.2 AA *(demandée au segment 17, ici ciblée élève)*
5. Corriger les 3 couleurs fautives (mandarine pour le texte, encre douce,
   ambre) en gardant l'identité visuelle : teintes plus foncées **uniquement
   pour le texte**, les aplats et les icônes décoratives restent inchangés.
   Effet de bord assumé : concerne toutes les pages.
6. Porter les liens d'action à **≥ 24 px de haut** (padding vertical).
7. Vérifier au navigateur : chaque texte ≥ 4,5:1 et chaque cible ≥ 24 px.

### P3 — Navigation mobile
8. Ramener la barre à **5 onglets + « Plus »** : Accueil · Cours · Devoirs ·
   Exercices · Plus (Bulletin, Battle, Messages, Profil, Classement).
   Bénéfice : libellés lisibles (aujourd'hui **8,3 px**, tronqués) et devoirs
   accessibles d'un pouce.

### P4 — Densité
9. `/ma-progression` : matières **repliables**, une seule représentation de
   l'avancement (supprimer le doublon).
10. `/cours` : replier les matières, n'ouvrir que la première ; filtres déjà
    présents conservés.

### P5 — Micro-copie
11. « Bonjour {prénom} » cohérent avec la carte d'identité ; libellés
    « Autres cours » → « Autres ressources », « Modules d'étude » → fusion avec
    « Mes cours ».

---

## 4. Ce que je ne toucherai pas sans votre accord explicite

* Les **couleurs de la peau créative** au-delà du texte (P2 change l'aspect de
  toutes les pages).
* La **structure des 7 onglets** si vous préférez la garder telle quelle.
* Les **routes, modèles, permissions et sessions** — aucune migration prévue.
* Les pages **Professeur** et **Super Administrateur**.

## 5. Vérifications prévues à la livraison

Suite complète du dépôt, tests navigateur des 3 rôles, audit contraste/cibles
automatisé, 0 px de débordement de 320 à 1440 px, `verify.py` sur les deux
hôtes, puis mise à jour de **PythonAnywhere et Render**.
