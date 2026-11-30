# Builds 1.041.7 et 1.041.8 — plus rapide, et le thème suit ton téléphone

**Livré le 18/11/2026 · V3.6 build 1.041.8 · PythonAnywhere + Render vérifiés**

---

## 0. D'abord : trois constats de mon audit étaient faux

L'audit que je vous ai remis mesurait des choses réelles, mais trois conclusions
étaient erronées. Je les corrige ici avant de parler du reste, parce qu'un rapport qui
cache ses erreurs ne vaut rien.

| Constat | Ce que j'avais écrit | La vérité, vérifiée |
|---|---|---|
| « Mes cours » | « le menu ne mène pas au catalogue » | **Faux.** Le menu pointe bien vers `/cours` (ligne 296 de `base.html`), et `/espace` contient 10 liens vers le catalogue. |
| « Reprendre » | « le tableau de bord n'a pas de bouton de reprise » | **Faux.** `/espace` avait déjà « Reprendre où vous en étiez ». Seule `/ma-progression` n'en avait pas. |
| Mode sombre | « l'élève doit choisir à la main » | **Incomplet.** Le code lisait déjà `localStorage` puis le profil ; il manquait seulement le troisième niveau (le téléphone). |

**D'où venaient ces erreurs :** j'ai parcouru 72 pages sur 294 routes et j'ai conclu
sur `/cours` ; j'ai lu le *nom* d'une variable sans vérifier son contenu réel. La leçon
pour la suite : mesurer sur la page rendue, pas sur le code qu'on croit lire.

---

## 1. Ce qui a été livré

### 1.041.7 — les trois gestes qui manquaient

**Le mode sombre suit le téléphone.** Un élève qui n'a jamais choisi reçoit
maintenant le thème de son appareil, et le changement est suivi en direct.

Le vrai défaut était plus profond que je ne l'avais vu : `applyTheme()` écrivait dans
`localStorage` **à chaque affichage**, y compris au premier chargement. Un simple
passage sur le site créait donc un « choix » (`light`) qui empêchait ensuite de suivre
l'appareil — pour toujours. Corrigé : l'affichage n'enregistre plus rien, seul un clic
sur la bascule enregistre. Priorité respectée : **choix → profil → téléphone**.

Appliqué aux trois bases de gabarits (`base.html`, `base_public.html`,
`base_exam.html`) : la page de connexion et l'écran d'examen suivent eux aussi
l'appareil.

**« Reprendre » sur Ma progression.** Une carte en haut de page propose la leçon à
faire maintenant — le premier module entamé mais inachevé — avec son pourcentage et un
bouton qui y mène directement.

### 1.041.8 — les requêtes mesurées

Cinq pages chaudes ont été allégées, sans changer un pixel de leur contenu :

| Page | Avant (1.041.6) | Après (1.041.8) | Gain |
|---|---:|---:|---:|
| `/battle` | 64 requêtes | **20** | **−69 %** |
| `/espace` (tableau de bord) | 48 | **27** | **−44 %** |
| `/ma-progression` | 36 | **21** | **−42 %** |
| `/mon-bulletin` | 28 | **20** | **−29 %** |
| `/api/messages` au repos | 9 | **7** | −22 % |
| `/cours` | — | 16 | mesuré |

**Ce qui causait ces requêtes, précisément :**

1. **Battle** — les options des questions étaient chargées une par une : **48 requêtes
   sur la table `options`**. Un seul `selectinload(Question.options)` les ramène
   maintenant en une fois.
2. **Tableau de bord** — `module_progress()` était appelée pour chaque module, elle-même
   relisant `lesson_progress` à chaque fois. `module_progress(..., cache=)` accepte
   désormais l'ensemble des leçons terminées, chargé **une seule fois**. Même chose pour
   les cours de chaque matière (`selectinload(Subject.modules)`).
3. **Bulletin** — `log_audit()` fait un `commit`, et ce commit **expire tous les objets
   chargés** : le gabarit relisait 4 modules et leurs leçons (8 requêtes). La page est
   maintenant rendue **avant** l'écriture du journal.
4. **Messagerie** — `api_messages` relisait les 120 derniers messages une **seconde
   fois** pour recalculer les réactions, alors que `rows` les contenait déjà. Doublon
   pur, supprimé — il coûtait une requête toutes les 4 secondes, par élève.

---

## 2. Les tests : la performance devient une garantie

`tests/test_v10417_perf.py` — **16 tests**, dont :

- **un compteur de requêtes réel** (`before_cursor_execute`) avec un plafond par page.
  Si quelqu'un ajoute demain un accès qui réalise un N+1, le test échoue au lieu de
  laisser la page ralentir en silence ;
