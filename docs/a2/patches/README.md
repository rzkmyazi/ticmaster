# Correctifs d'intégration — parcours A2.1 (archive)

**État : déjà appliqués** dans ce dépôt le 2026-12-17 (build `1.062.0`). Ce
dossier est conservé comme filet de sécurité : il permet de rejouer
l'intégration sur une base plus ancienne, ou de retrouver à quoi ressemblaient
les ancres avant modification.

## Ce qui a été appliqué

| # | Fichier | Remplacement | État |
|---|---|---|---|
| 1 | `app/__init__.py` | enregistre `a2_bp` après `a1_bp` | ✅ |
| 2 | `app/__init__.py` | graine `charger_programme` A2 après la graine A1 | ✅ |
| 3 | `app/blueprints/allemagne.py` | `mes_cours()` fournit `acces_a2` | ✅ |
| 4 | `app/templates/allemagne/cours.html` | charge en plus `css/a2.css` | ✅ |
| 5 | `app/templates/allemagne/cours.html` | carte d'entrée « Parcours A2.1 » | ✅ |
| 6 | `app/models.py` | `from . import a2_models` en fin de fichier | ✅ **hors script** |

Le n° 6 ne figurait pas dans le paquet d'origine : sans lui, `create_all()` —
appelé par `ensure_schema()` avant la graine — ignorait les tables `a2_*`, et le
parcours restait vide **sans aucune erreur visible**. Il est à ajouter à la main
si l'on rejoue l'intégration ailleurs.

## Application

```bash
# à la racine de rzkmyazi/ticmaster ; le script retrouve la racine tout seul
python3 docs/a2/patches/appliquer_patches.py
```

Le script est **ancré** (il refuse d'écrire si le texte attendu a changé, et
affiche ce qu'il cherchait) et **idempotent** (relancé, il répond « déjà
appliqué » et ne double rien).

## Fichiers

| Fichier | Rôle |
|---|---|
| `appliquer_patches.py` | le script ancré + idempotent |
| `cours-a2-entree.html` | le détail du remplacement de `cours.html` |
| `allemagne_bp.py` | le détail du remplacement de `mes_cours()` |

## Vérification après application

```bash
python3 -m pytest tests/test_a2_1062.py -q     # 90 passed
python3 tools/verifier_integration_a2.py        # VERDICT OK
```
