# 1.041.5 — L'assistante « Aupair » : répondre aux vraies questions

**Date** : 18 novembre 2026 · **Build** : V3.6 **1.041.5** · **Précédent** : 1.041.4

---

## 1. La demande

> « Cherche encore des améliorations et ajouter une assistante virtuelle pour
> répondre à des questions. »

Deux chantiers : **améliorer encore l'espace**, et lui donner **une assistante**
qui réponde aux questions — sans jamais raconter n'importe quoi à quelqu'un qui
engage son avenir sur une réponse.

## 2. Le choix qui compte : une assistante qui sait qu'elle ne sait pas

Une assistante branchée sur un modèle de langage en ligne aurait trois défauts
rédhibitoires ici :

| Problème | Conséquence |
|---|---|
| Elle « hallucine » | Elle inventerait un montant, un délai, un document — et un candidat se préparerait sur du faux |
| Elle est opaque | Impossible de dire d'où vient une réponse, donc impossible de la vérifier |
| Elle coûte et fuit | Chaque question serait facturée, et sortirait du serveur |

**Mme Aupair** est donc un moteur local, construit sur une base de **14 fiches
vérifiées et datées**. Elle répond en citant sa fiche et sa source. Quand elle
ne sait pas, elle le dit — et propose un sujet voisin.

### Comment elle comprend une question

1. **Normalisation** : accents, majuscules, ponctuation (« Combien gagne un
   au-pair ? » = « combien GAGNE un aupair »).
2. **Garde-fou de domaine** : si la question ne parle ni de l'Allemagne ni du
   séjour (visa, assurance, entretien, dossier…), elle refuse poliment.
3. **Mots-clés** : chaque fiche déclare ses mots-clés ; `_racine()` rapproche
   « documents » / « document », « visas » / « visa ».
4. **Intention** : montant, délai, document, comment, lieu, risque → détermine
   quel champ de la fiche répond (`points_cles`, `delais`, `documents`…).
5. **Composition** : la réponse ne fait que recopier des champs de fiches, avec
   la mention « vérifié le 18/11/2026 » et les sources.

### Ce qu'elle refuse de faire

