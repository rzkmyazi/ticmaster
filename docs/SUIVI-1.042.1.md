# Build 1.042.1 — « Mon dossier » : le suivi de l'inscription

**Date** : 19 novembre 2026
**Votre demande** : « Enregistrer le téléphone qui a déjà fait une inscription et quand il clique sur créer mon compte, cela affiche (votre compte est en cours de validation), sinon (votre compte ne peut pas être accepté, contacter l'administrateur). »
**Livré sur** : PythonAnywhere **et** Render, tous deux en `/sante` → **1.042.1**.

---

## 1. Ce qui se passe maintenant, dans vos mots

| Situation | Ce que la personne voit |
|---|---|
| Elle a déposé un dossier, il attend votre décision | **« Votre compte est en cours de validation »** |
| Vous avez refusé son dossier | **« Votre compte ne peut pas être accepté »** + « Contactez l'administrateur » + le motif que vous avez écrit + un bouton pour vous écrire |
| Vous avez accepté son dossier | « Votre compte a été accepté » + bouton « Se connecter » |
| Le dossier a été annulé | « Votre dossier a été annulé » + contact de l'administrateur |

**Le déclencheur est exactement celui que vous avez décrit** : la personne clique sur « Créer mon compte » — et au lieu de retrouver un formulaire vide, elle retrouve **son état**. Vérifié dans un vrai navigateur, en production, sur les deux sites.

## 2. Comment le téléphone est « enregistré »

À chaque dépôt, le numéro saisi est retenu dans la session du navigateur. Quand la personne revient et clique sur « Créer mon compte », c'est ce numéro qui est cherché en base, et l'état s'affiche.

**Le numéro est comparé sur ses 7 derniers chiffres**, pour que la personne se reconnaisse quelle que soit sa façon de l'écrire :

| Saisie au dépôt | Saisie au retour | Reconnu ? |
|---|---|---|
| +261 34 12 345 67 | 034 12 345 67 | oui |
| +261 34 12 345 67 | 0341234567 | oui |
| +261 34 12 345 67 | 261341234567 | oui |
| +261 34 12 345 67 | 034-12-345-67 | oui |
| +261 34 12 345 67 | 032 99 99 99 | **non** → « Aucun dossier ne correspond » |

Ces sept variantes sont figées dans les tests.

## 3. La page de suivi — ce qu'elle fait, et ce qu'elle refuse de faire

**Elle contient :**
- le message de l'état, en gros, avec une icône (sablier / croix / coche) ;
- le **numéro de dossier** et la date de dépôt ;
- les informations que la personne a elle-même saisies (nom, téléphone, e-mail, projet, niveau, départ), pour qu'elle se reconnaisse — et un lien **« Ce n'est pas moi »** qui efface le souvenir du numéro ;
- selon l'état : les deux conseils d'attente, ou le bouton de connexion, ou le contact de l'administrateur avec **votre e-mail réel** (celui de la page « À propos » — aucune adresse inventée) ;
- un motif de refus quand vous en avez écrit un.

**Elle refuse de faire :**
- révéler un statut pour un numéro qui ne correspond à aucun dossier — sinon n'importe qui pourrait sonder des numéros pour savoir qui veut partir ;
- montrer le mot de passe temporaire, l'adresse IP ou le nom de l'administrateur qui a décidé ;
- afficher le dossier d'une autre personne : deux dossiers, deux téléphones, deux écrans (testé).

## 4. La recherche libre — pour celui qui a changé de téléphone

`/inscription/suivi` s'ouvre aussi à froid : un champ, « votre numéro de téléphone », et l'état s'affiche. C'est utile à quelqu'un qui consulte depuis un autre appareil. Ce chemin est aussi protégé :

```
numéro inconnu → « Aucun dossier ne correspond à ce numéro. »
```

Un lien **« J'ai déjà déposé : où en est mon dossier ? »** figure désormais sur la page d'inscription, à côté de « Remplir ma demande ».

## 5. Les preuves

| Contrôle | Résultat |
|---|---|
| Suite complète des tests | **1 648 réussis**, 0 échec (9 min 37) |
| Tests dédiés au suivi | **22 réussis** (`tests/test_v10421_suivi.py`) |
| Tests de la 1.042.0 (adaptés) | **45 réussis** |
| Parcours réel local | dépôt → re-clic → `/inscription/suivi` → « Votre compte est en cours de validation » |
| État refusé local | motif affiché + e-mail de l'administrateur + bouton « Écrire à l'administrateur » |
| Production **PythonAnywhere** | dossier créé, re-clic → suivi correct, numéro inconnu → message neutre |
| Production **Render** | idem |
| Dossiers de contrôle laissés en production | **0** (supprimés avec la fonction d'effacement) |
| Non-régression Deutsch (PA `apprenant`, Render `eleve`) | 6 pages × 2 sites + page d'inscription → **0 problème, 0 erreur JS** |
| Archive de livraison | `v36b69.tar.gz` — 14 722 208 o, 522 entrées, **0 secret** |
| PythonAnywhere | reload 200, `/sante` → **1.042.1** |
| Render | live en 66 s, `/sante` → **1.042.1** |

**Aperçus** : `/home/user/apercus/prod_1.042.1/` — suivi « en attente » sur téléphone, suivi « refusé » sur téléphone, suivi en production sur les deux sites, recherche avec numéro inconnu.

## 6. Un incident à vous signaler, et ce que j'en ai fait

Pendant ce build, le dossier de travail de la plateforme s'est retrouvé **partiellement vidé** (112 fichiers manquants, dont le script de libération et la feuille de style du formulaire). Ce n'est pas venu de votre site : les deux sites en production sont restés en ligne et corrects tout du long.

Je l'ai réparé **sans reconstruire à zéro** : l'archive de production `v36b68` (que j'avais publiée) a servi de référence, et je n'ai restauré que les fichiers manquants ou tronqués. **Tout ce qui était livré a été retrouvé à l'identique, et les 1 648 tests le confirment.**

Deux conséquences concrètes :
- un défaut d'affichage a été trouvé et corrigé au passage : la page de suivi n'avait plus de marges latérales (le texte touchait les bords sur téléphone) ;
- le script de libération avait perdu sa permission d'exécution, ce qu'un test a immédiatement signalé.

## 7. Ce qui reste à décider

1. **Le refus et le silence** : aujourd'hui, une personne refusée l'apprend **seulement si elle revient sur la page** (ou si vous l'appelez). Voulez-vous que je branche l'e-mail automatique à la décision ? La plateforme sait envoyer des e-mails (`app/mailer.py`), mais il faut un compte d'envoi — dites-moi.
2. **Le modèle d'inscription** : validation par vous (livrée) ou ouverture immédiate du compte ? *(je recommande ce qui est livré)*
3. Demandes en attente : **recherche globale Ctrl+K**, et la **proposition points/récompenses** (à valider avant tout code).
4. **Archives PythonAnywhere** : le quota se remplit (72 archives désormais). Trois options vous ont été proposées ; aucune n'est appliquée sans votre accord.
