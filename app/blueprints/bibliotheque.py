# -*- coding: utf-8 -*-
"""BIBLIOTHÈQUE NUMÉRIQUE — routes (build 1.009.0).

Trois usages :

* ``/bibliotheque``            — le catalogue consultable par les élèves ;
* ``/bibliotheque/<id>``       — la fiche d'une ressource ;
* ``/admin/bibliotheque…``     — le dépôt et la gestion par les professeurs.

Aucun fichier n'est exposé en statique : ``/bibliotheque/<id>/fichier``
vérifie les droits, incrémente le compteur réel de téléchargements puis sert
le document **en pièce jointe**.
"""
from __future__ import annotations

from flask import (
    Blueprint, abort, current_app, flash, g, make_response, redirect, render_template,
    request, send_file, url_for,
)
from sqlalchemy import func

from ..bibliotheque import (
    adresse_valide, chemin_fichier, enregistrer_fichier, filtrer, modules_pour,
    peut_gerer, peut_voir, ressources_visibles, supprimer_fichier, type_depuis_extension,
    types_disponibles,
)
from ..extensions import db
from ..models import (
    JOURS_SEMAINE, ROLE_USER, TYPES_RESSOURCE, LibraryItem, Module, Subject, User, utcnow,
)
from ..ownership import sees_everything
from ..security.core import admin_required, limiter, log_audit

bp = Blueprint("bibliotheque", __name__)

#: Tris proposés : (libellé, tuple de critères pour ``order_by``).
TRI = {
    "recent": ("Plus récentes", (LibraryItem.created_at.desc(),)),
    "titre": ("Titre (A → Z)", (LibraryItem.title.asc(),)),
    "populaire": ("Les plus consultées",
                  (LibraryItem.downloads.desc(), LibraryItem.created_at.desc())),
}


def _ou_404(item_id: int) -> LibraryItem:
    item = db.session.get(LibraryItem, item_id)
    if not item:
        abort(404)
    return item


def _formulaire() -> dict:
    """Champs lus une seule fois, réutilisés pour créer ou modifier."""
    return {
        "title": (request.form.get("title") or "").strip()[:190],
        "summary": (request.form.get("summary") or "").strip()[:20000],
        "kind": (request.form.get("kind") or "pdf").strip(),
        "subject_id": request.form.get("subject_id", type=int),
        "module_id": request.form.get("module_id", type=int),
        "level": (request.form.get("level") or "").strip()[:32],
        "tags": (request.form.get("tags") or "").strip()[:190],
        "url": (request.form.get("url") or "").strip()[:500],
    }


def _valider(champs: dict, item: LibraryItem | None = None) -> str:
    """Contrôles communs. Retourne un message d'erreur, ou une chaîne vide."""
    if len(champs["title"]) < 3:
        return "Le titre doit contenir au moins 3 caractères."
    if champs["kind"] not in TYPES_RESSOURCE:
        return "Type de ressource inconnu."
    ok, erreur = adresse_valide(champs["url"])
    if not ok:
        return erreur
    if champs["kind"] == "lien" and not champs["url"]:
        return "Une ressource de type « lien » doit avoir une adresse."
    if champs["kind"] != "lien" and not champs["url"]:
        fichier = request.files.get("fichier")
        nouveau = bool(fichier and (fichier.filename or "").strip())
        if not nouveau and not (item and item.file_stored):
            return "Choisissez un fichier à déposer."
    if champs["module_id"]:
        module = db.session.get(Module, champs["module_id"])
        if not module:
            return "Le cours choisi n'existe pas."
        if not sees_everything(g.user) and not peut_gerer(g.user, None):
            return "Vous ne pouvez pas rattacher cette ressource à ce cours."
    return ""


