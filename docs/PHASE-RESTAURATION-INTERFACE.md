# Build 1.019.0 — restaurer sa base depuis l'interface (migration sans shell)

**Décision du propriétaire** : solution **A (base gratuite sans expiration, Neon)**
et **page de restauration avec tous les garde-fous**.

**Pourquoi cette page** : le plan gratuit de Render n'offre **ni shell, ni SSH, ni
tâche planifiée**. La sauvegarde complète existait déjà, mais rien ne permettait
de la réinjecter sur l'hébergeur. Sans cette page, la migration serait impossible
sans intervention manuelle hors de portée du propriétaire du site.

---

## 1. Ce que fait la page

`/admin/sauvegardes/restaurer` — remplace le contenu de la base par un fichier
`.json.gz` produit par « Sauvegardes → Sauvegarde complète ».

Accessible aussi depuis la page **Sauvegardes** par un bouton dédié.

**Ce que l'opérateur fait** : choisir le fichier, ressaisir son mot de passe,
recopier `REMPLACER LA BASE`.

**Ce que le système fait ensuite, dans cet ordre** :

1. contrôle du fichier **avant toute écriture** (`backup.controler`) ;
2. export de l'état actuel → `instance/sauvegardes/avant-restauration-<date>.json.gz` ;
3. restauration de la sauvegarde reçue ;
4. **recalage des séquences PostgreSQL** (`recaler_sequences`, build 1.018.0) ;
5. contrôle du nombre de lignes après restauration ;
6. suppression du fichier téléversé (il a servi) ;
7. inscription au journal d'audit (`backup.restored`) ;
8. fermeture de **toutes** les sessions ;
9. page de résultat autonome (sans barre latérale, puisque la session est fermée)
   avec le détail par table et le nom de la copie de secours.

## 2. Garde-fous (tous mesurés par des tests)

| Garde-fou | Vérification |
|---|---|
| Réservé au `super_admin` | anonyme → 302 connexion ; professeur (admin) → **403** ; élève → **403** |
| Jeton CSRF | analyseur global du projet ; envoi sans jeton → 400 |
| Mot de passe ressaisi | mauvais mot de passe → « Mot de passe incorrect », **base intacte** |
| Phrase de confirmation | `remplacer la base svp` → refusé ; la casse est ignorée, pas les mots |
| Archive gzip valide | fichier texte → « n'est pas une archive gzip valide » |
| Enveloppe JSON | `{"bonjour":1}` → « n'est pas une sauvegarde TIC MASTER » |
| Table inconnue | sauvegarde d'une version plus récente → refus nommant les tables |
| Au moins un compte | sauvegarde sans `users` → refus (« vous enfermerait dehors ») |
| Copie de secours | créée **avant** remplacement, téléchargeable depuis la page |
| Retour arrière | si la restauration échoue, la copie est automatiquement réappliquée |
| Audit | entrée `backup.restored` avec fichier, lignes, copie et séquences recalées |
| Sessions | `tic_auth` effacé, toutes les `AuthSession` supprimées |
| Traversée de dossier | `/admin/sauvegardes/restaurer/..%2Fconfig.py` → **404** |
| Taille | 64 Mo maximum côté page, 256 Mo côté contrôle |

## 3. Preuves — mesurées, pas supposées

### Tests automatisés
`tests/test_v43_restauration_page.py` — **19 cas**, tous verts.
Suite complète : voir le rapport de fin de build.

### Répétition réelle sur PostgreSQL, avec la vraie sauvegarde de production

Base PostgreSQL locale vierge → sauvegarde de production Render (20 431 lignes)
restaurée par la commande comme état de départ, puis :

| Étape | Résultat mesuré |
|---|---|
| Formulaire affiché au fondateur | HTTP 200, **20 431** lignes annoncées, 6 comptes |
| Mauvais mot de passe | refusé, base inchangée (20 431 lignes) |
| Phrase inexacte | refusée, base inchangée |
| **Destruction volontaire** | comptes 6 → **4**, cours 24 → **3**, publications 55 → **0**, créneaux 7 → **0** |
| **Restauration via la page** | HTTP 200 en **2,2 s** — 20 429 lignes, 41 tables, **40 séquences recalées** |
| Données revenues | comptes **6**, cours **24**, publications **55**, créneaux **7** |
| Copie de secours | `avant-restauration-20261110-161325.json.gz`, 9,46 Mo, 20 079 lignes, **téléchargeable** |
| Audit | `backup.restored` avec le nom du fichier |
| Séquence `audit_logs` | 18 175 ≥ max(id) 18 175 → aucune collision après restauration |
| Session | le client courant est renvoyé vers `/auth/connexion` ; toute nouvelle connexion fonctionne |
| Fichier téléversé | supprimé après usage, absent de la liste |
| Affichage | formulaire lisible à 1440 px et 390 px, **0 px** de débordement, aucune erreur JS |

## 4. Ce que cette page ne fait pas

- Elle **ne remplace pas** un onglet de gestion de base : elle ne crée ni ne
  supprime de table, elle réécrit le contenu des tables existantes.
- Elle n'est **pas** un outil de développement : chaque usage est journalisé et
  ferme toutes les sessions, y compris celle de l'opérateur.
- Elle ne contourne pas les rôles : seul le rôle `SUPER ADMIN` y accède, comme
  pour les autres pages du même module (`/admin/sauvegardes`).

## 5. Procédure de migration, désormais complète

1. **Sauvegarde fraîche** : `/admin/sauvegardes/complete.json.gz` (les deux sites).
2. Créer la base gratuite chez Neon (compte à créer par le propriétaire — 5 min,
   sans carte bancaire).
3. Sur Render : `DATABASE_URL` ← chaîne Neon, puis redéploiement ; l'application
   crée son schéma toute seule sur une base vide.
4. **Page de restauration** : `/admin/sauvegardes/restaurer`, dépôt du fichier,
   mot de passe, phrase, validation.
5. **Contrôle** : page de résultat (lignes, tables, séquences), puis `/sante`,
   connexions des trois rôles, emploi du temps, `verify.py`.
6. **Retour arrière** : remettre l'ancienne `DATABASE_URL` (la base Render reste
   intacte jusqu'à sa date de suppression), ou restaurer la copie de secours.

## 6. Note sur la doc d'origine

`app/backup.py` indiquait : « la restauration est **uniquement** une commande de
ligne de commande, jamais une route HTTP ». Cette règle protégeait la base
contre une requête distante hostile. Elle est **remplacée** par un accès
authentifié, mot de passe ressaisi, confirmation explicite, contrôle du fichier,
copie de secours et audit — et cela reste la seule voie praticable sur un
hébergeur sans shell. Le commentaire du module est mis à jour en conséquence.
