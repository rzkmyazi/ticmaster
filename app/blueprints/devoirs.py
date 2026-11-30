# -*- coding: utf-8 -*-
"""Blueprint DEVOIRS (build 1.007.0).

Deux familles de routes :

* ``/devoirs…``       — l'élève consulte, dépose et relit sa correction ;
* ``/admin/devoirs…`` — le professeur publie, modifie, archive et note.

Chaque route ``/admin`` reprend le décorateur ``admin_required`` : aucune
action d'écriture n'est accessible depuis l'interface élève.
"""
from __future__ import annotations

import csv
import io
from datetime import datetime

from flask import (
    Blueprint, abort, flash, g, make_response, redirect, render_template, request,
    send_file, url_for,
)
from sqlalchemy import func

from ..devoirs import (
    chemin_rendu, devoirs_visibles, echeance_lisible, enregistrer_rendu, noter_rendu,
    peut_noter, peut_rendre, peut_voir_devoir, publier, taille_lisible,
)
from ..extensions import db
from ..models import Assignment, AssignmentSubmission, Module, User, utcnow
from ..ownership import can_manage_module, owned_module_ids, sees_everything
from ..security.core import admin_required, limiter, log_audit

bp = Blueprint("devoirs", __name__)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _devoir_ou_404(devoir_id: int) -> Assignment:
    devoir = db.session.get(Assignment, devoir_id)
    if not devoir:
        abort(404)
    return devoir


def _devoir_admin(devoir_id: int) -> Assignment:
    devoir = _devoir_ou_404(devoir_id)
    if not peut_noter(g.user, devoir):
        abort(403)
    return devoir


def _modules_gerables() -> list[Module]:
    requete = Module.query.filter(Module.status != "archive")
    ids = owned_module_ids(g.user)
    if ids is not None:
        requete = requete.filter(Module.id.in_(ids or [-1]))
    return requete.order_by(Module.subject_id, Module.order_index).all()


def _lire_date(valeur: str):
    valeur = (valeur or "").strip()
    if not valeur:
        return None
    for format_ in ("%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(valeur, format_)
        except ValueError:
            continue
    return None


# ---------------------------------------------------------------------------
# Côté élève
# ---------------------------------------------------------------------------
def _compter_a_rendre(user) -> int:
    """Nombre de devoirs publiés que cet élève n'a pas encore rendus.

    Build 1.026.0 — sert à la pastille de l'onglet « Devoirs ». Une seule
    requête, aucun calcul lourd, et jamais d'erreur remontée à la page.
    """
    from ..models import AssignmentSubmission

    if not user or getattr(user, "is_admin", False):
        return 0
    try:
        publies = (devoirs_visibles(user)
                   .filter(Assignment.status == "publie")
                   .with_entities(Assignment.id).all())
        if not publies:
            return 0
        ids = [ligne[0] for ligne in publies]
        rendus = {
            r.assignment_id
            for r in AssignmentSubmission.query
            .filter(AssignmentSubmission.user_id == user.id,
                    AssignmentSubmission.assignment_id.in_(ids)).all()
        }
        return sum(1 for i in ids if i not in rendus)
    except Exception:  # pragma: no cover - une pastille ne casse jamais une page
        return 0


@bp.route("/devoirs")
def index():
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))

    devoirs = devoirs_visibles(g.user).order_by(
        Assignment.due_at.is_(None), Assignment.due_at.asc(), Assignment.created_at.desc()
    ).all()

    maintenant = utcnow()
    a_faire, rendus, notes = [], [], []
    for devoir in devoirs:
        rendu = devoir.rendu_de(g.user.id)
        ligne = {
            "devoir": devoir,
            "rendu": rendu,
            "echeance": echeance_lisible(devoir, maintenant),
            "ouvert": peut_rendre(devoir, rendu, maintenant)[0],
        }
        if rendu is not None and rendu.est_note:
            notes.append(ligne)
        elif rendu is not None:
            rendus.append(ligne)
        else:
            a_faire.append(ligne)

    return render_template(
        "devoirs/index.html",
        a_faire=a_faire, rendus=rendus, notes=notes,
        total=len(a_faire) + len(rendus) + len(notes),
    )


