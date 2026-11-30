# Proposition — Points et récompenses
### À valider avant toute ligne de code · 18/11/2026

Vous m'avez demandé une proposition concrète plutôt qu'une idée vague. La voici,
chiffrée, avec ses règles, ses garde-fous et ses coûts.

**Le principe non négociable :** aucun point n'est inventé, aucun n'est donné pour une
action qui n'a pas eu lieu. Chaque point vient d'un fait **déjà enregistré en base**
(leçon terminée, copie remise, Battle gagnée). C'est la même règle que pour
l'assistante : pas de données fictives.

---

## 1. Ce que la plateforme sait déjà mesurer

| Fait déjà enregistré | Table | Utilisable tel quel |
|---|---|---|
| Leçon terminée | `lesson_progress` | ✅ oui |
| Exercice / examen remis et noté | `attempts` (score, max_score, status) | ✅ oui |
| Devoir rendu | `assignment_submissions` | ✅ oui |
| Battle gagnée | `battle_rooms` (score des deux camps) | ✅ oui |
| Message envoyé, actualité publiée | `messages`, `posts` | ⚠️ **non** — voir §5 |
| Connexion du jour | `users.last_seen_at` | ⚠️ **avec prudence** |

Tout le reste devrait être créé de zéro : **inutile**. On part de ce qui existe.

---

## 2. La proposition : trois monnaies, pas une

Un seul compteur de « points » pousse les élèves à farmer la chose la plus facile.
Trois monnaies séparées, qui ne se convertissent pas, disent trois choses différentes.

### 🎯 Les points de travail (XP)
Ils mesurent l'effort fourni, pas la réussite.

| Action | Points | Plafond |
|---|---:|---|
| Terminer une leçon | 10 | une seule fois par leçon |
| Réussir un exercice (≥ 50 %) | 20 | une fois par exercice |
| Réussir un exercice à ≥ 80 % | +10 de bonus | une fois |
| Remettre un devoir **dans les délais** | 40 | une fois par devoir |
| Remettre un devoir en retard | 15 | une fois |
| Participer à une Battle | 5 | **max 20 par jour** |
| Gagner une Battle | 15 | **max 60 par jour** |

**Pourquoi des plafonds :** sans eux, un élève peut gagner 100 % de ses XP en
enchaînant des Battle au lieu d'ouvrir un cours. Les plafonds quotidiens rendent le
travail régulier plus rentable que le rattrapage de dernière minute.

### 📚 La maîtrise (par matière)
Ce n'est pas un compteur : c'est une **moyenne pondérée** des notes réelles par matière,
calculée comme le bulletin le fait déjà.

- 0 à 49 % : **À consolider**
- 50 à 69 % : **Acquis**
- 70 à 84 % : **Solide**
- 85 à 100 % : **Maîtrisé**

Affichée par matière, jamais globale : « 68 % en TIC, 41 % en philosophie » est utile,
« 55 % en tout » ne l'est pas.

### 🔥 La régularité
Le nombre de **jours différents** où l'élève a travaillé, sur les 30 derniers jours
(une leçon, un exercice ou un devoir compte ; ouvrir une page ne compte pas).

- 3 jours : premier palier · 7 jours · 14 jours · 21 jours · 30 jours
- Une série s'interrompt après **2 jours sans travail** (pas après un seul : un dimanche
  ou une coupure d'électricité ne doit pas punir).

---

## 3. Les récompenses : cinq niveaux, des noms malgaches

| Niveau | XP | Nom | Ce que ça débloque |
|---|---:|---|---|
| 1 | 0 | **Mpianatra** (élève) | l'espace normal |
| 2 | 300 | **Mpikaroka** (chercheur) | un cadre d'avatar |
| 3 | 900 | **Mahay** (habile) | une couleur de pseudo |
| 4 | 2 000 | **Mpampianatra kely** (petit maître) | un badge visible sur ses messages |
| 5 | 4 000 | **Tolotra** (modèle) | le badge « modèle » + sa place au podium du classement |

Trois règles :
1. **On ne redescend jamais de niveau.** Un mauvais trimestre ne retire pas un acquis.
2. **Aucune récompense ne donne de pouvoir** : pas de droit d'administration, pas de
   visibilité sur les notes des autres, pas d'accès en avance aux examens.
