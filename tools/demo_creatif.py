# -*- coding: utf-8 -*-
"""Jeu de démonstration LOCAL pour le tableau de bord créatif.

Ce script ne sert **qu'aux essais visuels** sur la base SQLite locale
(``instance/ticmaster.db``). Il n'est jamais appelé par l'application, donc
la production n'est pas concernée.

Les lignes créées sont de vraies lignes en base (leçons suivies, tentatives
corrigées) : la page les calcule exactement comme pour un élève réel.
"""
from __future__ import annotations

import random
from datetime import timedelta

from app import create_app
from app.extensions import db
from app.models import (
    Attempt, Exercise, Lesson, LessonProgress, Module, Subject, User, utcnow,
)

MOT_DE_PASSE = "MotDePasse2026!"

ELEVES = [
    ("miora", "Miora Rakoto"),
    ("tojo", "Tojo Randriamalala"),
    ("fara", "Fara Andrianina"),
    ("hery", "Hery Rabemananjara"),
    ("lova", "Lova Rasoanaivo"),
    ("tahina", "Tahina Razafindrakoto"),
]

LECONS = [
    "Découvrir l'ordinateur",
    "Le clavier et la souris",
    "Créer un dossier",
    "Enregistrer un document",
    "Le traitement de texte",
    "Insérer une image",
    "Mettre en forme un texte",
    "Imprimer et exporter",
]


def main() -> None:
    app = create_app("development")
    with app.app_context():
        db.create_all()
        sujet = Subject.query.filter_by(slug="tic").first() or Subject.query.first()
        module = Module.query.filter_by(slug="informatique-de-base").first()
        if not module:
            module = Module(
                title="Informatique de base", slug="informatique-de-base",
                summary="Premiers pas sur un ordinateur : fichiers, texte, images.",
                subject_id=sujet.id if sujet else None, level="",
                order_index=1, status="published", estimated_minutes=240,
            )
            db.session.add(module)
            db.session.flush()

        for index, titre in enumerate(LECONS, start=1):
            if not Lesson.query.filter_by(module_id=module.id, title=titre).first():
                db.session.add(Lesson(module_id=module.id, title=titre, content="<p>Leçon.</p>",
                                      order_index=index, published=True))
        db.session.commit()

        for index, titre in enumerate(["Quiz : le poste de travail", "Exercice : créer un dossier",
                                       "Examen : enregistrer et exporter"], start=1):
            if not Exercise.query.filter_by(module_id=module.id, title=titre).first():
                db.session.add(Exercise(
                    module_id=module.id, title=titre, description="Évaluation de la leçon.",
                    kind="exam" if index == 3 else "exercise", term="T1",
                    duration_minutes=20, pass_score=50, published=True,
                ))
        db.session.commit()

        lecons = Lesson.query.filter_by(module_id=module.id).order_by(Lesson.order_index).all()
        exercices = Exercise.query.filter_by(module_id=module.id).order_by(Exercise.id).all()
        maintenant = utcnow()
        hasard = random.Random(36)

        for rang, (identifiant, nom) in enumerate(ELEVES):
            eleve = User.query.filter_by(username=identifiant).first()
            if not eleve:
                eleve = User(username=identifiant, full_name=nom, role="user",
                             status="active", must_change_password=False)
                eleve.set_password(MOT_DE_PASSE)
                db.session.add(eleve)
                db.session.commit()

            # Progression : l'élève « miora » est le compte de démonstration.
            nombre_lecons = 5 if identifiant == "miora" else (rang % 5)
            for lecon in lecons[:nombre_lecons]:
                if not LessonProgress.query.filter_by(user_id=eleve.id, lesson_id=lecon.id).first():
                    db.session.add(LessonProgress(
                        user_id=eleve.id, lesson_id=lecon.id,
                        completed_at=maintenant - timedelta(days=hasard.randint(1, 26)),
                    ))

            for index, exercice in enumerate(exercices):
                if Attempt.query.filter_by(user_id=eleve.id, exercise_id=exercice.id).first():
                    continue
                if identifiant != "miora" and index > rang % 3:
                    continue
                jours = hasard.randint(0, 22)
                reussi = identifiant == "miora" or hasard.random() > 0.35
                db.session.add(Attempt(
                    user_id=eleve.id, exercise_id=exercice.id,
                    started_at=maintenant - timedelta(days=jours, hours=2),
                    submitted_at=maintenant - timedelta(days=jours),
                    score=18 if reussi else 7, max_score=20, status="submitted",
                ))
            eleve.last_seen_at = maintenant - timedelta(hours=hasard.randint(1, 30))

        db.session.commit()
        print("Démo prête :", User.query.filter_by(role="user").count(), "élèves,",
              LessonProgress.query.count(), "leçons suivies,",
              Attempt.query.filter_by(status="submitted").count(), "tentatives corrigées.")


if __name__ == "__main__":
    main()
