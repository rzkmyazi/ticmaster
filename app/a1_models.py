# -*- coding: utf-8 -*-
"""Parcours d'allemand A1 — modèle de données.

Le parcours A1 est **séparé** du B1 : deux programmes, deux vies. Un changement
de contenu A1 ne doit jamais toucher au B1, et inversement. Les tables sont donc
distinctes, avec le préfixe `a1_`.

Architecture reprise du B1, qui a fait ses preuves en production :

* le **contenu** (modules, leçons, exercices) est séparé de la **progression** ;
* une leçon est un JSON : sa structure est riche et varie d'une leçon à l'autre ;
* un exercice référence sa leçon par une **chaîne**, jamais par une clé
  étrangère : supprimer une leçon ne doit jamais effacer les exercices ;
* chaque tentative d'exercice crée une **nouvelle ligne** dans les résultats :
  on ne réécrit jamais l'historique.

Séparation stricte LEÇON / EXERCICE (exigence du fondateur) : elle est portée par
le schéma lui-même — deux tables, deux espaces, aucune passerelle de contenu.
"""
from __future__ import annotations

from datetime import datetime

from .extensions import db


def utcnow() -> datetime:
    return datetime.utcnow()


# ---------------------------------------------------------------------------
# Contenu
# ---------------------------------------------------------------------------
class A1Module(db.Model):
    """Un des 12 chapitres du parcours A1.

    `cle` est l'identifiant permanent : `c01` … `c12`. Il ne change jamais.
    Les quatre « plateformes » de révision sont des modules à part
    (`p1` … `p4`), pour ne pas fausser le décompte des chapitres.
    """

    __tablename__ = "a1_modules"

    id = db.Column(db.Integer, primary_key=True)
    cle = db.Column(db.String(12), unique=True, nullable=False, index=True)
    numero = db.Column(db.Integer, nullable=False)
    #: `chapitre` ou `revision` — sert à distinguer les cartes à l'écran.
    genre = db.Column(db.String(16), default="chapitre", nullable=False)
    titre_de = db.Column(db.String(160), nullable=False)
    titre_fr = db.Column(db.String(160), nullable=False)
    resume_fr = db.Column(db.Text, default="")
    objectifs = db.Column(db.Text, default="")      # une ligne par objectif
    grammaire = db.Column(db.Text, default="")
    #: Chapitres couverts par une plateforme de révision, ex. « 1,2,3 ».
    couvre = db.Column(db.String(24), default="")
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    lecons = db.relationship(
        "A1Lecon", back_populates="module",
        order_by="A1Lecon.ordre", cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A1Module {self.cle} {self.titre_fr!r}>"


class A1Lecon(db.Model):
    """Une leçon théorique — espace LEÇON.

    `corps` est un JSON : objectifs, introduction, explication grammaticale,
    prononciation, vocabulaire à trois colonnes, erreurs fréquentes, dialogues,
    résumé. **Aucun exercice ici** : c'est la règle du parcours, et le gabarit
    de rendu ne sait même pas afficher une question.
    """

    __tablename__ = "a1_lecons"

    id = db.Column(db.Integer, primary_key=True)
    #: ex. `c01-l01`.
    cle = db.Column(db.String(24), unique=True, nullable=False, index=True)
    module_id = db.Column(db.Integer, db.ForeignKey("a1_modules.id", ondelete="CASCADE"),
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

    module = db.relationship("A1Module", back_populates="lecons")

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A1Lecon {self.cle} {self.titre_fr!r}>"


class A1Exercice(db.Model):
    """Un exercice — espace EXERCICE.

    `lecon_cle` et `module_cle` sont des chaînes : un exercice survit à la
    suppression de sa leçon (il devient « orphelin », et le contrôle qualite le
    signale). C'est volontaire.

    `type` couvre les formes demandées : qcm, complete, appariement, ordre,
    traduction, vrai_faux, correction, dictee, oral, redaction.
    `difficulte` : « decouverte », « entrainement », « consolidation » — trois
    paliers **à l'intérieur** du A1, jamais du A2.
    """

    __tablename__ = "a1_exercices"

    id = db.Column(db.Integer, primary_key=True)
    #: ex. `c01-l01-ex01`.
    cle = db.Column(db.String(32), unique=True, nullable=False, index=True)
    module_cle = db.Column(db.String(12), nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), nullable=False, default="", index=True)
    type = db.Column(db.String(24), nullable=False, default="qcm")
    difficulte = db.Column(db.String(32), nullable=False, default="decouverte")
    consigne = db.Column(db.Text, default="")
    donnees = db.Column(db.Text, nullable=False)        # JSON : questions
    correction = db.Column(db.Text, default="")         # JSON : réponses + explications
    points = db.Column(db.Integer, default=1)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    def __repr__(self) -> str:                                  # pragma: no cover
        return f"<A1Exercice {self.cle} {self.type}>"


# ---------------------------------------------------------------------------
# Progression — jamais écrasée par une mise à jour de contenu
# ---------------------------------------------------------------------------
class A1ProgressionLecon(db.Model):
    """Où en est une personne dans une leçon.

    Une leçon est « terminée » quand la personne l'a marquée lue **et** obtenu
    le seuil à au moins un exercice de cette leçon. Règle pédagogique, pas un
    simple clic.
    """

    __tablename__ = "a1_progression_lecons"
    __table_args__ = (
        db.UniqueConstraint("user_id", "lecon_cle", name="uq_a1_prog_lecon"),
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


class A1Resultat(db.Model):
    """Le résultat d'un exercice, conservé indéfiniment.

    Une ligne par tentative : refaire un exercice ne réécrit jamais l'ancien
    résultat. L'historique des tentatives est donc vrai par construction.
    """

    __tablename__ = "a1_resultats"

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


class A1Favori(db.Model):
    """Un mot mis de côté par une personne — « favoris pour les mots difficiles ».

    Le mot, sa traduction et sa phrase d'exemple sont **copiés** : le favori
    reste lisible même si la leçon est réécrite plus tard.
    """

    __tablename__ = "a1_favoris"
    __table_args__ = (
        db.UniqueConstraint("user_id", "mot_de", name="uq_a1_favori_mot"),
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


class A1VersionContenu(db.Model):
    """Journal des versions : avant d'écraser une leçon, l'ancienne est copiée ici.

    Rien n'est jamais perdu — même principe que pour le B1.
    """

    __tablename__ = "a1_versions"

    id = db.Column(db.Integer, primary_key=True)
    objet = db.Column(db.String(16), nullable=False)      # « lecon » ou « exercice »
    cle = db.Column(db.String(32), nullable=False, index=True)
    version = db.Column(db.Integer, nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    remplace_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    par = db.Column(db.String(80), default="")
