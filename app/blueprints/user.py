# -*- coding: utf-8 -*-
"""Espace apprenant : tableau de bord, profil, présence, annonces, historique."""
from __future__ import annotations

from pathlib import Path

from flask import (
    Blueprint, abort, current_app, flash, g, make_response, redirect, render_template,
    request, send_from_directory, url_for,
)
from sqlalchemy import func
from sqlalchemy.orm import joinedload, selectinload

from ..extensions import db
from ..levels import restrict_modules, student_level
from ..messaging import (
    DEFAULT_ONLINE_SECONDS, etiquette_classe, personnes_visibles, peut_ecrire, staff,
)
from ..models import (
    Announcement, Attempt, Exercise, Lesson, LessonProgress, Module, Subject, User,
    utcnow, ROLE_USER, STATUS_ACTIVE,
)
from ..security.core import limite_debit, login_required, log_audit
from ..utils import IMAGE_EXTENSIONS, is_real_image, save_upload

bp = Blueprint("user", __name__)


def module_progress(user_id: int, module: Module, cache: set | None = None) -> dict:
    """Progression d'un utilisateur sur un module (leçons publiées uniquement).

    Build 1.041.8 — `cache` : l'ensemble des leçons déjà terminées, chargé **une
    seule fois** pour toute la page. Le tableau de bord appelait cette fonction
    module par module : 13 requêtes sur `lesson_progress` pour un élève de 6e.
    Avec le cache, il n'en reste qu'une. Sans cache, le comportement d'avant est
    conservé à l'identique.
    """
    lessons = module.published_lessons
    total = len(lessons)
    if not total:
        return {"done": 0, "total": 0, "percent": 0}
    if cache is None:
        done_ids = {
            p.lesson_id
            for p in LessonProgress.query.filter(
                LessonProgress.user_id == user_id,
                LessonProgress.lesson_id.in_([l.id for l in lessons]),
            ).all()
        }
    else:
        done_ids = {l.id for l in lessons if l.id in cache}
    done = len(done_ids)
    return {"done": done, "total": total, "percent": round(done * 100 / total), "done_ids": done_ids}


def _annee_scolaire() -> str:
    """L'année scolaire en cours : elle change en septembre (2026 → « 2026-2027 »)."""
    maintenant = utcnow()
    debut = maintenant.year if maintenant.month >= 9 else maintenant.year - 1
    return f"{debut}-{debut + 1}"


def _prochaine_lecon(user_id: int, par_matiere: list, terminees: set[int]) -> dict | None:
    """La leçon à faire maintenant : celle qu'on a commencée sans la finir.

    Build 1.041.7. Priorité à une leçon **ouverte mais non terminée** (un vrai
    « reprendre ») ; sinon la première leçon du premier module entamé ; sinon
    la toute première leçon du programme. Aucune donnée inventée : tout vient
    des modules que l'élève a le droit de voir.
    """
    # `LessonProgress` ne porte que `completed_at` : une ligne = une leçon
    # terminée. Il n'existe donc pas de « commencée non terminée » en base ;
    # le premier module entamé mais inachevé joue ce rôle.
    dans_modules_entames = None
    premier_non_commence = None
    for bloc in par_matiere:
        for ligne in bloc["modules"]:
            module = ligne["module"]
            for lecon in module.published_lessons:
                if lecon.id in terminees:
                    continue
                if ligne["progress"]["done"] and dans_modules_entames is None:
                    dans_modules_entames = {"module": module, "lecon": lecon,
                                            "matiere": bloc["nom"], "reprise": True,
                                            "percent": ligne["progress"]["percent"]}
                if premier_non_commence is None:
                    premier_non_commence = {"module": module, "lecon": lecon,
                                            "matiere": bloc["nom"], "reprise": False,
                                            "percent": ligne["progress"]["percent"]}
    return dans_modules_entames or premier_non_commence


def _lecons_terminees(user_id: int) -> set[int]:
    """Toutes les leçons terminées par un utilisateur, en **une** requête.

    Sert de cache à `module_progress` pour les pages qui parcourent plusieurs
    modules (build 1.041.8).
    """
    return {p.lesson_id for p in LessonProgress.query.filter_by(user_id=user_id).all()}


