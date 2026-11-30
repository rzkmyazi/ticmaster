# Aller en Allemagne 🇩🇪 — build 1.038.1

**TIC MASTER · V3.6 build 1.038.1 · Aupairworld MADA**

Demande du fondateur (16/11/2026) :

> « PREMIUM — MODULE ALLER EN ALLEMAGNE 🇩🇪 … Une carte dans mon espace de
>   travail, une page d'accueil “Dein Weg nach Deutschland”, un tableau de bord
>   d'apprentissage, des cours A1/A2/B1, un parcours “Deutsch für Au-pairs ❤️”,
>   une bibliothèque de phrases, des flashcards, de l'écoute… La progression doit
>   être sauvegardée automatiquement et conservée après déconnexion. Tous les
>   boutons doivent être réellement fonctionnels. Ne rien modifier ni supprimer
>   d'existant. »

Ce build **ajoute** un module complet. Il ne remplace aucune page, ne renomme
aucune route, ne supprime aucune table : le reste de la plateforme est intact.

---

## 1. Ce qui apparaît pour l'élève

| Endroit | Ce qu'on voit |
|---|---|
| **Mon espace** | une carte premium **« ALLER EN ALLEMAGNE 🇩🇪 »** avec drapeau, bandeau noir/rouge/or, icône avion, effet de survol, le sous-titre demandé et un bouton « Découvrir → » |
| Menu latéral | une entrée **« Aller en Allemagne 🇩🇪 »** ajoutée en fin de « Mon espace » |
| `/allemagne/` | la page **« Dein Weg nach Deutschland 🇩🇪 »**, les possibilités, la carte **❤️ Devenir Au Pair en Allemagne**, les 6 puces et le bouton **« Commencer »** |
| `/allemagne/deutsch` | **« Willkommen beim Deutschlernen! »** : niveau actuel, progression, leçons terminées, mots appris, série de jours, XP, progression globale |
| `/allemagne/cours` | les 4 parcours, leçon par leçon, avec l'état verrouillé/ouvert/terminé et les scores |
| `/allemagne/aupair` | les **9 modules** « Deutsch für Au-pairs ❤️ » |
| `/allemagne/vocabulaire` | flashcards (retourner la carte, « Je connais », « À revoir », mélanger, écouter) |
| `/allemagne/phrases` | la bibliothèque de phrases : audio, traduction, prononciation simplifiée, favori |
| `/allemagne/ecoute` | compréhension orale : dialogues lus, transcription masquée au départ |
| `/allemagne/exercices` | 93 exercices, filtre par niveau, correction immédiate |
| `/allemagne/progression` | statistiques, badges, objectif suivant, scores enregistrés |
| `/allemagne/parametres` | voix, vitesse de lecture, masquer la traduction française |

La navigation du tableau de bord allemand compte exactement les **8 entrées
demandées** (Accueil · Mes cours · Parcours Au Pair · Vocabulaire · Écoute ·
Exercices · Ma progression · Paramètres) plus le bouton **Retour vers
« Mon espace »**.

## 2. Contenu pédagogique

`app/deutsch.py` — contenu pur, **aucune requête, aucune donnée inventée** :

| Parcours | Leçons | Contenu |
|---|---|---|
| **A1** | 10 | alphabet, salutations, chiffres, jours/mois/dates, couleurs et objets, famille, verbes essentiels, phrases simples, questions, dialogues |
| **A2** | 7 | routine, courses, activités, conversations simples, décrire une personne, besoins, expériences |
| **B1** | 5 | fluidité, projets, conversations longues, opinions, entretien |
| **Au Pair ❤️** | 9 | se présenter à la famille, expérience avec les enfants, qualités et motivations, loisirs, consignes des parents, parler avec les enfants, préparer l'entretien, répondre aux questions, simuler une conversation |

Chaque leçon contient : un objectif, une explication en français, du vocabulaire
allemand → français avec prononciation « à la française », des phrases modèles,
et des exercices (QCM, compléter, traduire).

**12 phrases** composent la bibliothèque, dont les formulations attendues : se
présenter, venir de Madagascar, donner son âge, vouloir devenir Au Pair, aimer
les enfants, décrire ses qualités, sa motivation, son expérience, poser une
question en entretien, remercier, faire répéter et demander de parler lentement.

