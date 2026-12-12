# -*- coding: utf-8 -*-
"""Rendu Markdown léger pour les leçons d'allemand A1.

Le contenu des leçons est rédigé avec une notation légère :

* ``**gras**`` et ``*italique*`` ;
* des tableaux en lignes ``| a | b |`` séparées par ``|---|---|`` ;
* des listes à puce commençant par ``- `` ;
* des paragraphes séparés par une ligne vide.

Le filtre ``de_gras`` de B1 ne savait rendre que le gras et l'italique : les
68 tableaux du parcours A1 s'affichaient avec leurs barres verticales. Ce
module ajoute le rendu complet, **sans jamais laisser passer de HTML brut** :
tout est échappé avant d'être transformé, et seules les balises produites ici
peuvent apparaître.
"""
from __future__ import annotations

import re

from markupsafe import Markup, escape

#: Une ligne de séparation de tableau : |---|---|
_SEPARATEUR = re.compile(r"^\s*\|?[\s:\-|]+\|[\s:\-|]*$")


def _en_ligne(texte: str) -> str:
    """Transforme le gras et l'italique dans un fragment d'une seule ligne."""
    # **gras** d'abord, sinon ses astérisques seraient pris pour de l'italique.
    while "**" in texte:
        debut = texte.find("**")
        fin = texte.find("**", debut + 2)
        if fin == -1:
            break
        texte = (texte[:debut] + "<strong>" + texte[debut + 2:fin]
                 + "</strong>" + texte[fin + 2:])
    morceaux = re.split(r"(<[^>]+>)", texte)
    for i, morceau in enumerate(morceaux):
        if morceau.startswith("<"):
            continue
        while "*" in morceau:
            debut = morceau.find("*")
            fin = morceau.find("*", debut + 1)
            if fin == -1:
                break
            morceau = (morceau[:debut] + "<em>" + morceau[debut + 1:fin]
                       + "</em>" + morceau[fin + 1:])
        morceaux[i] = morceau
    return "".join(morceaux)


def _cellules(ligne: str) -> list[str]:
    ligne = ligne.strip()
    if ligne.startswith("|"):
        ligne = ligne[1:]
    if ligne.endswith("|"):
        ligne = ligne[:-1]
    return [c.strip() for c in ligne.split("|")]


def _tableau(lignes: list[str]) -> str:
    """Construit un tableau à partir de ses lignes brutes."""
    entetes = _cellules(lignes[0])
    corps = lignes[2:]                       # lignes[1] = séparateur
    sortie = ["<table><thead><tr>"]
    for cellule in entetes:
        sortie.append(f"<th>{_en_ligne(cellule)}</th>")
    sortie.append("</tr></thead><tbody>")
    for ligne in corps:
        cellules = _cellules(ligne)
        # Une ligne plus courte que l'en-tête est complétée à vide.
        cellules += [""] * (len(entetes) - len(cellules))
        sortie.append("<tr>")
        for cellule in cellules:
            sortie.append(f"<td>{_en_ligne(cellule)}</td>")
        sortie.append("</tr>")
    sortie.append("</tbody></table>")
    return "".join(sortie)


def rendre(texte) -> Markup:
    """Rend le Markdown léger en HTML sûr."""
    brut = str(escape(texte or ""))
    if not brut.strip():
        return Markup("")

    blocs: list[str] = []
    tampon: list[str] = []
    liste: list[str] = []

    def vider_tampon():
        if tampon:
            blocs.append("<p>" + "<br>".join(_en_ligne(l) for l in tampon) + "</p>")
            tampon.clear()

    def vider_liste():
        if liste:
            blocs.append("<ul>" + "".join(f"<li>{_en_ligne(x)}</li>"
                                          for x in liste) + "</ul>")
            liste.clear()

    lignes = brut.split("\n")
    i = 0
    while i < len(lignes):
        ligne = lignes[i]
        depouillee = ligne.strip()

        # Tableau : une ligne commençant par | suivie d'un séparateur
        if (depouillee.startswith("|") and i + 1 < len(lignes)
                and _SEPARATEUR.match(lignes[i + 1]) and "-" in lignes[i + 1]):
            vider_tampon()
            vider_liste()
            bloc = [ligne, lignes[i + 1]]
            i += 2
            while i < len(lignes) and lignes[i].strip().startswith("|"):
                bloc.append(lignes[i])
                i += 1
            blocs.append(_tableau(bloc))
            continue

        # Liste à puces
        if depouillee.startswith("- "):
            vider_tampon()
            liste.append(depouillee[2:])
            i += 1
            continue

        # Ligne vide : fin du bloc courant
        if not depouillee:
            vider_tampon()
            vider_liste()
            i += 1
            continue

        vider_liste()
        tampon.append(ligne.rstrip())
        i += 1

    vider_tampon()
    vider_liste()
    return Markup("\n".join(blocs))