def _global_progress(user_id: int, user=None) -> dict:
    """Avancement général sur les cours **du niveau de l'élève** (V3.3)."""
    query = Module.query.options(selectinload(Module.lessons)).filter_by(status="published")
    if user is not None:
        query = restrict_modules(query, user)
    modules = query.all()
    total = sum(len(m.published_lessons) for m in modules)
    lesson_ids = [l.id for m in modules for l in m.published_lessons]
    done = 0
    if lesson_ids:
        done = LessonProgress.query.filter(
            LessonProgress.user_id == user_id,
            LessonProgress.lesson_id.in_(lesson_ids),
        ).count()
    return {
        "done": done,
        "total": total,
        "percent": round(done * 100 / total) if total else 0,
        "modules_total": len(modules),
    }


@bp.route("/espace")
@login_required
def dashboard():
    user = g.user
    if user.is_admin:
        # Le personnel enseigne : pas de tableau de bord d'élève.
        return redirect(url_for("admin.dashboard"))
    if getattr(user, "is_deutsch", False):
        # Build 1.040.0 — l'étudiant Deutsch vit dans son espace allemand :
        # son tableau de bord scolaire (cours, devoirs, examens) ne lui est
        # pas ouvert, la garde serveur le refuse de toute façon.
        return redirect(url_for("allemagne.espace"))
    global_progress = _global_progress(user.id, user)

    # Modules en cours (leçon suivante à travailler)
    # Build 1.041.8 — une seule requête pour toutes les progressions : la page
    # en faisait 13 (une par module), sans que le résultat change d'un iota.
    continue_list = []
    # Build 1.041.8 — `selectinload(Module.lessons)` : les leçons arrivent avec
    # les modules (2 requêtes) au lieu d'une requête par module (8 mesurées).
    cours_de_mon_niveau = restrict_modules(
        Module.query.options(selectinload(Module.lessons), joinedload(Module.subject))
        .filter_by(status="published"), user).order_by(Module.order_index).all()
    terminees = _lecons_terminees(user.id)
    for module in cours_de_mon_niveau:
        prog = module_progress(user.id, module, cache=terminees)
        if prog["total"] and prog["done"] < prog["total"]:
            next_lesson = next(
                (l for l in module.published_lessons if l.id not in prog["done_ids"]), None
            )
            continue_list.append({"module": module, "progress": prog, "next_lesson": next_lesson})
    continue_list = continue_list[:4]

    attempts = (
        Attempt.query.filter_by(user_id=user.id)
        .order_by(Attempt.started_at.desc())
        .limit(6)
        .all()
    )
    submitted = [a for a in Attempt.query.filter_by(user_id=user.id, status="submitted").all()]
    average = round(sum(a.percentage for a in submitted) / len(submitted)) if submitted else 0
    completed_modules = sum(
        1 for m in cours_de_mon_niveau
        if (p := module_progress(user.id, m, cache=terminees))["total"] and p["done"] == p["total"]
    )

    stats = {
        "progress": global_progress,
        "average": average,
        "attempts": len(submitted),
        "exams": Exercise.query.filter_by(kind="exam", published=True).count(),
        "completed_modules": completed_modules,
    }

    announcements = (
        Announcement.query.filter_by(published=True).order_by(Announcement.created_at.desc()).limit(3).all()
    )
    online_count = User.query.filter(
        User.status == STATUS_ACTIVE,
        User.last_seen_at >= utcnow().replace(microsecond=0) - __import__("datetime").timedelta(
            seconds=current_app.config.get("PRESENCE_ONLINE_SECONDS", 120)
        ),
    ).count()

    # V3.3 : le prochain examen proposé est celui du niveau de l'élève
    next_exam = restrict_modules(
        Exercise.query.join(Module, Exercise.module_id == Module.id, isouter=True),
        user,
    ).filter(Exercise.kind == "exam", Exercise.published.is_(True)) \
        .order_by(Exercise.id.asc()).first()

    # V2.4 — « Après login, l'élève choisit ses cours » : on présente les
    # matières (TIC, Histoire-Géographie, EPS, Anglais, Philosophie…), avec
    # le nombre de cours et l'avancement de l'élève dans chacune.
    subjects = []
    # Build 1.041.8 — les cours arrivent avec leur matière (`selectinload`) et
    # les progressions sont déjà en cache : 5 requêtes « modules par matière »
    # et 4 requêtes « lesson_progress » disparaissent du tableau de bord.
    matieres = (Subject.query.options(selectinload(Subject.modules))
                .filter_by(is_active=True).order_by(Subject.order_index).all())
    for matiere in matieres:
        # V3.3 : seuls les cours du niveau de l'élève comptent dans sa matière
        cours = [m for m in matiere.modules if m.status == "published" and m.is_open_to(user.study_level)]
        total = done = 0
        for module in cours:
            prog = module_progress(user.id, module, cache=terminees)
            total += prog["total"]
            done += prog["done"]
        subjects.append({
            "subject": matiere,
            "cours": len(cours),
            "percent": round(done * 100 / total) if total else 0,
        })

    # Build 1.017.0 — l'emploi du temps apparaît aussi sur l'accueil de
    # l'élève : ses cours du jour et le prochain, avec les données réelles.
    from ..emploi_du_temps import creneaux_visibles, prochain_cours
    from datetime import datetime as _dt
    mes_creneaux = creneaux_visibles(user)
    aujourdhui = _dt.now().weekday()
    edt_jour = [c for c in mes_creneaux if c.weekday == aujourdhui]
    edt_prochain = prochain_cours(mes_creneaux)

    # ------------------------------------------------------------------
    # Build 1.026.0 — ce que l'élève doit faire MAINTENANT
    # (aucune donnée inventée : uniquement ses devoirs réellement publiés)
    # ------------------------------------------------------------------
    from ..devoirs import devoirs_visibles
    from ..models import Assignment, AssignmentSubmission, utcnow as _utcnow

    devoirs = []
    try:
        rendus = {
            r.assignment_id: r
            for r in AssignmentSubmission.query.filter_by(user_id=user.id).all()
        }
        publies = (devoirs_visibles(user).filter(Assignment.status == "publie")
                   .order_by(Assignment.due_at.asc().nullslast(),
                             Assignment.created_at.desc()).limit(12).all())
        for devoir in publies:
            rendu = rendus.get(devoir.id)
            if rendu is not None and rendu.score is not None:
                continue                       # déjà noté : plus rien à faire
            devoirs.append({
                "devoir": devoir,
                "etat": "rendu" if rendu is not None else "a_rendre",
                "en_retard": bool(devoir.due_at and devoir.due_at < _utcnow()),
            })
    except Exception:                          # pragma: no cover - jamais bloquant
        devoirs = []

    # état HONNÊTE du parcours : a-t-il commencé ? a-t-il réellement tout fini ?
    a_commence = bool(stats["progress"]["done"]) or bool(submitted)
    tout_termine = bool(stats["progress"]["total"]) and \
        stats["progress"]["done"] >= stats["progress"]["total"]

    # devoir le plus urgent d'abord (celui en retard reste visible, signalé)
    prochain_devoir = next((d for d in devoirs if d["etat"] == "a_rendre"), None)

    # Build 1.038.0 — résumé du module « Aller en Allemagne » pour la carte
    # d'accès. Lecture seule et non bloquante : si le module est absent, la
    # carte s'affiche simplement à zéro, le reste du tableau de bord est
    # inchangé.
    try:
        from .allemagne import resume_rapide
        deutsch = resume_rapide(user.id)
    except Exception:                          # pragma: no cover - jamais bloquant
        deutsch = None

    return render_template(
        "user/dashboard.html",
        deutsch=deutsch,
        stats=stats,
        edt_jour=edt_jour,
        edt_total=len(mes_creneaux),
        edt_prochain=edt_prochain,
        continue_list=continue_list,
        attempts=attempts,
        announcements=announcements,
        online_count=online_count,
        next_exam=next_exam,
        subjects=subjects,
        mon_niveau=student_level(user),          # V3.3
        # build 1.026.0
        devoirs=devoirs[:3],
        devoirs_total=len(devoirs),
        devoirs_a_rendre=sum(1 for d in devoirs if d["etat"] == "a_rendre"),
        prochain_devoir=prochain_devoir,
        a_commence=a_commence,
        tout_termine=tout_termine,
    )


