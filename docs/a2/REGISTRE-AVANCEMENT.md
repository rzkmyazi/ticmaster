# REGISTRE D'AVANCEMENT — Parcours A2.1 (TIC MASTER)

> Registre de suivi de l'intégration. Une ligne = un pas réellement exécuté
> et vérifié. On n'inscrit ici que ce qui a été **testé**, jamais ce qui est
> prévu. Pour reprendre le travail, lire « Dernier pas » et « À reprendre ».

* Paquet d'origine : `arena/9facba9d-rzkmyazi-github-io` (dépôt portail
  `rzkmyazi/rzkmyazi.github.io`, PR #2 fusionnée).
* Application cible : `rzkmyazi/ticmaster` — **intégrée** le 2026-12-17, build
  `1.062.0`, branche `arena/bffab1aa-ticmaster`.
* Documentation conservée ici : `docs/a2/` (rapport, registre, correctifs).

---

## 1. État d'avancement

| Étape | État | Preuve |
|---|---|---|
| Analyse du manuel (6 PDF numérisés, OCR) | ✅ terminé | sommaire des 14 unités récupéré, OCR `/tmp/a2ocr/` |
| Architecture de référence A1 relevée | ✅ terminé | `app/blueprints/a1.py`, `app/a1_*`, `app/templates/allemagne/a1/` |
| Contenu : 14 unités (`u01`–`u14`) | ✅ terminé | `app/a2_contenu/u01.py` … `u14.py` |
| Contenu : 4 stations (`st1`–`st4`) | ✅ terminé | `app/a2_contenu/stations.py` |
| Contenu : HÖREN UND AUSSPRACHE | ✅ terminé | `app/a2_contenu/phonetique.py` |
| 19 évaluations (14 unités + 4 stations + 1 bilan global) | ✅ terminé | `EVALUATIONS` dans `a2_contenu` |
| Modèles de données `a2_*` | ✅ terminé | `app/a2_models.py` |
| Garde d'accès par niveau | ✅ terminé | `app/a2_acces.py` |
| Chargeur idempotent | ✅ terminé | `app/a2_chargement.py` |
| Blueprint `/allemagne/a2` | ✅ terminé | `app/blueprints/a2.py` |
| 15 gabarits | ✅ terminé | `app/templates/allemagne/a2/` |
| CSS + JS | ✅ terminé | `app/static/css/a2.css`, `app/static/js/a2.js` |
| Contrôle de cohérence du contenu | ✅ terminé | `verifier() == []` |
| Contrôle de complétude (16 formats/unité) | ✅ terminé | `verifier_contenu()["complet"] == True` |
| Tests d'intégration (90) | ✅ terminé | `tests/test_a2_1062.py` → `90 passed` |
| Script de vérification globale | ✅ terminé | `verifier_integration.py` → `VERDICT OK` |
| Correctifs d'intégration (3 fichiers) | ✅ terminé | `docs/a2/patches/appliquer_patches.py` |
| Application des correctifs **sur le dépôt ticmaster** | ✅ **fait le 2026-12-17** | 5 remplacements appliqués (build `1.062.0`) |
| Import `a2_models` dans `app/models.py` (tables créées par `create_all`) | ✅ terminé | démarrage réel : 19 / 57 / 304 / 19 |
| Pages A2 ajoutées au balayage des sept rôles | ✅ terminé | `tests/test_v10419_aupair.py` → 281 passed |
| Suite complète du dépôt | ✅ terminé | `pytest tests/ -q` |

---

## 2. Compteurs (relevés le 2026-12-17)

```
modules      19   (14 unités + 4 stations + 1 phonétique)
leçons       57   (3 par module)
exercices   304   (16 par module)
évaluations  19   (14 d'unité + 4 de station + 1 bilan global)
formats      16   par module, les 16 attendus
paliers       3   découverte 4 · entraînement 7 · consolidation 5, par module
clés          uniques, stables : u01-l01, u01-l01-ex01, u01-eval, st1 …
```

