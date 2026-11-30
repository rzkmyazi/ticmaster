# -*- coding: utf-8 -*-
"""V3.6 build 1.005.7 — « Gestion des images → Bannière d'accueil ».

Réservé au **super administrateur** (vérification côté serveur, pas seulement
dans le menu). Toutes les écritures passent par le CSRF global du site.

Le rendu public n'utilise pas ces routes : il sert l'image par
``/banniere/image`` et peint le gabarit ``partials/hero_banner.html``. L'aperçu
du fondateur réutilise **exactement** ces deux éléments : ce qu'il voit est ce
que verront les visiteurs.
"""
from __future__ import annotations

import hashlib

from flask import (
    Blueprint, abort, flash, make_response, redirect, render_template, request, url_for,
)

from .. import hero
from ..extensions import db
from ..security.core import log_audit, super_admin_required

bp = Blueprint("images", __name__)

#: Formats acceptés (contrôle du contenu réel dans `hero.mime_autorise`).
EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".gif")


# ---------------------------------------------------------------------------
# Tableau de bord
# ---------------------------------------------------------------------------
@bp.route("/admin/images")
@super_admin_required
def index():
    etat = hero.etat()
    return render_template(
        "admin/images.html",
        etat=etat,
        reglages=etat["reglages_brouillon"],
        publies=etat["reglages"],
        superpositions=hero.SUPERPOSITIONS,
        positions=(("left", "À gauche"), ("center", "Centré"), ("right", "À droite")),
        taille_max_mo=hero.TAILLE_MAX_OCTETS // 1024 // 1024,
        extensions=", ".join(EXTENSIONS),
        apercu=hero.vue(brouillon=True, forcer=True),
    )


# ---------------------------------------------------------------------------
# Téléversement / remplacement
# ---------------------------------------------------------------------------
@bp.route("/admin/images/banniere/televerser", methods=["POST"])
@super_admin_required
def televerser():
    fichier = request.files.get("image")
    if fichier is None or not fichier.filename:
        flash("Choisissez d'abord une image (galerie du téléphone ou fichier de l'ordinateur).", "error")
        return redirect(url_for("images.index"))

    premiere_fois = hero.jamais_configuree()
    try:
        octets = fichier.read()
        image = hero.televerser(octets, fichier.filename, request.form.get("alt") or "")
    except hero.ErreurBanniere as exc:
        flash(str(exc), "error")
        return redirect(url_for("images.index"))

    # Le cadrage envoyé avec le téléversement est appliqué au brouillon.
    hero.maj_cadrage(image, request.form)
    # Les autres réglages ne sont réécrits que si le formulaire les porte :
    # téléverser une image ne doit jamais décocher « Afficher la bannière »
    # ni effacer un titre déjà saisi.
    if hero.formulaire_reglages(request.form):
        hero.enregistrer_reglages(request.form, brouillon=True)
    elif premiere_fois:
        # Toute première image : on l'active pour que le résultat soit visible.
        hero.enregistrer_reglages({"enabled": "1"}, brouillon=True)
    db.session.commit()

    economie = image.original_size - image.size
    detail = ""
    if economie > 0:
        detail = f" (optimisée : {image.original_size / 1024:.0f} Ko → {image.size / 1024:.0f} Ko)"
    log_audit("banniere.televersee", target=f"image={image.id}",
              details=f"{image.width}x{image.height} {image.mime}{detail}")
    flash(
        f"Image prête en brouillon{detail}. Vérifiez le cadrage, puis « Publier les modifications ».",
        "success")
    return redirect(url_for("images.index"))


# ---------------------------------------------------------------------------
# Réglages (texte, couleurs, hauteur, cadrage)
# ---------------------------------------------------------------------------
@bp.route("/admin/images/banniere/reglages", methods=["POST"])
@super_admin_required
def reglages():
    avertissements = hero.enregistrer_reglages(request.form, brouillon=True)

    brouillon = hero.image_brouillon() or hero.image_courante()
    if brouillon is not None:
        hero.maj_cadrage(brouillon, request.form)
        db.session.commit()

    if avertissements:
        flash(" ".join(avertissements), "info")
    log_audit("banniere.reglages", target="brouillon", details="; ".join(avertissements)[:200])
    flash("Réglages enregistrés en brouillon. Ils ne sont pas encore visibles par les visiteurs.", "success")
    return redirect(url_for("images.index"))


