# Phase « Toutes les sessions » — build 1.027.0

**Date** : 12 novembre 2026 · **Version** : V3.6 build 1.027.0
**Nom** : *Toutes les sessions : accords justes, contrastes lisibles, le travail du prof à un pouce*

Cette phase applique aux **quatre sessions** (visiteur, élève, professeur, super admin)
la qualité déjà obtenue sur l'espace élève en 1.026.0. Rien n'a été reconstruit : chaque
point part de l'existant, le corrige et le vérifie au rendu réel.

---

## 1. Accords justes (P1)

* Un filtre Jinja unique, `accord(nombre)`, renvoie `"s"` au-delà de un et `""` sinon
  (`0` reste au singulier : « 0 module », pas « 0 modules »).
* **Zéro** « (s) » ou « (x) » mécanique dans `app/templates/` — vérifié par le test
  `test_accords_justes_partout` et par un parcours de 116 pages.
* Exemples rendus : « 11 leçons », « 1 copie à noter », « 0 exercice », « 4 comptes
  créés ces 7 jours », « 1 session ouverte ».

## 2. Contrastes lisibles (P2) — le texte seulement

Jetons ajoutés en fin de `app.css` (§46 et §46.2) :

| Élément | Avant | Après |
|---|---|---|
| Texte secondaire (devoirs, emploi du temps, hints) | `#94a3b8` (3:1) | `--muted #665c50` (5,9:1) |
| Accent orange sur crème | `#f97316` (2,9:1) | `--texte-accent #a34d07` (5,1:1) |
| Ambre des échéances proches | `#f59e0b` | `--texte-ambre #92400e` |
| Compteurs verts | `#34d399` | `#065f46` |
| `.req`, pastilles neutres, `.steps-num`, `.brand-name`, `.back-link` | sous AA | ≥ 4,5:1 |

**Aplats, dégradés, boutons et icônes : inchangés.** La peau crème/mandarine est conservée.

## 3. Cibles tactiles (P3)

* `.cat-tag-x` (croix de suppression d'une catégorie) : 18 px → **24 px**, icône toujours
  12 px (aucune surcharge visuelle).
* Liens isolés (`.back-link`, `.brand`, `.brand-name`, `.steps-num`, actions de tableaux) :
  `min-height: 24px` en `inline-flex`.
* Mesure Playwright : **0 cible < 24 px** sur `/admin/modules`, `/admin/utilisateurs`,
  `/decouvrir`, `/devoirs`, `/emploi-du-temps` aux largeurs 390 et 1440 px.

## 4. Barre mobile du personnel (P4)

| Rôle | Onglets |
|---|---|
| Élève (inchangé) | Accueil · Cours · **Devoirs** · Exercices · **Plus** |
| Professeur | Accueil · Élèves · **Devoirs** · Cours · **Plus** |
| Fondateur | Accueil · Élèves · Admins · **Devoirs** · **Plus** |

* L'onglet **Devoirs** porte une **pastille** alimentée par `copies_a_noter(user)` :
  uniquement les rendus réellement déposés, non notés, que cette personne **peut noter**
  (propriétaire du cours ou fondateur — règle `peut_noter`). `0` pour un élève.
* La feuille **« Mon espace de travail »** (personnel) rassemble : Notes, Bulletins*,
  Cours, Annonces, Emploi du temps, Messages, En ligne, Statistiques, Battles*, Activités*,
  Journal*, Paramètres*, Mon profil — `*` réservé au fondateur. **Une seule** déconnexion.
* Aucune destination n'est perdue : Messages et Profil quittent la barre mais restent
  dans la feuille.

## 5. Poste de pilotage du fondateur (P5)

`/tableau-de-bord-creatif` ne montre plus au personnel les blocs d'élève (XP, niveau,
série, défi, efficacité d'apprentissage) qui affichaient « 0 % » et « 1 jour » sans
signification. À la place, des **faits enregistrés en base** :

| Indicateur | Source |
|---|---|
| Élèves / professeurs / administrateurs | `users.role` |
| En ligne | `users.last_seen_at` < seuil de présence |
| Copies à noter | `assignment_submissions.score IS NULL` filtré par `peut_noter` |
| Sessions ouvertes | `auth_sessions` non révoquées **et** non expirées |
| Cours / leçons / exercices / annonces | contenus publiés (restreints à ses cours pour un professeur, via `modules.created_by`) |
| Comptes créés ces 7 jours | `users.created_at`, **fondateur seul** |
| Derniers comptes créés | 5 plus récents, **fondateur seul** |
| Derniers rendus à corriger | 6 plus récents du périmètre du professeur |

La navigation latérale de l'écran créatif devient, pour le personnel : Tableau de bord ·
Cours · Devoirs · Bibliothèque · Emploi du temps · Statistiques · Notes des élèves
(au lieu de « Mes cours / Ma progression / Résultats », vocabulaire d'élève).
La **vue de l'élève est strictement inchangée**.

## 6. Vérifications

* `pytest tests` : **867 tests**, 0 échec.
* `tools/verify.py` : contrôles 1.027.0 ajoutés (barre du personnel, feuille, poste de
  pilotage, absence de « (s) »).
* Playwright (Chromium, 390 et 1440 px) : 0 px de débordement sur les 6 vues créatives,
  pastille présente sur « Devoirs », feuille ouverte avec 14 liens (fondateur) / 9 (prof),
  une seule déconnexion.
* Aucun fichier, aucune table, aucun compte, aucune fonctionnalité supprimés.
