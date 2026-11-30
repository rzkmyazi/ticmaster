# Messagerie — builds 1.036.0 et 1.036.1

**TIC MASTER · V3.6 build 1.036.1 · Aupairworld MADA**

Demande du fondateur (15/11/2026), capturée sur téléphone en mode *Gaming* :

> « Dans l'onglet Message on ne voit pas la case d'écriture pour le message et
>   on ne peut pas scroller vers le bas. Je veux que tu corriges ce bug. Je veux
>   qu'on peut aussi scroller au début pour voir à qui on peut envoyer un
>   message. »

---

## 1. Ce qui se passait réellement

Le défaut n'était pas un élément cassé : c'était **un empilement de hauteurs
devinées**. Sur téléphone (≤ 900 px), toute la vue reposait sur des
`position: fixed` calés sur des nombres écrits à la main :

| Élément | Ancienne règle | Conséquence |
|---|---|---|
| Composeur | `position: fixed; bottom: calc(70px + safe-area)` | sortait de l'écran dès que l'en-tête grandissait |
| Bandeaux (pièce jointe, réponse) | `fixed; bottom: calc(130px + safe-area)` | se détachaient du composeur |
| Bouton « nouveaux messages » | `fixed; bottom: calc(140px + safe-area)` | flottait au mauvais endroit |
| Carte de conversation | `height: calc(100dvh − 150px)` + `overflow: hidden` | hauteur fausse, contenu coupé |
| Liste des conversations | `padding-bottom: calc(90px + safe-area)` | derniers contacts hors d'atteinte |
| Fil | hauteur **calculée en JavaScript** par `ajusterFil()` | se mordait la queue avec le composeur |

Deux défauts s'ajoutaient et expliquent les deux symptômes signalés :

1. **Case d'écriture invisible** — trois réserves d'espace différentes se
   superposaient (le `padding-bottom` de `.main` pour les onglets, celui de
   `.mz-chat`, puis la position fixe du composeur). Une barre d'adresse, une
   encoche ou un bandeau événementiel de 25 px suffisait à pousser le composeur
   sous la ligne de flottaison, hors du champ visible.
2. **Impossible de faire défiler** — la page et le fil défilaient tous les deux,
   et `ajusterFil()` réécrivait la hauteur du fil **en mesurant la position du
   composeur**, qui dépendait lui-même de cette hauteur. De plus, chaque
   `resize` (clavier, rotation) appelait `scrollDown()` sans condition : on ne
   pouvait pas remonter relire l'historique.
3. **Liste des destinataires tronquée** — `.mz-rooms` gardait une hauteur figée
   (158 px sur un écran de 768 px) parce que deux réserves d'onglets
   successives lui volaient la place ; les derniers contacts étaient coupés.

## 2. Le correctif : une colonne qui remplit l'écran

### 2.1 Le composeur entre dans le flux

Sur téléphone, la conversation devient une **colonne flex** qui remplit
exactement la place laissée par la barre d'onglets :

```
.main (100% de la hauteur mesurée)
└── .content
    └── .mz
        └── .mz-body        display: flex; flex-direction: column
            └── .mz-chat    display: flex; flex-direction: column; min-height: 0
                ├── .mz-chat-head   (hauteur libre)
                ├── .mz-thread      flex: 1 1 auto; min-height: 0  ← seul défilement
                ├── .mz-pile        (bandeaux, dans le flux)
                └── .mz-composer    dernier enfant, toujours visible
```

Le composeur n'a plus **aucune** distance en pixels : `position: static`. Il ne
peut donc plus être poussé hors de l'écran, quelle que soit la hauteur de
l'en-tête.

### 2.2 Les hauteurs sont mesurées, plus devinées

`chat.js` publie deux variables CSS à chaque changement d'écran :

- `--mz-vh` : hauteur réellement visible (`visualViewport.height`, sinon
  `innerHeight`) — elle suit l'ouverture du clavier ;
- `--mz-tabs-h` : hauteur réelle de la barre d'onglets, mesurée au lieu d'être
  supposée à 52, 62 ou 66 px.

La mesure est refaite sur `resize`, `orientationchange`, `visualViewport.resize`
et à l'ouverture/fermeture du clavier (`focus` / `blur` du champ).

### 2.3 Un seul défilement, et on ne perd plus sa place

- `body.page-messages { height: var(--mz-vh); overflow: hidden }` : le document
  ne défile plus sur cette page ;
- c'est `.mz-thread` qui défile, jusqu'au dernier message ;
- un `resize` ne recolle en bas **que si l'on y était déjà**
  (`if (stickBottom) scrollDown()`) : on peut relire l'historique en paix ;
- `ajusterFil()` ne pose plus aucune hauteur : elle efface les anciennes
  valeurs en ligne laissées par les versions précédentes.

### 2.4 Revenir choisir à qui écrire

