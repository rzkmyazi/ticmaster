# 1.041.4 — « Visa et démarches » : « Aller en Allemagne » version vérifiée

**Date** : 18 novembre 2026 · **Build** : V3.6 **1.041.4** · **Précédent** : 1.041.3

---

## 1. La demande

> « Chercher des mises à jour sur l'utilisateur "Aller en Allemagne", je veux que
> ça soit une mise à jour top. »

Traduction : l'espace *Aller en Allemagne* ne devait pas gagner une page de plus,
mais **dire la vérité sur un départ au-pair depuis Madagascar**. Jusqu'ici il
apprenait l'allemand ; il ne disait rien du visa, du dossier, des délais ni de
l'argent. C'est exactement là que les candidats se perdent.

## 2. Ce qui a été livré

### Une page nouvelle : `/allemagne/demarches` (« Visa & démarches »)

| Bloc | Contenu |
|---|---|
| En-tête | 5 chiffres clés en pastilles, date de vérification visible |
| Les chiffres qui comptent | 9 compteurs (75 €, 280 €/mois, 70 €/mois, 30 h, 1,5 j, 6-12 mois, 18-26 ans, 4 semaines, A1) — **chacun avec sa source** |
| Les 8 démarches | Accordéons : l'allemand, la famille, l'assurance, le dossier, les délais, l'arrivée, le quotidien, les problèmes — étapes + points de vigilance |
| Le dossier de visa | **15 pièces à cocher**, sauvegardées dans le navigateur, avec compteur |
| Le calendrier | Date de départ → états réels des 5 phases (retard / maintenant / bientôt / à venir) + phrase honnête |
| Le rétroplanning | 7 jalons du plus lointain (12-18 mois) au plus proche (semaine 1 sur place) |
| La lettre de motivation | Trame allemande **et** française, avec les trous à personnaliser |
| L'entretien | 6 questions fréquentes, réponse type en allemand |
| Les sources | 4 liens officiels, cliquables, avec la date de relecture |

### Les deux pages existantes enrichies

* **`/allemagne/aupair`** — nouvelle section « Les conditions réelles, avant de
  rêver » (4 cartes : qui peut partir, la famille, ce que tu reçois, le visa) ;
  bouton « Préparer mon visa » dans le parcours.
* **`/allemagne/`** (accueil) — nouvelle section « La réalité du départ, en
  chiffres » (6 compteurs vérifiés + carte dossier) ; l'onglet *Visa & démarches*
  ajouté au fil d'Ariane et à la navigation des 10 onglets.

### Un onglet nouveau dans la navigation du dashboard

`🛂 Visa & démarches` — 10ᵉ entrée, entre *Ma progression* et *Paramètres*.

## 3. Les faits, et d'où ils viennent

Tous relus le **17 novembre 2026**. Aucun chiffre n'est inventé : ce qui n'était
pas vérifiable n'a pas été affiché (par exemple le tarif de l'examen Goethe à
Madagascar, qui n'est publié nulle part).

| Sujet | Fait affiché | Source |
|---|---|---|
| Frais de visa | 75 €, en espèces, en ariary, montant exact | Ambassade d'Allemagne à Antananarivo, fiche au-pair 10/2026 |
| Traitement | 8 à 12 semaines après dépôt | idem |
| Rendez-vous | liste d'attente en ligne, attente longue | Ambassade — page « Visa et entrée » |
| Dépôt | au plus tôt 6 mois avant l'entrée ; pas de billet avant le visa | idem |
| Âge / durée | 18-26 ans au dépôt ; 6-12 mois, sans prolongation | Auswärtiges Amt, § 12 BeschV |
| Allemand | A1 minimum (Goethe, telc, ÖSD) | Auswärtiges Amt |
| Argent de poche | 280 €/mois minimum | Bundesagentur für Arbeit, merkkblatt |
| Cours d'allemand | 70 €/mois + trajets, depuis mai 2023 | Bundesagentur für Arbeit |
| Temps de présence | 30 h/semaine, 6 h/jour max | idem |
| Jours libres | 1,5 jour/semaine, 1 dimanche par mois | idem (nouveauté mai 2023) |
| Congés | 4 semaines pour 12 mois | idem |

Le dossier de 15 pièces suit **l'ordre officiel** de la fiche consulaire
(VIDEX, photo 45×35, passeport 3 pages vierges, contrat en allemand,
questionnaire BA, attestation de domicile, CV, lettre, bac, A1, assurance
au-pair, fiche BA, identités des parents si pas d'agence RAL, résidence
habituelle, frais).