@bp.route("/devoirs/<int:devoir_id>")
def detail(devoir_id: int):
    devoir = _devoir_ou_404(devoir_id)
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    if not peut_voir_devoir(g.user, devoir) and devoir.rendu_de(g.user.id) is None:
        abort(403)

    rendu = devoir.rendu_de(g.user.id)
    autorise, raison = peut_rendre(devoir, rendu)
    return render_template(
        "devoirs/detail.html",
        devoir=devoir, rendu=rendu,
        echeance=echeance_lisible(devoir),
        peut_deposer=autorise, raison_blocage=raison,
        taille_lisible=taille_lisible,
    )


@bp.route("/devoirs/<int:devoir_id>/rendre", methods=["POST"])
def rendre(devoir_id: int):
    devoir = _devoir_ou_404(devoir_id)
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    if not peut_voir_devoir(g.user, devoir):
        abort(403)
    if limiter.hit(f"devoir:rendu:{g.user.id}", 30, 3600):
        flash("Trop de dépôts en peu de temps. Réessayez dans quelques minutes.", "error")
        return redirect(url_for("devoirs.detail", devoir_id=devoir.id))

    rendu, erreur = enregistrer_rendu(
        devoir, g.user, request.form.get("body") or "", request.files.get("fichier")
    )
    if erreur:
        flash(erreur, "error")
        return redirect(url_for("devoirs.detail", devoir_id=devoir.id))

    flash("Votre travail a bien été déposé." if rendu is not None else "Travail enregistré.",
          "success")
    return redirect(url_for("devoirs.detail", devoir_id=devoir.id))


@bp.route("/devoirs/rendu/<int:rendu_id>/fichier")
def fichier(rendu_id: int):
    rendu = db.session.get(AssignmentSubmission, rendu_id) or abort(404)
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    autorise = g.user.id == rendu.user_id or peut_noter(g.user, rendu.assignment)
    if not autorise:
        abort(403)

    chemin = chemin_rendu(rendu)
    if not chemin:
        abort(404)
    return send_file(chemin, as_attachment=True,
                     download_name=rendu.file_name or chemin.name, max_age=0)


# ---------------------------------------------------------------------------
# Côté professeur / fondateur
# ---------------------------------------------------------------------------
@bp.route("/admin/devoirs")
@admin_required
def admin_index():
    requete = devoirs_visibles(g.user, inclure_archives=True)
    statut = request.args.get("statut") or ""
    if statut in ("brouillon", "publie", "archive"):
        requete = requete.filter(Assignment.status == statut)

    devoirs = requete.order_by(Assignment.created_at.desc()).all()

    identifiants = [d.id for d in devoirs] or [-1]
    compteurs = dict(
        db.session.query(AssignmentSubmission.assignment_id, func.count(AssignmentSubmission.id))
        .filter(AssignmentSubmission.assignment_id.in_(identifiants))
        .group_by(AssignmentSubmission.assignment_id).all()
    )
    notes = dict(
        db.session.query(AssignmentSubmission.assignment_id, func.count(AssignmentSubmission.id))
        .filter(AssignmentSubmission.assignment_id.in_(identifiants),
                AssignmentSubmission.graded_at.isnot(None))
        .group_by(AssignmentSubmission.assignment_id).all()
    )

    lignes = [
        {"devoir": devoir, "rendus": compteurs.get(devoir.id, 0),
         "notes": notes.get(devoir.id, 0), "echeance": echeance_lisible(devoir)}
        for devoir in devoirs
    ]
    return render_template("admin/devoirs.html", lignes=lignes, statut=statut,
                           modules=_modules_gerables())


