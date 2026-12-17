# -*- coding: utf-8 -*-
"""Parcours d'allemand A2.1 — modèle de données.

Le parcours A2.1 est **séparé** du A1 et du B1 : trois programmes, trois vies.
Un changement de contenu A2 ne doit jamais toucher au A1 ni au B1, et
inversement. Les tables sont donc distinctes, avec le préfixe `a2_`.

Architecture reprise du parcours A1, qui a fait ses preuves en production :

* le **contenu** (unités, leçons, exercices, évaluations) est séparé de la
  **progression** ;
* une leçon est un JSON : sa structure est riche et varie d'une leçon à
  l'autre ;
* un exercice référence sa leçon par une **chaîne**, jamais par une clé
  étrangère : supprimer une leçon ne doit jamais effacer les exercices ;
* chaque tentative crée une **nouvelle ligne** dans les résultats : on ne
  réécrit jamais l'historique.

Séparation stricte LEÇON / EXERCICE (exigence du fondateur) : elle est portée
par le schéma lui-même — deux tables, deux espaces, aucune passerelle de
contenu. Une leçon ne contient aucune question ; un exercice ne contient
aucune longue explication.

Les identifiants sont permanents et lisibles : `u01-l01`, `u01-l01-ex01`,
`u01-eval`, `st1`… Aucun numéro d'ordre dans un identifiant.
"""
from __future__ import annotations

from datetime import datetime

from .extensions import db


def utcnow() -> datetime:
    return datetime.utcnow()


