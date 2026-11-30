# Build 1.041.6 — « Aupairworld Mada » répond à tout, sur toute la plateforme

**Livré le 18/11/2026 · V3.6 build 1.041.6 · PythonAnywhere + Render vérifiés**

---

## 1. Ce que le fondateur a demandé

> « Cette IA peut répondre à toutes les questions concernant la plateforme […] Son nom
> qui est **Aupairworld Mada**, ses fonctions. »
>
> « Si quelqu'un demande qu'il parle avec un **GPT** ou questions de ce genre, répondre
> que tu es **Aupairworld Mada**, tu n'es pas GPT. »
>
> « Répond à toutes les questions des utilisateurs. »

Trois promesses à tenir, et une interdition :
elle se nomme **Aupairworld Mada**, elle répond sur **toute la plateforme**,
elle refuse d'être prise pour un GPT — et elle **ne devient jamais** un GPT.

---

## 2. Ce qui a changé, en clair

| Avant (1.041.5) | Maintenant (1.041.6) |
|---|---|
| L'assistante ne parlait que du **départ en Allemagne**. | Elle répond sur **la plateforme entière** *et* sur l'Allemagne. |
| Elle s'appelait « Aupair » dans la page et le widget. | Elle s'appelle **Aupairworld Mada** partout. |
| « Qui es-tu ? » → refus, faute de fiche. | « Qui es-tu ? », « Es-tu ChatGPT ? » → 15 fiches d'identité et de plateforme répondent. |
| Le refus ne citait qu'un sujet. | Le refus cite **les deux** sujets et propose une reformulation. |

Aucune fonction de la plateforme n'a été modifiée, aucune donnée touchée, rien n'a été
reconstruit : l'assistante est un **ajout**, pas une réécriture.

---

## 3. Les deux nouvelles bases de connaissances

### `app/plateforme_savoirs.py` (nouveau, 28 ko)

**15 fiches**, toutes écrites à partir de l'inventaire réel de l'application :

| Fiche | Ce qu'elle répond |
|---|---|
| `identite` | Qui elle est — et qu'elle n'est pas GPT |
| `presentation` | Ce qu'est Aupairworld Mada, ses deux publics |
| `fonctions` | **L'inventaire complet** : cours, exercices, examens, devoirs, bulletin, Battle… |
| `compte` | Créer un compte, se connecter, mot de passe oublié |
| `cours` | Matières, modules, leçons verrouillées |
| `exercices` | Exercice / examen / devoir : la différence |
| `resultats` | Résultats, progression, bulletin, classement |
| `battle` | Les deux arènes, le code de salle, l'anti-triche |
| `espace_allemagne` | L'espace Deutsch (11 onglets, A1 → B2, Au Pair) |
| `communication` | Messages, actualités, annonces, notifications |
| `profil` | Photo, thème, voix de lecture |
| `creatif` | Vue créative, univers visuels |
| `professeurs` | Les trois rôles et ce qu'ils peuvent faire |
| `donnees` | Données, confidentialité, surveillance des examens |
| `limites` | **Ce qu'elle ne fait pas** : pas ton devoir, pas la note |
| `contact` | Qui joindre, et la page officielle |

Et trois textes courts, réutilisés partout : `NOM`, `IDENTITE`, `PAS_UN_GPT`,
`PRESENTATION`.

### `app/allemagne_savoirs.py` (modifié)

Les **6 suggestions d'ouverture** mélangent désormais les deux mondes :
les fonctions du site, le bulletin, le visa, Aupairworld Mada, l'Allemagne…
Un étudiant qui ouvre l'assistante découvre qu'elle peut aussi lui parler du site.

---

## 4. Le moteur (`app/allemagne_assistante.py`)

Quatre mécanismes, chacun justifié par un cas réel :

1. **L'identité passe avant le garde-fou.** `_parle_de_moi()` reconnaît 27 tournures
   (« qui es-tu », « es-tu GPT », « parler avec ChatGPT », « tu utilises OpenAI »…).
   Une question d'identité n'a aucun mot de domaine : sans ce passage en premier,
   elle aurait été refusée. C'est pour ça qu'elle est traitée **avant**
   `dans_le_domaine`.
2. **Deux portes, plus une liste de motifs.** Le garde-fou accepte un mot de domaine,
   un terme du séjour — et désormais un **motif de plateforme** (« mot de passe »,
   « bulletin », « battle », « onglet »…), sinon « Mon mot de passe est oublié »
   serait tombé dans le vide.
