# -*- coding: utf-8 -*-
"""Blueprint du TABLEAU DE BORD CRÉATIF (build 1.008.0).

Ce blueprint n'ajoute qu'une page : une seconde présentation visuelle du
tableau de bord élève, dans le style « dashboard gamifié » (crème/mandarine,
mascottes et icônes SVG intégrées). Il ne remplace rien :

* le tableau de bord historique ``/espace`` reste en place et inchangé ;
* le thème sombre, les univers visuels et la navigation existants ne sont
  pas touchés — tout le style est confiné à la classe ``.creatif`` ;
* **toutes** les valeurs affichées proviennent de la base (``app/creatif.py``) :
  XP et rang calculés par ``_student_scores``, série et calendrier à partir
  des dates réelles d'activité, efficacité à partir des évaluations corrigées,
  défi choisi parmi les exercices publiés réellement non réussis.
"""
from __future__ import annotations

from flask import Blueprint, current_app, g, redirect, render_template, request, url_for
from sqlalchemy import func

from ..creatif import tableau_de_bord
from ..extensions import db
from ..models import (
    ROLE_LABELS, ROLE_USER, Attempt, BattleRoom, LessonProgress, utcnow,
)
from ..security.core import login_required

bp = Blueprint("creatif", __name__)

# Libellés du menu pour chaque rôle (même vocabulaire que la navigation).
ROLE_COURT = {"super_admin": "Fondateur", "admin": "Professeur", "user": "Élève"}


def _xp_personnel(user) -> int:
    """XP d'un compte non élève, avec les mêmes règles que ``_student_scores``.

    1 point par leçon terminée, 2 par exercice réussi, 5 par examen réussi,
    3 par victoire de battle — uniquement des lignes réellement en base.
    """
    lecons = (
        db.session.query(func.count(LessonProgress.id))
        .filter(LessonProgress.user_id == user.id).scalar() or 0
    )
    reussis = examens = 0
    for tentative in Attempt.query.filter_by(user_id=user.id, status="submitted").all():
        if tentative.passed:
            reussis += 1
            if tentative.exercise and tentative.exercise.kind == "exam":
                examens += 1
    # Victoire = meilleur score d'une battle terminée (même règle que le
    # classement des élèves) : aucune colonne « gagnant » n'est supposée.
    gagnees = 0
    for salle in BattleRoom.query.filter_by(status="finished").all():
        scores = [(m.user_id, m.score or 0) for m in salle.members]
        meilleur = max((score for _, score in scores), default=0)
        if meilleur > 0 and any(uid == user.id and score == meilleur for uid, score in scores):
            gagnees += 1
    return int(lecons) + 2 * reussis + 5 * examens + 3 * int(gagnees)


def _adapter_non_eleve(user, t: dict) -> dict:
    """Un professeur n'est pas dans le classement élève : on ne l'invente pas."""
    from ..creatif import niveau_pour

    xp = _xp_personnel(user)
    t = dict(t)
    t["xp"] = xp
    t["niveau"] = niveau_pour(xp)
    t["rang"] = None
    t["total_eleves"] = 0
    t["classement"] = []
    t["mienne"] = None
    t["adulte"] = True          # pas de rang d'élève : le bloc classement est masqué
    return t


