# -*- coding: utf-8 -*-
"""Parcours pédagogique : catalogue, leçons, exercices, résultats, ressources."""
from __future__ import annotations

from collections import Counter
from datetime import datetime

from flask import (
    Blueprint, abort, current_app, flash, g, redirect, render_template, request,
    send_from_directory, url_for, jsonify,
)
from sqlalchemy import func

from ..extensions import db
from ..models import (
    Answer, Attempt, Category, Exercise, Lesson, LessonProgress, Module, Option,
    Question, Resource, Subject, utcnow,
)
from ..levels import may_study, restrict_modules, student_level
from ..navigation import grouper_par_categorie, grouper_par_matiere
from ..security.core import limite_debit, login_required, log_audit
from .user import _lecons_terminees, module_progress

bp = Blueprint("learning", __name__)


# ---------------------------------------------------------------------------
# Catalogue et leçons
# ---------------------------------------------------------------------------
@bp.route("/cours")
@login_required
def catalog():
    # Un professeur ne suit pas les cours : il les gère.
    if g.user.is_admin:
        flash("Espace professeur : vos cours se gèrent dans « Modules & leçons ».", "info")
        return redirect(url_for("admin.modules"))
    q = (request.args.get("q") or "").strip()
    cat = (request.args.get("cat") or "").strip()
    matiere = (request.args.get("matiere") or "").strip()

    # V3.3 : l'élève ne voit que les cours de son niveau (et ceux ouverts à tous).
    # V3.5 : on prépare une base « visible » sur laquelle on compte les matières
    # et les catégories — les nombres affichés correspondent donc exactement à
    # ce que la personne peut ouvrir, recherche comprise.
    base = restrict_modules(Module.query.filter_by(status="published"), g.user)
    if q:
        like = f"%{q.lower()}%"
        base = base.filter(db.or_(func.lower(Module.title).like(like),
                                  func.lower(Module.summary).like(like)))

    # V2.4 — l'élève choisit d'abord sa matière (TIC, Histoire-Géographie…).
    # Seules les matières actives sont proposées ; une matière masquée par le
    # fondateur disparaît du catalogue sans que ses cours soient supprimés.
    subjects = Subject.query.filter_by(is_active=True).order_by(Subject.order_index).all()
    subject = None
    actifs = [m.id for m in subjects]
    # Sans filtre : on n'affiche que les cours des matières actives (les cours
    # orphelins, sans matière, restent visibles).
    base = base.filter(db.or_(Module.subject_id.is_(None),
                              Module.subject_id.in_(actifs)))
    if matiere:
        subject = next((m for m in subjects if m.slug == matiere), None)
        if subject is not None:
            base = base.filter(Module.subject_id == subject.id)

    visibles = base.order_by(Module.order_index).all()

    # V3.5 — « sous-catégories intelligentes » : on ne propose une matière ou
    # une catégorie que si elle contient au moins un cours visible pour cette
    # personne, à son niveau, et correspondant à la recherche en cours.
    comptes_matieres = Counter()
    for module in visibles:
        comptes_matieres[module.subject_id] += 1
    subjects = [m for m in subjects if comptes_matieres.get(m.id) or not q]

    modules = visibles
    if cat:
        categories_ids = {c.slug: c.id for c in Category.query.all()}
        if categories_ids.get(cat):
            modules = [m for m in visibles if m.category_id == categories_ids[cat]]
    # Build 1.041.8 — un cache unique : le catalogue appelait module_progress
    # une fois par module (autant de requêtes que de matières).
    terminees = _lecons_terminees(g.user.id)
    progresses = {m.id: module_progress(g.user.id, m, cache=terminees) for m in modules}

    # V2.8 — les catégories suivent la matière choisie : en Histoire-Géographie
    # on ne propose pas « Grammaire ». Sans matière, on montre les catégories
    # des matières actives seulement.
    toutes = Category.query.order_by(Category.order_index, Category.name).all()
    if subject is not None:
        # Catégories de la matière + catégories générales qui contiennent
        # réellement un cours de cette matière (elles étaient visibles avant la V2.8).
        candidates = [
            c for c in toutes
            if c.subject_id == subject.id
            or (c.subject_id is None and any(m.subject_id == subject.id for m in c.modules))
        ]
    else:
        actifs_ids = {m.id for m in subjects}
        candidates = [c for c in toutes
                      if c.subject_id in actifs_ids
                      or (c.subject_id is None and any(m.subject_id in actifs_ids for m in c.modules))]

    # Comptage réel : le nombre de cours visibles s'affiche à côté de chaque
    # sous-catégorie ; une catégorie encore vide reste proposée mais annoncée
    # comme telle (elle n'est jamais supprimée, et ne trouble pas la lecture).
    comptes_categories = Counter(m.category_id for m in visibles)
    categories = candidates
    for categorie in categories:
        categorie.nb_cours = comptes_categories.get(categorie.id, 0)   # affichage seulement

    # Niveau 1 : sans matière choisie, on montre les matières (puis l'élève
    # descend dans une sous-catégorie) ; sinon, on montre directement les
    # sous-catégories de la matière.
    if subject is None and not cat:
        groupes = grouper_par_matiere(modules, subjects)
    else:
        groupes = grouper_par_categorie(modules, candidates)

    return render_template(
        "user/catalog.html",
        modules=modules, progresses=progresses, categories=categories, q=q, cat=cat,
        subjects=subjects, subject=subject, matiere=matiere,
        mon_niveau=student_level(g.user), groupes=groupes,
        comptes_matieres=comptes_matieres, comptes_categories=comptes_categories,
        total_visible=len(modules), total_matieres=len(visibles),
    )


