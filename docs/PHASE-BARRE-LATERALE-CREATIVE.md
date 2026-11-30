# Phase — Barre latérale créative · build 1.011.0

**Version** : V3.6 · **Build** : 1.013.0 · **Date** : 9 novembre 2026
**État** : développé, testé, **déployé sur les deux sites**.

---

## 1. Demande

> « Transformer tous les Sidebar (barre latérale de navigation). Comme celle du vue créative. »

La barre latérale de **toutes les pages connectées** reprend désormais le dessin
de la vue créative (`/tableau-de-bord-creatif`).

## 2. Ce qui a changé — et ce qui n'a pas changé

| Élément | Avant | Après |
|---|---|---|
| Logotype | icône hexagonale + « TICMASTER » sur une ligne | **TIC MASTER** manuscrit (Pacifico), centré, avec `Aupairworld MADA` dessous |
| Profil | petit bloc en bas de la barre | **médaillon rond** en haut : avatar 62 px, nom, rôle |
| Sections | libellés gris avec pastille d'icône bleue | **petites capitales** avec icône fine et pastille de compteur |
| Liens | fond dégradé, barre lumineuse à gauche | **arrondis à trait épais**, état actif en **aplat bordé** |
| Pied | bloc utilisateur + bouton rond de déconnexion | **« Se déconnecter » pleine largeur** |
| Séparateurs | lignes pleines | **pointillés** comme la maquette |

**Aucun lien supprimé, aucun rôle modifié, aucune permission touchée.**
Les mêmes entrées, les mêmes URL, les mêmes conditions d'affichage — seule
l'enveloppe visuelle change. La déconnexion reste un **vrai formulaire POST
protégé par CSRF**.

## 3. Ce qui a été étendu aussi

- **Messagerie** (`/messages`) : la colonne des conversations (`chat-side`) prend
  le même dessin — bordure pointillée, coin arrondi, conversation active en aplat.
- **Polices embarquées** : `Baloo 2` et `Pacifico` étaient déclarées uniquement
  dans `creatif.css` ; elles sont maintenant déclarées dans `app.css` en
  `@font-face` pointant sur `app/static/fonts/`. **Aucun appel à Google Fonts**,
  les pages restent identiques hors ligne.

## 4. Thèmes et univers visuels préservés

Les couleurs de la barre ne sont **jamais figées en dur** : elles passent par six
jetons (`--sb-fond`, `--sb-encre`, `--sb-encre-doux`, `--sb-trait`,
`--sb-actif-fond`, `--sb-actif-trait`) dérivés du thème actif.

- **Thème clair** : crème `#fdf8ec`, encre `#2f2a26`, actif pêche `#ffe3c2` — la
  palette exacte de la maquette.
- **Thème sombre** : la palette bleu nuit d'origine est conservée.
- **Univers visuels** (manga, gaming, galaxie…) : `--sidebar-bg` reste
  **prioritaire** (`var(--sidebar-bg, …)`), donc MANGA MODE et les autres
  univers continuent de colorer la barre comme avant.
- Le gabarit ne contient **aucune couleur en dur** : un test le vérifie.

## 5. Accessibilité et mobile

- Contrastes mesurés au navigateur (WCAG 2.2 AA demande 4,5:1 pour le texte) :

| Thème | Élément | Contraste |
|---|---|---|
| clair | lien actif (encre sur pêche) | **11,5 : 1** |
| clair | lien inactif | **5,7 : 1** |
| sombre | lien actif | **19,0 : 1** |
| sombre | lien inactif | **10,9 : 1** |

- Cibles tactiles : **0 élément sous 40 px** à 320, 360, 390 et 430 px.
- Débordement horizontal : **0 px**, tiroir fermé **comme** ouvert.
- Le tiroir mobile affiche le même dessin (logo, médaillon, liens arrondis).
- `aria-label`, `aria-expanded`, `aria-controls` et les sections repliables sont
  inchangés ; le focus clavier reste visible (`:focus-visible`).

## 6. Tests

- `tests/test_v37_sidebar_creative.py` : **12 tests** — structure, profil,
  CSRF, non-régression des liens pour **deux rôles**, sections repliables,
  absence de couleur en dur, jetons CSS, polices locales, messagerie.
