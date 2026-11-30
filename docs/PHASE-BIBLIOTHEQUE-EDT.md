# Bibliothèque numérique + Emploi du temps — build 1.009.0

**Date** : 9 novembre 2026 · **Version** : V3.6 (figée) · **Build** : **1.009.0**
**Commit** : `1986c31` · **Suite de tests** : **686 passed in 313 s**

Vous avez demandé d'ajouter « toutes les informations demandées, comme la
bibliothèque ». Deux modules du plan sont donc livrés ici : la **bibliothèque
numérique** (P3) et l'**emploi du temps** (P2), dans cet ordre d'utilité pour
les élèves. Rien n'a été retiré, aucune table existante n'a été modifiée :
deux nouvelles tables seulement, créées automatiquement au démarrage
(`create_all`, idempotent — aucune migration manuelle).

---

## 1. BIBLIOTHÈQUE NUMÉRIQUE

### Ce que voit l'élève — `/bibliotheque`

- catalogue en cartes colorées par type (PDF, fiche, image, vidéo, audio, lien) ;
- recherche plein texte (titre, description, étiquettes) ;
- filtres **matière**, **type**, **niveau** et tri (récentes / A→Z / plus consultées) ;
- fiche détaillée avec matière, cours rattaché, niveau, taille, nombre de
  téléchargements réels, étiquettes et aperçu pour les images ;
- bouton de téléchargement et, pour les liens, ouverture dans un nouvel onglet.

### Ce que fait le professeur — `/admin/bibliotheque`

- dépôt d'un **fichier** (25 Mo maximum) **ou** enregistrement d'un **lien** ;
- formulaire : titre, description, type, matière, cours, niveau, étiquettes ;
- enregistrement en **brouillon** ou publication immédiate ;
- publication / dépublication à tout moment (la fiche et le fichier restent) ;
- remplacement du fichier sans perdre la fiche ;
- **inventaire CSV** exportable ;
- suppression **réservée au fondateur** — un professeur dépublic, il ne supprime pas.

### Sécurité — les points vérifiés par les tests

| Risque | Réponse appliquée |
|---|---|
| Fichier piégé (SVG, HTML, JS) | Formats **refusés à l'envoi** : liste blanche stricte (PDF, Office, texte, EPUB, images, vidéo, audio, zip) |
| Fichier servi publiquement | Aucun accès statique : route `/bibliotheque/<id>/fichier` qui **vérifie les droits** puis sert **en pièce jointe** |
| Lien `javascript:` | Adresses limitées à **http/https** avec domaine, contrôle serveur |
| Brouillon visible par les élèves | Filtré en base ; une fiche non publiée renvoie **403** même avec son identifiant |
| Brouillon d'un collègue | Un professeur ne voit que **ses** brouillons ; le fondateur voit tout |
| Compteur inventé | `downloads` augmenté **uniquement** quand le fichier est réellement servi |

## 2. EMPLOI DU TEMPS

### Élève — `/emploi-du-temps`

- semaine complète (lundi → samedi, dimanche si utilisé), une colonne par jour ;
- chaque créneau : horaire, cours, matière, salle, niveau, note éventuelle,
  lien direct vers le cours ;
- **prochain cours** résumé en tête de page ;
- bouton **« Ajouter à mon agenda (.ics) »** : fichier iCalendar réel, avec
  récurrence hebdomadaire (`RRULE:FREQ=WEEKLY`), importable dans Google Agenda,
  Outlook ou le calendrier Android.

### Professeur — `/admin/emploi-du-temps`

- création d'un créneau : cours, jour, début, fin, niveau, salle, note ;
- **chevauchement refusé côté serveur** : impossible de placer deux cours sur
  la même plage horaire pour le même niveau (message explicite, capture jointe) ;
- bornes saines : 06h00 → 22h00, 4 heures maximum par créneau ;
- suppression d'un créneau (le professeur ne peut supprimer que sur ses cours) ;
- exports **CSV** et **.ics**.

L'élève ne voit que les créneaux de **son niveau** et ceux ouverts à tous : un
élève de 6ème ne reçoit jamais l'emploi du temps de Terminale.

## 3. Navigation

Ajoutée dans la barre latérale des trois rôles, avec surlignage de la page
courante :

| Rôle | Entrées ajoutées |
|---|---|
| Élève | **Bibliothèque**, **Emploi du temps** |
| Professeur | **Bibliothèque (gestion)**, **Emploi du temps** |
| Fondateur | **Bibliothèque**, **Emploi du temps** |

La vue créative (build 1.008.0) pointe désormais aussi vers ces deux pages.

## 4. Contrôles effectués

| Contrôle | Résultat |
|---|---|
| Tests dédiés bibliothèque | **14 passed** |
| Tests dédiés emploi du temps | **9 passed** |
| Suite complète | **686 passed** en 5 min 13 s |
| `/bibliotheque`, `/emploi-du-temps` en navigateur | **200**, 0 erreur console |
| Débordement horizontal 1440 px et 390 px | **0 px** sur les deux pages |
| Dépôt réel d'un PDF par le formulaire | publié, visible élève, téléchargé en `attachment`, compteur à 1 |
| Double réservation d'un créneau | **refusée**, message « occupe déjà Lundi de 08h00 à 10h00 » |
| Élève face à `/admin/bibliotheque` et `/admin/emploi-du-temps` | **403** |

Captures : `apercu-bibliotheque-desktop.png`, `apercu-bibliotheque-mobile.png`,
`apercu-emploi-desktop.png`, `apercu-emploi-mobile.png`,
`apercu-admin-edt.png`, `apercu-admin-edt-refus.png`.

## 5. Deux tests anciens ajustés (et pourquoi)

1. `test_v36b2_actualites.py` figeait le build en `1.005.x` : il accepte
   désormais tout build ≥ 1.005.2 au format `X.Y.Z` (règle « V3.6 figée, seul
   le build monte »).
2. `test_v29_capture.py` vérifiait l'absence de la chaîne `"9.0"` dans le
   bulletin ; le numéro de build `v=1.009.0` contient lui-même `9.0`. Le test
   neutralise maintenant la version avant la recherche — la vérification de
   confidentialité (aucune note de camarade) reste identique.

## 6. Toujours en attente de votre décision

| Point | État |
|---|---|
| **Mise en production** | **Non déployé.** Devoirs (1.007.0), style créatif (1.008.0), bibliothèque et emploi du temps (1.009.0) attendent un seul feu vert pour Render + PythonAnywhere |
| Base PostgreSQL Render | **expire le 27/11/2026** — destination des données à décider |
| Notifications intelligentes (P4) | non commencées |
| Rotation du mot de passe fondateur, comptes `sess.*` | en attente |

## 7. Jeu de démonstration local

`tools/demo_creatif.py` (build 1.008.0) et les exemples ajoutés à la base
SQLite **de développement** servent uniquement aux essais visuels : quatre
ressources de bibliothèque et cinq créneaux. Ils ne sont **jamais** appelés par
l'application ; la production ne contient aucune de ces lignes.