@bp.route("/cours/<slug>")
@login_required
def module_detail(slug: str):
    module = Module.query.filter_by(slug=slug).first_or_404()
    if module.status != "published" and not g.user.is_admin:
        abort(404)
    if not may_study(g.user, module):
        log_audit("access.denied", target=f"module#{module.id}",
                  details=f"niveau du cours = {module.level_label}")
        abort(403)

    prog = module_progress(g.user.id, module)
    exercises = [e for e in module.exercises if e.published]
    best = {}
    for ex in exercises:
        attempt = (
            Attempt.query.filter_by(user_id=g.user.id, exercise_id=ex.id, status="submitted")
            .order_by(Attempt.score.desc())
            .first()
        )
        best[ex.id] = attempt
    return render_template(
        "user/module.html", module=module, module_progress=prog, exercises=exercises, best=best
    )


@bp.route("/cours/<slug>/lecon/<int:lesson_id>")
@login_required
def lesson(slug: str, lesson_id: int):
    module = Module.query.filter_by(slug=slug).first_or_404()
    if not may_study(g.user, module):          # V3.3 : leçon d'un autre niveau
        log_audit("access.denied", target=f"lesson#{lesson_id}",
                  details=f"niveau du cours = {module.level_label}")
        abort(403)
    lesson = db.session.get(Lesson, lesson_id)
    if not lesson or lesson.module_id != module.id:
        abort(404)
    if not lesson.published and not g.user.is_admin:
        abort(404)

    done = LessonProgress.query.filter_by(user_id=g.user.id, lesson_id=lesson.id).first() is not None
    idx = module.lessons.index(lesson)
    prev_lesson = module.lessons[idx - 1] if idx > 0 else None
    next_lesson = module.lessons[idx + 1] if idx + 1 < len(module.lessons) else None

    return render_template(
        "user/lesson.html",
        module=module, lesson=lesson, module_progress=module_progress(g.user.id, module),
        done=done, prev_lesson=prev_lesson, next_lesson=next_lesson,
    )


