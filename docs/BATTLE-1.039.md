# Le Battle divisé en deux — build 1.039.0

**TIC MASTER · V3.6 build 1.039.0 · Aupairworld MADA**

Demande du fondateur (16/11/2026) :

> « À l'intérieur de Battle, divisé en deux, battle Étudiants et battle pour
>   aller en Allemagne. »

Ce build **ajoute une seconde arène** à l'intérieur du Battle. Il ne remplace
aucune page, ne renomme aucune route, ne supprime aucune table et ne change
aucune règle du Battle existant : l'arène des étudiants est **exactement** le
Battle d'avant.

---

## 1. Ce qui apparaît pour l'élève

| Endroit | Ce qu'on voit |
|---|---|
| `/battle` | le **sélecteur d'arène** en haut de page : **⚔️ Battle Étudiants** (actif) et **🇩🇪 Battle Allemagne**, puis le Battle historique inchangé (matière, solo, groupe, code, demandes en attente) |
| `/battle/allemagne` | la nouvelle arène : choix du **niveau** (tous, A1, A2, B1, Au Pair), battle solo, battle de groupe, rejoindre par code, mes battles d'allemand, groupes ouverts, raccourcis vers les cours et les exercices |
| `/battle/<code>` | la salle elle-même : son arène est affichée en sous-titre (**🇩🇪 Battle Allemagne** ou **⚔️ Battle Étudiants**), le retour ramène vers la bonne arène, et les règles citent la bonne source de questions |

Le sélecteur n'est fait que de liens : aucune action factice, aucun script
supplémentaire.

---

## 2. Les deux arènes, en une ligne

| Arène | Questions | Qui joue | Validation |
|---|---|---|---|
| **Étudiants** (historique) | banque `Question` + `Option` des exercices **publiés**, filtrée par **matière** | élèves connectés | demande déposée, acceptée par l'administration |
| **Allemagne** (nouveau) | les **70 exercices à choix multiples** du parcours *Aller en Allemagne* (`app/deutsch.py`) : 41 leçons, niveaux A1 (49), A2 (7), B1 (5), Au Pair (9) | élèves connectés | **même règle** : demande déposée, acceptée par l'administration |

Les deux arènes partagent tout le reste : 5 questions, 20 secondes par
question, 1 point par bonne réponse, scores calculés côté serveur, correction
finale à la fin, codes à 6 caractères, notifications.

---

## 3. Ce que le serveur garantit

* **La sélection des questions reste côté serveur.** Le navigateur envoie
  seulement `universe` (`etudiants` / `allemagne`) et, selon l'arène, la
  matière ou le niveau. Il ne reçoit jamais de liste de questions.
* **La bonne réponse n'est jamais transmise avant la réponse du joueur.**
  L'API `/api/battle/state` n'expose que l'énoncé et les propositions.
* **Les identifiants de propositions sont propres à chaque question** (base
  1 000 000 + rang de la question × 10) : une réponse tardive ne peut pas être
  comptée pour la question suivante.
* **Une salle ne peut pas changer d'arène.** La colonne est posée à la
  création et n'est plus modifiée.
* **Les salles des deux arènes ne se mélangent pas** : `/battle` ne liste que
  les salles *Étudiants*, `/battle/allemagne` que les salles *Allemagne*. Le
  code, lui, reste unique pour tout le site : un code donné ouvre la bonne
  salle, quelle que soit l'arène.