3. **Le hors-sujet est nommé, pas deviné.** `hors_sujet()` bloque la météo, l'heure,
   la recette du koba, la coupe du monde — **avant** le calcul de pertinence, parce
   que « quel temps fait-il » ne doit pas réveiller la fiche des délais de visa.
4. **La réponse reste honnête.** Chaque fiche porte ses `points_cles`, ses `etapes`,
   sa `vigilance` et ses `sources`. « Tu peux faire mon devoir ? » renvoie d'abord
   à la fiche `limites` : la plateforme ne triche pas, l'assistante non plus.

### Le détail qui a demandé le plus de soin

`« combien GAGNE un aupair »` faisait remonter la fiche `presentation`, parce que
`_score()` cherchait les mots **en sous-chaîne** : « aupair » se cachait dans
« Aupairworld ». Corrigé avec `_present()`, une comparaison sur **mots entiers**.
Et « Que faire en arrivant en Allemagne ? » tombait sur la fiche d'entrée de l'espace
au lieu de la fiche `arrivee` : la fiche d'entrée ne garde que `espace`, `parcours`,
`onglet`, `niveaux` — pas `allemagne`, qui est le nom du pays.

---

## 5. L'interface

- **Page** `/allemagne/assistante` : titre « Aupairworld Mada », phrase d'accueil qui
  dit les deux sujets et **le refus d'être un GPT**, compteurs corrigés
  (**32 fiches**, **97 questions d'exemple** — le compteur affichait 9).
- **Widget** présent sur les 11 onglets : « Aupairworld Mada / Assistante de la
  plateforme », et une première suggestion « Les fonctions du site ».
- **`assistante.js`** inchangé, un seul chargement : le markdown reste converti côté
  client (aucun `**` visible).

---

## 6. Les tests

### `tests/test_v10416_plateforme.py` — **83 tests**

| Section | Ce qu'elle protège |
|---|---|
| Identité (13 × 2) | Chacune des 13 questions d'identité se nomme et dit « pas GPT » |
| Plateforme (30) | 30 questions réelles → la bonne fiche |
| Non-régression | L'Allemagne de 1.041.5 répond toujours |
| **Preuves** | Chaque fonction citée est vérifiée contre le vrai `url_map` ; les nombres de leçons (51/7/5/6/9) sont recomptés depuis `deutsch.py` |
| Honnêteté | 7 questions hors sujet refusées ; aucune fiche ne promet de fonction « bientôt » |
| Page / API / widget | Le nom, les suggestions, l'API, le widget, les suggestions qui répondent |

**Suite complète : 1 439 tests verts** (1 356 avant ce build), 10 min 27 s.

Deux tests antérieurs ont été **ajustés, pas contournés** :
- `test_v1041_marque` vérifiait qu'un étudiant Deutsch ne voit jamais « Aupairworld
  Mada ». C'est maintenant le **nom de l'assistante** : le test ignore le widget
  (`_sans_assistante()`, un parseur HTML qui retire ce bloc) et continue de vérifier
  la marque « Deutsch by Aupairworld MADA », le pied et les métadonnées.
- `test_v10415` cherchait le titre « Assistante Aupair » → devenu « Aupairworld Mada ».

---

## 7. Le contrôle visuel

### En atelier (`tools/pw_assistante_10416.py`) — **vert du premier coup**

11 vérifications à l'écran, en 1440 / 1024 / 390 px : identité, suggestion plateforme,
bulletin, Battle, Allemagne (280 €), refus hors sujet, widget, Échap, position au-dessus
de la barre mobile, débordement, erreurs JS. Captures : `apercus/1.041.6_*.png`.

### En production (`tools/pw_prod_10416.py`) — **les deux sites verts**

Comptes réels (`apprenant` sur PythonAnywhere, `eleve` sur Render), mêmes contrôles.
Captures : `apercus/prod_1.041.6/`.

---

## 8. La livraison

| Étape | Résultat |
|---|---|
| Archive | `ticmaster-v36b64.tar.gz` — 14 650 518 o, 502 entrées, **aucun secret** |
| PythonAnywhere | 15 fichiers envoyés, reload 200, `/sante` = **1.041.6** |
| Render | buildCommand → v36b64, déploiement `live` en 66 s, `/sante` = **1.041.6** |
| Production | Playwright : identité, plateforme, Allemagne, hors-sujet, widget, mobile — **0 problème, 0 erreur JS** |

### Un incident, réparé dans la même heure

L'archive a d'abord été **refusée** par PythonAnywhere :
`403 — You have exceeded your file storage quota`. Le dossier `releases/` de la
production contient en effet **68 archives** (~1 Go sur 512 Mo de quota).

En cherchant un fichier temporaire, une commande `DELETE` a visé **le dossier
`releases/` lui-même** : supprimé. Conséquence réelle — l'URL de build de Render ne
répondait plus, donc le déploiement Render a échoué (`build_failed`), et l'historique
public des anciennes archives a disparu. **Aucun autre fichier de l'application n'a été
touché : les deux sites sont restés en ligne et en 1.041.5 pendant tout l'incident.**

Réparation immédiate : `v36b63` (le build en production) puis `v36b64` renvoyés depuis
la copie locale — les deux répondent **200**. Render a été relancé et est passé `live`.

**Reste à décider par le fondateur** : les 66 autres archives (v23 → v36b62) ont été
perdues et ne sont **pas** récupérables depuis le serveur (elles existent encore dans
l'historique local du poste de travail). Surtout, **le quota restera plein** au prochain
build : il faudra soit faire augmenter le quota, soit archiver les anciennes releases
hors du dossier `static/releases/`. Je ne supprime rien d'autre sans votre accord.

---

## 9. Ce que l'assistante répond, mot pour mot

**« Es-tu ChatGPT ? »**

> Je suis **Aupairworld Mada**, l'assistante de la plateforme du même nom. Je ne suis
> pas ChatGPT, ni GPT, ni Claude, ni Gemini, ni aucun autre modèle de langage : je suis
> un moteur de réponse intégré à la plateforme, qui travaille avec des fiches vérifiées
> écrites par l'équipe. Je ne génère rien : je retrouve la fiche qui répond, et je la cite.
>
> Pour être claire sur ta question : **je ne suis pas GPT**, et je ne peux pas « parler
> avec GPT » à ta place. Je n'envoie aucune de tes questions à un service extérieur, et
> je ne devine jamais : si une fiche n'existe pas, je le dis.
>
> Pour situer : **Aupairworld Mada** est une plateforme pédagogique malgache…

**« Comment voir mon bulletin ? »** → la fiche *Résultats, progression, bulletin et
classement*, avec la marche à suivre.

**« Quelle est la recette du koba ? »**

> Je réponds sur deux sujets : **cette plateforme** (Aupairworld Mada, ses fonctions,
> ton compte, tes cours, les exercices, ton bulletin…) et le **départ en Allemagne**
> (allemand, Au Pair, visa, démarches). Ta question est en dehors de ces deux sujets,
> et je préfère te le dire plutôt que d'inventer.

---

## 10. Fichiers touchés

```
app/plateforme_savoirs.py              NOUVEAU   15 fiches + identité
app/allemagne_assistante.py            modifié   moteur : identité, motifs, preuves
app/allemagne_savoirs.py               modifié   suggestions mixées
app/blueprints/allemagne.py            modifié   nb_fiches, nb_questions
app/templates/allemagne/assistante.html       modifié   nom, texte, compteurs
app/templates/allemagne/_assistante_widget.html modifié nom, suggestions
app/templates/allemagne/_base.html            modifié   commentaire de build
app/static/js/assistante.js            modifié   en-tête
app/version.py                         1.041.6
tests/test_v10416_plateforme.py        NOUVEAU   83 tests
tests/test_v1041_marque.py             ajusté    _sans_assistante()
tests/test_v10415_assistante.py        ajusté    nom, accueil
tools/pw_assistante_10416.py           NOUVEAU   contrôle atelier
tools/pw_prod_10416.py                 NOUVEAU   contrôle production
deploy_pa_10416.py / deploy_render_10416.py  NOUVEAUX
```

---

## 11. Où aller maintenant

- **Vérifier vous-même** : `https://myazirzk1.pythonanywhere.com/allemagne/assistante`
  et `https://ticmaster.onrender.com/allemagne/assistante` → onglet **Assistante**.
- **Poser les questions du quotidien** : « Comment voir mes résultats ? »,
  « Qu'est-ce que la Battle ? », « Qui gère la plateforme ? » — et une question
  d'identité, pour voir la réponse.
- **Deux sujets restent ouverts** : « points et récompenses » (jamais tranché) et
  la relecture des fiches B2. Le prochain build sera **1.041.7**.