@bp.route("/utilisateurs-en-ligne")
@login_required
def online_users():
    """V3.3 build 01 — les personnes de ma classe, en ligne d'abord.

    On n'y montre que les personnes que l'on a le droit de joindre : les élèves
    de sa classe et le personnel. « Les autres ne peuvent pas voir. »
    """
    window = current_app.config.get("PRESENCE_ONLINE_SECONDS", DEFAULT_ONLINE_SECONDS)
    threshold = utcnow() - __import__("datetime").timedelta(seconds=window)
    q = (request.args.get("q") or "").strip()

    people = personnes_visibles(g.user)
    if q:
        like = q.lower()
        people = [p for p in people
                  if like in (p.username or "").lower()
                  or like in (p.full_name or "").lower()
                  or like in (p.study_level or "").lower()]
    people.sort(key=lambda p: (p.full_name or p.username or "").lower())
    online = [p for p in people if p.last_seen_at and p.last_seen_at >= threshold]
    offline = [p for p in people if not (p.last_seen_at and p.last_seen_at >= threshold)]

    return render_template(
        "user/online_users.html", online=online, offline=offline, q=q, window=window,
        ma_classe=etiquette_classe(g.user),
        classe_filtree=not staff(g.user),
        equipe=[p for p in people if p.role != ROLE_USER],
    )


