# -*- coding: utf-8 -*-
"""Administration : utilisateurs, rôles, contenus, surveillance, audit, sauvegardes."""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime, timedelta, timezone

from flask import (
    Blueprint, abort, current_app, flash, g, jsonify, make_response, redirect,
    render_template, request, Response, send_file, session, url_for,
)
from sqlalchemy import func, or_
from sqlalchemy.orm import joinedload

from ..extensions import db
from ..categories_seed import categories_par_matiere, cle_categorie, slug_categorie
from ..icons import UPLOAD_MARKER, clean_emoji, normalize_icon, read_icon_upload
from ..models import (
    Announcement, Answer, Assignment, AssignmentSubmission, Attempt, AuditLog, AuthSession,
    BattleRoom, Category, Exercise,
    Lesson, LessonProgress, Message, Module, Option, PasswordResetRequest, Question, Resource,
    Subject,
    DEFAULT_LEVELS, GENDERS, GROUPS, Setting, User, utcnow,
    ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, ROLE_LABELS,
    STATUS_ACTIVE, STATUS_SUSPENDED, STATUS_DISABLED,
    SCHOOL_LEVELS, LEVEL_ALL_LABEL, de_la_matiere, normalize_level,
)
from ..levels import LEVEL_ALL_LABEL, level_choices, module_level_choices, open_to_all
from ..security.core import (
    admin_required, can_manage_user, generate_password, generate_username, limiter,
    log_audit, password_errors, password_ok, revoke_all_sessions, revoke_session,
    super_admin_required, valid_username,
)
from .. import maintenance
from ..reports import (
    class_overview, mention as mention_for, note20, student_report as build_student_report,
    student_rows,
)
from ..ownership import (
    attempts_for, can_manage_exercise, can_manage_module, exercise_query_for,
    is_professor, module_owner, modules_for, owned_module_ids, owner_label, professors,
    sees_everything,
)
from ..utils import is_safe_url, paginate, save_upload, slugify

bp = Blueprint("admin", __name__, url_prefix="/admin")


# ---------------------------------------------------------------------------
# V3.0 — Portée des cours : un professeur ne voit que les siens
# ---------------------------------------------------------------------------
def _portee():
    """Identifiants des cours visibles (None = tout, pour le fondateur)."""
    return owned_module_ids(g.user)


def _module_or_403(module_id: int) -> Module:
    """Le cours, s'il appartient à cette personne ; 403 sinon."""
    module = db.session.get(Module, module_id) or abort(404)
    if not can_manage_module(g.user, module):
        log_audit("access.denied", target=f"module#{module_id}", details="cours d'un autre professeur")
        abort(403)
    return module


def _matieres_actives() -> list[Subject]:
    """Les matières que le fondateur peut nommer comme rôle d'un professeur."""
    return (
        Subject.query.filter(Subject.is_active.is_(True))
        .order_by(Subject.order_index, Subject.name)
        .all()
    )


def _matiere_professeur(valeur) -> Subject | None:
    """La matière choisie par le fondateur, ou None si elle est inconnue/inactive.

    V3.1 : seule cette valeur (nommée par le super administrateur) définit le
    rôle d'un administrateur. Un identifiant venu d'ailleurs est ignoré.
    """
    identifiant = valeur if isinstance(valeur, int) else None
    if identifiant is None:
        try:
            identifiant = int(str(valeur or "").strip())
        except (TypeError, ValueError):
            return None
    if identifiant <= 0:
        return None
    return db.session.get(Subject, identifiant)


def _confier_les_cours(matiere: Subject, professeur: User) -> int:
    """Confie à ce professeur les cours de sa matière (V3.0 : `modules.created_by`).

    Rien n'est supprimé : les cours changent simplement de responsable. L'action
    est inscrite au journal d'audit.
    """
    cours = Module.query.filter(Module.subject_id == matiere.id).all()
    for module in cours:
        module.created_by = professeur.id
    if cours:
        db.session.commit()
        log_audit("module.owner", target=f"{len(cours)} cours",
                  details=f"matière={matiere.name} · responsable={professeur.username}")
    return len(cours)


def _ma_matiere() -> Subject | None:
    """V3.2 — la matière (le rôle) du professeur connecté ; ``None`` pour le fondateur.

    Un professeur crée ses modules **dans sa matière** : c'est la matière que le
    fondateur lui a nommée en V3.1, jamais un choix libre.
    """
    if sees_everything(g.user) or not is_professor(g.user):
        return None
    return g.user.professor_subject


def _categories_de(matiere: Subject | None) -> list[Category]:
    """Les catégories d'une seule matière (aucune catégorie générale)."""
    if matiere is None:
        return []
    return (
        Category.query.filter(Category.subject_id == matiere.id)
        .order_by(Category.order_index, Category.name)
        .all()
    )


def _categorie_autorisee(valeur, matiere: Subject | None) -> tuple[Category | None, bool]:
    """(catégorie, valide) — ``valide`` est faux si la catégorie est refusée.

    Une catégorie d'une **autre matière** n'est jamais acceptée : le formulaire
    n'en propose pas, et le serveur ne se fie pas au formulaire.
    """
    identifiant = valeur if isinstance(valeur, int) else None
    if identifiant is None:
        try:
            identifiant = int(str(valeur or "").strip())
        except (TypeError, ValueError):
            return None, True
    if identifiant <= 0:
        return None, True
    categorie = db.session.get(Category, identifiant)
    if categorie is None:
        return None, False
    if matiere is not None and categorie.subject_id != matiere.id:
        return None, False
    return categorie, True


def _exercise_or_403(exercise_id: int) -> Exercise:
    """L'exercice, s'il relève des cours de cette personne ; 403 sinon."""
    exercise = db.session.get(Exercise, exercise_id) or abort(404)
    if not can_manage_exercise(g.user, exercise):
        log_audit("access.denied", target=f"exercise#{exercise_id}", details="exercice d'un autre professeur")
        abort(403)
    return exercise


# ---------------------------------------------------------------------------
# Tableau de bord
# ---------------------------------------------------------------------------
@bp.route("/")
@admin_required
def dashboard():
    now = utcnow()
    week_ago = now - timedelta(days=7)

    # Les compteurs de comptes étaient calculés par 4 requêtes séparées (et
    # jusqu'à 13 sur la page rendue) : une seule requête conditionnelle suffit.
    from sqlalchemy import case
    comptes = db.session.query(
        func.count(User.id),
        func.coalesce(func.sum(case((User.status == STATUS_ACTIVE, 1), else_=0)), 0),
        func.coalesce(func.sum(case((User.role.in_([ROLE_ADMIN, ROLE_SUPER_ADMIN]), 1), else_=0)), 0),
        func.coalesce(func.sum(case((User.created_at >= week_ago, 1), else_=0)), 0),
    ).one()

    stats = {
        "users": int(comptes[0] or 0),
        "users_active": int(comptes[1] or 0),
        "admins": int(comptes[2] or 0),
        "new_users_week": int(comptes[3] or 0),
        "modules": Module.query.filter_by(status="published").count(),
        "lessons": Lesson.query.count(),
        "exercises": Exercise.query.filter_by(kind="exercise").count(),
        "exams": Exercise.query.filter_by(kind="exam").count(),
        "attempts": Attempt.query.filter_by(status="submitted").count(),
        "eliminated": Attempt.query.filter_by(status="eliminated").count(),
        "messages": Message.query.filter_by(deleted=False).count(),
        "battles": BattleRoom.query.count(),
    }

    # V3.0 : un professeur ne compte que ses cours
    portee = _portee()
    if portee is not None:
        cours = modules_for(g.user).with_entities(Module.id)
        stats["modules"] = Module.query.filter(Module.id.in_(cours),
                                               Module.status == "published").count()
        stats["lessons"] = Lesson.query.filter(Lesson.module_id.in_(cours)).count()
        stats["exercises"] = exercise_query_for(g.user).filter(Exercise.kind == "exercise").count()
        stats["exams"] = exercise_query_for(g.user).filter(Exercise.kind == "exam").count()
        stats["attempts"] = attempts_for(g.user).filter(Attempt.status == "submitted").count()
        stats["eliminated"] = attempts_for(g.user).filter(Attempt.status == "eliminated").count()

    requete_moyenne = (
        db.session.query(func.avg(Attempt.score * 100.0 / func.nullif(Attempt.max_score, 0)))
        .select_from(Attempt)
        .join(Exercise, Attempt.exercise_id == Exercise.id)
        .filter(Attempt.status == "submitted", Attempt.max_score > 0)
    )
    if portee is not None:
        requete_moyenne = requete_moyenne.filter(Exercise.module_id.in_(portee))
    avg = requete_moyenne.scalar()
    stats["average"] = round(avg) if avg else 0

    from ..presence import counts as presence_counts, device_label, online_sessions, online_users

    voir_en_ligne = presence_counts()
    stats["online"] = voir_en_ligne["online_users"]
    stats["online_sessions"] = voir_en_ligne["online_sessions"]
    stats["idle_sessions"] = voir_en_ligne["idle_sessions"]
    stats["open_sessions"] = voir_en_ligne["open_sessions"]
    stats["devices"] = voir_en_ligne["devices"]
    stats["connections_today"] = voir_en_ligne["connections_today"]
    stats["accounts_today"] = voir_en_ligne["accounts_today"]
    stats["window"] = voir_en_ligne["window"]

    connectes = []
    for personne in online_users(limit=8):
        appareils = sorted({
            device_label(row.user_agent) for row in online_sessions(limit=300)
            if row.user_id == personne.id
        })
        connectes.append({
            "user": personne,
            "device": " · ".join(appareils[:2]) if appareils else "—",
            "devices": len(appareils),
            "last_seen": personne.last_seen_at,
        })

    recent_attempts = (
        attempts_for(g.user).order_by(Attempt.started_at.desc()).limit(8).all()
    )
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    pending_requests = PasswordResetRequest.query.filter_by(status="pending").count()
    pending_battles = BattleRoom.query.filter_by(status="pending").count()

    # Build 1.029.0 — « Copies à corriger ».
    # Un devoir savait compter ses rendus, mais rien ne signalait au professeur
    # les copies qui l'attendent : il devait ouvrir chaque devoir pour le
    # découvrir. On compte les rendus sans note, dans le périmètre du rôle
    # (ses cours pour un professeur, tous les cours pour le fondateur).
    requete_copies = (
        db.session.query(func.count(AssignmentSubmission.id))
        .join(Assignment, AssignmentSubmission.assignment_id == Assignment.id)
        .filter(AssignmentSubmission.score.is_(None))
    )
    if portee is not None:
        requete_copies = requete_copies.filter(Assignment.module_id.in_(portee))
    copies_a_corriger = requete_copies.scalar() or 0

    # Notes individuelles sur 20 (super administrateur uniquement)
    individual_notes = []
    if g.user.is_super_admin:
        individual_notes = student_rows(sort="moyenne")

    # Répartition des apprenants par module (progression moyenne)
    modules = modules_for(g.user).filter_by(status="published").order_by(Module.order_index).all()
    module_stats = []
    total_learners = max(1, User.query.filter_by(role=ROLE_USER).count())

    # Une seule requête pour toutes les progressions (avant : une par module).
    toutes_les_lecons = [l.id for m in modules for l in m.published_lessons]
    progressions = {}
    if toutes_les_lecons:
        for lecon_id, nombre in (
            db.session.query(LessonProgress.lesson_id, func.count(LessonProgress.id))
            .filter(LessonProgress.lesson_id.in_(toutes_les_lecons))
            .group_by(LessonProgress.lesson_id)
        ):
            progressions[lecon_id] = nombre

    for module in modules:
        lesson_ids = [l.id for l in module.published_lessons]
        done = sum(progressions.get(lid, 0) for lid in lesson_ids)
        possible = total_learners * max(1, len(lesson_ids))
        module_stats.append({
            "module": module,
            "percent": min(100, round(done * 100 / possible)) if possible else 0,
        })

    # Une seule requête pour la semaine (avant : un comptage par jour, 7 au total).
    # Le groupement se fait en Python : `CAST(... AS DATE)` ne se comporte pas
    # pareil sur SQLite, PostgreSQL et Oracle, et une semaine de comptes reste
    # une poignée de lignes.
    jours = [(now - timedelta(days=offset)).date() for offset in range(6, -1, -1)]
    debut = jours[0]
    par_jour = {jour: 0 for jour in jours}
    for (quand,) in (
        db.session.query(User.created_at)
        .filter(User.created_at >= debut, User.created_at < now + timedelta(days=1))
    ):
        if quand is not None:
            par_jour[quand.date()] = par_jour.get(quand.date(), 0) + 1
    signups = [
        {"label": day.strftime("%d/%m"), "value": par_jour.get(day, 0)}
        for day in jours
    ]
    max_signup = max([s["value"] for s in signups] + [1])

    return render_template(
        "admin/dashboard.html",
        stats=stats, recent_attempts=recent_attempts, recent_users=recent_users,
        pending_requests=pending_requests, pending_battles=pending_battles,
        module_stats=module_stats, signups=signups, max_signup=max_signup,
        individual_notes=individual_notes, note20=note20, mention_for=mention_for,
        connectes=connectes, mes_cours=not sees_everything(g.user),
        nombre_cours=len(modules), copies_a_corriger=copies_a_corriger,
    )


@bp.route("/roles")
@super_admin_required
def roles():
    counts = {
        role: User.query.filter_by(role=role).count() for role in (ROLE_SUPER_ADMIN, ROLE_ADMIN, ROLE_USER)
    }
    return render_template("admin/roles.html", counts=counts)


# ---------------------------------------------------------------------------
# Groupes de classe : le super administrateur choisit le numéro qu'il veut
# ---------------------------------------------------------------------------
MAX_GROUP = 99


def parse_group(raw: str) -> tuple[int | None, str | None]:
    """Convertit la saisie du groupe. Le super administrateur peut créer
    n'importe quel numéro (4, 5, 12…), pas seulement 1, 2 ou 3.

    Retourne (valeur, message d'erreur)."""
    raw = (raw or "").strip()
    if not raw:
        return None, None
    if not raw.isdigit():
        return None, "Le groupe doit être un nombre (1, 2, 3… jusqu'à %d)." % MAX_GROUP
    value = int(raw)
    if not 1 <= value <= MAX_GROUP:
        return None, f"Le groupe doit être compris entre 1 et {MAX_GROUP}."
    return value, None


def known_groups() -> list[int]:
    """Tous les groupes réellement utilisés, complétés par 1, 2 et 3."""
    rows = (db.session.query(User.class_group)
            .filter(User.class_group.isnot(None)).distinct().all())
    values = {int(row[0]) for row in rows if row[0]}
    values.update(GROUPS)
    return sorted(values)


# ---------------------------------------------------------------------------
# Utilisateurs
# ---------------------------------------------------------------------------
@bp.route("/utilisateurs")
@admin_required
def users():
    q = (request.args.get("q") or "").strip()
    role = request.args.get("role") or ""
    status = request.args.get("status") or ""
    level = (request.args.get("niveau") or "").strip()
    group = request.args.get("groupe", type=int)
    sort = request.args.get("sort") or "recent"
    page = request.args.get("page", type=int) or 1

    query = User.query
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(or_(
            func.lower(User.username).like(like),
            func.lower(User.full_name).like(like),
            func.lower(func.coalesce(User.email, "")).like(like),
        ))
    if role in (ROLE_SUPER_ADMIN, ROLE_ADMIN, ROLE_USER):
        query = query.filter(User.role == role)
    if status in (STATUS_ACTIVE, STATUS_SUSPENDED, STATUS_DISABLED):
        query = query.filter(User.status == status)
    if level:
        query = query.filter(User.study_level == level)
    if group and 1 <= group <= MAX_GROUP:
        query = query.filter(User.class_group == group)

    ordering = {
        "recent": User.created_at.desc(),
        "oldest": User.created_at.asc(),
        "name": User.full_name.asc(),
        "login": User.last_login_at.desc().nullslast(),
        "numero": User.class_number.asc().nullslast(),
    }.get(sort, User.created_at.desc())

    pagination = paginate(query.order_by(ordering), page, per_page=15)
    levels = [row[0] for row in db.session.query(User.study_level)
              .filter(User.study_level.isnot(None), User.study_level != "")
              .distinct().order_by(User.study_level).all()]
    return render_template(
        "admin/users.html", pagination=pagination, users=pagination.items,
        q=q, role=role, status=status, sort=sort, level=level, group=group,
        levels=levels or list(SCHOOL_LEVELS), groups=known_groups(),
        role_labels=ROLE_LABELS,
    )


