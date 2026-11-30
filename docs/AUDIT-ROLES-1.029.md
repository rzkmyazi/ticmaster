# Audit des trois rôles — ce qui manque, ce qui est à améliorer

**Build 1.029.0 · 12 novembre 2026 · TIC MASTER Aupairworld MADA**

Cet audit précède toute modification, conformément à la règle du projet : *aucun changement
avant un rapport technique précis et un plan priorisé*.

---

## 1. Méthode

| Contrôle | Mesure |
|---|---|
| Crawl réel du site, par rôle | **90 pages × 3 rôles** (élève, professeur, super administrateur) sur `aupairworldmada.pythonanywhere.com` |
| Pages cassées | **0** : aucune 404, aucune 500, aucune page blanche |
| Routes déclarées | 257 routes, 18 blueprints |
| Endpoints jamais liés | 13, tous des API ou fichiers techniques (`/sante`, `robots.txt`, `service-worker`, API de présence…) — aucun écran orphelin |
| Menus rendus | comparés aux écrans réellement ouvrables, rôle par rôle |
| Recherche | présente sur catalogue de cours, bibliothèque, modules, élèves, connexions |
| États vides | les trois tableaux de bord affichent des données réelles ; aucun gabarit « à venir » |

**Conclusion de l'inventaire** : le site n'est pas cassé. Les manques sont de trois ordres —
**confidentialité**, **cohérence des menus**, **travail quotidien non outillé**.

---

## 2. Ce qui manque — constats vérifiés

### P1 — Confidentialité : un professeur voit les sessions du fondateur

`/admin/sessions` (« Utilisateurs connectés ») et `/admin/connexions` sont protégés par
`@admin_required`, pas par `@super_admin_required`. Vérifié en direct : connecté en
`admin.demo`, la page cite **`Aupairworld Mada`** (super administrateur) avec son appareil, son
adresse IP et son activité.

Or la règle de révocation, écrite dans le même fichier (`_can_revoke_session`), dit
explicitement : *« jamais la session d'un super administrateur quand on est administrateur »*.
L'écran contredit donc sa propre règle, et la navigation classe d'ailleurs « Surveillance des
activités » dans **« Contrôle du fondateur »**.

**Correctif** : un professeur ne voit que les sessions des comptes **élèves** ; le fondateur
voit tout. Aucune fonction retirée : le professeur garde la surveillance de sa classe.

### P2 — Menus incohérents (3 défauts mesurés)

| Défaut | Vérification |
|---|---|
| **« Emploi du temps » absent du menu élève** | la page répond **200** et propose même un export calendrier `.ics` ; elle n'est atteignable que depuis le tableau de bord |
| **Doublon dans le menu professeur** | « Élèves en ligne » **et** « Utilisateurs en ligne » pointent la **même** page |
| **« Paramètres » inaccessible aux professeurs et au fondateur** | la page répond **200** (affichage, notifications, sécurité du compte) mais l'entrée est masquée pour tout compte administrateur ; seuls les élèves la voient, et seulement sur mobile |

Sur mobile, la feuille « Plus » de l'élève omet aussi **Emploi du temps** et **Actualités**.

### P3 — Le travail quotidien n'est pas outillé : les copies à corriger

Un devoir sait compter ses rendus, et le détail d'un devoir affiche les notes. Mais **rien,
nulle part, ne dit au professeur qu'il a des copies en attente** : ni son tableau de bord, ni
son menu. Il doit ouvrir chaque devoir pour le découvrir. C'est le manque le plus concret pour
un professeur, et le fondateur n'a pas non plus de vue globale.

**Ajout** : carte « **Copies à corriger** » sur le tableau de bord, dans le périmètre du rôle
(ses cours pour un professeur, tous les cours pour le fondateur), avec le nombre réel de rendus
non notés et un accès direct.

---

## 3. Plan priorisé

