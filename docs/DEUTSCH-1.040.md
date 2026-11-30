# 1.040.0 — Rôles Deutsch et accès aux cours d'allemand 🇩🇪

**Build :** 1.040.1 · **Version produit :** V3.6 · **Date :** 16/11/2026
**Archives :** `ticmaster-v36b56.tar.gz` (1.040.0) puis `ticmaster-v36b57.tar.gz` (1.040.1)

---

## 1. Ce qui a été demandé

> « Gérer les rôles des étudiants en allemand : quatre niveaux (A1, A2, B1, B2),
> une restriction stricte par niveau, des autorisations exceptionnelles données
> par la Super Admin, et six onglets totalement inaccessibles aux comptes Deutsch.
> Il ne s'agit pas simplement de cacher des boutons. »

Le besoin se résume en cinq promesses :

1. **quatre rôles** — Deutsch A1, A2, B1, B2 ;
2. **restriction réelle** — un A1 ne voit que le A1, y compris par URL directe,
   par appel d'API et dans les données envoyées à la page ;
3. **autorisations exceptionnelles** — un niveau entier ou un chapitre précis,
   enregistrées en base avec la date et l'administrateur responsable,
   révocables à tout moment ;
4. **onglets fermés** — Mes devoirs, Mes cours, Bibliothèque, Modules d'étude,
   Examens trimestriels et **Battle Étudiants** ;
5. **rien d'autre ne change** — les élèves, les professeurs, les administrateurs
   et le fondateur gardent exactement leurs accès.

---

## 2. Analyse préalable (avant toute modification)

| Élément existant | Constat | Décision |
|---|---|---|
| `User.role` (`super_admin`, `admin`, `user`) | Trois rôles figés, contrôlés par `roles_required` | **Ajout** d'un quatrième rôle `deutsch`, sans toucher aux trois autres |
| Table `users` | Aucune colonne de niveau | **Ajout** de `deutsch_level` (VARCHAR(4), `NULL` pour tous les autres comptes) |
| Six espaces scolaires | Routes `learning.*`, `devoirs.*`, `bibliotheque.*`, `exam.*`, `emploi_du_temps.*`, `creatif.*` | **Garde serveur globale** : refus 403 avant la vue |
| Battle (1.039.0) | Deux arènes (`etudiants`, `allemagne`), une seule logique serveur | **Aucune réécriture** : la garde ferme l'arène Étudiants aux comptes Deutsch |
| Parcours allemand (1.038.0) | 41 leçons, niveaux A1/A2/B1/AUP | **Ajout du B2** (6 leçons) : un rôle sans contenu serait un espace vide |
| Authentification | Sessions, CSRF, verrouillage après 5 échecs, journal d'audit | **Réutilisée telle quelle**, jamais dupliquée |
| Migrations | `ensure_schema()` idempotent | **Prolongé** (`_normaliser_v40`), aucune table supprimée |

Aucun fichier n'a été supprimé, aucune table renommée, aucun compte existant
n'a été modifié.

---

## 3. Les quatre rôles

Un compte Deutsch est un compte `role = "deutsch"` avec un **niveau principal**
`deutsch_level` parmi `A1`, `A2`, `B1`, `B2`.

```
role = "deutsch"  +  deutsch_level = "A2"   →  étudiant Deutsch A2
```

* le libellé affiché est « 🇩🇪 Deutsch A2 — Élémentaire » ;
* la propriété `User.is_deutsch` remplace partout le test de rôle ;
* les trois rôles historiques sont intacts (`ROLES` contient les quatre
  valeurs, `can_manage_user`, `roles_required` et le panneau Super Admin
  ne changent pas de comportement).

---

## 4. Le modèle d'autorisation

### 4.1 Une seule fonction de vérité

`app/deutsch_acces.py` calcule l'accès **à partir de la base**, jamais depuis
le navigateur :

```python
Acces(complet, principal, niveaux, lecons, permissions)

acces_de(user)            # un compte non-Deutsch → Acces(complet=True)
peut_ouvrir_lecon(user, cle)
niveau_visible(user, niveau)
```

