# Onglet Message — audit et modernisation (build 1.033.0)

Établi le 15/11/2026, **avant** toute modification du code, sur l'atelier local
isolé (`tools/atelier_messagerie.py`, base `tools/_atelier/atelier.db`).
Aucune requête d'écriture n'a visé la production.

---

## 1. Ce que contient déjà l'onglet (inventaire réel)

| Élément | État constaté |
|---|---|
| Bandeau de titre, recherche de salon, bouton « écrire à » | présent |
| Salon général, messages de classe, messages privés | présents |
| Présence en ligne / hors ligne / professeurs | présente |
| Fil de bulles, photo et rôle de l'auteur, heure | présent |
| Accusés de lecture et de remise | présents |
| Réactions emoji (5) | présentes |
| Transfert d'un message | présent |
| Autocollants, GIF, cadeaux, pièces jointes | présents |
| Emojis rapides, brouillon, compteur, messages plus anciens | présents (1.032.0) |
| Composeur fixe sur téléphone | présent (1.032.0) |

## 2. Ce qui manque pour une messagerie moderne

| Manque constaté | Conséquence pour l'utilisateur |
|---|---|
| **Aucun séparateur de date** | 120 bulles d'affilée : impossible de savoir où finit la conversation d'hier. Mesuré : **0 séparateur** pour 120 messages répartis sur 4 jours. |
| **Aucun regroupement** | Un même auteur répète sa photo et son nom à chaque bulle, même pour trois messages envoyés à la suite. |
| **Aucune réponse citée** | On ne peut pas répondre à un message précis dans un fil actif ; il faut décrire de quoi on parle. |
| **Recherche limitée aux salons** | La barre existante ne filtre que la liste des salons. **Rien** ne cherche dans la conversation affichée. |
| **Aucune visionneuse d'image** | Une image reçue s'ouvre dans un nouvel onglet, hors du contexte de la conversation. |
| **Actions peu visibles** | Seul le transfert existe. Ni copier, ni réponse rapide. |

## 3. Défaut d'affichage constaté (capture bureau)

Le premier message visible est **coupé net** par le bord haut du fil, sans repère
visuel : on ne sait pas si un message est tronqué ou s'il manque quelque chose.
Correctif prévu : dégradé de fondu en haut et en bas du fil, purement visuel.

## 4. Plan de correction et d'ajout, par priorité

