# Build 1.042.3 — pseudo, prénom et nom séparés

**Livré le 19 novembre 2026.** PythonAnywhere et Render servent le build **1.042.3**.

> Votre demande, telle quelle : « Dans l'inscription ajouter pseudo et séparer le
> nom et prénom. Le pseudo sera son login quand l'étudiant se connecte. »

---

## 1. Le formulaire

La section **« Toi »** commence maintenant par trois champs distincts :

| Champ | Obligatoire | Ce que ça change |
|---|---|---|
| **Prénom** | oui | Un champ à part, fini le « nom et prénom » collés |
| **Nom de famille** | oui | Le nom seul, sans prénom |
| **Pseudo (ton identifiant de connexion)** | oui | 3 à 32 caractères — c'est **le login** |

Le champ pseudo affiche, à mesure que la personne tape, **« Ton identifiant
sera : nirina.r »** : le serveur et l'écran appliquent les mêmes règles
(minuscules, sans espaces, sans accents), donc aucune surprise à la connexion.
Si la forme ne va pas, l'aide l'explique en rouge dans le même endroit.

Le formulaire passe de 24 à **26 champs** et de 22 à **24 informations de dossier**.

## 2. Le pseudo devient le login

À l'acceptation du dossier, le compte est créé avec :

- `username` = **le pseudo choisi** (avant : un identifiant déduit de l'e-mail) ;
- `pseudo` = le même pseudo ;
- `first_name` = le prénom, `last_name` = le nom (la convention des autres
  élèves de la plateforme), `full_name` = « Prénom Nom ».

**La connexion**, conformément à votre choix (« pseudo ou e-mail, à son choix ») :

- avec le **pseudo**, en minuscules ou en majuscules : `nirina.r` et `NIRINA.R`
  ouvrent le même compte ;
- avec l'**e-mail**, quelle que soit la casse.

Les deux sont annoncés à la personne, mot pour mot : sur la page de confirmation
d'abord (« Ton pseudo — c'est ton identifiant de connexion » puis « Ou simplement
ton e-mail … Les deux fonctionnent »), dans le suivi ensuite.

## 3. Pseudo déjà pris : refus immédiat

Décision appliquée telle quelle. Trois refus, chacun avec son message :

| Cas | Message |
|---|---|
| Pseudo d'un compte existant | « Ce pseudo est déjà pris. Essaie un autre, par exemple avec un chiffre. » |
| Pseudo réservé (`admin`, `root`, `prof`, `support`…) | « Ce pseudo est réservé par la plateforme : choisis-en un autre. » |
| Forme invalide | « Le pseudo accepte les lettres, les chiffres, le point, le tiret et le souligné… » |

Un dossier **refusé** par la suite rend son pseudo : seul un compte déjà ouvert
réserve vraiment un identifiant. Deux personnes qui déposent le même jour avec
le même pseudo ne se bloquent pas l'une l'autre — c'est à l'approbation que le
compte est unique, et le message le dit alors clairement (« Le pseudo « … » est
déjà celui du compte « … ». Choisis un autre pseudo pour ce dossier. »). Personne
n'est jamais renommé dans son dos.

## 4. Vos dossiers déjà déposés

Décision appliquée : **champs vides, l'administration complète**.

- les dossiers antérieurs n'ont ni prénom, ni nom, ni pseudo séparés ;
- ils s'affichent normalement (le nom d'affichage retombe sur l'ancien nom
  complet) et portent un badge **« identité à compléter »** dans la liste et sur
  la fiche ;
- la fiche du dossier propose un bloc **« Identité et identifiant de connexion »**
  (prénom, nom, pseudo) que l'administration remplit avant d'approuver ;
- approuver un dossier encore vide reste possible : il garde alors l'identifiant
  déduit de l'e-mail **et** le mot de passe provisoire, exactement comme avant.
  **Aucun dossier en cours n'est bloqué.**

## 5. Ce qui ne change pas

- Rien n'est supprimé : les 22 informations d'origine, le suivi par téléphone, le
  refus motivé, le journal d'audit, le mot de passe choisi à l'inscription.
- La table `users` n'est pas modifiée : `pseudo`, `first_name` et `last_name`
  existaient déjà pour les autres élèves, on les remplit simplement.
- Les comptes existants ne sont pas touchés ; leur identifiant reste valable.

## 6. Fichiers touchés

| Fichier | Ce qui change |
|---|---|
| `app/models.py` | `DemandeInscription.prenom`, `.nom`, `.pseudo` + `nom_affichage`, `identite_complete` |
| `app/schema.py` | ajout automatique des trois colonnes (idempotent) |
| `app/inscriptions.py` | 3 champs, `normaliser_pseudo`, `pseudo_probleme`, `MOTS_RESERVES_PSEUDO`, validation, dépôt, `approuver()` avec le pseudo comme `username` |
| `app/blueprints/admin.py` | route `/admin/inscriptions/<id>/identite`, refus explicite si le pseudo désigne un autre compte, message d'acceptation |
| `app/templates/public/inscription_allemagne.html` | rendu du champ pseudo + aperçu en direct |
| `app/templates/public/inscription_confirmee.html`, `inscription_suivi.html` | le pseudo mis en avant, l'e-mail toujours annoncé |
| `app/templates/admin/inscription_detail.html`, `inscriptions.html` | bloc d'identité éditable, badge « à compléter », pseudo affiché |

## 7. Contrôles

- **Suite complète : 1 698 tests**, dont **29 nouveaux** (`tests/test_v10423_pseudo.py`).
- Parcours réel simulé de bout en bout : dépôt → dossier (`Nirina / Randria`,
  pseudo `nirina.r`) → approbation → **connexion par `nirina.r`, par
  `NIRINA.R` et par l'e-mail → espace « Aller en Allemagne » 200**.
- Dossier ancien sans identité : « à compléter » bien affiché, pseudo vide
  refusé, pseudo valable enregistré, puis compte ouvert avec ce pseudo.
- Rendu : 390 px et 1280 px, **0 débordement**, l'aperçu du pseudo réagit comme
  le serveur.
- **Vérification en production (PA et Render)** : dépôt réel → dossier
  AA-2026-0005 (Soa Rakoto, pseudo `soa.rakoto`) → acceptation par
  l'administration → **connexion réussie avec `soa.rakoto`, `SOA.RAKOTO` et
  l'e-mail**, puis espace « Aller en Allemagne » ouvert. Les trois comptes de
  contrôle ont été supprimés ensuite : **aucun accès de contrôle ne subsiste**.

### Trois défauts trouvés et corrigés pendant la séance

1. le libellé « Prénom(s) » violait la règle des accords du fondateur (aucun
   « (s) » mécanique) → « Prénom » ;
2. un nom de compte technique traînait dans le rapport de la 1.042.2 → retiré ;
3. **erreur 500 en production** : approuver un second dossier portant une
   adresse e-mail déjà utilisée par un compte renvoyait une erreur de base
   (`UNIQUE users.email`). Désormais **refusé avec un message clair** — « L'adresse
   … est déjà celle du compte … Ce dossier est probablement un doublon » — et un
   test le verrouille. C'est un cas réel : deux personnes peuvent déposer avec la
   même adresse.

## 8. Archive

`app/static/releases/ticmaster-v36b71.tar.gz` — **14 742 631 octets,
526 entrées, aucun secret**.
