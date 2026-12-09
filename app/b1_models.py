# -*- coding: utf-8 -*-
"""
Programme d'allemand B1 — modèles de données
=============================================

PARTIE 13 du cahier des charges : aucune perte de contenu, jamais.

C'est la contrainte qui décide de tout le reste. Quatre règles, et les
modèles sont écrits pour les rendre impossibles à enfreindre :

1. **Les leçons et les exercices sont séparés.** Deux tables, deux
   bibliothèques, deux interfaces. Un exercice ne vit pas « dans » une leçon :
   il y est seulement *rattaché* par une clé. Supprimer un exercice ne touche
   donc jamais la leçon.

2. **Les identifiants sont permanents et lisibles à l'œil.** Une leçon
   s'appelle `m01-l01`, un exercice `m01-l01-ex03`. Jamais de numéro
   d'ordre : réordonner un module ne réécrit aucun identifiant, donc ne casse
   aucune progression.

3. **Le contenu porte un numéro de version.** Un contenu révisé s'ajoute à
   côté de l'ancien, il ne l'écrase pas. L'ancien reste lisible : on peut
   revenir dessus.

4. **La progression est séparée du contenu.** Les résultats des apprenants
   vivent dans leurs propres tables, reliées par l'identifiant permanent. Un
   contenu remplacé ne touche pas un résultat ; un contenu supprimé laisse un
   résultat orphelin mais intact — et une vérification signale l'orphelin.

Ces tables sont créées automatiquement au démarrage (`db.create_all()`, qui
n'ajoute que les tables manquantes) : aucune migration manuelle, donc aucun
risque d'effacer des données existantes.
"""
from __future__ import annotations

from datetime import datetime

from .extensions import db


def utcnow() -> datetime:
    return datetime.utcnow()


