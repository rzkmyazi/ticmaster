# Build 1.042.2 — « L'utilisateur crée immédiatement son propre code d'accès »

**Livré et vérifié en production le 19 novembre 2026.**
PythonAnywhere et Render servent le build **1.042.2**.

> Ta phrase, telle quelle : « L'utilisateur crée immédiatement son propre code
> d'accès quand il crée son compte, pas besoin de fournir un autre. »

---

## 1. Ce qui change pour la personne qui s'inscrit

| Avant (1.042.1) | Maintenant (1.042.2) |
|---|---|
| Le dossier était déposé, puis l'administration créait un compte et **transmettait un mot de passe temporaire** (`TM-…`) | La personne **choisit son mot de passe pendant qu'elle remplit le dossier** |
| À la première connexion, il fallait **changer** ce mot de passe | Aucun changement : elle entre avec **ce qu'elle connaît déjà** |
| L'administration devait recopier et transmettre un code à la main | **Rien à transmettre.** L'administration ne voit jamais le mot de passe |

Un nouveau bloc, **« Ton accès au compte »** (clé 🔑), apparaît dans le
formulaire juste avant « Ton dossier aujourd'hui ». Il demande :

- **Choisis ton mot de passe** — 10 caractères minimum, une majuscule, une
  minuscule, un chiffre et un caractère spécial (les règles de toute la
  plateforme, déjà celles des comptes existants) ;
- **Répète ton mot de passe** — pour éviter la faute de frappe.

Trois aides discrètes : un **œil** pour afficher ce qu'on tape, une **jauge en
trois segments** (rouge / orange / vert) et une phrase qui dit quoi ajouter en
cas de refus — jamais un exemple contenant un vrai mot de passe.

## 2. Ce qui ne change pas

- **Aucun compte n'est créé sans ton accord** : le dossier reste un dossier,
  tu l'approuves ou tu le refuses. C'est toi qui ouvres le compte.
- Rien n'est supprimé du logiciel : les 22 informations du dossier, le suivi par
  téléphone, les messages d'état, le refus motivé, le journal d'audit.
- Les **dossiers déposés avant ce build** (sans mot de passe choisi) gardent
  l'ancien fonctionnement : mot de passe provisoire affiché une seule fois, à
  changer à la première connexion. **Aucun dossier en cours n'est cassé.**

## 3. Sécurité — les points vérifiés

1. Le mot de passe est **haché dès le dépôt** : il n'existe en clair nulle part
   après l'envoi du formulaire, ni en base, ni dans une session, ni dans une page.
2. Il n'est **jamais réaffiché**, même quand le formulaire revient avec une
   erreur (le champ est vidé, exprès).
3. **L'administration ne le voit pas** : la section « Ton accès » est masquée de
   la fiche du dossier, et l'empreinte stockée n'y apparaît pas non plus.
4. À l'acceptation, l'empreinte est **recopiée telle quelle** sur le compte et
   `must_change_password` reste à **faux** : plus de détour par un écran de
   changement de mot de passe.
