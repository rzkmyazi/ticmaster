# Phase « messagerie créative » — build 1.015.0

**Date de livraison :** 9 novembre 2026
**Version :** V3.6 — build **1.015.0**
**Libellé :** *Messagerie créative — salons en pastilles, mini photos, pastilles de rôle et accusés*

---

## 1. La demande

> « Transformer le contenu de tous les messages dans tous les membres (super admin, administrateur,
> utilisateurs) comme la photo 1, et en gardant le thème de la photo 2. Je veux qu'il y ait des icônes
> et des mini photos, des styles comme celle de la photo 2. »

Autrement dit :

| Apport | Source |
|---|---|
| **Structure** : bandeau de titre avec « En ligne · N », salons en pastilles, colonne « Salons » avec icônes et compteurs, fil de bulles avec mini photo, pastille de rôle, heure, accusés, zone de saisie avec emoji / trombone / envoi rond | photo 1 |
| **Peau** : papier crème, traits d'encre de 2 px, cartes arrondies à ombre pleine, pastilles pastel, titres Baloo 2 | photo 2 (peau créative du build 1.014.0) |

La maquette 1 est bleu-violet sur fond sombre : **ses couleurs n'ont pas été reprises**, seule sa
composition l'a été. C'est la demande explicite (« en gardant le thème de la photo 2 »).

## 2. Ce qui change à l'écran

### Bandeau de titre
Icône dans une pastille pêche, « Message » en Baloo 800, sous-titre « Communiquez avec vos
utilisateurs », et à droite la pilule verte **« En ligne · N »** — un **vrai décompte** des membres
actifs (même fenêtre de présence que les pastilles vertes), suivi du nombre total de membres.

### Salons en pastilles
Barre horizontale : *Salon général*, les messages de classe de l'utilisateur, ses conversations
privées récentes, chacune avec son icône (globe, mégaphone, ou **sa photo**). Le compteur de non-lus
reste affiché. À droite : le champ **Rechercher** et le bouton **Écrire à…** qui ouvre la liste réelle
des contacts joignables (élèves de la classe, professeurs), avec photo, nom et rôle.

### Colonne « Salons »
Cartes à trait d'encre, groupes (« Ma classe », « Messages privés », « En ligne », « hors ligne »,
« Professeurs »), chaque ligne avec icône ou **mini photo**, dernière phrase, heure relative et
compteur de non-lus. Sur téléphone, la colonne redevient la bande horizontale existante.

### Fil de conversation
- **Mini photo** de l'auteur (vraie photo de profil si elle existe, sinon ses initiales) avec
  pastille verte de présence ;
- **nom + pastille de rôle** : 👑 *Super Admin*, 🛡️ *Admin*, ⭐ *Élève* ;
- bulle blanche pour les autres, pêche pour soi, bordée à l'encre ;
- sous la bulle : heure, accusé (Envoyé / Reçu / Lu), bouton de transfert et réactions sur une
  seule ligne ;
- les autocollants, cadeaux, GIF, images et fichiers gardent leur rendu, simplement re-dessiné.

### Zone de saisie
Emoji, trombone « + », champ en pilule, bouton d'envoi rond mandarine. Le nuancier d'emojis **écrit
réellement** dans le champ (pas un décor).

### Supervision du super administrateur (`/admin/messages-utilisateurs`)
Même écriture : mini photo, pastille de rôle de l'auteur, salon nommé en clair (« Salon général »,
« Conversation privée », « Message de classe » — plus de `dm:1:4`), extrait du message dans une
bulle, et pour les messages sans texte, ce qu'ils contiennent réellement : *Photo · nom*, *Pièce
jointe · nom*, *Autocollant*, *Cadeau*.

## 3. Fichiers touchés

| Fichier | Nature |
|---|---|
| `app/static/css/app.css` | nouvelle section **§43** (≈ 480 lignes) + jeton `--cr-mauve` dans les deux thèmes |
| `app/templates/user/messages.html` | restructuration complète (structure de la photo 1), **tous** les identifiants conservés |
| `app/static/js/chat.js` | mini photo, pastille de rôle, recherche de salon, nuancier d'emojis, recentrage limité au mobile |
| `app/blueprints/social.py` | charge utile : `role_label`, `avatar`, `online` ; compteur `en_ligne_total` |
| `app/templates/admin/messages.html` | supervision habillée |
| `app/version.py`, `tools/verify.py` | build 1.015.0 |
| `tests/test_v39_messagerie_creative.py` | **11 tests** |

Rien n'est supprimé : envoi, pièces jointes (10 Mo, effacement après 1 h au-delà de 5 Mo),
autocollants, cadeaux, GIF, messages de classe, réponse privée au professeur, transfert, réactions,
accusés de lecture, supervision et masquage — tout reste branché et testé.

## 4. Vérifications

| Contrôle | Résultat |
|---|---|
| Suite complète | **755 passed** (4 min 02) |
| Nouveaux tests | **11 passed** — structure, identifiants conservés, rôle/photo dans le JSON, thèmes |
| Rendu local 1440 px et 390 px | 200, **0 px** de débordement, aucune erreur console |
| Envoi réel d'un message (session Playwright) | bulle ajoutée côté serveur, accusé affiché |
| Recherche « tojo » | filtre les salons, message « aucun résultat » correct |
| Nuancier d'emojis | insère bien le caractère dans le champ |
| Thème sombre | papier brun profond, bulles `#241d17`, mandarine conservée — 0 px de débordement |
| Univers visuel (`data-event="manga"`) | conserve ses couleurs, la messagerie ne les écrase pas |
| Production PythonAnywhere | 200, bandeau + 6 salons + 120 bulles, 0 px, **aucune erreur JS** |
| Production Render | 200, bandeau + 5 salons + 118 bulles, 0 px, **aucune erreur JS** |
| `/sante` | **1.015.0** sur les deux hôtes |

### Défauts trouvés et corrigés pendant la livraison
1. La colonne des salons était **décalée vers la gauche** en production (libellés rognés) : un
   recentrage prévu pour la bande mobile s'appliquait aussi sur ordinateur. Il est désormais
   conditionné au mode « bande » (flex) et la colonne n'a plus de défilement horizontal.
2. Les bulles envoyées laissaient un **vide** sous le texte : l'accusé et les réactions sont passés
   sur une seule ligne, comme sur la maquette.
3. La supervision affichait des salons bruts (`dm:1:4`) et des bulles vides pour les pièces jointes :
   libellés lisibles et contenu réel affiché.

## 5. Sauvegarde et publication

- Sauvegarde avant migration : PythonAnywhere **21 065 lignes / 41 tables** (4 561 136 o) et Render
  **19 194 lignes / 41 tables** (9 008 534 o).
- Archives : `ticmaster-v36b16.tar.gz` puis `ticmaster-v36b17.tar.gz` (correctif du décalage).
- PythonAnywhere : 8 fichiers envoyés, **sha256 vérifiés**, rechargement 200.
- Render : `buildCommand` sur v36b17, déploiement `dep-dbp08d8u01pc73fsivhg` → **live** en 80 s.

## 6. Reste à faire (hors périmètre)

- Base PostgreSQL Render : **expire le 27/11/2026** ; hébergement PythonAnywhere jusqu'au 28/11/2026.
- Rotation du mot de passe fondateur ; nettoyage des comptes de test `sess.*`.
- Segments suivants : P5 intégration, PWA (16), accessibilité WCAG 2.2 AA (17), statistiques (18),
  intégration Super Admin (19), performances (20).