# ---------------------------------------------------------------------------
# Contenu — programme, leçons, exercices
# ---------------------------------------------------------------------------
class B1Module(db.Model):
    """Un des 12 modules du programme B1.

    `cle` est l'identifiant permanent : `m01` … `m12`. Il ne change jamais,
    même si l'on décide un jour de renuméroter l'affichage.
    """

    __tablename__ = "b1_modules"

    id = db.Column(db.Integer, primary_key=True)
    cle = db.Column(db.String(12), unique=True, nullable=False, index=True)
    numero = db.Column(db.Integer, nullable=False)          # ordre d'affichage
    titre_de = db.Column(db.String(160), nullable=False)     # « Pläne, Wünsche und Zukunft »
    titre_fr = db.Column(db.String(160), nullable=False)
    resume_fr = db.Column(db.Text, default="")
    chapitre_manuel = db.Column(db.String(80), default="")   # « Chapitre 6 — Arbeitswelt »
    grammaire = db.Column(db.Text, default="")               # notions traitées, liste
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    lecons = db.relationship(
        "B1Lecon", back_populates="module",
        order_by="B1Lecon.ordre", cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:                                # pragma: no cover
        return f"<B1Module {self.cle} {self.titre_fr!r}>"


class B1Lecon(db.Model):
    """Une leçon théorique — consultable indépendamment des exercices.

    Le corps pédagogique est stocké en JSON plutôt qu'en colonnes : une leçon
    a une structure riche (objectifs, règles, tableaux, exemples, dialogue,
    erreurs fréquentes…) et cette structure varie d'une leçon à l'autre. Un
    JSON garde la souplesse sans multiplier les tables.
    """

    __tablename__ = "b1_lecons"

    id = db.Column(db.Integer, primary_key=True)
    #: Identifiant permanent, ex. `m01-l01`. Jamais réattribué.
    cle = db.Column(db.String(24), unique=True, nullable=False, index=True)
    module_id = db.Column(db.Integer, db.ForeignKey("b1_modules.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    ordre = db.Column(db.Integer, nullable=False)
    titre_de = db.Column(db.String(200), nullable=False)
    titre_fr = db.Column(db.String(200), nullable=False)
    objectifs = db.Column(db.Text, default="")        # une ligne par objectif
    corps = db.Column(db.Text, nullable=False)         # JSON : toute la leçon
    minutes = db.Column(db.Integer, default=25)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    module = db.relationship("B1Module", back_populates="lecons")

    def __repr__(self) -> str:                                # pragma: no cover
        return f"<B1Lecon {self.cle} {self.titre_fr!r}>"


class B1Exercice(db.Model):
    """Un exercice — bibliothèque indépendante de celle des leçons.

    `lecon_cle` est une **chaîne**, pas une clé étrangère : un exercice peut
    survivre à la disparition de sa leçon (il devient simplement « orphelin »,
    et la vérification le signale). C'est voulu — votre Partie 13 interdit
    qu'une suppression de leçon efface des exercices.
    """

    __tablename__ = "b1_exercices"

    id = db.Column(db.Integer, primary_key=True)
    #: Identifiant permanent, ex. `m01-l01-ex03`.
    cle = db.Column(db.String(32), unique=True, nullable=False, index=True)
    module_cle = db.Column(db.String(12), nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), nullable=False, default="", index=True)
    type = db.Column(db.String(24), nullable=False, default="qcm")
    #: « facile », « intermédiaire », « avancé ». 32 caractères et non 12 :
    #: « intermédiaire » en fait 13, et PostgreSQL refuse net un dépassement là
    #: où SQLite laisse passer. C'est exactement ce qui a vidé le programme en
    #: production — voir la note dans `b1_chargement.py`.
    difficulte = db.Column(db.String(32), nullable=False, default="facile")
    consigne = db.Column(db.Text, default="")          # en français
    donnees = db.Column(db.Text, nullable=False)       # JSON : questions, choix…
    correction = db.Column(db.Text, default="")        # JSON : réponses + explications
    points = db.Column(db.Integer, default=1)
    version = db.Column(db.Integer, default=1, nullable=False)
    actif = db.Column(db.Boolean, default=True, nullable=False)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)

    def __repr__(self) -> str:                                # pragma: no cover
        return f"<B1Exercice {self.cle} {self.type}>"


# ---------------------------------------------------------------------------
# Progression — séparée du contenu, jamais écrasée par une mise à jour
# ---------------------------------------------------------------------------
class B1ProgressionLecon(db.Model):
    """Où en est une personne dans une leçon.

    Une leçon n'est déclarée terminée que si la personne a coché sa lecture
    **puis** obtenu au moins le seuil au quiz d'application — règle
    pédagogique explicite, pas un simple clic. `seuil` est conservé avec le
    résultat : si le seuil change un jour, un ancien résultat reste lisible
    tel qu'il a été jugé.
    """

    __tablename__ = "b1_progression_lecons"
    __table_args__ = (
        db.UniqueConstraint("user_id", "lecon_cle", name="uq_b1_prog_lecon"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    lecon_cle = db.Column(db.String(24), nullable=False, index=True)
    lue = db.Column(db.Boolean, default=False, nullable=False)
    score = db.Column(db.Integer, default=0, nullable=False)      # % au quiz
    seuil = db.Column(db.Integer, default=70, nullable=False)     # % requis
    terminee = db.Column(db.Boolean, default=False, nullable=False, index=True)
    termine_le = db.Column(db.DateTime)
    commencee_le = db.Column(db.DateTime, default=utcnow)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    user = db.relationship("User")


class B1Resultat(db.Model):
    """Le résultat d'un exercice, conservé indéfiniment.

    Un même exercice peut être refait : chaque tentative crée une ligne. On ne
    met jamais à jour une ligne existante — l'historique reste vrai.
    """

    __tablename__ = "b1_resultats"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    exercice_cle = db.Column(db.String(32), nullable=False, index=True)
    score = db.Column(db.Integer, default=0, nullable=False)      # points obtenus
    total = db.Column(db.Integer, default=0, nullable=False)      # points possibles
    pourcentage = db.Column(db.Integer, default=0, nullable=False)
    reussite = db.Column(db.Boolean, default=False, nullable=False, index=True)
    reponses = db.Column(db.Text, default="")     # JSON : ce que la personne a répondu
    fait_le = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)

    user = db.relationship("User")


class B1VersionContenu(db.Model):
    """Journal des versions de contenu — pour pouvoir revenir en arrière.

    Avant chaque réécriture d'une leçon ou d'un exercice, l'ancien contenu est
    copié ici. Rien n'est jamais perdu : si une révision se révèle mauvaise,
    on retrouve l'état précédent dans cette table.
    """

    __tablename__ = "b1_versions"

    id = db.Column(db.Integer, primary_key=True)
    objet = db.Column(db.String(16), nullable=False)      # « lecon » ou « exercice »
    cle = db.Column(db.String(32), nullable=False, index=True)
    version = db.Column(db.Integer, nullable=False)
    contenu = db.Column(db.Text, nullable=False)          # JSON complet de l'état précédent
    remplace_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    par = db.Column(db.String(80), default="")             # qui ou quoi a remplacé


class B1ExamenContenu(db.Model):
    """Le contenu d'un examen blanc — sujet et barème, séparés des passations.

    Deux tables, deux rôles : celle-ci porte le **sujet** (questions, textes,
    audios, grilles) ; `B1ExamenTentative` porte les **résultats**. Un sujet
    révisé ne doit jamais réécrire l'historique de quelqu'un, et une passation
    ne doit jamais modifier le sujet. La séparation est volontaire (Partie 10).

    Le chargement est idempotent : une nouvelle version archive l'ancienne dans
    `B1VersionContenu` avant d'écraser.
    """

    __tablename__ = "b1_examens"

    id = db.Column(db.Integer, primary_key=True)
    cle = db.Column(db.String(24), unique=True, nullable=False, index=True)
    organisme = db.Column(db.String(60), default="")
    nom_de = db.Column(db.String(80), default="")
    niveau = db.Column(db.String(8), default="B1")
    version = db.Column(db.Integer, default=1, nullable=False)
    contenu = db.Column(db.Text, nullable=False)          # JSON complet du sujet
    actif = db.Column(db.Boolean, default=True, nullable=False, index=True)
    cree_le = db.Column(db.DateTime, default=utcnow, nullable=False)
    maj_le = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)


class B1ExamenTentative(db.Model):
    """Une passation d'examen blanc — Goethe B1 ou telc B1.

    Table **séparée** de `b1_resultats` à dessein : un examen blanc ne doit pas
    gonfler les statistiques d'exercices, ni faire croire qu'une leçon est
    terminée. Les deux mesures restent distinctes (Partie 10).

    Une ligne par passation, jamais mise à jour : on peut repasser un examen
    autant de fois que nécessaire, chaque tentative reste consultable.
    """

    __tablename__ = "b1_examens_tentatives"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"),
                        nullable=False, index=True)
    #: `goethe-b1` ou `telc-b1`.
    examen_cle = db.Column(db.String(24), nullable=False, index=True)
    #: Points obtenus par module, en JSON : {"lesen": 60, "hoeren": 80, ...}
    points = db.Column(db.Text, default="")
    #: Résultat lisible calculé au moment de la passation, en JSON.
    bilan = db.Column(db.Text, default="")
    #: Note finale telle qu'elle a été prononcée ce jour-là.
    #: 120 et non 40 : les messages d'écart telc (« Il manque 60 point(s) à
    #: l'écrit — un très bon oral ne compense pas. ») atteignent 67 caractères,
    #: et PostgreSQL refuse un dépassement là où SQLite laisse passer.
    note = db.Column(db.String(120), default="")
    reussi = db.Column(db.Boolean, default=False, nullable=False, index=True)
    fait_le = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)

    user = db.relationship("User")

    def __repr__(self) -> str:                                # pragma: no cover
        return f"<B1ExamenTentative {self.examen_cle} {self.note}>"