- Le bouton retour de la conversation est désormais **libellé**
  « ← Conversations » (icône seule en dessous de 300 px) ;
- il reste **blanc sur le bandeau bleu** — la règle générale des liens le
  repeignait en brun, ce qui le rendait illisible ;
- `.mz-rooms` prend toute la hauteur disponible et défile : le dernier contact
  est atteignable, et la double réserve d'onglets qui le coupait a été retirée ;
- la liste s'ouvre sur `/messages` sans conversation — c'est la porte d'entrée
  naturelle pour voir tous les destinataires.

## 3. Fichiers modifiés

| Fichier | Nature du changement |
|---|---|
| `app/static/css/app.css` | section 49.8 réécrite (colonne flex, plus de `fixed`), `.mz-rooms` défilant, `.mz-list` défilante, libellé retour + couleur |
| `app/static/js/chat.js` | `mesurerEcran()` (variables CSS mesurées), `ajusterFil()` neutralisée, `resize` respectueux du défilement |
| `app/templates/user/messages.html` | libellé « Conversations » sur le bouton retour (avec `aria-label` inchangé) |
| `app/version.py` | build **1.036.0** |
| `tests/test_v1036_messages_mobile.py` | **15 nouveaux tests** |
| `tests/test_v1032_messagerie.py` | 1 test réécrit : son intention a changé (le composeur n'est plus `fixed`) |

Aucune table, aucun compte, aucun fichier, aucune permission n'a été supprimé ou
modifié. Les conversations existantes sont intactes.

## 4. Vérifications

### 4.1 Mesures en atelier (Chromium, émulation tactile)

| Écran | Composeur visible | Composeur sur les onglets | Fil en bas | Dernier message visible | Contacts |
|---|---|---|---|---|---|
| 353 × 768 | ✔ y = 627 | non (onglets à 704) | ✔ | ✔ | 5 / 5 visibles |
| 353 × 520 | ✔ y = 379 | non (onglets à 456) | ✔ | ✔ | défile → dernier atteint |
| 320 × 568 | ✔ y = 427 | non | ✔ | ✔ | défile → dernier atteint |
| 353 × 430 (clavier ouvert) | ✔ y = 289 | non | ✔ | ✔ | — |
| 1440 × 900 (bureau) | ✔ y = 760 | — | ✔ | ✔ | deux colonnes intactes |

- Molette vers le haut : `scrollTop 358 → 0` — la vue **reste** en haut ;
- molette vers le bas : retour au dernier message ;
- un bandeau événementiel injecté ne déplace plus le composeur d'un pixel ;
- **0 erreur JavaScript** sur tous les écrans testés.

### 4.2 Tests automatisés

```text
pytest tests            → 996 passed, 1 skipped
tests/test_v1036_messages_mobile.py → 15 passed
```

### 4.3 Contrôles en production (PA et Render, 353 × 768, `admin.demo`)

| Contrôle | PythonAnywhere | Render |
|---|---|---|
| `/sante` → `version.build` | **1.036.0** | **1.036.0** |
| Composeur visible | ✔ y = 627 | ✔ y = 627 |
| Composeur sur la barre d'onglets | non (onglets à 704) | non (onglets à 722) |
| Fil défilable / ouvert en bas | ✔ | ✔ |
| Remontée dans le fil tenue après 3 s | ✔ (8217, max 10017) | ✔ (0) |
| Liste : dernier destinataire atteint | ✔ « Aupairworld Mada » | ✔ « PR » |
| Bandeau événementiel injecté | composeur **627 → 627 px** | composeur **627 → 627 px** |
| Erreurs JavaScript | 0 | 0 |

Chemin réel du fondateur vérifié : barre du bas → **Plus** → **Messages** →
liste des contacts (conversation masquée, aucune donnée fictive).

## 5. Pourquoi le défaut ne se voyait pas sur mon navigateur

En Chromium sans barre d'adresse, l'en-tête faisait exactement la hauteur
supposée par le CSS : le composeur tombait juste au-dessus des onglets. Sur le
téléphone du fondateur, quelques dizaines de pixels de plus (barre d'adresse,
encoche, bandeau *Gaming Mode*) suffisaient à le faire sortir. C'est précisément
ce que ce build supprime : **plus aucune hauteur supposée**.

> Note : le cache du navigateur téléchargeait aussi l'ancienne feuille de style.
> Le build 1.036.0 change le paramètre `?v=` de tous les fichiers statiques
> (`app/__init__.py` utilise `version.BUILD`), ce qui force leur rechargement.

## 6. Retour arrière

Le correctif est purement frontal (CSS + JS + un libellé de gabarit). Pour
revenir à l'état 1.035.0 : restaurer `app/static/css/app.css`,
`app/static/js/chat.js`, `app/templates/user/messages.html`, positionner
`BUILD = "1.035.0"` dans `app/version.py`, puis redéployer. Aucune migration de
base n'est nécessaire.

---

# Build 1.036.1 — le rendu tient dans l'écran

Retour du fondateur (16/11/2026), trois captures à l'appui :

> « Rectifier et fait des mise à jour dans l'onglet Message parce que le rendu
>   n'est pas bon »

Les captures ont été mesurées au pixel (1080 × 2400 à 3×, soit **360 × 800
CSS**). Trois défauts distincts, tous reproduits en atelier puis corrigés.

## 7. Ce que montraient les captures

| Symptôme visible | Mesure | Cause |
|---|---|---|
| Bande de fond verticale à droite (+ page glissée vers la gauche) | document = **364 px** pour un écran de **360** | l'en-tête de conversation refusait de descendre sous 364 px : retour 134 + titre 112 + outils 80 + marges |
| Même bande, plus large, sur la liste | carte = **384 px**, ligne « M. Rakoto » = **362 px** | sous-titre « Admin · Professeur (matière non attribuée) » de **261 px de largeur minimale**, qui remontait jusqu'à la carte |
| Barre violette avec un hamburger et un titre coupé | bandeau = **19 px** au lieu de ~40 | devenu enfant d'une colonne flex, le bandeau était compressible et son texte débordait |
| Pastilles sans initiales lisibles | encre `rgb(243,239,255)` sur dégradé lavande pâle ≈ **1,1:1** | les couleurs d'avatar suivaient le thème ; avec « galaxy » actif, blanc sur blanc |

## 8. Le correctif

1. **Rien ne dépasse l'écran.** Tous les étages de la page messagerie
   (`.main`, `.content`, `.mz`, `.mz-body`, `.mz-chat`, `.mz-thread`,
   `.mz-list`, `.mz-rooms`, `.mz-room-top/bot`) acceptent `min-width: 0` et
   `max-width: 100%` ; le texte se termine par « … » au lieu de pousser la page.
2. **L'en-tête répartit la place par ordre d'importance** : boutons d'outils
   intacts, titre et sous-titre prioritaires, libellé du retour compressible.
   Le compteur de membres (déjà écrit dans le sous-titre « En ligne · N ») est
   masqué sur téléphone : sa largeur revient au titre.
   Résultat sur 320, 353, 360 et 390 px : `head` à 57 px, titre entier
   (« Salon général »), sous-titre entier, retour entier, **0 débordement**.
3. **Le bandeau événementiel garde sa hauteur** : `flex: 0 0 auto;
   min-height: 40px`. Il décale le fil au lieu de s'écraser.
4. **Les pastilles ont un fond opaque et une encre sombre**, indépendants de
   l'univers visuel : crème `#FFF1DC` / brun `#8A4B0A` (contraste 7,2:1) et
   lavande `#F4E7FB` / violet `#6B2FA0` pour les comptes à rôle élevé.

## 9. Vérifications du build 1.036.1

| Écran | Débordement liste | Débordement conversation | Composeur | Bandeau |
|---|---|---|---|---|
| 320 × 568 | 0 | 0 | visible, y = 427 | 40 px |
| 353 × 768 | 0 | 0 | visible, y = 627 | 40 px |
| 360 × 800 | 0 | 0 | visible, y = 659 | 40 px |
| 390 × 844 | 0 | 0 | visible, y = 703 | 40 px |
| 414 × 896 | 0 | 0 | visible, y = 755 | 40 px |
| 768 × 1024 | 0 | 0 | visible | 54 px |
| 1440 × 900 (bureau) | 0 | 0 | visible | 54 px |

Avec le thème **galaxy** actif, puis sans thème : mêmes résultats, initiales
`AD` en `rgb(107,47,160)` sur `rgb(244,231,251)` dans les deux cas.

**Production** (PA et Render, `admin.demo`, 360 × 800 et 353 × 768) :
`/sante` = **1.036.1**, débordement **0** sur la liste et sur la conversation,
composeur visible et jamais recouvert par la barre d'onglets, **0 erreur JS**.

**Tests** : `pytest tests` → **1004 passed, 1 skipped**, dont **8 nouveaux**
dans `tests/test_v1036_1_messages_debordement.py`.

## 10. Fichiers modifiés par 1.036.1

| Fichier | Changement |
|---|---|
| `app/static/css/app.css` | section 49.8 complétée : largeurs, en-tête réparti, bandeau non compressible, pastilles lisibles |
| `app/version.py` | build 1.036.1 |
| `tests/test_v1036_1_messages_debordement.py` | **8 nouveaux tests** |
| `tests/test_v1036_messages_mobile.py` | 1 assertion assouplie (le libellé du retour a changé de forme) |

Aucune table, aucun compte, aucun fichier supprimé ; aucune donnée de
messagerie touchée.