# ---------------------------------------------------------------------------
# Catalogue élève / public connecté
# ---------------------------------------------------------------------------
@bp.route("/bibliotheque")
def index():
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))

    q = (request.args.get("q") or "").strip()[:120]
    matiere = request.args.get("matiere", type=int)
    niveau = (request.args.get("niveau") or "").strip()
    type_ = (request.args.get("type") or "").strip()
    tri = request.args.get("tri") or "recent"
    if tri not in TRI:
        tri = "recent"

    requete = ressources_visibles(g.user)
    if g.user.role == ROLE_USER:
        niveau_eleve = (g.user.study_level or "").strip()
    else:
        niveau_eleve = ""
    requete = filtrer(requete, q=q, matiere=matiere, niveau=niveau, type_=type_,
                      niveau_eleve=niveau_eleve)

    items = requete.order_by(*TRI[tri][1]).limit(120).all()

    total = ressources_visibles(g.user).filter(LibraryItem.status == "publie").count()
    return render_template(
        "bibliotheque/index.html",
        items=items, q=q, matiere=matiere, niveau=niveau, type_=type_, tri=tri,
        tris=TRI, types=types_disponibles(),
        matieres=Subject.query.order_by(Subject.name).all(),
        niveaux=_niveaux_disponibles(),
        total=total, nombre=len(items),
    )


def _niveaux_disponibles() -> list[str]:
    """Niveaux réellement présents dans le catalogue (jamais une liste inventée)."""
    lignes = (
        db.session.query(LibraryItem.level)
        .filter(LibraryItem.status == "publie", LibraryItem.level != "")
        .distinct().all()
    )
    return sorted({niveau for (niveau,) in lignes if niveau})


@bp.route("/bibliotheque/<int:item_id>")
def detail(item_id: int):
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    item = _ou_404(item_id)
    if not peut_voir(g.user, item):
        abort(403)

    similaires = (
        ressources_visibles(g.user)
        .filter(LibraryItem.status == "publie", LibraryItem.id != item.id)
        .filter(LibraryItem.subject_id == item.subject_id if item.subject_id else True)
        .order_by(LibraryItem.created_at.desc()).limit(4).all()
    )
    return render_template("bibliotheque/detail.html", item=item, similaires=similaires,
                           peut_gerer=peut_gerer(g.user, item))


@bp.route("/bibliotheque/<int:item_id>/fichier")
def fichier(item_id: int):
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    item = _ou_404(item_id)
    if not peut_voir(g.user, item):
        abort(403)

    chemin = chemin_fichier(item)
    if not chemin:
        abort(404)

    # Compteur réel : on n'incrémente que si le fichier est bien servi.
    item.downloads = (item.downloads or 0) + 1
    db.session.commit()

    return send_file(
        chemin, as_attachment=True,
        download_name=item.file_name or f"ressource-{item.id}{chemin.suffix}",
        max_age=0,
    )


@bp.route("/bibliotheque/<int:item_id>/apercu")
def apercu(item_id: int):
    """Aperçu **en ligne** réservé aux images.

    Les autres formats restent en pièce jointe : c'est ce qui empêche un
    fichier piégé (HTML, SVG, PDF actif) d'être interprété par le navigateur.
    """
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    item = _ou_404(item_id)
    if not peut_voir(g.user, item):
        abort(403)
    if item.kind != "image" or item.extension not in {"png", "jpg", "jpeg", "webp", "gif"}:
        abort(404)

    chemin = chemin_fichier(item)
    if not chemin:
        abort(404)
    return send_file(chemin, as_attachment=False, download_name=item.file_name,
                     mimetype=item.mime or None, max_age=0)


@bp.route("/bibliotheque/<int:item_id>/visiter")
def visiter(item_id: int):
    """Redirection comptée vers un lien externe (l'adresse est déjà validée)."""
    if not g.user:
        return redirect(url_for("auth.login", next=request.path))
    item = _ou_404(item_id)
    if not peut_voir(g.user, item) or not item.url:
        abort(404)
    item.downloads = (item.downloads or 0) + 1
    db.session.commit()
    return redirect(item.url)