| # | Priorité | Élément | Nature |
|---|---|---|---|
| 1 | Haute | **Séparateurs de date** (Aujourd'hui / Hier / date longue) | ajout |
| 2 | Haute | **Regroupement** des messages consécutifs d'un même auteur (photo et nom une seule fois) | ajout |
| 3 | Haute | **Réponse citée** : répondre à un message précis, citation cliquable qui ramène à l'original | ajout + colonne `reply_to_id` (nullable, ajout idempotent) |
| 4 | Haute | **Recherche dans la conversation** : surlignage, compteur « n / N », précédent-sulvant | ajout |
| 5 | Moyenne | **Visionneuse d'image** : agrandir dans la page, fermer par Échap | ajout |
| 6 | Moyenne | **Barre d'actions par message** : réagir, répondre, copier (en plus du transfert) | ajout |
| 7 | Basse | Fondu haut/bas du fil, horodatage complet au survol | finition |

## 5. Garanties

- **Aucune fonctionnalité supprimée** : autocollants, GIF, cadeaux, pièces jointes,
  réactions, transfert, accusés, supervision admin restent intacts.
- **Migration compatible** : une seule colonne ajoutée, `messages.reply_to_id`,
  nullable, par le mécanisme `ensure_schema` déjà en place (idempotent, sans perte).
- **Peau crème/mandarine conservée** : aucune nouvelle couleur, uniquement les
  jetons `--mx-*` existants.
- **Aucune donnée fictive** en production : les essais se font sur la base de l'atelier.

---

## 6. Ce qui a été livré

| Élément | Comportement |
|---|---|
| **Séparateurs de date** | « Aujourd'hui », « Hier », puis « jeudi 12 novembre ». Calculés dans le navigateur à partir de l'heure réelle des messages. |
| **Regroupement** | Messages consécutifs d'une même personne, même jour, à moins de 5 minutes : photo et nom affichés une seule fois, bulles resserrées. Un message portant une citation reste toujours autonome. |
| **Réponse citée** | Bouton « répondre » sur chaque message → bandeau de rappel au-dessus de la saisie → la bulle envoyée porte la citation (auteur + début du texte). Un clic sur la citation ramène au message d'origine et le met en évidence. |
| **Recherche dans la conversation** | Loupe dans l'en-tête de la conversation : surlignage de tous les résultats, compteur « 3 / 11 », précédent/suivant au clavier (Entrée, Maj+Entrée) ou par flèches. Sur téléphone, le champ s'ouvre juste au-dessus de la saisie. |
| **Visionneuse d'image** | Une image reçue s'agrandit dans la page (fond sombre, légende). Fermeture par la croix, le fond ou Échap. |
| **Actions par message** | Répondre, copier le texte (retour visuel), transférer. Visibles au survol et au clavier ; toujours visibles sur écran tactile. |
| **Finition** | Léger fondu en haut et en bas du fil : on ne voit plus un message coupé net sans comprendre pourquoi. |

**Migration** : une seule colonne ajoutée, `messages.reply_to_id` (nullable), par le
mécanisme `ensure_schema` déjà en place. Vérifié : la colonne apparaît, les données
existantes sont intactes, un second passage ne fait rien.

**Garde-fou de sécurité** : une citation ne peut désigner qu'un message **du même salon**.
Sans ce contrôle, on aurait pu citer un message privé pour en faire apparaître l'auteur et
le début du texte. Testé : refus 400 explicite.

## 7. Vérifications

| Contrôle | Résultat |
|---|---|
| Séparateurs de date à l'ouverture | 4 (12, 13 novembre, Hier, Aujourd'hui) |
| Regroupement après 3 envois consécutifs | 2 messages regroupés, nom et photo une seule fois |
| Recherche « masque » | 11 résultats surlignés, compteur 11/11, navigation avant/arrière |
| Réponse citée envoyée | citation rendue avec l'auteur et le début du texte, bandeau refermé |
| Clic sur une citation | message d'origine ramené au centre et mis en évidence |
| Copie | presse-papier = texte du message |
| Visionneuse | image agrandie, légende, fermeture par Échap |
| Fil immobile au rafraîchissement | position identique avant/après deux cycles |
| Téléphone 390 et 320 px | composeur visible, dernier message lisible, 0 débordement, 0 erreur JavaScript |
| Accessibilité (axe, WCAG 2.1 AA) | **0 violation** sur bureau et sur téléphone |
| Tests automatisés | **951 verts** (12 nouveaux pour cet onglet) |

## 8. Note sur l'état du dossier de travail

Au début de cette phase, le dossier `ticmaster/` du poste de travail contenait une
**version ancienne** du site (blueprints manquants, aucune trace de la 1.032.0) : il a été
**restauré à l'identique depuis l'archive de production `v36b42`**, seule source de vérité,
puis les modifications de cette phase ont été appliquées dessus. Aucun fichier n'a été
supprimé. L'ancien dossier est conservé sous `/tmp/ticmaster_ancien`.

Un **atelier local isolé** a été mis en place (`tools/atelier_messagerie.py`) : il crée sa
propre base SQLite et ne peut pas atteindre la base de production, contrairement à un
serveur lancé directement depuis `ticmaster/` (`.env.local` force la base Neon).

## 9. Mise en ligne

| Site | Build | Vérifié au navigateur |
|---|---|---|
| `https://aupairworldmada.pythonanywhere.com/` | **1.033.0** | 6 séparateurs de date, 240 actions, recherche, réponse citée envoyée pour de vrai, visionneuse présents ; mobile : composeur visible, dernier message lisible, 0 débordement ; 0 erreur JavaScript |
| `https://ticmaster.onrender.com` | **1.033.0** | mêmes éléments présents, migration de la colonne appliquée à la base PostgreSQL, mobile conforme ; 0 erreur JavaScript |

Archive publiée : **`v36b43`**. La commande de construction de Render a été repointée de
`v36b42` vers `v36b43`, puis le service redéployé avec cache vidé.

**Message de contrôle** envoyé sur PA pour vérifier la réponse citée en conditions réelles :
une ligne, **masquée** juste après (masquage administratif, la ligne est conservée).
Aucune autre écriture n'a été faite en production.

## 10. Fichiers touchés

`app/models.py`, `app/schema.py`, `app/blueprints/social.py`,
`app/static/js/chat.js`, `app/static/css/app.css`,
`app/templates/user/messages.html`, `app/version.py`,
`tests/test_v1033_messagerie.py`, `docs/MESSAGERIE-1.033.md`,
`README.md`, `tools/construire_release.sh`, `tools/atelier_messagerie.py`.

Aucun fichier, aucune table, aucun compte, aucune fonctionnalité supprimé.