def _read_user_form(user: User | None):
    """Valide et applique les champs du formulaire. Retourne (ok, message, utilisateur)."""
    full_name = (request.form.get("full_name") or "").strip()[:160]
    username = (request.form.get("username") or "").strip()
    email = (request.form.get("email") or "").strip().lower()[:190]
    role = request.form.get("role") or ROLE_USER
    status = request.form.get("status") or STATUS_ACTIVE
    bio = (request.form.get("bio") or "").strip()[:1000]

    # ---- dossier scolaire de l'élève ----
    last_name = (request.form.get("last_name") or "").strip()[:80]
    first_name = (request.form.get("first_name") or "").strip()[:80]
    pseudo = (request.form.get("pseudo") or "").strip()[:64]
    # V3.3 : le niveau scolaire vient d'une liste fermée (6ème → Terminale).
    # Une valeur ancienne déjà enregistrée est conservée telle quelle : on ne
    # supprime aucune donnée sans que l'administrateur l'ait choisi.
    niveau_saisi = (request.form.get("study_level") or "").strip()[:60]
    study_level = normalize_level(niveau_saisi)
    if not study_level and niveau_saisi and user is not None \
            and niveau_saisi == (user.study_level or ""):
        study_level = niveau_saisi
    gender = (request.form.get("gender") or "").strip().lower()
    group_raw = (request.form.get("class_group") or "").strip()
    number_raw = (request.form.get("class_number") or "").strip()

    if not full_name and (last_name or first_name):
        full_name = f"{last_name} {first_name}".strip()[:160]

    if len(full_name) < 2:
        return False, "Le nom complet est obligatoire (2 caractères minimum).", user
    # Le groupe est réservé au super administrateur : un admin ne peut pas le changer
    if not g.user.is_super_admin:
        group_raw = str(user.class_group) if (user and user.class_group) else ""

    if gender not in ("", "garcon", "fille"):
        return False, "Sexe invalide : choisissez Garçon ou Fille.", user
    group_value, group_error = parse_group(group_raw)
    if group_error:
        return False, group_error, user
    if number_raw and not (number_raw.isdigit() and 1 <= int(number_raw) <= 999):
        return False, "Le numéro en classe doit être un nombre entre 1 et 999.", user
    if role not in (ROLE_SUPER_ADMIN, ROLE_ADMIN, ROLE_USER):
        return False, "Rôle invalide.", user
    if status not in (STATUS_ACTIVE, STATUS_SUSPENDED, STATUS_DISABLED):
        return False, "Statut invalide.", user

    # Un ADMIN ne peut pas créer ni promouvoir des comptes privilégiés
    if not g.user.is_super_admin and role != ROLE_USER:
        return False, "Seul le super administrateur peut attribuer un rôle administrateur.", user
    if user and user.role == ROLE_SUPER_ADMIN and not g.user.is_super_admin:
        return False, "Action réservée au super administrateur.", user

    if user is None:
        if not username:
            username = generate_username(full_name)
        if not valid_username(username):
            return False, "Identifiant invalide : 3 à 32 caractères (lettres, chiffres, . _ -).", user
        if User.query.filter(func.lower(User.username) == username.lower()).first():
            return False, "Cet identifiant est déjà utilisé.", user

    # ---- renommage de l'identifiant : super administrateur seulement ----
    # Le nom d'utilisateur est ce que la personne tape pour se connecter. Seul
    # le fondateur peut le changer, et le changement est journalisé (l'ancien
    # identifiant reste lisible dans l'historique du compte).
    if user is not None:
        nouveau = (username or "").strip().lower()
        ancien = (user.username or "").lower()
        if nouveau and nouveau != ancien:
            if not g.user.is_super_admin:
                # Les autres rôles ne peuvent pas le modifier : on ignore
                # simplement la valeur reçue, sans bloquer le reste du formulaire.
                pass
            elif not valid_username(nouveau):
                return False, "Identifiant invalide : 3 à 32 caractères (lettres, chiffres, . _ -).", user
            else:
                clash = User.query.filter(func.lower(User.username) == nouveau)
                if user.id:
                    clash = clash.filter(User.id != user.id)
                if clash.first():
                    return False, "Cet identifiant est déjà utilisé.", user
                user.username = nouveau
                user._tic_ancien_username = ancien      # transmis au journal d'audit

    if email and ("@" not in email or "." not in email.split("@")[-1]):
        return False, "Adresse e-mail invalide.", user
    if email:
        clash = User.query.filter(func.lower(User.email) == email)
        if user:
            clash = clash.filter(User.id != user.id)
        if clash.first():
            return False, "Cette adresse e-mail est déjà utilisée.", user

    # V3.1 — la matière (rôle) d'un administrateur est nommée par le fondateur
    matiere = None
    matiere_erreur = ""
    if role in (ROLE_ADMIN, ROLE_SUPER_ADMIN):
        brut = (request.form.get("professor_subject_id") or "").strip()
        if brut:
            matiere = _matiere_professeur(brut)
            if matiere is None:
                matiere_erreur = "Matière inconnue : choisissez-la dans la liste."
        if g.user.is_super_admin:
            if matiere_erreur:
                return False, matiere_erreur, user
            if role == ROLE_ADMIN and matiere is None and user is None:
                return False, ("Nommez la matière de ce professeur : un administrateur sans "
                               "rôle (matière) ne peut pas être créé."), user
        else:
            matiere = user.professor_subject if user else None

    if user is None:
        user = User(username=username.lower(), full_name=full_name, role=role, status=status)
        db.session.add(user)
    user.full_name = full_name
    user.email = email or None
    user.role = role
    user.status = status
    user.bio = bio
    user.last_name = last_name
    user.first_name = first_name
    user.pseudo = pseudo
    user.study_level = study_level
    user.gender = gender
    user.class_group = group_value
    user.class_number = int(number_raw) if number_raw else None
    # V3.1 : la matière ne change que si le fondateur l'a explicitement envoyée ;
    # un élève (ou un non-fondateur) ne peut ni la poser ni la modifier.
    if g.user.is_super_admin:
        if role in (ROLE_ADMIN, ROLE_SUPER_ADMIN) and matiere is not None:
            user.professor_subject_id = matiere.id
    else:
        user.professor_subject_id = matiere.id if (matiere and role == ROLE_ADMIN) else None
    if user.id is None or not user.password_hash:
        temp_password = generate_password()
        user.set_password(temp_password)
        user.must_change_password = True
        request._tic_temp_password = temp_password  # transmis une seule fois au template
    return True, "", user


@bp.route("/utilisateurs/nouveau", methods=["GET", "POST"])
@admin_required
def user_new():
    error = None
    created = None
    form = {k: request.form.get(k, "") for k in (
        "full_name", "username", "email", "role", "status", "bio",
        "last_name", "first_name", "pseudo", "study_level", "gender",
        "class_group", "class_number",
    )}

    if request.method == "POST":
        # Mot de passe : généré ou imposé par l'administrateur.
        # Les espaces de bord (ajoutés sans le voir par les claviers mobiles)
        # sont retirés : sinon le mot de passe affiché ne correspond plus à
        # celui réellement enregistré.
        brut = request.form.get("password") or ""
        requested_password = brut.strip()
        espaces_retires = bool(brut) and brut != requested_password
        if requested_password and not password_ok(requested_password):
            error = ("Le compte n'a pas été créé : mot de passe trop faible ("
                     + ", ".join(password_errors(requested_password)) + ").")
        else:
            ok, message, user = _read_user_form(None)
            if not ok:
                db.session.rollback()
                error = message
            else:
                if requested_password:
                    user.set_password(requested_password)
                    user.must_change_password = request.form.get("must_change") == "1"
                temp = getattr(request, "_tic_temp_password", None)
                db.session.commit()
                log_audit("user.created", target=user.username, details=f"rôle={user.role}")
                created = {
                    "username": user.username,
                    "password": requested_password or temp,
                    "full_name": user.full_name,
                    "role": user.role,
                    "espaces_retires": espaces_retires,
                }

    return render_template(
        "admin/user_form.html", mode="create", user=None, error=error, form=form,
        created=created, levels=level_choices(""), genders=GENDERS, groups=known_groups(),
        subjects=_matieres_actives(),
        matiere_choisie=request.form.get("professor_subject_id", ""),
    )


@bp.route("/utilisateurs/<int:user_id>")
@admin_required
def user_detail(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    attempts = (
        Attempt.query.filter_by(user_id=user.id).order_by(Attempt.started_at.desc()).limit(10).all()
    )
    sessions = (
        AuthSession.query.filter_by(user_id=user.id)
        .order_by(AuthSession.created_at.desc()).limit(10).all()
    )
    lessons_done = LessonProgress.query.filter_by(user_id=user.id).count()
    return render_template(
        "admin/user_detail.html", user=user, attempts=attempts,
        sessions=sessions, lessons_done=lessons_done, temp_password=None,
        groups=known_groups(), school_levels=list(SCHOOL_LEVELS),
    )


@bp.route("/utilisateurs/<int:user_id>/modifier", methods=["GET", "POST"])
@admin_required
def user_edit(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)

    error = None
    if request.method == "POST":
        ok, message, _ = _read_user_form(user)
        if not ok:
            db.session.rollback()
            error = message
        else:
            ancien_identifiant = getattr(user, "_tic_ancien_username", None)
            db.session.commit()
            if ancien_identifiant:
                log_audit("user.renamed", target=user.username,
                          details=f"ancien identifiant : {ancien_identifiant}")
            log_audit("user.updated", target=user.username, details=f"rôle={user.role}, statut={user.status}")
            flash("Utilisateur mis à jour.", "success")
            return redirect(url_for("admin.user_detail", user_id=user.id))

    return render_template(
        "admin/user_form.html", mode="edit", user=user, error=error,
        form={k: (getattr(user, k) if getattr(user, k) is not None else "")
              for k in ("full_name", "username", "email", "role", "status", "bio",
                        "last_name", "first_name", "pseudo", "study_level", "gender",
                        "class_group", "class_number")},
        levels=level_choices(getattr(user, "study_level", "") or ""), genders=GENDERS,
        groups=known_groups(), created=None,
        subjects=_matieres_actives(),
        matiere_choisie=str(user.professor_subject_id or ""),
    )


# ---------------------------------------------------------------------------
# V3.3 — Les niveaux des élèves (6ème → Terminale) : qui voit quels cours
# ---------------------------------------------------------------------------
@bp.route("/niveaux")
@admin_required
def levels():
    """Écran « Niveaux » : répartir les élèves dans les niveaux scolaires.

    Le niveau décide des cours qu'un élève peut ouvrir. Le **super
    administrateur** et les **administrateurs** (professeurs) sont responsables
    de le renseigner : ici, un élève à la fois ou plusieurs d'un coup.
    """
    niveau_filtre = (request.args.get("niveau") or "").strip()
    q = (request.args.get("q") or "").strip()

    eleves = User.query.filter(User.role == ROLE_USER).order_by(
        User.study_level, User.full_name, User.username).all()
    if q:
        like = f"%{q.lower()}%"
        eleves = [e for e in eleves
                  if like.strip("%") in (e.full_name or "").lower()
                  or like.strip("%") in (e.username or "").lower()]
    sans_niveau = [e for e in eleves if normalize_level(e.study_level) == ""]
    if niveau_filtre == "sans":
        liste = sans_niveau
    elif niveau_filtre:
        liste = [e for e in eleves if normalize_level(e.study_level) == niveau_filtre]
    else:
        liste = eleves

    # Combien de cours chaque niveau ouvre, pour rendre l'écran parlant.
    cours_par_niveau = {}
    for niveau in SCHOOL_LEVELS:
        cours_par_niveau[niveau] = Module.query.filter_by(status="published", level=niveau).count()
    # « Tous niveaux » : cours sans niveau **ou** d'un ancien niveau (héritage V3.3)
    cours_ouverts_a_tous = Module.query.filter(
        Module.status == "published", db.or_(*open_to_all())).count()

    return render_template(
        "admin/levels.html",
        eleves=liste, total_eleves=len(eleves), sans_niveau=len(sans_niveau),
        niveaux=list(SCHOOL_LEVELS), niveau_filtre=niveau_filtre, q=q,
        cours_par_niveau=cours_par_niveau, cours_ouverts_a_tous=cours_ouverts_a_tous,
        repartition={n: sum(1 for e in eleves if normalize_level(e.study_level) == n)
                     for n in SCHOOL_LEVELS},
    )


@bp.route("/niveaux/affecter", methods=["POST"])
@admin_required
def levels_assign():
    """Affecte un niveau à un élève, ou à plusieurs d'un coup (V3.3)."""
    niveau = normalize_level(request.form.get("level"))
    if not niveau:
        flash("Choisissez un niveau entre la 6ème et la Terminale.", "danger")
        return redirect(url_for("admin.levels"))

    identifiants = request.form.getlist("user_ids")
    unique = request.form.get("user_id")
    if unique and unique not in identifiants:
        identifiants.append(unique)

    modifies = 0
    for valeur in identifiants[:500]:                 # garde-fou : 500 élèves à la fois
        try:
            user_id = int(valeur)
        except (TypeError, ValueError):
            continue
        eleve = db.session.get(User, user_id)
        if eleve is None or eleve.role != ROLE_USER:
            continue
        if not can_manage_user(g.user, eleve):
            continue
        eleve.study_level = niveau
        modifies += 1
    if modifies:
        db.session.commit()
        log_audit("users.level_assigned", target=f"{modifies} élève(s)", details=f"niveau={niveau}")
        flash(f"{modifies} élève(s) placé(s) en {niveau}. Ils voient désormais les cours de ce niveau.",
              "success")
    else:
        flash("Aucun élève à mettre à jour : cochez au moins une personne.", "warning")
    return redirect(url_for("admin.levels", niveau=request.form.get("retour_niveau") or ""))


@bp.route("/utilisateurs/<int:user_id>/classe", methods=["POST"])
@admin_required
def user_class(user_id: int):
    """Modification rapide du groupe / niveau / numéro depuis la fiche élève."""
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)

    group_raw = (request.form.get("class_group") or "").strip()
    number_raw = (request.form.get("class_number") or "").strip()
    niveau_saisi = (request.form.get("study_level") or "").strip()[:60]
    level = normalize_level(niveau_saisi)
    if not level and niveau_saisi and niveau_saisi == (user.study_level or ""):
        level = niveau_saisi          # ancienne valeur conservée

    if not g.user.is_super_admin:
        # l'administrateur peut ajuster le numéro et le niveau, pas le groupe
        group_raw = str(user.class_group) if user.class_group else ""

    group_value, group_error = parse_group(group_raw)
    if group_error:
        flash(group_error, "danger")
        return redirect(url_for("admin.user_detail", user_id=user.id))
    if number_raw and not (number_raw.isdigit() and 1 <= int(number_raw) <= 999):
        flash("Le numéro en classe doit être un nombre entre 1 et 999.", "danger")
        return redirect(url_for("admin.user_detail", user_id=user.id))

    user.class_group = group_value
    user.class_number = int(number_raw) if number_raw else None
    user.study_level = level
    db.session.commit()
    log_audit("user.class_updated", target=user.username,
              details=f"groupe={user.class_group} numero={user.class_number} niveau={level}")
    flash("Informations de classe mises à jour.", "success")
    return redirect(url_for("admin.user_detail", user_id=user.id))


@bp.route("/utilisateurs/<int:user_id>/statut", methods=["POST"])
@admin_required
def user_status(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)

    action = request.form.get("action")

    # Déverrouillage : après plusieurs fautes de frappe, on libère le compte
    # sans changer son mot de passe.
    if action == "unlock":
        user.failed_attempts = 0
        user.locked_until = None
        db.session.commit()
        log_audit("user.unlocked", target=user.username)
        flash(f"Compte de {user.display_name or user.username} déverrouillé : "
              f"la personne peut se reconnecter tout de suite.", "success")
        return redirect(url_for("admin.user_detail", user_id=user.id))

    mapping = {
        "suspend": (STATUS_SUSPENDED, "Compte suspendu."),
        "activate": (STATUS_ACTIVE, "Compte réactivé."),
        "disable": (STATUS_DISABLED, "Compte désactivé."),
    }
    if action not in mapping:
        abort(400)

    new_status, message = mapping[action]
    if user.id == g.user.id and action != "activate":
        flash("Vous ne pouvez pas désactiver votre propre compte.", "danger")
        return redirect(url_for("admin.user_detail", user_id=user.id))

    user.status = new_status
    db.session.commit()
    if new_status != STATUS_ACTIVE:
        revoke_all_sessions(user)
    log_audit(f"user.{action}", target=user.username)

    from ..notifications import notify
    if action == "activate":
        notify(user.id, "compte", "Votre compte est de nouveau actif",
               "Vous pouvez vous reconnecter avec vos identifiants habituels.",
               url_for("public.index") + "#connexion", actor=g.user, icon="check-circle")
    elif action == "suspend":
        notify(user.id, "compte", "Votre compte a été suspendu",
               "Contactez l'administration pour en connaître la raison.",
               url_for("public.about"), actor=g.user, icon="ban")
    flash(message, "success")
    return redirect(url_for("admin.user_detail", user_id=user.id))


@bp.route("/utilisateurs/<int:user_id>/reinitialiser", methods=["POST"])
@admin_required
def user_reset_password(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)

    temp = generate_password()
    user.set_password(temp)
    user.must_change_password = True
    user.failed_attempts = 0
    user.locked_until = None
    db.session.commit()
    revoke_all_sessions(user)
    log_audit("user.password_reset", target=user.username)

    from ..notifications import notify
    notify(
        user.id, "compte", "Votre mot de passe a été réinitialisé",
        "L'administration vous a communiqué un mot de passe temporaire. "
        "Vous devrez le changer à votre prochaine connexion.",
        url_for("auth.change_password"), actor=g.user, icon="key",
        dedupe_hours=0,
    )

    attempts = Attempt.query.filter_by(user_id=user.id).order_by(Attempt.started_at.desc()).limit(10).all()
    sessions = AuthSession.query.filter_by(user_id=user.id).order_by(AuthSession.created_at.desc()).limit(10).all()
    lessons_done = LessonProgress.query.filter_by(user_id=user.id).count()
    return render_template(
        "admin/user_detail.html", user=user, attempts=attempts, sessions=sessions, groups=known_groups(),
        lessons_done=lessons_done, temp_password=temp, school_levels=list(SCHOOL_LEVELS),
    )


@bp.route("/utilisateurs/<int:user_id>/revoquer-sessions", methods=["POST"])
@admin_required
def user_revoke_sessions(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)
    # Si l'administrateur agit sur son propre compte, sa session courante est
    # préservée : il ne se déconnecte pas lui-même par mégarde.
    count = revoke_all_sessions(user, except_current=(user.id == g.user.id))
    log_audit("user.sessions_revoked", target=user.username, details=f"{count} session(s)")
    flash(f"{count} session(s) révoquée(s).", "success")
    return redirect(url_for("admin.user_detail", user_id=user.id))


@bp.route("/utilisateurs/<int:user_id>/supprimer", methods=["POST"])
@admin_required
def user_delete(user_id: int):
    user = db.session.get(User, user_id) or abort(404)
    if not can_manage_user(g.user, user):
        abort(403)
    if user.id == g.user.id:
        abort(403)
    if request.form.get("confirm") != user.username:
        flash("La confirmation a échoué : saisissez exactement l'identifiant pour supprimer.", "danger")
        return redirect(url_for("admin.user_detail", user_id=user.id))

    username = user.username
    # Politique de conservation : anonymisation des traces d'audit, suppression des données personnelles
    AuditLog.query.filter_by(actor_id=user.id).update({"actor_id": None})
    Message.query.filter_by(sender_id=user.id).update({"body": "[message supprimé]", "deleted": True})
    db.session.delete(user)
    db.session.commit()
    log_audit("user.deleted", target=username, details="suppression définitive (RGPD)")
    flash(f"Le compte « {username} » a été supprimé.", "success")
    return redirect(url_for("admin.users"))