## 4. Le calendrier : la partie qui a demandé le plus de soin

Première version : une addition naïve des durées. Elle affichait des
incohérences (départ dans 70 semaines jugé « insuffisant », deux étapes
« maintenant » alors qu'aucune n'était commencée). Corrigée en trois temps :

1. **Des fenêtres, pas des étapes bout à bout** : l'allemand et la recherche de
   famille se font ensemble, le dossier se boucle avant le rendez-vous.
2. **Deux calendriers** : `FENETRES` (tout s'enchaîne vite → **48 semaines**) et
   `FENETRES_LENTES` (délais longs → **88 semaines**).
3. **Une seule vérité** : le message affiché est calculé par
   `message_calendrier()` côté serveur et renvoyé tel quel par l'API
   `/allemagne/api/calendrier`. La page et le navigateur ne peuvent plus dire
   deux choses différentes.

Résultat vérifié sur quatre cas :

| Départ dans… | Message |
|---|---|
| 10 ou 40 semaines | « il en faut au moins 48 : une étape ne tient plus dans ce délai — décalez la date » |
| 48 semaines | « c'est la fourchette basse : commencer immédiatement, et que le rendez-vous tombe tôt » |
| 52 à 88 semaines | « c'est dans la fourchette : commencez l'allemand dans les N prochaines semaines » |
| 100 / 120 semaines | « vous avez N semaines de marge : commencez l'allemand d'ici N semaines » |

## 5. Les défauts trouvés à l'écran (et corrigés)

| Défaut | Cause | Correction |
|---|---|---|
| Champ date et liste hauts de **144 px** sur téléphone | en `flex-direction: column`, `flex: 1 1 9rem` s'applique à la **hauteur** | `flex: 0 0 auto` + `height: 2.75rem` dans le bloc mobile |
| Message du calendrier incohérent (deux formulations) | calcul dupliqué serveur / JS | un seul calcul serveur, le JS affiche `d.message` |
| Calendrier trop optimiste | durées additionnées bout à bout | fenêtres + deux scénarios + tests dédiés |

## 6. Les tests

* **41 tests** nouveaux : `tests/test_v10414_demarches.py`
  (données, chiffres officiels, sources, dossier, calendrier sur 4 scénarios,
  page, API, liens, responsive, non-régression des 9 modules Au Pair).
* **Suite complète : 1 342 passed** (1 301 avant + 41).
* **Contrôle visuel réel** : `tools/pw_demarches_10414.py` — 1440, 1024, 390,
  plus la super admin. Cocher trois pièces, recharger, réinitialiser, changer la
  date, mesurer le débordement (0 px partout), aucune erreur JavaScript.

## 7. Fichiers touchés

```
app/allemagne_demarches.py            (nouveau, 560 l.)  données vérifiées + calculs
app/blueprints/allemagne.py           route /demarches + API /api/calendrier
app/templates/allemagne/demarches.html (nouveau, ~250 l.)
app/templates/allemagne/aupair.html   + section « Les conditions réelles »
app/templates/allemagne/accueil.html  + section « La réalité du départ, en chiffres »
app/templates/allemagne/_onglets.html + onglet Visa & démarches (10 entrées)
app/static/css/deutsch.css            + 220 l. (compteurs, accordéons, cases, jalons…)
app/static/js/deutsch.js              + 70 l. (checklist persistante, calendrier)
app/version.py                        1.041.3 → 1.041.4
tests/test_v10414_demarches.py         (nouveau, 41 tests)
tools/pw_demarches_10414.py            (nouveau, contrôle Playwright)
```

## 8. Ce que ce build ne fait pas

* Il ne promet **aucun délai garanti** : le rendez-vous dépend de la file
  d'attente réelle de l'ambassade, et la page le dit noir sur blanc.
* Il n'affiche **aucun tarif d'examen d'allemand** pour Madagascar : ce prix
  n'est pas publié, il se demande au Goethe-Institut ou à l'ambassade.
* Il ne remplace pas le dépôt du dossier : c'est le candidat qui dépose, et
  c'est l'ambassade qui décide.

---

*Sources relues le 17/11/2026 — ambassade d'Allemagne à Antananarivo (fiche
visa au-pair, version 10/2026), Bundesagentur für Arbeit (page Au-pair,
merkkblatt), Auswärtiges Amt. Un chiffre qui change se met à jour dans
`app/allemagne_demarches.py`, et la date `MISE_A_JOUR` avec lui.*