# ---------------------------------------------------------------------------
# Contenu — unités, leçons, exercices
# ---------------------------------------------------------------------------
class A2Module(db.Model):
    """Une des 14 unités du programme, ou l'une des 4 stations de révision.

    `cle` est l'identifiant permanent : `u01` … `u14` pour les unités,
    `st1` … `st4` pour les stations. Il ne change jamais.
    """

    __tablename__ = "a2_modules"

    id = db.Column(db.Integer, primary_key=True)
    cle = db.Column(db.String(12), unique=True, nullable=False, index=True)
    numero = db.Column(db.Integer, nullable=False)
    #: `unite` ou `station` — sert à distinguer les cartes à l'écran.
    genre = db.Column(db.String(16), default="unite", nullable=False)
    titre_de = db.Column(db.String(160), nullable=False)
    titre_fr = db.Column(db.String(160), nullable=False)
    resume_fr = db.Column(db.Text, default="")
    objectifs = db.Column(db.Text, default="")      # une ligne par objectif
    grammaire = db.Column(db.Text, default="")
    #: Unités couvertes par une station, ex. « 1,2,3,4 ».
    couvre = db.Column(db.String(24), default="")
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    lecons = db.relationship(
        "A2Lecon", back_populates="module",
        order_by="A2Lecon.ordre", cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A2Module {self.cle} {self.titre_fr!r}>"


class A2Lecon(db.Model):
    """Une leçon théorique — espace LEÇON.

    `corps` est un JSON : objectifs, introduction, explication grammaticale,
    prononciation, vocabulaire, erreurs fréquentes, dialogues, résumé.
    **Aucun exercice ici** : c'est la règle du parcours, et le gabarit de
    rendu ne sait même pas afficher une question.
    """

    __tablename__ = "a2_lecons"

    id = db.Column(db.Integer, primary_key=True)
    #: ex. `u01-l01`.
    cle = db.Column(db.String(24), unique=True, nullable=False, index=True)
    module_id = db.Column(db.Integer, db.ForeignKey("a2_modules.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    ordre = db.Column(db.Integer, nullable=False)
    titre_de = db.Column(db.String(200), nullable=False)
    titre_fr = db.Column(db.String(200), nullable=False)
    objectifs = db.Column(db.Text, default="")      # une ligne par objectif
    corps = db.Column(db.Text, nullable=False)      # JSON : toute la leçon
    minutes = db.Column(db.Integer, default=25)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    module = db.relationship("A2Module", back_populates="lecons")

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A2Lecon {self.cle} {self.titre_fr!r}>"


class A2Exercice(db.Model):
    """Un exercice — espace EXERCICE.

    `lecon_cle` et `module_cle` sont des chaînes : un exercice survit à la
    suppression de sa leçon (il devient « orphelin », et le contrôle qualité le
    signale). C'est volontaire.

    `type` couvre les seize formes demandées : qcm, complete, appariement,
    ordre, traduction, vrai_faux, dictee, oral, redaction, situation,
    evaluation… `palier` : « decouverte », « entrainement », « consolidation »
    — trois paliers **à l'intérieur** du A2.1, jamais du B1.
    """

    __tablename__ = "a2_exercices"

    id = db.Column(db.Integer, primary_key=True)
    #: ex. `u01-l01-ex01`.
    cle = db.Column(db.String(32), unique=True, nullable=False, index=True)
    module_cle = db.Column(db.String(12), nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), nullable=False, default="", index=True)
    #: Clé du format, ex. `vocab-de-fr`, `grammaire`, `mini-evaluation` :
    #: c'est elle qui compte dans le contrôle de complétude (les seize
    #: formats), `type` n'étant que le mode de correction.
    format = db.Column(db.String(24), nullable=False, default="qcm")
    type = db.Column(db.String(24), nullable=False, default="qcm")
    palier = db.Column(db.String(32), nullable=False, default="decouverte")
    consigne = db.Column(db.Text, default="")
    questions = db.Column(db.Text, nullable=False)      # JSON : questions
    correction = db.Column(db.Text, default="")         # JSON : réponses + explications
    points = db.Column(db.Integer, default=1)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A2Exercice {self.cle} {self.type}>"


class A2Evaluation(db.Model):
    """Une évaluation — fin d'unité, fin de station ou bilan global A2.1.

    `donnees` est un JSON découpé par compétence (HÖREN, LESEN, SCHREIBEN,
    SPRECHEN) : chaque partie porte ses questions et son barème. Les questions
    d'expression libre reçoivent une correction indicatif par mots-clés, avec
    une consigne de relecture : l'honnêteté est affichée à l'élève.
    """

    __tablename__ = "a2_evaluations"

    id = db.Column(db.Integer, primary_key=True)
    #: ex. `u01-eval`, `st1-eval`, `a2-global`.
    cle = db.Column(db.String(32), unique=True, nullable=False, index=True)
    module_cle = db.Column(db.String(12), nullable=False, default="", index=True)
    #: `unite`, `station` ou `global`.
    genre = db.Column(db.String(16), nullable=False, default="unite")
    titre = db.Column(db.String(200), nullable=False)
    consigne = db.Column(db.Text, default="")
    donnees = db.Column(db.Text, nullable=False)        # JSON : 4 compétences
    points = db.Column(db.Integer, default=1)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A2Evaluation {self.cle} {self.genre}>"


# ---------------------------------------------------------------------------
# Progression — jamais écrasée par une mise à jour de contenu
# ---------------------------------------------------------------------------
class A2ProgressionLecon(db.Model):
    """Où en est une personne dans une leçon.

    Une leçon est « terminée » quand la personne l'a marquée lue **et** obtenu
    le seuil à au moins un exercice de cette leçon.
    """

    __tablename__ = "a2_progression_lecons"
    __table_args__ = (
        db.UniqueConstraint("user_id", "lecon_cle", name="uq_a2_prog_lecon"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), nullable=False, index=True)
    lue = db.Column(db.Boolean, default=False, nullable=False)
    score = db.Column(db.Integer, default=0, nullable=False)
    seuil = db.Column(db.Integer, default=70, nullable=False)
    terminee = db.Column(db.Boolean, default=False, nullable=False, index=True)
    termine_le = db.Column(db.DateTime)
    commencee_le = db.Column(db.DateTime, default=utcnow)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    user = db.relationship("User")


class A2Resultat(db.Model):
    """Le résultat d'un exercice, conservé indéfiniment.

    Une ligne par tentative : refaire un exercice ne réécrit jamais l'ancien
    résultat. L'historique des tentatives est donc vrai par construction.
    """

    __tablename__ = "a2_resultats"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    exercice_cle = db.Column(db.String(32), nullable=False, index=True)
    score = db.Column(db.Integer, default=0, nullable=False)
    total = db.Column(db.Integer, default=0, nullable=False)
    pourcentage = db.Column(db.Integer, default=0, nullable=False)
    reussite = db.Column(db.Boolean, default=False, nullable=False, index=True)
    reponses = db.Column(db.Text, default="")       # JSON : ce qui a été répondu
    fait_le = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)

    user = db.relationship("User")


class A2EvaluationResultat(db.Model):
    """Le résultat d'une évaluation, par compétence.

    Une ligne par tentative et par compétence : l'historique reste complet,
    et le bilan par compétence se lit sans recalcul.
    """

    __tablename__ = "a2_evaluation_resultats"
    __table_args__ = (
        db.UniqueConstraint("user_id", "evaluation_cle", "competence",
                            "fait_le", name="uq_a2_eval_resultat"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    evaluation_cle = db.Column(db.String(32), nullable=False, index=True)
    competence = db.Column(db.String(12), nullable=False, index=True)  # HÖREN…
    score = db.Column(db.Integer, default=0, nullable=False)
    total = db.Column(db.Integer, default=0, nullable=False)
    pourcentage = db.Column(db.Integer, default=0, nullable=False)
    reussite = db.Column(db.Boolean, default=False, nullable=False)
    reponses = db.Column(db.Text, default="")
    fait_le = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)

    user = db.relationship("User")


class A2Favori(db.Model):
    """Un mot mis de côté par une personne — « favoris pour les mots difficiles ».

    Le mot, sa traduction et sa phrase d'exemple sont **copiés** : le favori
    reste lisible même si la leçon est réécrite plus tard.
    """

    __tablename__ = "a2_favoris"
    __table_args__ = (
        db.UniqueConstraint("user_id", "mot_de", name="uq_a2_favori_mot"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), default="", index=True)
    mot_de = db.Column(db.String(160), nullable=False)
    mot_fr = db.Column(db.String(240), default="")
    exemple = db.Column(db.Text, default="")
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    user = db.relationship("User")


class A2VersionContenu(db.Model):
    """Journal des versions : avant d'écraser une leçon, l'ancienne est copiée ici.

    Rien n'est jamais perdu — même principe que pour le A1 et le B1.
    """

    __tablename__ = "a2_versions"

    id = db.Column(db.Integer, primary_key=True)
    objet = db.Column(db.String(16), nullable=False)      # « lecon » ou « exercice »
    cle = db.Column(db.String(32), nullable=False, index=True)
    version = db.Column(db.Integer, nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    remplace_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    par = db.Column(db.String(80), default="")