@bp.route("/utilisateurs/export.csv")
@admin_required
def users_export():
    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")
    writer.writerow(["identifiant", "nom_complet", "nom", "prenom", "pseudo",
                     "numero_classe", "niveau_etude", "sexe", "groupe",
                     "email", "role", "statut",
                     "cree_le", "derniere_connexion", "mot_de_passe_a_changer"])
    for user in User.query.order_by(User.created_at).all():
        writer.writerow([
            user.username, user.full_name, user.last_name or "", user.first_name or "",
            user.pseudo or "", user.class_number or "", user.study_level or "",
            user.gender_label, user.group_label,
            user.email or "", user.role, user.status,
            user.created_at.strftime("%Y-%m-%d %H:%M"), 
            user.last_login_at.strftime("%Y-%m-%d %H:%M") if user.last_login_at else "",
            "oui" if user.must_change_password else "non",
        ])
    log_audit("users.exported")
    return Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=utilisateurs-ticmaster.csv"},
    )


# ---------------------------------------------------------------------------
# Contenus : modules, leçons, ressources
# ---------------------------------------------------------------------------
@bp.route("/modules")
@admin_required
def modules():
    q = (request.args.get("q") or "").strip()
    status = request.args.get("status") or ""
    query = modules_for(g.user)                     # V3.0 : ses cours seulement
    if q:
        query = query.filter(func.lower(Module.title).like(f"%{q.lower()}%"))
    if status in ("draft", "published", "archived"):
        query = query.filter(Module.status == status)
    items = query.order_by(Module.order_index).all()

    # V3.2 : le professeur ne travaille que dans sa matière — le formulaire ne
    # propose donc que cette matière et ses catégories.
    ma_matiere = _ma_matiere()
    if ma_matiere is not None:
        subjects_liste = [ma_matiere]
        groupes = {ma_matiere.id: _categories_de(ma_matiere)}
    else:
        subjects_liste = Subject.query.order_by(Subject.order_index).all()
        groupes = categories_par_matiere()

    return render_template(
        "admin/modules.html", modules=items, q=q, status=status,
        categories=Category.query.order_by(Category.order_index).all(),
        subjects=subjects_liste,
        categories_matieres=groupes,
        ma_matiere=ma_matiere,
        role_a_nommer=is_professor(g.user) and ma_matiere is None,
        mes_cours=not sees_everything(g.user), owner_label=owner_label,
    )


@bp.route("/modules/nouveau", methods=["POST"])
@admin_required
def module_new():
    title = (request.form.get("title") or "").strip()[:190]
    if len(title) < 3:
        flash("Le titre du module est obligatoire.", "danger")
        return redirect(url_for("admin.modules"))

    # V3.2 : la matière d'un module est le rôle du professeur qui le crée.
    ma_matiere = _ma_matiere()
    if sees_everything(g.user):
        matiere = db.session.get(Subject, request.form.get("subject_id", type=int) or 0)
    else:
        matiere = ma_matiere
        if matiere is None:
            flash("Votre rôle (matière) n'a pas encore été nommé par le fondateur : "
                  "demandez-lui de nommer votre matière avant de créer un module.", "danger")
            return redirect(url_for("admin.modules"))

    categorie, categorie_ok = _categorie_autorisee(request.form.get("category_id"), ma_matiere)
    if not categorie_ok:
        flash(f"Cette catégorie n'appartient pas à la matière de votre rôle "
              f"({ma_matiere.name}) : choisissez une catégorie de cette matière.", "danger")
        return redirect(url_for("admin.modules"))

    module = Module(
        title=title,
        slug=slugify(title),
        summary=(request.form.get("summary") or "").strip()[:500],
        category_id=categorie.id if categorie else None,
        subject_id=(matiere.id if matiere else None),
        order_index=request.form.get("order_index", type=int) or (Module.query.count() + 1),
        icon=(request.form.get("icon") or "book-open")[:40],
        level=normalize_level(request.form.get("level"))[:20],
        created_by=g.user.id,
    )
    db.session.add(module)
    db.session.commit()
    log_audit("module.created", target=module.slug)
    flash("Module créé. Ajoutez maintenant vos leçons.", "success")
    return redirect(url_for("admin.module_edit", module_id=module.id))


@bp.route("/modules/<int:module_id>/modifier", methods=["GET", "POST"])
@admin_required
def module_edit(module_id: int):
    module = _module_or_403(module_id)              # V3.0 : le sien uniquement
    error = None

    if request.method == "POST":
        title = (request.form.get("title") or "").strip()[:190]
        if len(title) < 3:
            error = "Le titre du module est obligatoire."
        else:
            module.title = title
            module.summary = (request.form.get("summary") or "").strip()[:500]
            module.description = (request.form.get("description") or "").strip()
            # V2.6 : icône du cours modifiable (sprite, emoji ou image envoyée)
            module.icon = normalize_icon(request.form.get("icon"), "book-open")[:40]
            icone_data, icone_mime, erreur_icone = read_icon_upload(request.files.get("icon_file"))
            if erreur_icone:
                error = erreur_icone
            elif icone_data:
                module.icon = UPLOAD_MARKER
                module.icon_data = icone_data
                module.icon_mime = icone_mime
            elif request.form.get("icon_reset") == "1":
                module.icon_data = None
                module.icon_mime = ""
            # V3.3 : le niveau du cours est un niveau scolaire (6ème → Terminale) ;
            # une valeur vide veut dire « tous les niveaux ». Un ancien niveau déjà
            # enregistré n'est remplacé que si l'administrateur en choisit un autre.
            niveau_cours = (request.form.get("level") or "").strip()[:20]
            module.level = (normalize_level(niveau_cours)
                            or (niveau_cours if niveau_cours == (module.level or "") else ""))
            module.status = request.form.get("status") if request.form.get("status") in ("draft", "published", "archived") else module.status
            module.order_index = request.form.get("order_index", type=int) or module.order_index
            module.estimated_minutes = request.form.get("estimated_minutes", type=int) or module.estimated_minutes
            # V3.2 : un professeur ne change pas la matière de son cours (elle est
            # son rôle) et ne peut y ranger qu'une catégorie de cette matière.
            ma_matiere = _ma_matiere()
            if ma_matiere is not None or not sees_everything(g.user):
                if module.subject_id is None and ma_matiere is not None:
                    module.subject_id = ma_matiere.id      # un cours orphelin rejoint la matière
                categorie, categorie_ok = _categorie_autorisee(
                    request.form.get("category_id"), module.subject or ma_matiere)
                if not categorie_ok:
                    error = ("Cette catégorie n'appartient pas à la matière de votre cours : "
                             "choisissez une catégorie de cette matière.")
                else:
                    module.category_id = categorie.id if categorie else None
            else:
                category_id = request.form.get("category_id", type=int)
                module.category_id = category_id or None
                module.subject_id = request.form.get("subject_id", type=int) or None

            if "image" in request.files and request.files["image"].filename:
                stored, original, size = save_upload(request.files["image"])
                if stored:
                    module.image_url = f"/fichiers/{stored}"
                else:
                    error = "Image refusée : format non autorisé."

            # V3.0 : le fondateur confie le cours à un professeur
            if not error and sees_everything(g.user):
                nouveau = request.form.get("owner_id", type=int)
                if nouveau and nouveau != module.created_by:
                    responsable = db.session.get(User, nouveau)
                    if responsable is not None and responsable.role in (ROLE_ADMIN, ROLE_SUPER_ADMIN):
                        module.created_by = responsable.id
                        log_audit("module.owner", target=module.slug,
                                  details=f"responsable={responsable.username}")

            if not error:
                db.session.commit()
                log_audit("module.updated", target=module.slug)
                flash("Module enregistré.", "success")
                return redirect(url_for("admin.module_edit", module_id=module.id))

    # V3.2 : le professeur ne voit que la matière de son rôle et ses catégories
    ma_matiere = _ma_matiere()
    if ma_matiere is not None:
        matiere_cours = module.subject or ma_matiere
        subjects_liste = [matiere_cours]
        groupes = {matiere_cours.id: _categories_de(matiere_cours)}
    else:
        subjects_liste = Subject.query.order_by(Subject.order_index).all()
        groupes = categories_par_matiere()

    return render_template(
        "admin/module_edit.html", module=module, error=error,
        categories=Category.query.order_by(Category.order_index).all(),
        subjects=subjects_liste,
        categories_matieres=groupes,
        ma_matiere=ma_matiere, matiere_cours=module.subject,
        professeurs=professors(), owner=module_owner(module),
        fondateur=sees_everything(g.user),
    )


@bp.route("/modules/<int:module_id>/statut", methods=["POST"])
@admin_required
def module_status(module_id: int):
    module = _module_or_403(module_id)
    new = request.form.get("status")
    if new in ("draft", "published", "archived"):
        module.status = new
        db.session.commit()
        log_audit("module.status", target=module.slug, details=new)
        flash("Statut du module mis à jour.", "success")
    return redirect(url_for("admin.modules"))


@bp.route("/modules/<int:module_id>/supprimer", methods=["POST"])
@admin_required
def module_delete(module_id: int):
    module = _module_or_403(module_id)
    slug = module.slug
    db.session.delete(module)
    db.session.commit()
    log_audit("module.deleted", target=slug)
    flash("Module supprimé.", "success")
    return redirect(url_for("admin.modules"))


@bp.route("/modules/<int:module_id>/lecons/nouvelle", methods=["POST"])
@admin_required
def lesson_new(module_id: int):
    module = _module_or_403(module_id)
    title = (request.form.get("title") or "").strip()[:190]
    if len(title) < 3:
        flash("Le titre de la leçon est obligatoire.", "danger")
        return redirect(url_for("admin.module_edit", module_id=module.id))

    lesson = Lesson(
        module_id=module.id,
        title=title,
        content=(request.form.get("content") or "").strip(),
        order_index=request.form.get("order_index", type=int) or (len(module.lessons) + 1),
        estimated_minutes=request.form.get("estimated_minutes", type=int) or 10,
        published=request.form.get("published") == "1",
    )
    db.session.add(lesson)
    db.session.commit()
    log_audit("lesson.created", target=f"{module.slug}#{lesson.id}")
    flash("Leçon ajoutée.", "success")
    return redirect(url_for("admin.lesson_edit", lesson_id=lesson.id))


@bp.route("/lecons/<int:lesson_id>/modifier", methods=["GET", "POST"])
@admin_required
def lesson_edit(lesson_id: int):
    lesson = db.session.get(Lesson, lesson_id) or abort(404)
    if not can_manage_module(g.user, lesson.module):
        log_audit("access.denied", target=f"lesson#{lesson_id}", details="leçon d'un autre professeur")
        abort(403)
    error = None

    if request.method == "POST":
        title = (request.form.get("title") or "").strip()[:190]
        if len(title) < 3:
            error = "Le titre est obligatoire."
        else:
            lesson.title = title
            lesson.content = (request.form.get("content") or "").strip()
            lesson.estimated_minutes = request.form.get("estimated_minutes", type=int) or 10
            lesson.order_index = request.form.get("order_index", type=int) or lesson.order_index
            lesson.published = request.form.get("published") == "1"
            lesson.video_url = (request.form.get("video_url") or "").strip()[:400]
            lesson.document_url = (request.form.get("document_url") or "").strip()[:400]

            image = request.files.get("image")
            if image and image.filename:
                stored, _, _ = save_upload(image)
                if stored:
                    lesson.image_url = f"/fichiers/{stored}"
                else:
                    error = "Image refusée : format non autorisé."

            if not error:
                db.session.commit()
                log_audit("lesson.updated", target=f"{lesson.module.slug}#{lesson.id}")
                flash("Leçon enregistrée.", "success")
                return redirect(url_for("admin.lesson_edit", lesson_id=lesson.id))

    return render_template("admin/lesson_edit.html", lesson=lesson, error=error)


@bp.route("/lecons/<int:lesson_id>/supprimer", methods=["POST"])
@admin_required
def lesson_delete(lesson_id: int):
    lesson = db.session.get(Lesson, lesson_id) or abort(404)
    if not can_manage_module(g.user, lesson.module):
        log_audit("access.denied", target=f"lesson#{lesson_id}", details="leçon d'un autre professeur")
        abort(403)
    module_id = lesson.module_id
    db.session.delete(lesson)
    db.session.commit()
    log_audit("lesson.deleted", target=str(lesson_id))
    flash("Leçon supprimée.", "success")
    return redirect(url_for("admin.module_edit", module_id=module_id))


@bp.route("/modules/<int:module_id>/ressources", methods=["POST"])
@admin_required
def resource_new(module_id: int):
    module = _module_or_403(module_id)
    file = request.files.get("file")
    if not file or not file.filename:
        flash("Sélectionnez un fichier.", "danger")
        return redirect(url_for("admin.module_edit", module_id=module.id))

    stored, original, size = save_upload(file)
    if not stored:
        flash("Format de fichier non autorisé.", "danger")
        return redirect(url_for("admin.module_edit", module_id=module.id))

    db.session.add(Resource(
        module_id=module.id,
        title=(request.form.get("title") or original)[:190],
        filename=stored,
        size=size,
    ))
    db.session.commit()
    log_audit("resource.uploaded", target=f"{module.slug}:{original}")
    flash("Ressource ajoutée.", "success")
    return redirect(url_for("admin.module_edit", module_id=module.id))


@bp.route("/ressources/<int:resource_id>/supprimer", methods=["POST"])
@admin_required
def resource_delete(resource_id: int):
    resource = db.session.get(Resource, resource_id) or abort(404)
    if not can_manage_module(g.user, resource.module):
        log_audit("access.denied", target=f"resource#{resource_id}", details="ressource d'un autre professeur")
        abort(403)
    module_id = resource.module_id
    filename = resource.filename
    db.session.delete(resource)
    db.session.commit()

    try:
        from pathlib import Path
        (Path(current_app.config["UPLOAD_FOLDER"]) / filename).unlink(missing_ok=True)
    except Exception:  # pragma: no cover
        pass

    log_audit("resource.deleted", target=filename)
    flash("Ressource supprimée.", "success")
    return redirect(url_for("admin.module_edit", module_id=module_id))


# ---------------------------------------------------------------------------
# Exercices et questions
# ---------------------------------------------------------------------------
@bp.route("/exercices")
@admin_required
def exercises():
    kind = request.args.get("kind") or ""
    query = exercise_query_for(g.user)              # V3.0 : ses exercices seulement
    if kind in ("exercise", "exam"):
        query = query.filter(Exercise.kind == kind)
    items = query.order_by(Exercise.kind, Exercise.id).all()
    return render_template("admin/exercises.html", exercises=items, kind=kind,
                           modules=modules_for(g.user).order_by(Module.order_index).all(),
                           mes_cours=not sees_everything(g.user))


@bp.route("/exercices/nouveau", methods=["POST"])
@admin_required
def exercise_new():
    title = (request.form.get("title") or "").strip()[:190]
    if len(title) < 3:
        flash("Le titre est obligatoire.", "danger")
        return redirect(url_for("admin.exercises"))

    # V3.0 : on ne crée un exercice que dans l'un de ses propres cours
    module_id = request.form.get("module_id", type=int)
    if module_id:
        cours = db.session.get(Module, module_id)
        if cours is None or not can_manage_module(g.user, cours):
            flash("Ce cours n'est pas le vôtre : choisissez l'un de vos cours.", "danger")
            return redirect(url_for("admin.exercises"))

    exercise = Exercise(
        title=title,
        description=(request.form.get("description") or "").strip(),
        module_id=module_id,
        kind="exam" if request.form.get("kind") == "exam" else "exercise",
        term=(request.form.get("term") or "")[:30],
        duration_minutes=request.form.get("duration_minutes", type=int) or 20,
        pass_score=request.form.get("pass_score", type=int) or 50,
        max_tab_violations=1,
        created_by=g.user.id,
    )
    db.session.add(exercise)
    db.session.commit()
    log_audit("exercise.created", target=f"{exercise.kind}#{exercise.id}")
    flash("Exercice créé. Ajoutez maintenant les questions.", "success")
    return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))


@bp.route("/exercices/<int:exercise_id>/modifier", methods=["GET", "POST"])
@admin_required
def exercise_edit(exercise_id: int):
    exercise = _exercise_or_403(exercise_id)        # V3.0 : les siens uniquement
    error = None

    if request.method == "POST":
        title = (request.form.get("title") or "").strip()[:190]
        if len(title) < 3:
            error = "Le titre est obligatoire."
        else:
            exercise.title = title
            exercise.description = (request.form.get("description") or "").strip()
            # V3.0 : impossible de déplacer un exercice vers le cours d'un autre
            nouveau_module = request.form.get("module_id", type=int)
            if nouveau_module:
                cible = db.session.get(Module, nouveau_module)
                if cible is None or not can_manage_module(g.user, cible):
                    abort(403)
            exercise.module_id = nouveau_module
            exercise.kind = "exam" if request.form.get("kind") == "exam" else "exercise"
            exercise.duration_minutes = request.form.get("duration_minutes", type=int) or 20
            exercise.pass_score = request.form.get("pass_score", type=int) or 50
            exercise.published = request.form.get("published") == "1"
            if exercise.kind == "exam":
                exercise.max_tab_violations = 1
            db.session.commit()
            log_audit("exercise.updated", target=f"{exercise.kind}#{exercise.id}")
            flash("Exercice enregistré.", "success")
            return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))

    return render_template(
        "admin/exercise_edit.html", exercise=exercise, error=error,
        modules=modules_for(g.user).order_by(Module.order_index).all(),
    )