@bp.route("/annonces")
@login_required
def announcements():
    items = Announcement.query.filter_by(published=True).order_by(Announcement.created_at.desc()).all()
    return render_template("user/announcements.html", items=items)


@bp.route("/historique")
@login_required
def history():
    kind = request.args.get("type") or ""
    query = Attempt.query.filter_by(user_id=g.user.id)
    if kind in ("exercise", "exam"):
        query = query.join(Exercise, Attempt.exercise_id == Exercise.id).filter(Exercise.kind == kind)
    attempts = query.order_by(Attempt.started_at.desc()).limit(200).all()

    logs = []
    return render_template("user/history.html", attempts=attempts, kind=kind, logs=logs)


def _delete_avatar_file(user) -> None:
    """Supprime le fichier de la photo de profil (sans toucher au reste)."""
    name = (user.avatar_filename or "").strip()
    if not name:
        return
    try:
        (Path(current_app.config["UPLOAD_FOLDER"]) / name).unlink(missing_ok=True)
    except OSError:
        pass
    user.avatar_filename = ""
    user.avatar_data = None


@bp.route("/mon-profil/photo", methods=["POST"])
@login_required
@limite_debit("avatar_upload", 20, 3600, "Trop d'envois de photo. Patientez un instant.")
def avatar_upload():
    """Change la photo de profil depuis la galerie du téléphone."""
    user = g.user

    if request.form.get("action") == "remove":
        _delete_avatar_file(user)
        db.session.commit()
        log_audit("avatar.removed", target=user.username)
        flash("Photo de profil supprimée.", "info")
        return redirect(url_for("user.profile") + "#infos")

    upload = request.files.get("photo")
    if not upload or not upload.filename:
        flash("Choisissez une image dans votre galerie.", "danger")
        return redirect(url_for("user.profile") + "#infos")

    name = upload.filename
    ext = (name.rsplit(".", 1)[-1] if "." in name else "").lower()
    if ext not in IMAGE_EXTENSIONS:
        flash("Format non pris en charge : utilisez une image PNG, JPG, GIF ou WEBP.", "danger")
        return redirect(url_for("user.profile") + "#infos")
    if not is_real_image(upload.stream):
        flash("Ce fichier n'est pas une image valide.", "danger")
        return redirect(url_for("user.profile") + "#infos")

    stored, original, size = save_upload(upload)
    if not stored:
        flash("L'envoi de la photo a échoué.", "danger")
        return redirect(url_for("user.profile") + "#infos")

    # Copie en base : sur un hébergeur au disque éphémère (Render), la photo
    # survivrait sinon quelques minutes seulement.
    octets = b""
    try:
        octets = (Path(current_app.config["UPLOAD_FOLDER"]) / stored).read_bytes()
    except OSError:
        octets = b""

    _delete_avatar_file(user)
    user.avatar_filename = stored
    user.avatar_data = octets or None
    db.session.commit()
    log_audit("avatar.updated", target=user.username, details=f"{original} ({size} octets)")
    flash("Photo de profil mise à jour.", "success")
    return redirect(url_for("user.profile") + "#infos")