## 3. Progression : ce qui est calculé, et où c'est enregistré

Quatre tables neuves, toutes rattachées à `users` avec suppression en cascade :

| Table | Rôle |
|---|---|
| `deutsch_profils` | XP, série de jours, meilleure série, dernier jour d'apprentissage (UTC) |
| `deutsch_lecons` | une ligne par leçon terminée : identifiant de la leçon + **meilleur score** (contrainte unique `user_id + lecon`) |
| `deutsch_mots` | le carnet de mots (contrainte unique `user_id + mot` : pas de doublon) |
| `deutsch_favoris` | les phrases mises de côté (contrainte unique `user_id + phrase`) |

**Règles de déverrouillage, calculées par le serveur** (jamais par la page) :

- **A1** est toujours ouvert ;
- **A2** s'ouvre à **50 % du A1**, **B1** à **50 % du A2** ;
- le parcours **Au Pair** s'ouvre à **50 % du A1** : c'est le cœur de l'offre,
  il ne doit pas attendre la fin de B1 ;
- à l'intérieur d'un niveau, une leçon s'ouvre quand la précédente est terminée ;
- une leçon verrouillée répond **403** même en tapant l'URL à la main, et l'API
  refuse l'enregistrement d'un score.

Conséquences directes :

- **la progression survit à la déconnexion** (tout est en base, pas dans le
  navigateur) ;
- **rejouer une leçon ne fait pas gonfler les XP** et n'écrase jamais un
  meilleur score ;
- **un élève ne voit ni les scores ni les favoris d'un autre** (féminin/masculin
  compris : chaque requête filtre sur `user_id`).

## 4. API (toutes protégées par la session **et** par le jeton CSRF)

| Route | Méthode | Rôle |
|---|---|---|
| `/allemagne/api/lecon/<cle>/terminer` | POST | enregistre le score (0-100), l'XP, la série, les mots de la leçon, renvoie la leçon suivante |
| `/allemagne/api/exercice` | POST | corrige une réponse **côté serveur** (QCM par index, texte normalisé : casse, espaces, apostrophes) |
| `/allemagne/api/mot` | POST | flashcards : un mot su (+2 XP) ou à revoir |
| `/allemagne/api/favori` | POST | bascule un favori, renvoie le total |

## 5. Prononciation, sans fausse IA

L'audio utilise la **voix allemande du système** (`speechSynthesis`, langue
`de-DE` par défaut, Autriche et Suisse au choix). Aucune voix n'est simulée :
si l'appareil n'en a pas, le bouton le dit au lieu de rester muet. La
« prononciation simplifiée » écrite à côté de chaque mot est une aide à la
lecture, pas une transcription phonétique officielle.

## 6. Design : intégré, pas reconstruit

- Nouvelle feuille **`app/static/css/deutsch.css`**, tous les sélecteurs
  préfixés `.de-`, qui **consomment les jetons existants** (`--surface`,
  `--line`, `--text`, `--radius-lg`, `--shadow`). Les trois peaux (sombre,
  claire, crème/mandarine) et les univers visuels continuent de fonctionner.
- Aucun `overflow-x: hidden` : les débordements sont traités à la cause
  (largeurs minimales, `minmax(min(100%, …))`, onglets qui passent à la ligne
  sous 720 px).
- Respect de `prefers-reduced-motion` et focus visibles sur tous les contrôles.
- Le site impose `a { color: … }` avec une spécificité forte dans la peau crème :
  les liens du module reprennent la main **uniquement sur leurs propres
  éléments** (section 11 de la feuille), sans toucher au reste du site.

## 7. Vérifications faites avant de livrer