@bp.route("/exercices/<int:exercise_id>/supprimer", methods=["POST"])
@admin_required
def exercise_delete(exercise_id: int):
    exercise = _exercise_or_403(exercise_id)
    db.session.delete(exercise)
    db.session.commit()
    log_audit("exercise.deleted", target=str(exercise_id))
    flash("Exercice supprimé.", "success")
    return redirect(url_for("admin.exercises"))


@bp.route("/exercices/<int:exercise_id>/questions", methods=["POST"])
@admin_required
def question_new(exercise_id: int):
    exercise = _exercise_or_403(exercise_id)
    text = (request.form.get("text") or "").strip()
    options = [(request.form.get(f"option_{i}") or "").strip() for i in range(1, 5)]
    correct_index = request.form.get("correct", type=int)

    if len(text) < 5:
        flash("L'énoncé de la question est trop court.", "danger")
        return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))
    if sum(1 for o in options if o) < 2:
        flash("Ajoutez au moins deux propositions.", "danger")
        return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))
    if correct_index is None or not (1 <= correct_index <= 4) or not options[correct_index - 1]:
        flash("Indiquez la bonne réponse.", "danger")
        return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))

    question = Question(
        exercise_id=exercise.id,
        text=text,
        explanation=(request.form.get("explanation") or "").strip(),
        points=max(1, min(10, request.form.get("points", type=int) or 1)),
        order_index=len(exercise.questions) + 1,
    )
    db.session.add(question)
    db.session.flush()
    for i, option_text in enumerate(options, start=1):
        if option_text:
            db.session.add(Option(
                question_id=question.id, text=option_text[:400],
                is_correct=(i == correct_index), order_index=i,
            ))
    db.session.commit()
    log_audit("question.created", target=f"exercise={exercise.id},question={question.id}")
    flash("Question ajoutée.", "success")
    return redirect(url_for("admin.exercise_edit", exercise_id=exercise.id))


@bp.route("/questions/<int:question_id>/modifier", methods=["POST"])
@admin_required
def question_edit(question_id: int):
    question = db.session.get(Question, question_id) or abort(404)
    if not can_manage_exercise(g.user, question.exercise):
        abort(403)
    text = (request.form.get("text") or "").strip()
    if len(text) >= 5:
        question.text = text
        question.explanation = (request.form.get("explanation") or "").strip()
        question.points = max(1, min(10, request.form.get("points", type=int) or 1))

        correct_index = request.form.get("correct", type=int)
        for i, option in enumerate(question.options, start=1):
            option.text = (request.form.get(f"option_{i}") or option.text).strip()[:400]
            if correct_index:
                option.is_correct = (i == correct_index)
        db.session.commit()
        log_audit("question.updated", target=str(question.id))
        flash("Question mise à jour.", "success")
    else:
        flash("Énoncé trop court.", "danger")
    return redirect(url_for("admin.exercise_edit", exercise_id=question.exercise_id))


@bp.route("/questions/<int:question_id>/supprimer", methods=["POST"])
@admin_required
def question_delete(question_id: int):
    question = db.session.get(Question, question_id) or abort(404)
    if not can_manage_exercise(g.user, question.exercise):
        abort(403)
    exercise_id = question.exercise_id
    db.session.delete(question)
    db.session.commit()
    log_audit("question.deleted", target=str(question_id))
    flash("Question supprimée.", "success")
    return redirect(url_for("admin.exercise_edit", exercise_id=exercise_id))


# ---------------------------------------------------------------------------
# Annonces
# ---------------------------------------------------------------------------
def _texte_annonce(valeur: str, limite: int) -> str:
    """Un contenu saisi par l'administration reste du **texte**, jamais du code.

    Le texte normal passe tel quel ; si du balisage est détecté, il est retiré
    avant l'enregistrement (aucune annonce ne peut afficher `<script>`).
    """
    from ..text_safety import clean_text, looks_like_markup

    valeur = (valeur or "").strip()
    if looks_like_markup(valeur):
        return clean_text(valeur, limit=limite)
    return valeur[:limite]


@bp.route("/annonces", methods=["GET", "POST"])
@admin_required
def announcements():
    if request.method == "POST":
        title = _texte_annonce(request.form.get("title"), 190)
        body = _texte_annonce(request.form.get("body"), 4000)
        if len(title) < 3 or len(body) < 3:
            flash("Titre et contenu obligatoires — texte brut attendu "
                  "(le code HTML n'est ni accepté ni affiché).", "danger")
        else:
            announcement = Announcement(
                title=title, body=body, published=request.form.get("published") == "1",
                created_by=g.user.id,
            )
            db.session.add(announcement)
            db.session.commit()
            log_audit("announcement.created", target=str(announcement.id))

            # Notification instantanée à toute la classe (comptes actifs)
            if announcement.published:
                from ..notifications import notify_many
                destinataires = [
                    row.id for row in User.query.filter_by(status=STATUS_ACTIVE).all()
                ]
                envoyees = notify_many(
                    destinataires, "annonce", f"Nouvelle annonce : {title}",
                    body[:160], url_for("user.announcements"), actor=g.user,
                    icon="megaphone",
                    # Une annonce = une notification par personne, jamais deux.
                    dedupe_key=f"annonce:{announcement.id}",
                )
                flash(f"Annonce publiée · {envoyees} personne(s) notifiée(s).", "success")
            else:
                flash("Annonce publiée.", "success")
        return redirect(url_for("admin.announcements"))

    items = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return render_template("admin/announcements.html", announcements=items)


@bp.route("/annonces/<int:announcement_id>/modifier", methods=["POST"])
@admin_required
def announcement_edit(announcement_id: int):
    item = db.session.get(Announcement, announcement_id) or abort(404)
    item.title = _texte_annonce(request.form.get("title") or item.title, 190)
    item.body = _texte_annonce(request.form.get("body") or item.body, 4000)
    item.published = request.form.get("published") == "1"
    db.session.commit()
    log_audit("announcement.updated", target=str(item.id))
    flash("Annonce mise à jour.", "success")
    return redirect(url_for("admin.announcements"))


@bp.route("/annonces/<int:announcement_id>/supprimer", methods=["POST"])
@admin_required
def announcement_delete(announcement_id: int):
    item = db.session.get(Announcement, announcement_id) or abort(404)
    db.session.delete(item)
    # Les notifications de cette annonce n'ont plus d'objet : on les retire
    # pour que personne ne reçoive un lien vers une annonce supprimée.
    from ..models import Notification

    supprimees = Notification.query.filter(
        Notification.dedupe_key == f"annonce:{announcement_id}"
    ).delete(synchronize_session=False)
    db.session.commit()
    log_audit("announcement.deleted", target=str(announcement_id),
              details=f"notifications_retirees={supprimees}")
    flash("Annonce supprimée.", "success")
    return redirect(url_for("admin.announcements"))


# ---------------------------------------------------------------------------
# Surveillance des examens
# ---------------------------------------------------------------------------
@bp.route("/examens")
@admin_required
def exams():
    status = request.args.get("status") or ""
    # V3.0 : seuls les examens des cours de cette personne
    base = attempts_for(g.user).join(Exercise, Attempt.exercise_id == Exercise.id).filter(
        Exercise.kind == "exam")
    query = base
    if status in ("in_progress", "submitted", "eliminated"):
        query = query.filter(Attempt.status == status)
    attempts = query.order_by(Attempt.started_at.desc()).limit(200).all()

    stats = {
        "total": base.count(),
        "eliminated": base.filter(Attempt.status == "eliminated").count(),
        "in_progress": base.filter(Attempt.status == "in_progress").count(),
    }
    return render_template("admin/exams.html", attempts=attempts, status=status, stats=stats,
                           mes_cours=not sees_everything(g.user))


@bp.route("/examens/<int:attempt_id>/reaffecter", methods=["POST"])
@super_admin_required
def exam_reassign(attempt_id: int):
    attempt = db.session.get(Attempt, attempt_id) or abort(404)
    if attempt.exercise.kind != "exam":
        abort(400)

    attempt.status = "in_progress"
    attempt.tab_violations = 0
    attempt.elimination_reason = ""
    attempt.started_at = utcnow()
    attempt.submitted_at = None
    attempt.score = 0
    attempt.max_score = sum(q.points or 1 for q in attempt.exercise.questions)
    attempt.last_heartbeat = utcnow()
    attempt.reset_by = g.user.id
    attempt.reset_at = utcnow()
    for answer in list(attempt.answers):
        db.session.delete(answer)
    db.session.commit()

    log_audit("exam.reassigned", target=f"attempt={attempt.id}", details=f"utilisateur={attempt.user.username}")
    flash(f"Examen réaffecté à {attempt.user.full_name or attempt.user.username}. "
          "La sanction ne concernait que cet apprenant.", "success")
    return redirect(url_for("admin.exams"))


# ---------------------------------------------------------------------------
# Messages des utilisateurs (super admin)
# ---------------------------------------------------------------------------
@bp.route("/messages-utilisateurs")
@super_admin_required
def user_messages():
    q = (request.args.get("q") or "").strip()
    room = request.args.get("room") or ""
    query = Message.query
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(func.lower(Message.body).like(like))
    if room:
        query = query.filter(Message.room == room)
    page = request.args.get("page", type=int) or 1
    pagination = paginate(query.order_by(Message.created_at.desc()), page, per_page=25)

    rooms = [r[0] for r in db.session.query(Message.room).distinct().limit(200).all()]
    return render_template(
        "admin/messages.html", pagination=pagination, messages=pagination.items,
        q=q, room=room, rooms=rooms,
    )


@bp.route("/messages-utilisateurs/<int:message_id>/masquer", methods=["POST"])
@super_admin_required
def message_hide(message_id: int):
    msg = db.session.get(Message, message_id) or abort(404)
    msg.deleted = True
    db.session.commit()
    log_audit("message.hidden", target=str(message_id))
    flash("Message masqué pour tous les utilisateurs.", "success")
    return redirect(url_for("admin.user_messages"))


# ---------------------------------------------------------------------------
# Journal d'audit, sessions, demandes
# ---------------------------------------------------------------------------
@bp.route("/journal")
@super_admin_required
def audit():
    action = request.args.get("action") or ""
    q = (request.args.get("q") or "").strip()
    page = request.args.get("page", type=int) or 1

    query = AuditLog.query
    if action:
        query = query.filter(AuditLog.action == action)
    if q:
        like = f"%{q.lower()}%"
        query = query.filter(or_(
            func.lower(AuditLog.actor_label).like(like),
            func.lower(AuditLog.target).like(like),
            func.lower(AuditLog.details).like(like),
        ))
    pagination = paginate(query.order_by(AuditLog.created_at.desc()), page, per_page=25)
    actions = [a[0] for a in db.session.query(AuditLog.action).distinct().order_by(AuditLog.action).all()]
    return render_template(
        "admin/audit.html", pagination=pagination, logs=pagination.items,
        action=action, q=q, actions=actions,
    )


def _can_revoke_session(actor: User, row: AuthSession, current_id: int | None = None) -> bool:
    """Quelles sessions l'administrateur peut-il fermer ?

    * **jamais la session courante** (on ne se déconnecte pas soi-même d'un clic
      dans une liste : la page « Se déconnecter » existe pour cela) ;
    * jamais la session d'un super administrateur quand on est administrateur ;
    * en revanche, un super administrateur **peut** fermer ses autres sessions
      (son téléphone oublié, un script resté ouvert…) : c'est le cas d'usage
      le plus fréquent.
    """
    if current_id and row.id == current_id:
        return False
    if row.user and row.user.is_super_admin and not actor.is_super_admin:
        return False
    return True


@bp.route("/sessions")
@admin_required
def sessions():
    """Qui est connecté, depuis quel appareil, dans quel état — et actions."""
    from ..presence import counts, online_seconds
    from ..sessions_service import (
        ACTIVITY_FILTERS, DEVICE_FILTERS, STATE_FILTERS, count_stale_sessions,
        list_sessions, maybe_purge,
    )

    nettoyees = maybe_purge()          # au plus une fois par heure
    if nettoyees:
        log_audit("session.purged", details=f"{nettoyees} ligne(s)")

    q = (request.args.get("q") or "").strip()
    appareil = (request.args.get("appareil") or "").strip()
    etat = (request.args.get("etat") or "").strip()
    depuis = (request.args.get("depuis") or "").strip()
    activite = (request.args.get("activite") or "").strip()
    tri = (request.args.get("tri") or "recent").strip()
    try:
        page = int(request.args.get("page") or 1)
    except ValueError:
        page = 1

    courant = getattr(g.get("auth_session"), "id", None)
    # Build 1.029.0 — un professeur surveille SA classe : il ne voit pas les
    # sessions du personnel, et notamment pas celles du fondateur (appareil,
    # adresse IP, activité). Le périmètre suit la règle de révocation déjà
    # écrite plus bas (`_can_revoke_session`) et la place de l'écran dans le
    # menu : « Contrôle du fondateur ».
    eleves_seulement = not g.user.is_super_admin
    resultat = list_sessions(q=q, device=appareil, state=etat, since=depuis,
                             activity=activite, sort=tri, page=page,
                             per_page=40, current_id=courant,
                             eleves_seulement=eleves_seulement)

    for fiche in resultat["items"]:
        fiche["can_revoke"] = (_can_revoke_session(g.user, fiche["row"], courant)
                               and fiche["state"] in ("online", "idle"))

    from ..settings_service import session_retention_days, session_retention_label
    return render_template(
        "admin/sessions.html",
        sessions=resultat["items"],
        total=resultat["total"], page=resultat["page"], pages=resultat["pages"],
        scanned=resultat["scanned"], truncated=resultat["truncated"],
        counts=counts(eleves_seulement=eleves_seulement), window=online_seconds(),
        q=q, appareil=appareil, etat=etat, depuis=depuis, activite=activite, tri=tri,
        device_filters=DEVICE_FILTERS, state_filters=STATE_FILTERS,
        activity_filters=ACTIVITY_FILTERS,
        retention_days=session_retention_days(),
        retention_label=session_retention_label(),
        a_nettoyer=count_stale_sessions(),
    )


@bp.route("/sessions/<int:session_id>/revoquer", methods=["POST"])
@admin_required
def session_revoke(session_id: int):
    row = db.session.get(AuthSession, session_id) or abort(404)
    courant = getattr(g.get("auth_session"), "id", None)
    if not _can_revoke_session(g.user, row, courant):
        abort(403)
    revoke_session(row)
    db.session.commit()
    log_audit("session.revoked", target=str(session_id),
              details=f"{row.user.username if row.user else ''} {row.user_agent or ''}"[:190])
    flash("Session fermée : cet appareil devra se reconnecter. "
          "Les autres sessions ne sont pas touchées.", "success")
    return redirect(request.referrer or url_for("admin.sessions"))


@bp.route("/sessions/<int:session_id>/revoquer-utilisateur", methods=["POST"])
@admin_required
def session_revoke_user(session_id: int):
    """Ferme **toutes** les sessions de la personne concernée (sauf la vôtre)."""
    row = db.session.get(AuthSession, session_id) or abort(404)
    if not row.user or (row.user.is_super_admin and not g.user.is_super_admin):
        abort(403)
    nombre = revoke_all_sessions(row.user, except_current=(row.user_id == g.user.id))
    db.session.commit()
    log_audit("user.signed_out_everywhere", target=row.user.username, details=str(nombre))
    flash(f"{nombre} session(s) fermée(s) pour {row.user.full_name or row.user.username}. "
          f"Le compte reste actif.", "success")
    return redirect(request.referrer or url_for("admin.sessions"))


@bp.route("/sessions/suspectes/revoquer", methods=["POST"])
@admin_required
def sessions_revoke_suspicious():
    """Ferme les sessions ouvertes depuis un script ou un appareil inhabituel."""
    from ..sessions_service import list_sessions
    courant = getattr(g.get("auth_session"), "id", None)
    eleves_seulement = not g.user.is_super_admin
    fiches = list_sessions(state="online", per_page=1500, current_id=courant,
                           eleves_seulement=eleves_seulement)["items"]
    fiches += list_sessions(state="idle", per_page=1500, current_id=courant,
                            eleves_seulement=eleves_seulement)["items"]
    fermees = 0
    a_fermer = 0
    for fiche in fiches:
        row = fiche["row"]
        # Seuls les **scripts automatisés** sont fermés d'office. Un « appareil
        # inhabituel » reste un avertissement : la personne peut légitimement
        # changer de téléphone, on ne la déconnecte pas sans décision humaine.
        if fiche.get("reason") != "script automatisé":
            continue
        if not _can_revoke_session(g.user, row, courant):
            a_fermer += 1
            continue
        revoke_session(row)
        fermees += 1
    db.session.commit()
    log_audit("session.suspicious_revoked", details=str(fermees))
    if fermees:
        flash(f"{fermees} session(s) automatisée(s) fermée(s). Les connexions humaines "
              f"ne sont pas touchées ; un « appareil inhabituel » reste un simple "
              f"avertissement, à fermer à la main si nécessaire.", "success")
    elif a_fermer:
        flash("Les seules sessions suspectes restantes sont protégées "
              "(session courante ou compte hors de votre périmètre).", "info")
    else:
        flash("Aucune session suspecte ouverte à fermer.", "info")
    return redirect(url_for("admin.sessions", etat="online"))


@bp.route("/sessions/nettoyer", methods=["POST"])
@admin_required
def session_purge():
    """Supprime les sessions mortes au-delà de la durée de rétention."""
    from ..sessions_service import count_stale_sessions, purge_stale_sessions
    from ..settings_service import session_retention_days

    essai = request.form.get("essai") == "1"
    if essai:
        nombre = count_stale_sessions()
        log_audit("session.purge_preview", details=str(nombre))
        flash(f"{nombre} session(s) fermée(s) seraient supprimées "
              f"(rétention : {session_retention_days()} jour(s)). Le test est terminé.", "info")
        return redirect(url_for("admin.sessions"))

    nombre = purge_stale_sessions()
    log_audit("session.purged", details=str(nombre))
    flash(f"{nombre} session(s) fermée(s) supprimée(s) de la base. "
          f"Les sessions en cours ne sont pas touchées.", "success")
    return redirect(url_for("admin.sessions"))


