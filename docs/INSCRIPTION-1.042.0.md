# Build 1.042.0 — « Créer un compte » pour ceux qui veulent aller en Allemagne

**Date** : 18 novembre 2026
**Demande du fondateur** : « Ajouter un boutons crée un compte pour les personnes qui veulent aller en Allemagne (cours Allemagne)… En ajoutant toutes les informations possibles. »
**Livré sur** : PythonAnywhere **et** Render, tous deux en `/sante` → **1.042.0**.

---

## 1. La décision, à valider si elle ne vous convient pas

Vous avez demandé un bouton « créer un compte ». Je l'ai livré — mais **il ne crée pas le compte tout seul**.

Ce que fait le bouton : il ouvre un formulaire de **22 informations**. La personne l'envoie, reçoit un **numéro de dossier** (`AA-2026-0001`), et son dossier attend. Vous (ou un administrateur) le lisez, puis vous cliquez sur **« Approuver et créer le compte »** : c'est à ce moment-là, et seulement à ce moment-là, que le compte élève Deutsch est créé — avec un mot de passe temporaire que vous transmettez.

**Pourquoi je n'ai pas fait autrement**, malgré votre consigne « ne rien créer sans accord » :

1. Une page publique qui créerait des comptes serait une porte ouverte dans l'intranet : n'importe qui pourrait voir les cours, les élèves, les notes.
2. Vous m'avez dit « ne rien créer sans accord ». Ici, c'est vous qui accordez.
3. Un dossier mal rempli se corrige avant de créer un compte, pas après.

**Si vous préférez l'ouverture immédiate** (compte créé dès l'envoi, sans votre passage), dites-le : c'est un réglage d'une heure, pas une reconstruction.

---

## 2. Ce que voit la personne

### Le bouton, à trois endroits

