# Build 1.042.4 — « Mon cap départ » : la route vers l'Allemagne

**Livré le 19 novembre 2026.** PythonAnywhere et Render servent le build **1.042.4**.

> Votre demande : « Chercher une amélioration dans la zone route vers Allemagne »,
> puis devant la liste des propositions : **« Faire tous les modifications »**.

---

## 1. Ce que j'ai mesuré avant de toucher au code

Je ne suis pas parti d'une impression. J'ai ouvert la zone « Visa & démarches »
en conditions réelles, à 390 px (format téléphone), avec un compte étudiant :

| Constat mesuré | Chiffre |
|---|---|
| Hauteur de la page sur téléphone | **9 491 px** |
| Il fallait défiler pour atteindre le calendrier | **6 écrans** (5 110 px, 54 % de la page) |
| …alors que le bouton d'en-tête annonce « Calculer mon calendrier » | incohérence |
| La date de départ saisie | **jamais mémorisée** — à re-taper à chaque visite |
| La progression réelle en allemand | **jamais rapprochée** de la date de départ |
| Le dossier d'inscription (suivi) | **absent** de la page qui parle de démarches |
| La liste des 15 pièces | progression calculée mais **jamais affichée en haut** |
| Le numéro de dossier d'inscription | invisible depuis l'espace allemand |

## 2. Les six améliorations livrées

### 1. Le calendrier passe en tête
Il était à 5 110 px : **il est maintenant à 1 584 px**, juste après le bloc du
cap. Le bouton « Calculer mon calendrier » tient enfin sa promesse.

### 2. La date de départ est mémorisée
Un formulaire « Ma date de départ » enregistre le cap **sur le compte**
(préférences existantes — aucune nouvelle table). Message : « Cap enregistré :
ton compte à rebours te suivra dans tout l'espace. » Une date illisible ou déjà
passée est refusée sans rien écrire. La date peut aussi être **effacée** pour
revenir au scénario d'un an.

### 3. Quatre scénarios d'un seul geste
« Le plus tôt possible » (48 semaines), « Dans un an » (52), « Dans un an et
demi » (78), « Dans deux ans » (104). Un clic remplit la date — la personne garde
la main, rien n'est envoyé sans qu'elle valide.

### 4. Le rythme d'allemand, mesuré et non inventé
Le verdict se calcule sur les **dates réelles** de fin de leçon :

- « À 2,3 leçons par semaine, tu es au-dessus du nécessaire (1,0) : le A1 sera
  prêt avant le départ. » (rythme mesuré affiché)
- « À ce rythme, les 45 leçons restantes n'arriveront pas avant le départ : il en
  faudrait 3,2. »
- **Moins de 3 leçons : on ne juge pas** — « je ne juge pas sur une seule ».

### 5. Une seule action, jamais contradictoire
Le bloc « À faire maintenant » propose **une** chose. Il a fallu le corriger : il
proposait « fais tes leçons d'allemand » juste après avoir écrit « ton rythme
suffit ». Il suit désormais le verdict (retard → rattraper ; allemand
insuffisant → leçons ; sinon l'étape suivante du calendrier).

### 6. Le lien avec le dossier d'inscription
Le bloc affiche l'état réel du dossier (en cours de validation / accepté /
refusé / annulé) avec son numéro et un lien vers le suivi — ou propose d'en
déposer un si le compte n'en a pas.

### Plus : la progression du dossier de visa se voit
Un bandeau « Mon dossier de visa — 3 / 15 pièces prêtes » avec une barre, et un
bouton « Remettre à zéro ». Une **pastille** dans la navigation affiche le nombre
de pièces prêtes sur toutes les pages de l'espace.

### Plus : le cap suit la personne
Sur l'accueil de l'espace : « 78 semaines avant le 18/05/2028 · allemand à 14 % »
avec le bouton « Ouvrir mon cap ».

### Plus : une alerte de retard passe avant tout
Si des étapes ne tiennent plus dans le délai, **le bloc d'alerte remonte avant
l'en-tête** — ce n'est pas une information à mettre sous la ligne de flottaison.

## 3. Ce qui n'a pas changé

- **Aucun chiffre officiel n'est modifié** : les 15 pièces, les 8 démarches, les
  sources, la date de vérification (17/11/2026), le total 48–88 semaines sont
  intacts. Un test le verrouille.
- **Aucune table nouvelle** : le cap vit dans les préférences du compte, la
  progression dans les tables de leçons existantes.
- Les autres pages de l'espace allemand, l'API du calendrier et les liens
  `?depart=` / `?rdv=` continuent de fonctionner.

## 4. Fichiers touchés

| Fichier | Ce qui change |
|---|---|
| `app/allemagne_cap.py` | **nouveau** — rythme, action unique, cap, scénarios, lecture/écriture du cap |
| `app/blueprints/allemagne.py` | `/demarches` accepte POST (enregistrement), calcule le rythme, relie le dossier ; l'accueil reçoit le cap |
| `app/templates/allemagne/demarches.html` | bloc « Mon cap départ », calendrier remonté, alerte en tête, suivi du dossier, rappel de l'inscription |
| `app/templates/allemagne/accueil.html` | bandeau du cap |
| `app/templates/allemagne/_onglets.html` | pastille du nombre de pièces |
| `app/static/css/deutsch.css` | `.de-cap*`, `.de-dossier-suivi`, `.de-onglet-pastille` |
| `app/static/js/deutsch.js` | scénarios de date, barre de progression, pastille |
| `tests/test_v10424_cap.py` | **nouveau** — 28 tests |

## 5. Contrôles

- **Suite complète : 1 726 tests** au vert (dont 28 nouveaux). Les 78 tests
  allemands existants (1.041.4 et 1.038.0) passent sans retouche.
- **Mesures après livraison** : calendrier à **1 584 px** (contre 5 110),
  cap à 901 px, **0 débordement** à 390 px et 1280 px, **0 erreur JS**.
- Parcours vérifié à l'écran : choisir un scénario → enregistrer → le compte à
  rebours se met à jour → le bandeau apparaît sur l'accueil → cocher 3 pièces →
  compteur « 3 / 15 », barre à 20 %, pastille « 3 » dans la navigation après
  rechargement.
- **Parcours vérifié en production** (PythonAnywhere et Render, compte réel) :
  la date 18/05/2028 enregistrée → « Cap enregistré » → bandeau de l'accueil
  « 78 semaines avant le 18/05/2028 · allemand à 0 % » → cap effacé ensuite pour
  rendre le compte d'essai à son état d'origine.
- Cas « en retard » vérifié : alerte « Ces 5 étapes ne tiennent plus dans ce
  délai », bloc remonté avant l'en-tête, action « Rattraper : … ».

## 6. Deux corrections trouvées en chemin

1. **Contradiction dans l'action** : « ton rythme suffit » suivi de « fais tes
   leçons d'allemand ». Corrigé et verrouillé par un test.
2. **Règle des accords** : mes textes contenaient des « étape(s) » et
   « leçon(s) », interdits par la règle du fondateur. Reformulés (« Cette étape
   ne tient plus » / « Ces 3 étapes… »), test du fondateur au vert.

## 7. Archive

`app/static/releases/ticmaster-v36b72.tar.gz` — **14 759 488 octets,
529 entrées, aucun secret**.
