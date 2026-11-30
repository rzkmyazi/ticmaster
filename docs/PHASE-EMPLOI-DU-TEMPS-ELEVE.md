# Phase — Emploi du temps visible par les élèves (build 1.017.0)

**Demande d'origine** : « L'emploi du temps (agenda) n'est pas affiché sur l'interface
utilisateur. Réglez cela pour que les élèves voient les emplois du temps que les
professeurs et super administrateur envoient. »

**Version** : V3.6 — build **1.017.0** (la version reste figée, seul le build monte).
**Déployé** : PythonAnywhere et Render.

---

## 1. Rapport technique : les trois causes réelles

Le défaut n'était **pas** un problème d'affichage : la page `/emploi-du-temps`
répondait bien 200. Les créneaux étaient enregistrés en base, mais devenaient
invisibles — ou ne pouvaient pas être créés. Trois causes indépendantes ont été
reproduites par des tests locaux **avant** toute modification.

### Cause A — Niveaux comparés au texte brut

`creneaux_visibles()` filtrait avec `ScheduleSlot.level == user.study_level`.
Le niveau étant saisi librement (champ texte), `« 6eme »`, `« 6e »` ou
`« Sixième »` **ne correspondaient jamais** à `« 6ème »`.

Mesure avant correctif : 4 créneaux saisis pour la 6ème sous quatre écritures
→ **1 seul visible** pour un élève dont le niveau est `« 6ème »`.

### Cause B — Professeur sans cours attribué

Le formulaire de publication n'apparaissait que si `_modules_gerables()` renvoyait
au moins un cours, c'est-à-dire uniquement les cours dont l'utilisateur est
propriétaire (`created_by`). Un professeur nouvellement créé, **sans cours
attribué**, voyait donc « Aucun cours dont vous avez la responsabilité » et ne
pouvait **jamais** publier d'emploi du temps. Le super administrateur, lui,
pouvait publier : d'où l'impression que « seul le super admin envoie » des
créneaux.

### Cause C — Niveau saisi libre et absence d'accès côté élève

Le champ `<input type="text" name="level">` acceptait n'importe quelle chaîne
(fautes de frappe, abréviations), alimentant la cause A. Par ailleurs, l'élève
devait deviner que l'emploi du temps existait : aucune carte sur son accueil,
aucune notification à la publication.

---

## 2. Correctifs livrés

| # | Fichier | Correctif |
|---|---------|-----------|
| A | `app/emploi_du_temps.py` | Nouvelle `niveau_du_creneau(creneau)` → `normalize_level(level or "")`. `creneaux_visibles(user)` renvoie désormais une **liste triée** `(weekday, start_min, end_min)` comparant les niveaux **normalisés** en Python (un `filter` SQL ne peut pas rattraper les anciennes écritures). `conflit()` réécrite sur les niveaux normalisés : `« 6eme »` 08 h–10 h puis `« 6ème »` 09 h–11 h → **refusé**. |
| B | `app/blueprints/emploi_du_temps.py` | Nouvelle `_peut_publier(module)` = `can_manage_module(...)` **ou** `module.subject_id == g.user.professor_subject_id`. `_modules_gerables()` fait le repli sur les cours **de la matière** du professeur. Un professeur d'une autre matière ne voit **jamais** ces cours (règle V3.0 préservée, testée). |
| C | `app/templates/admin/emploi_du_temps.html` | `<select name="level">` alimenté par `SCHOOL_LEVELS` + option « Tous les niveaux ». `admin_creer()` normalise et **refuse** un niveau inconnu (« Niveau « CM2 » non reconnu »). |
| C | `app/blueprints/emploi_du_temps.py` | Nouvelle `_prevenir_eleves(creneau)` : `notify_many(...)` vers les élèves actifs du niveau (déduplication `edt:<id>`, URL `emploi_du_temps.index`, icône calendrier). |
| C | `app/templates/user/dashboard.html` | Carte **« Mon emploi du temps »** (`#emploi-du-temps`) sur l'accueil élève : cours du jour, sinon prochain cours, sinon message d'attente ; bouton « Voir la semaine (N créneaux) ». |
| C | `app/blueprints/user.py` | `dashboard()` fournit `edt_jour`, `edt_total`, `edt_prochain`. |
| C | `app/static/css/app.css` | Section 44 : `.edt-carte*` (crème, traits noirs, cohérent avec la peau créative globale, lisible au clair comme au sombre). |

**Non modifié** (aucune régression) : page `/emploi-du-temps`, export `.ics`,
export `.csv` administrateur, `valider_creneau`, `grille`, `prochain_cours`,
`vers_ics`, bornes 06 h–22 h, durée maximale 4 h, modèle `ScheduleSlot`,
rôles et permissions.

---

## 3. Preuves mesurées (local, puis production)

### Local — avant / après

