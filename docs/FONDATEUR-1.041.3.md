# Build 1.041.3 — Le profil du fondateur : Aupairworld MADA

**Livraison du 17/11/2026** · `V3.6 build 1.041.3` · archive `ticmaster-v36b61.tar.gz`

## 1. Les demandes

> « Ce photo sera la photo du profil de super admin et changer le nom de la
>   super admin par Aupairworld Mada, quand on clique sur le profil du super
>   admin ça renvoie directement sur ce lien
>   https://www.facebook.com/aupariworldmada »
> « Effacer toutes les traces de l'ancien nom. »

Précisions apportées par le fondateur :

- le compte du fondateur (id 4) devient **Aupairworld MADA** et reçoit la photo
  et le lien ; **l'identifiant de connexion ne change pas** ;
- **l'autre compte super administrateur (« chef ») est effacé** ;
- « effacer les traces » = tout ce qui est visible **et** le code ; le journal
  d'audit (traces techniques horodatées) est conservé ;
- la photo est **détourée** (fond blanc retiré).

## 2. Le nom

| Élément | Avant | Après |
|---|---|---|
| Nom affiché du compte id 4 | ancien nom | **Aupairworld MADA** |
| Identifiant de connexion | ancien identifiant | **inchangé** (vous vous connectez comme avant) |
| Compte super admin « chef » (id 3) | actif | **supprimé** |
| Valeur par défaut d'une installation neuve | ancien nom | `AupairworldMada` |

Le nom est appliqué **par le serveur**, une seule fois, au premier appel : il
ne dépend d'aucune manipulation dans le navigateur et il reste correct après
un redéploiement.

## 3. La photo

- Image fournie : 1254 × 1254 px, fond blanc.
- **Détourage circulaire** : le fond blanc disparaît, seuls les quatre coins
  sont transparents (le « TIC MASTER » blanc du logo, lui, reste intact).
- Fichier livré avec le site : `app/static/img/marque/aupairworld-mada.webp`
  (512 px, 76 Ko). Il **survit aux redéploiements** — contrairement aux photos
  envoyées par les utilisateurs, qui vivent dans le dossier des envois.
- Servie par l'application à l'adresse `/avatar/fondateur.webp`, elle
  s'affiche dans la barre latérale, la barre du haut, les commentaires, la
  messagerie et la page « À propos ».

## 4. Le lien

Configuré **une seule fois**, dans `config.py` :

```python
LIEN_FONDATEUR = "https://www.facebook.com/aupariworldmada"
```

Cliquer sur **le profil du super administrateur** — sa photo, son nom, le bloc
« profil » de la barre latérale, la photo de la barre du haut — ouvre cette
page dans un nouvel onglet. La page « À propos » affiche la photo cliquable et
un bouton « Page officielle Aupairworld MADA ».

Les autres comptes ne sont **pas** concernés : un élève ou un professeur qui
clique sur sa photo arrive toujours sur son propre profil.

> Vérifié le 17/11/2026 : l'adresse fournie répond bien
> « Aupairworld Mada | Antananarivo ».

## 5. Les traces effacées

| Où | Avant | Après |
|---|---|---|
| Barre latérale, pied de page, connexion, à-propos | `l'ancienne signature` | **Aupairworld MADA** |
| Bulletins, résultats d'examen, pages d'erreur, actualités, palette | `l'ancienne signature` | **Aupairworld MADA** |
| Commentaires et docstrings (≈ 105 fichiers) | `l'ancienne signature` | **Aupairworld MADA** |
| Docs (`docs/`, README) | mentions de l'ancien nom | **Aupairworld MADA** |
| Fichiers d'environnement | `SUPER_ADMIN_USERNAME=<ancien nom>` | `AupairworldMada` |

Contrôle automatique : un test parcourt tout le dépôt livré et échoue si
l'ancienne signature réapparaît, où que ce soit.

Ce qui **reste** volontairement : le journal d'audit (connexions, actions
d'administration), horodaté et non modifiable — c'est la preuve de sécurité de
la plateforme. Les entrées de l'ancien compte « chef » y subsistent mais ne
désignent plus personne.

## 6. Vérifications

| Contrôle | Résultat |
|---|---|
| `tests/test_v10413_fondateur.py` (nouveau) | **20 tests** — tous verts |
| Suite complète | **1 266 passed** (aucun test ignoré) |
| Rendu réel 1440 px et 390 px | photo chargée, nom affiché, lien correct, **0 px de débordement** |
| Autres rôles | élève et professeur gardent `/mon-profil` |
| Base de production | « chef » supprimé (8 sessions, 3 notifications effacées), id 4 renommé et doté de la photo |

Captures : `/home/user/apercus/1.041.3_fondateur_1440.png`,
`1.041.3_fondateur_390.png`, `1.041.3_apropos_1440.png`.

## 7. Fichiers touchés

| Fichier | Nature |
|---|---|
| `app/static/img/marque/aupairworld-mada.webp` | **nouveau** — photo détourée |
| `config.py` | `LIEN_FONDATEUR`, `SUPER_ADMIN_USERNAME` |
| `app/__init__.py` | identité du fondateur au démarrage, `lien_fondateur` exposé |
| `app/blueprints/user.py` | photos livrées servies, lien du fondateur |
| `app/blueprints/public.py` | la fiche du fondateur s'affiche sur « À propos » |
| `app/templates/base.html`, `macros.html`, `public/about.html` | photo, nom, lien |
| 15 gabarits + ≈ 105 fichiers de code et docs | signature remplacée |
| `tests/test_v10413_fondateur.py` | **nouveau** — 20 tests |
| `tools/pw_fondateur_10413.py` | **nouveau** — contrôle visuel |
| `app/version.py` | `1.041.3` |

## 8. Après la livraison

Les deux variables Render `SUPER_ADMIN_USERNAME` / `SUPER_ADMIN_PASSWORD` ne
servent qu'à la création initiale du compte : les laisser telles quelles ne
change rien au fonctionnement. Si vous souhaitez malgré tout qu'elles portent
le nouveau nom, dites-le : leur modification ne touche pas au mot de passe
existant.
