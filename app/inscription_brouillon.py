# -*- coding: utf-8 -*-
"""Build 1.042.5 — « Mon formulaire se souvient de moi ».

Le constat, mesuré sur le site réel : le formulaire d'inscription demande
**26 informations, dont 17 obligatoires**, réparties sur une seule page — 924
mots affichés. Rien n'est sauvegardé pendant la saisie. À Madagascar, une
coupure de réseau, un téléphone qui s'éteint ou un onglet fermé par erreur
suffisent à tout perdre. La personne doit alors tout retaper : c'est la
première cause d'abandon, et elle touche exactement le public visé.

Ce module ne touche à rien de ce qui existe : il ajoute deux choses.

1. **Le décompte des champs obligatoires**, calculé côté serveur depuis
   `inscriptions.CHAMPS` — la même source que le formulaire. Aucun chiffre
   n'est écrit à la main : si un champ devient obligatoire demain, le
   décompte suit tout seul.
2. **La liste des champs que la sauvegarde locale a le droit de garder.**
   Les mots de passe en sont exclus, sans exception : un navigateur partagé
   ne doit jamais pouvoir les retrouver.

Rien n'est enregistré côté serveur ici : le brouillon vit dans le navigateur
de la personne (`localStorage`), jamais sur nos disques. C'est un choix
délibéré — un brouillon serveur demanderait une session et une purge, pour un
service qui se rend aussi bien chez la personne.
"""
from __future__ import annotations

#: La clé du brouillon dans le navigateur. Elle porte le build : si un jour la
#: forme du formulaire change trop, on change de clé et les vieux brouillons
#: incompatibles ne viennent pas polluer le nouveau.
CLE_BROUILLON = "ticmaster.inscription.brouillon.v1"

#: Les types de champs que la sauvegarde ne doit **jamais** toucher.
TYPES_SECRETS = frozenset({"motdepasse"})

#: Durée de vie d'un brouillon : au-delà, il est ignoré et effacé. Un dossier
#: commencé il y a plus de trois mois ne correspond plus à la situation de la
#: personne, et le garder donnerait de fausses informations à l'administration.
DUREE_BROUILLON_JOURS = 90


def champs_sauvegardables(champs: list[dict]) -> list[str]:
    """Les noms des champs que la sauvegarde locale peut conserver.

    On écarte les mots de passe (`motdepasse`) et le champ piège (`site_web`,
    qui ne fait pas partie de `CHAMPS` mais est présent dans le formulaire).
    """
    noms = []
    for champ in champs:
        if champ.get("type") in TYPES_SECRETS:
            continue
        nom = champ.get("nom")
        if nom and nom not in noms:
            noms.append(nom)
    return noms


def champs_obligatoires(champs: list[dict]) -> list[str]:
    """Les noms des champs marqués obligatoires, dans l'ordre du formulaire."""
    return [c["nom"] for c in champs if c.get("obligatoire") and c.get("nom")]


def etat_progression(champs: list[dict], valeurs: dict | None = None) -> dict:
    """Où en est la personne dans le formulaire.

    `valeurs` est ce que le serveur a reçu (après une erreur, par exemple). On
    ne juge que les champs obligatoires : les autres sont facultatifs par
    définition, les compter découragerait sans raison.

    Renvoie un dict :
      - `total`    : nombre de champs obligatoires
      - `faits`    : combien sont remplis
      - `restants` : les noms des champs obligatoires encore vides
      - `pourcent`: l'avancement, arrondi à l'entier
      - `complet`  : True quand il ne reste plus rien
    """
    obligatoires = champs_obligatoires(champs)
    valeurs = valeurs or {}
    restants = []
    for nom in obligatoires:
        valeur = valeurs.get(nom)
        if isinstance(valeur, str):
            # Une liste déroulante laissée sur « Choisir… » (valeur vide)
            # n'est pas une réponse : on ne la compte pas comme remplie.
            vide = not valeur.strip()
        else:
            vide = valeur in (None, "", False, [])
        if vide:
            restants.append(nom)
    total = len(obligatoires)
    faits = total - len(restants)
    return {
        "total": total,
        "faits": faits,
        "restants": restants,
        "pourcent": int(round(faits * 100 / total)) if total else 100,
        "complet": not restants,
    }


def libelle_avancement(etat: dict) -> str:
    """La phrase affichée au-dessus du formulaire, en français correct.

    Règle du fondateur : jamais de « (s) » mécanique. On écrit donc les deux
    formes en toutes lettres.
    """
    total, faits = etat["total"], etat["faits"]
    reste = total - faits
    if etat["complet"]:
        return f"Les {total} informations obligatoires sont remplies : tu peux envoyer."
    if faits == 0:
        return f"Aucune des {total} informations obligatoires n'est encore remplie."
    if reste == 1:
        return f"{faits} sur {total} — il reste 1 information obligatoire."
    return f"{faits} sur {total} — il reste {reste} informations obligatoires."
