# -*- coding: utf-8 -*-
"""Palette de commandes (V3.4) — « Ctrl + K » partout dans la plateforme.

Le fondateur voulait un site « moderne ». Une palette de commandes est
aujourd'hui le geste attendu sur les applications sérieuses (Notion, GitHub,
Linear…) : **Ctrl/⌘ + K** ouvre un champ unique qui mène à n'importe quelle page,
n'importe quel cours, n'importe quelle leçon, n'importe quelle personne —
au clavier, sans quitter le clavier.

Tout est calculé **côté serveur**, avec les droits de la personne connectée :

* les pages proposées dépendent du rôle (élève, professeur, fondateur) ;
* les cours suivent la règle des niveaux (V3.3) ;
* les personnes suivent la règle de la messagerie (V3.3 build 01).

Aucune donnée n'est exposée à qui n'y a pas droit : la recherche passe par les
mêmes filtres que le reste de l'application.
"""
from __future__ import annotations

from flask import Blueprint, g, jsonify, request, url_for
from sqlalchemy import or_

from .extensions import db
from .levels import restrict_modules
from .messaging import personnes_visibles
from .models import Category, Lesson, Module, STATUS_ACTIVE, Subject, User
from .security.core import login_required

bp = Blueprint("palette", __name__)

MAX_PAR_GROUPE = 5


def _page(titre: str, endpoint: str, icone: str = "arrow-right", mots: str = "", **params) -> dict | None:
    """Une entrée de navigation, ou None si la page n'existe pas pour ce rôle."""
    try:
        lien = url_for(endpoint, **params)
    except Exception:                      # page absente d'une version ancienne
        return None
    return {"label": titre, "href": lien, "icon": icone, "keywords": mots,
            "group": "Pages"}


def _pages_eleve() -> list[dict]:
    eleve = [
        _page("Accueil", "user.dashboard", "home", "tableau de bord espace"),
        _page("Mes cours", "learning.catalog", "book", "catalogue modules matieres"),
        _page("Modules d'étude", "learning.resources", "layers", "ressources fichiers"),
        _page("Exercices", "learning.exercises", "clipboard", "evaluations qcm"),
        _page("Examens trimestriels", "exam.index", "award", "examen note"),
        _page("Battle", "social.battle_home", "zap", "duel quiz defi"),
        _page("Classement", "user.leaderboard", "trophy", "points rang"),
        _page("Ma progression", "user.my_progress", "activity", "avancement"),
        _page("Mes résultats", "learning.results", "chart", "notes"),
        _page("Mon bulletin", "user.my_bulletin", "award", "releve notes rang"),
        _page("Mon historique", "user.history", "history", "journal"),
        _page("Messages", "social.messages", "message", "salon discussion chat prive"),
        _page("Élèves en ligne", "user.online_users", "users", "classe presence"),
        _page("Annonces", "user.announcements", "bell", "communication"),
        _page("Mon profil", "user.profile", "user", "compte avatar"),
        _page("Paramètres", "user.settings", "settings", "theme preferences"),
        _page("Notifications", "notifications.index", "bell", "alertes"),
        _page("Mot de passe", "auth.change_password", "lock", "securite"),
        _page("À-propos", "public.about", "info", "fondateur aupairworldmada contact"),
    ]
    return [p for p in eleve if p]


def _pages_admin() -> list[dict]:
    pages = [
        _page("Tableau de bord", "admin.dashboard", "home", "accueil"),
        _page("Gestion des élèves", "admin.users", "users", "comptes eleves"),
        _page("Niveaux des élèves", "admin.levels", "award", "classe groupe"),
        _page("Mes cours", "admin.courses", "book", "gestion cours"),
        _page("Gestion des modules", "admin.modules", "layers", "lecons"),
        _page("Exercices et évaluations", "admin.exercises", "clipboard", "qcm"),
        _page("Examens trimestriels", "admin.exams", "award", "note"),
        _page("Résultats des élèves", "admin.grades", "chart", "notes"),
        _page("Bulletins", "admin.bulletins", "award", "releve"),
        _page("Liste de classe", "admin.class_list", "users", "eleves"),
        _page("Progression pédagogique", "admin.progression", "activity", "suivi"),
        _page("Messages", "social.messages", "message", "salon chat"),
        _page("Élèves en ligne", "user.online_users", "users", "presence"),
        _page("Annonces", "admin.announcements", "megaphone", "communication"),
        _page("Gestion des Battle", "admin.battles", "zap", "quiz"),
        _page("Statistiques de classe", "admin.statistics", "chart", "chiffres"),
        _page("Mon profil", "user.profile", "user", "compte"),
        _page("Notifications", "notifications.index", "bell", "alertes"),
        _page("Mot de passe", "auth.change_password", "lock", "securite"),
        _page("À-propos", "public.about", "info", "fondateur"),
    ]
    return [p for p in pages if p]