@bp.route("/cours/<slug>/lecon/<int:lesson_id>/terminer", methods=["POST"])
@login_required
@limite_debit("complete_lesson", 60, 300)
def complete_lesson(slug: str, lesson_id: int):
    module = Module.query.filter_by(slug=slug).first_or_404()
    if not may_study(g.user, module):
        abort(403)
    lesson = db.session.get(Lesson, lesson_id)
    if not lesson or lesson.module_id != module.id:
        abort(404)

    existing = LessonProgress.query.filter_by(user_id=g.user.id, lesson_id=lesson.id).first()
    if not existing:
        db.session.add(LessonProgress(user_id=g.user.id, lesson_id=lesson.id))
        db.session.commit()
        log_audit("lesson.completed", target=f"{module.slug}/{lesson.id}")

    idx = module.lessons.index(lesson)
    if idx + 1 < len(module.lessons):
        flash("Leçon terminée. Continuez votre progression !", "success")
        return redirect(url_for("learning.lesson", slug=module.slug, lesson_id=module.lessons[idx + 1].id))
    flash("Bravo, vous avez terminé ce module !", "success")
    return redirect(url_for("learning.module_detail", slug=module.slug))


# ---------------------------------------------------------------------------
# V2.6 — icônes personnalisées (emoji ou image envoyée), servies depuis la base
# ---------------------------------------------------------------------------
def _icone_response(donnees: bytes, mime: str):
    """Renvoie l'image d'icône avec un cache court (l'icône peut changer)."""
    from flask import make_response

    response = make_response(donnees)
    response.headers["Content-Type"] = mime or "application/octet-stream"
    response.headers["Cache-Control"] = "public, max-age=300"
    response.headers["Content-Length"] = str(len(donnees))
    return response


@bp.route("/icone/matiere/<int:subject_id>")
def subject_icon_file(subject_id: int):
    """Image d'icône d'une matière (publique : visible dans les onglets)."""
    from ..models import Subject

    matiere = db.session.get(Subject, subject_id) or abort(404)
    if not matiere.icon_data:
        abort(404)
    return _icone_response(matiere.icon_data, matiere.icon_mime)


@bp.route("/icone/cours/<int:module_id>")
def module_icon_file(module_id: int):
    """Image d'icône d'un cours."""
    from ..models import Module

    module = db.session.get(Module, module_id) or abort(404)
    if not module.icon_data:
        abort(404)
    return _icone_response(module.icon_data, module.icon_mime)


@bp.route("/ressources")
@login_required
def resources():
    modules = restrict_modules(Module.query.filter_by(status="published"), g.user) \
        .order_by(Module.order_index).all()
    return render_template("user/resources.html", modules=modules)


@bp.route("/fichiers/<path:filename>")
@login_required
def download(filename: str):
    """Téléchargement authentifié : les fichiers ne sont jamais servis publiquement."""
    if "/" in filename or "\\" in filename or filename.startswith("."):
        abort(404)
    resource = Resource.query.filter_by(filename=filename).first()
    if not resource:
        abort(404)
    log_audit("resource.download", target=filename)
    return send_from_directory(
        current_app.config["UPLOAD_FOLDER"], filename, as_attachment=True,
        download_name=resource.title or filename,
    )


# ---------------------------------------------------------------------------
# Exercices
# ---------------------------------------------------------------------------
@bp.route("/exercices")
@login_required
def exercises():
    # Un professeur ne passe pas d'exercice : il les crée et les corrige.
    if g.user.is_admin:
        flash("Espace professeur : les exercices se gèrent dans l'administration.", "info")
        return redirect(url_for("admin.exercises"))
    # V2.5 — les exercices sont classés par matière : onglets TIC,
    # Histoire-Géographie, EPS, Anglais, Philosophie… comme pour les cours.
    matiere = (request.args.get("matiere") or "").strip()
    subjects = Subject.query.filter_by(is_active=True).order_by(Subject.order_index).all()
    subject = None
    query = (
        Exercise.query.join(Module, Exercise.module_id == Module.id, isouter=True)
        .filter(Exercise.published.is_(True), Exercise.kind == "exercise")
    )
    if matiere:
        subject = next((m for m in subjects if m.slug == matiere), None)
        if subject is not None:
            query = query.filter(Module.subject_id == subject.id)
    else:
        actifs = [m.id for m in subjects]
        query = query.filter(db.or_(Module.subject_id.is_(None),
                                    Module.subject_id.in_(actifs)))
    # V3.3 : seuls les exercices des cours du niveau de l'élève
    query = restrict_modules(query, g.user)
    items = query.order_by(Module.subject_id, Exercise.module_id, Exercise.id).all()
    best = {}
    last = {}
    for ex in items:
        submitted = (
            Attempt.query.filter_by(user_id=g.user.id, exercise_id=ex.id, status="submitted")
            .order_by(Attempt.score.desc())
            .all()
        )
        best[ex.id] = submitted[0] if submitted else None
        last[ex.id] = (
            Attempt.query.filter_by(user_id=g.user.id, exercise_id=ex.id)
            .order_by(Attempt.started_at.desc()).first()
        )
    # Nombre d'exercices par matière : affiché dans les onglets.
    compteurs = {}
    requete_compteurs = restrict_modules(
        Exercise.query.join(Module, Exercise.module_id == Module.id, isouter=True),
        g.user).filter(Exercise.published.is_(True), Exercise.kind == "exercise")
    for ex in requete_compteurs.all():
        slug_matiere = ex.module.subject.slug if (ex.module and ex.module.subject) else ""
        compteurs[slug_matiere] = compteurs.get(slug_matiere, 0) + 1

    return render_template("user/exercises.html", exercises=items, best=best, last=last,
                           subjects=subjects, subject=subject, matiere=matiere,
                           compteurs=compteurs)


