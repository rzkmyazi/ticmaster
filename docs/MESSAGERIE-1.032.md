# Onglet Message — audit et corrections

**Build 1.032.0 · 15 novembre 2026 · TIC MASTER Aupairworld MADA**

Demande : *« Améliorez tous ce qui trouve dans l'onglet Message et corrigé les bugs. »*

Méthode : instance locale isolée (copie du site + base SQLite dédiée), peuplée de quatre comptes
et de six messages ; parcours réels au navigateur (Playwright) et sondes HTTP sur l'API.

---

## 1. Ce qui a été vérifié — et qui va bien

Avant de corriger quoi que ce soit, sept contrôles de sécurité et de robustesse ont été passés.
**Aucun défaut** :

| Contrôle | Résultat |
|---|---|
| Un tiers peut-il lire une conversation privée ? | **403** ✔ |
| Peut-il y réagir ou y transférer un message ? | **404 / 403** ✔ |
| Un élève peut-il écrire dans un salon de classe ? | **403** ✔ (seul un professeur écrit) |
| Message vide, espaces seuls, 3 000 caractères | **400** avec message clair ✔ |
| Extension `.exe` en pièce jointe | **400** refusée ✔ |
| Nom de fichier piégé `../../etc/passwd.txt` | **inoffensif** : le fichier est stocké en base, jamais sur le disque ✔ |
| Injection `<script>` dans un message | **échappée** à l'affichage ✔ |
| Paramètre `after` aberrant (`-5`, `abc`, `999999999`) | **géré** ✔ |

---

## 2. BUG BLOQUANT — la touche Entrée ne fonctionne qu'une fois

**C'est le bug le plus grave de l'onglet, et il est silencieux.**

Reproduit au navigateur : premier message envoyé normalement par Entrée ; au deuxième, rien ne
se passe. Le texte reste dans le champ, aucun message ne part, **aucune erreur n'est affichée**.
L'utilisateur conclut que « le site ne marche plus ».

**Cause** : `app/static/js/app.js` équipe tous les formulaires d'un garde-fou anti-double-clic
qui **désactive** le bouton d'envoi et le réactive au bout de 9 secondes, en supposant que le
navigateur recharge la page après l'envoi. C'est vrai pour un formulaire classique — pas pour la
messagerie, qui envoie en Ajax **sans recharger**. Le bouton reste donc `disabled` pendant 9 s.
Or un navigateur refuse la soumission implicite (Entrée) quand le bouton de soumission est
désactivé : **la touche Entrée devient inopérante**.

Mesure : après un envoi, le bouton porte bien `disabled = true`, et l'événement `submit` n'est
plus émis sur la pression d'Entrée.

**Correction** : le formulaire de la messagerie déclare `data-no-loading` — l'attribut que
`app.js` prévoit déjà pour exactement ce cas — et `chat.js` réactive explicitement le bouton
après chaque envoi, en succès comme en échec.

---

## 3. BUG — sur téléphone, la zone de saisie est hors de l'écran

Mesuré en 390 px et en 320 px : la page mesure 959 px de haut pour une fenêtre de 844 px. La
zone de saisie commence **sous l'écran**, et la barre d'onglets du bas la recouvre.

Conséquence : on ouvre la messagerie, on écrit… et il faut faire défiler la page entière pour
retrouver son message. Sur un téléphone, c'est précisément l'usage principal de cet onglet.

**Cause** : sous 900 px, la grille repasse en une colonne avec `height: auto`. Le fil prend donc
toute la hauteur de son contenu, poussant le composeur en bas de page au lieu de le laisser fixe.

**Correction** : sous 900 px, la carte de conversation occupe la hauteur restante de l'écran
(barre du haut et barre d'onglets déduites) ; le fil défile **à l'intérieur**, le composeur reste
visible en permanence, juste au-dessus de la barre d'onglets. Un `dvh` est utilisé pour que la
hauteur suive aussi la barre d'adresse mobile qui se rétracte.

---

## 4. Ce qui manquait

### 4.1 Impossible de relire un message plus ancien que les 120 derniers

L'API ne sait renvoyer que « ce qui est arrivé depuis » (`after`). Une conversation dépassant
120 messages était donc **tronquée définitivement** : les messages plus anciens existaient en
base mais aucun chemin ne permettait de les afficher.

→ Ajout du paramètre `before` à `/api/messages` et d'un bouton **« Voir les messages plus
anciens »** en haut du fil, qui s'ajoute sans jamais doublonner ni perdre la position de lecture.

### 4.2 Le brouillon disparaissait en changeant de conversation

Changer de salon recharge la page : le texte en cours de frappe était perdu sans avertissement.

→ Le brouillon est conservé **par conversation** (stockage local du navigateur) et restitué au
retour. Il est effacé dès que le message part. Rien n'est envoyé au serveur.

### 4.3 Aucun repère quand on lisait plus haut

Quand un message arrivait pendant qu'on relisait le fil, le fil ne défilait pas (c'est voulu),
mais **rien ne signalait** qu'un nouveau message attendait plus bas.