* répondre hors sujet (« recette du koba », « coupe du monde 1998 ») ;
* promettre un délai garanti (un test interdit les mots « garanti », « 100 % ») ;
* afficher un prix non vérifié (le tarif Goethe Madagascar n'est pas publié) ;
* donner une réponse sans source.

## 3. Les 14 fiches

| Fiche | Ce qu'elle couvre |
|---|---|
| `visa` | Type D, âge 18-26 ans, 75 €, traitement 8-12 semaines |
| `dossier` | Les 15 pièces, photo 45×35, passeport, traductions |
| `argent` | 280 €/mois minimum, 70 € de cours, 300-350 € en pratique |
| `quotidien` | 30 h/semaine, 1,5 jour libre, 4 semaines de congés |
| `assurance` | Assurance au-pair obligatoire, une assurance voyage ne suffit pas |
| `delais` | Deux délais distincts : traitement **et** rendez-vous |
| `allemand` | A1 pour le Au Pair, B1 pour une Ausbildung de 2 ans et plus |
| `famille` | Conditions de la famille, contrat, label RAL |
| `entretien` | Les 6 questions de l'ambassade, réponses types |
| `probleme` | 110/112, agence, Agence fédérale, consulat |
| `arrivee` | Anmeldung, carte de séjour, cours, compte bancaire |
| `formation` | **Ausbildung** : B1 (B2 santé), A2 si < 2 ans |
| `chancenkarte` | **Chancenkarte** : 6 points, A1 ou anglais B2, 1 091 €/mois (2026) |
| `spataussiedler` | Statut réservé aux personnes nées avant le 01/01/1993 |

## 4. Les améliorations (en plus de l'assistante)

* **Trois nouvelles voies ouvertes** dans l'espace, jusqu'ici centré sur le Au
  Pair : Ausbildung, Chancenkarte, Spätaussiedler. C'est souvent la vraie
  question d'un candidat qui a 25 ans ou qui a déjà un diplôme.
* **Un onglet dédié** dans la navigation (11 entrées).
* **Un widget flottant** sur toutes les pages de l'espace : la question se pose
  sans quitter la leçon en cours.
* **Un registre des questions sans réponse** (`aupair_questions`) : les
  questions que l'assistante n'a pas su traiter sont listées pour l'équipe
  (`/allemagne/api/assistante/sans-reponse`, réservé aux admins) — c'est ainsi
  que la base s'améliore, avec de vraies questions et non des suppositions.

## 5. Le widget sur téléphone

La barre d'onglets mobile occupe déjà le bas de l'écran (z-index 45). Le widget
se pose **au-dessus** (z-index 46, `bottom: calc(78px + safe-area + .6rem)`), et
le test Playwright mesure les deux rectangles pour vérifier qu'ils ne se
recouvrent pas. Sur mobile, le bouton devient une pastille ronde ; sur
ordinateur, il garde son libellé « Une question ? ».

## 6. Défauts trouvés à l'écran (et corrigés)

| Défaut | Cause | Correction |
|---|---|---|
| Le script était chargé **deux fois** | `_base.html` **et** `assistante.html` le posaient | un seul chargement, test dédié |
| `**Aupair**` s'affichait en brut | l'accueil passait par `\|safe` sans conversion | converti par `versHtml()` côté JS |
| `100vw` dans le CSS | interdit par une règle du module (débordement) | `position: fixed` + pourcentages |
| Une suggestion ne déclenchait rien (test) | le test visait `.de-msg-bot` au lieu de `.de-msg--bot` | test corrigé, vraie classe vérifiée |
| « Combien coûte une voiture ? » répondait | « coûte » suffisait | garde-fou de domaine |
| « Qui a gagné la coupe du monde ? » répondait | « gagne » comptait comme mot-clé | correspondance par radical + domaine |

## 7. Les tests

* **49 tests** nouveaux : `tests/test_v10415_assistante.py`
  (moteur sur 11 questions réelles, refus hors sujet, accents, longueur,
  sources, honnêteté des chiffres, page, API, CSRF, widget, mobile, non-régression).
* **Suite complète : 1 356 passed.**
* **Contrôle visuel réel** : `tools/pw_assistante_10415.py` — page + widget,
  1440 / 1024 / 390, mesures de non-recouvrement, zéro erreur JS.
* Un test de la 1.041.4 a dû être mis à jour (11 onglets au lieu de 10), et
  deux garde-fous du module (boutons branchés, pas de `100vw`) ont été
  respectés plutôt que contournés.

## 8. Fichiers touchés

```
app/allemagne_savoirs.py                 (nouveau) 14 fiches vérifiées + sources
app/allemagne_assistante.py              (nouveau) moteur : normalisation, scoring, domaine
app/models.py                            + AupairQuestion
app/blueprints/allemagne.py              route /assistante + API + contexte global
app/templates/allemagne/assistante.html  (nouveau) la page de conversation
app/templates/allemagne/_assistante_widget.html (nouveau) le widget
app/templates/allemagne/_base.html       + widget sur toutes les pages
app/templates/allemagne/_onglets.html    + onglet Assistante (11 entrées)
app/static/js/assistante.js              (nouveau) page + widget
app/static/css/deutsch.css               + chat, widget, responsive
app/version.py                           1.041.4 → 1.041.5
tests/test_v10415_assistante.py          (nouveau) 49 tests
tools/pw_assistante_10415.py             (nouveau) contrôle visuel
```

## 9. Ce que cette assistante n'est pas

* Ce n'est **pas** un modèle de langage : elle ne rédige pas, elle restitue.
* Elle ne **remplace pas l'ambassade** ni une agence : elle aide à préparer.
* Elle **n'apprend pas toute seule** : les questions sans réponse sont listées
  pour être transformées en fiches par une personne, après vérification.
* Elle ne répond que sur **le départ en Allemagne**. Sur le reste, elle se tait.

---

*Fiches relues le 18/11/2026 — ambassade d'Allemagne à Antananarivo (visa
au-pair 10/2026, visa Berufsausbildung, visa et entrée), Bundesagentur für
Arbeit (Au-pair, Chancenkarte), Bundesverwaltungsamt (Spätaussiedler),
make-it-in-germany. Un chiffre qui change se met à jour dans
`app/allemagne_savoirs.py`, et `MISE_A_JOUR` avec lui.*
