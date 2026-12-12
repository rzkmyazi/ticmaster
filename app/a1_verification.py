# -*- coding: utf-8 -*-
"""Compte de vérification du parcours A1 — contrôle du rendu en production.

Pourquoi ce module existe
-------------------------
Un deploy « live » ne prouve rien sur ce qui s'affiche : un build peut être
servi alors qu'une section manque, qu'un tableau sort en texte brut ou qu'une
leçon renvoie 200 avec une page vide. Le seul contrôle honnête consiste à se
connecter comme un apprenant et à **compter les balises réellement produites**.

Jusqu'ici ce contrôle se faisait sur le poste de développement, avec une base
SQLite neuve. En production, le compte de démonstration avait été renommé et
son mot de passe changé : la vérification était donc impossible, et le risque
était de livrer « validé » un rendu qu'on n'avait jamais vu.

Ce que fait le module
---------------------
Il entretient **un seul** compte, réservé à la vérification :

* identifiant : ``verification.a1``
* rôle : ``user`` ordinaire — aucun pouvoir d'administration
* mot de passe : tiré dans la variable d'environnement ``A1_VERIF_PASSWORD``

Règles de sécurité, sans exception
----------------------------------
1. **Aucun mot de passe dans le code.** Si la variable d'environnement est
   absente, le compte n'est pas créé : le module se tait et ne bloque jamais
   le démarrage de l'application.
2. **Jamais de réinitialisation d'un mot de passe existant.** Si le compte
   existe déjà, on ne le touche pas : un compte de vérification qui change de
   mot de passe à chaque redémarrage serait inutilisable, et écraser un mot de
   passe est exactement ce qu'il ne faut jamais faire automatiquement.
3. **Jamais de doublon.** Le compte est cherché par identifiant ; s'il existe
   sous un autre e-mail, il est réutilisé tel quel.
4. Le module est **idempotent** : deux démarrages successifs laissent la base
   dans le même état.
"""
from __future__ import annotations

import os

# Identifiant fixe : c'est lui que la procédure de vérification utilise.
IDENTIFIANT = "verification.a1"
EMAIL = "verification.a1@ticmaster.local"
NOM_COMPLET = "Compte de vérification A1"
VARIABLE_MOT_DE_PASSE = "A1_VERIF_PASSWORD"


def assurer_compte_verification() -> dict:
    """Crée le compte de vérification s'il manque. Idempotent.

    Rend un petit rapport utilisable dans les journaux de démarrage :
    ``{"cree": bool, "existe": bool, "raison": str}``.
    """
    mot_de_passe = (os.environ.get(VARIABLE_MOT_DE_PASSE) or "").strip()
    if not mot_de_passe:
        return {
            "cree": False,
            "existe": False,
            "raison": f"{VARIABLE_MOT_DE_PASSE} absent : compte de vérification non créé",
        }

    from .extensions import db
    from .models import STATUS_ACTIVE, User

    existant = User.query.filter_by(username=IDENTIFIANT).one_or_none()
    if existant is not None:
        # Compte déjà là : on ne modifie rien, surtout pas le mot de passe.
        return {"cree": False, "existe": True, "raison": "compte déjà présent"}

    # Un autre compte peut déjà utiliser cet e-mail : on ne crée pas de doublon.
    if User.query.filter_by(email=EMAIL).one_or_none() is not None:
        return {
            "cree": False,
            "existe": False,
            "raison": "e-mail déjà utilisé par un autre compte",
        }

    compte = User(
        username=IDENTIFIANT,
        full_name=NOM_COMPLET,
        email=EMAIL,
        role="user",
        status=STATUS_ACTIVE,
        must_change_password=False,
    )
    compte.set_password(mot_de_passe)
    db.session.add(compte)
    db.session.commit()
    return {"cree": True, "existe": True, "raison": "compte créé"}
