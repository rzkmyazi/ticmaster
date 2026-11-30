# Build 1.024.0 — Connexion premium : les affiches officielles et de vrais champs

> Version **V3.6**, build **1.024.0** — 11 novembre 2026.
> Le formulaire de connexion n'est plus dessiné : les deux affiches fournies par
> le fondateur deviennent l'arrière-plan officiel de `/auth/connexion`, et les
> champs sont de véritables éléments HTML posés exactement sur les pastilles
> dessinées.

## 1. Ce qui change pour l'utilisateur

| Avant | Après |
|---|---|
| carte de connexion standard (`login-card`) sur fond dégradé | affiche **PC** (paysage) ou **Android** (portrait), en plein écran, jamais déformée |
| champs dessinés dans l'image | **vrais champs** : saisie, focus, clavier, lecteur d'écran |
| « Connexion sécurisée (HTTPS) » | **« Votre espace, votre réussite »** + médaille de diplôme |
| bouton dessiné | bouton HTML : lueur cyan, survol, **indicateur de chargement**, anti double soumission |
| erreur affichée dans la carte | **bandeau flottant** en haut, `role="alert"`, sans détail technique |

L'identité est intacte : bleu électrique, cyan néon, personnages et bâtiment de
l'affiche ne sont jamais recouverts par un panneau.

## 2. Comment les champs tombent juste

Les deux affiches ont été **mesurées au pixel**, puis chaque contrôle est placé
en **pourcentage de l'image**, jamais en pixels fixes.

### Affiche PC — 3840 × 2976 (rapport 1,29032)

| Élément | Boîte dans l'image | Position CSS |
|---|---|---|
| identifiant | x 2561→3729, y 1336→1504 | `left 66,693 % · top 44,892 % · 30,417 % × 5,645 %` |
| mot de passe | x 2561→3729, y 1564→1732 | `top 52,554 %` |
| options | y 1798→1855 | `top 58,800 %` |
| bouton | x 2599→3712, y 1948→2157 | `left 67,550 % · top 65,250 % · 29,250 % × 7,250 %` |
| mention | y 2271→2412 | `top 75,000 %` |

### Affiche Android — 1865 × 3840 (rapport 0,48568)

| Élément | Boîte dans l'image | Position CSS |
|---|---|---|
| identifiant | x 196→1772, y 2340→2530 | `left 10,509 % · top 60,938 % · 84,450 % × 4,948 %` |
| mot de passe | y 2580→2776 | `top 67,188 %` |
| options | y 2807→2873 | `top 71,900 %` |
| bouton | x 196→1772, y 2925→3140 | `top 76,170 %` |
| mention | y 3170→3400 | `top 82,400 %` |

### Le cadre : couvrir sans jamais déformer

```css
--h: clamp(100vh, calc(100vw / var(--r)), var(--cap));   /* hauteur du cadre */
top: clamp(calc(100vh - var(--h)), calc(50vh - var(--card-c) * var(--h)), 0px);
```

* `--r` est le rapport **exact** de l'affiche : le cadre et l'image ont le même
  rapport, donc **aucune déformation** et une correspondance 1:1 entre les
  pourcentages CSS et les pixels de l'image.
* `--cap` (149 vh en paysage, 196 vh en portrait) empêche le cadre de devenir
  si haut que la carte dessinée sortirait de l'écran (écrans ultra-larges).
* `top` recadre verticalement en gardant le **centre de la carte** visible.
* L'espace éventuellement laissé sur les côtés est rempli par un dégradé de la
  même famille de bleus — jamais du noir, jamais une déformation.

## 3. Les anciens dessins, proprement retirés

Les pastilles de saisie et le bouton dessinés **ne sont pas effacés** : les
contrôles HTML, opaques et de même forme (pastille blanche, bouton bleu
arrondi), se posent exactement dessus et les recouvrent — c'est le recouvrement
le plus propre possible, sans raccord.

Trois bandes changeaient de contenu et ont donc été **effacées** dans les
fichiers WebP par `preparer_images_login.py` :

