# 1.041.1 — La page de bienvenue sans signature

**Build :** 1.041.1 · **Version produit :** V3.6 · **Date :** 17/11/2026
**Archive :** `ticmaster-v36b59.tar.gz`

---

## 1. La demande

> « Effacer Aupairworld MADA sur la message de Bienvenue »

La page `/bienvenue` est l'affiche personnalisée affichée juste après la
connexion, avant le tableau de bord. Il en existe **trois**, une par rôle
(étudiant, professeur, super administrateur), et la signature « Aupairworld MADA »
y était **peinte dans l'image**, sur une deuxième ligne sous « TIC MASTER ».

C'est donc un travail sur les pixels, pas sur le HTML : la page elle-même ne
contenait déjà aucune signature après le build 1.041.0.

---

## 2. Ce qui a été retiré

La ligne `Aupairworld MADA`, et **seulement** elle. Le titre « TIC MASTER », le logo
(diplôme), la pastille du rôle, l'illustration, le texte « Bienvenue / Chers
Étudiants / Chers Professeurs / Chers Super Administrateur », le bouton
« Continuer » et la signature « Apprendre • Progresser • Réussir » sont
inchangés.

| Affiche | Fichiers servis |
|---|---|
| Étudiant | `etudiants.png` · `.jpg` · `.webp` · `etudiants-720.webp` |
| Professeur | `professeurs.png` · `.jpg` · `.webp` · `professeurs-720.webp` |
| Super administrateur | `super-administrateur.png` · `.jpg` · `.webp` · `super-administrateur-720.webp` |

Le `<picture>` sert la vignette `-720.webp` sur téléphone et le fichier
`webp` en grand écran ; le `png` et le `jpg` sont les replis. **Les quatre
formats de chaque affiche** ont donc été retraités, sinon la signature
réapparaîtrait selon l'appareil ou le navigateur.

---

## 3. La méthode

Le fond de l'affiche est un **dégradé bleu nuit lisse**. L'inpainting classique
(OpenCV) y laissait des fantômes sombres : il reconstruit à partir du voisinage
immédiat, qui contient encore les débris de la lettre.

Méthode retenue, pour chaque affiche :

1. mesurer la bande exacte de la signature (y entre 7,06 % et 10,04 % de la
   hauteur ; x mesuré fichier par fichier) ;
2. lire deux **lignes de référence** dans le fond pur : l'une juste au-dessus de
   la signature, l'autre juste en dessous ;
3. reconstruire la bande par **interpolation verticale** entre ces deux lignes,
   bruit de compression lissé ;
4. **fondre** le résultat sur 14 px de chaque côté, pour que la couture
   disparaisse dans le dégradé.

Aucune image générée, aucun texte ajouté : le fond est calculé à partir de ses
propres pixels. Résultat : plus aucun pixel clair dans la zone (0 sur les douze
fichiers), et le dégradé garde ses centaines de teintes.

---

## 4. Vérifications

```
tests/test_v10411_bienvenue.py        33 passed
tests/test_v1041_marque.py + v46      39 passed
pytest tests                          1 197 passed, 1 skipped, 0 échec
```

Le nouveau fichier de tests vérifie, sur les **12 fichiers** :

* la zone de l'ancienne signature ne contient **aucun** pixel clair ;
* le titre « TIC MASTER » et la pastille du rôle sont intacts ;
* le fond reconstruit n'est pas un aplat (plus de 100 teintes) ;
* les quatre rôles reçoivent bien leur affiche et la page ne contient aucune
  signature (`alice`, `prof`, `root`, `deA1`) ;
* le bouton « Continuer » et le manifeste sont toujours là.

`tools/pw_bienvenue_10411.py` (navigateur réel, atelier) — 4 rôles × 2 tailles :

```
eleve             1440/390  affiche=etudiants            image=ok
etudiant_deutsch  1440/390  affiche=etudiants            image=ok
professeur        1440/390  affiche=professeurs          image=ok
super_admin       1440/390  affiche=super-administrateur image=ok
→ Aucun : signature absente, message présent, image chargée, aucun débordement.
```

Captures : `apercus/1.041.1_bienvenue_<role>_<largeur>.png`.

---

## 5. Fichiers modifiés

```
app/static/img/bienvenue/etudiants.{png,jpg,webp} + etudiants-720.webp
app/static/img/bienvenue/professeurs.{png,jpg,webp} + professeurs-720.webp
app/static/img/bienvenue/super-administrateur.{png,jpg,webp} + super-administrateur-720.webp
app/version.py                        1.041.1 — « Bienvenue sans signature Aupairworld MADA »
tests/test_v10411_bienvenue.py        33 tests
tools/pw_bienvenue_10411.py           parcours navigateur 4 rôles × 2 tailles
docs/BIENVENUE-1.041.1.md             ce document
```

Rien d'autre n'a été touché : ni les gabarits, ni les routes, ni les données,
ni les règles d'accès.