_AVATAR_TYPES = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
                 "gif": "image/gif", "webp": "image/webp", "bmp": "image/bmp"}


def _initiales_svg(user) -> str:
    """Photo par défaut : les initiales, aux couleurs du compte (aucune image cassée)."""
    lettres = (user.initials or "?")[:2]
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">'
        f'<rect width="64" height="64" rx="18" fill="{user.avatar_color or "#22d3ee"}"/>'
        '<text x="32" y="41" font-family="Inter,Segoe UI,sans-serif" font-size="26" '
        f'font-weight="700" fill="#04121f" text-anchor="middle">{lettres}</text></svg>'
    )


def _lien_du_fondateur(user) -> str:
    """Adresse publique du fondateur (page Facebook), vide pour les autres comptes.

    Build 1.041.3 — décision du fondateur : « quand on clique sur le profil du
    super admin, ça renvoie directement sur ce lien ». La valeur est réglée
    dans `config.LIEN_FONDATEUR` : on ne fige aucune adresse dans un gabarit.
    """
    if user is None or not getattr(user, "is_super_admin", False):
        return ""
    return (current_app.config.get("LIEN_FONDATEUR") or "").strip()


#: Photos officielles livrées avec le site (build 1.041.3). Elles ne sont pas
#: dans le dossier des envois : un redéploiement ne peut pas les effacer.
PHOTOS_LIVREES = {
    "fondateur.webp": "img/marque/aupairworld-mada.webp",
}


@bp.route("/avatar/<path:filename>")
@login_required
def avatar(filename: str):
    """Sert une photo de profil (authentification obligatoire)."""
    if "/" in filename or "\\" in filename or filename.startswith("."):
        abort(404)
    if filename in PHOTOS_LIVREES:
        return current_app.send_static_file(PHOTOS_LIVREES[filename])
    user = User.query.filter_by(avatar_filename=filename).first()
    if user is None:
        abort(404)

    dossier = Path(current_app.config["UPLOAD_FOLDER"])
    if (dossier / filename).exists():
        return send_from_directory(dossier, filename, as_attachment=False)

    # Fichier absent du disque (redéploiement) : la copie en base prend le relais
    if user.avatar_data:
        ext = filename.rsplit(".", 1)[-1].lower()
        response = make_response(user.avatar_data)
        response.headers["Content-Type"] = _AVATAR_TYPES.get(ext, "application/octet-stream")
        response.headers["Cache-Control"] = "private, max-age=86400"
        return response

    # Plus d'image du tout : initiales dessinées, jamais d'image cassée
    response = make_response(_initiales_svg(user))
    response.headers["Content-Type"] = "image/svg+xml"
    response.headers["Cache-Control"] = "private, max-age=3600"
    return response


@bp.route("/membre/<username>")
@login_required
def member(username: str):
    """V3.3 — fiche publique d'un membre (« Voir le profil »).

    On montre seulement ce qui est public : photo, nom, rôle, matière du
    professeur, niveau de l'élève, présentation, quelques chiffres d'activité
    et ses dernières publications. Jamais l'e-mail, le mot de passe ni les
    données de sécurité.
    """
    membre = User.query.filter(func.lower(User.username) == username.strip().lower()).first()
    if membre is None or membre.status == "disabled":
        abort(404)
    if membre.id == g.user.id:
        return redirect(url_for("user.profile"))

    from ..models import Post

    # V3.6 : les publications masquées par la modération ne sont pas publiques.
    publications = (
        Post.query.filter_by(author_id=membre.id, deleted=False)
        .filter(Post.hidden.is_(False))
        .order_by(Post.created_at.desc()).limit(6).all()
    )
    lecons = LessonProgress.query.filter_by(user_id=membre.id).count()
    tentatives = Attempt.query.filter_by(user_id=membre.id, status="submitted").all()
    reussies = sum(1 for t in tentatives if t.passed)
    moyenne = round(sum(t.percentage for t in tentatives) / len(tentatives)) if tentatives else 0
    avancement = _global_progress(membre.id, membre)
    return render_template(
        "user/member.html",
        membre=membre,
        publications=publications,
        chiffres={
            "lecons": lecons,
            "evaluations": len(tentatives),
            "reussies": reussies,
            "moyenne": moyenne,
            "avancement": avancement,
        },
        salon_dm="dm:" + ":".join(str(i) for i in sorted((g.user.id, membre.id))),
        niveau=membre.study_level or "",
    )


