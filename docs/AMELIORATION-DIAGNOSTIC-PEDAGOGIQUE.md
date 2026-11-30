# Amélioration suivante — diagnostic pédagogique et remédiation

**Analyse faite le 12 novembre 2026**, sur le code du build 1.027.0 (V3.6).
Aucune modification n'a été faite : ce document est le rapport technique demandé avant toute action.

---

## 1. Ce que la plateforme sait déjà — et n'exploite pas

| Donnée enregistrée | Où | Utilisée aujourd'hui par… |
|---|---|---|
| Chaque réponse d'un élève, **question par question**, avec juste/faux et points | `Answer` (`attempt_id`, `question_id`, `is_correct`, `points_awarded`) | la note globale de la copie seulement |
| Chaque tentative, avec score, statut, élimination | `Attempt` | moyennes, bulletins, classement |
| Chaque leçon lue (et quand) | `LessonProgress` | « X leçons sur Y » |
| Dernière activité d'un compte | `User.last_seen_at` | présence « en ligne » (2 min) |
| Devoirs rendus, notés ou non | `AssignmentSubmission` | pastille du personnel |

**Constat central.** La plateforme corrige question par question, mais ne dit jamais :

* à l'élève **quelle notion précise** il rate et **quoi faire maintenant** ;
* au professeur **quelles notions la classe ne comprend pas** et **quels élèves sont en décrochage**.

C'est exactement ce qui sépare un site de cours d'un **outil pédagogique dont un établissement ne peut plus se passer**.
Les données existent déjà : rien n'est à inventer, aucun chiffre ne sera fictif.

## 2. Ce qui manque, côté école

1. **Remédiation** : après un exercice raté, l'élève ne reçoit ni la notion à revoir, ni la leçon à relire, ni l'exercice à refaire.
2. **Pilotage pédagogique** : le professeur voit des moyennes, pas des **lacunes**. Il ne sait pas quelle question fait échouer 70 % de la classe.
3. **Prévention du décrochage** : un élève absent depuis 12 jours et à 20 % de réussite n'apparaît nulle part comme « à accompagner ».
4. **Assiduité** : aucune feuille de présence par créneau d'emploi du temps (l'institution en a besoin, mais c'est un chantier séparé avec migration).

## 3. Trois améliorations candidates

| # | Amélioration | Valeur éducative | Effort | Risque | Nouvelles tables |
|---|---|---|---|---|---|
| **A** | **Diagnostic & remédiation** : « Ce que je dois revoir » pour l'élève, « Notions fragiles » + « Élèves à accompagner » pour le professeur, fiche imprimable | ★★★★★ | Moyen (3–4 j de travail effectif) | **Faible** — lecture seule sur données existantes | **Aucune** |
| **B** | **Assiduité** : feuille de présence par créneau d'emploi du temps, justificatifs, taux par élève | ★★★★★ | Élevé | Moyen — migration + règles de rôle | 2 (`attendance`, `justificatifs`) |
| **C** | **Bulletin de compétences** par matière/module, imprimable en A4 | ★★★☆☆ | Moyen | Faible | Aucune (redondant avec les bulletins existants) |

## 4. Recommandation : A, en premier

**Pourquoi A d'abord** : impact pédagogique maximal, **zéro migration**, **zéro donnée inventée**,
et le professeur gagne du temps dès la première connexion. B (assiduité) reste le meilleur
candidat suivant, mais il touche au schéma et aux rôles : il mérite sa propre phase.

### Plan technique de A

**Nouveau module `app/diagnostic.py`** — fonctions pures, en lecture seule :

| Fonction | Entrée | Sortie |
|---|---|---|
| `notions_fragiles(module_ids, seuil, minimum_reponses)` | périmètre (tous les cours pour le fondateur, `created_by` pour un professeur) | questions triées par taux d'échec réel, avec module, leçon liée, nombre d'élèves concernés |
| `diagnostic_eleve(user)` | l'élève | par module : taux de réussite réel, leçons non lues, exercice non réussi → **3 actions priorisées** |
| `eleves_a_accompagner(module_ids)` | périmètre | élèves dont réussite < 50 % **ou** inactifs > 14 jours, avec la raison lisible |

**Côté élève** : un bloc « Ce que je dois revoir » en tête de `/ma-progression`
(pas de nouvelle page dans la barre : aucune navigation remaniée), avec trois liens
réels — relire la leçon, refaire l'exercice, consulter la correction.

**Côté professeur** : dans `/admin/statistiques`, deux blocs neufs —
« Notions que la classe ne comprend pas » (seuil paramétrable, défaut 40 % d'échec)
et « Élèves à accompagner ». Puis une **fiche imprimable A4** (`@media print` déjà en place)
pour l'emmener en classe.

**Côté fondateur** : les mêmes deux blocs, sur l'ensemble de l'établissement.

**Garde-fous** : périmètre `created_by` respecté (un professeur ne voit que ses cours) ;
agrégats SQL (`GROUP BY`), pas de chargement en mémoire de toutes les réponses ;
aucune note n'est modifiée ; aucune réponse n'est exposée à un autre élève.

**Critères d'acceptation**
1. Un élève ne voit que **ses** analyses (identifiant de session, jamais d'URL).
2. Un professeur ne voit que **ses** cours ; le fondateur voit tout.
3. Chaque chiffre est vérifiable par une requête (aucune estimation).
4. Moins de 300 ms de calcul supplémentaire sur `/admin/statistiques` avec 500 réponses.
5. `pytest` complet vert, `verify.py` enrichi, 0 px de débordement à 390 px.
6. Aucune table, aucun fichier, aucun compte supprimé.

## 5. Ce qui ne sera pas fait dans cette phase

* Pas de nouvelle table, pas de nouvelle colonne : A est un travail de lecture.
* Pas de note automatique ni de « prédiction » de réussite : on décrit le **passé mesuré**, on n'invente pas l'avenir.
* Pas de modification des rôles ni des permissions.
* L'assiduité (B) et la fiche de compétences (C) attendent une décision explicite.
