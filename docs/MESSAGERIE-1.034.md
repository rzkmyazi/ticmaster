# Messagerie — build 1.034.0 « PREMIUM »

**TIC MASTER · V3.6 build 1.034.0 · Aupairworld MADA**

Refonte visuelle et fonctionnelle de **l'onglet Message uniquement**.
Aucune autre page, aucun autre onglet, aucune permission, aucune donnée n'a été
modifiée. La base, les comptes, les conversations, les rôles et les droits
restent exactement ceux d'avant.

---

## 1. Ce qui a été refait

### 1.1 Le gabarit `user/messages.html`

| Avant | Après |
|---|---|
| Deux colonnes empilées, cartes grises | Deux panneaux « carte » arrondis, ombre douce |
| En-tête simple | Bandeau bleu nuit dégradé + pastille de présence |
| Bulles reçues grises, envoyées vertes | Bulles reçues **blanches**, envoyées **bleu clair**, coin cassé côté auteur |
| Composeur hérité (dégradé blanc) | Composeur pilule net, fond uni, bouton d'envoi rond bleu électrique |
| Aucun compteur hors conversation | **Pastille de non-lus** dans la barre TIC MASTER + badges par conversation |

Toutes les classes héritées (`chat-form`, `chat-draft`, `chat-sheet`,
`chat-locked`, `chat-plus`) ont été **retirées du formulaire** : elles
apportaient un `background-image: linear-gradient(...)` blanc qui écrasait le
nouveau fond. Les identifiants attendus par `chat.js` (`#chat-form`,
`#chat-input`, `#chat-send`, `#chat-sheet`, `#chat-jump`, `#chat-reply`,
`#chat-draft`…) sont **tous conservés** : le script n'a pas eu à être réécrit.

Nouveaux blocs :

- `.mz-pile` — regroupe les bandeaux « pièce jointe » et « réponse citée »
  au-dessus du champ de saisie (ils restaient cachés derrière le composeur
  fixé sur téléphone) ;
- `.mz-tab-badge` — pastille de non-lus, posée sur l'onglet **Plus** de la
  barre du bas et sur la ligne **Messages** de la feuille « Plus » ;
- `.mz-chips` / `.mz-chip` — filtres **Toutes · Groupes · Privés** ;
- `.mz-typing` — ligne « *X est en train d'écrire…* ».

### 1.2 La feuille de style (section 49 de `app.css`)

- Palette : nuit `#0A1B33`/`#0B2A5B`, électrique `#1D4ED8`/`#2563EB`/`#3B82F6`,
  bulle envoyée `#DBEAFE`, fond `#E9EEFD`, encre `#0F172A`.
- Correctif important : la règle globale `input[type="text"]` (ligne 424)
  imposait un fond crème et une bordure au champ du composeur. Une règle plus
  spécifique `body.page-messages input.mz-input[type="text"]` la neutralise
  (`background: transparent; border: 0; box-shadow: none`).
- Densité des bulles : sur ordinateur les actions (répondre · réagir · copier ·
  transférer) apparaissent **au survol** ; sur écran tactile la pastille
  d'ajout de réaction est **masquée** et les actions s'affichent quand on
  **touche** une bulle (`.msg.is-actions`).
- Téléphone : une seule vue à la fois — `.mz--liste` masque la conversation,
  `.mz--fil` masque la liste, le bouton `.mz-back` ramène à `/messages`.
- Animations limitées à une apparition de 0,18–0,22 s, désactivées si
  `prefers-reduced-motion`.

### 1.3 Le script `chat.js`

- Recherche **unifiée** : un seul gestionnaire filtre les conversations
  (`.mz-room`), les en-têtes de groupe et applique les pastilles
  (`tous|groupes|prives`), avec un message « aucun résultat ».
- Frappe : `signalerFrappe()` envoie `POST /api/messages/frappe` au plus une
  fois toutes les 4 s ; l'écriture expire au bout de 6 s ; purge en base après
  5 min. L'affichage lit `data.typing` à chaque rafraîchissement.
- Pastille de non-lus : `GET /api/messages/non-lus` toutes les 20 s (aucun
  chargement supplémentaire, une seule requête légère).
- Aperçu avant envoi : `URL.createObjectURL` alimente `#chat-draft-img`
  (vignette 34 px) et l'URL est révoquée dès l'envoi ou le retrait.
- Poids lisible en français : « 812 Ko », « 3,4 Mo » (au lieu de « 0,0 Mo »).
- Action « Réagir » ajoutée aux actions de bulle : elle ouvre la palette
  d'emoji même sur téléphone, là où la pastille de survol n'existe pas.
- Quand un bandeau apparaît, le fil redescend pour garder le dernier message
  visible.

### 1.4 Le serveur (`blueprints/social.py`, `attachments.py`, `models.py`)