* la ligne « Se souvenir de moi / Mot de passe oublié ? » ;
* le séparateur « ou » (il n'existe qu'un seul mode de connexion) ;
* la pastille « Connexion sécurisée (HTTPS) », remplacée par la mention.

Technique : interpolation verticale **colonne par colonne** entre la ligne
au-dessus et la ligne en dessous du rectangle, chacune lissée par médiane
horizontale (fenêtre 11 px) pour gommer les liserés. Le dégradé du panneau est
conservé : ni bande grise, ni ligne fantôme, ni couture visible.

Les **originaux 4K ne sont jamais versionnés** ; seules les versions WebP
(720/900/1440/2560 px) et un repli JPEG 1920/1080 entrent dans le dépôt.

## 4. Poids et chargement

| Fichier | Poids |
|---|---|
| `pc-2560.webp` | 473 Ko |
| `pc-1440.webp` | 246 Ko |
| `pc-900.webp` | 134 Ko |
| `pc-720.webp` | 97 Ko |
| `pc-1920.jpg` (repli) | 487 Ko |
| `android-1440.webp` | 298 Ko |
| `android-900.webp` | 178 Ko |
| `android-720.webp` | 137 Ko |
| `android-1080.jpg` (repli) | 338 Ko |
| **total** | **2 393 Ko** |

`<picture>` choisit l'affiche **et** la largeur : un téléphone ne télécharge que
l'affiche portrait, un ordinateur que l'affiche paysage. `fetchpriority="high"`
place l'image en tête de chargement ; si aucune image n'arrive, un dégradé de
secours prend le relais (`.login-scene--repli`).

## 5. Ce qui n'a pas été touché

* l'authentification elle-même (`app/blueprints/auth.py`) : Argon2id, sessions,
  limitation de tentatives, redirection par rôle — **aucune ligne modifiée** ;
* les tableaux de bord Étudiant, Professeur, Super Administrateur ;
* la gestion des utilisateurs ;
* les pages de bienvenue personnalisées (1.021.0 → 1.023.0) ;
* la carte de connexion de la page d'accueil (`partials/login_form.html`), qui
  reste en place pour les visiteurs non connectés.

Seule modification hors de la page : `base_public.html` reçoit un bloc
`body_class` vide (rétro-compatible), pour que la scène puisse occuper tout
l'écran sans barre de navigation.

## 6. Accessibilité

* `<h1 class="sr-only">` et libellés `<label class="sr-only">` pour chaque champ ;
* `aria-describedby` vers l'aide « les majuscules ne changent rien » ;
* `aria-required`, `aria-invalid` en cas d'erreur ;
* bandeau d'erreur en `role="alert" aria-live="assertive"` ;
* bouton œil avec `aria-pressed` et libellé qui bascule ;
* focus visible : anneau cyan + liseré bleu sur tous les contrôles ;
* `prefers-reduced-motion` : plus d'animations d'apparition ni d'éclat ;
* ordre de tabulation naturel : retour accueil → identifiant → mot de passe →
  œil → se souvenir → mot de passe oublié → se connecter.

## 7. Tests

### Tests automatiques

```text
tests/test_v46_connexion_scene.py   7 passed
tests/test_app.py                 114 passed
tests/test_v27_connexion.py        15 passed
tests/test_v33c_pseudo.py          16 passed
suite complète                    852 passed
```

### Vérifications dans un vrai navigateur (Playwright + Chromium)

```text
20/20 vérifications réussies
  aucun mot de passe dans le HTML
  CSRF présent, action vers Flask
  mention remplacée / ancienne mention absente
  afficher puis masquer le mot de passe
  identifiants faux : bandeau d'erreur, sans détail technique
  identifiant conservé après l'erreur
  bouton désactivé + indicateur pendant l'envoi
  apprenant → /espace     prof → /admin/     chef → /admin/
  cookie de session httpOnly posé pour les trois rôles
  reconnexion inutile évitée quand la session est ouverte
```

### Débordements mesurés (aucun)

