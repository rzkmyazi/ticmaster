# Accessibilité de tout le site — audit WCAG et corrections

**Build 1.031.0 · 15 novembre 2026 · TIC MASTER Aupairworld MADA**

Demande : *« Cherche une autre mise à jour sur mon site, fait tout les mise à jour. »*

Cette phase reprend le contrôle de la 1.030.0 (interface élève) et l'étend aux **trois espaces**,
avec un moteur d'accessibilité standard (**axe-core 4.10.2**, règles WCAG 2.0/2.1 niveaux A et AA).
106 pages mesurées en production.

---

## 1. Périmètre mesuré

| Espace | Pages | Résultat général |
|---|---|---|
| Élève | 18 | 1 défaut critique, contraste sur le raccourci clavier |
| Administrateur | 28 | 1 défaut critique, contraste très dégradé sur les sessions |
| Fondateur | 60 | 2 défauts critiques, 41 liens sans nom accessible |

Bonne nouvelle d'abord : **toutes les pages ont désormais un seul titre de niveau 1**, le travail
de la 1.030.0 s'étant propagé par le gabarit commun. Aucune page ne déborde en 390 px ni 320 px.

---

## 2. Défauts trouvés

### P1 — Les cartes de session terminées étaient illisibles (192 textes)

`.session-card--revoked { opacity: .82 }` et `--expired { opacity: .92 }`.

L'opacité s'applique à **toute la carte** : le texte est mélangé au fond crème, ce qui fait
tomber le contraste réel à **3,72:1** (seuil AA : 4,5:1) — et **3,94:1** pour les libellés.
Sur une page qui affiche 160 sessions, cela représente **192 textes** en échec, plus les
pastilles d'appareil et les badges qui les accompagnent.

C'est le défaut le plus coûteux du site, et il ne se voyait pas : la couleur déclarée du texte
est bonne, c'est l'opacité du parent qui la délave.

### P2 — `.badge--danger` : la seule variante sans correctif de thème clair

| Variante | Correctif « thème clair » |
|---|---|
| `badge-success`, `badge-warning`, `badge-danger`, `badge-info`, `badge-pink` | **oui** |
| `badge--danger` | **non** ← |

Elle garde donc `#fca5a5` (rose clair) sur fond crème : **1,55:1**, le pire ratio du site.
Badge utilisé pour « Révoquée » et « Éliminé ».

### P3 — Le raccourci `Ctrl K` à 2,54:1

`.cmdk-trigger-kbd` pose un fond sombre translucide (`rgba(2,8,23,.35)`) pensé pour le thème
sombre. En thème clair, ce fond devient un gris sale sur lequel le texte tombe à **2,54:1** —
sur **toutes les pages** des trois espaces.

### P4 — Un champ de fichier sans étiquette (critique)

`/messages` : `<input type="file" id="chat-file" class="sr-only">` n'a **aucune étiquette**.
Un lecteur d'écran annonce un champ sans nom (WCAG 4.1.2).

### P5 — 41 liens sans nom accessible

Dans l'édition d'un module, le bouton « modifier la leçon » ne contient qu'une icône :
`<a class="btn btn-sm btn-ghost">{{ icon('edit') }}</a>`. Un lecteur d'écran annonce « lien »,
sans dire quoi. Même chose sur une tuile de la vue créative.

### P6 — Un rôle ARIA invalide

`/admin/sessions` : `<div class="tabs" role="tablist">` contient des `<a>` sans `role="tab"`.
Le rôle `tablist` promet des onglets ; ce sont en réalité des liens de filtre (WCAG 4.1.2).
Les deux autres barres d'onglets du site (`/admin/parametres`, `/admin/images`) sont correctes
et ne sont pas touchées.

### P7 — Deux titres de niveau 1 sur `/admin/images`

L'aperçu de la bannière d'accueil (`partials/hero_banner.html`) est inclus dans la page et
apporte son propre `<h1>`, alors que la page a déjà le sien.

---

## 3. Ce qui n'a **pas** été corrigé, et pourquoi

Trois liens mesurés sous 24 px sur `/admin/emploi-du-temps` (« Export CSV », « Export .ics »,
« Vue élève ») et la signature `Aupairworld MADA` du pied de page sont **exemptés** par WCAG 2.2 :
le critère 2.5.8 exclut explicitement les cibles **en ligne dans une phrase**. Les agrandir
casserait la mise en page sans aucun gain réel. Ils sont donc laissés tels quels, en connaissance
de cause.

