# Parcours A2.1 — dossier de référence (intégré au build 1.062.0)

Ce dossier conserve la documentation du paquet A2.1 « Leben in Deutschland »
tel qu'il a été écrit et vérifié hors de l'application, **puis intégré** dans
ce dépôt le 17/12/2026 (build `1.062.0`).

Le code, lui, n'est pas ici : il vit à sa place définitive dans l'application.

| Ce que vous cherchez | Où c'est |
|---|---|
| Note de livraison (ce qui a changé dans le dépôt) | [`../A2-1.062.0.md`](../A2-1.062.0.md) |
| Rapport complet du paquet (contenu, accès, conservation, limites) | [`RAPPORT-A2.md`](RAPPORT-A2.md) |
| Registre d'avancement (une ligne = un pas vérifié) | [`REGISTRE-AVANCEMENT.md`](REGISTRE-AVANCEMENT.md) |
| Correctifs d'intégration d'origine (archive, déjà appliqués) | [`patches/`](patches/) |
| Contenu des 19 modules | `app/a2_contenu/` |
| Tables `a2_*` | `app/a2_models.py` |
| Garde d'accès par niveau | `app/a2_acces.py` |
| Chargeur idempotent | `app/a2_chargement.py` |
| Les 15 routes | `app/blueprints/a2.py` |
| Les 15 gabarits | `app/templates/allemagne/a2/` |
| Habillage | `app/static/css/a2.css`, `app/static/js/a2.js` |
| Les 90 tests | `tests/test_a2_1062.py` |
| Vérification globale (base en mémoire) | `tools/verifier_integration_a2.py` |

## Chiffres

19 modules · 57 leçons · 304 exercices · 19 évaluations · 16 formats par
module · 3 paliers (découverte / entraînement / consolidation).

## Garanties

* **Non destructeur** : tables propres `a2_*`, jamais de suppression, jamais de
  migration manuelle ; les données existantes ne sont pas touchées.
* **Idempotent** : deux chargements donnent le même bilan, aucun doublon.
* **Accès serveur** : A1 / B1 / B2 → 403 sur toutes les pages et API.
* **Correction serveur** : les bonnes réponses n'arrivent qu'après l'envoi.
* **Contenu original** : aucun texte, dialogue ou exercice du manuel n'est
  reproduit.

## Vérifier après une modification

```bash
python3 -m pytest tests/test_a2_1062.py -q     # 90 tests
python3 tools/verifier_integration_a2.py        # VERDICT OK
```