5. La connexion accepte **l'e-mail** ou **l'identifiant retenu** (dérivé de
   l'e-mail, ex. `nirina.randria`) — c'est rappelé sur la page de confirmation
   et dans le suivi, pour que la personne sache quoi taper.

## 4. Les écrans, mot pour mot

- **Confirmation du dépôt** : « Ton identifiant de connexion — note-le avec ton
  mot de passe » + `nirina.randria`, puis « Ou simplement ton e-mail :
  … Les deux fonctionnent. » Et à l'étape 2 : « Le mot de passe que tu viens de
  choisir est le tien : personne d'autre ne le connaît, et rien ne te sera
  transmis à recopier. »
- **Suivi, dossier accepté** : « Connectez-vous avec … et le mot de passe que
  vous avez choisi à l'inscription. Rien ne vous a été transmis : c'est vous qui
  l'avez défini, et vous seul le connaissez. »
- **Fiche d'administration, avant acceptation** : « Rien à transmettre : la
  personne a choisi son mot de passe en s'inscrivant. Elle se connectera avec
  son e-mail … ou l'identifiant … et ce mot de passe. »
- **Après acceptation** : « Dossier AA-… approuvé : le compte « … » existe.
  **Rien à transmettre** : la personne entre avec l'e-mail … et le mot de passe
  qu'elle a choisi en s'inscrivant. »

## 5. Fichiers touchés

| Fichier | Ce qui change |
|---|---|
| `app/models.py` | `DemandeInscription.mot_de_passe_hash`, `.identifiant_souhaite` |
| `app/schema.py` | mise à niveau automatique des deux colonnes (idempotente) |
| `app/inscriptions.py` | 2 champs (`mot_de_passe`, `mot_de_passe_confirmation`), section `acces`, `CHAMPS_SECRETS`, hachage au dépôt, `approuver()` sans temporaire, `sections(masquer_secrets=True)`, message de suivi réécrit |
| `app/blueprints/admin.py` | secrets masqués sur la fiche, message d'acceptation en deux cas |
| `app/templates/public/inscription_allemagne.html` | champs mot de passe, œil, jauge |
| `app/templates/public/_styles_inscription.html` | `.ins-mdp`, `.ins-force` |
| `app/templates/public/inscription_confirmee.html` | identifiant à retenir, « rien ne te sera transmis » |
| `app/templates/public/inscription_suivi.html` | le mot de passe choisi, pas de temporaire |
| `app/templates/admin/inscription_detail.html` | deux cas, provisoire pour les dossiers anciens seulement |

## 6. Contrôles

- **Suite complète : 1 668 passed** (12 min 47), dont **20 tests nouveaux**
  (`tests/test_v10422_motdepasse.py`) et les suites 1.042.0 / 1.042.1 adaptées
  au champ obligatoire.
- **Rendu** : 390 px et 1280 px, **0 débordement** horizontal ; l'œil bascule
  bien `password → text`, la jauge passe à `is-3` sur un mot de passe solide.
- **Parcours complet en production** (PA et Render) : dépôt → dossier créé →
  acceptation par l'administration → **connexion réelle avec le mot de passe
  choisi → espace « Aller en Allemagne »** (PA : `nirina.randria@exemple.mg` +
  `Nirina2026!`, arrivée sur `/bienvenue` puis `/allemagne/`).
- Connexion **avant** acceptation : refusée, la personne reste sur la page de
  connexion — c'est le comportement voulu.
- Six pages publiques × 2 sites : aucun statut d'erreur, **0 erreur JS**,
  numéro inconnu → message neutre.

## 7. Deux points à trancher (rien n'a été décidé à ta place)

1. **Un dossier approuvé ne peut plus être effacé** (le bouton « Effacer
   définitivement » disparaît dès qu'un compte existe — garde-fou de la
   1.042.0). Conséquence : un dossier de contrôle accepté reste dans « Total
   déposé » même après suppression du compte. Veux-tu que l'effacement reste
   possible **après suppression du compte**, ou que ces dossiers sortent du
   compteur ?
2. **Le compte super administrateur sur Render ne se connecte plus** avec les
   identifiants configurés (`le compte PythonAnywhere`, variables Render identiques) ; le compte
   `eleve` du même site fonctionne, et le même identifiant fonctionne sur
   PythonAnywhere. Une **demande de réinitialisation a été déposée depuis la page
   « Mot de passe oublié »** ; elle attend ta validation depuis un compte
   administrateur sur Render. Je n'ai changé aucun mot de passe de ma propre
   initiative.

## 8. Archive

`app/static/releases/ticmaster-v36b70.tar.gz` — **14 730 892 octets,
524 entrées, aucun secret**. C'est cette archive que Render télécharge à chaque
déploiement.
