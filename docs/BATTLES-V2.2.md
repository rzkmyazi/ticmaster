# Battles — rôles et validation (V2.2)

**TIC MASTER Aupairworld MADA** — 30 octobre 2026

> Demande : « Réglage de l'onglet Battle, côté super administrateur : le super
> administrateur ne participe pas aux battles, ni solo ni en groupe. Il est juste
> la personne qui accepte les deux types de battle (solo : élève 1 contre élève 1 ;
> groupe : plusieurs personnes contre plusieurs personnes). Son rôle est
> d'accepter leur battle et de modifier ou ajouter d'autres questions. »

---

## 1. Règle appliquée

| Rôle | Peut créer | Peut rejoindre | Peut jouer | Accepte / refuse | Compose les questions |
|---|---|---|---|---|---|
| Élève (`user`) | oui (demande) | oui | oui | non | non |
| Administrateur (`admin`) | **non** | **non** | **non** | oui | oui |
| Super administrateur (`super_admin`) | **non** | **non** | **non** | oui | oui |

La règle est appliquée **côté serveur**, pas seulement dans l'interface :

| Route | Comportement pour un compte d'administration |
|---|---|
| `GET /battle` | redirection vers `/admin/battles` + message explicatif |
| `GET /battle/<code>` | redirection vers `/admin/battles` |
| `POST /api/battle/create` | **403** — « Votre compte d'administration ne participe pas aux battles » |
| `POST /api/battle/join` | **403** |
| `POST /api/battle/start` | **403** |
| `POST /api/battle/answer` | **403** |
| `POST /api/battle/rename` | **403** |
| `GET /api/battle/state` | **403** |

Aucune ligne `BattleMember` n'est créée pour un compte d'administration : il ne
peut donc pas apparaître dans un classement, un score ou une notification de jeu.

## 2. Parcours d'une battle

1. **L'élève** crée une battle (solo ou groupe) → statut `pending` (en attente).
   En solo, le nom de la battle est celui de l'élève ; en groupe, le nom est
   libre et modifiable.
2. **L'administration** reçoit la notification « Battle à valider » et retrouve
   la demande dans `/admin/battles` (cartes sur téléphone, tableau sur ordinateur).
3. Avant ou après l'acceptation, elle peut **choisir dans la banque, modifier ou
   créer des questions** : `/admin/battles/<id>/questions` (tant que la battle
   n'a pas démarré).
4. Elle **accepte** (statut `lobby`, l'élève peut lancer) ou **refuse**
   (statut `refused`, l'élève est prévenu).
5. Le rappel « Battle à valider » **disparaît automatiquement** dès que la
   demande est traitée.

## 3. Interface

- **Aucune entrée « Battle » n'est affichée** aux comptes d'administration :
  ni dans le menu latéral, ni dans la barre d'onglets Android. Leur accès aux
  battles passe uniquement par **« Battles à valider »** (section de gestion).
- La carte « Battle » du tableau de bord élève est masquée pour le personnel.
- Si un compte d'administration ouvre `/battle` à la main, il est redirigé vers
  la validation : l'entrée disparaît, la page reste inaccessible.
- `/admin/battles` explique la règle en tête de page :
  *« Votre rôle : valider, jamais jouer. »*
- Sur Android (≤ 720 px), chaque demande est une **carte** : nom, mode (Solo /
  Groupe), demandeur, participants, code, date, nombre de questions, boutons
  **Accepter / Refuser** et lien **« Modifier ou ajouter des questions »** —
  tout est visible sans faire défiler un tableau horizontal.
- Sur ordinateur, le tableau complet reste affiché.

## 4. Tests exécutés

| Commande | Résultat |
|---|---|
| `pytest -q` | **153 réussis** (11 nouveaux dans `tests/test_battles_roles.py`) |
| `tools/verify.py` (local) | **280 contrôles conformes**, 0 échec |
| `tools/verify.py` (PythonAnywhere) | **282 contrôles conformes**, 0 échec |
| `tools/test_sessions.py` (PythonAnywhere) | **31/31** |
| Scénario navigateur Android | élève crée une battle → super admin redirigé, API 403 → acceptation → lancement possible par l'élève |

Nouveaux tests :

1. le super administrateur ne crée pas de battle (403, aucune ligne en base) ;
2. l'administrateur non plus ;
3. le super administrateur ne rejoint pas une battle de groupe ;
4. il ne répond pas, ne démarre pas, ne renomme pas, ne lit pas l'état (403) ;
5. les pages `/battle` et `/battle/<code>` le redirigent vers la validation ;
6. la battle d'un élève attend bien une validation (`pending`, nom = élève en solo) ;
7. le super administrateur **ajoute une question** puis **accepte** : la battle
   passe en `lobby` et l'élève peut la lancer ;
8. l'administrateur simple peut aussi accepter ;
9. aucun lien « Battle » dans les pages du personnel (chef et administrateur) ;
10. le menu « Battle » reste présent pour un élève.

Contrôles ajoutés à `tools/verify.py` : « super administrateur redirigé de
/battle vers la validation » et « super administrateur ne peut pas créer de
battle ».

## 5. Vérification en base

Après le scénario réel : `select … from battle_members bm join users u … where
u.role in ('admin','super_admin')` → **aucune ligne**. La table ne contient que
les élèves.

## 6. Compatibilité

- Aucune fonctionnalité élève retirée : création solo et groupe, code de
  participation, renommage du groupe, questions, scores et classement inchangés.
- Aucune table ni colonne ajoutée : le changement est une règle de permission.
- Les anciennes battles déjà ouvertes restent consultables par l'administration ;
  les comptes d'administration ne peuvent simplement plus y jouer.