| Vérification | Résultat |
|---|---|
| `pytest tests` | **1060 passés, 0 échec** (dont `tests/test_v1038_allemagne.py`, 32 tests) |
| Rendu 320 / 360 / 390 / 768 / 1440 px | **0 débordement horizontal** sur les 12 pages |
| Thèmes clair, sombre et crème | contrastes vérifiés sur la carte, les boutons or et les onglets |
| Boutons décoratifs | test automatisé : chaque `<button>` hors formulaire porte un attribut réellement écouté par `deutsch.js` |
| Liens morts | test automatisé : tous les liens internes du module répondent < 400 (403 seulement pour les leçons verrouillées, par règle) |
| Persistance après déconnexion | test automatisé (leçon terminée → déconnexion → reconnexion → compteur intact) |
| Favoris privés | test automatisé entre deux élèves |
| CSRF | un POST sans jeton est refusé (400) |
| JavaScript | 0 erreur console sur les 12 pages, aux 5 largeurs |

## 8. Fichiers touchés

**Ajoutés**

```
app/deutsch.py                         contenu (31 leçons, 12 phrases, correction)
app/blueprints/allemagne.py            routes, déverrouillage, XP, API
app/templates/allemagne/_base.html     socle des pages du module
app/templates/allemagne/_onglets.html  navigation à 8 entrées
app/templates/allemagne/accueil.html   « Dein Weg nach Deutschland »
app/templates/allemagne/dashboard.html « Willkommen beim Deutschlernen! »
app/templates/allemagne/cours.html     les niveaux et leurs leçons
app/templates/allemagne/aupair.html    les 9 modules Au Pair
app/templates/allemagne/lecon.html     leçon + exercices + expression orale
app/templates/allemagne/verrouillee.html  écran 403 expliqué
app/templates/allemagne/vocabulaire.html  flashcards
app/templates/allemagne/phrases.html   bibliothèque de phrases
app/templates/allemagne/ecoute.html    compréhension orale
app/templates/allemagne/exercices.html banque d'exercices
app/templates/allemagne/progression.html  statistiques et badges
app/templates/allemagne/parametres.html   réglages du module
app/static/css/deutsch.css             design du module
app/static/js/deutsch.js               audio, flashcards, quiz, chronomètre
tests/test_v1038_allemagne.py          32 tests
docs/ALLEMAGNE-1.038.md                ce document
```

**Modifiés (additions uniquement)**

```
app/models.py          4 modèles ajoutés en fin de fichier
app/__init__.py        blueprint enregistré en fin de liste
app/templates/base.html           1 entrée de menu ajoutée
app/templates/user/dashboard.html 1 section (la carte) + la feuille du module
app/blueprints/user.py            1 résumé en lecture seule passé au gabarit
app/templates/_sprite.html        1 icône « avion »
app/version.py                    build 1.038.0
```

Aucune ligne existante n'a été supprimée.

---

## 8 bis. Build 1.038.1 — le niveau A1 doublé (16/11/2026)

Demande du fondateur :

> « Ajouter plusieurs leçons et exercices sur A1 débutant allemand. »

### Ce qui a été ajouté

| | Avant (1.038.0) | Après (1.038.1) |
|---|---|---|
| Leçons A1 | 10 | **20** |
| Exercices A1 | 30 (3 par leçon) | **100 (5 par leçon)** |
| Exercices dans tout le module | 93 | **163** |
| Leçons dans tout le module | 31 | **41** |

**Dix nouvelles leçons** (`a1-11` → `a1-20`), dans l'ordre du parcours, sans
toucher aux dix premières :

| Leçon | Titre | Ce qu'on y apprend |
|---|---|---|
| a1-11 | Les articles et le genre (der, die, das) | choisir l'article, repérer les terminaisons qui trahissent le genre |
| a1-12 | La négation : nicht et kein | nier un verbe, un adjectif, un nom |
| a1-13 | Les verbes de modalité | können, müssen, wollen, dürfen, möchten + infinitif en fin de phrase |
| a1-14 | Les possessifs | mein, dein, sein, ihr et leur accord |
| a1-15 | L'accusatif | der → den, ein → einen, le reste ne bouge pas |
| a1-16 | L'heure et la journée | um, halb drei (2 h 30), Viertel nach / vor |
| a1-17 | Manger et commander au restaurant | commander, demander l'addition, les repas |
| a1-18 | Les transports et demander son chemin | zum / zur, geradeaus, links, rechts |
| a1-19 | Le logement et la chambre | es gibt + accusatif, prépositions de lieu au datif |
| a1-20 | Raconter ce qu'on a fait (Perfekt) | haben / sein + participe passé, verbes forts |