* `complet=True` pour tous les autres rôles : **aucun changement** pour eux ;
* pour un compte Deutsch : `niveaux = {niveau principal} ∪ {niveaux autorisés}`,
  `lecons = {chapitres offerts}`.

### 4.2 Table `deutsch_permissions`

| Colonne | Rôle |
|---|---|
| `user_id` | l'étudiant concerné |
| `kind` | `niveau` ou `lecon` |
| `target` | `A2` ou `a2-05` |
| `note` | motif libre, conservé |
| `granted_by_id` | **qui** a accordé l'accès |
| `created_at` | **quand** |
| `revoked_at`, `revoked_by_id` | trace du retrait — la ligne n'est **jamais** effacée |

Une autorisation accordée deux fois ne crée pas de doublon ; un retrait est
immédiat (la requête suivante est déjà refusée).

### 4.3 Matrice par défaut

| | A1 | A2 | B1 | B2 | Aller en Allemagne | Battle Allemagne | Cours scolaires | Devoirs | Bibliothèque | Modules | Examens | Battle Étudiants |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Deutsch A1** | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Deutsch A2** | ❌ | ✅ | ❌ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Deutsch B1** | ❌ | ❌ | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Deutsch B2** | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Élève / Admin / Super Admin | inchangé | | | | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

Le parcours **Au Pair** reste un bonus ouvert : il ne fait pas partie des
quatre niveaux scolaires.

---

## 5. La garde serveur (le cœur du dispositif)

`installer_garde(app)` branche un `before_request` qui s'exécute **après** le
chargement de l'utilisateur et **avant** toute vue :

```
compte Deutsch ?  ──non──▶  comportement historique, sans aucune modification
       │oui
       ├─ learning.*, devoirs.*, bibliotheque.*, exam.*, emploi_du_temps.*, creatif.*, admin.*
       │     → 403 « Espace réservé » (page dédiée) ou 403 JSON si /api/
       ├─ user.my_progress, user.my_bulletin, user.history, user.leaderboard
       │     → redirection vers la progression / la Battle allemande
       ├─ social.battle_home            → redirection vers /battle/allemagne
       └─ social.battle_room (<code>)   → salle de l'arène Étudiants ? refus
```

Dans le module allemand lui-même, chaque route refiltre :

* `/allemagne/cours`, `/allemagne/exercices`, `/allemagne/vocabulaire`,
  `/allemagne/ecoute` ne construisent leur contenu qu'avec les niveaux autorisés ;
* `/allemagne/lecon/<cle>` vérifie l'autorisation **avant** la progression et
  renvoie `403` avec la page « 🔒 Dieser Kurs ist gesperrt ! » ;
* `/allemagne/api/lecon/<cle>/terminer` et `/allemagne/api/exercice` renvoient
  `403 {"verrou": true}` : **rien n'est écrit en base** ;
* `_etat()` ne descend plus les niveaux fermés : leurs titres, leurs
  vocabulaire et leurs exercices ne partent jamais au navigateur.

### La Battle Allemagne

* un A1 ne peut pas **créer** une battle sur un niveau qu'il ne suit pas (403) ;
* il ne peut pas **rejoindre** une salle dont une question porte sur un niveau
  fermé (403 avec la liste des niveaux en cause) ;
* `/api/battle/state` et `/api/battle/answer` réappliquent la même règle : un
  code de salle transmis hors de l'interface ne contourne rien.

---

## 6. Le panneau Super Admin

`app/blueprints/deutsch_admin.py`, préfixe `/admin/deutsch`, **réservé au super
administrateur** (`super_admin_required`) :

| Route | Action |
|---|---|
| `GET /admin/deutsch/` | statistiques (total, A1, A2, B1, B2, actifs, suspendus, progression moyenne, autorisations actives) + tableau + recherche et filtres |
| `GET/POST /admin/deutsch/nouveau` | créer un compte (nom, prénom, e-mail, identifiant, niveau, mot de passe temporaire défini **ou** généré) |
| `GET /admin/deutsch/<id>` | fiche : progression réelle, niveau, autorisations, leçons et accès réels |
| `POST /admin/deutsch/<id>/modifier` | corriger prénom, nom, nom affiché, e-mail (jamais le rôle) |
| `POST /admin/deutsch/<id>/niveau` | changer le niveau principal |
| `POST /admin/deutsch/<id>/permission` | accorder un niveau ou un chapitre (avec motif) |
| `POST /admin/deutsch/<id>/permission/<pid>/retirer` | révoquer (horodaté, signé) |
| `POST /admin/deutsch/<id>/statut` | suspendre / réactiver |
| `POST /admin/deutsch/<id>/mot-de-passe` | générer un mot de passe temporaire |
| `POST /admin/deutsch/<id>/supprimer` | supprimer (confirmation = identifiant exact) |

