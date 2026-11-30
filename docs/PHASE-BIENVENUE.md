# Pages de bienvenue premium — build 1.022.0

> Demande du propriétaire (11/11/2026) :
> « Intégrer les trois images de bienvenue fournies… Chaque catégorie d'utilisateur doit
> avoir sa propre image… Afficher l'image correspondante en grand format comme
> arrière-plan principal. Ajouter un bouton interactif “CONTINUER” directement sur
> l'image… Ne pas mélanger les images. Ne recrée pas les images et ne modifie pas leurs
> textes, leurs illustrations ou leurs couleurs. »

Version initiale (1.021.0) : page de bienvenue dessinée en CSS/SVG.
Version actuelle (1.022.0) : **les trois affiches fournies** remplacent ce dessin.

---

## 1. Ce qui a changé

| | Build 1.021.0 | **Build 1.022.0** |
|---|---|---|
| Visuel | feuille de papier crème dessinée | **l'affiche du rôle**, fournie par le propriétaire |
| Bouton | bouton du site | **posé sur la pastille déjà dessinée dans l'image** (coordonnées mesurées au pixel) |
| Chrome | en-tête public | **aucun** : ni en-tête, ni menu, ni pied de page, ni statistiques |
| Titre | prénom + phrase | affiche seule ; le texte reste dans le HTML pour les lecteurs d'écran |

## 2. Les trois affiches

| Rôle | Fichier | Dimensions | Bouton dessiné (mesuré) |
|---|---|---|---|
| Élève (`user`) | `etudiants` | 1066 × 1842 | gauche 28,14 % · haut 80,35 % · 45,50 × 7,00 % |
| Professeur (`admin`) | `professeurs` | 1074 × 1842 | gauche 29,98 % · haut 80,35 % · 44,69 × 7,00 % |
| Fondateur (`super_admin`) | `super-administrateur` | 1124 × 1842 | gauche 30,34 % · haut 80,40 % · 42,35 × 6,95 % |