def _pages_fondateur() -> list[dict]:
    pages = [
        _page("Tableau de bord", "admin.dashboard", "home", "accueil"),
        _page("Gestion des administrateurs", "admin.admins", "shield", "professeurs"),
        _page("Gestion des élèves", "admin.users", "users", "comptes"),
        _page("Niveaux des élèves", "admin.levels", "award", "classe groupe"),
        _page("Ajout des cours", "admin.course_new", "plus", "nouveau cours"),
        _page("Gestion des cours", "admin.courses", "book", "cours"),
        _page("Gestion des modules", "admin.modules", "layers", "lecons"),
        _page("Exercices et évaluations", "admin.exercises", "clipboard", "qcm"),
        _page("Examens trimestriels", "admin.exams", "award", "note"),
        _page("Résultats des élèves", "admin.grades", "chart", "notes"),
        _page("Bulletins", "admin.bulletins", "award", "releve"),
        _page("Liste de classe", "admin.class_list", "users", "eleves"),
        _page("Messages", "social.messages", "message", "salon"),
        _page("Messages des utilisateurs", "admin.user_messages", "message", "dialogue eleves"),
        _page("Élèves en ligne", "user.online_users", "users", "presence"),
        _page("Surveillance des activités", "admin.sessions", "activity", "sessions appareils"),
        _page("Gestion des Battle", "admin.battles", "zap", "quiz"),
        _page("Annonces", "admin.announcements", "megaphone", "communication"),
        _page("Statistiques générales", "admin.statistics", "chart", "chiffres"),
        _page("Rôles & permissions", "admin.roles", "key", "droits"),
        _page("Journal d'audit", "admin.audit", "eye", "tracabilite"),
        _page("Historique des connexions", "admin.connections", "clock", "sessions"),
        _page("Demandes", "admin.reset_requests", "refresh", "mot de passe"),
        _page("Paramètres généraux", "admin.settings", "settings", "reglages"),
        _page("Sauvegardes", "admin.backups", "download", "base de donnees"),
        _page("Mon profil", "user.profile", "user", "compte"),
        _page("Notifications", "notifications.index", "bell", "alertes"),
        _page("Mot de passe", "auth.change_password", "lock", "securite"),
    ]
    return [p for p in pages if p]


def pages_pour(user) -> list[dict]:
    if user.is_super_admin:
        return _pages_fondateur()
    if user.is_admin:
        return _pages_admin()
    return _pages_eleve()


def _normalise(texte: str) -> str:
    return (texte or "").strip().lower()


def _correspond(label: str, mots: str, q: str) -> bool:
    q = _normalise(q)
    return q in _normalise(label) or q in _normalise(mots)


