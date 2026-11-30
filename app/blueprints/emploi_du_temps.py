# -*- coding: utf-8 -*-
"""EMPLOI DU TEMPS — routes (build 1.009.0).

* ``/emploi-du-temps``      — la semaine vue par l'élève (ou par le personnel) ;
* ``/emploi-du-temps.ics``  — le même emploi du temps, importable dans un agenda ;
* ``/admin/emploi-du-temps`` — création et suppression des créneaux.

Le contrôle de chevauchement est fait **côté serveur** (:func:`conflit`) :
l'interface ne fait que l'expliquer.
"""
from __future__ import annotations

from flask import (
    Blueprint, abort, current_app, flash, g, make_response, redirect, render_template,
    request, url_for,
)
from ..emploi_du_temps import (
    conflit, creneaux_visibles, grille, prochain_cours, valider_creneau, vers_ics,
)
from ..extensions import db
from ..models import (JOURS_SEMAINE, ROLE_USER, SCHOOL_LEVELS, Module, ScheduleSlot,
                      Subject, User,
                      normalize_level, utcnow)
from ..ownership import can_manage_module, owned_module_ids, sees_everything
from ..security.core import admin_required, limiter, log_audit

bp = Blueprint("emploi_du_temps", __name__)


def _minutes(valeur: str) -> int | None:
    """« 08:30 » ou « 8h30 » → 510 ; ``None`` si illisible."""
    texte = (valeur or "").strip().lower().replace("h", ":")
    if not texte or ":" not in texte:
        return None
    heures, _, minutes = texte.partition(":")
    try:
        h, m = int(heures), int(minutes or 0)
    except ValueError:
        return None
    if not (0 <= h <= 23 and 0 <= m <= 59):
        return None
    return h * 60 + m


def _prevenir_eleves(creneau: ScheduleSlot) -> int:
    """Prévient les élèves concernés qu'un créneau vient d'être publié.

    Les élèves du niveau reçoivent une notification qui pointe vers l'emploi
    du temps ; un créneau « tous niveaux » prévient tout le monde. Aucune
    donnée n'est créée si personne n'est concerné.
    """
    from ..notifications import notify_many
    from ..models import STATUS_ACTIVE

    niveau = normalize_level(creneau.level or "")
    requete = User.query.filter(User.status == STATUS_ACTIVE, User.role == ROLE_USER)
    if niveau:
        eleves = [u.id for u in requete.all()
                  if normalize_level(u.study_level or "") == niveau]
    else:
        eleves = [u.id for u in requete.all()]
    if not eleves:
        return 0
    titre = creneau.module.title if creneau.module else "Cours"
    return notify_many(
        eleves, "emploi_du_temps",
        f"Emploi du temps : {titre}",
        f"{JOURS_SEMAINE[creneau.weekday]} {creneau.plage}"
        + (f" · {creneau.room}" if creneau.room else "")
        + (f" · {niveau}" if niveau else " · tous les niveaux"),
        url_for("emploi_du_temps.index"),
        actor=g.user, icon="calendar",
        dedupe_key=f"edt:{creneau.id}", dedupe_hours=1,
    )


def _modules_gerables() -> list[Module]:
    """Les cours pour lesquels cette personne peut publier un créneau.

    * **Fondateur** : tous les cours.
    * **Professeur** : ses propres cours (V3.0). S'il n'en a encore aucun, on
      lui propose ceux de **sa matière** (`professor_subject`) : sans cela, le
      formulaire restait vide et aucun emploi du temps ne pouvait être envoyé
      aux élèves. Il ne voit toujours pas les cours des autres matières.
    """
    requete = Module.query.filter(Module.status != "archive")
    ids = owned_module_ids(g.user)
    if ids is not None:
        matiere = getattr(g.user, "professor_subject_id", None)
        siens = list(ids or [])
        if siens:
            requete = requete.filter(Module.id.in_(siens))
        elif matiere:
            requete = requete.filter(Module.subject_id == matiere)
        else:
            requete = requete.filter(Module.id.in_([-1]))
    return requete.order_by(Module.title).all()


def _peut_publier(module: Module | None) -> bool:
    """Le cours est-il gérable par la personne connectée (créneau) ?"""
    if module is None:
        return False
    if can_manage_module(g.user, module):
        return True
    matiere = getattr(g.user, "professor_subject_id", None)
    return bool(matiere) and module.subject_id == matiere


@bp.route("/emploi-du-temps")
def index():
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))

    creneaux = creneaux_visibles(g.user)
    return render_template(
        "emploi_du_temps/index.html",
        semaine=grille(creneaux),
        total=len(creneaux),
        prochain=prochain_cours(creneaux),
        peut_gerer=g.user.role != ROLE_USER,
        niveau=(g.user.study_level or "").strip() if g.user.role == ROLE_USER else "",
    )


@bp.route("/emploi-du-temps.ics")
def export_ics():
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    creneaux = creneaux_visibles(g.user)
    contenu = vers_ics(creneaux, domaine=current_app.config.get("SITE_NAME", "ticmaster"))
    reponse = make_response(contenu)
    reponse.headers["Content-Type"] = "text/calendar; charset=utf-8"
    reponse.headers["Content-Disposition"] = 'attachment; filename="emploi-du-temps.ics"'
    reponse.headers["Cache-Control"] = "no-store"
    return reponse


