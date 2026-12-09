# -*- coding: utf-8 -*-
"""Données d'enrichissement des leçons B1.

Ce paquet contient ce qui **s'ajoute** aux leçons rédigées dans
`modules_01_03.py` … `modules_10_12.py` :

* `_ex_*.py` — les exemples expliqués (mot à mot, traduction, cas grammatical
  justifié, note pédagogique), quatre par leçon ;
* `_tableaux.py` — les tableaux de déclinaison et de conjugaison attachés à la
  leçon qui traite le point ;
* `_lecons_grammaire.py` — deux leçons de grammaire qui manquaient au programme
  (déclinaison de l'adjectif, prépositions à double cas) ;
* `_methodes.py` — quatre leçons de méthode d'examen (lesen, hören, schreiben,
  sprechen).

Pourquoi un paquet séparé plutôt qu'une réécriture des fichiers de modules :
les fichiers de leçons font plus de 1 600 lignes chacun, et y insérer 204
exemples à la main aurait rendu toute relecture impossible. Ici, chaque
donnée est vérifiable isolément, et `_fusion.py` l'injecte au chargement.
"""