| Écran | débord. X | débord. Y | champs |
|---|---|---|---|
| 1920×1080 | 0 | 0 | 584 × 84 px, texte 22,3 px |
| 1440×900 | 0 | 0 | 438 × 63 px, texte 16,7 px |
| 1366×768 | 0 | 0 | 415 × 60 px |
| 768×1024 (tablette) | 0 | 0 | 649 × 78 px |
| 430×932 | 0 | 0 | 382 × 46 px |
| 390×844 | 0 | 0 | 346 × 44 px |
| 360×800 | 0 | 0 | 328 × 44 px |
| 320×700 | 0 | 0 | 287 × 44 px |
| 844×390 (paysage) | 0 | 0 | 228 × 44 px |

Cibles tactiles : **44 px minimum** partout (les pastilles dessinées font
41,8 px sur un téléphone de 390 px ; la hauteur minimale du champ les dépasse
légèrement, ce qui reste invisible).

## 8. Fichiers livrés

```text
app/static/img/login/      9 fichiers (WebP + repli JPEG), 2 393 Ko au total
app/static/css/login-scene.css       feuille dédiée (~290 lignes)
app/templates/auth/login.html        scène + formulaire réel
app/templates/base_public.html       bloc body_class (rétro-compatible)
tests/test_v46_connexion_scene.py    7 tests de non-régression
app/version.py                       BUILD 1.024.0
tools/verify.py                      libellé attendu mis à jour
```

## 9. Retour arrière

Il suffit de restaurer `app/templates/auth/login.html` et de retirer la feuille
`login-scene.css` : la carte d'origine (`partials/login_form.html`) est intacte
et toujours utilisée par l'accueil. Aucune migration de base, aucun changement
de modèle, aucune donnée touchée.

## 10. Mise en ligne

| Étape | Résultat |
|---|---|
| Archive de release | `app/static/releases/ticmaster-v36b29.tar.gz` — 11 820 683 octets, 382 entrées, **0 secret** |
| PythonAnywhere | 18 fichiers envoyés (`18/18`, HTTP 200/201), `/reload/` → `{"status":"OK"}` |
| PA `/sante` | `V3.6 build 1.024.0` — « Connexion premium : affiches officielles et vrais champs HTML » |
| Render | `buildCommand` → `v36b29`, déploiement `dep-dbqaeqd9fdbs73ds13v0` → **live** |
| Render `/sante` | `V3.6 build 1.024.0` |
| `tools/verify.py` | **580 contrôles ✔ / 0 ✘** sur les deux hôtes — « Bilan : tout est conforme ✔ » |

### Parcours réel en navigateur, sur les deux hôtes

```text
aupairworldmada.pythonanywhere.com   /auth/connexion → connexion → /bienvenue → /espace
ticmaster.onrender.com         /auth/connexion → connexion → /bienvenue → /espace
```

### Incident attrapé en production (et corrigé avant clôture)

La première mise en ligne (archive `v36b28`) avait une régression CSS : les
sélecteurs de la feuille de la scène fusionnaient par erreur `.remember` et
`.login-options`, si bien que « Se souvenir de moi » occupait toute la largeur
et que « Mot de passe oublié ? » passait à la ligne. Repéré sur la capture
réelle de `aupairworldmada.pythonanywhere.com`, corrigé (`flex-wrap: nowrap`,
largeur automatique du label), revérifié aux largeurs 1440, 390 et 320 px, puis
redéployé : archive `v36b29` sur les deux hôtes. **Les captures finales
ci-dessus montrent la version corrigée.**

## 11. Ce qu'il reste à faire (segments suivants)

1. contrôle en lecture seule de `post_comments.parent_id` sur Neon ;
2. P5 — intégration ;
3. PWA (16), accessibilité WCAG 2.2 AA (17), statistiques (18),
   intégration Super Admin (19), performances (20).

---

# Build 1.024.1 — la carte de connexion arrive aussi sur l'accueil

## 12. Pourquoi ce correctif

Le build 1.024.0 avait bien transformé **`/auth/connexion`**, et les deux
serveurs renvoyaient le bon HTML (vérifié : `login-scene`, `Votre espace, votre
réussite`, plus aucune trace de « Connexion sécurisée »).

