# PHASE 1 — GESTION DES DEVOIRS
## TIC MASTER Aupairworld MADA · V3.6 build **1.007.0** · rapport de livraison

> Développement incrémental, sans reconstruction : la base de départ est l'archive
> authentique de production **v36b9** (sha256 `80272e13…b3223`, build 1.005.9,
> **220 routes**). Aucune fonctionnalité existante n'a été supprimée ni remplacée.

---

## 1. Ce qui a été livré

| Demande | État | Où c'est prouvé |
|---|---|---|
| Les professeurs publient des devoirs | ✔ | `POST /admin/devoirs/nouveau`, `POST /admin/devoirs/<id>/statut` |
| Les élèves consultent leurs devoirs | ✔ | `GET /devoirs`, `GET /devoirs/<id>` |
| Les élèves soumettent leurs travaux | ✔ | `POST /devoirs/<id>/rendre` |
| Pièces jointes de formats autorisés | ✔ | liste blanche `EXTENSIONS_RENDU`, 12 Mo max |
| Dates limites consultables | ✔ | échéance + état calculé (`Il reste 2 jours`, `Échéance dépassée`) |
| Suivi des devoirs en attente | ✔ | 3 sections : *À faire* / *Déposés* / *Corrigés* |
| Consultation des corrections | ✔ | note, commentaire, fichier, retrait du formulaire de dépôt |
| Notes et commentaires reçus | ✔ | `POST /admin/devoirs/rendu/<id>/noter` + notification |

**En plus (demandé par la logique du module) :** export CSV des notes d'un devoir,
archivage sans suppression, brouillon avant publication, filtre par statut,
compteur de rendus, notification automatique des élèves à la publication.

---

## 2. Ce qui a été ajouté au code

### Nouvelles tables (additives, jamais de modification des tables existantes)

| Table | Rôle | Contraintes |
|---|---|---|
| `assignments` | un devoir | index `(module_id, status)` et `due_at` |
| `assignment_submissions` | le rendu d'un élève | **unicité `(assignment_id, user_id)`** → aucun doublon possible |

Elles sont créées automatiquement sur PostgreSQL par `ensure_schema()` →
`db.create_all()`, déjà exécuté au démarrage de l'application. **Aucune migration
manuelle, aucune commande à lancer.**

### Nouveaux fichiers

- `app/devoirs.py` — logique métier (permissions, dépôt, notation, fichiers)
- `app/blueprints/devoirs.py` — 14 routes
- `app/templates/devoirs/index.html`, `devoirs/detail.html`
- `app/templates/admin/devoirs.html`, `admin/devoir_detail.html`
- `tests/test_devoirs.py` — 17 tests

### Fichiers modifiés (toujours en ajout, jamais en suppression)

| Fichier | Modification |
|---|---|
| `app/models.py` | +2 classes en fin de fichier |
| `app/__init__.py` | +1 import, +1 `register_blueprint` |
| `app/notifications.py` | +1 type `devoir` dans le catalogue (`KINDS`) |
| `app/templates/base.html` | +3 entrées de menu (élève, professeur, fondateur) |
| `app/static/css/app.css` | +1 bloc `.devoir-*` |
| `app/version.py`, `tools/verify.py` | build 1.007.0 |

---

## 3. Règles de sécurité appliquées (et testées)

| Règle | Test qui le prouve |
|---|---|
| Un professeur ne publie que sur **ses** cours | `test_professeur_ne_cree_pas_sur_le_cours_d_un_autre` |
| Un élève n'ouvre jamais `/admin/devoirs` | `test_eleve_ne_peut_pas_acceder_a_l_administration_des_devoirs` |
| Un élève ne voit jamais un brouillon | `test_eleve_ne_voit_pas_un_brouillon` |
| **Un élève ne peut pas se noter** | `test_eleve_ne_peut_pas_se_noter` (403 + note restée vide) |
| Note obligatoirement dans le barème | `test_note_hors_bareme_refusee` |
| Un seul rendu par élève | `test_eleve_depose_puis_modifie_sans_creer_de_doublon` |
| Échéance respectée, sauf autorisation | `test_echeance_depassee_bloque_le_depot_sauf_autorisation` |
| SVG refusé (peut contenir du script) | `test_svg_refuse_car_il_peut_contenir_du_script` |
| Le fichier d'un élève est privé | `test_fichier_d_un_eleve_inaccessible_a_un_autre` (403) |
| Fichier toujours servi en pièce jointe | `test_pdf_accepte_et_servi_en_piece_jointe` |
| Pas de notification en double | `test_publication_notifie_les_eleves_une_seule_fois` |
| Suppression réservée au fondateur | `test_seul_le_fondateur_supprime_un_devoir` |
| Chaque action importante est auditée | `log_audit(...)` sur créer / modifier / publier / archiver / noter / supprimer / exporter |

### Sécurité des fichiers, en détail
- liste blanche d'extensions **plus stricte** que celle du site (pas de `svg`, `html`),
- nom de stockage aléatoire (`token_hex(16)`), nom d'origine seulement affiché,
- refus de toute remontée de répertoire (`..`, `/`) même si la base était compromise,
- taille plafonnée à 12 Mo, fichier vide rejeté,
- `send_file(..., as_attachment=True)` : le navigateur ne l'interprète jamais,
- contrôle d'accès **à chaque téléchargement** (auteur, professeur du cours, fondateur).

---

## 4. Résultats de tests

```
17 passed  (tests/test_devoirs.py)
651 passed (suite complète, 203,55 s)   ← 634 avant la phase + 17 nouveaux
0 échec, 0 erreur de collecte
```

**Aucune régression** : les 634 tests antérieurs restent verts.

---

## 5. Points à savoir (honnêteté technique)

1. **PostgreSQL** : les tables sont créées par le mécanisme existant
   (`create_all` idempotent au démarrage). Je ne peux pas atteindre directement la
   base Render depuis cet environnement (SSL refusé, `/backups` en 404) : la
   vérification en production se fera par l'application déployée, onglet « Devoirs ».
2. **Push** : les notifications de devoirs utilisent le système interne existant
   (cloche + compteur + API). Le push navigateur n'est pas activé — il ne l'est
   nulle part dans l'application aujourd'hui, l'infrastructure (clés VAPID) n'existe pas.
3. **Rendu par fichier** : le stockage est le disque local du serveur (comme les
   images actuelles). Sur Render, ce disque **n'est pas persistant** entre deux
   déploiements ; sur PythonAnywhere il l'est. À traiter en phase d'infrastructure.
4. **Divergence dans votre message** : le menu de choix annonce « Devoirs → Emploi du
   temps → **PDF** → Notifications », tandis que la phase 3 décrite est la
   **bibliothèque numérique**. J'ai suivi la description détaillée des phases
   (bibliothèque). Si vous vouliez un export PDF des bulletins à la place, dites-le
   avant la phase 3.

---

## 6. Prochaine étape (en attente de votre feu vert)

**PHASE 2 — Emploi du temps** : vues jour / semaine / mois, cours, examens, devoirs
et événements sur un même calendrier, rappels automatiques, gestion réservée aux
professeurs autorisés et à l'administration.

Je ne commence pas la phase 2 avant votre validation de ce rapport.