| # | Priorité | Action | Risque | Vérification |
|---|---|---|---|---|
| 1 | **P1** | Sessions et connexions : un professeur ne voit que les comptes élèves | faible | test : le nom du fondateur n'apparaît pas pour `admin.demo`, apparaît pour le fondateur |
| 2 | **P2** | Menu élève : ajouter « Emploi du temps » | nul | test sur le HTML rendu |
| 3 | **P2** | Menu professeur : retirer le doublon | nul | test : une seule occurrence |
| 4 | **P2** | « Paramètres » visible pour tous les rôles | nul | test par rôle |
| 5 | **P2** | Mobile : « Emploi du temps » et « Actualités » dans la feuille « Plus » | nul | test sur le HTML |
| 6 | **P3** | Carte « Copies à corriger » (professeur + fondateur) | faible | test : compteur exact, périmètre respecté |
| 7 | — | Documentation + version 1.029.0 + archive v36b37 + déploiement des deux sites | — | `pytest`, `verify.py` sur PA **et** Render |

**Non retenu pour cette phase** (demande explicite ou hors périmètre) : assiduité (2 tables),
bulletin de compétences, toute suppression de fonctionnalité, tout changement de rôle.

---

## 4. Règle de sécurité rappelée

Aucune table, aucune colonne, aucune donnée, aucun compte supprimés. Aucune migration.
Le correctif de confidentialité **restreint** un affichage, il ne supprime aucun écran et ne
change aucun rôle : il aligne l'affichage sur la règle de révocation déjà en vigueur.

---

## 5. Réalisé et vérifié (12/11/2026)

| Point | État | Preuve |
|---|---|---|
| Sessions et connexions filtrées par rôle | fait | 3 tests : le fondateur invisible pour un professeur, visible pour lui-même ; journal aligné |
| « Emploi du temps » au menu élève | fait | test sur le HTML rendu (lien de navigation) |
| Doublon « Utilisateurs en ligne » retiré | fait | test : le libellé disparaît de la barre latérale |
| « Paramètres » pour tous les rôles | fait | test par rôle + `GET /parametres` = 200 |
| Calendrier et actualités dans la feuille mobile | fait | test sur la feuille « Plus » |
| Carte « Copies à corriger » | fait | 3 tests : compteur exact, message d'absence, cloisonnement entre professeurs |
| Suite complète | **882 tests verts, 1 ignoré** | `pytest tests` |
| Contrôles de bout en bout | 7 nouveaux dans `tools/verify.py` | exécutés sur les deux instances |

**Décision de périmètre** : aucun écran supprimé, aucun rôle modifié, aucune table créée.
Le correctif de confidentialité **restreint une lecture** ; il n'empêche pas un professeur de
surveiller sa classe, il l'empêche de lire les connexions de l'équipe.

---

## 6. Mise en ligne (12/11/2026)

| Instance | Build | Contrôles |
|---|---|---|
| `aupairworldmada.pythonanywhere.com` | **1.029.0** | **`verify.py` : tout est conforme ✔** (arbres local et serveur identiques) |
| `ticmaster.onrender.com` | **1.029.0** | fonctions nouvelles vérifiées une à une (voir ci-dessous) |

Sur Render, `verify.py` ne peut pas dérouler ses contrôles de bout en bout : il se connecte
avec le compte **fondateur**, dont le mot de passe appartient au propriétaire (changé par lui le
12/11 à 19:15). Tout ce qui passe par ce compte échoue donc, sans rapport avec le code.

Les points de cette phase ont été vérifiés **directement en production Render**, avec les
comptes réellement disponibles :

| Contrôle | Render |
|---|---|
| « Copies à corriger » sur le tableau de bord du professeur | présent |
| Doublon « Utilisateurs en ligne » | disparu |
| « Paramètres » au menu du professeur | présent |
| Sessions du fondateur pour un professeur | **invisibles** |
| « Emploi du temps » au menu de l'élève | présent |
| Calendrier + actualités dans la feuille mobile | présents |

`tools/verify.py` accepte désormais `SUPER_USER`, `SUPER_PASSWORD`, `ADMIN_USER`,
`ADMIN_PASSWORD`, `USER_USER`, `USER_PASSWORD` : il peut contrôler une instance dont les
comptes de démonstration diffèrent, sans rien changer au code du site.