* **Une seule battle active par élève et par arène** (la règle historique est
  conservée pour l'arène Étudiants, elle s'applique séparément à l'Allemagne).
* **Le personnel ne joue pas** : un compte d'administration est renvoyé vers
  `/admin/battles`, exactement comme avant.
* **Les questions d'une battle Allemagne ne se modifient pas** depuis
  l'administration : elles viennent du parcours. Le bouton correspondant est
  remplacé par la mention « Questions tirées du parcours d'allemand ».

---

## 4. Base de données — migration compatible

Une seule colonne ajoutée :

```
battle_rooms.universe   VARCHAR(20)   « etudiants » par défaut
```

* `ensure_schema()` ajoute la colonne si elle manque ;
* `_normaliser_v39()` remplit **uniquement** les valeurs `NULL` avec
  `'etudiants'` : toutes les battles déjà jouées restent dans l'arène
  historique, avec leurs scores, leurs codes et leurs dates ;
* l'index `ix_battle_rooms_universe` accélère le filtrage par arène ;
* aucune table, aucune ligne, aucun compte n'est supprimé.

Le test `test_migration_place_les_anciennes_salles_cote_etudiants` fabrique une
base **d'avant** le build (table `battle_rooms` sans la colonne), y dépose une
battle terminée, puis vérifie que `ensure_schema()` recrée la colonne et que la
salle ressort en `etudiants` avec son compte de questions intact.

---

## 5. Fichiers touchés

| Fichier | Nature du changement |
|---|---|
| `app/battle_allemagne.py` | **nouveau** : banque de questions du Battle Allemagne (jetons `a1-11:0`, tirage par niveau, identifiants d'options) |
| `app/blueprints/social.py` | arènes (`UNIVERS_*`), `_battle_question`, route `/battle/allemagne`, création et réponse adaptées aux deux arènes |
| `app/models.py` | colonne `BattleRoom.universe` + lecture `tokens()` |
| `app/schema.py` | colonne, index et normalisation `_normaliser_v39()` |
| `app/blueprints/admin.py` | les questions d'une battle Allemagne ne s'éditent pas |
| `app/static/js/battle.js` | l'arène et le niveau partent avec la demande de création |
| `app/templates/user/_battle_arenes.html` | **nouveau** : sélecteur d'arène commun |
| `app/templates/user/battle_allemagne.html` | **nouveau** : l'arène Allemagne |
| `app/templates/user/battle.html` | accueil Étudiants + sélecteur (contenu historique intact) |
| `app/templates/user/battle_room.html` | arène affichée, retour et règles adaptés |
| `app/templates/admin/battles.html` | marque l'arène des demandes |
| `tests/test_v1039_battle_allemagne.py` | **26 tests** |

---

## 6. Vérifications

* `pytest tests` : **1 091 passed, 0 échec, 0 ignoré** (+26 tests pour ce
  build), en 8 min 21 s.
* `tests/test_v1039_battle_allemagne.py` : **26 passed** (banque, arène,
  création, isolement des arènes, partie complète, administration, migration
  jouée sur une vraie base d'avant le build).
* Tests historiques du Battle : `tests/test_battles_roles.py` (11) et
  `tests/test_v25_matieres.py` (18) inchangés et verts — les trois arènes
  cohabitent sans régression.
* Parcours réel sur l'atelier (`tools/pw_battle_1039.py`) : alice ouvre
  `/battle`, passe dans l'arène Allemagne, choisit A1, crée la battle
  `L5YZ47`, le professeur l'accepte, elle joue les **5 questions** (score
  calculé serveur), la **correction finale** s'affiche avec les 5 questions,
  leurs bonnes réponses et leurs explications. **0 erreur JavaScript**,
  **0 débordement** mesuré à 320, 390, 768, 1024 et 1440 px.
* Aucun `(s)` ni `(x)` mécanique ajouté dans les gabarits
  (`test_accords_justes_partout`).
* Aucun bouton décoratif : chaque bouton de l'arène porte
  `data-battle-create` ou `data-battle-join`, et le script les écoute.

---

## 7. Ce qui n'a pas changé

* Le Battle Étudiants : mêmes routes, mêmes règles, mêmes écrans, mêmes
  notifications (`Battle à valider`), même validation par l'administration.
* Aucune autre page du site n'est touchée : les deux dashboards, la messagerie,
  les actualités, le module *Aller en Allemagne* et les réglages restent
  identiques.
* Aucun compte, aucune donnée, aucun rôle modifié.

---

## 8. Livraison

| Élément | Valeur |
|---|---|
| Build | **1.039.0** — « Battle divisé en deux » |
| Archive | `ticmaster-v36b55.tar.gz` — 13 433 175 octets, 450 entrées, **aucun secret** |
| PythonAnywhere | `https://aupairworldmada.pythonanywhere.com` — `/sante` = **1.039.0**, archive servie (200) |
| Render | `https://ticmaster.onrender.com` — `/sante` = **1.039.0**, déploiement `dep-dbtg17rm8hqs73aqulg0` **live** |
| Captures | `apercus/1.039.0_*` : sélection de l'arène (1440 et 390), arène Allemagne (1440, 390, 320), salle en attente, question en cours, correction finale, écran d'administration |

Sur les deux sites, un compte d'administration qui ouvre `/battle` ou
`/battle/allemagne` est renvoyé vers `/admin/battles`, exactement comme avant.

---

## 9. Points à valider par le fondateur

1. **Le contenu de l'arène Allemagne** : les questions viennent du parcours
   *Aller en Allemagne* (langue **et** Au Pair mélangés). Si vous préférez
   n'y mettre que la langue, c'est un filtre d'une ligne.
2. **Qui peut entrer** : aujourd'hui, tout élève connecté, comme le Battle
   actuel. Une restriction par niveau d'allemand est possible.
3. Les questions des battles d'allemand ne se modifient pas dans
   l'administration : si vous voulez pouvoir en ajouter à la main, dites-le,
   la base est prête.