# ---------------------------------------------------------------------------
# Gestion (professeurs et fondateur)
# ---------------------------------------------------------------------------
@bp.route("/admin/bibliotheque")
@admin_required
def admin_index():
    requete = ressources_visibles(g.user, inclure_brouillons=True)
    statut = request.args.get("statut") or ""
    if statut in ("publie", "brouillon"):
        requete = requete.filter(LibraryItem.status == statut)

    items = requete.order_by(LibraryItem.created_at.desc()).all()
    return render_template(
        "admin/bibliotheque.html", items=items, statut=statut,
        types=types_disponibles(), modules=modules_pour(g.user),
        matieres=Subject.query.order_by(Subject.name).all(),
        jours=JOURS_SEMAINE,
    )


@bp.route("/admin/bibliotheque/nouveau", methods=["POST"])
@admin_required
def admin_creer():
    if limiter.hit(f"biblio:creer:{g.user.id}", 40, 3600):
        flash("Trop de dépôts en peu de temps. Réessayez plus tard.", "error")
        return redirect(url_for("bibliotheque.admin_index"))

    champs = _formulaire()
    erreur = _valider(champs)
    if erreur:
        flash(erreur, "error")
        return redirect(url_for("bibliotheque.admin_index"))

    fichier = request.files.get("fichier")
    stocke = nom = mime = ""
    taille = 0
    if fichier and (fichier.filename or "").strip():
        stocke, nom, taille, mime, erreur = enregistrer_fichier(fichier)
        if erreur:
            flash(erreur, "error")
            return redirect(url_for("bibliotheque.admin_index"))
        if champs["kind"] not in ("lien",):
            champs["kind"] = type_depuis_extension(nom.rsplit(".", 1)[-1])

    item = LibraryItem(
        title=champs["title"], summary=champs["summary"], kind=champs["kind"],
        subject_id=champs["subject_id"], module_id=champs["module_id"],
        level=champs["level"], tags=champs["tags"], url=champs["url"],
        file_stored=stocke or None, file_name=nom, file_size=taille, mime=mime,
        status="publie" if request.form.get("publier") == "1" else "brouillon",
        created_by=g.user.id,
    )
    db.session.add(item)
    db.session.commit()
    log_audit("bibliotheque.creer", target=item.title,
              details=f"ressource={item.id} type={item.kind} taille={taille}")

    flash("Ressource ajoutée à la bibliothèque." if item.est_publie
          else "Ressource enregistrée en brouillon : publiez-la pour la rendre visible.",
          "success")
    return redirect(url_for("bibliotheque.admin_index"))


@bp.route("/admin/bibliotheque/<int:item_id>")
@admin_required
def admin_detail(item_id: int):
    item = _ou_404(item_id)
    if not peut_gerer(g.user, item):
        abort(403)
    return render_template(
        "admin/bibliotheque_detail.html", item=item,
        types=types_disponibles(), modules=modules_pour(g.user),
        matieres=Subject.query.order_by(Subject.name).all(),
    )


@bp.route("/admin/bibliotheque/<int:item_id>/modifier", methods=["POST"])
@admin_required
def admin_modifier(item_id: int):
    item = _ou_404(item_id)
    if not peut_gerer(g.user, item):
        abort(403)

    champs = _formulaire()
    erreur = _valider(champs, item)
    if erreur:
        flash(erreur, "error")
        return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))

    item.title = champs["title"]
    item.summary = champs["summary"]
    item.kind = champs["kind"]
    item.subject_id = champs["subject_id"]
    item.module_id = champs["module_id"]
    item.level = champs["level"]
    item.tags = champs["tags"]
    item.url = champs["url"]

    fichier = request.files.get("fichier")
    if fichier and (fichier.filename or "").strip():
        stocke, nom, taille, mime, erreur = enregistrer_fichier(fichier)
        if erreur:
            flash(erreur, "error")
            return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))
        ancien = item.file_stored
        item.file_stored, item.file_name, item.file_size, item.mime = stocke, nom, taille, mime
        if champs["kind"] != "lien":
            item.kind = type_depuis_extension(nom.rsplit(".", 1)[-1])
        supprimer_fichier(ancien)

    db.session.commit()
    log_audit("bibliotheque.modifier", target=item.title, details=f"ressource={item.id}")
    flash("Ressource mise à jour.", "success")
    return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))