@bp.route("/mon-profil", methods=["GET", "POST"])
@login_required
@limite_debit("profile", 40, 600)
def profile():
    user = g.user
    error = None
    if request.method == "POST":
        full_name = (request.form.get("full_name") or "").strip()[:160]
        email = (request.form.get("email") or "").strip().lower()[:190]
        bio = (request.form.get("bio") or "").strip()[:1000]

        if len(full_name) < 2:
            error = "Le nom complet doit contenir au moins 2 caractères."
        elif email and ("@" not in email or "." not in email.split("@")[-1]):
            error = "L'adresse e-mail n'est pas valide."
        elif email and User.query.filter(User.email == email, User.id != user.id).first():
            error = "Cette adresse e-mail est déjà utilisée par un autre compte."
        else:
            user.full_name = full_name
            user.email = email or None
            user.bio = bio
            db.session.commit()
            log_audit("profile.updated", target=user.username)
            flash("Profil mis à jour.", "success")
            return redirect(url_for("user.profile"))

    # Statistiques personnelles
    submitted = Attempt.query.filter_by(user_id=user.id, status="submitted").all()
    passed = sum(1 for a in submitted if a.passed)
    best = max([a.percentage for a in submitted], default=0)

    # Fil d'actualité du profil (les 30 dernières publications)
    from ..models import Post

    posts = (
        Post.query.filter_by(deleted=False)
        .order_by(Post.created_at.desc())
        .limit(30)
        .all()
    )

    return render_template(
        "user/profile.html",
        user=user,
        posts=posts,
        error=error,
        stats={
            "attempts": len(submitted),
            "passed": passed,
            "best": best,
            "progress": _global_progress(user.id, user),
        },
    )


# ---------------------------------------------------------------------------
# V2.3 — Classement, progression et paramètres de l'élève
# ---------------------------------------------------------------------------
def _student_scores(limit: int | None = None) -> list[dict]:
    """Classement calculé sur la base : cours suivis, exercices, examens, battle.

    Chaque élève reçoit :
      * points    : 1 point par leçon terminée + 2 par exercice réussi
                    + 5 par examen réussi + 3 par victoire de battle ;
      * moyenne   : moyenne des pourcentages obtenus aux évaluations corrigées ;
      * details   : leçons, exercices, examens, victoires, dernière activité.

    Aucune donnée privée (message, note individuelle détaillée) n'est exposée :
    seuls le nom affiché, le rang et les compteurs le sont.
    """
    from ..models import BattleMember, BattleRoom

    eleves = (
        User.query.filter(User.role == "user", User.status == STATUS_ACTIVE)
        .order_by(User.created_at.asc())
        .all()
    )
    if not eleves:
        return []

    ids = [u.id for u in eleves]

    # Leçons terminées
    lecons = dict(
        db.session.query(LessonProgress.user_id, func.count(LessonProgress.id))
        .filter(LessonProgress.user_id.in_(ids))
        .group_by(LessonProgress.user_id)
        .all()
    )

    # Évaluations corrigées (exercices et examens)
    tentatives = (
        Attempt.query.filter(Attempt.user_id.in_(ids), Attempt.status == "submitted").all()
    )
    par_eleve: dict[int, dict] = {}
    for tentative in tentatives:
        info = par_eleve.setdefault(tentative.user_id, {
            "exercices": 0, "examens": 0, "pourcentages": [], "reussis": 0,
            "examens_reussis": 0})
        kind = tentative.exercise.kind if tentative.exercise else "exercise"
        if kind == "exam":
            info["examens"] += 1
            if tentative.passed:
                info["examens_reussis"] += 1
        else:
            info["exercices"] += 1
        info["pourcentages"].append(tentative.percentage)
        if tentative.passed:
            info["reussis"] += 1

    # Victoires de battle : meilleur score d'une battle terminée, seul ou à égalité
    victoires: dict[int, int] = {}
    for room in BattleRoom.query.filter_by(status="finished").all():
        scores = [(m.user_id, m.score or 0) for m in room.members]
        if not scores:
            continue
        meilleur = max(s for _, s in scores)
        if meilleur <= 0:
            continue
        for user_id, score in scores:
            if score == meilleur:
                victoires[user_id] = victoires.get(user_id, 0) + 1

    lignes = []
    for eleve in eleves:
        info = par_eleve.get(eleve.id, {"exercices": 0, "examens": 0, "pourcentages": [],
                                        "reussis": 0, "examens_reussis": 0})
        done = int(lecons.get(eleve.id, 0))
        gagnees = victoires.get(eleve.id, 0)
        pourcentages = info["pourcentages"]
        moyenne = round(sum(pourcentages) / len(pourcentages)) if pourcentages else 0
        points = done + 2 * info["reussis"] + 5 * info["examens_reussis"] + 3 * gagnees
        lignes.append({
            "user": eleve,
            "nom": eleve.full_name or eleve.username,
            "lecons": done,
            "exercices": info["exercices"],
            "examens": info["examens"],
            "reussis": info["reussis"],
            "victoires": gagnees,
            "moyenne": moyenne,
            "points": points,
            "derniere": eleve.last_seen_at,
            "moi": False,
        })

    lignes.sort(key=lambda ligne: (-ligne["points"], -ligne["moyenne"], ligne["nom"].lower()))
    for rang, ligne in enumerate(lignes, start=1):
        ligne["rang"] = rang
    return lignes[:limit] if limit else lignes