Toutes les écritures passent par `log_audit` :
`deutsch.student_created`, `deutsch.level_changed`, `deutsch.permission_granted`,
`deutsch.permission_revoked`, `deutsch.status_changed`, `deutsch.password_reset`,
`deutsch.student_deleted`.

Rien n'est cru sur parole : le niveau est validé contre `NIVEAUX_DEUTSCH`,
la cible d'une autorisation contre les leçons réellement publiées
(`cible_valide`), et la suppression exige l'identifiant exact.

---

## 7. Les espaces personnalisés

* **Étudiant Deutsch** — `GET /allemagne/espace` (et `/espace` redirigé) :
  « Willkommen! 🇩🇪 — Bienvenue dans ton espace Deutsch A1 », son niveau, ses
  accès supplémentaires, ses leçons, sa progression réelle, ses exercices, ses
  résultats, ses récompenses et sa Battle allemande.
* **Navigation** — barre latérale et barre mobile dédiées : Mon espace Deutsch,
  Aller en Allemagne, Battle Allemagne, Ma progression, Mon vocabulaire,
  Messages, Actualités, profil. Aucun onglet scolaire n'est proposé.
* **Super Admin** — entrée « Gestion des étudiants — Deutsch 🇩🇪 » dans la
  section *Pilotage*, juste après « Gestion des élèves ».

---

## 8. Le niveau B2

Le parcours s'arrêtait au B1 : un rôle B2 aurait été un espace vide. Six leçons
ont été ajoutées (`b2-01` à `b2-06`) — argumenter, Konjunktiv II, passif,
style soutenu, candidature, discours rapporté — avec vocabulaire, phrases,
exercices corrigés côté serveur et **18 questions** pour la Battle Allemagne.

Le parcours compte désormais **47 leçons** et **88 questions** de battle
(A1 49, A2 7, B1 5, B2 18, AUP 9).

---

## 9. Migrations

`ensure_schema()` ajoute, sans jamais supprimer :

* `users.deutsch_level` (VARCHAR(4)) ;
* la table `deutsch_permissions` (créée par `db.create_all()`) ;
* `_normaliser_v40()` : un compte `deutsch` sans niveau reçoit `A1` — aucune
  autre ligne n'est touchée ;
* `battle_rooms.universe` reste normalisé par `_normaliser_v39()`.

---

## 10. Vérifications

### Tests automatisés

```
tests/test_v1040_deutsch_roles.py    50 passed
tests/test_v1038_allemagne.py        37 passed
tests/test_v1039_battle_allemagne.py 26 passed
pytest tests                         1 165 passed, 0 échec
```

Les 50 tests de la 1.040.0/1.040.1 couvrent : les quatre niveaux (ouverture de son
niveau, refus des autres), le message exact du verrou, l'absence de contenu
dans la réponse refusée, le filtrage des pages, les API, les six onglets, la
Battle Étudiants fermée, les autres rôles intacts, le panneau Super Admin
(création, niveau, autorisation, retrait, suspension, suppression, recherche),
la migration et l'absence de toute route permettant à un élève de changer
son rôle.

### Parcours réel dans le navigateur

`python3 tools/pw_deutsch_1040.py` (atelier, `--reset`) :

* deA1 : espace, navigation sans onglet scolaire, `/cours` → 403,
  `a2-01` → « 🔒 Dieser Kurs ist gesperrt ! », `a1-01` → 200,
  Battle Étudiants → arène allemande ;
* deB2 : A1 refusé, B2 ouvert ;
* root : panneau, création d'un compte A2, autorisation A2 accordée depuis la
  fiche, puis vérification que la leçon A2 **s'ouvre immédiatement** ;
