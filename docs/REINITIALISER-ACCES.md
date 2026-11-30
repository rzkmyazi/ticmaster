# Retrouver l'accès à un compte — TIC MASTER

**Aupairworld MADA** · procédure de récupération, y compris pour le compte du fondateur.

---

## 1. Le problème que ce document résout

Le parcours « **Mot de passe oublié** » du site (`/auth/mot-de-passe-oublie`) crée une demande que **seul un super administrateur peut approuver**. C'est correct pour un élève ou un professeur… mais si c'est **le super administrateur** qui a perdu son mot de passe, personne ne peut valider la demande : la boucle est fermée.

La solution est l'outil `tools/reinitialiser_acces.py`, exécuté **sur le serveur** : pouvoir le lancer prouve qu'on contrôle l'infrastructure — exactement le niveau de preuve attendu pour reprendre la main sur le compte le plus puissant.

---

## 2. Ce que fait l'outil

| Étape | Effet |
|---|---|
| 1 | génère un mot de passe fort (ou utilise celui fourni), conforme à la politique du site |
| 2 | remplace l'empreinte **Argon2id** du compte |
| 3 | **ferme toutes les sessions ouvertes** du compte (un mot de passe changé déconnecte partout) |
| 4 | remet à zéro les échecs de connexion et le verrouillage |
| 5 | impose un **changement de mot de passe à la connexion suivante** |
| 6 | inscrit `acces.reinitialise` au **journal d'audit** |
| 7 | **relit la base** et vérifie que la nouvelle empreinte correspond (preuve, pas promesse) |

Rien n'est supprimé : cours, notes, messages, publications, rôles et permissions restent intacts.

---

## 3. Mode d'emploi

### 3.1 Voir les comptes (aucune modification)

```bash
python3 tools/reinitialiser_acces.py --lister
```

### 3.2 Simuler

```bash
python3 tools/reinitialiser_acces.py --compte Aupairworld Mada
```
Affiche le compte trouvé, le nombre de sessions qui seront fermées, et s'arrête là.

### 3.3 Réinitialiser

```bash
python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --confirmer
```
Un mot de passe est généré et **affiché une seule fois**. Notez-le.

Pour le choisir soi-même :

```bash
python3 tools/reinitialiser_acces.py --compte Aupairworld Mada \
    --mot-de-passe 'MonNouveau#MotDePasse2026' --confirmer
```

### 3.4 Sur la base de production (Render / PostgreSQL)

Le script lit `DATABASE_URL`, exactement comme l'application :

```bash
export DATABASE_URL="postgresql://…"     # Render → service ticmaster → Environment
python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --confirmer
```

À lancer depuis un **shell Render** (l'URL interne n'est joignable que de là) ou depuis un poste disposant de l'URL externe.

> ⚠️ **Faites une sauvegarde avant** : `python3 tools/sauvegarde_base.py` (voir [`SAUVEGARDE-POSTGRES.md`](SAUVEGARDE-POSTGRES.md)).

### 3.5 Sur PythonAnywhere

Ouvrir une console Bash dans le tableau de bord PythonAnywhere, puis :

```bash
cd ~/ticmaster
python3 tools/reinitialiser_acces.py --compte Aupairworld Mada --confirmer
```

---

## 4. Si l'on préfère encore l'ancien mot de passe

Aucun outil ne peut « retrouver » un mot de passe : seule une **empreinte** est stockée (Argon2id, à sens unique). On ne récupère pas l'ancien, on le **remplace**. C'est la garantie que même une copie de la base ne donne pas les mots de passe en clair.

---

## 5. Après la reprise de contrôle

1. Se connecter, changer le mot de passe à la demande du site.
2. Vérifier dans **Sessions** que les anciennes connexions ont disparu.
3. Si le mot de passe perdu a pu fuiter, consulter le **journal d'audit** (`/admin/journal`) sur les dernières connexions.
4. Mettre à jour le mot de passe là où il est utilisé : gestionnaire de mots de passe, scripts locaux, `.env` (jamais dans un fichier versionné).

---

## 6. Règle permanente

**Aucun mot de passe ne doit figurer dans un fichier suivi par Git.** Le dépôt est public.

* les outils de vérification (`verify.py`, `load_test.py`, `test_sessions.py`) lisent le secret dans `SUPER_PASSWORD` ou dans `.env` (ignoré par Git) via `tools/_secrets.py` ;
* en l'absence de secret, ils **s'arrêtent avec un message explicite** — il n'existe plus aucune valeur de repli dans le code ;
* un test automatisé (`test_15_aucun_mot_de_passe_dans_les_fichiers_versionnes`) échoue si un mot de passe réapparaît dans un fichier du dépôt.

---

*Voir aussi : [`AUDIT-V2.md`](AUDIT-V2.md) §5 (sécurité), [`SAUVEGARDE-POSTGRES.md`](SAUVEGARDE-POSTGRES.md).*