@bp.route("/admin/bibliotheque/<int:item_id>/statut", methods=["POST"])
@admin_required
def admin_statut(item_id: int):
    item = _ou_404(item_id)
    if not peut_gerer(g.user, item):
        abort(403)

    action = request.form.get("action") or ""
    if action == "publier":
        item.status = "publie"
    elif action == "depublier":
        item.status = "brouillon"
    else:
        flash("Action inconnue.", "error")
        return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))

    item.updated_at = utcnow()
    db.session.commit()
    log_audit(f"bibliotheque.{action}", target=item.title, details=f"ressource={item.id}")
    flash("Ressource publiée : elle est visible par les élèves." if item.est_publie
          else "Ressource dépubliée : elle n'apparaît plus dans le catalogue.",
          "success")
    return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))


@bp.route("/admin/bibliotheque/<int:item_id>/supprimer", methods=["POST"])
@admin_required
def admin_supprimer(item_id: int):
    item = _ou_404(item_id)
    if not peut_gerer(g.user, item):
        abort(403)
    if not sees_everything(g.user):
        flash("Une ressource se supprime à la décision du fondateur. "
              "Utilisez « Dépublier » pour la retirer du catalogue.", "error")
        return redirect(url_for("bibliotheque.admin_detail", item_id=item.id))

    titre, identifiant = item.title, item.id
    supprimer_fichier(item.file_stored)
    db.session.delete(item)
    db.session.commit()
    log_audit("bibliotheque.supprimer", target=titre, details=f"ressource={identifiant}")
    flash("Ressource supprimée et fichier effacé.", "success")
    return redirect(url_for("bibliotheque.admin_index"))


@bp.route("/admin/bibliotheque/export.csv")
@admin_required
def admin_export():
    """Inventaire CSV de la bibliothèque (ce que la personne peut gérer)."""
    import csv
    import io

    items = ressources_visibles(g.user, inclure_brouillons=True).order_by(
        LibraryItem.created_at.desc()).all()
    tampon = io.StringIO()
    ecrivain = csv.writer(tampon, delimiter=";")
    ecrivain.writerow(["TIC MASTER — inventaire de la bibliothèque"])
    ecrivain.writerow([f"Export du {utcnow():%d/%m/%Y %H:%M} (UTC)"])
    ecrivain.writerow([])
    ecrivain.writerow(["Titre", "Type", "Matière", "Cours", "Niveau", "Statut",
                       "Fichier", "Taille (o)", "Téléchargements", "Créée le"])
    for item in items:
        ecrivain.writerow([
            item.title,
            item.libelle_type,
            item.subject.name if item.subject else "",
            item.module.title if item.module else "",
            item.level or "Tous niveaux",
            "Publiée" if item.est_publie else "Brouillon",
            item.file_name or item.url,
            item.file_size or 0,
            item.downloads or 0,
            item.created_at.strftime("%d/%m/%Y") if item.created_at else "",
        ])
    reponse = make_response("\ufeff" + tampon.getvalue())
    reponse.headers["Content-Type"] = "text/csv; charset=utf-8"
    reponse.headers["Content-Disposition"] = 'attachment; filename="bibliotheque-ticmaster.csv"'
    reponse.headers["Cache-Control"] = "no-store"
    log_audit("bibliotheque.export", details=f"{len(items)} ressources")
    return reponse