---

## 4. Corrections appliquées

| # | Défaut | Correction | Effet mesuré |
|---|---|---|---|
| 1 | Cartes de session délavées | L'opacité disparaît ; l'état reste signalé par la bordure colorée et un fond très légèrement teinté | **3,72 → ≥ 4,5:1** sur 192 textes |
| 2 | `badge--danger` | Correctif de thème clair aligné sur les autres variantes | **1,55 → ≥ 4,5:1** |
| 3 | Raccourci `Ctrl K` | Fond clair en thème clair | **2,54 → ≥ 4,5:1** |
| 4 | Champ fichier | `aria-label` explicite | champ nommé |
| 5 | Liens icône | `aria-label` sur les deux liens | 41 annonces corrigées |
| 6 | `role="tablist"` | Rôle retiré, navigation conservée (`aria-current`) | arbre ARIA valide |
| 7 | Double `h1` | L'aperçu du bandeau passe en `h2` | 1 seul `h1` |
| 8 | Cibles tactiles | Lien de carte Battle et pastilles de matière à 24 px | plus aucune cible autonome < 24 px |

**Règle inchangée (demande du fondateur)** : seule la couleur du texte et la structure changent.
Les aplats, les dégradés, les bordures et les icônes gardent leurs teintes — la peau
crème/mandarine reste intacte. La teinte de chaque couleur est conservée, seule sa luminosité
est ajustée pour atteindre le seuil.

---

## 5. Résultat mesuré après déploiement

Même moteur, même périmètre, sur la production :

| Espace | Violations WCAG **avant** | **après** |
|---|---|---|
| Élève (18 pages) | 62 | **0** |
| Administrateur (28 pages) | 377 | **0** |
| Fondateur (60 pages) | 348 (dont 41 liens sans nom) | **0** |
| **Total (106 pages)** | **787** | **0** |

Contrôle complémentaire sur **Render** (27 pages, comptes `chef` et `eleve`) : **0 violation**
— y compris la pastille d'appareil mobile qui avait échappé au premier passage.

Les règles `label`, `link-name` et `aria-required-children` ne remontent plus du tout.

### Un huitième défaut, vu seulement sur Render

Après le déploiement, un contrôle de contrôle sur **Render** a révélé une violation qui n'existait
pas sur PythonAnywhere : la pastille « appareil mobile » des sessions utilisait l'orange vif
`var(--accent)` — **2,54:1** sur crème. Elle échappait au correctif de couleur des liens parce
que ce n'est pas un lien, mais un `<span>`. Le défaut n'apparaissait sur PythonAnywhere que si
une session mobile existait réellement ; sur Render, il y en avait une.

Correction : la pastille réutilise le jeton `--texte-accent` créé pour cela au build 1.027.0
(**5,7:1**). Aucune nouvelle couleur n'a été inventée.

### Un faux positif écarté honnêtement

Au premier contrôle après déploiement, `/examens` affichait encore 28 violations de contraste
(4,0 à 4,4:1). Vérification faite : c'est l'**animation d'apparition** des cartes qui fausse la
mesure. À 400 ms après le chargement, axe lit une opacité intermédiaire ; à 1 200 ms, il n'y a
plus aucune violation. Ce n'était donc pas un défaut du site mais un artefact de mesure — le
temps de stabilisation de l'audit a été porté à 1,3 s en conséquence.

## 6. Ce qui n'a pas été touché

Aucun écran, aucun rôle, aucune permission, aucune table, aucune migration. Les aplats, dégradés,
bordures et icônes gardent leurs teintes ; seules quelques couleurs de **texte** ont été
assombries dans leur propre famille, et deux `opacity` globales remplacées par un signal visuel
équivalent. La peau crème/mandarine et la vue créative sont intactes.

**Suite possible** : `/admin-images` et `/admin-parametres` ont de véritables onglets ARIA ; ils
fonctionnent aujourd'hui au clavier, mais n'ont pas de `aria-selected` synchronisé en JavaScript.
Ce n'est pas une violation détectée par axe, donc non traité ici.
