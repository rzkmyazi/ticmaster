# Messagerie — build 1.037.0

**TIC MASTER · V3.6 build 1.037.0 · Aupairworld MADA**

Demande du fondateur (16/11/2026) — refonte et optimisation de l'onglet
Messages, captures à l'appui :

> « Message de classe — Toute la classe » · « 1 destinataire » …
> « Vérifie impérativement la logique de récupération des élèves et des
>   destinataires… Permettre de sélectionner toute la classe ou certains
>   élèves… Éviter les messages envoyés à des destinataires incorrects…
>   Ne jamais remplacer artificiellement les données réelles par des valeurs
>   fictives. »

---

## 1. Ce que montraient les captures, et ce qui était vraiment en cause

| Symptôme | Vérification | Conclusion |
|---|---|---|
| « 1 destinataire » alors qu'on attend une classe entière | comptage recalculé en atelier (4 élèves) **et** en production (1 élève) | le chiffre était **exact** : la base ne contient qu'un élève actif. Rien n'était faux — mais rien ne disait **qui** |
| Impossible de choisir les destinataires | aucune interface de sélection, aucun champ côté API | **vrai manque**, corrigé dans ce build |
| Bande de fond à droite, rendu qui débordait | document à 364 / 384 px pour un écran de 360 | corrigé en 1.036.1 (largeurs minimales des en-têtes et de la liste) |
| « Message de classe — Toute la classe » coupé | titre long + 3 boutons sur 360 px | corrigé ici : la nature du salon passe dans le sous-titre |

## 2. Ce qui a été ajouté

### 2.1 Les destinataires réels, visibles et sélectionnables

- Nouvelle route **`GET /api/messages/destinataires?room=…`** : renvoie la liste
  réelle des élèves actifs de la classe (nom, rôle, niveau · groupe, présence),
  ou l'interlocuteur d'une conversation privée. **Aucune donnée inventée.**
- Bouton **ℹ️ « Détails de la conversation »** dans l'en-tête : ouvre un panneau
  qui affiche cette liste, avec une case par élève.
- Cases à cocher → le composeur affiche en permanence **à combien d'élèves** le
  message part (« 4 élèves » / « 2 élèves »).
- Bouton **« Toute la classe »** pour revenir à l'envoi collectif.
- **Confirmation avant l'envoi collectif** :
  « Envoyer ce message à 2 élèves (Alice Andria, Bob Razafy) ? »
- Après l'envoi : message de confirmation, sélection vidée, panneau refermé.

### 2.2 Confidentialité du ciblage (côté serveur, jamais côté navigateur)

- Nouvelle colonne **`messages.audience`** (`VARCHAR(400)`, valeur par défaut
  `""` = toute la classe). Ajoutée automatiquement au démarrage par
  `app/schema.py` : **aucune migration manuelle, aucun message existant perdu**.
- Un message ciblé n'apparaît **que** pour les élèves visés. Vérifié en atelier :
  Alice et Bob voient le message, Carol et Dave non.