@bp.route("/connexions")
@admin_required
def connections():
    """Historique des connexions et des événements de session."""
    from ..presence import counts
    from ..sessions_service import connection_history

    q = (request.args.get("q") or "").strip()
    action = (request.args.get("action") or "").strip()
    depuis = (request.args.get("depuis") or "").strip()
    try:
        page = int(request.args.get("page") or 1)
    except ValueError:
        page = 1
    resultat = connection_history(q=q, action=action, since=depuis, page=page, per_page=50,
                                  eleves_seulement=not g.user.is_super_admin)
    return render_template("admin/connections.html", **resultat,
                           q=q, action=action, depuis=depuis,
                           counts=counts(eleves_seulement=not g.user.is_super_admin))


@bp.route("/utilisateurs/<int:user_id>/deconnecter", methods=["POST"])
@admin_required
def user_sign_out_everywhere(user_id: int):
    """Ferme toutes les sessions d'un compte (l'utilisateur reste actif)."""
    user = db.session.get(User, user_id) or abort(404)
    if user.is_super_admin and not g.user.is_super_admin:
        abort(403)
    nombre = revoke_all_sessions(user, except_current=(user.id == g.user.id))
    log_audit("user.signed_out_everywhere", target=user.username, details=str(nombre))
    flash(f"{nombre} session(s) fermée(s) pour {user.full_name or user.username}. "
          f"Le compte reste actif : la personne peut se reconnecter.", "success")
    return redirect(request.referrer or url_for("admin.users"))


@bp.route("/api/presence")
@admin_required
def api_presence():
    """Photo en direct des connexions (rafraîchie par le tableau de bord)."""
    from ..presence import snapshot
    courant = getattr(g.get("auth_session"), "id", None)
    data = snapshot(current_id=courant, limit=200,
                    eleves_seulement=not g.user.is_super_admin)
    data["ok"] = True
    return jsonify(data)


@bp.route("/demandes")
@super_admin_required
def reset_requests():
    items = PasswordResetRequest.query.order_by(PasswordResetRequest.created_at.desc()).limit(100).all()
    return render_template("admin/reset_requests.html", requests=items)


@bp.route("/demandes/<int:request_id>/approuver", methods=["POST"])
@super_admin_required
def reset_approve(request_id: int):
    row = db.session.get(PasswordResetRequest, request_id) or abort(404)
    if row.status == "pending":
        import hashlib, secrets
        token = secrets.token_urlsafe(32)
        row.status = "approved"
        row.token_hash = hashlib.sha256(token.encode()).hexdigest()
        row.expires_at = utcnow() + timedelta(hours=24)
        row.handled_by = g.user.id
        db.session.commit()
        log_audit("password_reset.approved", target=row.user.username)

        from ..mailer import send_email
        link = url_for("auth.reset_password", token=token, _external=True)
        send_email(row.user.email, "TIC MASTER — lien de réinitialisation",
                   f"Voici votre lien sécurisé (valable 24 h) : {link}")

        items = PasswordResetRequest.query.order_by(PasswordResetRequest.created_at.desc()).limit(100).all()
        return render_template(
            "admin/reset_requests.html", requests=items, reset_link=link,
            reset_for=row.user.username,
        )
    flash("Cette demande a déjà été traitée.", "info")
    return redirect(url_for("admin.reset_requests"))


@bp.route("/demandes/<int:request_id>/rejeter", methods=["POST"])
@super_admin_required
def reset_reject(request_id: int):
    row = db.session.get(PasswordResetRequest, request_id) or abort(404)
    row.status = "rejected"
    row.handled_by = g.user.id
    db.session.commit()
    log_audit("password_reset.rejected", target=row.user.username if row.user else "")
    flash("Demande rejetée.", "success")
    return redirect(url_for("admin.reset_requests"))


# ---------------------------------------------------------------------------
# Validation des battles (solo et groupe) — admin et super admin
# ---------------------------------------------------------------------------
@bp.route("/battles")
@admin_required
def battles():
    """Demandes de battle déposées par les apprenants."""
    pending = (
        BattleRoom.query.filter_by(status="pending")
        .order_by(BattleRoom.created_at.asc())
        .all()
    )
    active = (
        BattleRoom.query.filter(BattleRoom.status.in_(["lobby", "running"]))
        .order_by(BattleRoom.created_at.desc())
        .limit(25)
        .all()
    )
    history = (
        BattleRoom.query.filter(BattleRoom.status.in_(["finished", "refused"]))
        .order_by(BattleRoom.created_at.desc())
        .limit(25)
        .all()
    )
    return render_template("admin/battles.html", pending=pending, active=active, history=history)


@bp.route("/battles/<int:battle_id>/accepter", methods=["POST"])
@admin_required
def battle_accept(battle_id: int):
    room = db.session.get(BattleRoom, battle_id) or abort(404)
    if room.status != "pending":
        flash("Cette demande a déjà été traitée.", "info")
        return redirect(url_for("admin.battles"))
    room.status = "lobby"
    db.session.commit()
    log_audit("battle.accepted", target=room.code, details=f"par={g.user.username}")

    # Le rappel « battle à valider » n'a plus lieu d'être côté administration
    from ..notifications import clear_battle_request_notifications, notify

    clear_battle_request_notifications(room.id)
    # L'élève est prévenu immédiatement : sa battle peut démarrer
    notify(
        room.owner_id, "battle", "Votre battle est acceptée",
        f"« {room.name} » · code {room.code} — vous pouvez lancer la partie.",
        url_for("social.battle_room", code=room.code), actor=g.user, icon="zap",
        dedupe_key=f"battle-acceptee:{room.id}",
    )
    flash(f"Battle « {room.name} » acceptée : les joueurs peuvent démarrer.", "success")
    return redirect(url_for("admin.battles"))


@bp.route("/battles/<int:battle_id>/refuser", methods=["POST"])
@admin_required
def battle_refuse(battle_id: int):
    room = db.session.get(BattleRoom, battle_id) or abort(404)
    if room.status != "pending":
        flash("Cette demande a déjà été traitée.", "info")
        return redirect(url_for("admin.battles"))
    room.status = "refused"
    db.session.commit()
    log_audit("battle.refused", target=room.code, details=f"par={g.user.username}")

    from ..notifications import clear_battle_request_notifications, notify

    clear_battle_request_notifications(room.id)
    notify(
        room.owner_id, "battle", "Votre battle a été refusée",
        f"« {room.name} » · code {room.code} — parlez-en à votre professeur.",
        url_for("social.battle_room", code=room.code), actor=g.user, icon="zap",
        dedupe_key=f"battle-refusee:{room.id}",
    )
    flash(f"Battle « {room.name} » refusée.", "info")
    return redirect(url_for("admin.battles"))


# ---------------------------------------------------------------------------
# Questions des battles — l'administrateur et le super administrateur
# créent des questions et composent le battle (solo ou groupe)
# ---------------------------------------------------------------------------
BATTLE_BANK_TITLE = "Banque de questions Battle"
BATTLE_MIN_QUESTIONS = 1


def _battle_bank() -> Exercise:
    """Exercice « brouillon » qui recueille les questions créées pour les battles."""
    exercise = Exercise.query.filter_by(title=BATTLE_BANK_TITLE).first()
    if exercise is None:
        exercise = Exercise(
            title=BATTLE_BANK_TITLE, kind="exercise", published=False,
            description="Questions écrites depuis l'écran de composition des battles.",
            created_by=g.user.id if g.user else None,
        )
        db.session.add(exercise)
        db.session.flush()
    return exercise


def _battle_question_items(search: str = "") -> list[dict]:
    """Banque de questions jouables (au moins deux propositions)."""
    rows = (
        Question.query.options(joinedload(Question.exercise), joinedload(Question.options))
        .join(Exercise, Question.exercise_id == Exercise.id)
        .order_by(Exercise.title, Question.order_index, Question.id)
        .all()
    )
    needle = search.lower()
    items = []
    for question in rows:
        if len(question.options) < 2:
            continue
        if needle and needle not in question.text.lower():
            continue
        correct = question.correct_option
        items.append({
            "question": question,
            "exercise": question.exercise,
            "correct": correct.text if correct else "—",
        })
    return items


@bp.route("/battles/<int:battle_id>/questions", methods=["GET", "POST"])
@admin_required
def battle_questions(battle_id: int):
    """Composer les questions d'une battle : choisir dans la banque ou en créer."""
    room = db.session.get(BattleRoom, battle_id) or abort(404)
    # Build 1.039.0 — les questions d'une battle d'allemand viennent du
    # parcours « Aller en Allemagne » : les remplacer par des questions de la
    # banque casserait la salle. On renvoie vers la liste des battles.
    if (room.universe or "etudiants") == "allemagne":
        flash("Les questions d'une battle Allemagne sont tirées du parcours "
              "d'allemand : elles ne se modifient pas ici.", "info")
        return redirect(url_for("admin.battles"))
    if room.status not in ("pending", "lobby"):
        flash("Les questions ne sont modifiables qu'avant le démarrage de la battle.", "info")
        return redirect(url_for("admin.battles"))

    if request.method == "POST":
        action = request.form.get("action") or "save"

        if action == "create":
            text = (request.form.get("text") or "").strip()
            options = [(request.form.get(f"option_{i}") or "").strip() for i in range(1, 5)]
            correct = request.form.get("correct", type=int)
            if len(text) < 5:
                flash("L'énoncé de la question est trop court (5 caractères minimum).", "danger")
            elif sum(1 for option in options if option) < 2:
                flash("Ajoutez au moins deux propositions.", "danger")
            elif correct is None or not 1 <= correct <= 4 or not options[correct - 1]:
                flash("Indiquez la bonne réponse parmi les propositions remplies.", "danger")
            else:
                exercise_id = request.form.get("exercise_id", type=int)
                target = db.session.get(Exercise, exercise_id) if exercise_id else None
                target = target or _battle_bank()
                question = Question(
                    exercise_id=target.id,
                    text=text,
                    explanation=(request.form.get("explanation") or "").strip(),
                    points=max(1, min(10, request.form.get("points", type=int) or 1)),
                    order_index=len(target.questions) + 1,
                )
                db.session.add(question)
                db.session.flush()
                for index, option_text in enumerate(options, start=1):
                    if option_text:
                        db.session.add(Option(question_id=question.id, text=option_text[:400],
                                              is_correct=(index == correct), order_index=index))
                ids = room.qids()
                if question.id not in ids:
                    ids.append(question.id)
                room.question_ids = ",".join(str(i) for i in ids)
                room.question_count = len(ids)
                db.session.commit()
                log_audit("battle.question_created", target=room.code,
                          details=f"question={question.id}, exercice={target.id}")
                flash("Question créée et ajoutée à la battle.", "success")
            return redirect(url_for("admin.battle_questions", battle_id=room.id))

        # action == "save" : sélection dans la banque existante
        ids: list[int] = []
        for value in request.form.getlist("question_id"):
            if value.isdigit() and int(value) not in ids:
                ids.append(int(value))
        if len(ids) < BATTLE_MIN_QUESTIONS:
            flash("Choisissez au moins une question pour la battle.", "danger")
            return redirect(url_for("admin.battle_questions", battle_id=room.id))

        room.question_ids = ",".join(str(i) for i in ids)
        room.question_count = len(ids)
        db.session.commit()
        log_audit("battle.questions_saved", target=room.code, details=f"{len(ids)} question(s)")
        flash(f"{len(ids)} question(s) enregistrée(s) pour la battle.", "success")
        return redirect(url_for("admin.battle_questions", battle_id=room.id))

    search = (request.args.get("q") or "").strip()
    return render_template(
        "admin/battle_questions.html", room=room, q=search,
        items=_battle_question_items(search), selected=set(room.qids()),
        exercises=Exercise.query.order_by(Exercise.title).all(),
        bank_title=BATTLE_BANK_TITLE,
    )


# ---------------------------------------------------------------------------
# Paramètres et sauvegardes
# ---------------------------------------------------------------------------
@bp.route("/parametres", methods=["GET", "POST"])
@super_admin_required
def settings():
    if request.method == "POST":
        section = request.form.get("section", "general")

        if section == "maintenance":
            wanted = request.form.get("maintenance_mode") == "1"
            was_active = maintenance.active()
            message = (request.form.get("maintenance_message") or "").strip()[:600]
            return_at = (request.form.get("maintenance_return_at") or "").strip()[:120]

            if wanted and not was_active:
                maintenance.enable(message, return_at)
                log_audit("maintenance.enabled", details=return_at or "sans heure de retour")
                flash("Mise à jour du site activée : les utilisateurs voient désormais la page d'attente.", "success")
            elif wanted and was_active:
                Setting.set("maintenance_message", message)
                Setting.set("maintenance_return_at", return_at)
                db.session.commit()
                log_audit("maintenance.updated")
                flash("Message de mise à jour actualisé.", "success")
            elif was_active:
                maintenance.disable()
                log_audit("maintenance.disabled")
                flash("Site de nouveau accessible : la mise à jour est terminée.", "success")
            else:
                Setting.set("maintenance_message", message)
                Setting.set("maintenance_return_at", return_at)
                db.session.commit()
                flash("Message de mise à jour enregistré (maintenance inactive).", "info")
            return redirect(url_for("admin.settings", onglet="maintenance"))

        # V2.9 — protection des captures d'écran (deux interrupteurs séparés)
        if section == "capture":
            from ..settings_service import set_capture_guard
            admin_on = request.form.get("capture_admin") == "1"
            eleve_on = request.form.get("capture_user") == "1"
            set_capture_guard(admin=admin_on, eleve=eleve_on)
            log_audit("settings.capture_guard",
                      details=f"administrateurs={'actif' if admin_on else 'inactif'} · "
                              f"élèves={'actif' if eleve_on else 'inactif'}")
            flash("Réglages de capture d'écran enregistrés : ils s'appliquent immédiatement.",
                  "success")
            return redirect(url_for("admin.settings", onglet="capture"))

        # Durée de validité d'une session et rétention de l'historique
        from ..settings_service import set_session_hours, set_session_retention_days
        if "session_hours" in request.form:
            brut = (request.form.get("session_hours") or "").strip()
            if brut.isdigit():
                set_session_hours(int(brut))
                log_audit("settings.session_hours", details=brut)
        if "session_retention_days" in request.form:
            brut = (request.form.get("session_retention_days") or "").strip()
            if brut.isdigit():
                set_session_retention_days(int(brut))
                log_audit("settings.session_retention", details=brut)

        # Nombre d'appareils simultanés autorisés par compte
        if "max_devices" in request.form:
            from ..settings_service import set_max_devices
            brut = (request.form.get("max_devices") or "0").strip()
            valeur = int(brut) if brut.isdigit() else 0
            set_max_devices(valeur)
            log_audit("settings.max_devices", details=str(valeur))

        for key in ("site_tagline", "support_email", "welcome_message"):
            if key in request.form:
                Setting.set(key, (request.form.get(key) or "").strip()[:1000])

        # Conservation des données : vide, 0 ou « illimite » = aucune limite
        if "retention_days" in request.form:
            raw = (request.form.get("retention_days") or "").strip().lower()
            raw = raw.replace("é", "e").replace("è", "e")
            if raw in ("", "0", "illimite", "illimitee", "illimité", "infini", "infinity", "none"):
                Setting.set("retention_days", "0")
            else:
                digits = "".join(ch for ch in raw if ch.isdigit())
                Setting.set("retention_days", str(min(int(digits), 36500)) if digits else "0")
        db.session.commit()
        log_audit("settings.updated")
        flash("Paramètres enregistrés.", "success")
        return redirect(url_for("admin.settings", onglet="general"))

    values = {
        "site_tagline": Setting.get("site_tagline", current_app.config.get("SITE_TAGLINE", "")),
        "support_email": Setting.get("support_email", ""),
        "welcome_message": Setting.get("welcome_message", ""),
        "retention_days": Setting.get("retention_days", "0"),
        "maintenance_mode": maintenance.active(),
        "maintenance_message": Setting.get("maintenance_message", ""),
        "maintenance_return_at": Setting.get("maintenance_return_at", ""),
        "maintenance_since": maintenance.state()["since"],
    }
    from ..settings_service import (
        max_devices, max_devices_label, session_hours, session_hours_label,
        session_retention_days, session_retention_label,
    )
    values["max_devices"] = max_devices()
    values["max_devices_label"] = max_devices_label()
    values["session_hours"] = session_hours()
    values["session_hours_label"] = session_hours_label()
    values["session_retention_days"] = session_retention_days()
    values["session_retention_label"] = session_retention_label()

    from ..settings_service import capture_guard_admin, capture_guard_user
    values["capture_admin"] = capture_guard_admin()
    values["capture_user"] = capture_guard_user()
    from ..notifications import stats as notif_stats

    return render_template(
        "admin/settings.html", values=values, onglet=request.args.get("onglet", "general"),
        notifs=notif_stats(),
    )


@bp.route("/notifications/dedoublier", methods=["POST"])
@super_admin_required
def notifications_dedupe():
    """Fusionne les notifications en double (action explicite, tracée)."""
    from ..notifications import dedupe_notifications

    kind = (request.form.get("kind") or "annonce").strip()
    if kind not in ("tous", "annonce", "message", "battle", "note", "compte", "system"):
        kind = "annonce"
    supprimees = dedupe_notifications(None if kind == "tous" else kind)
    log_audit("notifications.dedupe", details=f"type={kind} supprimees={supprimees}")
    if supprimees:
        flash(f"{supprimees} notification(s) en double fusionnée(s) — "
              "une seule copie conservée par personne.", "success")
    else:
        flash("Aucun doublon à fusionner : la liste est déjà propre.", "info")
    return redirect(url_for("admin.settings", onglet="maintenance"))