3. **Le classement reste séparé.** On peut être 1er au classement (qui compare les notes)
   sans être niveau 5 (qui récompense la régularité). Ce sont deux histoires différentes,
   et c'est voulu.

---

## 4. Ce que je ne ferai PAS, et pourquoi

| Idée fréquente | Pourquoi je la refuse |
|---|---|
| Points pour chaque message envoyé | encourage le bavardage ; mesurable en « messages », pas en « apprentissage » |
| Points achetables ou échangeables | transforme l'école en boutique ; aucune valeur pédagogique |
| Classement public des XP par classe | humilie les élèves en difficulté ; le classement actuel (notes) existe déjà et suffit |
| Récompense pour connexion quotidienne | récompense la présence, pas le travail ; un élève peut cliquer sans rien lire |
| Points visibles par les professeurs pour noter | détourne la note scolaire ; la note doit venir d'une copie, pas d'un compteur |
| Pénalité pour les mauvaises notes | décourage ceux qui en ont le plus besoin |

---

## 5. Les cas délicats

**Les Battle illimitées.** Le plafond (20 XP/jour en participation, 60 en victoire)
est calculé **côté serveur**, sur la date réelle, jamais côté navigateur.

**Les devoirs en retard.** Ils rapportent, mais moins. Un élève qui ne rend rien ne gagne
rien — il n'est pas puni, il n'avance simplement pas.

**Les élèves qui arrivent en cours d'année.** Les XP des leçons déjà terminées **avant**
la mise en service ne sont pas recalculés : on part de zéro pour tout le monde, le jour
de la mise en service, et le professeur en est informé. C'est plus simple à expliquer
qu'un historique reconstitué à moitié.

**Le droit à l'erreur.** Refaire un exercice raté rapporte **0 XP supplémentaire** mais
la maîtrise remonte (c'est la note qui compte, pas le compteur). Un élève peut toujours
se rattraper, mais pas en boucle.

**La vie privée.** Aucun autre élève ne voit le détail des XP, seulement le niveau et le
badge. L'élève voit le détail de son propre compte. Le super administrateur voit tout,
comme aujourd'hui.

---

## 6. Ce que ça coûte, concrètement

| Élément | Détail | Effort |
|---|---|---|
| Table `xp_events` | un enregistrement par point gagné : `user_id`, `kind`, `points`, `source_type`, `source_id`, `created_at`, **unicité** `(user_id, kind, source_id)` | 2 h |
| Calcul des XP | une fonction qui parcourt les faits déjà en base (aucune nouvelle saisie) | 3 h |
| Plafonds quotidiens | requête de somme par jour, index sur `created_at` | 1 h |
| Niveaux + badges | constantes + calcul, réutilise l'avatar existant | 2 h |
| Page « Ma progression » : bloc XP | niveau, barre de progression, régularité, détail | 3 h |
| Classement « régularité » | nouvelle page `classement/regularite`, séparée du classement actuel | 2 h |
| Tests | 30 à 40 : plafonds, unité, idempotence (une leçon ne compte pas deux fois), non-régression | 4 h |
| Contrôle visuel | Playwright desktop + mobile, deux sites | 2 h |
| **Total** | | **≈ 2 jours** |

**Aucune nouvelle table lourde, aucun appel externe, aucune donnée inventée.**
Le calcul peut tourner à la demande (à l'ouverture de la page), sans tâche de fond :
rien à planifier, rien à maintenir.

---

## 7. Trois questions à trancher avant que je commence

1. **Les noms malgaches des niveaux vous conviennent-ils ?** (`Mpianatra`, `Mpikaroka`,
   `Mahay`, `Mpampianatra kely`, `Tolotra`) — ou préférez-vous des noms français ?
2. **Le jour de mise en service** : tout le monde part de zéro, ou on recalcule les faits
   déjà enregistrés depuis la rentrée ? *(Je recommande : tout le monde à zéro.)*
3. **Le plafond des Battle** : 20/60 XP par jour vous semble-t-il juste, ou faut-il
   l'aligner sur le nombre de Battle d'une journée de classe ?

Dès que vous répondez à ces trois points, je livre les points et récompenses dans un
build dédié — avec la même discipline : tests d'abord, atelier, Playwright sur les deux
sites, puis déploiement et rapport chiffré.