- Suite complète : **714 passed** en 246 s.
- Contrôles navigateur sur 16 pages (élève) : aucune erreur console,
  aucun débordement.

Deux corrections de test en cours de route (défauts **des tests**, pas du code) :
comptes créés sans `must_change_password=False` (redirigés vers le changement de
mot de passe) et `/admin` qui répond en 308 vers `/admin/`.

## 7. Déploiement

| Étape | Résultat |
|---|---|
| Sauvegardes avant déploiement | PA 19 890 lignes / Render 18 090 lignes (41 tables) |
| Archive | `app/static/releases/ticmaster-v36b12.tar.gz` (2 038 346 o, 334 fichiers) |
| PythonAnywhere | 5 fichiers, **sha256 identique**, reload OK, `/sante` → 1.011.0 |
| Render | buildCommand repointé sur v36b12, deploy `dep-dboteajm8hqs73f03fd0` → **live en 80 s** |
| `/sante` | PA **1.011.0** · Render **1.011.0** |
| Rendu réel (compte `apprenant`) | logo + médaillon présents, 0 px de débordement, mobile OK |
| `tools/verify.py` | PA **tout conforme** · Render **tout conforme** |

## 8. Captures

- `avant-espace.png` / `apres-eleve-espace.png` — avant / après (thème clair)
- `apres-sombre.png` — thème sombre
- `admin-prof-clair.png` — interface professeur
- `apres-mobile.png`, `apres-mobile-320.png` — tiroir mobile
- `prod-pa-sidebar.png`, `prod-render-sidebar.png`, `prod-pa-mobile.png`,
  `prod-render-mobile.png` — **en production**

## 9. Reste à faire

P5 Intégration et tests → XP, niveaux, badges, récompenses, Battle.

---

# Complément — build 1.012.0 : décorations

> « Je veux que tous les sidebar de navigation soit comme la vue créative avec des styles décoratif »

## Ce qui a été ajouté

| Élément | Description |
|---|---|
| **Étoiles** | deux étoiles à quatre branches en haut de la barre, scintillement lent (4 s) |
| **Trame de points** | grille discrète dans le coin supérieur droit, comme le papier de la maquette |
| **Spirale** | gribouillis de coin en bas à droite |
| **Gribouillis** | trait ondulé sous le médaillon du profil |
| **Mascotte** | le chiot de la vue créative, en pied de barre, avec sa bulle « À bientôt ! » |
| **Sections** | filet pointillé sous chaque titre de section |
| **Liens** | l'icône pivote légèrement au survol ; le lien actif reçoit un point d'encrage |

Tout est en **SVG inline** dans `app/templates/partials/sidebar_deco.html` : aucune
image à télécharger, rendu identique hors ligne.

## Règles respectées

- **Purement décoratif** : chaque élément porte `aria-hidden="true"` et
  `pointer-events: none` — rien n'est annoncé par un lecteur d'écran, rien ne
  bloque un clic.
- **Mouvement réduit** : `prefers-reduced-motion: reduce` coupe toutes les
  animations.
- **Petits écrans** : la spirale disparaît sous 900 px ; la mascotte disparaît
  sous 700 px de hauteur, pour laisser la place aux liens.
- **Lisibilité** : le pied de barre reçoit un fond opaque — sans lui, la liste
  qui défile passait derrière la mascotte (défaut vu sur mobile, corrigé).
- **Thèmes** : en clair, décorations en mandarine `#f97316` ; en sombre, elles
  reprennent la couleur d'accent du thème. Les univers visuels restent intacts.

## Tests ajoutés (4)

- présence des décorations dans le rendu ;
- `aria-hidden="true"` sur **chaque** décoration ;
- `pointer-events: none` et `prefers-reduced-motion` déclarés ;
- fond opaque du pied de barre.

**Suite complète : 718 tests verts** (238 s).

## Déploiement 1.012.0

