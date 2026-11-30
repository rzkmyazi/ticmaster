# Phase « Espace élève » — build 1.026.0

**Date** : 12 novembre 2026 · **Version** : V3.6 build 1.026.0
**Périmètre demandé** : P1 (vérité et hiérarchie) + P3 (navigation mobile), plus les contrastes de texte.
**Hors périmètre, volontairement non touché** : dashboards Professeur et Super Administrateur, rôles,
permissions, modèles et routes existantes, P2, P4, P5.

---

## 1. Ce qui était faux, et ce qui a changé

| Problème constaté | Correction |
|---|---|
| « Programme terminé ! » s'affichait même à un élève qui n'avait **rien commencé** | Message conditionné à `progress.total > 0` **et** `done >= total`. Trois états distincts : *premier pas*, *reprise*, *parcours réellement terminé* |
| Pluriels fautifs (« 1 leçons », « 0 devoirs ») | Filtre Jinja `pluriel(nombre, mot)` ajouté côté serveur ; tous les compteurs du tableau de bord l'utilisent |
| Le tableau de bord ne disait pas **quoi faire maintenant** | Carte unique en tête : devoir le plus urgent → sinon cours à reprendre → sinon premier pas → sinon parcours terminé |
| Les devoirs n'étaient accessibles qu'en passant par « Mes cours » | Carte « Devoirs » dédiée + onglet **Devoirs** dans la barre mobile, avec pastille |
| La barre mobile de l'élève avait **7 onglets** de 55 px, libellés tronqués, sans devoirs | **5 onglets** (Accueil · Cours · Devoirs · Exercices · Plus) + feuille « Plus » de 12 destinations |
| 34 textes sous le seuil WCAG AA | Contrastes remontés **pour le texte seulement** ; aplats, boutons et icônes inchangés |
| Grandes zones vides à l'impression et dans les captures | `initReveal()` ne met plus en pause les blocs déjà visibles, et relance tout après 2,5 s (filet de sécurité) |

## 2. Le tableau de bord, état par état

1. **Devoir en attente** → « À faire maintenant : *titre du devoir* », échéance réelle, bouton « Ouvrir le devoir ».
   Les devoirs en retard sont signalés, pas masqués.
2. **Aucun devoir, cours commencé** → « Reprendre où vous en étiez », prochaine leçon nommée.
3. **Rien de commencé** → « Première étape », invitation à choisir un cours. **Aucune** promesse de fin.
4. **Tout terminé** → « Parcours terminé — Toutes les leçons sont terminées », uniquement si c'est vrai.

Vérifié par `tests/test_app.py::test_accueil_eleve_ne_mens_pas_sur_son_parcours` (4 étapes successives,
sur de vraies leçons et de vrais `LessonProgress`).

## 3. La barre mobile (P3)

| Largeur | Onglets | Taille d'un onglet | Feuille « Plus » | Débordement |
|---|---|---|---|---|
| 320 px | 5 | 62 × 52 px | 2 colonnes | 0 px |
| 360 px | 5 | 70 × 52 px | 3 colonnes | 0 px |
| 390 px | 5 | 76 × 52 px | 3 colonnes | 0 px |
| 430 px | 5 | 84 × 52 px | 3 colonnes | 0 px |
| 1440 px | masquée | — | — | 0 px |

La feuille « Plus » rassemble **Mon bulletin, Battle, Messages, Classement, Ma progression, Mes résultats,
Examens, Bibliothèque, Annonces, Mon profil, Paramètres, Se déconnecter**. Ouverture au doigt, fermeture
par la croix, par le fond ou par `Échap`, focus rendu au bouton, `aria-expanded` tenu à jour, défilement de
la page verrouillé pendant l'ouverture.

Le compte administrateur garde **exactement** sa barre précédente : branche `current_user.is_admin` non
modifiée (`tests/test_app.py::test_barre_donglets_mobile` le vérifie).

## 4. Contrastes (texte uniquement)

Fonds réels : papier `#fdf8ec`, carte `#fffdf7`, pastille pêche `#ffe3c2`.

| Rôle | Avant | Après | Ratios mesurés |
|---|---|---|---|
| accent texte | `#f97316` — 2,64:1 | **`#a34d07`** | 5,70 / 5,47 / **4,70** sur pastille |
| encre douce | `#8b7f70` — 3,69:1 | **`#665c50`** | 6,43 / 6,17 / 5,94 |
| ambre (rangs) | `#fbbf24` — 1,58:1 | **`#92400e`** | 6,97 / 6,69 / 6,44 |

Deux couleurs posées en style inline ont été traitées séparément, sans toucher aux aplats :
`.level-banner strong` et le lien « Ouvrir » du catalogue (`--cyan`, 1,8:1 → `--texte-accent`).

**Mesure finale** : 14 pages × 2 formats (390 et 1440 px) → **0 texte sous WCAG AA**, **0 cible < 24 px**,
**0 px de débordement horizontal**. Le script de mesure (Chromium, `getComputedStyle`, remontée des fonds
opaques, seuils 4,5:1 et 3:1 pour le grand texte) ne signale plus aucun écart.

## 5. Corrections techniques trouvées en chemin

- `app/blueprints/devoirs.py` : `from .models import AssignmentSubmission` → **`from ..models`**.
  L'import échouait et l'exception était avalée par le `try/except` : **la pastille ne s'affichait jamais**.
- `app/templates/user/dashboard.html` : bloc emploi du temps réécrit sur les vrais attributs
  (`creneau.debut`, `creneau.module.title`, `edt_prochain.creneau.jour_libelle`) — l'ancien code appelait
  `start_time`, inexistant, et faisait tomber la page (`UndefinedError`).
- `app/static/js/app.js` : `initReveal()` ne fige plus le contenu hors écran ; filet de sécurité à 2,5 s et
  à l'impression ; `prefers-reduced-motion` respecté.
- `app/blueprints/user.py` : `emploi_du_temps.mon_emploi` n'existe pas → `emploi_du_temps.index`.
- Barre du haut à 320 px : titre lisible sur 2 lignes, bouton recherche compacté, cibles 36 px.

## 6. Preuves

- `pytest tests -q` → **863 tests verts** (860 avant la phase + 3 nouveaux).
  Nouveaux tests : `test_pastille_devoirs_sur_la_barre_mobile`, `test_accueil_eleve_ne_mens_pas_sur_son_parcours`,
  `test_chaque_lien_de_l_accueil_eleve_existe` ; `test_barre_donglets_mobile` réécrit pour les 5 onglets.
- Les **35 liens internes** de l'accueil élève répondent tous < 400 (test automatisé + parcours Playwright).
- Captures : `apercus/eleve/espace_{320,360,390,430,1440}.png`, `plus_{320,360,390,430}.png`.
- `tools/verify.py` reçoit un bloc de contrôle « espace élève » (états du tableau de bord, 5 onglets,
  feuille Plus, absence de « Programme terminé », 7 pages supplémentaires).

## 7. Ce qui n'a pas été fait (et pourquoi)

- **P2** (refonte complète des autres écrans élève), **P4** (densité de `/cours` et `/ma-progression`),
  **P5** (micro-copie générale) : reportés, comme convenu.
- Aucune bascule de palette : la peau **crème / mandarine** est conservée. Le bleu-cyan de la page de
  connexion reste un cas isolé, non appliqué à l'espace élève.
- Aucune donnée fictive : tous les chiffres viennent de la base (devoirs publiés, `LessonProgress`,
  `Attempt`, créneaux d'emploi du temps).
