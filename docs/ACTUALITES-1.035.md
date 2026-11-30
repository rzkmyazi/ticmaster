# Actualités — build 1.035.0

**TIC MASTER · V3.6 build 1.035.0 · Aupairworld MADA**

Demande du fondateur (15/11/2026) :

> « Faites des réglages et mettre à jour l'onglet Actualités du site… Et je veux
>   que c'est pas tu modifie quelque chose : quand j'ouvre le site c'est pas la
>   Dashboard qui s'ouvre en premier, mais l'actualité »

---

## 1. L'actualité s'ouvre en premier

Quatre portes d'entrée existaient ; **toutes** menaient au tableau de bord.
Elles mènent maintenant à `/actualites` :

| Porte d'entrée | Avant | Après |
|---|---|---|
| `/` (adresse du site), déjà connecté | `admin.dashboard` / `user.dashboard` | **`/actualites`** |
| Connexion réussie | ⤷ page de bienvenue → tableau de bord | ⤷ bienvenue → **`/actualites`** |
| `/auth/connexion`, déjà connecté | `user.dashboard` | **`/actualites`** |
| Bouton « Continuer » de l'affiche | tableau de bord du rôle | **`/actualites`** |

Fichiers : `app/blueprints/public.py`, `app/blueprints/auth.py`,
`app/blueprints/bienvenue.py`.

**Rien n'a été fermé** : le tableau de bord reste à un clic dans le menu de
chaque espace (`/espace`, `/admin/`), et un `?next=` explicite — un lien profond
reçu par message — est toujours respecté tel quel.

## 2. Le fil devient plus vivant

### 2.1 Bande « À la une » (téléphone et tablette)

Sur ordinateur, la colonne de droite montre déjà les annonces officielles et les
publications qui marchent. Sur téléphone cette colonne est repliée : la bande
**À la une** la remplace en haut du fil, avec un raccourci « Tout voir » qui
ouvre la feuille complète. Elle n'affiche que du contenu réel (annonces
épinglées et publications comptant des réactions ou des commentaires).

### 2.2 Écrire plus vite

- **Compteur de caractères** (0 / 4000) sous la zone de rédaction, en ambre
  au-delà de 90 % ;
- **Ctrl + Entrée** (⌘ + Entrée sur Mac) publie sans quitter le clavier ;
- **Coller** une image depuis le presse-papiers l'ajoute à la publication ;
- **Glisser-déposer** une photo, une vidéo ou un document sur la fenêtre de
  rédaction affiche une zone « Déposez ici » et les ajoute.

### 2.3 Fluidité sur téléphone

- Stories compactées de 168 px à 126 px : le composeur remonte de 42 px ;
- `content-visibility: auto` sur les cartes hors écran : le navigateur ne
  dessine que ce qui est visible (téléphone modeste) ;
- aucun changement de comportement, aucune fonction retirée.

## 3. Défaut trouvé et corrigé pendant les tests

`/actualites/api/fil` — appelée par le défilement infini — rendait le fragment
`_posts.html` **seul**. Quand la page était vide ou qu'une recherche ne donnait
aucun résultat, le bloc « Le fil est encore calme » utilisait l'icône `icon(…)`
qui n'était pas importée : **erreur 500**. L'import est désormais fait dans le
fragment lui-même. Deux tests le protègent.

## 4. Annonce officielle publiée

Publiée le 15/11/2026 par le compte `admin.demo`, **épinglée**, sur les deux
sites (Render id 14, PythonAnywhere id 156) :

> **Bienvenue sur les Actualités de TIC MASTER**
> Cet espace rassemble toute la communauté : le fondateur, les professeurs et
> les élèves.
> Publiez un cours, une découverte, une question ou une photo de votre meilleur
> travail ; réagissez, commentez, partagez.
> Trois règles simples : restez courtois, citez vos sources, et ne partagez
> aucune information personnelle.
> *Apprendre • Progresser • Réussir — Aupairworld MADA*

Le fil n'est donc plus vide, et l'annonce apparaît dans le filtre « Annonces »
comme dans la bande « À la une ».

## 5. Tests

| Contrôle | Résultat |
|---|---|
| `pytest tests` | **983 réussis, 1 ignoré** |
| Nouvelle suite `tests/test_v1035_actualites.py` | **14 tests** (entrée du site, tableau de bord toujours joignable, bande À la une, compteur, glisser-déposer, aucune fonction perdue) |
| `tests/test_v45_bienvenue.py` | **32 tests** adaptés à la nouvelle destination |
| Navigateur réel 1440 · 820 · 390 · 360 px | 0 px de débordement, 0 erreur JavaScript, une seule barre de navigation |
| Ctrl + Entrée en direct | compteur « 28 / 4000 », publication créée |
| Erreurs JavaScript | aucune |

## 6. Déploiement

| Étape | Résultat |
|---|---|
| Archive | `ticmaster-v36b46.tar.gz` — 13 312 458 o, 415 entrées, aucun secret |
| PythonAnywhere | 11 fichiers poussés, `reload` OK, `/sante` = **1.035.0** |
| Render | déploiement `dep-dbsunhs9v7es73bnbhm0` → **live en 90 s**, `/sante` = **1.035.0** |
| Vérifié en production | `/` → `/actualites`, « Continuer » → `/actualites`, annonce épinglée visible, 0 erreur JS |

## 7. Incident de séance (sans impact sur la production)

Pendant la séance, deux commandes de contrôle (`tools/verifier_arbre.py
--reparer`) ont **réaligné le dossier local sur PythonAnywhere** : 126 fichiers
du workspace ont été remplacés par leur version serveur, qui est la même
livraison. Aucun fichier de production n'a été touché, aucun test n'a échoué
après le réalignement (983 réussis). Les correctifs 1.034.0 ont été vérifiés
présents dans l'arbre (`deja_en_discussion`, `dessinerPastille`) avant de
poursuivre.

## 8. Reste à faire (proposé, non commencé)

- Traiter les signalements et les blocages depuis la page **Gestion des
  actualités** (déjà en place, à éprouver en conditions réelles) ;
- notifications de fil en temps réel plutôt que toutes les 20 s.