| Ajout | Rôle |
|---|---|
| table `message_typing` | qui écrit, dans quel salon, depuis quand |
| `POST /api/messages/frappe` | enregistre la frappe (4 s d'écriture max) |
| `GET /api/messages/non-lus` | total non lu (privés + salons de classe) |
| `typing` dans `GET /api/messages` | noms des personnes en train d'écrire |
| `vue_liste` / `non_lus_total` | vue mobile décidée **côté serveur** |

Corrections de robustesse trouvées pendant les tests :

- `after` / `before` négatifs ou illisibles renvoyaient le début du salon :
  ils sont désormais **ramenés à 0** (chargement normal) ;
- un nom de pièce jointe comme `.././../etc/passwd.txt` est réduit à son
  **nom seul** (`os.path.basename`), avec repli « fichier » ;
- une personne qui a déjà une conversation privée n'apparaît **plus deux fois**
  dans la liste (« Messages privés » + « Ma classe »).

---

## 2. Ce qui n'a pas changé

- Tables, colonnes et données existantes : **aucune suppression**, aucune
  réécriture. `message_typing` est une table **nouvelle**, créée par
  `db.create_all()` au démarrage.
- Authentification, rôles, permissions, anti-spam (20 messages/minute),
  accusés de lecture, autocollants, GIF, cadeaux, pièces jointes, transferts,
  réactions, modération admin : **inchangés**.
- Barre de navigation TIC MASTER : conservée telle quelle, **aucune seconde
  navigation** n'a été créée.
- Aucune fonction inventée : pas de bouton d'appel, pas de création de groupe
  (les salons de classe en tiennent lieu), pas de fausse IA.

---

## 3. Tests

### 3.1 Automatiques — `tests/test_v1034_messagerie.py`

18 tests couvrent : la table `message_typing`, la route de frappe, le total de
non-lus, la vue mobile serveur, les bornes `after`/`before`, le nettoyage des
noms de pièces jointes, la déduplication de la liste, la présence des nouveaux
blocs dans le gabarit, du CSS et du script, et la conservation des
fonctionnalités existantes.

```
python -m pytest tests -q
```

### 3.2 Bout en bout — navigateur réel (Playwright, atelier isolé :5056)

| Contrôle | Résultat |
|---|---|
| Envoi par Entrée et par bouton | message publié, champ vidé |
| « En train d'écrire… » chez l'autre compte | ligne visible, nom correct |
| Réponse citée | citation affichée sous la réponse |
| Recherche dans la conversation | « 6 / 6 », 6 surlignages |
| Recherche de conversation + pastilles | 6 → 2 (texte), 5 (Privés) |
| Pastille d'onglet | « 5 » sur l'onglet Plus **et** sur la ligne Messages |
| Aperçu image avant envoi | vignette `blob:` 480 px, jamais envoyée au serveur |
| Bandeaux au-dessus du composeur | aucun chevauchement (mesuré) |
| Historique (« plus anciens ») | 120 → 148 messages |
| Actions au toucher | opacité 0,85 après appui |
| Réaction tactile | palette 5 emoji → pastille « ❤️1 » |
| Panne réseau | « Connexion perdue. Réessayez. », texte conservé, renvoi OK |
| 4 résolutions (1440, 820, 390, 360) | débordement horizontal **0 px**, 1 seule barre de navigation |
| Erreurs JavaScript | **aucune** |

### 3.3 Sécurité vérifiée à la main

| Tentative | Réponse |
|---|---|
| `after=-5`, `after=abc`, `before=-9` | 200, chargement normal (plus de fuite d'historique) |
| Pièce jointe `.././../etc/passwd.txt` | 201, enregistrée sous `passwd.txt` |
| Pièce jointe de 11 Mo | 400 « Fichier trop lourd : 12 Mo. La limite est de 10 Mo. » |
| `faux.png` contenant du texte | 400 « Ce fichier n'est pas une image valide. » |
| Salon non autorisé | 403 « Conversation non autorisée. » |

---

## 4. Captures de contrôle

`apercus/1.034_{bureau,mobile,petit,tablette}_{liste,fil}_f.png`,
`1.034_mobile_bandeaux.png`, `1.034_apercu.png`, `1.034_reaction.png`,
`1.034_pastille.png`.

---

## 5. Accessibilité (axe-core 4.10.2, WCAG 2.1 AA)

0 violation sur les quatre combinaisons testées : bureau liste, bureau fil,
téléphone liste, téléphone fil.

Deux contrastes ont été corrigés pendant le contrôle (ils ne passaient pas sur
fond blanc) : `.mz-room-time` `#93A0BC` → `#5B6B8C` et `.mz-group`
`#8A98B8` → `#566682` (5,8:1 sur blanc).

## 6. Déploiement du 15/11/2026

| Étape | Résultat |
|---|---|
| `pytest tests` | **969 réussis, 1 ignoré** (400 s) |
| Archive | `ticmaster-v36b45.tar.gz` — 13 307 053 o, 414 entrées, **aucun secret** |
| PythonAnywhere | 15 fichiers poussés par l'API, `reload` → `{"status":"OK"}`, `/sante` = 1.034.0 |
| Render | `buildCommand` repointé sur v36b45, déploiement `dep-dbst0p6c6qcc73a3egjg` → **live en 90 s**, `/sante` = 1.034.0 |
| Contrôles en production | `/messages` 200 (`mz-list` présent), `/api/messages/non-lus` 200, `/api/messages/frappe` 200 `{"ok":true}`, 0 erreur JavaScript, 0 px de débordement, **une seule** barre de navigation |

## 7. Reste à faire (hors de cette phase)

- Notifications système hors de l'onglet : inchangées, volontairement.
- Aucun changement de schéma destructif n'est prévu.
