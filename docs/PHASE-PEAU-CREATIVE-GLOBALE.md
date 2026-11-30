# Phase « peau créative globale » — build 1.014.0

**Date de livraison :** 9 novembre 2026
**Version :** V3.6 — build **1.014.0**
**Libellé :** *Peau créative sur toute l'interface — pages publiques, espace, administration, thème clair par défaut*

---

## 1. La demande, comprise et élargie

Message de l'utilisateur : **« Je veux que toute l'interface dans tous les angles de mon site soit comme la vue créative. »**
Après une livraison partielle (barre latérale seulement, builds 1.011.0 → 1.013.0), la demande a été
reprise **à l'échelle du site entier** : chaque écran doit partager le même dessin que la vue créative —
papier crème, traits épais à l'encre, cartes arrondies à ombre pleine, titres Baloo 2, pastilles pastel,
filets pointillés.

## 2. Inventaire des écrans traités

| Famille | Écrans |
|---|---|
| Public | accueil `/`, `/decouvrir`, `/a-propos`, en-tête public, pied de page |
| Accès | `/auth/connexion`, mot de passe oublié, réinitialisation, changement de mot de passe |
| Espace élève | accueil, cours, bibliothèque, exercices, battle, classement, notifications, bulletin, messages, progression, emploi du temps, devoirs |
| Enseignant / admin | tableau de bord, notes, administration, super admin, `/sante` |
| Système | palette de commandes (⌘K), boîtes de confirmation, barre supérieure, onglets mobiles, pagination |

## 3. Ce qui a été posé (feuille de style unique)

Tout est porté par `app/static/css/app.css` — **aucune reconstruction**, aucun gabarit remplacé.

### §41 — peau globale
- Jetons `--cr-papier`, `--cr-carte`, `--cr-carte-2`, `--cr-encre`, `--cr-encre-doux`, `--cr-trait`,
  `--cr-trait-fort`, `--cr-mandarine`, `--cr-mandarine-clair`, `--cr-peche`, `--cr-bleu`, `--cr-jaune`,
  `--cr-rose`, `--cr-vert`, `--cr-ombre: 0 6px 0`, `--cr-ombre-sm`, `--cr-rayon(‑sm)`.
- Remappage des jetons historiques (`--bg`, `--surface`, `--line`, `--text`, `--accent`, `--grad`,
  `--font`, `--radius*`) : **rien n'est supprimé**, tout le site hérite du nouveau dessin.
- Composants : `.card` (bordure 2 px, rayon 20, ombre pleine), `.btn` (pilule à enfoncement), champs,
  badges, tableaux, alertes, héros, modales, `.cmdk-dialog`, `.confirm-dialog`, barre supérieure,
  pied de page, onglets mobiles, `.pager-btn`.

### §41.18 / §41.19 — données et encarts
- `.bar-chart .bar > span` en mandarine bordée `#b45309`, rayon 10/10/4 ; `.chart-bars`, `.score-ring`,
  `.progress` accordés.
- `.card--callout` en jaune pastel, `.card--glow` en pêche.

### §42 — pages publiques et écrans d'accès
- `.public-header` crème à filet pointillé, navigation en pilules (active en pêche).
- `.home-hero` : halo bleu et grille supprimés ; orb pêche à trait noir épais (animation coupée),
  `.orb-chip` en pastilles.

### §42.5 — carte de connexion
- `.login-card` papier `#fffdf7`, bordure encre 2 px, ombre pleine ; halo masqué.
- Titre `.login-welcome` en Baloo 800 ; lien `Aupairworld MADA` en mandarine `#b45309` ; logo d'en-tête
  repeint en mandarine.

### §42.6 / §42.7 — accessibilité
- `.orb`, `.pillar`, `.about-card`, `.discover-card` accordés.
- **§42.7** : les boutons pleins passent d'un texte blanc (2,8:1 avec l'orange — sous le seuil WCAG AA)
  à une **encre foncée `#241000` → 5,2:1**. C'était le seul contraste fautif relevé par mesure.

### Thème
- **Le thème clair devient le défaut** (`base.html`, `base_public.html`, `app.js`,
  `<meta name="theme-color">` = `#fdf8ec`, sombre = `#171310`) : la peau créative est un papier crème,
  un défaut sombre l'aurait masquée.
- Le choix de l'utilisateur reste **toujours prioritaire** : `theme_pref` (profil) puis
  `localStorage['tic-theme']` ; le thème sombre reste à un clic.
- Les univers visuels `data-event` (manga actif en production) **gardent la priorité** : toutes les
  surcharges claires sont écrites en `[data-theme="light"]:not([data-event])`.

## 4. Vérifications exécutées

| Contrôle | Résultat |
|---|---|
| Suite complète `pytest -q` | **744 passed** en 261,51 s |
| Nouveaux tests `tests/test_v38_peau_creative.py` | **21 passed** (jetons, composants, priorités `data-event`, thème par défaut) |
| Test v3.4 du thème initial | réécrit pour la nouvelle règle (clair par défaut, choix enregistré prioritaire) |
| Captures Playwright local — 12 écrans élève × 1440 / 390 px | 200 partout, **0 px de débordement**, `data-theme="light"` |
| Pages publiques local (accueil, connexion, découvrir, à propos) | 200 ×4, conformes à la maquette |
| Admin local (clair + sombre) | cohérent, mandarine conservée |
| **Contrastes mesurés en production** (5 écrans) | **aucun < 4,5:1** après §42.7 |
| `/sante` PythonAnywhere | build **1.014.0** |
| `/sante` Render | build **1.014.0** |
| `tools/verify.py` PythonAnywhere | **tout est conforme** |
| `tools/verify.py` Render | **tout est conforme** |
| Capture production (PA + Render) | fond `#fdf8ec`, Baloo 2, boutons orange/encre, 0 px de débordement |

## 5. Sauvegarde et publication

- Sauvegarde avant migration : `production-pythonanywhere-avant-1.014.0.json.gz` (4 327 723 o,
  41 tables, 20 679 lignes) et `production-render-avant-1.014.0.json.gz` (8 890 394 o, 41 tables,
  18 902 lignes).
- Archive de déploiement : `app/static/releases/ticmaster-v36b15.tar.gz` (2 054 428 o, 337 fichiers,
  **aucun** `.env` / `.db` / `instance/`).
- PythonAnywhere : 8 fichiers envoyés (CSS, JS, `base.html`, `base_public.html`, `version.py`,
  `verify.py`, archive), sha256 vérifiés, rechargement 200.
- Render : `buildCommand` pointé sur v36b15, déploiement `dep-dbovfhjbc2fs73dbh0s0` → **live** en 90 s.

## 6. Compatibilité et non-régression

- Aucun fichier, table, compte ni fonctionnalité supprimé ; aucune migration de schéma.
- Python/Jinja + JS vanilla uniquement — **pas de React**.
- Thème clair, thème sombre, univers visuels `data-event`, desktop, tablettes et mobile Android
  (390 px, ainsi que 320/360/375/430 px lors des passes précédentes) : cohérents.
- Rôles et permissions inchangés.

## 7. Points restants (hors périmètre de ce build)

- Base PostgreSQL Render : **expire le 27/11/2026** — à renouveler ou migrer avant cette date.
- Rotation du mot de passe fondateur ; nettoyage des comptes de test `sess.*`.
- Segments suivants du plan : P5 intégration, PWA (16), accessibilité WCAG 2.2 AA complète (17),
  statistiques (18), intégration Super Admin (19), performances (20).