Chaque nouvelle leçon suit **exactement** la forme des dix premières : un
objectif, une explication en français, 6 mots avec prononciation, 3 à 4 phrases
utiles, **5 exercices** (QCM, compléter, traduire) et une explication pour
chaque correction.

**Deux exercices de plus sur les dix leçons d'origine** : les trois premiers
restent identiques (les scores déjà enregistrés restent valables, les clés
`a1-01:0` à `a1-01:2` ne changent pas de sens), deux questions nouvelles
viennent s'ajouter à la fin de chaque leçon.

### Ce qui n'a pas changé, et pourquoi c'est important

- **Aucune clé de leçon existante n'est modifiée** : `a1-01` reste `a1-01`, les
  scores, les XP et les favoris déjà en base restent attachés aux mêmes lignes.
- **Aucune table, aucune route, aucun gabarit modifié** : seul le contenu
  (`app/deutsch.py`) et les valeurs de test ont bougé. Le compteur affiché
  (« 41 leçons », « 100 % du parcours ») est calculé, il s'ajuste tout seul.
- **Le déverrouillage suit la nouvelle règle sans retouche** : A2 s'ouvre
  toujours à 50 % du A1, ce qui correspond maintenant à 10 leçons sur 20.
  Un élève qui avait déjà terminé 5 leçons voit simplement son pourcentage A1
  passer de 50 % à 25 % : sa progression n'est pas perdue, elle est réévaluée
  sur un programme plus complet.
- **Les exercices déjà réussis restent justes** : les bonnes réponses des
  nouveaux exercices sont vérifiées par le serveur (test automatisé qui
  soumet chaque corrigé à `verifier_exercice`).

### Vérifications

| Vérification | Résultat |
|---|---|
| `pytest tests` | **1064 passés, 1 ignoré, 0 échec** |
| Tests du module | 37 (dont 5 nouveaux dédiés au contenu A1) |
| Questions en double dans A1 | **aucune** (test automatisé) |
| Corrigés acceptés par le serveur | **100 %** (QCM par index, texte normalisé) |
| Parcours réel en atelier | 10 leçons terminées → `a1-11` s'ouvre → 5/5 → enregistrée, 30 XP, 11 leçons · 27 % |
| Rendu 320 / 360 / 390 / 768 / 1440 px | 0 débordement, 0 erreur JS |
| Questions tronquées (« … ») | supprimées, toutes les questions sont complètes |


## 9. Livraison

| Site | Build servi | Vérifications |
|---|---|---|
| `https://aupairworldmada.pythonanywhere.com` | **1.038.0** | `/sante` = 1.038.0 · 9 pages du module en 200 · 0 débordement à 390 px · 0 erreur JS · leçon enregistrée puis relue après reconnexion |
| `https://ticmaster.onrender.com` | **1.038.0** | idem, déploiement `buildCommand` → `ticmaster-v36b52.tar.gz` |

Archive de release : **`app/static/releases/ticmaster-v36b52.tar.gz`** (13,4 Mo,
444 entrées, **aucun secret** vérifié par le script). Le déploiement Render tire
cette archive depuis l'URL publique de PythonAnywhere : les deux sites servent
donc exactement le même code.

Contrôles réels effectués sur les deux sites après déploiement : un exercice
corrigé par le serveur (« ✅ Richtig ! »), la leçon enregistrée
(« série de 1 jour »), puis **déconnexion → reconnexion → la leçon est toujours
comptée** (0 → 1, puis 2 sur PA).

## 10. Points à valider par le fondateur

1. **Le paragraphe Au Pair** de la page d'accueil a été rédigé à partir des six
   puces demandées (programme, conditions, missions, avantages et
   responsabilités, entretien, se présenter). Si une formulation exacte était
   prévue, elle se remplace en un seul endroit : `allemagne/accueil.html`.
2. **Les phrases** : la bibliothèque en contient 12 (les 7 attendues et 5
   compléments utiles). Toute phrase supplémentaire s'ajoute dans
   `app/deutsch.py` (liste `PHRASES`) et apparaît immédiatement partout.
3. **Les textes allemands** des leçons sont volontairement simples et
   grammaticaux ; une relecture native reste souhaitable avant un usage intensif.
