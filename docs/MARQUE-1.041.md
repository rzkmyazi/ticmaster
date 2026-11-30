# 1.041.0 — La marque : « Deutsch by Aupairworld MADA » · accueil sans signature

**Build :** 1.041.0 · **Version produit :** V3.6 · **Date :** 17/11/2026
**Archive :** `ticmaster-v36b58.tar.gz`

---

## 1. La demande

> « Dans ce nouveau système, les étudiants qui ont le rôle d'étudiant Deutsch :
>   ce sera **Deutsch by Aupairworld MADA**, mais pas TIC Aupairworld MADA.
>   Dans la page d'accueil (login et à-propos), **effacer tous les By Aupairworld Mada**. »

Deux décisions distinctes, appliquées séparément :

1. **les étudiants Deutsch** ne voient plus la marque « TIC MASTER · Aupairworld MADA »
   mais **« Deutsch by Aupairworld MADA »** dans tout leur espace ;
2. **les pages publiques** (accueil/connexion, à-propos) ne portent plus aucune
   signature « Aupairworld MADA » — ni texte, ni lien, ni signature peinte dans la
   photo.

Rien d'autre ne change : les élèves, les professeurs, les administrateurs et le
super administrateur voient exactement ce qu'ils voyaient avant.

---

## 2. L'espace des étudiants Deutsch

La marque est décidée **une seule fois**, dans `base.html`, à partir du rôle
réel du compte (`current_user.is_deutsch`) — jamais d'un paramètre d'URL :

```jinja
{% set etudiant_deutsch = current_user.is_deutsch %}
{% set MARQUE_DEUTSCH = "Deutsch by Aupairworld MADA" %}
```

| Élément | Avant (étudiant Deutsch) | Maintenant |
|---|---|---|
| Barre latérale | TIC MASTER · Aupairworld MADA | **Deutsch 🇩🇪** · by Aupairworld MADA |
| Lien de la marque | `/a-propos` | `/allemagne/espace` (son espace) |
| Pied de page | © TIC MASTER — Aupairworld MADA | © **Deutsch by Aupairworld MADA** · Allemand A1 → B2 |
| Titre d'onglet, `apple-mobile-web-app-title` | TIC MASTER | Deutsch by Aupairworld MADA |
| `og:site_name`, `og:description`, `twitter:description` | TIC MASTER / Aupairworld MADA | Deutsch by Aupairworld MADA |
| Manifeste PWA | `/manifest.webmanifest` (TIC MASTER) | **`/allemagne/manifest.webmanifest`** |
| Palette de commandes (bandeau bas) | TIC MASTER · Aupairworld MADA | Deutsch by Aupairworld MADA |
| Pages d'erreur (400/403/404/413/429/500) | Aupairworld MADA | Deutsch by Aupairworld MADA |

Le manifeste de l'espace allemand est une route publique ajoutée à
`allemagne.py` :

```json
{"name": "Deutsch by Aupairworld MADA", "short_name": "Deutsch",
 "start_url": "/allemagne/espace", "scope": "/allemagne/"}
```

Un étudiant qui installe son espace sur son téléphone obtient donc une
application nommée « Deutsch by Aupairworld MADA » qui s'ouvre sur ses cours
d'allemand. Le manifeste du site n'a pas bougé.

---

## 3. Les pages publiques

| Page | Ce qui a été retiré |
|---|---|
| **Accueil / connexion** (`/`, `/auth/connexion`) | le titre « Bienvenue sur TIC MASTER_**Aupairworld MADA** » devient « Bienvenue sur TIC MASTER » · l'en-tête public perd sa signature · le pied de page perd sa signature · le `<title>` perd « Aupairworld MADA » |
| **À propos** (`/a-propos`) | le titre de la page, le grand titre « TIC MASTER Aupairworld MADA » et la ligne « conçu et développé par Aupairworld MADA » |
| **Photos de connexion** | la signature **peinte dans l'image** a été retirée (voir §4) |
| **Découvrir** (`/decouvrir`) | en-tête et pied de page publics nettoyés |