@bp.route("/classement")
@login_required
def leaderboard():
    """Classement des élèves : points, moyenne, battles gagnées."""
    if g.user.is_admin:
        flash("Le classement est réservé aux élèves : vous disposez des statistiques de classe.",
              "info")
        return redirect(url_for("admin.statistics"))

    lignes = _student_scores()
    for ligne in lignes:
        ligne["moi"] = ligne["user"].id == g.user.id
    podium = lignes[:3]
    reste = lignes[3:]
    mienne = next((ligne for ligne in lignes if ligne["moi"]), None)
    return render_template("user/leaderboard.html", podium=podium, lignes=reste,
                           mienne=mienne, total=len(lignes))


@bp.route("/mon-bulletin")
@login_required
def my_bulletin():
    """V2.9 — le bulletin de l'élève lui-même : ses notes, son rang, sa mention.

    « Dans la section Étudiants, ajouter un onglet Bulletin de ses propres notes
    et son rang. » Un élève ne voit que **son** bulletin : l'identifiant vient
    de la session, jamais de l'URL. Un professeur n'a pas de bulletin d'élève
    (il consulte ceux de la classe dans l'administration).
    """
    if g.user.is_admin:
        flash("Le bulletin personnel est réservé aux élèves : la classe entière se consulte "
              "dans « Bulletins ».", "info")
        # Le fondateur voit la page « Bulletins » ; un professeur n'y a pas accès
        # (elle est réservée au super administrateur) : il repart vers ses élèves.
        return redirect(url_for("admin.bulletins" if g.user.is_super_admin else "admin.users"))

    from ..reports import student_bulletin

    # Build 1.041.8 — `log_audit` fait un commit, et ce commit expire tous les
    # objets chargés : le gabarit relisait alors 4 modules et leurs leçons
    # (8 requêtes). On construit la réponse AVANT d'écrire le journal.
    bulletin = student_bulletin(g.user.id)
    rendu = render_template(
        "user/bulletin.html", b=bulletin,
        school_year=_annee_scolaire(),
        today=utcnow().strftime("%d/%m/%Y à %H:%M"),
    )
    log_audit("bulletin.viewed", target=g.user.username)
    return rendu

    return rendu