- **un test de non-régression structurel** : doubler le nombre de modules ne doit pas
  faire exploser le nombre de requêtes (40 → 49 avant correction, dans le jeu de test) ;
- **le thème** : le système est consulté *avant* le repli en dur, et un choix explicite
  passe avant tout ;
- **la reprise** : la carte existe, mène à une leçon qui répond 200, et n'apparaît pas
  pour un professeur (qui est redirigé).

**Suite complète : 1 455 tests verts** (1 439 avant), 10 min 59 s.

---

## 3. Le contrôle visuel — et le défaut qu'il a trouvé

`tools/pw_perf_10418.py` vérifie à l'écran : la carte « Reprendre », le thème sombre sur
un téléphone réglé en sombre, la priorité du choix explicite, la Battle et l'accueil
après optimisation, aucun débordement en 1440/1024/390, aucune erreur JS.

**Il a trouvé un vrai défaut que le premier passage avait laissé passer :** en thème
sombre, le titre de ma carte « Reprendre » était **blanc sur blanc** (le `strong`
héritait de `--text`, blanc, sur le fond clair de la carte). Contraire aux règles
d'accessibilité du site.

Corrigé, puis **mesuré** : contraste du titre **10,7:1** en thème sombre et **8,4:1** en
thème clair (WCAG AA exige 4,5:1).

---

## 4. La livraison

| Étape | Résultat |
|---|---|
| Archive | `ticmaster-v36b65.tar.gz` — 14 670 871 o, 508 entrées, **aucun secret** |
| PythonAnywhere | 15 fichiers, reload 200, `/sante` = **1.041.8** |
| Render | buildCommand → v36b65, `live` en 84 s, `/sante` = **1.041.8** |
| Production | Playwright sur les deux sites : reprise, thème du téléphone, Battle, accueil — **0 problème, 0 erreur JS** |

**Quota PythonAnywhere :** l'archive v36b65 est passée **du premier coup**. Je n'ai
supprimé aucun fichier. Le dossier `releases/` reste au complet (68 archives) et
**le prochain build butera de nouveau sur le quota** : il faudra votre décision pour
nettoyer (voir plus bas).

---

## 5. Où en est le plan

| Build | Contenu | État |
|---|---|---|
| **1.041.7** | reprise + mode sombre du système | **livré** (dans 1.041.8) |
| **1.041.8** | performance mesurée + tests de plafond | **livré** |
| **1.041.9** | recherche globale (Ctrl+K) filtrée par les droits | **à faire** |
| **1.042.0** | points et récompenses — proposition à valider | à faire |

---

## 6. Deux décisions qui vous reviennent

**a) Le quota de PythonAnywhere.** 68 archives occupent le quota (~1 Go). Trois
options, aucune appliquée sans votre accord :
1. garder les 10 dernières archives et supprimer les 58 autres du serveur (elles restent
   dans l'historique local du poste de travail) ;
2. déplacer les anciennes archives hors de `static/releases/` (elles cessent d'être
   téléchargeables publiquement, mais restent sur le serveur) ;
3. augmenter le quota PythonAnywhere.

**b) Les points et récompenses.** Vous avez demandé une proposition concrète : elle est
dans le document suivant, avec des règles chiffrées et un ordre de mise en œuvre, à
valider avant que j'écrive la moindre ligne.

---

## 7. Fichiers touchés

```
app/blueprints/user.py        module_progress(cache), _lecons_terminees, _prochaine_lecon,
                              _annee_scolaire, selectinload, bulletin rendu avant log_audit
app/blueprints/learning.py    cache de progression dans le catalogue
app/blueprints/social.py      selectinload(Question.options), doublon de réactions retiré
app/reports.py                selectinload/joinedload pour bulletin et rapport
app/templates/base.html        thème : système avant repli · data-theme-pref
app/templates/base_public.html idem, pour les visiteurs non connectés
app/templates/base_exam.html   idem, pour l'écran d'examen
app/templates/user/progress.html  carte « Reprendre »
app/static/js/app.js          applyTheme(theme, enregistrer) + suivi du système
app/static/css/app.css        styles de la carte, contraste mesuré
app/version.py                1.041.8
tests/test_v10417_perf.py     NOUVEAU — 16 tests, plafonds de requêtes
tests/test_v10413_fondateur.py  exception documentée : URL de déploiement ≠ signature
tools/pw_perf_10418.py        NOUVEAU — contrôle visuel
deploy_render_10418.py        NOUVEAU
```