@bp.route("/admin/emploi-du-temps")
@admin_required
def admin_index():
    creneaux = creneaux_visibles(g.user)   # déjà triés (jour, heure)
    return render_template(
        "admin/emploi_du_temps.html",
        semaine=grille(creneaux, avec_dimanche=True),
        total=len(creneaux),
        modules=_modules_gerables(),
        jours=JOURS_SEMAINE,
        niveaux=SCHOOL_LEVELS,
        matieres=Subject.query.order_by(Subject.name).all(),
    )


@bp.route("/admin/emploi-du-temps/nouveau", methods=["POST"])
@admin_required
def admin_creer():
    if limiter.hit(f"edt:creer:{g.user.id}", 60, 3600):
        flash("Trop de créneaux créés en peu de temps. Réessayez plus tard.", "error")
        return redirect(url_for("emploi_du_temps.admin_index"))

    module = db.session.get(Module, request.form.get("module_id", type=int) or 0)
    if not _peut_publier(module):
        flash("Choisissez un cours dont vous avez la responsabilité.", "error")
        return redirect(url_for("emploi_du_temps.admin_index"))

    jour = request.form.get("weekday", type=int)
    debut = _minutes(request.form.get("start") or "")
    fin = _minutes(request.form.get("end") or "")
    # Build 1.017.0 — le niveau est ramené à son écriture officielle
    # (« 6eme » → « 6ème »). C'est ce qui rend le créneau visible par les
    # élèves de ce niveau, quelle que soit la façon dont il a été saisi.
    saisie = (request.form.get("level") or "").strip()[:32]
    niveau = normalize_level(saisie)
    if saisie and not niveau:
        flash(f"Niveau « {saisie} » non reconnu : choisissez-le dans la liste.", "error")
        return redirect(url_for("emploi_du_temps.admin_index"))

    erreur = valider_creneau(jour, debut, fin, niveau, module.id)
    if erreur:
        flash(erreur, "error")
        return redirect(url_for("emploi_du_temps.admin_index"))

    existant = conflit(jour, debut, fin, niveau)
    if existant:
        flash(
            f"Créneau refusé : « {existant.module.title if existant.module else 'cours'} » "
            f"occupe déjà {JOURS_SEMAINE[jour]} de {existant.debut} à {existant.fin} "
            f"pour ce niveau.", "error")
        return redirect(url_for("emploi_du_temps.admin_index"))

    creneau = ScheduleSlot(
        module_id=module.id, subject_id=module.subject_id, level=niveau,
        weekday=jour, start_min=debut, end_min=fin,
        room=(request.form.get("room") or "").strip()[:60],
        note=(request.form.get("note") or "").strip()[:190],
        created_by=g.user.id,
    )
    db.session.add(creneau)
    db.session.commit()
    log_audit("emploi_du_temps.creer", target=module.title,
              details=f"creneau={creneau.id} jour={jour} {creneau.plage} niveau={niveau or 'tous'}")
    _prevenir_eleves(creneau)
    flash(f"Créneau ajouté : {JOURS_SEMAINE[jour]} {creneau.plage}.", "success")
    return redirect(url_for("emploi_du_temps.admin_index"))


@bp.route("/admin/emploi-du-temps/<int:creneau_id>/supprimer", methods=["POST"])
@admin_required
def admin_supprimer(creneau_id: int):
    creneau = db.session.get(ScheduleSlot, creneau_id) or abort(404)
    if not sees_everything(g.user):
        module = creneau.module
        if not module or not can_manage_module(g.user, module):
            abort(403)

    resume = f"{creneau.jour_libelle} {creneau.plage}"
    titre = creneau.module.title if creneau.module else "—"
    db.session.delete(creneau)
    db.session.commit()
    log_audit("emploi_du_temps.supprimer", target=titre, details=resume)
    flash(f"Créneau supprimé ({resume}).", "success")
    return redirect(url_for("emploi_du_temps.admin_index"))


@bp.route("/admin/emploi-du-temps/export.csv")
@admin_required
def admin_export():
    import csv
    import io

    creneaux = creneaux_visibles(g.user)   # déjà triés (jour, heure)
    tampon = io.StringIO()
    ecrivain = csv.writer(tampon, delimiter=";")
    ecrivain.writerow(["TIC MASTER — emploi du temps"])
    ecrivain.writerow([f"Export du {utcnow():%d/%m/%Y %H:%M} (UTC)"])
    ecrivain.writerow([])
    ecrivain.writerow(["Jour", "Début", "Fin", "Cours", "Matière", "Niveau", "Salle", "Note"])
    for creneau in creneaux:
        ecrivain.writerow([
            creneau.jour_libelle, creneau.debut, creneau.fin,
            creneau.module.title if creneau.module else "",
            creneau.subject.name if creneau.subject else "",
            creneau.level or "Tous niveaux",
            creneau.room or "", creneau.note or "",
        ])
    reponse = make_response("\ufeff" + tampon.getvalue())
    reponse.headers["Content-Type"] = "text/csv; charset=utf-8"
    reponse.headers["Content-Disposition"] = 'attachment; filename="emploi-du-temps.csv"'
    reponse.headers["Cache-Control"] = "no-store"
    log_audit("emploi_du_temps.export", details=f"{len(creneaux)} créneaux")
    return reponse