* 4 pages × 4 largeurs (320, 390, 768, 1440) : **aucun débordement
  horizontal**, **aucune erreur JavaScript**.

### Comptes de test (atelier)

| Compte | Niveau | Mot de passe |
|---|---|---|
| `deA1` | A1 | `MotDePasse2026!` |
| `deA2` | A2 | `MotDePasse2026!` |
| `deB1` | B1 | `MotDePasse2026!` |
| `deB2` | B2 | `MotDePasse2026!` |
| `root` | Super Admin | `MotDePasse2026!` |

En production, les comptes se créent depuis `/admin/deutsch/nouveau` : le mot
de passe temporaire est affiché **une seule fois** et l'étudiant doit le
changer à sa première connexion.

---

## 10 bis. Deuxième passe — ce que la spécification demandait encore (1.040.1)

La première livraison couvrait la sécurité (rôles, restrictions, autorisations).
La relecture de la spécification point par point a montré cinq manques réels,
tous corrigés ici :

| Exigence | Avant | Maintenant |
|---|---|---|
| §1 « Modifier » un étudiant | seuls le niveau, le statut et les permissions étaient modifiables | nouvel écran **Identité et contact** (prénom, nom, nom affiché, e-mail) ; le rôle et le niveau ne passent **jamais** par ce formulaire |
| §6 boutons du tableau | *Fiche* + *Suspendre* seulement | **Voir le profil · Modifier · Gérer (Changer le niveau · Gérer les permissions · Supprimer le compte) · Suspendre / Réactiver** — sur ordinateur (menu déroulant) et sur téléphone (boutons) |
| §4 « passer les évaluations autorisées » | aucun écran dédié | **`/allemagne/evaluations`** : relevé des quiz autorisés, meilleur score, moyenne par niveau, entrée dans la leçon |
| §4 « classements entre étudiants autorisés » | pas de classement | **classement de l'arène Allemagne** (points et parties issus de `battle_members`, jamais ceux de l'arène Étudiants, comptes suspendus exclus) |
| §9 responsive 320 px | le tableau de la fiche débordait à 320 px | liste de cartes : **aucun débordement** de 320 à 1440 px |

Détails de mise en œuvre :

* `POST /admin/deutsch/<id>/modifier` — validation serveur (e-mail unique et
  bien formé), journal d'audit `deutsch.student_updated`, **champs `role` et
  `niveau` ignorés même s'ils sont envoyés** (test dédié).
* `GET /allemagne/evaluations` — la liste est construite à partir de
  `_etat()`, donc un étudiant A1 n'y voit aucune clé A2/B1/B2 ; un élève
  ordinaire y voit tout le parcours (comportement historique préservé).
* Le classement est calculé en SQL sur l'arène `allemagne` uniquement.

Les tests passent de **42 à 50** (huit nouveaux : modification, refus des
champs hostiles, e-mail en double, réservation au super admin, actions du
tableau, évaluations filtrées ×2, classement réel).

---

## 11. Ce qui n'a pas changé

* les trois rôles historiques et leurs permissions ;
* le Battle Étudiants (aucune ligne, aucun score, aucune question modifiés) ;
* les onze autres espaces (messages, actualités, bibliothèque, devoirs,
  examens, emploi du temps…) ;
* l'authentification, la CSRF, le verrouillage des comptes, le journal d'audit ;
* `app/static/css/app.css` : les nouveaux styles sont locaux (`deutsch.css` et
  blocs `<style>` de deux gabarits).

---

## 12. Limites connues et points à valider

1. Le parcours B2 a été **écrit** dans cette livraison : il demande une relecture
   pédagogique (contenu allemand) avant d'être présenté comme définitif.
2. La messagerie et les actualités restent ouvertes aux comptes Deutsch : elles
   ne font pas partie des six onglets scolaires fermés, et un étudiant doit
   pouvoir recevoir les consignes de son administrateur.
3. Les autorisations « chapitre » ouvrent la leçon sans ouvrir son niveau : la
   leçon suivante reste verrouillée par la progression, comme prévu.
4. Les comptes de démonstration de production restent inchangés : aucune
   création de compte n'est faite sans validation du fondateur.