| Étape | Résultat |
|---|---|
| Sauvegardes | PA 20 158 lignes · Render 18 362 lignes |
| Archive | `ticmaster-v36b13.tar.gz` (2 044 428 o, 336 fichiers) |
| PythonAnywhere | 6 fichiers, sha256 identique, reload OK, `/sante` → 1.012.0 |
| Render | deploy `dep-dboton6c6qcc738o0g0g` → **live en 80 s**, `/sante` → 1.012.0 |
| Rendu réel | mascotte, 2 étoiles, gribouillis présents sur les deux sites, **0 px de débordement** (bureau et mobile, tiroir ouvert) |
| `tools/verify.py` | **tout conforme** sur PA **et** sur Render |

## Nouvelle régression du workspace, réparée avant de commencer

À l'ouverture de ce tour, `app/templates/creatif/`, `app/static/css/creatif.css`,
`app/static/fonts/` et `.venv` avaient de nouveau disparu. Tout a été restauré
depuis `hors-depot/ticmaster-build-1.011.0-deploye-20261109-1434.tar.gz`
**avant** la moindre modification ; la vue créative est intacte.

---

# Complément — build 1.013.0 : les sections deviennent des cartes

> « Mon espace, compétences, suivis, communauté, mon compte pas encore changer...
> Changer tous comme la vue créatif. »

## Le diagnostic

Les groupes de navigation portaient encore le dessin de l'ancienne barre :
**petites capitales grises** (10,7 px, lettres espacées), sans cadre. Dans la vue
créative, chaque bloc est au contraire une **carte arrondie à trait épais** avec
un libellé gras et une pastille pastel. C'est cette différence qui restait
visible — pas les liens eux-mêmes.

## Ce qui a changé

| Élément | Avant | Après |
|---|---|---|
| Section | titre gris en capitales, sans cadre | **carte** arrondie 16 px, trait épais 2 px, fond distinct |
| Libellé | 10,7 px, majuscules, lettres espacées | **0,84 rem gras (800)**, casse naturelle, lisible |
| Pastille d'icône | icône nue 14 px | **carré arrondi 26 px à trait épais**, fond pastel |
| Compteur | pastille transparente | pastille **22 px, trait 2 px**, fond pastel |
| Filet | aucun | **pointillé** sous le titre, comme la maquette |
| Section active | rien | **bordure à l'encre/accent** pour situer la page |

Les cinq pastels de la maquette sont réutilisés tels quels en thème clair :
`#ffe3c2` (pêche), `#dbeafe` (bleu), `#fef3c7` (jaune), `#fde2e4` (rose),
`#dcfce7` (vert). En thème sombre, ils sont dérivés de la couleur d'accent du
thème, pour rester lisibles sans éblouir.

## Deux défauts trouvés et corrigés

1. **Libellé tronqué** : « Espace professe… » dans le menu du professeur. Le
   titre passe maintenant à la ligne (`white-space: normal`) — vérifié : aucun
   titre tronqué sur les deux rôles.
2. **Carte coupée par le pied** : on ne voyait pas qu'il restait du contenu à
   faire défiler. Le pied de barre reçoit une **ombre portée supérieure** qui
   marque la séparation.

## Mesures

- Contrastes du libellé de section : **13,9 : 1** en thème clair (AA = 4,5).
- Mobile 320 / 390 / 430 px, 8 pages testées : **5 cartes**, **0 px de
  débordement**, **0 cible sous 40 px**, **0 titre tronqué**.
- **723 tests verts** (5 nouveaux) en 339 s.
- Thème sombre, thème clair et interface professeur vérifiés en capture.

## Déploiement 1.013.0

| Étape | Résultat |
|---|---|
| Sauvegardes | PA 20 424 lignes · Render 18 632 lignes |
| Archive | `ticmaster-v36b14.tar.gz` (2 047 058 o, 336 fichiers) |
| PythonAnywhere | 4 fichiers, sha256 identique, reload OK, `/sante` → 1.013.0 |
| Render | deploy `dep-dbou9n6417fc739e3l6g` → **live en 80 s**, `/sante` → 1.013.0 |
| Rendu réel | 5 cartes, titres « Mon espace / Compétition / Suivi / Communauté / Mon compte », 0 px de débordement |
| `tools/verify.py` | **tout conforme** sur PA **et** sur Render |
