# -*- coding: utf-8 -*-
"""Build 1.040.0 — espace Super Admin « 🇩🇪 Gestion des étudiants — Deutsch ».

Tout est réservé au **super administrateur** (`super_admin_required`) :

* créer un compte étudiant (nom, prénom, e-mail, identifiant, mot de passe
  temporaire, niveau principal parmi A1/A2/B1/B2) ;
* changer le niveau principal, suspendre, réactiver, supprimer (politique RGPD
  identique à la suppression d'un compte élève) ;
* accorder ou retirer une autorisation exceptionnelle : un niveau entier ou un
  chapitre précis, avec la date, l'auteur, et la trace du retrait ;
* lire la progression réelle (leçons terminées dans les niveaux autorisés).

Aucune valeur envoyée par le navigateur n'est crue : le niveau est vérifié
contre `NIVEAUX_DEUTSCH`, la cible d'une autorisation contre les leçons qui
existent réellement (`cible_valide`), et chaque écriture part dans le journal
d'audit.
"""
from __future__ import annotations

import re

from flask import (Blueprint, abort, flash, g, redirect, render_template, request,
                   url_for)
from sqlalchemy import func, or_

from .. import deutsch
from ..deutsch_acces import acces_de, accorder, cible_valide, retirer
from ..extensions import db
from ..models import (AuditLog, DeutschLecon, DeutschPermission, DeutschProfil,
                      NIVEAUX_DEUTSCH, NIVEAUX_DEUTSCH_LABELS, ROLE_DEUTSCH,
                      STATUS_ACTIVE, STATUS_DISABLED, STATUS_SUSPENDED, User, utcnow)
from ..security.core import generate_password, log_audit, password_errors, super_admin_required

bp = Blueprint("deutsch_admin", __name__, url_prefix="/admin/deutsch")