@bp.route("/notifications/battles-traitees", methods=["POST"])
@super_admin_required
def notifications_cleanup_battles():
    """Retire les rappels de battles déjà acceptées, refusées ou terminées."""
    from ..notifications import cleanup_stale_battle_requests

    try:
        retirees = cleanup_stale_battle_requests()
    except Exception:  # une action d'entretien ne doit jamais casser la page
        current_app.logger.exception("Nettoyage des rappels de battle impossible")
        flash("Le nettoyage des rappels de battle a échoué. Réessayez plus tard.", "danger")
        return redirect(url_for("admin.settings", onglet="maintenance"))
    log_audit("notifications.battle_requests_cleaned", details=str(retirees))
    if retirees:
        flash(f"{retirees} rappel(s) de battle déjà traitée retiré(s).", "success")
    else:
        flash("Aucun rappel obsolète : rien à retirer.", "info")
    return redirect(url_for("admin.settings", onglet="maintenance"))


@bp.route("/maintenance/basculer", methods=["POST"])
@super_admin_required
def maintenance_toggle():
    """Interrupteur rapide (bandeau d'alerte de l'administration)."""
    if maintenance.active():
        maintenance.disable()
        log_audit("maintenance.disabled", details="bascule rapide")
        flash("Site de nouveau accessible : la mise à jour est terminée.", "success")
    else:
        message = Setting.get("maintenance_message", "")
        return_at = Setting.get("maintenance_return_at", "")
        maintenance.enable(message, return_at)
        log_audit("maintenance.enabled", details="bascule rapide")
        flash("Mise à jour activée : les utilisateurs voient la page d'attente.", "success")
    target = request.form.get("next") or url_for("admin.settings", onglet="maintenance")
    return redirect(target)


@bp.route("/apercu-maintenance")
@super_admin_required
def maintenance_preview():
    """Aperçu de la page d'attente, même quand la maintenance est inactive."""
    st = maintenance.state()
    info = {
        "active": True,
        "message": st["message"],
        "return_at": st["return_at"],
        "since": st["since"],
    }
    return render_template("errors/maintenance.html", info=info, requested_path="/")


# ---------------------------------------------------------------------------
# Scolarité : notes et statistiques (super administrateur)
# ---------------------------------------------------------------------------
@bp.route("/notes")
@admin_required
def grades():
    q = (request.args.get("q") or "").strip()
    sort = request.args.get("tri", "moyenne")
    rows = student_rows(search=q, sort=sort, module_ids=_portee())
    graded = [r for r in rows if r["average"] is not None]

    summary = {
        "students": len(rows),
        "graded": len(graded),
        "average": round(sum(r["average"] for r in graded) / len(graded), 1) if graded else 0,
        "best": graded[0] if graded else None,
        "success_rate": round(sum(1 for r in graded if r["average"] >= 50) * 100 / len(graded)) if graded else 0,
        "at_risk": sum(1 for r in graded if r["average"] < 50),
        "no_activity": sum(1 for r in rows if r["attempts"] == 0),
        "eliminated": sum(r["eliminated"] for r in rows),
    }
    summary["note"] = note20(summary["average"])

    return render_template(
        "admin/grades.html", rows=rows, q=q, sort=sort, summary=summary,
        mention_for=mention_for, note20=note20,
        mes_cours=not sees_everything(g.user),
    )


@bp.route("/notes/export.csv")
@super_admin_required
def grades_export():
    rows = student_rows(sort="moyenne", module_ids=_portee())
    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")
    writer.writerow([
        "rang", "numero_classe", "identifiant", "nom_complet", "nom", "prenom", "pseudo",
        "niveau_etude", "groupe", "sexe", "statut", "progression_%", "exercices",
        "moyenne_exercices_%", "examens", "moyenne_examens_%", "moyenne_generale_%",
        "note_sur_20", "mention", "eliminations", "derniere_activite",
    ])
    for row in rows:
        label = mention_for(row["note"])[0] if row["note"] is not None else "Non noté"
        writer.writerow([
            row["rank"] or "", row["user"].class_number or "", row["user"].username,
            row["user"].full_name or "", row["user"].last_name or "",
            row["user"].first_name or "", row["user"].pseudo or "",
            row["user"].study_level or "", row["user"].group_label,
            row["user"].gender_label,
            row["user"].status, row["progress"], row["exercises"],
            row["avg_exos"] if row["avg_exos"] is not None else "",
            row["exams"], row["avg_exams"] if row["avg_exams"] is not None else "",
            row["average"] if row["average"] is not None else "",
            row["note"] if row["note"] is not None else "",
            label, row["eliminated"],
            row["last_activity"].strftime("%Y-%m-%d %H:%M") if row["last_activity"] else "",
        ])
    log_audit("grades.exported", details=f"{len(rows)} apprenants")
    return Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=ticmaster-notes.csv"},
    )


@bp.route("/notes/<int:user_id>")
@admin_required
def student_sheet(user_id: int):
    report = build_student_report(user_id, module_ids=_portee())
    if report is None:
        abort(404)
    log_audit("grades.viewed", target=report["user"].username)
    return render_template(
        "admin/student_sheet.html", r=report, mention_for=mention_for, note20=note20,
        mes_cours=not sees_everything(g.user),
    )


@bp.route("/bulletins")
@super_admin_required
def bulletins():
    """Onglet « Bulletins » : le bulletin de chaque élève sur une seule page."""
    from collections import defaultdict

    rows = student_rows(sort="groupe")
    modules = Module.query.filter_by(status="published").order_by(Module.order_index).all()
    module_index = {module.id: index for index, module in enumerate(modules)}

    # une seule requête pour toutes les notes par élève / module / trimestre
    per_user_module = defaultdict(lambda: defaultdict(list))
    per_user_term = defaultdict(lambda: defaultdict(list))
    attempts = (
        Attempt.query.options(joinedload(Attempt.exercise))
        .filter(Attempt.status == "submitted")
        .all()
    )
    for attempt in attempts:
        exercise = attempt.exercise
        if exercise is None or not attempt.max_score:
            continue
        value = attempt.score * 100.0 / attempt.max_score
        if exercise.module_id:
            per_user_module[attempt.user_id][exercise.module_id].append(value)
        if exercise.kind == "exam":
            per_user_term[attempt.user_id][exercise.term or "—"].append(value)

    cards = []
    for row in rows:
        user = row["user"]
        mod_notes = []
        for module_id, values in per_user_module.get(user.id, {}).items():
            if module_id not in module_index:
                continue
            average = sum(values) / len(values)
            mod_notes.append({
                "module": modules[module_index[module_id]],
                "note": note20(average),
                "attempts": len(values),
                "order": module_index[module_id],
            })
        mod_notes.sort(key=lambda item: item["order"])
        term_notes = [
            {"term": term, "note": note20(sum(values) / len(values)), "count": len(values)}
            for term, values in sorted(per_user_term.get(user.id, {}).items())
        ]
        cards.append({
            "row": row,
            "user": user,
            "modules": mod_notes,
            "terms": term_notes,
        })

    graded = [card for card in cards if card["row"]["note"] is not None]
    summary = {
        "students": len(cards),
        "graded": len(graded),
        "average": round(sum(c["row"]["note"] for c in graded) / len(graded), 1) if graded else 0,
        "mentions": {},
    }
    for card in graded:
        label = mention_for(card["row"]["note"])[0]
        summary["mentions"][label] = summary["mentions"].get(label, 0) + 1

    log_audit("bulletins.viewed", details=f"{len(cards)} élèves")
    return render_template(
        "admin/bulletins.html", cards=cards, summary=summary,
        note20=note20, mention_for=mention_for,
    )


@bp.route("/classe")
@super_admin_required
def class_list():
    """Liste de classe imprimable : groupe, numéro, identité et note /20."""
    rows = student_rows(sort="groupe")
    grouped = []
    for group in sorted({r["user"].class_group for r in rows if r["user"].class_group}):
        members = [r for r in rows if r["user"].class_group == group]
        if members:
            grouped.append({"label": f"Groupe {group}", "rows": members})
    without = [r for r in rows if not r["user"].class_group]
    if without:
        grouped.append({"label": "Sans groupe", "rows": without})
    return render_template(
        "admin/class_list.html", grouped=grouped, total=len(rows), mention_for=mention_for,
        stats={
            "filles": sum(1 for r in rows if r["user"].gender == "fille"),
            "garcons": sum(1 for r in rows if r["user"].gender == "garcon"),
            "notes": sum(1 for r in rows if r["note"] is not None),
        },
    )


@bp.route("/statistiques")
@admin_required
def statistics():
    overview = class_overview(module_ids=_portee())

    # Build 1.028.0 — diagnostic pédagogique : les notions que la classe rate
    # réellement et les élèves qui demandent une intervention humaine.
    # Périmètre strictement identique aux résultats : les cours de la personne
    # (tous pour le fondateur). Lecture seule, aucun chiffre inventé.
    from ..diagnostic import eleves_a_accompagner, notions_fragiles, url_exercice, url_module

    portee = _portee()
    notions = notions_fragiles(module_ids=portee)
    for notion in notions:
        notion["url_cours"] = url_module(notion["_slug"])
        notion["url_exercice"] = url_exercice(notion["_exercice_id"])
    # Le bloc « Élèves à soutenir » déjà présent mesure la moyenne. Ici on
    # ajoute ce qu'il ne dit pas : **qui ne vient plus depuis 14 jours**.
    # Aucun doublon de critère, aucune information inventée.
    relances = [e for e in eleves_a_accompagner(module_ids=portee)
                if any(r["type"] == "inactivite" for r in e["raisons"])]

    return render_template("admin/statistics.html", o=overview, mention_for=mention_for,
                           mes_cours=not sees_everything(g.user),
                           notions=notions, relances=relances)


@bp.route("/bouclier")
@super_admin_required
def bouclier_etat():
    """Surveillance du bouclier : ce qui a été repoussé, et d'où.

    On lit le journal d'audit plutôt qu'un second compteur : une seule source
    de vérité, et les tentatives survivent au redémarrage du processus.
    """
    from .. import bouclier as bcl
    from ..models import AuditLog

    lignes = (
        AuditLog.query
        .filter(or_(AuditLog.action.like("bouclier.%"),
                    AuditLog.action.like("auth.rate_limited")))
        .order_by(AuditLog.created_at.desc())
        .limit(60)
        .all()
    )
    evenements = [{
        "quand": l.created_at.strftime("%d/%m %H:%M") if l.created_at else "—",
        "action": l.action.replace("bouclier.", "").replace(".", " "),
        "cible": (l.target or "")[:100],
        "adresse": (l.details or "")[:40],
    } for l in lignes]

    return render_template("admin/bouclier.html", etat=bcl.resume_etat(),
                           evenements=evenements)


@bp.route("/sauvegardes")
@super_admin_required
def backups():
    import os
    from pathlib import Path
    uri = current_app.config["SQLALCHEMY_DATABASE_URI"]
    db_url = uri.split("@")[-1] if "@" in uri else uri
    uploads = Path(current_app.config["UPLOAD_FOLDER"])
    files = list(uploads.glob("*")) if uploads.exists() else []
    total_size = sum(f.stat().st_size for f in files if f.is_file())
    db_size = None
    if uri.startswith("sqlite"):
        path = uri.replace("sqlite:///", "")
        if os.path.exists(path):
            db_size = os.path.getsize(path)

    from ..backup import simuler_purge, statistiques

    try:
        purge = simuler_purge(90)
        lignes = statistiques()
    except Exception:                       # base indisponible : page toujours affichable
        purge, lignes = None, {}

    return render_template(
        "admin/backups.html", db_url=db_url, db_size=db_size,
        upload_count=len(files), upload_size=total_size,
        purge=purge, lignes=lignes,
        lignes_total=sum(lignes.values()),
    )


@bp.route("/sauvegardes/export.json")
@super_admin_required
def backup_export():
    """Export JSON des données (hors secrets) — sauvegarde portable."""
    users = [{
        "username": u.username, "full_name": u.full_name, "email": u.email,
        "role": u.role, "status": u.status, "created_at": u.created_at.isoformat(),
    } for u in User.query.all()]

    modules = []
    for m in Module.query.order_by(Module.order_index).all():
        modules.append({
            "title": m.title, "slug": m.slug, "summary": m.summary, "status": m.status,
            "lessons": [{"title": l.title, "content": l.content, "published": l.published} for l in m.lessons],
            "exercises": [{
                "title": e.title, "kind": e.kind, "term": e.term,
                "questions": [{
                    "text": q.text,
                    "options": [{"text": o.text, "correct": o.is_correct} for o in q.options],
                    "explanation": q.explanation,
                } for q in e.questions],
            } for e in m.exercises],
        })

    payload = {
        "app": "TIC MASTER",
        "exported_at": utcnow().isoformat(),
        "users": users,
        "modules": modules,
        "announcements": [{"title": a.title, "body": a.body} for a in Announcement.query.all()],
    }
    log_audit("backup.exported")
    return Response(
        json.dumps(payload, ensure_ascii=False, indent=2),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=ticmaster-sauvegarde.json"},
    )


# ---------------------------------------------------------------------------
# V3.6 build 1.005.9 — sauvegarde COMPLÈTE et restaurable (audit du 8/11/2026)
# ---------------------------------------------------------------------------
@bp.route("/sauvegardes/complete.json.gz")
@super_admin_required
def backup_complete():
    """Export **intégral** de la base, restaurable par `seed.py restaurer`.

    L'export JSON historique (`/sauvegardes/export.json`) est lisible mais
    partiel : il ne contient ni les notes, ni les messages, ni les avatars, ni
    les médias. Celui-ci contient **toutes** les tables, octets binaires
    compris, ce qui permet de reconstruire une base à l'identique — c'est la
    pièce maîtresse de la migration avant l'expiration de la base Render.
    """
    from ..backup import exporter, nom_de_fichier

    octets, rapport = exporter()
    log_audit("backup.complete", target="base",
              details=f"{rapport['lignes_total']} lignes / {rapport['tables']} tables")
    return Response(
        octets,
        mimetype="application/gzip",
        headers={
            "Content-Disposition": f'attachment; filename={nom_de_fichier()}',
            "X-Backup-Lines": str(rapport["lignes_total"]),
            "Cache-Control": "no-store",
        },
    )


# ---------------------------------------------------------------------------
# V3.6 build 1.019.0 — restaurant sa base sans shell (migration d'hébergeur)
# ---------------------------------------------------------------------------
PHRASE_RESTAURATION = "REMPLACER LA BASE"
TAILLE_MAX_RESTAURATION = 64 * 1024 * 1024


def _dossier_sauvegardes() -> str:
    """Dossier (hors dépôt) où l'on dépose la copie prise avant restauration."""
    from pathlib import Path

    dossier = Path(current_app.instance_path) / "sauvegardes"
    dossier.mkdir(parents=True, exist_ok=True)
    return str(dossier)


@bp.route("/sauvegardes/restaurer", methods=["GET", "POST"])
@super_admin_required
def backup_restore():
    """Remplacer le contenu de la base par une sauvegarde `.json.gz`.

    Pourquoi une page web alors que la restauration était réservée à la ligne
    de commande : le plan gratuit de Render n'offre **ni shell ni SSH**, et la
    base gratuite expire. Sans cette page, la sauvegarde complète serait un
    fichier qu'on ne pourrait plus jamais réinjecter.

    Garde-fous (tous obligatoires, aucun contournement possible) :
      1. réservé au rôle SUPER ADMIN ;
      2. jeton CSRF (protection globale des formulaires) ;
      3. mot de passe du compte ressaisi à l'instant ;
      4. phrase « REMPLACER LA BASE » à taper exactement ;
      5. fichier contrôlé **avant** toute écriture (`backup.controler`) ;
      6. copie de l'état actuel prise automatiquement avant remplacement ;
      7. retour arrière automatique si la restauration échoue ;
      8. opération inscrite au journal d'audit ;
      9. toutes les sessions sont fermées à la fin (la base a changé de mains).
    """
    from ..backup import controler, exporter, restaurer, statistiques

    erreur = None
    rapport = None

    if request.method == "POST":
        mot_de_passe = request.form.get("password") or ""
        phrase = (request.form.get("confirmation") or "").strip().upper()
        fichier = request.files.get("sauvegarde")

        if not mot_de_passe or not g.user.check_password(mot_de_passe):
            erreur = "Mot de passe incorrect : la restauration est annulée."
        elif phrase != PHRASE_RESTAURATION:
            erreur = (f"Recopiez exactement « {PHRASE_RESTAURATION} » pour confirmer.")
        elif fichier is None or not fichier.filename:
            erreur = "Choisissez le fichier de sauvegarde (.json.gz)."
        else:
            octets = fichier.read()
            try:
                rapport = controler(octets)
            except ValueError as probleme:
                erreur = str(probleme)

        if erreur is None and rapport is not None:
            from pathlib import Path

            # 1) Copie de sécurité de l'état actuel, **avant** de toucher à quoi
            #    que ce soit. Elle reste téléchargeable depuis la même page.
            etat_actuel, meta_actuel = exporter()
            horodatage = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
            nom_secours = f"avant-restauration-{horodatage}.json.gz"
            chemin_secours = Path(_dossier_sauvegardes()) / nom_secours
            # Deux restaurations dans la même seconde écraseraient la première
            # copie : on rend le nom unique plutôt que de perdre un filet.
            suffixe = 2
            while chemin_secours.exists():
                nom_secours = f"avant-restauration-{horodatage}-{suffixe}.json.gz"
                chemin_secours = Path(_dossier_sauvegardes()) / nom_secours
                suffixe += 1
            chemin_secours.write_bytes(etat_actuel)

            # 2) Le fichier reçu est écrit sur disque : `restaurer()` lit un
            #    chemin, et cela évite de garder un gros fichier en mémoire.
            chemin_source = Path(_dossier_sauvegardes()) / f"restauration-{horodatage}-{suffixe}.json.gz"
            chemin_source.write_bytes(octets)

            erreurs_avant = sum(statistiques().values())
            try:
                bilan = restaurer(str(chemin_source), forcer=True)
            except Exception as probleme:                     # noqa: BLE001
                db.session.rollback()
                # 3) Retour arrière : on remet la copie prise à l'instant.
                try:
                    restaurer(str(chemin_secours), forcer=True)
                    secours_etat = "état précédent rétabli"
                except Exception:                             # noqa: BLE001
                    secours_etat = f"retour arrière impossible — copie conservée : {nom_secours}"
                log_audit("backup.restore_failed", target=fichier.filename,
                          details=f"{type(probleme).__name__} · {secours_etat}")
                erreur = (f"La restauration a échoué ({type(probleme).__name__}). "
                          f"{secours_etat.capitalize()}.")
            else:
                apres = statistiques()
                # Le fichier reçu a rempli son rôle : on ne le garde pas sur le
                # disque (9 Mo par essai, espace perdu). Seule la copie de
                # secours de l'état précédent est conservée.
                try:
                    chemin_source.unlink(missing_ok=True)
                except OSError:
                    pass
                log_audit(
                    "backup.restored", target=fichier.filename,
                    details=(f"{rapport['total']} lignes / {rapport['tables']} tables "
                             f"(avant : {erreurs_avant} lignes) · secours : {nom_secours} "
                             f"· séquences recalées : {bilan.get('_sequences_recalées', 0)}"),
                )
                # La base a changé : toutes les sessions ouvertes sont fermées,
                # y compris la nôtre. On rend une page autonome (sans barre
                # latérale) puisque le compte connecté vient peut-être d'être
                # remplacé par celui de la sauvegarde.
                from ..models import AuthSession

                AuthSession.query.delete()
                db.session.commit()
                session.clear()
                reponse = make_response(render_template(
                    "admin/restauration_resultat.html",
                    rapport=rapport,
                    bilan=bilan,
                    avant=erreurs_avant,
                    apres=sum(apres.values()),
                    detail_apres={n: v for n, v in sorted(apres.items()) if v},
                    secours=nom_secours,
                    lignes_secours=meta_actuel["lignes_total"],
                    date_secours=horodatage,
                ))
                reponse.delete_cookie(current_app.config.get("AUTH_COOKIE_NAME", "tic_auth"),
                                      path="/")
                return reponse

    actuel = statistiques()
    return render_template(
        "admin/restauration.html",
        erreur=erreur,
        phrase=PHRASE_RESTAURATION,
        actuel=actuel,
        total_actuel=sum(actuel.values()),
        sauvegardes=_liste_sauvegardes(),
        max_mo=TAILLE_MAX_RESTAURATION // (1024 * 1024),
    )