| Scénario | Avant | Après |
|---|---|---|
| 4 créneaux 6ème (« 6ème », « 6eme », « 6e », « Sixième ») vus par un élève `« 6ème »` | **1** | **4** |
| Formulaire de publication pour un professeur sans cours attribué | **absent** | **présent**, cours de sa matière proposé |
| Professeur d'une autre matière | — | **aucun** cours visible |
| Conflit `« 6eme »` 08–10 puis `« 6ème »` 09–11 | accepté | **refusé** (« occupe déjà »), 1 seul créneau en base |
| Niveau `« CM2 »` | accepté | **refusé** (« non reconnu »), 0 créneau créé |
| Notification à la création d'un créneau 6ème | aucune | **1** (élève de 6ème incluse, élève de 3ème exclue) |
| Accueil élève | — | carte « Mon emploi du temps » + « Aujourd'hui » + « Voir la semaine » |

### Tests automatisés

- `tests/test_v41_emploi_du_temps.py` — **22 tests**, 3 blocs (normalisation et
  visibilité, professorat et permissions, notifications + accueil + `.ics`).
- Suite complète : **785 passed** (`PYTHONPATH=. python3 -m pytest -q`, ~5 min 20 s).
- Deux tests de `test_notifications_intelligentes.py` dépendaient de l'heure de
  lancement (heures calmes 22 h → 6 h) : ils échouaient la nuit **sans qu'aucun
  code ne change** (vérifié sur l'archive de production). Ils fixent désormais
  l'horloge en journée ; la règle métier n'est pas modifiée.

### Production — après déploiement

| Vérification | PythonAnywhere | Render |
|---|---|---|
| `/sante` | build **1.017.0**, bdd OK, statut ok | build **1.017.0**, bdd OK, statut ok |
| `verify.py` | **tout est conforme** | **tout est conforme** |
| Formulaire admin : sélecteur de niveau | « Tous les niveaux » + 7 niveaux | idem |
| Cours proposés au formulaire | 12 | 12 |
| Créneaux réels publiés (allemand) | **6** | **7** |
| Élève `apprenant` (6ème) sur `/emploi-du-temps` | **2 créneaux** — « 2 créneaux · niveau 6ème · prochain cours demain : Allemand — 6ème à 08h00 » | idem |
| Isolation des niveaux | un élève de 6ème ne voit **pas** la 5ème, la 4ème, la 3ème, la Terminale | idem |
| Carte « Mon emploi du temps » sur l'accueil | **présente** (bureau et mobile) | présente |
| Export `.ics` | 200, `text/calendar`, 2 `VEVENT` pour l'élève, 6 pour le super admin | 200, 3 / 7 |
| Débordement horizontal (1440 px / 390 px) | **0 px** | 0 px |
| Erreurs JavaScript | **aucune** | aucune |

Captures : `prod-edt-bureau.png`, `prod-edt-mobile.png`, `prod-accueil-bureau.png`,
`prod-accueil-mobile.png` (production) ; `edt-accueil-bureau.png`,
`edt-page-mobile.png` (local).

---

## 4. Ce que l'élève voit maintenant

1. Sur son **accueil**, une carte « Mon emploi du temps » : les cours du jour ou,
   à défaut, le prochain cours avec le nom de la matière et l'heure.
2. Un bouton **« Voir la semaine (N créneaux) »** vers la page complète, sans
   détour par un menu.
3. Sur la page, la semaine découpée par jour, chaque créneau affichant matière,
   salle, niveau et un lien « Ouvrir le cours », plus le bouton
   **« Ajouter à mon agenda (.ics) »**.
4. À chaque nouveau créneau publié par un professeur ou par le super
   administrateur (ou un admin habilité), une **notification** l'informe, avec
   un lien direct vers l'emploi du temps.
5. Aucun créneau de son niveau ne peut plus « disparaître » : les écritures
   anciennes (`6eme`, `6e`, `Sixième`) sont désormais reconnues.

Sur mobile (390 px), la carte et la page restent lisibles, sans débordement
horizontal ; la page est accessible depuis l'onglet « Accueil » et la barre de
navigation existante.

---

## 5. Files d'attente connues (rien de bloquant)

- Un **onglet mobile dédié** « Emploi du temps » n'a pas été ajouté : la barre
  mobile compte déjà 7 onglets et la carte d'accueil couvre le besoin. À décider
  avec le propriétaire du site plutôt que de casser la grille existante.
- Les créneaux de production sont des créneaux **réels** du cours d'allemand
  (Lundi/Mercredi 6ème, Mardi 5ème et Terminale, Lundi 4ème, Jeudi 3ème) : ils
  peuvent être supprimés ou remplacés depuis `/admin/emploi-du-temps` à tout
  moment, sans intervention technique.

---

## 6. Déploiement

```
sauvegarde_prod.py avant-1.017.0
  → PA : 21 779 lignes / 41 tables (backups/production-pythonanywhere-avant-1.017.0.json.gz)
  → Render : 19 840 lignes / 41 tables (backups/production-render-avant-1.017.0.json.gz)

tar czf app/static/releases/ticmaster-v36b21.tar.gz   (2 078 313 o, 343 fichiers, 0 secret)
deploy_pa_1017.py   → 9/9 fichiers + sha256 vérifiés ×3 → reload webapp
Render              → PATCH buildCommand (v36b21) → POST /deploys → live en 70 s
/sante ×2           → build 1.017.0, bdd OK
verify.py ×2        → conforme sur les deux sites
```