Le nom du site **TIC MASTER** reste partout : c'est la signature qui
disparaît, pas l'identité.

---

## 4. La signature peinte dans les photos

La signature n'était pas seulement du texte HTML : elle était **dessinée dans
les images** de connexion, à deux endroits :

* sous le logo, en haut (« Aupairworld MADA », blanc sur ciel bleu) ;
* dans le bloc du bas à droite (« Aupairworld MADA », cyan sous « TIC MASTER »).

Sept fichiers servis par les balises `<picture>` ont été traités :

| Fichier | Usage |
|---|---|
| `connexion.webp`, `connexion.jpg`, `connexion-640.webp`, `connexion-480.webp` | téléphone / tablette |
| `connexion-pc.webp`, `connexion-pc-900.webp`, `connexion-pc-700.webp` | ordinateur (≥ 900 px) |

**Méthode :** détection des pixels du texte (luminance très supérieure au
médian du ciel, ou cyan saturé), dilatation du masque, puis **inpainting**
OpenCV qui reconstruit le fond à partir de son voisinage immédiat. Aucun texte
n'a été ajouté, aucune image générée : les lettres disparaissent, le ciel, les
vagues, le logo, l'étudiante et le bâtiment restent les pixels d'origine.

Contrôles ajoutés aux tests : la zone de l'ancienne signature ne contient plus
de pixel clair (`< 40 px`), et le bloc du bas ne contient plus de pixel cyan
(`< 40 px`), tandis que la photo garde sa richesse (plusieurs milliers de
couleurs) et son poids.

---

## 5. Ce qui n'a pas changé

* Les **élèves, professeurs, administrateurs et le super administrateur**
  gardent « TIC MASTER · Aupairworld MADA » dans leur barre latérale, leur pied de
  page, leur palette de commandes et leurs pages d'erreur.
* Les pages publiques gardent le nom **TIC MASTER** (logo, en-tête, titres).
* Le manifeste du site, le service worker, le cache PWA et l'authentification
  sont intacts.
* Aucune permission, aucun rôle, aucune donnée n'a été touchée.

---

## 6. Vérifications

```
tests/test_v1041_marque.py            24 passed
tests/test_v46_connexion_scene.py     15 passed
pytest tests                          1 165 passed, 0 échec
```

`tools/pw_marque_1041.py` (navigateur réel, atelier) :

```
✔ accueil : aucune signature « Aupairworld MADA »
✔ connexion : aucune signature « Aupairworld MADA »
✔ a_propos : aucune signature « Aupairworld MADA »
✔ espace_deutsch : marque « Deutsch by Aupairworld MADA » seule
✔ cours_deutsch : marque « Deutsch by Aupairworld MADA » seule
✔ battle_allemagne : marque « Deutsch by Aupairworld MADA » seule
✔ manifeste : « Deutsch by Aupairworld MADA »
✔ professeur : « TIC MASTER · Aupairworld MADA » conservé
→ Aucune erreur, aucun débordement (320 / 390 / 1440)
```

---

## 7. Fichiers modifiés

```
app/templates/base.html                         marque conditionnelle + manifeste
app/templates/base_public.html                  en-tête et pied nettoyés
app/templates/partials/login_form.html          titre de connexion
app/templates/partials/command_palette.html     bandeau de la palette
app/templates/public/about.html                 titre + signature
app/templates/public/index.html                 titre de la page
app/templates/errors/{400,403,404,413,429,500}.html
app/blueprints/allemagne.py                     /allemagne/manifest.webmanifest
app/static/css/deutsch.css                      styles de la marque Deutsch
app/static/img/login/*                          7 photos sans signature
app/version.py                                  1.041.0
tests/test_v1041_marque.py                      24 tests
tests/test_app.py, tests/test_v46_connexion_scene.py
tools/pw_marque_1041.py                         parcours navigateur
```