Mais un visiteur n'arrive pas sur `/auth/connexion` : il arrive sur **`/`**,
la page d'accueil. Or celle-ci affichait **sa propre carte de connexion** —
l'ancienne, générique (`partials/login_form.html`) — et **aucun lien** ne
menait à la nouvelle page. D'où l'impression, parfaitement justifiée, que
« la page de login n'a pas changé ». C'était le premier écran du site, et
c'est lui qu'il fallait habiller.

## 13. Ce qui change

* L'accueil affiche désormais **la même carte-affiche** que `/auth/connexion` :
  même sceau, même « Connexion », mêmes pastilles, même bouton, même mention.
* La carte est la **découpe exacte du panneau de l'affiche** (`carte.webp`,
  878 × 1274, rapport 0,6892 conservé), pas une reconstruction.
* Les **vrais champs** se posent en pourcentage de cette découpe et recouvrent
  les pastilles dessinées — aucun double formulaire.
* Le mot de bienvenue « Bienvenue sur TIC MASTER_Aupairworld MADA » et
  « Connectez-vous pour poursuivre votre apprentissage. » restent affichés,
  juste sous la carte, ainsi que les deux encadrés d'explication (première
  connexion, aucune inscription publique).
* La barre de navigation et le pied de page pointent maintenant vers
  `/auth/connexion` (avant : `/#connexion`), et la section « La plateforme »
  offre un bouton **« Se connecter à mon espace »**.

## 14. Mesures de la découpe (878 × 1274 px)

| Élément | Position dans la carte |
|---|---|
| pastille identifiant | x 5,3 % → 94,9 % · y 38,85 % → 48,19 % |
| pastille mot de passe | y 51,5 % → 60,05 % |
| « Se souvenir de moi » / lien | y 60,6 % → 65,4 % |
| bouton dessiné | x 7,63 % → 93,85 % · y 71,19 % → 81,95 % |
| emplacement de la mention | y 85,2 % → 91,7 % |

Les champs réels occupent `left 4,95 % · largeur 90,1 %` (identifiant et mot de
passe), `top 38,25 %` et `49,15 %` : ils **couvrent entièrement** le dessin,
halo compris. Le bouton HTML occupe `left 6 % · largeur 89,5 % · top 70,4 % ·
hauteur 12,4 %`.

Les tailles de texte suivent la largeur de la carte grâce aux **unités de
conteneur** (`cqw`) : 19 px sur ordinateur, 16 px sur un téléphone de 390 px —
lisible partout, sans jamais déborder.

## 15. Poids

| Fichier | Poids |
|---|---|
| `carte.webp` (878 px) | 68 Ko |
| `carte-560.webp` | 37 Ko |
| `carte-360.webp` | 22 Ko |

Un téléphone ne télécharge que la version 360 ou 560 px.

## 16. Vérifications

```text
tests/test_v46_connexion_scene.py        9 passed (dont 3 nouveaux sur l'accueil)
20/20  vérifications navigateur — page /auth/connexion (3 rôles, erreurs, œil, chargement)
11/11  vérifications navigateur — PAGE D'ACCUEIL :
         carte-affiche présente et image réellement chargée (440 px)
         ancienne mention absente
         afficher / masquer le mot de passe
         identifiants faux → bandeau d'erreur
         bouton désactivé + « CONNEXION EN COURS… »
         apprenant → /espace · prof → /admin/ · chef → /admin/
         lien vers /auth/connexion depuis les pages publiques
0 px de débordement horizontal (1440 et 390 px)
```

## 17. Incident de session (et sa réparation)

Au début de cette reprise, le dossier de travail avait été remplacé par une
version **antérieure** (355 fichiers, sans les images de connexion). Il a été
reconstruit **à l'identique** depuis l'archive de production
`ticmaster-v36b30.tar.gz`, puis `.env` et `.env.local` ont été remis en place.
Aucune donnée, aucun compte, aucune table n'a été touché.

---