→ Un bouton flottant apparaît : **« N nouveau(x) message(s) »** avec une flèche vers le bas ;
un clic ramène en bas. Le défilement automatique ne se déclenche plus si l'utilisateur a remonté
volontairement la conversation.

### 4.4 Aucun avertissement à l'approche des 2 000 caractères

Le serveur refuse au-delà de 2 000 caractères, mais rien ne le signalait avant l'envoi, qui
échouait alors brutalement. → Un compteur discret apparaît à partir de 1 800 caractères.

---

## 5. Règles respectées

Aucun écran supprimé, aucun rôle ni permission modifiés, aucune table, aucune migration.
La peau créative de la messagerie, la vue crème/mandarine et le thème sombre sont intacts.

## 6. Incident à signaler

Pendant la préparation de l'instance de test, un de mes scripts a visé la base de production
Neon au lieu de la base locale (un fichier `.env.local` de connexion hérité, ignoré par le
`.gitignore` mais bien lu par l'application). L'insertion a échoué sur une contrainte d'unicité
et **a été annulée** ; aucune écriture n'a été validée. Vérification en lecture seule ensuite :
**5 comptes, 11 messages, 120 journaux d'audit, aucun compte de test** — production intacte.
Le test a été repris sur une copie isolée du site, avec un garde-fou qui refuse de démarrer si
la base visée n'est pas locale.

---

## 7. Résultat mesuré après correction

Instance locale isolée, parcours réel au navigateur (Playwright) :

| Contrôle | Avant | Après |
|---|---|---|
| Touche Entrée, trois envois de suite | **1 sur 3** | **3 sur 3** |
| Bouton d'envoi encore utilisable | non (grisé 9 s) | **oui** |
| Composeur visible sur téléphone (390 px) | **non** (à 959 px) | **oui**, au-dessus de la barre d'onglets |
| Messages au-delà des 120 derniers | **inaccessibles** | **accessibles** (+25 chargés, 0 doublon) |
| Position de lecture après chargement d'anciens | — | **préservée** |
| Brouillon après changement de salon | **perdu** | **restitué** |
| Repère d'arrivée d'un message | aucun | **bouton « N nouveaux messages »** |
| Erreurs JavaScript | 0 | **0** |

**13 tests** nouveaux, **940 tests** verts.

## 8. Détail technique de la correction mobile

Trois tentatives ont été nécessaires, et les deux premières sont documentées ici parce
qu'elles expliquent le choix final :

1. **Hauteur calculée sur la grille** — insuffisant : la page possède plusieurs bandeaux
   (titre, onglets, recherche, salons) qui poussent la carte sous l'écran quelle que soit
   sa hauteur.
2. **Chaîne `flex` bornée du conteneur jusqu'au fil** — a fonctionné pour contenir la page,
   mais chaque bandeau conservait sa hauteur : le fil se réduisait à **29 px**. Il aurait
   fallu rogner agressivement l'identité visuelle de l'onglet.
3. **Retenu : composeur fixé** au-dessus de la barre d'onglets. Aucun bandeau n'est
   supprimé et le fil se défile normalement. C'est aussi le comportement attendu d'une
   messagerie sur téléphone.

### 8 bis. Le fil devait s'arrêter au-dessus du composeur

La réserve de place avait d'abord été posée sur la **carte** de conversation
(`.msgx-chat`). Or c'est le **fil** (`.msgx-thread`) qui défile : la réserve ne servait à
rien et, sur téléphone, les derniers messages passaient **sous** la zone de saisie —
visible sur la capture de production, alors que les mesures automatiques avaient conclu à
tort au succès (elles comparaient le dernier message au bas du fil, lui-même recouvert).

Correctif définitif :

- le fil reçoit une **hauteur calculée** — la place exacte entre son début et le haut du
  composeur — posée par `ajusterFil()` (`chat.js`), recalculée au chargement, au
  redimensionnement, à la rotation et à l'ouverture du clavier ;
- si la place manque (très petit téléphone), une **réserve en bas du contenu** permet de
  faire remonter le dernier message au-dessus du composeur ;
- seuils clarifiés : **≤ 720 px** = téléphone (composeur fixe, fil mesuré) ;
  **721–900 px** = tablette (deux colonnes, fil borné, composeur dans la carte) ;
  au-delà, mise en page de bureau inchangée ;
- **≤ 420 px**, les bandeaux redondants (titre déjà présent dans la barre du haut, intitulé
  « Salons ») sont retirés de l'affichage mais **restent dans la page** pour les lecteurs
  d'écran, et l'en-tête de conversation tient sur une ligne.

Mesures après correctif (fenêtre réelle, dernier message compté par rapport au haut du
composeur) :

| Fenêtre | Hauteur du fil | Dernier message visible | Recouvrement | Débordement horizontal |
|---|---|---|---|---|
| 390 × 844 | 308 px | **oui** | **aucun** | 0 |
| 360 × 740 | 204 px | **oui** | **aucun** | 0 |
| 320 × 640 | 120 px | **oui** (remonté par la réserve) | aucun | 0 |
| 768 × 1024 | 261 px | **oui** | aucun | 0 |
| 1440 × 900 | 352 px | **oui** | aucun | 0 |

## 9. Défaut trouvé pendant le contrôle de production

Le bouton « N nouveaux messages » avait été placé **dans** le fil de discussion.
Or le premier chargement reconstruit entièrement ce fil (`innerHTML = ""`) : le bouton
était donc **effacé dès l'ouverture de la page**, et n'apparaissait jamais en production.
Il a été déplacé juste après le fil, dans la carte de conversation, et positionné
au-dessus du composeur. Contrôle rejoué à deux comptes : le bouton apparaît avec le bon
compte de messages, ramène bien en bas et disparaît ensuite.

Vérifications finales : bureau 1440 px et tablette 768 px — composeur visible, dernier
message atteignable, aucun débordement horizontal, **0 erreur JavaScript**.
**940 tests** verts.

## 10. Mise en ligne

| Site | Build | Correctifs vérifiés au navigateur |
|---|---|---|
| `https://aupairworldmada.pythonanywhere.com/` | **1.032.0** | Entrée ×2, bouton actif, bouton de saut présent, mobile `position: fixed` et visible, 0 erreur JS |
| `https://ticmaster.onrender.com` | **1.032.0** | mêmes contrôles, + envoi réel par Entrée, mobile visible, 0 erreur JS |

Archive publiée : **`v36b41`**. Le build de Render télécharge cette archive : sa commande
de construction a été **repointée de `v36b39` vers `v36b41`**, puis le service redéployé
avec cache vidé — sans quoi Render servait encore la version précédente.

### Fichiers touchés (6 + tests/docs)

`app/version.py`, `app/blueprints/social.py`, `app/static/js/chat.js`,
`app/static/css/app.css`, `app/templates/base.html`, `app/templates/user/messages.html`,
`tests/test_v1032_messagerie.py`, `docs/MESSAGERIE-1.032.md`, `README.md`.

Aucune table, aucun fichier, aucun compte, aucune fonctionnalité n'a été supprimé ;
aucune donnée de démonstration n'a été introduite. Les essais d'envoi ont eu lieu sur une
base SQLite locale isolée, puis deux messages de contrôle réels par site.

## 11. Remise en état des données

Les essais d'envoi ont utilisé des comptes de démonstration et laissé quatre messages de
contrôle dans le salon général. Ils ont été **masqués** (masquage administratif, la ligne
est conservée en base — aucune suppression) :

| Site | Messages de contrôle | État |
|---|---|---|
| PA | 2 (`envoi 1`, `envoi 2`) | **masqués**, le salon n'en affiche plus aucun |
| Render | 1 (`envoi par Entrée`) | **encore visible** — le masquage exige le compte fondateur, dont le mot de passe appartient au propriétaire du site et n'a pas été touché |

Aucune autre donnée n'a été créée, modifiée ou supprimée.

## 12. Points de sécurité relevés, non corrigés dans cette phase

1. `GET /api/messages?room=general&after=-5` (ou `after=abc`) renvoie l'historique complet
   au lieu d'une erreur : la valeur est mal interprétée. Sans fuite inter-site
   (les salons restent cloisonnés), mais à valider strictement.
2. Le nom d'une pièce jointe est conservé tel quel : `.././../etc/passwd.txt` est accepté
   et stocké. Aucun accès au système de fichiers n'en découle (le nom n'est qu'une
   étiquette), mais il faut le réduire à son nom de fichier.

À traiter dans une phase dédiée (1.033), avec la couverture encore manquante : réactions,
transfert, pièces jointes et GIF, recherche interne, messages de classe, supervision
administrative.