@bp.route("/admin/devoirs/nouveau", methods=["POST"])
@admin_required
def admin_creer():
    if limiter.hit(f"devoir:creer:{g.user.id}", 60, 3600):
        flash("Trop de créations en peu de temps. Réessayez plus tard.", "error")
        return redirect(url_for("devoirs.admin_index"))

    module_id = request.form.get("module_id", type=int)
    module = db.session.get(Module, module_id) if module_id else None
    if not module or not can_manage_module(g.user, module):
        flash("Choisissez un cours dont vous avez la responsabilité.", "error")
        return redirect(url_for("devoirs.admin_index"))

    titre = (request.form.get("title") or "").strip()
    if len(titre) < 3:
        flash("Le titre du devoir est trop court.", "error")
        return redirect(url_for("devoirs.admin_index"))

    maximum = request.form.get("max_score", type=int) or 20
    devoir = Assignment(
        module_id=module.id, subject_id=module.subject_id, created_by=g.user.id,
        title=titre[:190],
        instructions=(request.form.get("instructions") or "").strip()[:20000],
        due_at=_lire_date(request.form.get("due_at") or ""),
        max_score=max(1, min(100, maximum)),
        allow_late=request.form.get("allow_late") == "1",
        require_file=request.form.get("require_file") == "1",
        status="brouillon",
    )
    db.session.add(devoir)
    db.session.commit()
    log_audit("devoir.creer", target=devoir.title, details=f"devoir={devoir.id} module={module.id}")

    if request.form.get("publier") == "1":
        publier(devoir, g.user)
        flash(f"Devoir créé et publié — {module.title}.", "success")
    else:
        flash("Devoir enregistré en brouillon : publiez-le pour le rendre visible.", "success")
    return redirect(url_for("devoirs.admin_detail", devoir_id=devoir.id))


@bp.route("/admin/devoirs/<int:devoir_id>")
@admin_required
def admin_detail(devoir_id: int):
    devoir = _devoir_admin(devoir_id)
    eleves = User.query.filter(User.role == "user").order_by(User.full_name, User.username).all()
    rendus = {r.user_id: r for r in devoir.submissions}
    return render_template(
        "admin/devoir_detail.html",
        devoir=devoir, eleves=eleves, rendus=rendus,
        echeance=echeance_lisible(devoir), taille_lisible=taille_lisible,
    )


@bp.route("/admin/devoirs/<int:devoir_id>/modifier", methods=["POST"])
@admin_required
def admin_modifier(devoir_id: int):
    devoir = _devoir_admin(devoir_id)
    titre = (request.form.get("title") or "").strip()
    if len(titre) >= 3:
        devoir.title = titre[:190]
    devoir.instructions = (request.form.get("instructions") or "").strip()[:20000]
    devoir.due_at = _lire_date(request.form.get("due_at") or "")
    maximum = request.form.get("max_score", type=int) or devoir.max_score or 20
    devoir.max_score = max(1, min(100, maximum))
    devoir.allow_late = request.form.get("allow_late") == "1"
    devoir.require_file = request.form.get("require_file") == "1"
    db.session.commit()
    log_audit("devoir.modifier", target=devoir.title, details=f"devoir={devoir.id}")
    flash("Devoir mis à jour.", "success")
    return redirect(url_for("devoirs.admin_detail", devoir_id=devoir.id))