@bp.route("/api/palette")
@login_required
def api_palette():
    """Pages, cours, leçons et personnes — filtrés par les droits de la personne."""
    q = (request.args.get("q") or "").strip()[:60]
    pages = pages_pour(g.user)
    resultat: list[dict] = []

    # --- 1. Pages (dès l'ouverture, puis filtrées par la saisie) --------------
    trouvees = [p for p in pages if not q or _correspond(p["label"], p["keywords"], q)]
    # Sans saisie, la palette montre d'abord les raccourcis les plus utiles.
    if not q:
        priorite = ("Accueil", "Messages", "Mes cours", "Tableau de bord",
                    "Élèves en ligne", "Notifications", "Mon profil")
        trouvees.sort(key=lambda p: priorite.index(p["label"])
                      if p["label"] in priorite else len(priorite))
    resultat.extend(trouvees[:MAX_PAR_GROUPE + 2])

    if not q:
        return jsonify({"ok": True, "q": q, "results": resultat, "total": len(resultat)})

    # --- 2. Cours visibles (règle des niveaux) --------------------------------
    modules = restrict_modules(
        Module.query.filter(Module.status != "archived",
                            Module.title.ilike(f"%{q}%")), g.user
    ).order_by(Module.order_index.asc(), Module.title.asc()).limit(MAX_PAR_GROUPE).all()
    for module in modules:
        try:
            lien = url_for("learning.module_detail", slug=module.slug)
        except Exception:
            continue
        resultat.append({
            "label": module.title, "href": lien, "icon": "book", "group": "Cours",
            "hint": f"Cours · {module.level_label}",
        })

    # --- 2 bis. Sous-catégories et matières (V3.5) ----------------------------
    # La navigation du catalogue est descendante : matière → sous-catégorie.
    # La palette suit la même logique pour rester cohérente.
    matieres = (Subject.query.filter(Subject.is_active.is_(True),
                                     Subject.name.ilike(f"%{q}%"))
                .order_by(Subject.order_index.asc()).limit(MAX_PAR_GROUPE).all())
    for matiere in matieres:
        try:
            lien = url_for("learning.catalog", matiere=matiere.slug)
        except Exception:
            continue
        resultat.append({
            "label": matiere.name, "href": lien, "icon": "grid", "group": "Matières",
            "hint": "Matière · tous les cours",
        })

    categories = (Category.query.filter(Category.name.ilike(f"%{q}%"))
                  .order_by(Category.order_index.asc()).limit(MAX_PAR_GROUPE * 2).all())
    vues_categories = 0
    for categorie in categories:
        if vues_categories >= MAX_PAR_GROUPE:
            break
        # Une sous-catégorie n'est proposée que si elle contient un cours que
        # cette personne peut réellement ouvrir (niveau + matière active).
        contient = restrict_modules(
            Module.query.filter(Module.category_id == categorie.id,
                                Module.status == "published"), g.user
        ).first()
        if not contient:
            continue
        params = {"cat": categorie.slug}
        matiere_id = categorie.subject_id or contient.subject_id
        if matiere_id:
            matiere = db.session.get(Subject, matiere_id)
            if matiere is not None and matiere.is_active:
                params["matiere"] = matiere.slug
        try:
            lien = url_for("learning.catalog", **params)
        except Exception:
            continue
        resultat.append({
            "label": categorie.name, "href": lien, "icon": "layers", "group": "Sous-catégories",
            "hint": "Sous-catégorie · cours",
        })
        vues_categories += 1

    # --- 3. Leçons visibles ---------------------------------------------------
    lecons = (Lesson.query.join(Module, Lesson.module_id == Module.id)
              .filter(Lesson.published.is_(True), Lesson.title.ilike(f"%{q}%")))
    lecons = restrict_modules(lecons, g.user).limit(MAX_PAR_GROUPE * 2).all()
    vues = 0
    for lecon in lecons:
        if vues >= MAX_PAR_GROUPE:
            break
        try:
            lien = url_for("learning.lesson", slug=lecon.module.slug, lesson_id=lecon.id)
        except Exception:
            continue
        resultat.append({
            "label": lecon.title, "href": lien, "icon": "file", "group": "Leçons",
            "hint": lecon.module.title if lecon.module else "",
        })
        vues += 1

    # --- 4. Personnes joignables (règle de la messagerie) ---------------------
    if len(q) >= 2:
        candidats = (User.query
                     .filter(User.status == STATUS_ACTIVE, User.id != g.user.id)
                     .filter(or_(User.full_name.ilike(f"%{q}%"),
                                 User.username.ilike(f"%{q}%"),
                                 User.pseudo.ilike(f"%{q}%")))
                     .limit(40).all())
        joignables = {p.id for p in personnes_visibles(g.user)}
        vus = 0
        for personne in candidats:
            if vus >= MAX_PAR_GROUPE:
                break
            if personne.id not in joignables:
                continue
            resultat.append({
                "label": personne.full_name or personne.username,
                "href": url_for("user.member", username=personne.username),
                "icon": "user", "group": "Personnes",
                "hint": etiquette_rapide(personne),
            })
            vus += 1

    return jsonify({"ok": True, "q": q, "results": resultat, "total": len(resultat)})


def etiquette_rapide(personne: User) -> str:
    """Petite ligne sous le nom dans la palette : rôle + classe."""
    from .models import ROLE_LABELS
    role = ROLE_LABELS.get(personne.role, personne.role)
    classe = " · ".join(x for x in (personne.study_level, 
                                    f"Groupe {personne.class_group}" if personne.class_group else "")
                        if x)
    return f"{role} · {classe}" if classe else role
