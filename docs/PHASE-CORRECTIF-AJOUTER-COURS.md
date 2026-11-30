# Correctif — page « Ajouter cours » du super administrateur

**Date :** 9 novembre 2026
**Version :** V3.6 — build **1.016.0**
**Libellé :** *Correctif — page « Ajouter cours » du super administrateur : plus de code affiché à la place de la page*

---

## 1. Le problème signalé

Capture d'écran du 9 novembre 2026, à 21 h 24 : sur l'onglet **Ajouter cours** du super
administrateur, ce n'était plus le formulaire qui s'affichait mais **du code JavaScript en clair**,
sur toute la page, poussant le formulaire hors de l'écran. Le bandeau « Réservé au SUPER ADMIN »
restait visible à droite, écrasé.

## 2. La cause exacte

Le gabarit `app/templates/admin/course_new.html` commençait ainsi :

```jinja
{% block title %}Ajout des cours
<script nonce="{{ csp_nonce }}">
  ... script du sélecteur d'icônes ...
</script>
{% endblock %}
```

Le script du sélecteur d'icônes avait été collé **à l'intérieur du bloc `title`**. Dans
`base.html`, ce bloc est inséré deux fois :

```html
<title>{% block title %}TIC MASTER{% endblock %}</title>
<meta property="og:title" content="{{ self.title() }}">
<meta name="twitter:title" content="{{ self.title() }}">
```

Comme le script contient des guillemets (`'[data-icon-picker]'`), le `content="…"` de `og:title`
était refermé au milieu du code. Le navigateur rendait alors le reste — tout le script — comme du
**texte visible** au milieu de l'en-tête de la page.

Aggravant : le script n'était donc pas exécuté (il vivait dans le `<head>`, avant l'élément
`<html>`), **et il disparaissait du corps de la page** — le sélecteur d'icônes, lui, restait
inopérant sur cette page.

## 3. La correction

| Fichier | Correction |
|---|---|
| `app/templates/admin/course_new.html` | le bloc `title` ne contient plus que `Ajout des cours` ; le script est déplacé dans `{% block scripts %}`, avec les autres scripts de la page (là où `chat.js`, `palette.js`… sont chargés) |
| `app/templates/base.html` | protection générale : `<title>` et les balises de partage passent par `striptags\|trim\|e`. Un titre contenant du balisage ne peut plus casser l'en-tête, **quelle que soit la page** |

Aucun fichier, aucune fonction, aucun compte supprimé. Le formulaire, ses deux sélecteurs d'icônes
(matériau et cours), ses 280 boutons d'emoji et l'envoi d'image restent identiques.

## 4. Vérifications

| Contrôle | Résultat |
|---|---|
| Suite complète `pytest -q` | **763 passed** (4 min 25) |
| Nouveaux tests `tests/test_v40_correctif_cours.py` | **8 passed** |
| Local — page `/admin/cours/ajouter` (compte super admin temporaire) | 200, titre « Ajout des cours », **0 code visible**, 0 px de débordement, 280 emojis, aucune erreur JS |
| Local — création réelle d'une matière avec l'icône 🧪 | message « Matière … créée », matière et icône enregistrées en base, puis **supprimée** après le test ; rôle du compte de test **restauré** |
| Local — mobile 390 px | 200, 0 px de débordement |
| Production PythonAnywhere | 200, `codeVisible: false`, titre correct, 280 emojis, 0 px, aucune erreur JS |
| Production Render | 200, `codeVisible: false`, 320 emojis, 0 px, aucune erreur JS |
| `/sante` | **1.016.0** sur les deux hôtes |
| `tools/verify.py` | **tout est conforme** sur PythonAnywhere **et** Render |

Le test `test_aucun_gabarit_ne_glisse_de_script_dans_un_titre` balaie **tous** les gabarits du
projet : ce défaut ne peut pas réapparaître ailleurs sans faire échouer la suite.

## 5. Publication

- Sauvegarde avant migration : PythonAnywhere 21 472 lignes / 41 tables ; Render 19 485 lignes / 41 tables.
- Archive : `app/static/releases/ticmaster-v36b20.tar.gz` (2 071 369 o, 341 fichiers, aucun secret).
- PythonAnywhere : 5 fichiers envoyés, rechargement 200.
- Render : `buildCommand` sur v36b20, déploiement → **live** en 70 s.

## 6. Remarque de méthode

Le workspace de travail a été réinitialisé avant ce tour (comme aux tours précédents) : le dépôt a
été restauré depuis l'archive du build 1.015.0 **publiée en production**, et non reconstruit — aucune
ligne n'a été réécrite à la main.