@bp.route("/admin/devoirs/<int:devoir_id>/statut", methods=["POST"])
@admin_required
def admin_statut(devoir_id: int):
    devoir = _devoir_admin(devoir_id)
    action = request.form.get("action") or ""
    if action == "publier":
        prevenus = publier(devoir, g.user)
        flash(f"Devoir publié — {prevenus} élève(s) prévenu(s).", "success")
    elif action == "archiver":
        devoir.status = "archive"
        db.session.commit()
        log_audit("devoir.archiver", target=devoir.title, details=f"devoir={devoir.id}")
        flash("Devoir archivé : il n'apparaît plus dans la liste des élèves.", "success")
    elif action == "rouvrir":
        devoir.status = "publie"
        devoir.published_at = devoir.published_at or utcnow()
        db.session.commit()
        log_audit("devoir.rouvrir", target=devoir.title, details=f"devoir={devoir.id}")
        flash("Devoir de nouveau visible.", "success")
    else:
        flash("Action inconnue.", "error")
    return redirect(url_for("devoirs.admin_detail", devoir_id=devoir.id))


@bp.route("/admin/devoirs/<int:devoir_id>/supprimer", methods=["POST"])
@admin_required
def admin_supprimer(devoir_id: int):
    from ..devoirs import _supprimer_fichier

    devoir = _devoir_admin(devoir_id)
    if not sees_everything(g.user):
        flash("Un devoir se supprime par le fondateur. Utilisez l'archivage.", "error")
        return redirect(url_for("devoirs.admin_detail", devoir_id=devoir.id))

    for rendu in list(devoir.submissions):
        _supprimer_fichier(rendu.file_stored)
    titre, identifiant = devoir.title, devoir.id
    db.session.delete(devoir)
    db.session.commit()
    log_audit("devoir.supprimer", target=titre, details=f"devoir={identifiant}")
    flash("Devoir supprimé, fichiers de rendu effacés.", "success")
    return redirect(url_for("devoirs.admin_index"))


@bp.route("/admin/devoirs/rendu/<int:rendu_id>/noter", methods=["POST"])
@admin_required
def admin_noter(rendu_id: int):
    rendu = db.session.get(AssignmentSubmission, rendu_id) or abort(404)
    devoir = rendu.assignment
    if not peut_noter(g.user, devoir):
        abort(403)
    ok, message = noter_rendu(devoir, rendu, request.form.get("score"),
                              request.form.get("feedback") or "", g.user)
    if not ok:
        flash(message, "error")
    else:
        flash(f"Note enregistrée : {rendu.score:g}/{devoir.max_score}.", "success")
    return redirect(url_for("devoirs.admin_detail", devoir_id=devoir.id))


@bp.route("/admin/devoirs/<int:devoir_id>/notes.csv")
@admin_required
def admin_export(devoir_id: int):
    devoir = _devoir_admin(devoir_id)
    tampon = io.StringIO()
    ecrivain = csv.writer(tampon, delimiter=";", quoting=csv.QUOTE_MINIMAL)
    ecrivain.writerow(["TIC MASTER — notes du devoir"])
    ecrivain.writerow(["Devoir", devoir.title])
    ecrivain.writerow(["Cours", devoir.module.title if devoir.module else ""])
    ecrivain.writerow(["Barème", f"/{devoir.max_score}"])
    ecrivain.writerow([])
    ecrivain.writerow(["Élève", "Déposé le", "En retard", "Note", "Commentaire"])
    for rendu in devoir.submissions:
        eleve = rendu.student
        ecrivain.writerow([
            (eleve.full_name or eleve.username) if eleve else f"#{rendu.user_id}",
            rendu.submitted_at.strftime("%d/%m/%Y %H:%M") if rendu.submitted_at else "—",
            "oui" if rendu.late else "non",
            str(rendu.score).replace(".", ",") if rendu.score is not None else "non noté",
            (rendu.feedback or "").replace("\n", " "),
        ])
    reponse = make_response("\ufeff" + tampon.getvalue())
    reponse.headers["Content-Type"] = "text/csv; charset=utf-8"
    reponse.headers["Content-Disposition"] = f'attachment; filename="devoir-{devoir.id}-notes.csv"'
    reponse.headers["Cache-Control"] = "no-store"
    log_audit("devoir.export_notes", target=devoir.title, details=f"devoir={devoir.id}")
    return reponse