@bp.route("/exercices/<int:exercise_id>")
@login_required
def exercise_detail(exercise_id: int):
    exercise = db.session.get(Exercise, exercise_id) or abort(404)
    if not exercise.published and not g.user.is_admin:
        abort(404)
    if not may_study(g.user, exercise.module):    # V3.3
        abort(403)
    if exercise.kind == "exam":
        return redirect(url_for("exam.index"))

    attempts = (
        Attempt.query.filter_by(user_id=g.user.id, exercise_id=exercise.id)
        .order_by(Attempt.started_at.desc()).limit(10).all()
    )
    return render_template(
        "user/exercise_detail.html", exercise=exercise, attempts=attempts,
        question_count=len(exercise.questions),
    )


def _create_attempt(exercise: Exercise) -> Attempt:
    attempt = Attempt(
        user_id=g.user.id,
        exercise_id=exercise.id,
        status="in_progress",
        max_score=sum(q.points or 1 for q in exercise.questions),
        last_heartbeat=utcnow(),
    )
    db.session.add(attempt)
    db.session.commit()
    return attempt


@bp.route("/exercices/<int:exercise_id>/commencer", methods=["POST"])
@login_required
@limite_debit("start_exercise", 20, 300)
def start_exercise(exercise_id: int):
    exercise = db.session.get(Exercise, exercise_id) or abort(404)
    if not exercise.published or exercise.kind == "exam":
        abort(404)
    if not may_study(g.user, exercise.module):    # V3.3
        abort(403)
    if not exercise.questions:
        flash("Cet exercice ne contient pas encore de question.", "warning")
        return redirect(url_for("learning.exercise_detail", exercise_id=exercise.id))

    attempt = (
        Attempt.query.filter_by(user_id=g.user.id, exercise_id=exercise.id, status="in_progress")
        .order_by(Attempt.started_at.desc()).first()
    )
    if not attempt:
        attempt = _create_attempt(exercise)
        log_audit("exercise.started", target=f"exercise={exercise.id},attempt={attempt.id}")
    return redirect(url_for("learning.take_exercise", attempt_id=attempt.id))


@bp.route("/exercices/tentative/<int:attempt_id>")
@login_required
def take_exercise(attempt_id: int):
    attempt = db.session.get(Attempt, attempt_id) or abort(404)
    if attempt.user_id != g.user.id and not g.user.is_admin:
        abort(403)
    if attempt.exercise.kind == "exam":
        return redirect(url_for("exam.take_exam", attempt_id=attempt.id))
    if attempt.status != "in_progress":
        return redirect(url_for("learning.result_detail", attempt_id=attempt.id))

    elapsed = int((utcnow() - attempt.started_at).total_seconds())
    remaining = max(0, attempt.exercise.duration_minutes * 60 - elapsed)

    questions = attempt.exercise.questions
    return render_template(
        "user/take_exercise.html", attempt=attempt, exercise=attempt.exercise,
        questions=questions, remaining=remaining,
    )


