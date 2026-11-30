# Phase — Ajout de la matière Allemand (6ème → Terminale)

**Demande d'origine** : « Ajouter une matière Allemand niveau 6ème–Terminale. »
**Livrée en production** sur PythonAnywhere et Render (build 1.016.0, conservée en 1.017.0).
**Version figée** V3.6 — aucun changement de version, seul le build monte.

---

## 1. Ce qui a été créé

Aucune donnée de démonstration : la matière et ses sept cours ont été créés par le
**vrai formulaire d'administration** (`/admin/cours/ajouter`, réservé au super
administrateur), avec un script idempotent qui ne recrée rien s'il est relancé.

| Élément | PythonAnywhere | Render |
|---|---|---|
| Matière « **Allemand 🇩🇪** » | id **6** | id **7** |
| Cours « Allemand — 6ème » | publié, 45 min | publié, 45 min |
| Cours « Allemand — 5ème » | publié, 45 min | publié, 45 min |
| Cours « Allemand — 4ème » | publié, 45 min | publié, 45 min |
| Cours « Allemand — 3ème » | publié, 45 min | publié, 45 min |
| Cours « Allemand — 2nde » | publié, 45 min | publié, 45 min |
| Cours « Allemand — 1ère » | publié, 45 min | publié, 45 min |
| Cours « Allemand — Terminale » | publié, 45 min | publié, 45 min |
| Auteur (`created_by`) | `Aupairworld Mada` | `Aupairworld Mada` |

Les deux bases sont **séparées** : les identifiants diffèrent légitimement
(PA : id 6 ; Render : id 7, une matière SVT occupant déjà l'id 6 côté Render).

## 2. Preuves (relevées en production, en lecture seule)

- Le sélecteur de matière de `/admin/cours/ajouter` contient « Allemand » sur les
  deux sites.
- `/admin/modules?q=Allemand` renvoie **7 lignes** sur les deux sites.
- Un élève de 6ème ouvre `/cours/allemand-6eme` → **HTTP 200**, contenu affiché.
- Captures : `allemand-eleve.png`, `allemand-admin.png`.

## 3. Ce qui n'a pas été touché

Aucune matière, aucun cours, aucun compte et aucun rôle existant n'a été modifié
ou supprimé. Les cinq matières déjà présentes sur PA (TIC, Histoire-Géo, EPS,
Anglais, Philosophie) et les six de Render (les mêmes + SVT) sont intactes.
La structure des tables n'a pas changé : aucune migration n'était nécessaire.

## 4. Suite naturelle

Les créneaux d'emploi du temps des cours d'allemand ont été publiés lors du build
**1.017.0** (voir `docs/PHASE-EMPLOI-DU-TEMPS-ELEVE.md`) afin que les élèves
concernés voient immédiatement la matière dans leur agenda.