STATUTS = (STATUS_ACTIVE, STATUS_SUSPENDED, STATUS_DISABLED)
STATUT_LABELS = {STATUS_ACTIVE: "Actif", STATUS_SUSPENDED: "Suspendu",
                 STATUS_DISABLED: "Désactivé"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _etudiant_ou_404(user_id: int) -> User:
    """Seul un compte réellement Deutsch peut être piloté depuis cette section."""
    utilisateur = db.session.get(User, user_id) or abort(404)
    if utilisateur.role != ROLE_DEUTSCH:
        abort(404)
    return utilisateur


def _progression(utilisateur: User) -> dict:
    """Progression réelle, mesurée uniquement sur les leçons autorisées."""
    acces = acces_de(utilisateur)
    autorisees = [
        lecon for lecon in deutsch.lecons_ordonnees()
        if acces.complet or lecon["niveau"] == "AUP" or acces.niveau_ouvert(lecon["niveau"])
        or acces.lecon_ouverte(lecon["cle"])
    ]
    faites = {ligne.lecon for ligne in
              DeutschLecon.query.filter_by(user_id=utilisateur.id).all()}
    faites_autorisees = [lecon for lecon in autorisees if lecon["cle"] in faites]
    fiche = DeutschProfil.query.filter_by(user_id=utilisateur.id).first()
    return {
        "total": len(autorisees),
        "faites": len(faites_autorisees),
        "part": round(len(faites_autorisees) * 100 / len(autorisees)) if autorisees else 0,
        "xp": fiche.xp if fiche else 0,
        "serie": fiche.serie_jours if fiche else 0,
    }


def _statistiques() -> dict:
    etudiants = User.query.filter_by(role=ROLE_DEUTSCH).all()
    par_niveau = {niveau: 0 for niveau in NIVEAUX_DEUTSCH}
    actifs = suspendus = 0
    parts = []
    for etudiant in etudiants:
        niveau = (etudiant.deutsch_level or "").upper()
        if niveau in par_niveau:
            par_niveau[niveau] += 1
        if etudiant.status == STATUS_ACTIVE:
            actifs += 1
        elif etudiant.status == STATUS_SUSPENDED:
            suspendus += 1
        parts.append(_progression(etudiant)["part"])
    return {
        "total": len(etudiants),
        "par_niveau": par_niveau,
        "actifs": actifs,
        "suspendus": suspendus,
        "moyenne": round(sum(parts) / len(parts)) if parts else 0,
        "permissions": DeutschPermission.query.filter(
            DeutschPermission.revoked_at.is_(None)).count(),
    }


# ---------------------------------------------------------------------------
# Liste + statistiques
# ---------------------------------------------------------------------------
@bp.route("/")
@super_admin_required
def index():
    recherche = (request.args.get("q") or "").strip()
    niveau = (request.args.get("niveau") or "").upper()
    statut = request.args.get("statut") or ""

    requete = User.query.filter_by(role=ROLE_DEUTSCH)
    if recherche:
        like = f"%{recherche.lower()}%"
        requete = requete.filter(or_(
            func.lower(User.full_name).like(like),
            func.lower(User.username).like(like),
            func.lower(func.coalesce(User.email, "")).like(like),
        ))
    if niveau in NIVEAUX_DEUTSCH:
        requete = requete.filter(User.deutsch_level == niveau)
    if statut in STATUTS:
        requete = requete.filter(User.status == statut)
    etudiants = requete.order_by(User.created_at.desc()).all()

    lignes = []
    for etudiant in etudiants:
        acces = acces_de(etudiant)
        lignes.append({
            "user": etudiant,
            "progression": _progression(etudiant),
            "niveaux": sorted(acces.niveaux),
            "principal": acces.principal,
            "permissions": [p for p in acces.permissions],
        })

    return render_template(
        "admin/deutsch_etudiants.html", lignes=lignes, stats=_statistiques(),
        niveaux=NIVEAUX_DEUTSCH, labels=NIVEAUX_DEUTSCH_LABELS,
        statuts=STATUTS, statut_labels=STATUT_LABELS,
        recherche=recherche, niveau_choisi=niveau, statut_choisi=statut,
        total_affiche=len(lignes),
    )


# ---------------------------------------------------------------------------
# Création
# ---------------------------------------------------------------------------
@bp.route("/nouveau", methods=["GET", "POST"])
@super_admin_required
def nouveau():
    erreur = None
    cree = None
    form = {cle: request.form.get(cle, "") for cle in
            ("first_name", "last_name", "full_name", "username", "email", "niveau", "password")}

    if request.method == "POST":
        prenom = (request.form.get("first_name") or "").strip()[:80]
        nom = (request.form.get("last_name") or "").strip()[:80]
        complet = (request.form.get("full_name") or f"{prenom} {nom}").strip()[:160]
        identifiant = (request.form.get("username") or "").strip().lower()
        email = (request.form.get("email") or "").strip().lower()
        niveau = (request.form.get("niveau") or "").strip().upper()
        mot_de_passe = (request.form.get("password") or "").strip()

        if not prenom or not nom:
            erreur = "Renseignez le prénom ET le nom de l'étudiant."
        elif not identifiant and not email:
            erreur = "Indiquez un identifiant ou une adresse e-mail."
        elif niveau not in NIVEAUX_DEUTSCH:
            erreur = "Choisissez le niveau : A1, A2, B1 ou B2."
        elif mot_de_passe and password_errors(mot_de_passe):
            erreur = ("Mot de passe trop faible : "
                      + ", ".join(password_errors(mot_de_passe)) + ".")
        else:
            if not identifiant:
                identifiant = email.split("@")[0][:32].lower()
            if User.query.filter(func.lower(User.username) == identifiant).first():
                erreur = "Cet identifiant est déjà utilisé."
            elif email and User.query.filter(func.lower(User.email) == email).first():
                erreur = "Cette adresse e-mail est déjà utilisée."
            else:
                provisoire = mot_de_passe or generate_password()
                etudiant = User(
                    username=identifiant, full_name=complet or f"{prenom} {nom}",
                    first_name=prenom, last_name=nom, email=email or None,
                    role=ROLE_DEUTSCH, deutsch_level=niveau,
                    status=STATUS_ACTIVE, must_change_password=True,
                )
                etudiant.set_password(provisoire)
                db.session.add(etudiant)
                db.session.commit()
                log_audit("deutsch.student_created", target=etudiant.username,
                          details=f"niveau={niveau} par={g.user.username}")
                cree = {"username": etudiant.username, "password": provisoire,
                        "full_name": etudiant.full_name, "niveau": niveau}

    return render_template("admin/deutsch_nouveau.html", erreur=erreur, cree=cree,
                           form=form, niveaux=NIVEAUX_DEUTSCH, labels=NIVEAUX_DEUTSCH_LABELS)


# ---------------------------------------------------------------------------
# Fiche d'un étudiant : progression, niveau, autorisations
# ---------------------------------------------------------------------------
@bp.route("/<int:user_id>")
@super_admin_required
def detail(user_id: int):
    etudiant = _etudiant_ou_404(user_id)
    acces = acces_de(etudiant)
    terminees = {ligne.lecon: ligne.score for ligne in
                 DeutschLecon.query.filter_by(user_id=etudiant.id).all()}

    niveaux = []
    for meta in deutsch.NIVEAUX:
        lecons = deutsch.lecons_du_niveau(meta["cle"])
        autorise = meta["cle"] in acces.niveaux or meta["cle"] == "AUP"
        lignes = [{
            "lecon": lecon,
            "autorisee": autorise or acces.lecon_ouverte(lecon["cle"]),
            "offerte": acces.lecon_ouverte(lecon["cle"]),
            "faite": lecon["cle"] in terminees,
            "score": terminees.get(lecon["cle"], 0),
        } for lecon in lecons]
        niveaux.append({"meta": meta, "lecons": lignes,
                        "autorise": autorise,
                        "faites": sum(1 for ligne in lignes if ligne["faite"])})

    historique = (DeutschPermission.query
                  .filter_by(user_id=etudiant.id)
                  .order_by(DeutschPermission.created_at.desc())
                  .all())

    return render_template(
        "admin/deutsch_etudiant.html", etudiant=etudiant, acces=acces,
        progression=_progression(etudiant), niveaux=niveaux, historique=historique,
        labels=NIVEAUX_DEUTSCH_LABELS, niveaux_choix=NIVEAUX_DEUTSCH,
        statuts=STATUTS, statut_labels=STATUT_LABELS,
        lecons_choix=[{"cle": lecon["cle"], "titre": lecon["titre"],
                       "niveau": lecon["niveau"]}
                      for lecon in deutsch.lecons_ordonnees()],
    )


# ---------------------------------------------------------------------------
# Actions (toutes en POST, toutes journalisées)
# ---------------------------------------------------------------------------
@bp.route("/<int:user_id>/niveau", methods=["POST"])
@super_admin_required
def changer_niveau(user_id: int):
    etudiant = _etudiant_ou_404(user_id)
    niveau = (request.form.get("niveau") or "").strip().upper()
    if niveau not in NIVEAUX_DEUTSCH:
        flash("Niveau inconnu : choisissez A1, A2, B1 ou B2.", "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))
    ancien = etudiant.deutsch_level
    etudiant.deutsch_level = niveau
    db.session.commit()
    log_audit("deutsch.level_changed", target=etudiant.username,
              details=f"{ancien} → {niveau} par={g.user.username}")
    flash(f"Niveau de {etudiant.full_name} : {niveau}.", "success")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))