def _pilotage_staff(user) -> dict:
    """Chiffres RÉELS du fondateur — aucun XP, aucune série, aucun défi.

    Build 1.027.0 — l'écran créatif affichait au personnel « Module en cours
    0 % », « Relevez le défi +20 XP » et « série de 1 jour » alors qu'il ne
    suit aucun cours. Cette variante ne montre que ce qu'il pilote vraiment :
    des comptes, des copies, des cours, des sessions. Chaque valeur vient
    d'une requête ; une valeur indisponible reste à 0, jamais inventée.
    Le professeur voit son périmètre : ses copies (``peut_noter``), ses cours.
    """
    from datetime import timedelta

    from ..models import (
        Announcement, Assignment, AssignmentSubmission, Exercise, Lesson, Module,
        ROLE_ADMIN, ROLE_SUPER_ADMIN, ROLE_USER, AuthSession, User,
        utcnow as _now,
    )
    from ..devoirs import peut_noter

    maintenant = _now()
    debut_semaine = maintenant - timedelta(days=7)
    seuil_online = maintenant - timedelta(
        seconds=current_app.config.get("PRESENCE_ONLINE_SECONDS", 120))

    def _compter(modele, *criteres):
        try:
            return db.session.query(func.count(modele.id)).filter(*criteres).scalar() or 0
        except Exception:                      # pragma: no cover - jamais bloquant
            return 0

    eleves = _compter(User, User.role == ROLE_USER)
    professeurs = _compter(User, User.role == ROLE_ADMIN)
    admins = _compter(User, User.role == ROLE_SUPER_ADMIN)
    en_ligne = _compter(User, User.last_seen_at >= seuil_online)
    # Les arrivées ne concernent que le fondateur : un professeur ne crée pas
    # de comptes, il n'a donc rien à surveiller de ce côté.
    inscriptions = (_compter(User, User.created_at >= debut_semaine)
                    if getattr(user, "is_super_admin", False) else 0)

    from ..ownership import owned_module_ids

    fondateur = bool(getattr(user, "is_super_admin", False))
    # Règle de propriété unique du site : ``created_by`` (app/ownership.py).
    siens = owned_module_ids(user)
    limite = [] if siens is None else [Module.id.in_(siens)]
    modules = _compter(Module, Module.status == "published", *limite)
    limite_lecon = [] if siens is None else [Lesson.module_id.in_(siens)]
    limite_exo = [] if siens is None else [Exercise.module_id.in_(siens)]
    lecons = _compter(Lesson, Lesson.published.is_(True), *limite_lecon)
    exercices = _compter(Exercise, Exercise.published.is_(True), *limite_exo)
    annonces = _compter(Announcement, Announcement.published.is_(True))

    devoirs_ouverts = _compter(Assignment, Assignment.status == "publie")
    derniers_rendus = []
    try:
        rendus = (AssignmentSubmission.query
                  .filter(AssignmentSubmission.score.is_(None))
                  .order_by(AssignmentSubmission.submitted_at.desc().nullslast())
                  .all())
        miens = [r for r in rendus if r.assignment and peut_noter(user, r.assignment)]
        a_noter = len(miens)
        # Le professeur voit les copies qui l'attendent, la plus récente d'abord.
        derniers_rendus = [
            {
                "eleve": (r.student.full_name or r.student.username) if r.student else "Élève",
                "devoir": r.assignment.title if r.assignment else "Devoir",
                "quand": r.submitted_at,
            }
            for r in miens[:6]
        ]
    except Exception:                          # pragma: no cover
        a_noter = 0

    sessions_actives = _compter(
        AuthSession,
        AuthSession.revoked_at.is_(None),
        AuthSession.expires_at > maintenant,
    )

    # Ce qui demande une décision, dans l'ordre de gravité.
    actions = []
    if a_noter:
        actions.append({"texte": f"{a_noter} copie{accord_texte(a_noter)} à noter",
                        "detail": "Des élèves attendent une note.",
                        "icone": "clipboard", "url": url_for("devoirs.admin_index")})
    if inscriptions:
        actions.append({"texte": f"{inscriptions} compte{accord_texte(inscriptions)} créé{accord_texte(inscriptions)} ces 7 jours",
                        "detail": "De nouveaux comptes viennent d'arriver.",
                        "icone": "users", "url": url_for("admin.users")})
    if not actions:
        actions.append({"texte": "Rien n'attend de décision",
                        "detail": "Aucune copie à noter, aucune inscription nouvelle.",
                        "icone": "check-circle", "url": url_for("admin.dashboard")})

    # Les cinq derniers comptes créés — le fondateur seul vérifie qui entre.
    try:
        derniers = (User.query.order_by(User.created_at.desc()).limit(5).all()
                    if fondateur else [])
    except Exception:                          # pragma: no cover
        derniers = []

    return {
        "staff": True,
        "fondateur": fondateur,
        "adulte": True,
        "eleves": eleves,
        "professeurs": professeurs,
        "admins": admins,
        "en_ligne": en_ligne,
        "inscriptions": inscriptions,
        "modules": modules,
        "lecons": lecons,
        "exercices": exercices,
        "annonces": annonces,
        "devoirs_ouverts": devoirs_ouverts,
        "a_noter": a_noter,
        "sessions_actives": sessions_actives,
        "actions": actions,
        "derniers_comptes": derniers,
        "derniers_rendus": derniers_rendus,
    }


def accord_texte(nombre) -> str:
    """« s » quand il y en a plusieurs — jamais « 2 copie(s) »."""
    try:
        return "s" if int(nombre or 0) > 1 else ""
    except (TypeError, ValueError):
        return ""


@bp.route("/tableau-de-bord-creatif")
@login_required
def tableau():
    # Le bouton « lune » de l'en-tête renvoie vers la présentation historique.
    if request.args.get("style") == "classique":
        return redirect(url_for("user.dashboard"))

    user = g.user
    if user.role == ROLE_USER:
        donnees = tableau_de_bord(user)
        donnees["adulte"] = False
    else:
        # Ni élève : le personnel pilote, il ne « suit » pas de cours.
        donnees = _pilotage_staff(user)

    from ..version import BUILD, BUILD_NAME

    return render_template(
        "creatif/tableau.html",
        t=donnees,
        initiales="".join(p[0] for p in (user.full_name or user.username).split()[:2]).upper(),
        prenom=(user.full_name or user.username).split()[0].title(),
        role_label=ROLE_COURT.get(user.role, ROLE_LABELS.get(user.role, user.role)),
        endpoints=set(current_app.view_functions),
        version_libelle=f"V3.6 build {BUILD}",
        build_name=BUILD_NAME,
        maintenant=utcnow(),
    )