| Où | Quoi |
|---|---|
| **Page de connexion** (l'accueil du site) | Sous le formulaire : « Pas encore de compte ? » → **« Créer mon compte — Aller en Allemagne »** |
| **Barre de navigation** publique | Entrée **« Aller en Allemagne 🇩🇪 »** (onglet actif sur la page) |
| **Menu mobile** | « Créer mon compte 🇩🇪 », avec Accueil, Découvrir, À propos |

### La page `/inscription` — ce qu'elle contient

**En haut, sans compte, avant même de remplir** : les six repères du visa Au Pair, sourcés de la fiche de l'ambassade d'Allemagne à Antananarivo (relevés mars et octobre 2026) :

- **18–26 ans** à la date de départ
- **6–12 mois** de séjour, dépôt au plus tôt **6 mois** avant
- **A1** d'allemand minimum
- **15 pièces** au dossier visa
- **75 €** de frais, en espèces, montant exact en ariary
- **8–12 semaines** de traitement, rendez-vous à réserver près d'un an à l'avance

**Les 22 informations**, en quatre sections :

| Section | Champs |
|---|---|
| **Toi** | nom complet, e-mail, téléphone (WhatsApp), ville, pays, date de naissance, genre |
| **Ton projet en Allemagne** | niveau d'allemand, niveau d'études, expérience avec les enfants, projet (Au Pair / Ausbildung / travail / études / à conseiller), quand partir, durée souhaitée |
| **Ton dossier aujourd'hui** | démarches déjà engagées, famille trouvée, langues parlées, permis de conduire, diplôme, disponibilité |
| **Ta motivation** | pourquoi l'Allemagne (80 caractères minimum), comment nous avez connus, accord pour le traitement des données |

**Ce qui est vérifié avant d'accepter un dossier** :

- l'e-mail a une forme valide, le téléphone a au moins 9 chiffres ;
- moins de **16 ans** → refusé, avec des mots qui ne blessent pas ;
- plus de **30 ans avec un projet Au Pair** → refusé **avec une orientation** : « le visa Au Pair s'arrête à 26 ans ; à votre âge, l'Ausbildung ou la Chancenkarte sont les bonnes voies » ;
- motivation de moins de **80 caractères** → refusée en disant combien il en manque ;
- une valeur de liste trafiquée dans la requête → refusée (le serveur contrôle, pas seulement le navigateur).

**Anti-abus** : 5 dépôts par heure et par adresse IP ; un champ invisible que seuls les robots remplissent ; un même e-mail ne crée pas deux dossiers.

### Après l'envoi

Une page de confirmation avec :

- le **numéro de dossier** en grand (`AA-2026-0003`), la date de dépôt ;
- les **trois étapes suivantes**, avec le téléphone et l'e-mail que la personne a saisis ;
- deux conseils concrets pour l'attente (passeport valide ≥ 6 mois après le retour, acte de naissance) ;
- la phrase qui compte : « **elle ne crée pas encore de compte, c'est normal et c'est voulu** ».

---

## 3. Ce que vous voyez, vous

### Nouveau menu : « Demandes d'inscription 🇩🇪 »

Dans la barre latérale de l'administration, avec **le nombre en attente** en pastille (calculé, jamais saisi).

### La file d'attente

Quatre compteurs — en attente, approuvées, refusées, total — et un filtre par statut. Pour chaque dossier : référence, nom, ville, âge, projet, niveau, échéance, date de dépôt.

### Le dossier complet

**Toutes** les 22 réponses, dans l'ordre du formulaire, plus la date de dépôt et l'adresse IP. Un champ vide affiche « non renseigné » — rien n'est inventé.

### Deux décisions, pas une troisième

- **Approuver** → le compte élève Deutsch est créé : identifiant dérivé de l'e-mail (sans accents, unique), niveau repris du dossier (A1 par défaut si hors barème), **mot de passe temporaire affiché une seule fois**, à changer à la première connexion. Quitter la page = le mot de passe n'est plus récupérable.
- **Refuser** → **motif obligatoire**, au moins 10 caractères. Il est enregistré, signé de votre nom et daté. La personne a le droit de le connaître.
- **Effacer définitivement** (super administrateur seulement) → droit à l'effacement. Refusé si le dossier a créé un compte : on ne perd pas le lien entre les deux.

Une décision déjà prise **ne peut pas être réécrite** : l'historique reste lisible. Chaque décision est inscrite au **journal d'audit**.

---

## 4. Ce que j'ai corrigé en chemin (trouvé à l'œil, dans un vrai navigateur)

Ces trois défauts ne se voyaient pas dans les tests automatiques :

1. **Le bouton sortait de l'écran sur téléphone.** À 390 px de large, l'arrivée de « Aller en Allemagne » dans la barre poussait « Se connecter » à 504 px — invisible et intouchable. Corrigé : menu déroulant ☰ sur téléphone, libellé réduit au drapeau, et vérifié de 320 à 1280 px.
2. **Un paragraphe blanc sur fond blanc** sur la page de confirmation : l'introduction était invisible. Corrigé.
3. **Le bouton chevauchait le lien « Découvrir la plateforme »** sur les petits téléphones (360×640). Corrigé, et la photographie de fond ne laisse plus de morceau coupé.

Deux tests de régression ont été ajoutés pour que ces défauts ne reviennent pas.

---

## 5. Les preuves

| Contrôle | Résultat |
|---|---|
| Suite complète des tests | **1 621 réussis, 1 ignoré**, en 12 min 52 |
| Tests dédiés à la fonctionnalité | **45 réussis** (`tests/test_v10420_inscription.py`) |
| Formulaire rendu | **22 champs, 4 sections**, tous présents dans le HTML |
| Compte créé à la soumission | **0** (vérifié en base) |
| Compte créé à l'approbation | **1**, rôle `deutsch`, mot de passe à changer |
| Mot de passe temporaire réaffiché | **non** (une seule fois) |
| Parcours réel en navigateur, local | dossier `AA-2026-0004` → confirmation, **0 problème, 0 erreur JS** |
| Parcours réel en production (PA) | dossier `AA-2026-0002` → confirmation, **0 problème** |
| Dossier de test en production | **supprimé** via la fonction d'effacement (aucune donnée fictive) |
| File d'attente en production | **0 dossier**, écran vérifié |
| Non-régression Deutsch en production | 7 pages × 2 sites (PA `apprenant`, Render `eleve`) → **0 problème** |
| Archive de livraison | `v36b68.tar.gz` — 14 709 987 o, 519 entrées, **0 secret** |
| PythonAnywhere | reload 200, `/sante` → **1.042.0** |
| Render | live en 60 s, `/sante` → **1.042.0** |

**Aperçus** : `/home/user/apercus/prod_1.042.0/` (accueil 320/360/390/414/768/1440, formulaire aux trois largeurs, confirmation, erreurs, menu ouvert, écran d'administration).

---

## 6. Ce qui reste à décider

1. **Le modèle d'inscription** : validation par vous (livré) ou ouverture immédiate ? *(je recommande ce qui est livré)*
2. **La notification par e-mail** : la plateforme sait envoyer des e-mails (`app/mailer.py`), mais l'envoi n'est pas configuré. Aujourd'hui, la personne n'est prévenue que si vous l'appelez. Je peux brancher un e-mail automatique à la décision — dites-moi, il faut un compte d'envoi.
3. Les deux demandes suivantes, déjà en attente : **recherche globale Ctrl+K**, et la **proposition points/récompenses** (à valider avant tout code).
4. **Archives PythonAnywhere** : 70 archives (~1 Go) occupent le quota. Le prochain build finira par buter. Trois options vous ont été proposées ; aucune n'est appliquée sans votre accord.