@bp.route("/<int:user_id>/modifier", methods=["POST"])
@super_admin_required
def modifier(user_id: int):
    """Corrige l'identité d'un étudiant : prénom, nom, nom affiché, e-mail.

    Le rôle et le niveau ne passent **pas** par ici : ils ont leur propre route
    (`changer_niveau`), pour qu'une faute de frappe dans un formulaire ne
    puisse pas modifier silencieusement les droits d'un compte.
    """
    etudiant = _etudiant_ou_404(user_id)
    prenom = (request.form.get("first_name") or "").strip()[:80]
    nom = (request.form.get("last_name") or "").strip()[:80]
    email = (request.form.get("email") or "").strip().lower()[:160]
    complet = (request.form.get("full_name") or f"{prenom} {nom}").strip()[:160]

    # Un compte importé peut n'avoir qu'un nom affiché : on ne bloque que si
    # le formulaire ne laisse plus aucun nom à afficher.
    if not complet and not (prenom or nom):
        flash("Renseignez au moins un nom (ou le nom affiché) pour cet étudiant.", "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id) + "#identite")
    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", email):
        flash("Cette adresse e-mail n'est pas valide.", "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id) + "#identite")
    if email and User.query.filter(func.lower(User.email) == email,
                                   User.id != etudiant.id).first():
        flash("Cette adresse e-mail est déjà utilisée par un autre compte.", "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id) + "#identite")

    anciens = f"{etudiant.first_name or ''} {etudiant.last_name or ''} / {etudiant.email or '—'}"
    etudiant.first_name = prenom or etudiant.first_name
    etudiant.last_name = nom or etudiant.last_name
    etudiant.full_name = complet or f"{prenom} {nom}".strip() or etudiant.full_name
    etudiant.email = email or None
    db.session.commit()
    log_audit("deutsch.student_updated", target=etudiant.username,
              details=f"{anciens} → {prenom} {nom} / {email or '—'} par={g.user.username}")
    flash("Identité mise à jour.", "success")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id) + "#identite")


@bp.route("/<int:user_id>/permission", methods=["POST"])
@super_admin_required
def ajouter_permission(user_id: int):
    etudiant = _etudiant_ou_404(user_id)
    kind = (request.form.get("kind") or "niveau").strip().lower()
    target = (request.form.get("target") or "").strip()
    note = (request.form.get("note") or "").strip()[:200]
    try:
        cible_valide(kind, target)
    except ValueError as exc:
        flash(str(exc), "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))
    permission = accorder(etudiant, kind, target, g.user, note=note)
    log_audit("deutsch.permission_granted", target=etudiant.username,
              details=f"{permission.kind}={permission.target} par={g.user.username}")
    flash("Autorisation accordée.", "success")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))