- Chaque identifiant envoyé par le navigateur est **revalidé** contre les
  inscrits réels de la classe : un élève d'une autre classe, un compte
  désactivé ou un identifiant inventé est ignoré (ou refuse l'envoi).
- Les non-lus et le « dernier message » d'une classe respectent le ciblage.
- Un élève **ne peut pas** obtenir l'annuaire de sa classe (403) ni écrire à la
  classe (403) : les règles existantes sont inchangées.

### 2.3 Menu ⋮ de la conversation

- **Voir les participants** (ouvre le panneau ℹ️).
- **Désactiver / réactiver les notifications** — effet réel : la sourdine est
  enregistrée et **empêche l'envoi des notifications** pour cette conversation
  (le message reste lisible).
- **Épingler / désépingler** — la conversation remonte en tête de la liste avec
  un 📌.
- **Archiver / désarchiver** — la conversation se replie dans un groupe
  « Archivées (n) » en bas de la liste.
- Ces trois réglages sont **personnels** (table `conversation_prefs`, une ligne
  par personne et par conversation) : ils ne modifient ni les messages, ni les
  droits, ni ce que voient les autres. Rien n'est supprimé.

### 2.4 Liste des conversations

- Filtre **« Non lues »** ajouté aux filtres existants (Toutes / Groupes /
  Privés), avec un état vide explicite.
- Conversations épinglées en tête, archivées repliées.

## 3. Fichiers modifiés

| Fichier | Nature |
|---|---|
| `app/models.py` | colonne `Message.audience` ; nouveau modèle `ConversationPref` |
| `app/schema.py` | ajout automatique de `messages.audience` (bases existantes) |
| `app/blueprints/social.py` | helpers `_audience_ids`, `_message_visible`, `_condition_visibilite`, `_class_recipients_cibles`, `_muted` ; envoi ciblé ; filtrage des messages de classe ; notification respectant la sourdine ; routes `/api/messages/destinataires` et `/api/messages/prefs` ; titre de classe raccourci |
| `app/templates/user/messages.html` | boutons ℹ️ et ⋮, panneau des destinataires, puce « N élèves » dans le composeur, filtre Non lues, `data-room` sur chaque ligne |
| `app/static/js/messages_premium.js` | **nouveau** : panneau, sélection, confirmation, préférences, rangement de la liste |
| `app/static/js/chat.js` | transmission des destinataires à l'envoi + crochet de fin d'envoi |
| `app/static/css/app.css` | styles du panneau, du menu, de la puce, du rangement ; en-tête compacté |
| `app/version.py` | build 1.037.0 |
| `tests/test_v1037_messages_ciblage.py` | **21 nouveaux tests** |

Aucune table, aucun compte, aucun fichier supprimé. Les conversations
existantes sont intactes.

## 4. Tests et vérifications

```text
pytest tests                                  → 1028 passed, 0 échec
tests/test_v1037_messages_ciblage.py          → 21 passed
```

Couvert par les tests : liste réelle des destinataires, refus de l'annuaire à un
élève, envoi ciblé, visibilité par élève, message non ciblé visible par tous,
élève d'une autre classe écarté, identifiant inventé refusé, élève interdit
d'écrire à la classe, épinglage réversible, préférences non partagées entre
comptes, conversation inaccessible non épinglable, présence de l'interface,
sourdine qui bloque la notification sans bloquer le message.

### Mesures d'affichage (atelier, puis production)

| Écran | Débordement | Composeur | En-tête |
|---|---|---|---|
| 320 × 568 | 0 | visible | titre et sous-titre entiers |
| 360 × 800 (Android du fondateur) | 0 | visible, jamais sous les onglets | idem |
| 390 × 844 (iPhone) | 0 | visible | idem |
| 768 × 1024 (tablette) | 0 | visible | idem |
| 1440 × 900 (bureau) | 0 | visible | deux colonnes intactes |

Production **PA et Render** (`admin.demo`, 360 × 800) : `/sante` = **1.037.0**,
débordement **0** sur la liste, la conversation de classe et le salon général,
panneau alimenté par le serveur (2 élèves sur PA, 1 sur Render — données
réelles), sourdine appliquée, **0 erreur JavaScript**.

## 5. Ce qui n'a pas été fait, et pourquoi

- **Assistant de rédaction (✨) et messages vocaux (🎤)** : TIC MASTER n'a ni
  modèle de langage intégré ni service de transcription. Les simuler serait
  exactement la « fausse IA » que vous avez interdite. Le bouton ✨ existant est
  le sélecteur d'emoji ; il garde ce rôle.
- **« Quitter le groupe »** : les salons de classe sont définis par le niveau et
  le groupe de l'élève, pas par une liste d'inscrits. Il n'y a rien à quitter :
  afficher ce bouton créerait un bouton inerte.
- **Sons de notification** : le navigateur ne peut jouer un son qu'après une
  interaction et la plateforme n'a jamais émis de son. La sourdine, elle, est
  bien effective côté serveur.
- **Réactions, réponses citées, copie, transfert, suppression, chargement
  progressif, recherche dans la conversation, états d'envoi/reçu/lu** :
  **déjà présents** avant ce build et conservés tels quels (aucun doublon créé).

## 6. Points qui demandent encore votre décision

1. **Un seul élève en production** : c'est la raison du « 1 destinataire ».
   Rien ne se corrige côté code ; il faut créer les comptes élèves réels.
2. **Sons et notifications push sur téléphone** : à décider si vous les voulez
   (cela demande un service worker et une autorisation du navigateur).
3. **Message vocal** : possible techniquement (enregistrement dans le
   navigateur + pièce jointe), mais à valider avant d'être ajouté.

## 7. Retour arrière

Restaurer `app/blueprints/social.py`, `app/models.py`, `app/schema.py`,
`app/templates/user/messages.html`, `app/static/css/app.css`,
`app/static/js/chat.js` et supprimer `app/static/js/messages_premium.js`, puis
repositionner `BUILD = "1.036.1"`. Les colonnes ajoutées (`messages.audience`,
table `conversation_prefs`) peuvent rester en place sans effet : elles ne
suppriment ni ne modifient aucune donnée.