Ces pourcentages sont **mesurés** (remplissage par diffusion depuis un point de la
pastille, sur les fichiers d'origine) et vivent dans `app/blueprints/bienvenue.py` :
une seule source de vérité, reprise par la feuille de style via des variables CSS.
Le bouton est ensuite resserré de ~1 % de chaque côté pour laisser respirer le liseré
lumineux déjà présent dans l'image — c'est ce qui le fait « fondre » dans l'affiche
plutôt que flotter dessus.

Images livrées en quatre formats, **sans aucune retouche** des illustrations, des textes
ou des couleurs :

| | original PNG | WebP pleine taille | WebP 720 px (téléphone) | JPEG (repli) |
|---|---|---|---|---|
| élèves | 1,6 Mo | 179 Ko | 112 Ko | 290 Ko |
| professeurs | 1,7 Mo | 180 Ko | 114 Ko | 294 Ko |
| fondateur | 2,0 Mo | 211 Ko | 127 Ko | 342 Ko |

## 3. Le parcours

```
Connexion (/auth/connexion ou formulaire de l'accueil public)
        │  attempt_login() → session serveur + journal d'audit
        ▼
sign_in_response()                    ← point de passage unique
        │
        ├── ?next= interne → la page demandée (lien profond respecté)
        │
        └── sinon → /bienvenue            ← L'AFFICHE DU RÔLE
                        │  bouton « Continuer »
                        ▼
                  tableau de bord du rôle
```

- **Rôle lu côté serveur** (`g.user.role`) : l'URL ne peut pas changer l'affiche.
  `GET /bienvenue?role=super_admin&affiche=professeurs` sert toujours l'affiche de
  l'élève — testé.
- **Destination bornée au périmètre du rôle** : un élève ne peut pas être déposé dans
  `/admin/…`, un administrateur ne l'est pas dans l'espace élève. Les routes gardent
  leurs propres permissions ; ceci ferme la porte en amont.
- **Une seule fois** : la page ne se réaffiche pas à chaque visite. `/bienvenue?revoir=1`
  (ou *Mon compte → Message de bienvenue*) la remontre.
- **Compte neuf** : le changement de mot de passe temporaire passe d'abord, l'affiche
  vient juste après.

## 4. Le bouton « Continuer »

- **Posé sur la pastille dessinée** : mêmes proportions, même arrondi (`border-radius:
  100vmax`), position en pourcentage de l'affiche. À toutes les tailles, il reste
  exactement sur le dessin (mesuré : 320 / 360 / 390 / 430 / 768 / 1440 / paysage).
- **Taille liée à l'affiche**, pas à la fenêtre (`cqw`) : le mot garde ses proportions
  quelle que soit la largeur d'écran.
- **Effet lumineux au survol** (souris uniquement), **appui** qui enfonce la touche
  (`scale(.972)`), **flèche** qui glisse, **deux pulsations** discrètes pour inviter au
  clic, puis **effet de sortie** de 210 ms avant d'ouvrir le tableau de bord.
- **Cible tactile élargie** de 6 à 10 px au-delà du dessin : sur un petit téléphone le
  bouton mesure 34 px de haut, la zone touchable reste confortable.
- **Clavier** : `Entrée` et `Espace` suffisent ; `Maj/Ctrl/Cmd + clic` ouvre dans un
  nouvel onglet sans être intercepté.
- **`prefers-reduced-motion`** : toutes les animations et la transition de sortie
  disparaissent.

## 5. Design et affichage

- L'affiche garde **son ratio exact** (`aspect-ratio: 1066 / 1842`) et se réduit pour
  tenir dans la hauteur d'écran : **aucun étirement, aucun rognage**, `object-fit:
  contain`.
- Pas de défilement latéral : mesuré à 320, 360, 390, 430, 768, 844 (paysage) et 1440 px,
  **0 px de débordement** — le halo du rôle est désormais peint dans le fond de page, plus
  dans un bloc qui dépassait.
- Fond bleu nuit rehaussé du halo du rôle (bleu pour élèves et professeurs, violet pour le
  fondateur), repris des couleurs des affiches.
- Chargement : `<link rel="preload">` sur l'affiche du rôle, `srcset`/`sizes` pour servir
  la version 720 px sur téléphone, `width`/`height` déclarés (aucun saut de mise en page),
  `fetchpriority="high"`.
- **Repli** : si l'image ne charge pas, le texte de l'affiche s'affiche sur un fond aux
  couleurs du rôle — la page reste lisible et le bouton reste utilisable.

## 6. Accessibilité

- Un seul `<h1>`, texte de l'affiche complet dans le HTML (invisible à l'œil, lu par les
  lecteurs d'écran) ; l'image est donc déclarée décorative (`alt=""`).
- Zone de focus visible (contour blanc 3 px), ordre de tabulation trivial (un seul lien).
- Contraste renforcé disponible (`prefers-contrast: more`).
- `noindex` : cette page n'a rien à faire dans un moteur de recherche.

## 7. Sécurité

- Affiche **et** destination décidées côté serveur ; aucune valeur de rôle ne vient de
  l'URL ou du navigateur.
- `?next=` : interne uniquement (`is_safe_url`), jamais `/auth/`, `/static/`, `/api/`,
  et **borné au périmètre du rôle**.
- Page fermée aux visiteurs non connectés (`login_required` → connexion, avec retour).
- **Aucune écriture en base** : la page ne journalise rien, ne crée rien (testé : le
  nombre de lignes d'`audit_logs` est identique avant/après).
- Aucune ressource distante : ni police, ni script, ni image tiers.

## 8. Fichiers

| Fichier | Nature |
|---|---|
| `app/blueprints/bienvenue.py` | réécrit · les 3 affiches, leurs mesures, la destination bornée |
| `app/templates/bienvenue/index.html` | réécrit · page autonome (sans en-tête ni pied de page) |
| `app/static/css/bienvenue.css` | réécrit · affiche, bouton posé, repli, adaptations |
| `app/static/img/bienvenue/*` | nouveau · 12 fichiers (PNG, WebP, WebP 720, JPEG × 3 rôles) |
| `app/blueprints/auth.py` | inchangé depuis 1.021.0 (passage par `/bienvenue`) |
| `tests/test_v45_bienvenue.py` | réécrit · **22 tests** |
| `tests/test_v33c_pseudo.py` | 1 assertion adaptée à l'affiche |
| `app/version.py`, `tools/verify.py` | build 1.022.0 |

## 9. Vérifications

| Contrôle | Résultat |
|---|---|
| Tests automatisés | **835 verts, 0 échec** (828 avant ce build) |
| Parcours local (navigateur réel) | 3 rôles × 7 tailles d'écran ; bouton **dans l'image** et **dans l'écran** à chaque fois ; 0 débordement |
| Appui réel sur le bouton | élève → `/espace` · professeur → `/admin/` · fondateur → `/admin/` |
| Touche `Entrée` | les trois rôles arrivent bien à leur espace |
| PythonAnywhere | `/sante` = **1.022.0** ; parcours réel des 3 comptes ; **`verify.py` : conforme** |
| Render | déploiement `dep-dbq7pi3bc2fs7397itp0` **live** ; `/sante` = 1.022.0 ; parcours réel des 3 comptes ; **`verify.py` : conforme** |

## 10. Incident du 11/11/2026 (consigné)

En reprenant le travail, l'espace de travail a été trouvé **incomplet** : 61 fichiers du
build 1.021.0 manquaient ou étaient revenus à leur état d'avant (dont `auth.py`,
`base.html`, `hero.css`, `bibliotheque.py`, les polices locales). Le dépôt a donc été
**réaligné sur l'archive de production `v36b25`**, puis le travail 1.022.0 réappliqué
par-dessus. Contrôle final : le seul écart entre l'espace de travail et l'archive 1.021.0
concerne les trois fichiers de la page de bienvenue — ceux du nouveau build.

Leçon retenue : avant toute modification, comparer l'arbre à l'archive réellement servie.