def grade_attempt(attempt: Attempt, form) -> None:
    """Corrige une tentative côté serveur. Les bonnes réponses ne quittent jamais le serveur avant correction."""
    exercise = attempt.exercise
    score = 0
    max_score = 0
    for question in exercise.questions:
        points = question.points or 1
        max_score += points
        raw = form.get(f"q_{question.id}")
        option_id = int(raw) if raw and str(raw).isdigit() else None
        option = db.session.get(Option, option_id) if option_id else None
        if option and option.question_id != question.id:
            option = None

        correct = bool(option and option.is_correct)
        awarded = points if correct else 0
        score += awarded

        existing = Answer.query.filter_by(attempt_id=attempt.id, question_id=question.id).first()
        if existing:
            existing.option_id = option.id if option else None
            existing.is_correct = correct
            existing.points_awarded = awarded
            existing.answered_at = utcnow()
        else:
            db.session.add(Answer(
                attempt_id=attempt.id, question_id=question.id,
                option_id=option.id if option else None,
                is_correct=correct, points_awarded=awarded,
            ))

    attempt.score = score
    attempt.max_score = max_score
    attempt.status = "submitted"
    attempt.submitted_at = utcnow()
    db.session.commit()


@bp.route("/exercices/tentative/<int:attempt_id>/soumettre", methods=["POST"])
@login_required
@limite_debit("submit_exercise", 30, 300)
def submit_exercise(attempt_id: int):
    attempt = db.session.get(Attempt, attempt_id) or abort(404)
    if attempt.user_id != g.user.id:
        abort(403)
    if attempt.status != "in_progress":
        return redirect(url_for("learning.result_detail", attempt_id=attempt.id))

    grade_attempt(attempt, request.form)
    log_audit("exercise.submitted", target=f"attempt={attempt.id}",
              details=f"score={attempt.score}/{attempt.max_score}")
    flash(f"Exercice corrigé : {attempt.score}/{attempt.max_score} points.", "success")
    return redirect(url_for("learning.result_detail", attempt_id=attempt.id))


@bp.route("/resultats")
@login_required
def results():
    if g.user.is_admin:
        flash("Vos statistiques personnelles d'apprenant sont remplacées par celles de la classe.", "info")
        return redirect(url_for("admin.statistics"))
    attempts = (
        Attempt.query.filter_by(user_id=g.user.id, status="submitted")
        .order_by(Attempt.submitted_at.desc())
        .all()
    )
    average = round(sum(a.percentage for a in attempts) / len(attempts)) if attempts else 0
    passed = sum(1 for a in attempts if a.passed)

    # V2.5 — résultats par matière : moyenne, nombre d'évaluations, réussites.
    par_matiere = []
    index = {}
    for tentative in attempts:
        module = tentative.exercise.module if tentative.exercise else None
        matiere = module.subject if module else None
        cle = matiere.id if matiere else 0
        if cle not in index:
            index[cle] = {
                "subject": matiere,
                "nom": matiere.name if matiere else "Autres évaluations",
                "icone": (matiere.icon if matiere else "clipboard") or "clipboard",
                "notes": [],
                "reussis": 0,
            }
            par_matiere.append(index[cle])
        bloc = index[cle]
        bloc["notes"].append(tentative.percentage)
        if tentative.passed:
            bloc["reussis"] += 1
    for bloc in par_matiere:
        notes = bloc["notes"]
        bloc["moyenne"] = round(sum(notes) / len(notes)) if notes else 0
        bloc["nombre"] = len(notes)

    return render_template(
        "user/results.html", attempts=attempts, average=average, passed=passed,
        par_matiere=par_matiere,
    )


@bp.route("/resultats/<int:attempt_id>")
@login_required
def result_detail(attempt_id: int):
    attempt = db.session.get(Attempt, attempt_id) or abort(404)
    if attempt.user_id != g.user.id and not g.user.is_admin:
        abort(403)
    if attempt.status == "in_progress":
        return redirect(url_for("learning.take_exercise", attempt_id=attempt.id))

    answers = {a.question_id: a for a in attempt.answers}
    return render_template(
        "user/result_detail.html", attempt=attempt, exercise=attempt.exercise, answers=answers
    )