@bp.route("/ma-progression")
@login_required
def my_progress():
    """Progression personnelle : module par module, exercices et examens."""
    if g.user.is_admin:
        flash("La progression se consulte du côté élève : votre vue est la progression de la classe.",
              "info")
        return redirect(url_for("admin.progression"))

    # V3.3 : la progression ne compte que les cours du niveau de l'élève
    # Build 1.041.8 — modules + leçons + exercices + matière en un seul élan,
    # progressions et tentatives chargées une fois : 37 requêtes → ~10.
    modules = (
        restrict_modules(
            Module.query.options(selectinload(Module.lessons),
                                 selectinload(Module.exercises),
                                 joinedload(Module.subject)),
            g.user)
        .order_by(Module.subject_id, Module.order_index).all()
    )
    terminees = _lecons_terminees(g.user.id)
    tentatives: dict[int, int] = {}
    for (exercice_id,) in db.session.query(Attempt.exercise_id).filter(
            Attempt.user_id == g.user.id, Attempt.status == "submitted").all():
        tentatives[exercice_id] = tentatives.get(exercice_id, 0) + 1
    detail = []
    for module in modules:
        prog = module_progress(g.user.id, module, cache=terminees)
        exercices = [e for e in module.exercises if e.published]
        faits = sum(1 for e in exercices if tentatives.get(e.id))
        detail.append({
            "module": module,
            "progress": prog,
            "exercices": len(exercices),
            "exercices_faits": faits,
        })

    # V2.5 — regroupement par matière : l'élève voit sa progression en TIC,
    # en Histoire-Géographie, en EPS, en Anglais, en Philosophie…
    par_matiere = []
    index = {}
    for ligne in detail:
        matiere = ligne["module"].subject
        cle = matiere.id if matiere else 0
        if cle not in index:
            index[cle] = {
                "subject": matiere,
                "nom": matiere.name if matiere else "Autres cours",
                "icone": (matiere.icon if matiere else "book") or "book",
                "modules": [],
                "done": 0,
                "total": 0,
            }
            par_matiere.append(index[cle])
        bloc = index[cle]
        bloc["modules"].append(ligne)
        bloc["done"] += ligne["progress"]["done"]
        bloc["total"] += ligne["progress"]["total"]
    for bloc in par_matiere:
        bloc["percent"] = round(bloc["done"] * 100 / bloc["total"]) if bloc["total"] else 0

    # On n'affiche que les matières qui contiennent réellement des cours.
    par_matiere = [b for b in par_matiere if b["modules"]]

    # Build 1.041.7 — « Reprendre » : la première leçon commencée et non
    # terminée, ou à défaut la première leçon non commencée. C'est le geste
    # que l'élève veut faire en ouvrant cette page ; il fallait jusqu'ici
    # revenir à l'accueil, choisir la matière, puis le module.
    reprise = _prochaine_lecon(g.user.id, par_matiere, terminees)

    global_progress = _global_progress(g.user.id, g.user)
    tentatives = (
        Attempt.query.filter_by(user_id=g.user.id)
        .order_by(Attempt.started_at.desc())
        .limit(10)
        .all()
    )
    corrigees = [t for t in tentatives if t.status == "submitted"]
    moyenne = round(sum(t.percentage for t in corrigees) / len(corrigees)) if corrigees else 0

    # Build 1.028.0 — « ce que je dois revoir », calculé sur ses propres
    # réponses (aucune donnée inventée, aucune écriture en base).
    from ..diagnostic import diagnostic_eleve, urls_actions

    diag = diagnostic_eleve(g.user)
    urls_actions(diag["actions"])

    return render_template("user/progress.html", detail=detail, global_progress=global_progress,
                           tentatives=tentatives, moyenne=moyenne, par_matiere=par_matiere,
                           diag=diag, reprise=reprise)


@bp.route("/parametres", methods=["GET", "POST"])
@login_required
@limite_debit("settings", 40, 600)
def settings():
    """Paramètres du compte : affichage, notifications, sécurité."""
    if request.method == "POST":
        section = request.form.get("section") or "affichage"
        if section == "affichage":
            theme = request.form.get("theme") or ""
            if theme in ("dark", "light"):
                g.user.set_pref("theme", theme)
            g.user.set_pref("banner", request.form.get("banner") == "1")
            db.session.commit()
            log_audit("user.prefs", target=g.user.username,
                      details=f"thème={theme or 'auto'}")
            flash("Préférences d'affichage enregistrées.", "success")
        return redirect(url_for("user.settings"))

    return render_template("user/settings.html")