# ---------------------------------------------------------------------------
# Publier / abandonner / restaurer / supprimer
# ---------------------------------------------------------------------------
@bp.route("/admin/images/banniere/publier", methods=["POST"])
@super_admin_required
def publier():
    ok, message = hero.publier()
    if ok:
        log_audit("banniere.publiee", target="accueil", details=message)
        flash(f"Bannière publiée : {message}. Elle est en ligne pour tous les visiteurs.", "success")
    else:
        flash(message, "error")
    return redirect(url_for("images.index"))


@bp.route("/admin/images/banniere/abandonner", methods=["POST"])
@super_admin_required
def abandonner():
    if hero.abandonner_brouillon():
        log_audit("banniere.brouillon_abandonne", target="accueil")
        flash("Brouillon abandonné : l'image en ligne n'a pas bougé.", "info")
    else:
        flash("Aucun brouillon à abandonner.", "info")
    return redirect(url_for("images.index"))


@bp.route("/admin/images/banniere/restaurer/<int:image_id>", methods=["POST"])
@super_admin_required
def restaurer(image_id: int):
    ok, message = hero.restaurer(image_id)
    if ok:
        log_audit("banniere.restauree", target=f"image={image_id}", details=message)
        flash(f"Restaurée : {message}.", "success")
    else:
        flash(message, "error")
    return redirect(url_for("images.index"))


@bp.route("/admin/images/banniere/supprimer/<int:image_id>", methods=["POST"])
@super_admin_required
def supprimer(image_id: int):
    ok, message = hero.supprimer(image_id)
    if ok:
        log_audit("banniere.supprimee", target=f"image={image_id}")
        flash("Archive supprimée. L'image en ligne est intacte.", "success")
    else:
        flash(message, "error")
    return redirect(url_for("images.index"))


# ---------------------------------------------------------------------------
# Aperçu plein écran (vrai gabarit public, données du brouillon)
# ---------------------------------------------------------------------------
@bp.route("/admin/images/banniere/apercu")
@super_admin_required
def apercu():
    vue = hero.vue(brouillon=True, forcer=True)
    if vue is None:
        flash("Bannière désactivée ou sans image : activez-la pour la prévisualiser.", "info")
        return redirect(url_for("images.index"))
    # Build 1.025.0 : l'accueil est la page de connexion ; la bannière vit
    # désormais sur /decouvrir. L'aperçu montre donc le vrai gabarit public
    # qui l'affiche, avec les données du brouillon.
    return render_template("public/decouvrir.html", hero=vue, apercu_brouillon=True)


# ---------------------------------------------------------------------------
# Service des images
# ---------------------------------------------------------------------------
@bp.route("/banniere/image")
def image_publique():
    """Image de la bannière, servie depuis la base (aucune dépendance au disque)."""
    image = hero.image_courante()
    if image is None or not image.data:
        abort(404)

    etag = '"' + hashlib.sha256(image.data).hexdigest()[:32] + '"'
    if request.headers.get("If-None-Match") == etag:
        reponse = make_response("", 304)
        reponse.headers["ETag"] = etag
        return reponse

    reponse = make_response(image.data)
    reponse.headers["Content-Type"] = image.mime or "image/webp"
    reponse.headers["ETag"] = etag
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    # L'URL porte la version : le contenu ne peut plus changer sous ce nom.
    if request.args.get("v"):
        reponse.headers["Cache-Control"] = "public, max-age=31536000, immutable"
    else:
        reponse.headers["Cache-Control"] = "no-cache"
    return reponse


@bp.route("/admin/images/banniere/apercu-image/<int:image_id>")
@super_admin_required
def image_apercu(image_id: int):
    """Image en brouillon (ou archivée) : jamais publique, jamais mise en cache."""
    image = db.session.get(hero.HeroImage, image_id)
    if image is None or not image.data:
        abort(404)
    reponse = make_response(image.data)
    reponse.headers["Content-Type"] = image.mime or "image/webp"
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    reponse.headers["Cache-Control"] = "no-store, max-age=0"
    return reponse