def _liste_sauvegardes() -> list[dict]:
    """Copies présentes sur le disque local (peut être vide sur Render)."""
    from pathlib import Path

    dossier = Path(_dossier_sauvegardes())
    # Seules les copies de sécurité sont proposées : le fichier téléversé est
    # supprimé après usage, il n'a pas sa place dans cette liste.
    fichiers = sorted(dossier.glob("avant-restauration-*.json.gz"),
                      key=lambda f: f.stat().st_mtime, reverse=True)
    return [
        {"nom": f.name,
         "octets": f.stat().st_size,
         "quand": datetime.fromtimestamp(f.stat().st_mtime, timezone.utc).strftime("%d/%m/%Y %H:%M")}
        for f in fichiers[:8]
    ]


@bp.route("/sauvegardes/restaurer/<nom>")
@super_admin_required
def backup_restore_file(nom: str):
    """Télécharger une copie locale (celle prise avant restauration)."""
    return _telecharger_sauvegarde(nom)


def _telecharger_sauvegarde(nom: str):
    """Sert une copie locale (préfixe contrôlé : pas de traversée de dossier)."""
    from pathlib import Path

    propre = Path(nom).name
    if not propre.startswith("avant-restauration-") or not propre.endswith(".json.gz"):
        abort(404)
    chemin = Path(_dossier_sauvegardes()) / propre
    if not chemin.exists():
        abort(404)
    return Response(
        chemin.read_bytes(),
        mimetype="application/gzip",
        headers={"Content-Disposition": f'attachment; filename={propre}',
                 "Cache-Control": "no-store"},
    )


@bp.route("/sauvegardes/purger", methods=["POST"])
@super_admin_required
def backup_purge():
    """Purge les journaux au-delà de la rétention (jamais les contenus)."""
    from ..backup import purger_journaux

    jours = request.form.get("jours", type=int) or 90
    bilan = purger_journaux(jours)
    log_audit("backup.purged", target="journaux",
              details=f"{bilan['audit_supprimes']} audit / {bilan['sessions_supprimees']} sessions")
    flash(
        f"Purge effectuée : {bilan['audit_supprimes']} entrée(s) de journal et "
        f"{bilan['sessions_supprimees']} session(s) révoquée(s) supprimée(s). "
        f"Il reste {bilan['audit_restants']} entrées d'audit.",
        "success",
    )
    return redirect(url_for("admin.backups"))