| Module | Genre | Leçons | Exercices | Formats | Évaluation |
|---|---|---|---|---|---|
| `u01` | unité | 3 | 16 | 16 | `u01-eval` |
| `u02` | unité | 3 | 16 | 16 | `u02-eval` |
| `u03` | unité | 3 | 16 | 16 | `u03-eval` |
| `u04` | unité | 3 | 16 | 16 | `u04-eval` |
| `u05` | unité | 3 | 16 | 16 | `u05-eval` |
| `u06` | unité | 3 | 16 | 16 | `u06-eval` |
| `u07` | unité | 3 | 16 | 16 | `u07-eval` |
| `u08` | unité | 3 | 16 | 16 | `u08-eval` |
| `u09` | unité | 3 | 16 | 16 | `u09-eval` |
| `u10` | unité | 3 | 16 | 16 | `u10-eval` |
| `u11` | unité | 3 | 16 | 16 | `u11-eval` |
| `u12` | unité | 3 | 16 | 16 | `u12-eval` |
| `u13` | unité | 3 | 16 | 16 | `u13-eval` |
| `u14` | unité | 3 | 16 | 16 | `u14-eval` |
| `st1` | station | 3 | 16 | 16 | `st1-eval` |
| `st2` | station | 3 | 16 | 16 | `st2-eval` |
| `st3` | station | 3 | 16 | 16 | `st3-eval` |
| `st4` | station | 3 | 16 | 16 | `st4-eval` |
| `phonetique` | phonétique | 3 | 16 | 16 | — |
| **bilan global** | — | — | — | — | `global-a2-1` |

---

## 3. Correctifs d'intégration (applicables sur `ticmaster`)

| Fichier de l'application | Correctif | Ancre |
|---|---|---|
| `app/__init__.py` | enregistrer `a2_bp` après `a1_bp` | bloc `from .blueprints.a1 import bp as a1_bp` |
| `app/__init__.py` | graine `charger_programme` A2 après la graine A1 | bloc `from .a1_chargement import …` |
| `app/blueprints/allemagne.py` | `mes_cours()` fournit `acces_a2` | fonction `mes_cours` |
| `app/templates/allemagne/cours.html` | charge `css/a2.css` | balise `<link>` `a1.css` |
| `app/templates/allemagne/cours.html` | carte d'entrée A2.1 | carte `a1-entree` |

Application : `python3 docs/a2/patches/appliquer_patches.py` (le script
retrouve la racine du dépôt tout seul). Il est **ancré** et **idempotent** : il
refuse d'écrire si l'ancre a changé, et ne double rien au rechargement.

**Sixième correctif, découvert à l'intégration** : `from . import a2_models` en
fin de `app/models.py`. Le paquet importait les modèles dans le chargeur et
dans le script de vérification ; or `ensure_schema()` appelle `create_all()`
**avant** la graine, donc sur une base neuve les tables `a2_*` n'existaient pas
et le chargement échouait en silence. Même procédé que pour `b1_models` et
`a1_models`.

**Septième point** : les 8 pages fixes du parcours sont inscrites dans
`PAGES_ALLEMAGNE` (`tests/test_v10419_aupair.py`), sinon le test « le balayage
couvre bien toutes les routes allemagne » échoue — c'est exactement son rôle.

---

## 4. Dernier pas

Dernier pas exécuté : **intégration dans `rzkmyazi/ticmaster`** (build
`1.062.0`, 2026-12-17) — copie des 18 fichiers de contenu, des 4 modules, des
15 gabarits et des 2 fichiers statiques, application des 5 correctifs ancrés,
ajout de l'import `a2_models` dans `app/models.py`, inscription des 8 pages A2
au balayage des sept rôles.

Derniers résultats, tous mesurés dans ce dépôt :

```
pytest tests/test_a2_1062.py -q            → 90 passed
tools/verifier_integration_a2.py           → VERDICT OK
pytest tests/test_v10419_aupair.py -q      → 281 passed
démarrage réel (base neuve)                → 19 modules, 57 leçons,
                                             304 exercices, 19 évaluations,
                                             9 tables a2_* créées
```

## 5. À reprendre

1. **Production** : sauvegarder la base avant le premier redémarrage (les
   tables `a2_*` sont créées par `db.create_all()`, jamais supprimées), puis
   vérifier dans le journal la ligne
   « Parcours A2.1 chargé : 19 modules, 57 leçons, 304 exercices, 19 évaluations ».
2. **Attestation** : la page « Évaluations » porte déjà la mention
   « attestation interne TIC MASTER — pas un certificat officiel ». Aucun
   document PDF n'est généré (non demandé, non testé).
3. **Audio** : la section HÖREN UND AUSSPRACHE ne contient aucun bouton audio
   factice. Si des fichiers audio libres de droits sont fournis plus tard,
   ajouter un champ `audio` aux dialogues et un `<audio controls>` conditionnel.
4. **Oracle** : les tables `a2_*` n'ont pas été essayées sur Oracle (SQLite
   seulement). `schema.py` gère déjà clés IDENTITY et texte vide.