## 18. La photographie devient la page de connexion (build 1.025.0)

### 18.1 Ce qui a été demandé
Remplacer le design de la page de connexion **et de la page d'accueil** par la
photographie fournie : étudiante devant le bâtiment TIC MASTER, logo en haut,
vagues et signature en bas. Champs de **vrais composants HTML**, bouton
« Se connecter » néon avec reflets animés, **suppression des icônes sociales
sans remplacement**, deux compositions réelles (Android / PC), parcours et
sécurité inchangés.

### 18.2 Décision de méthode : recouvrir, jamais effacer
Le premier essai consistait à effacer le panneau dessiné (titre, deux champs,
options, bouton) par interpolation. Résultat : bandes horizontales visibles et
halos résiduels — la photo n'est pas un aplat, l'interpolation se voit toujours.

La méthode retenue : **la photographie reste intacte**, et le panneau dessiné
est **recouvert** par le verre bleu nuit de l'interface (dégradé + flou). C'est
plus propre, et c'est aussi la garantie qu'aucun ancien texte ne peut
réapparaître ou se dédoubler. Seule modification du fichier : les **trois
icônes sociales** du bas gauche, retirées par recopie en miroir d'un morceau de
vague sain avec masque fondu de 26 px — couture invisible (`preparer_photo_login.py`).

### 18.3 Deux compositions, pas un étirement
* **Téléphone** : la photo occupe tout l'écran (`object-fit: cover`, portrait
  852 × 1846), le panneau vitré se pose en bas, le visage reste visible, le
  bandeau des vagues et la signature demeurent sous le panneau.
* **Ordinateur** : composition paysage. Cadrage **dédié** `connexion-pc.webp`
  (852 × 987) qui s'arrête avant le panneau dessiné, complété vers le bas par
  un fondu flou vers le bleu nuit : le logo et l'enseigne restent entiers,
  aucune couture. Panneau vitré à gauche (max 400 px), filet lumineux à la
  jonction, photo à droite sur 54 % de la largeur.

### 18.4 Le bouton
`lp-pulse` (halo qui respire), `lp-sheen` et `lp-sheen-2` (deux reflets qui
traversent le bouton à contre-temps), `lp-btn-in` (apparition). Piège réel
rencontré : `animation-fill-mode: both` figeait `transform`, ce qui annulait
silencieusement le survol **et** l'enfoncement — corrigé en `backwards`.
État d'envoi : libellé « Connexion en cours… » avec indicateur `lp-spin`,
bouton opaque (aucun composant dessiné ne réapparaît), double envoi bloqué.

### 18.5 Ce qui n'a pas changé
Authentification (`attempt_login`, Argon2id), sessions serveur révocables,
cookie `httpOnly`, CSRF, limitation par IP, verrouillage de compte, rôles,
permissions et redirections (`/espace`, `/admin/`, sas de bienvenue).
Aucun système de connexion parallèle, aucune inscription publique, aucun mot de
passe exposé côté navigateur.

### 18.6 Bannière personnalisée : déplacée, pas supprimée
L'accueil devient la page de connexion ; la bannière publiée par le fondateur
(« Élèves de TIC MASTER en salle informatique ») ne peut plus y figurer sans
casser la composition. Elle est donc **servie par `/decouvrir`** — bouton
« Découvrir la plateforme » de la scène — et l'aperçu du brouillon dans
l'administration rend désormais ce même gabarit. Rien n'est retiré de l'espace
d'administration.

### 18.7 Contrôles
* `tests/test_v46_connexion_scene.py` réécrit : **15 tests** (scène, cadrages,
  fichiers optimisés, absence des icônes sociales, textes du modèle, bouton,
  accessibilité, bannière conservée, build).
* Suite complète : **860 tests** verts.
* Navigateur (`test_connexion_photo.py`) : **50/50** — deux compositions,
  0 px de débordement à 320/360/375/390/430 et 1024/1280/1440 px, œil, erreur,
  chargement, survol, enfoncement, trois rôles et redirections.
* Connexion historique (`test_login_ui.py`) : **20/20**.