# ---------------------------------------------------------------------------
# V2.3 — Gestion des administrateurs (super administrateur uniquement)
# ---------------------------------------------------------------------------
@bp.route("/administrateurs", methods=["GET", "POST"])
@super_admin_required
def admins():
    """Créer et piloter les comptes professeurs (ADMIN).

    Seul le fondateur gère les administrateurs : un ADMIN ne voit pas cette
    page, ne peut pas changer de rôle et ne peut pas toucher un autre ADMIN
    (`can_manage_user`). Le rôle SUPER ADMIN n'est jamais attribuable ici.
    """
    error = None
    created = None

    if request.method == "POST":
        full_name = (request.form.get("full_name") or "").strip()[:160]
        username = (request.form.get("username") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        mot = (request.form.get("password") or "").strip()
        # V3.1 : le fondateur nomme la matière (rôle) du futur professeur
        matiere = _matiere_professeur(request.form.get("subject_id"))
        confier = request.form.get("assign_courses") == "1"

        if len(full_name) < 3:
            error = "Indiquez le nom complet du professeur."
        elif matiere is None:
            error = ("Nommez la matière (rôle) de ce professeur : c'est le fondateur seul "
                     "qui l'attribue, et elle est obligatoire.")
        elif not valid_username(username):
            error = "Identifiant invalide : 3 à 32 caractères, lettres, chiffres, point ou tiret."
        elif User.query.filter(db.func.lower(User.username) == username.lower()).first():
            error = "Cet identifiant est déjà utilisé."
        elif email and User.query.filter(db.func.lower(User.email) == email).first():
            error = "Cette adresse e-mail est déjà associée à un compte."
        elif mot and not password_ok(mot):
            error = ("Mot de passe trop faible : " + ", ".join(password_errors(mot)) + ".")
        else:
            user = User(username=username, full_name=full_name, email=email or None,
                        role=ROLE_ADMIN, status=STATUS_ACTIVE, must_change_password=True,
                        professor_subject_id=matiere.id)
            if mot:
                user.set_password(mot)
            else:
                from ..security.core import generate_password

                mot = generate_password()
                user.set_password(mot)
            db.session.add(user)
            db.session.commit()
            log_audit("admin.created", target=user.username,
                      details=f"rôle=admin · matière={matiere.name}")
            created = {"username": user.username, "password": mot, "full_name": user.full_name,
                       "subject": matiere.name, "title": user.professor_title}
            message = (f"Compte administrateur « {user.username} » créé — "
                       f"rôle : professeur {de_la_matiere(matiere.name)}.")
            if confier:
                nombre = _confier_les_cours(matiere, user)
                message += (f" {nombre} cours de {matiere.name} lui ont été confiés."
                            if nombre else " Aucun cours de cette matière pour l'instant.")
            flash(message, "success")

    profs = (
        User.query.filter(User.role == ROLE_ADMIN)
        .order_by(User.created_at.asc())
        .all()
    )
    stats = {
        "total": len(profs),
        "actifs": sum(1 for u in profs if u.status == STATUS_ACTIVE),
        "suspendus": sum(1 for u in profs if u.status != STATUS_ACTIVE),
        # V3.1 : professeurs dont la matière n'a pas encore été nommée
        "sans_matiere": sum(1 for u in profs if not u.professor_subject_id),
    }
    return render_template("admin/admins.html", profs=profs, stats=stats,
                           error=error, created=created,
                           subjects=_matieres_actives(),
                           form={k: request.form.get(k, "") for k in
                                 ("full_name", "username", "email", "subject_id")})


@bp.route("/administrateurs/<int:user_id>/matiere", methods=["POST"])
@super_admin_required
def admin_set_subject(user_id: int):
    """V3.1 — le fondateur nomme (ou change) la matière d'un professeur.

    C'est le **seul** endroit qui modifie ce champ après la création : un
    professeur ne peut ni changer sa matière, ni celle d'un collègue.
    """
    user = db.session.get(User, user_id) or abort(404)
    if user.role != ROLE_ADMIN:
        flash("Seul un compte administrateur porte une matière.", "danger")
        return redirect(url_for("admin.admins"))

    matiere = _matiere_professeur(request.form.get("subject_id"))
    if matiere is None:
        flash("Choisissez une matière valide dans la liste.", "danger")
        return redirect(url_for("admin.admins"))

    ancienne = user.subject_label or "aucune"
    user.professor_subject_id = matiere.id
    db.session.commit()
    log_audit("admin.subject", target=user.username,
              details=f"matière={ancienne} → {matiere.name}")

    message = f"« {user.username} » est désormais professeur {de_la_matiere(matiere.name)}."
    if request.form.get("assign_courses") == "1":
        nombre = _confier_les_cours(matiere, user)
        message += (f" {nombre} cours de {matiere.name} lui ont été confiés."
                    if nombre else " Aucun cours de cette matière pour l'instant.")
    flash(message, "success")
    return redirect(url_for("admin.admins"))


@bp.route("/administrateurs/<int:user_id>/promouvoir", methods=["POST"])
@super_admin_required
def admin_promote(user_id: int):
    """Transforme un élève en professeur, ou l'inverse (jamais SUPER ADMIN)."""
    user = db.session.get(User, user_id) or abort(404)
    if user.is_super_admin:
        abort(403)
    cible = request.form.get("role")
    if cible not in (ROLE_ADMIN, ROLE_USER):
        abort(400)
    # V3.1 : promouvoir en professeur exige de nommer sa matière
    matiere = _matiere_professeur(request.form.get("subject_id"))
    if cible == ROLE_ADMIN and matiere is None:
        flash("Choisissez la matière de ce professeur avant de lui donner le rôle administrateur.", "danger")
        return redirect(request.referrer or url_for("admin.users"))
    confier = request.form.get("assign_courses") == "1"
    if user.role == cible:
        flash("Ce compte a déjà ce rôle.", "info")
        return redirect(request.referrer or url_for("admin.admins"))

    # Un élève ne devient professeur que s'il possède déjà des identifiants
    # valides : rien d'autre n'est modifié (mot de passe, sessions, données).
    ancien = user.role
    user.role = cible
    if cible == ROLE_ADMIN:
        user.professor_subject_id = matiere.id
    else:
        user.professor_subject_id = None
    db.session.commit()
    log_audit("user.role_changed", target=user.username,
              details=f"{ancien} → {cible}" + (f" · matière={matiere.name}" if cible == ROLE_ADMIN else ""))
    if cible == ROLE_ADMIN:
        message = f"« {user.username} » est désormais administrateur, professeur {de_la_matiere(matiere.name)}."
        if confier:
            nombre = _confier_les_cours(matiere, user)
            message += (f" {nombre} cours de {matiere.name} lui ont été confiés."
                        if nombre else " Aucun cours de cette matière pour l'instant.")
        flash(message, "success")
        return redirect(url_for("admin.admins"))
    flash(f"« {user.username} » redevient élève (UTILISATEUR).", "success")
    return redirect(url_for("admin.users"))


# ---------------------------------------------------------------------------
# V2.3 — Gestion des cours : vue d'ensemble du programme
# ---------------------------------------------------------------------------
@bp.route("/cours")
@admin_required
def courses():
    """Vue d'ensemble des cours : modules, leçons, exercices, publication."""
    modules = modules_for(g.user).order_by(Module.order_index.asc()).all()
    lignes = []
    for module in modules:
        lignes.append({
            "module": module,
            "lecons": len(module.lessons),
            "publiees": sum(1 for l in module.lessons if l.published),
            "exercices": len(module.exercises),
            "questions": sum(len(e.questions) for e in module.exercises),
        })
    total = {
        "modules": len(modules),
        "publies": sum(1 for m in modules if m.status == "published"),
        "lecons": sum(l["lecons"] for l in lignes),
        "exercices": sum(l["exercices"] for l in lignes),
        "questions": sum(l["questions"] for l in lignes),
    }
    return render_template("admin/courses.html", lignes=lignes, total=total,
                           mes_cours=not sees_everything(g.user),
                           sujets=Subject.query.order_by(Subject.order_index).all(),
                           professeurs=professors(), owner_label=owner_label)


@bp.route("/cours/attribuer", methods=["POST"])
@super_admin_required
def course_assign():
    """V3.0 — le fondateur confie tous les cours d'une matière à un professeur."""
    subject_id = request.form.get("subject_id", type=int)
    owner_id = request.form.get("owner_id", type=int)
    responsable = db.session.get(User, owner_id) if owner_id else None
    if responsable is None or responsable.role not in (ROLE_ADMIN, ROLE_SUPER_ADMIN):
        flash("Choisissez un professeur pour recevoir ces cours.", "danger")
        return redirect(url_for("admin.courses"))

    query = Module.query
    if subject_id:
        matiere = db.session.get(Subject, subject_id)
        if matiere is None:
            flash("Matière introuvable.", "danger")
            return redirect(url_for("admin.courses"))
        query = query.filter(Module.subject_id == subject_id)
        portee = f"matière={matiere.name}"
    else:
        query = query.filter(Module.subject_id.is_(None))
        portee = "matière=sans matière"

    cours = query.all()
    for module in cours:
        module.created_by = responsable.id
    db.session.commit()
    log_audit("module.owner", target=f"{len(cours)} cours", details=f"{portee} · responsable={responsable.username}")
    if cours:
        flash(f"{len(cours)} cours confié(s) à {responsable.full_name or responsable.username}. "
              "Ce professeur les voit maintenant dans son espace.", "success")
    else:
        flash("Aucun cours dans cette matière : rien à confier.", "info")
    return redirect(url_for("admin.courses"))


@bp.route("/progression")
@admin_required
def progression():
    """Progression pédagogique : où en est chaque élève, module par module."""
    groupe = (request.args.get("groupe") or "").strip()
    niveau = (request.args.get("niveau") or "").strip()

    eleves_query = User.query.filter(User.role == ROLE_USER, User.status == STATUS_ACTIVE)
    if groupe.isdigit():
        eleves_query = eleves_query.filter(User.class_group == int(groupe))
    if niveau:
        eleves_query = eleves_query.filter(User.study_level == niveau)
    eleves = eleves_query.order_by(User.class_number.asc().nullslast(),
                                   User.full_name.asc()).all()

    portee = _portee()                                 # V3.0 : ses cours
    modules = modules_for(g.user).filter_by(status="published").order_by(Module.order_index).all()
    total_lecons = sum(len(m.published_lessons) for m in modules)
    ids_lecons = [l.id for m in modules for l in m.published_lessons]

    faits: dict[int, int] = {}
    if ids_lecons and eleves:
        lignes = (
            db.session.query(LessonProgress.user_id, func.count(LessonProgress.id))
            .filter(LessonProgress.user_id.in_([e.id for e in eleves]),
                    LessonProgress.lesson_id.in_(ids_lecons))
            .group_by(LessonProgress.user_id)
            .all()
        )
        faits = dict(lignes)

    # Progression détaillée par module pour la première sélection (10 élèves max)
    tableau = []
    for eleve in eleves:
        done = int(faits.get(eleve.id, 0))
        tableau.append({
            "user": eleve,
            "faites": done,
            "total": total_lecons,
            "percent": round(done * 100 / total_lecons) if total_lecons else 0,
        })
    tableau.sort(key=lambda ligne: (-ligne["percent"], ligne["user"].full_name or ""))

    # V3.0 : résultats calculés sur les seuls cours de la personne connectée
    notes = {ligne["user"].id: ligne["note"] for ligne in student_rows(module_ids=portee)}

    return render_template("admin/progression.html", tableau=tableau, modules=modules,
                           groupes=known_groups(), niveaux=list(DEFAULT_LEVELS),
                           groupe_filtre=groupe, niveau_filtre=niveau,
                           total_lecons=total_lecons, notes=notes,
                           mes_cours=not sees_everything(g.user),
                           nombre_cours=len(modules))


# ---------------------------------------------------------------------------
# V2.4 — Ajout des cours (matières + modules) : réservé au SUPER ADMIN
# ---------------------------------------------------------------------------
@bp.route("/cours/ajouter", methods=["GET", "POST"])
@super_admin_required
def course_new():
    """Créer une matière ou un cours (module) dans une matière.

    Le cahier des charges réserve la création des cours au fondateur :
    « seule la super administratrice peut ajouter ». Un ADMIN qui ouvre
    cette URL reçoit donc la page 403 (contrôle serveur).
    """
    if request.method == "POST":
        action = request.form.get("action") or "module"

        if action == "matiere":
            nom = (request.form.get("name") or "").strip()[:120]
            if len(nom) < 2:
                flash("Le nom de la matière est obligatoire.", "danger")
                return redirect(url_for("admin.course_new"))

            slug = slugify(nom)
            if Subject.query.filter((Subject.slug == slug) | (func.lower(Subject.name) == nom.lower())).first():
                flash(f"La matière « {nom} » existe déjà.", "warning")
                return redirect(url_for("admin.course_new"))

            ordre = request.form.get("order_index", type=int) or (Subject.query.count() + 1)
            # V2.6 : icône au choix — du jeu SVG, un emoji, ou une image envoyée.
            icone = normalize_icon(request.form.get("icon"), "book")
            icone_data, icone_mime, erreur_icone = read_icon_upload(request.files.get("icon_file"))
            if erreur_icone:
                flash(erreur_icone, "danger")
            if icone_data:
                icone = UPLOAD_MARKER
            matiere = Subject(
                name=nom,
                slug=slug,
                description=(request.form.get("description") or "").strip()[:500],
                icon=icone[:40],
                icon_data=icone_data,
                icon_mime=icone_mime,
                order_index=ordre,
                is_active=True,
                created_by=g.user.id,
            )
            db.session.add(matiere)
            db.session.commit()
            log_audit("subject.created", target=matiere.slug)
            flash(f"Matière « {matiere.name} » créée. Ajoutez-y vos cours.", "success")
            return redirect(url_for("admin.course_new"))

        # --- création d'un cours (module) dans une matière -------------------
        titre = (request.form.get("title") or "").strip()[:190]
        matiere_id = request.form.get("subject_id", type=int)
        matiere = db.session.get(Subject, matiere_id) if matiere_id else None
        if len(titre) < 3:
            flash("Le titre du cours est obligatoire.", "danger")
            return redirect(url_for("admin.course_new"))
        if matiere is None:
            flash("Choisissez la matière qui accueillera ce cours.", "danger")
            return redirect(url_for("admin.course_new"))

        slug = slugify(titre)
        base, n = slug, 2
        while Module.query.filter_by(slug=slug).first():
            slug = f"{base}-{n}"
            n += 1

        icone = normalize_icon(request.form.get("module_icon"), "book-open")
        icone_data, icone_mime, erreur_icone = read_icon_upload(request.files.get("module_icon_file"))
        if erreur_icone:
            flash(erreur_icone, "danger")
        if icone_data:
            icone = UPLOAD_MARKER
        # V2.8 : la catégorie choisie doit appartenir à la matière du cours.
        categorie_id = request.form.get("category_id", type=int)
        categorie = db.session.get(Category, categorie_id) if categorie_id else None
        if categorie is not None and categorie.subject_id not in (None, matiere.id):
            categorie = None

        module = Module(
            title=titre,
            slug=slug,
            summary=(request.form.get("summary") or "").strip()[:500],
            subject_id=matiere.id,
            category_id=categorie.id if categorie else None,
            level=normalize_level(request.form.get("level"))[:20],
            icon=icone[:40],
            icon_data=icone_data,
            icon_mime=icone_mime,
            status="published" if request.form.get("published") == "1" else "draft",
            order_index=(Module.query.filter_by(subject_id=matiere.id).count() + 1),
            created_by=g.user.id,
            estimated_minutes=request.form.get("estimated_minutes", type=int) or 60,
        )
        db.session.add(module)
        db.session.commit()
        log_audit("module.created", target=module.slug, details=f"matière={matiere.slug}")
        flash("Cours créé. Ajoutez maintenant ses leçons et ses exercices.", "success")
        return redirect(url_for("admin.module_edit", module_id=module.id))

    matieres = Subject.query.order_by(Subject.order_index).all()
    resume = [
        {
            "matiere": m,
            "modules": Module.query.filter_by(subject_id=m.id).order_by(Module.order_index).all(),
        }
        for m in matieres
    ]
    return render_template("admin/course_new.html", matieres=matieres, resume=resume,
                           categories_matieres=categories_par_matiere(),
                           niveau_choisi=normalize_level(request.form.get("level")),
                           categories=Category.query.order_by(Category.order_index).all())


@bp.route("/categories/nouvelle", methods=["POST"])
@admin_required
def category_new():
    """V2.8 — ajouter une catégorie à une matière.

    Contrairement à la création des matières et des cours (réservée au
    fondateur), **un professeur peut ajouter une catégorie** : c'est demandé
    explicitement — « l'administrateur et super admin peuvent aussi ajouter la
    catégorie s'il y a un autre ». Le contrôle est fait ici, côté serveur :
    un élève n'atteint jamais cette route.
    """
    retour = request.form.get("next") or url_for("admin.modules")
    if not is_safe_url(retour):
        retour = url_for("admin.modules")

    nom = " ".join((request.form.get("name") or "").split())[:120]
    if len(nom) < 2:
        flash("Le nom de la catégorie est obligatoire (2 caractères au moins).", "danger")
        return redirect(retour)

    matiere_id = request.form.get("subject_id", type=int)
    matiere = db.session.get(Subject, matiere_id) if matiere_id else None
    if matiere_id and matiere is None:
        flash("La matière choisie n'existe pas.", "danger")
        return redirect(retour)

    # V3.2 : une catégorie créée par un professeur appartient à SA matière.
    ma_matiere = _ma_matiere()
    if is_professor(g.user) and not sees_everything(g.user) and ma_matiere is None:
        flash("Votre rôle (matière) n'a pas encore été nommé par le fondateur : "
              "vos catégories rejoindront votre matière dès qu'il l'aura nommée.", "danger")
        return redirect(retour)
    if ma_matiere is not None:
        if matiere is not None and matiere.id != ma_matiere.id:
            log_audit("access.denied", target=f"catégorie « {nom} »",
                      details="catégorie hors de la matière du professeur")
            flash(f"Vous ajoutez des catégories à votre matière ({ma_matiere.name}) uniquement.", "danger")
            return redirect(retour)
        matiere = ma_matiere

    existante = next((c for c in Category.query.all()
                      if cle_categorie(c.name) == cle_categorie(nom)), None)
    if existante is not None:
        flash(f"La catégorie « {existante.name} » existe déjà.", "warning")
        return redirect(retour)

    # Le slug est préfixé par la matière : deux matières peuvent ainsi avoir
    # une catégorie au même nom sans se marcher dessus.
    slug = slug_categorie(matiere.slug if matiere else "general", nom)
    base, n = slug, 2
    while Category.query.filter_by(slug=slug).first():
        slug = f"{base}-{n}"
        n += 1

    icone = clean_emoji(request.form.get("icon")) or "📘"
    ordre = (Category.query.filter(
        Category.subject_id == (matiere.id if matiere else None)).count() + 1)

    categorie = Category(
        name=nom,
        slug=slug,
        description=(request.form.get("description") or "").strip()[:255],
        icon=icone[:40],
        order_index=ordre,
        subject_id=matiere.id if matiere else None,
    )
    db.session.add(categorie)
    db.session.commit()
    log_audit("category.created", target=categorie.slug,
              details=f"matière={matiere.slug if matiere else 'générale'}")
    flash(f"Catégorie « {categorie.name} » ajoutée"
          + (f" à {matiere.name}." if matiere else " (sans matière)."), "success")
    return redirect(retour)


@bp.route("/categories/<int:category_id>/supprimer", methods=["POST"])
@super_admin_required
def category_delete(category_id: int):
    """V2.8 — retirer une catégorie créée par erreur.

    Réservé au fondateur. Les cours de la catégorie ne sont **pas supprimés** :
    ils perdent simplement leur catégorie (comportement visible dans le message).
    """
    categorie = db.session.get(Category, category_id) or abort(404)
    if request.form.get("confirm") != categorie.name:
        flash("Confirmez la suppression en recopiant le nom de la catégorie.", "danger")
        return redirect(url_for("admin.modules") + "#categories")

    nombre = Module.query.filter_by(category_id=categorie.id).count()
    for module in Module.query.filter_by(category_id=categorie.id).all():
        module.category_id = None
    nom = categorie.name
    db.session.delete(categorie)
    db.session.commit()
    log_audit("category.deleted", target=nom, details=f"{nombre} cours détaché(s)")
    flash(f"Catégorie « {nom} » supprimée. {nombre} cours conservé(s), sans catégorie.", "success")
    return redirect(url_for("admin.modules") + "#categories")


@bp.route("/cours/ajouter/<int:subject_id>/icone", methods=["POST"])
@super_admin_required
def subject_icon(subject_id: int):
    """V2.6 — changer l'icône d'une matière : emoji, icône du jeu ou image envoyée.

    Réservé au SUPER ADMIN, comme toute la page « Ajout des cours ». Aucune
    autre donnée de la matière n'est touchée.
    """
    matiere = db.session.get(Subject, subject_id) or abort(404)

    if request.form.get("icon_reset") == "1":
        matiere.icon_data = None
        matiere.icon_mime = ""
        matiere.icon = normalize_icon(request.form.get("icon"), "book")
        db.session.commit()
        log_audit("subject.icon", target=matiere.slug, details="image retiree")
        flash(f"Icône de « {matiere.name} » remplacée par une icône de la plateforme.", "success")
        return redirect(url_for("admin.course_new") + "#programme")

    donnees, mime, erreur = read_icon_upload(request.files.get("icon_file"))
    if erreur:
        flash(erreur, "danger")
        return redirect(url_for("admin.course_new") + "#programme")

    if donnees:
        matiere.icon = UPLOAD_MARKER
        matiere.icon_data = donnees
        matiere.icon_mime = mime
        details = f"image {mime}"
    else:
        matiere.icon = normalize_icon(request.form.get("icon"), matiere.icon or "book")
        if not request.form.get("icon"):
            flash("Choisissez un emoji, une icône ou une image.", "warning")
            return redirect(url_for("admin.course_new") + "#programme")
        details = f"icone {matiere.icon}"

    db.session.commit()
    log_audit("subject.icon", target=matiere.slug, details=details)
    flash(f"Icône de « {matiere.name} » mise à jour.", "success")
    return redirect(url_for("admin.course_new") + "#programme")


@bp.route("/cours/ajouter/<int:subject_id>/statut", methods=["POST"])
@super_admin_required
def subject_status(subject_id: int):
    """Active ou retire une matière de l'espace des élèves (aucune suppression)."""
    matiere = db.session.get(Subject, subject_id) or abort(404)
    matiere.is_active = not matiere.is_active
    db.session.commit()
    log_audit("subject.status", target=matiere.slug,
              details="active" if matiere.is_active else "inactive")
    flash(
        f"« {matiere.name} » est désormais "
        f"{'visible' if matiere.is_active else 'masquée'} pour les élèves.",
        "success",
    )
    return redirect(url_for("admin.course_new"))


# ===========================================================================
# Build 1.042.0 — les demandes d'inscription « Aller en Allemagne ».
# ===========================================================================
# Le parcours : le visiteur dépose (/inscription), l'administration lit ici,
# puis approuve — et c'est **seulement à ce moment** qu'un compte `deutsch`
# est créé. Aucun compte n'existe avant ce geste.
# ---------------------------------------------------------------------------
@bp.route("/inscriptions")
@admin_required
def inscriptions_allemagne():
    """La file d'attente des demandes, filtrable par statut."""
    from .. import inscriptions as reg
    from ..models import DemandeInscription

    statut = (request.args.get("statut") or "en_attente").strip()
    if statut not in ("en_attente", "approuvee", "refusee", "annulee", "toutes"):
        statut = "en_attente"

    requete = DemandeInscription.query
    if statut != "toutes":
        requete = requete.filter_by(statut=statut)
    demandes = requete.order_by(DemandeInscription.cree_le.desc()).all()

    return render_template("admin/inscriptions.html", demandes=demandes,
                           statut=statut, stats=reg.statistiques(), libelle_choix=reg.libelle_choix)


@bp.route("/inscriptions/<int:demande_id>")
@admin_required
def inscription_detail(demande_id: int):
    """Le dossier complet d'une personne, tel qu'elle l'a rempli."""
    from .. import inscriptions as reg
    from ..models import DemandeInscription

    demande = db.session.get(DemandeInscription, demande_id)
    if demande is None:
        abort(404)
    # Le mot de passe temporaire n'existe qu'en session, pour un seul
    # affichage : il n'est jamais stocké en clair ni réaffiché après coup.
    temporaire = session.pop(f"tmp_pwd_{demande.id}", None)
    return render_template("admin/inscription_detail.html", demande=demande,
                           groupes=reg.sections(masquer_secrets=True),
                           temporaire=temporaire,
                           libelle=reg.libelle_choix)


@bp.route("/inscriptions/<int:demande_id>/identite", methods=["POST"])
@admin_required
def inscription_identite(demande_id: int):
    """Complète ou corrige prénom, nom et pseudo d'un dossier.

    Build 1.042.3 — les dossiers déposés avant ce build n'ont pas de pseudo :
    le fondateur a demandé qu'ils arrivent **vides** et que l'administration les
    remplisse. Le pseudo est unique : s'il désigne déjà un compte, on refuse et
    on le dit, plutôt que de renommer quelqu'un dans son dos.
    """
    from .. import inscriptions as reg
    from ..models import DemandeInscription

    demande = db.session.get(DemandeInscription, demande_id)
    if demande is None:
        abort(404)
    if demande.statut != "en_attente":
        flash("Ce dossier a déjà été traité : son identité ne se modifie plus.", "warn")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    prenom = (request.form.get("prenom") or "").strip()[:80]
    nom_famille = (request.form.get("nom") or "").strip()[:80]
    pseudo = reg.normaliser_pseudo(request.form.get("pseudo") or "")

    erreurs = []
    if len(prenom) < 2:
        erreurs.append("le prénom (2 caractères minimum)")
    if len(nom_famille) < 2:
        erreurs.append("le nom de famille (2 caractères minimum)")
    probleme = reg.pseudo_probleme(pseudo) if pseudo else "Choisis un pseudo."
    if probleme:
        erreurs.append(probleme.rstrip("."))
    # Le pseudo ne doit pas être celui d'un AUTRE compte.
    from ..models import User
    pris = (User.query.filter(db.func.lower(User.username) == pseudo.lower()).first()
            if pseudo else None)
    if pris is not None:
        erreurs.append(f"le pseudo « {pseudo} » désigne déjà le compte « {pris.username} »")

    if erreurs:
        flash("Identité non enregistrée : " + " ; ".join(erreurs) + ".", "error")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    demande.prenom = prenom
    demande.nom = nom_famille
    demande.pseudo = pseudo
    demande.nom_complet = f"{prenom} {nom_famille}"[:160]
    demande.identifiant_souhaite = pseudo
    db.session.commit()
    log_audit("inscription.identite", target=demande.reference,
              details=f"pseudo « {pseudo} »")
    flash(f"Identité enregistrée : {prenom} {nom_famille}, pseudo « {pseudo} ».",
          "success")
    return redirect(url_for("admin.inscription_detail", demande_id=demande.id))


@bp.route("/inscriptions/<int:demande_id>/approuver", methods=["POST"])
@admin_required
def inscription_approuver(demande_id: int):
    """Crée le compte `deutsch`.

    Build 1.042.2 : plus de mot de passe à transmettre dans le cas normal — la
    personne a choisi le sien. Un provisoire n'existe que pour les dossiers
    déposés avant ce build, et il reste affiché une seule fois.
    """
    from .. import inscriptions as reg
    from ..models import DemandeInscription

    demande = db.session.get(DemandeInscription, demande_id)
    if demande is None:
        abort(404)
    if demande.statut != "en_attente":
        flash("Ce dossier a déjà été traité : aucune seconde décision n'est prise.", "warn")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    try:
        compte, temporaire = reg.approuver(demande, acteur=g.user)
    except ValueError as refus:
        # Pseudo ou e-mail déjà utilisé par un compte : on ne renomme personne
        # en douce, on l'explique et on laisse l'administrateur décider.
        # Un rollback est indispensable : la session a pu rester en échec.
        db.session.rollback()
        flash(str(refus), "error")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))
    log_audit("inscription.approuvee", target=demande.reference,
              details=f"compte « {compte.username} » créé, niveau {compte.deutsch_level}")
    if temporaire:
        session[f"tmp_pwd_{demande.id}"] = temporaire
    # Build 1.042.2 — deux cas, deux messages : soit la personne a choisi son
    # mot de passe (rien à transmettre), soit le dossier est antérieur et un
    # provisoire a été généré (à transmettre, affiché une seule fois).
    if temporaire:
        flash(f"Dossier {demande.reference} approuvé : le compte « {compte.username} » "
              f"existe. Transmets le mot de passe provisoire à la personne — "
              f"il ne sera plus affiché ensuite.", "success")
    else:
        flash(f"Dossier {demande.reference} approuvé : le compte « {compte.username} » "
              f"existe. Rien à transmettre : la personne entre avec son pseudo "
              f"« {compte.username} » ou son e-mail {demande.email}, et le mot de "
              f"passe qu'elle a choisi en s'inscrivant.", "success")
    return redirect(url_for("admin.inscription_detail", demande_id=demande.id))


@bp.route("/inscriptions/<int:demande_id>/refuser", methods=["POST"])
@admin_required
def inscription_refuser(demande_id: int):
    """Refuse un dossier, avec une note obligatoire (la personne peut la lire)."""
    from .. import inscriptions as reg
    from ..models import DemandeInscription

    demande = db.session.get(DemandeInscription, demande_id)
    if demande is None:
        abort(404)
    if demande.statut != "en_attente":
        flash("Ce dossier a déjà été traité.", "warn")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    note = (request.form.get("note") or "").strip()
    if len(note) < 10:
        flash("Indique un motif d'au moins 10 caractères : la personne a le droit "
              "de savoir pourquoi.", "error")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    reg.refuser(demande, acteur=g.user, note=note)
    log_audit("inscription.refusee", target=demande.reference, details=note[:160])
    flash(f"Dossier {demande.reference} refusé. Motif enregistré.", "success")
    return redirect(url_for("admin.inscription_detail", demande_id=demande.id))


@bp.route("/inscriptions/<int:demande_id>/supprimer", methods=["POST"])
@super_admin_required
def inscription_supprimer(demande_id: int):
    """Efface définitivement un dossier (droit à l'effacement).

    Réservé au super administrateur : c'est une suppression sans retour, et
    le dossier contient des données personnelles. Le compte éventuellement
    créé **n'est pas** supprimé par cette action — on ne mélange pas les deux
    gestes ; la gestion des comptes reste dans « Gestion des élèves ».
    Un dossier approuvé ne peut pas être effacé tant qu'un compte y est
    rattaché : il faut d'abord traiter le compte, sinon on perdrait le lien.
    """
    from ..models import DemandeInscription

    demande = db.session.get(DemandeInscription, demande_id)
    if demande is None:
        abort(404)
    if demande.compte_cree_id:
        flash("Ce dossier a créé un compte : traitez d'abord le compte dans "
              "« Gestion des élèves », puis revenez. Rien n'a été supprimé.", "error")
        return redirect(url_for("admin.inscription_detail", demande_id=demande.id))

    reference = demande.reference
    db.session.delete(demande)
    db.session.commit()
    log_audit("inscription.supprimee", target=reference,
              details="effacement définitif (droit à l'effacement)")
    flash(f"Dossier {reference} effacé définitivement.", "success")
    return redirect(url_for("admin.inscriptions_allemagne"))