@bp.route("/<int:user_id>/permission/<int:permission_id>/retirer", methods=["POST"])
@super_admin_required
def retirer_permission(user_id: int, permission_id: int):
    etudiant = _etudiant_ou_404(user_id)
    permission = db.session.get(DeutschPermission, permission_id) or abort(404)
    if permission.user_id != etudiant.id:
        abort(404)
    retirer(permission, g.user)
    log_audit("deutsch.permission_revoked", target=etudiant.username,
              details=f"{permission.kind}={permission.target} par={g.user.username}")
    flash("Autorisation retirée.", "success")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))


@bp.route("/<int:user_id>/statut", methods=["POST"])
@super_admin_required
def changer_statut(user_id: int):
    etudiant = _etudiant_ou_404(user_id)
    statut = (request.form.get("statut") or "").strip().lower()
    if statut not in STATUTS:
        flash("Statut inconnu.", "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))
    etudiant.status = statut
    db.session.commit()
    log_audit("deutsch.status_changed", target=etudiant.username,
              details=f"{statut} par={g.user.username}")
    flash(f"Compte {STATUT_LABELS[statut].lower()}.", "success")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))


@bp.route("/<int:user_id>/mot-de-passe", methods=["POST"])
@super_admin_required
def reinitialiser_mot_de_passe(user_id: int):
    etudiant = _etudiant_ou_404(user_id)
    provisoire = generate_password()
    etudiant.set_password(provisoire)
    etudiant.must_change_password = True
    db.session.commit()
    log_audit("deutsch.password_reset", target=etudiant.username,
              details=f"par={g.user.username}")
    flash(f"Nouveau mot de passe temporaire de {etudiant.username} : {provisoire}", "warning")
    return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))


@bp.route("/<int:user_id>/supprimer", methods=["POST"])
@super_admin_required
def supprimer(user_id: int):
    """Même politique que la suppression d'un élève : rien d'orphelin."""
    etudiant = _etudiant_ou_404(user_id)
    if request.form.get("confirm") != etudiant.username:
        flash("La confirmation a échoué : saisissez exactement l'identifiant pour supprimer.",
              "danger")
        return redirect(url_for("deutsch_admin.detail", user_id=etudiant.id))
    identifiant = etudiant.username
    AuditLog.query.filter_by(actor_id=etudiant.id).update({"actor_id": None})
    db.session.delete(etudiant)
    db.session.commit()
    log_audit("deutsch.student_deleted", target=identifiant,
              details=f"suppression définitive par={g.user.username}")
    flash(f"Le compte « {identifiant} » a été supprimé.", "success")
    return redirect(url_for("deutsch_admin.index"))
