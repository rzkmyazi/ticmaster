# -*- coding: utf-8 -*-
"""V2.4 — Matières de la plateforme : installation idempotente.

TIC MASTER n'est plus un simple cours de TIC : l'élève choisit sa **matière**
puis ses cours. Les cinq matières demandées par le fondateur sont créées une
seule fois, au premier démarrage, puis jamais recréées.

Règles :

* **aucune donnée n'est supprimée** — si une matière existe déjà, elle est
  conservée telle quelle (nom, description, ordre éventuellement modifiés par
  le fondateur) ;
* les modules qui n'ont pas encore de matière (créés avant la V2.4) sont
  rattachés à **TIC**, car tout le programme existant est un programme TIC ;
* l'opération ne s'exécute que si la table `subjects` est vide : relancer
  l'application ne change plus rien.

Appelée depuis `create_app()` après `ensure_schema()` (fonctionne donc sur
PythonAnywhere **et** sur Render sans accès console).
"""
from __future__ import annotations

from .extensions import db

#: (nom, slug, description, icône, ordre)
DEFAULT_SUBJECTS: tuple[tuple[str, str, str, str, int], ...] = (
    ("TIC", "tic",
     "Technologies de l'Information et de la Communication : ordinateur, bureautique, "
     "Internet, réseaux, sécurité, programmation et intelligence artificielle.", "cpu", 1),
    ("Histoire-Géographie", "histoire-geographie",
     "Repères historiques, cartes, territoires et enjeux du monde contemporain.", "map", 2),
    ("EPS", "eps",
     "Éducation physique et sportive : santé, endurance, motricité et esprit d'équipe.", "activity", 3),
    ("Anglais", "anglais",
     "Compréhension, expression écrite et orale, vocabulaire et grammaire anglaise.", "globe", 4),
    ("Philosophie", "philosophie",
     "Penser par soi-même : raisonnement, notions, auteurs et dissertation.", "book", 5),
)


def ensure_subjects() -> list[str]:
    """Crée les cinq matières fondatrices si la table est vide.

    Retourne la liste des créations effectuées (vide si rien n'a changé).
    """
    from .models import Module, Subject

    if db.session.query(Subject.id).first() is not None:
        return []

    crees: list[str] = []
    for nom, slug, description, icon, ordre in DEFAULT_SUBJECTS:
        db.session.add(Subject(
            name=nom,
            slug=slug,
            description=description,
            icon=icon,
            order_index=ordre,
            is_active=True,
        ))
        crees.append(slug)

    db.session.flush()  # les identifiants sont nécessaires pour le rattachement

    tic = Subject.query.filter_by(slug="tic").first()
    if tic is not None:
        # Tout le programme déjà en service est un programme TIC.
        for module in Module.query.filter(Module.subject_id.is_(None)).all():
            module.subject_id = tic.id

    db.session.commit()
    return crees


def ensure_subject_content_once() -> list[str]:
    """V2.5 — installe le programme des autres matières **une seule fois**.

    Le marqueur est stocké dans la table `settings` (`subject_content_version`) :
    le programme n'est donc proposé qu'au premier démarrage qui suit la mise à
    jour. Si la création échoue, le marqueur n'est pas posé et l'opération sera
    retentée au démarrage suivant. Rien n'est jamais supprimé.
    """
    from .models import Setting
    from .seed_subjects_content import ensure_subject_content

    if Setting.get("subject_content_version") == "2.5":
        return []
    crees = ensure_subject_content()
    Setting.set("subject_content_version", "2.5")
    db.session.commit()
    return crees
