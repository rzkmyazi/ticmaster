# RAPPORT — Parcours d'allemand A2.1 « Leben in Deutschland »

**Date** : 2026-12-17
**Paquet** : `a2-programme/` (dépôt portail `rzkmyazi/rzkmyazi.github.io`,
branche `arena/9facba9d-rzkmyazi-github-io`, PR #2 fusionnée)
**Cible** : application TIC MASTER (`rzkmyazi/ticmaster`), espace
**Aller en Allemagne → Cours → Niveau A2** (`/allemagne/a2`)
**État** : **intégré et livré** dans `ticmaster`, build `1.062.0` du
2026-12-17 (branche `arena/bffab1aa-ticmaster`). Voir
[`../A2-1.062.0.md`](../A2-1.062.0.md) pour ce que l'intégration a changé dans
le dépôt.
**Référence pédagogique** : Pluspunkt Deutsch – Leben in Deutschland,
Kursbuch Teilband 1, A2.1 (Jin / Schote, Cornelsen)

---

## 1. Ce qui est livré

| Élément | Fichiers | Volume |
|---|---|---|
| Contenu | `app/a2_contenu/` — `_util.py`, `u01.py`…`u14.py`, `stations.py`, `phonetique.py` | 17 fichiers |
| Modèles | `app/a2_models.py` (tables `a2_*`) | 294 lignes |
| Garde d'accès | `app/a2_acces.py` | 141 lignes |
| Chargeur | `app/a2_chargement.py` | 234 lignes |
| Blueprint | `app/blueprints/a2.py` (15 routes) | 760 lignes |
| Gabarits | `app/templates/allemagne/a2/` | 15 fichiers |
| Feuille de style | `app/static/css/a2.css` | 593 lignes |
| Script | `app/static/js/a2.js` | 289 lignes |
| Correctifs d'intégration | `app/patches/appliquer_patches.py` (+ `cours-a2-entree.html`, `allemagne_bp.py`) | — |
| Tests | `tests/test_a2_1062.py` | 90 tests |
| Vérification globale | `verifier_integration.py` | — |
| Registre | `REGISTRE-AVANCEMENT.md` | — |

### Les quatorze unités, dans l'ordre du manuel

| n° | Clé | Titre | Grammaire principale |
|---|---|---|---|
| 1 | `u01` | Meine Geschichte | Perfekt (révision), participes sans `ge-`, possessifs |
| 2 | `u02` | Medien | `weil` / `dass` |
| 3 | `u03` | Wochenende | Wechselpräpositionen, `ja` / `nein` / `doch` |
| 4 | `u04` | Schule | `wenn`, modalverbes au Präteritum |
| 5 | `u05` | Am Arbeitsplatz | questions indirectes, `wissen`, pronoms Dativ, `dies-` |
| 6 | `u06` | Wohnen nach Wunsch | `lassen`, verbes réflexifs, `legen/liegen/stellen/stehen` |
| 7 | `u07` | Feste feiern | date, adjectifs après article indéfini, verbes Dativ+Akkusativ |
| 8 | `u08` | Neue Chancen | `damit`, verbes avec prépositions (T1) |
| 9 | `u09` | Gesund leben | `sollte` + infinitif |
| 10 | `u10` | Arbeitssuche | `würde gern(e)`, `ob` |
| 11 | `u11` | Von Ort zu Ort | relativs Nom + Akk |
| 12 | `u12` | Treffpunkte | relativs avec prépositions, Dativ |
| 13 | `u13` | Banken und Versicherungen | verbes avec prépositions (T2), `worauf/wovon/auf wen/von wem`, composés |
| 14 | `u14` | Freunde und Bekannte | verbes avec prépositions (T3), `darüber/darauf/dafür` |

Stations : `st1` (U1–4), `st2` (U5–7), `st3` (U8–11), `st4` (U12–14), plus le
bilan global `global-a2-1`.

---

## 2. Les deux espaces, strictement séparés

**ESPACE A — LEÇON** (`/allemagne/a2/lecons`) : explications en français,
tableaux de grammaire, vocabulaire détaillé (article + pluriel + traduction +
exemple), au moins deux dialogues originaux par leçon avec traduction,
prononciation, erreurs fréquentes, résumé. **Aucun exercice** : le gabarit de
leçon n'affiche même pas de question ; il signale seulement le nombre
d'exercices de la leçon.

**ESPACE B — EXERCICE** (`/allemagne/a2/exercices`) : 16 formats, trois paliers
(découverte / entraînement / consolidation), correction **côté serveur** après
envoi. La page de l'exercice ne contient ni la bonne réponse ni le modèle :
ils n'arrivent dans le navigateur qu'après l'enregistrement de la tentative.
Chaque question ratée affiche la bonne réponse + une explication en français ;
les productions libres reçoivent une correction indicatif par mots-clés avec
un modèle à relire, clairement signalé comme indicatif.

Les 16 formats, présents dans **chaque** module :
`vocab-de-fr`, `vocab-fr-de`, `articles-pluriels`, `conjugaison`, `grammaire`,
`completion`, `ordre`, `traduction-de-fr`, `traduction-fr-de`,
`comprehension-ecrite`, `comprehension-orale`, `dialogue-complet`,
`expression-ecrite`, `expression-orale`, `mise-en-situation`,
`mini-evaluation`. **Aucun exercice de niveau B1.**

---

## 3. Accès — la restriction est côté serveur

`app/a2_acces.py` tranche avant chaque requête, page **ou** API :

* niveau enregistré `A2` → accès complet ;
* administrateur / super-administrateur → accès conservé ;
* autorisation exceptionnelle `DeutschPermission` (`niveau = A2` ou
  `lecon = <clé>`) → accès correspondant, comme pour les autres parcours ;
* tout le reste (A1, B1, B2, sans rôle deutsch) → **403**, en HTML pour une
  page, en JSON pour une API.

**Aucun rôle existant n'est modifié, aucun niveau existant n'est touché.**

### Tests d'accès (relevés)

Pages testées : les 8 pages d'accueil du parcours + les 18 pages de module +
57 leçons + 304 exercices + 19 évaluations = **400 pages**. API testées :
correction d'exercice, correction d'évaluation, « leçon terminée », favori.

| Compte | Pages | API |
|---|---|---|
| A1 | **403** partout | **403** |
| B1 | **403** partout | **403** |
| B2 | **403** partout | **403** |
| A2 | 200 partout | 200 |
| administrateur | 200 partout | 200 |

Carte d'entrée « Mes cours d'allemand » : visible pour A2 et admin, **absente**
pour A1, B1, B2.

---

## 4. Conservation des données

Le parcours A2.1 vit dans ses propres tables (`a2_modules`, `a2_lecons`,
`a2_exercices`, `a2_evaluations`, `a2_progression_lecons`, `a2_resultats`,
`a2_evaluation_resultats`, `a2_favoris`, `a2_versions`). Rien n'est réutilisé du
A1, du B1 ou du B2.

`verifier_integration.py` charge d'abord le programme A1 et crée des comptes,
relève le nombre de lignes de **65 tables existantes**, charge le A2.1, puis
relève à nouveau :

```
Tables modifiées par le chargement A2 : aucune
Rechargement identique : True
```

Le chargeur est idempotent (mise à jour sur les mêmes clés, jamais de
suppression puis recréation), archive l'ancien corps dans `a2_versions` avant
toute réécriture, et ne touche jamais aux résultats ni à la progression des
élèves. Les tables sont créées par `db.create_all()` au démarrage : **aucune
migration manuelle, aucun `DROP`**.

### Test de non-régression

`tests/test_a2_1062.py` (90 tests) vérifie en plus :

* le contenu (19 modules, 57 leçons, 304 exercices, clés uniques, 16 formats
  par module, ≥ 2 dialogues et ≥ 5 exemples de grammaire par point) ;
* l'accès (matrice ci-dessus) ;
* l'absence de séquence échappée (`\n` littéral) dans le contenu ;
* la conservation (le chargement A2 ne modifie pas `A1Lecon` ni `DeutschLecon`) ;
* l'idempotence (deux chargements donnent le même bilan).

---

## 5. HÖREN UND AUSSPRACHE

Le manuel fournit une CD audio et un DVD vidéo qui **n'ont pas été fournis**
pour cette intégration. La section `phonetique` ne contient donc **aucun bouton
audio factice** : elle affiche un avertissement clair et propose des activités
écrites (reconnaissance de mots, dictées, répétition) et des conseils de
prononciation indicative, à utiliser avec un locuteur natif ou un
enregistrement libre de droits.

---

## 6. Évaluations

19 évaluations découpées par compétence (HÖREN, LESEN, SCHREIBEN, SPRECHEN) :
14 d'unité, 4 de station, 1 bilan global. Chaque tentative est enregistrée par
compétence (note, pourcentage, réussite au seuil 70 %, date) ; l'historique
complet est conservé. La page « Évaluations » porte la mention :

> Attestation interne TIC MASTER — ce n'est **pas** un certificat officiel
> reconnu par une institution externe.

---

## 7. Comment l'intégration a été faite (fait le 2026-12-17)

Le paquet est entré dans `rzkmyazi/ticmaster` sous le build **1.062.0**,
branche `arena/bffab1aa-ticmaster`. Les chemins diffèrent de ceux du dépôt
portail, d'où le tableau ci-dessous.

| Élément du paquet | Destination dans `ticmaster` |
|---|---|
| `app/a2_contenu/` | `app/a2_contenu/` |
| `app/a2_models.py`, `a2_acces.py`, `a2_chargement.py` | `app/` |
| `app/blueprints/a2.py` | `app/blueprints/a2.py` |
| `app/templates/allemagne/a2/` (15 gabarits) | `app/templates/allemagne/a2/` |
| `app/static/css/a2.css`, `static/js/a2.js` | `app/static/…` |
| `tests/test_a2_1060.py` | `tests/test_a2_1062.py` |
| `verifier_integration.py` | `tools/verifier_integration_a2.py` |
| `RAPPORT-A2.md`, `REGISTRE-AVANCEMENT.md`, `app/patches/` | `docs/a2/` |

1. Copie des fichiers ci-dessus.
2. `python3 docs/a2/patches/appliquer_patches.py` — idempotent, ancré ; il
   modifie `app/__init__.py` (blueprint + graine),
   `app/blueprints/allemagne.py` (`acces_a2`) et
   `app/templates/allemagne/cours.html` (feuille de style + carte d'entrée).
   Le script retrouve la racine du dépôt tout seul, où qu'il soit lancé.
3. **Sixième correctif, absent du paquet d'origine** : l'import
   `from . import a2_models` en fin de `app/models.py`, sur le modèle de
   `b1_models` et `a1_models`. Sans lui, `db.create_all()` — appelé par
   `ensure_schema()` **avant** la graine — ignorait les tables `a2_*` : le
   chargeur échouait silencieusement et le parcours restait vide. Un démarrage
   réel sur base neuve l'a confirmé après correction (19 modules, 57 leçons,
   304 exercices, 19 évaluations).
4. Les 8 routes fixes du parcours sont ajoutées à `PAGES_ALLEMAGNE` dans
   `tests/test_v10419_aupair.py`, comme l'ont fait le B1 et le A1 : le test
   « le balayage couvre bien toutes les routes allemagne » exige que toute page
   nouvelle soit vérifiée pour les sept rôles.
5. Vérifications : `pytest tests/test_a2_1062.py` → **90 passed** ;
   `tools/verifier_integration_a2.py` → **VERDICT OK** ;
   `pytest tests/test_v10419_aupair.py` → **281 passed** ; suite complète verte.

---

## 8. Limites connues ( honnêtement non testées )

* **Production** : l'intégration est faite et vérifiée sur ce dépôt (base
  SQLite en mémoire pour les tests, base neuve sur disque pour un démarrage
  réel). Elle n'a pas encore tourné sur la base de production : **sauvegarder
  la base avant le premier redémarrage** reste la règle.
* **Oracle** : les tests ont tourné sur SQLite. Le script `schema.py` de
  l'application gère déjà Oracle (clés IDENTITY, texte) ; les tables `a2_*`
  n'ont pas été essayées sur Oracle.
* **Audio** : aucun fichier audio réel n'est fourni (voir §5).
* **Attestation PDF** : aucune génération de document n'est implémentée ; seule
  la mention est affichée.
* **Expression libre** : la correction est indicative (mots-clés), jamais une
  note officielle ; l'interface le dit.

---

## 9. Récapitulatif des commandes

```bash
# dans le dépôt ticmaster, à la racine
python3 -m pytest tests/test_a2_1062.py -q        # 90 passed
python3 tools/verifier_integration_a2.py           # VERDICT OK
python3 -m pytest tests/test_v10419_aupair.py -q   # 281 passed (espace allemand)
```
