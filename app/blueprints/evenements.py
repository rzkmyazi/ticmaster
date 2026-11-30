# -*- coding: utf-8 -*-
"""Routes des ÉVÉNEMENTS VISUELS — TIC MASTER Aupairworld MADA.

Tout est réservé au **super administrateur** (vérifié côté serveur par
`@super_admin_required`) : un élève ou un professeur ne peut ni activer, ni
personnaliser, ni programmer un thème global.

Deux routes sont publiques par nécessité :
  • ``/evenements-visuels/asset/<slot>`` sert les images des thèmes ;
  • ``/api/evenement-visuel`` donne la version courante pour synchroniser les
    navigateurs ouverts (aucune donnée sensible : nom, emoji, couleurs).
"""
from __future__ import annotations

from flask import (
    Blueprint, abort, flash, g, jsonify, make_response, redirect, render_template,
    request, url_for,
)

from .. import visual_events as ve
from ..extensions import db
from ..models import User, VisualAsset, utcnow
from ..security.core import log_audit, super_admin_required
from ..utils import IMAGE_EXTENSIONS, is_real_image

bp = Blueprint("evenements", __name__)

MAX_ASSET_BYTES = 2 * 1024 * 1024          # 2 Mo : largement suffisant, léger sur Android
_MIME = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
         "gif": "image/gif", "webp": "image/webp"}


# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
def _retour(ancre: str = ""):
    cible = request.form.get("next") or url_for("evenements.index")
    if not cible.startswith("/admin/evenements-visuels"):
        cible = url_for("evenements.index")
    return redirect(cible + (f"#{ancre}" if ancre else ""))


def _theme_or_404(key: str) -> dict:
    theme = ve.get_theme(key)
    if theme is None:
        abort(404)
    return theme


def _lire_image(champ: str):
    """Retourne ``(octets, mime, nom)`` ou ``(None, message, "")``."""
    envoi = request.files.get(champ)
    if not envoi or not envoi.filename:
        return None, "Choisissez une image.", ""
    nom = envoi.filename
    extension = (nom.rsplit(".", 1)[-1] if "." in nom else "").lower()
    if extension not in IMAGE_EXTENSIONS:
        return None, "Format refusé : utilisez PNG, JPG, GIF ou WEBP.", ""
    octets = envoi.read()
    if len(octets) > MAX_ASSET_BYTES:
        return None, "Image trop lourde : 2 Mo maximum (optimisez-la avant l'envoi).", ""
    envoi.stream.seek(0)
    if not is_real_image(envoi.stream):
        return None, "Ce fichier n'est pas une image valide.", ""
    return octets, _MIME.get(extension, "image/png"), nom


def _prevenir(theme: dict, programme: bool) -> int:
    """Informer tous les comptes actifs de la nouvelle activation."""
    from ..notifications import notify_many

    from ..models import STATUS_ACTIVE

    destinataires = [row.id for row in User.query.filter_by(status=STATUS_ACTIVE).all()]
    emoji = theme.get("emoji", "🎨")
    titre = (f"{emoji} {theme['name']} est en ligne"
             if not programme else f"{emoji} {theme['name']} programmé")
    corps = ("Toute la plateforme change d'univers — profitez-en !" if not programme
             else "L'univers visuel changera automatiquement à la date prévue.")
    return notify_many(
        destinataires, "system", titre, corps,
        "/", actor=g.user, icon="grid",
        dedupe_key=f"evenement:{theme['key']}:{ve.state()['version']}",
    )


# ---------------------------------------------------------------------------
# Tableau de bord
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels")
@super_admin_required
def index():
    resume = ve.summary()
    return render_template(
        "admin/evenements.html",
        resume=resume,
        theme_actif=resume["theme_actif"],
        applique=resume["applique"],
        etat=resume["state"],
        themes=resume["themes"],
        banner=resume["banner"],
        debut_local=ve.utc_to_local_input(resume["state"]["starts_at"]),
        fin_local=ve.utc_to_local_input(resume["state"]["ends_at"]),
        fonts=ve.FONT_CHOICES,
        radius_choices=ve.RADIUS_CHOICES,
        shadow_choices=ve.SHADOW_CHOICES,
        url_fond=ve.asset_url(resume["state"]["background"]) if resume["state"]["background"] else "",
        maintenant=utcnow(),
    )


# ---------------------------------------------------------------------------
# Activation / désactivation / programmation
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels/activer", methods=["POST"])
@super_admin_required
def activer():
    key = (request.form.get("key") or "").strip()
    theme = ve.get_theme(key, include_disabled=False)
    if theme is None:
        flash("Ce thème n'existe pas ou a été retiré du catalogue.", "danger")
        return _retour("themes")

    debut = ve.local_to_utc(request.form.get("debut", ""))
    fin = ve.local_to_utc(request.form.get("fin", ""))
    if debut and fin and fin <= debut:
        flash("La date de fin doit être postérieure à la date de début.", "danger")
        return _retour("themes")

    ve.activate(key, debut, fin)
    log_audit("evenement.active", target=key,
              details=f"debut={ve._iso(debut)} fin={ve._iso(fin)}")
    programme = bool(debut and debut > utcnow())
    envoyees = _prevenir(theme, programme)
    if programme:
        flash(f"{theme['emoji']} {theme['name']} programmé à partir du "
              f"{ve.utc_to_local_input(debut).replace('T', ' à ')} · {envoyees} personne(s) prévenue(s).",
              "success")
    else:
        flash(f"{theme['emoji']} {theme['name']} est actif pour toute la plateforme · "
              f"{envoyees} personne(s) prévenue(s).", "success")
    return _retour("apercu")


@bp.route("/admin/evenements-visuels/desactiver", methods=["POST"])
@super_admin_required
def desactiver():
    precedent = ve.get_theme(ve.state()["key"])
    ve.deactivate()
    log_audit("evenement.desactive", target=(precedent or {}).get("key", ""))
    flash("Événement désactivé — le thème d'origine de TIC MASTER est restauré. "
          "Toutes les personnalisations sont conservées.", "success")
    return _retour("apercu")


@bp.route("/admin/evenements-visuels/programmer", methods=["POST"])
@super_admin_required
def programmer():
    key = (request.form.get("key") or "").strip()
    if key and ve.get_theme(key, include_disabled=False) is None:
        flash("Thème inconnu.", "danger")
        return _retour("programmation")
    debut = ve.local_to_utc(request.form.get("debut", ""))
    fin = ve.local_to_utc(request.form.get("fin", ""))
    if not debut and not fin:
        flash("Indiquez au moins une date de début ou de fin.", "danger")
        return _retour("programmation")
    if debut and fin and fin <= debut:
        flash("La date de fin doit être postérieure à la date de début.", "danger")
        return _retour("programmation")
    ve.schedule(debut, fin, key)
    theme = ve.get_theme(key) if key else None
    log_audit("evenement.programme", target=key,
              details=f"debut={ve._iso(debut)} fin={ve._iso(fin)}")
    if theme:
        _prevenir(theme, True)
    flash("Programmation enregistrée : le thème s'activera et se désactivera "
          "automatiquement à ces horaires (heure de Madagascar).", "success")
    return _retour("programmation")


# ---------------------------------------------------------------------------
# Bandeau et fond d'écran global
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels/bandeau", methods=["POST"])
@super_admin_required
def bandeau():
    ve.set_banner(
        request.form.get("enabled") == "1",
        request.form.get("title", ""),
        request.form.get("sub", ""),
    )
    log_audit("evenement.bandeau", target="banner")
    flash("Bandeau événementiel mis à jour.", "success")
    return _retour("bandeau")


@bp.route("/admin/evenements-visuels/fond", methods=["POST"])
@super_admin_required
def fond():
    opacite = request.form.get("opacity", ve.DEFAULT_BG_OPACITY)
    octets, mime, nom = _lire_image("image")
    if octets is None:
        # Une image peut déjà exister : on ne fait que régler la transparence.
        if ve.has_asset("global") and request.form.get("keep"):
            ve.set_global_background("global", int(opacite or ve.DEFAULT_BG_OPACITY))
            flash("Transparence du fond enregistrée.", "success")
            return _retour("fond")
        flash(mime, "danger")
        return _retour("fond")
    ve.put_asset("global", octets, mime, nom)
    ve.set_global_background("global", int(opacite or ve.DEFAULT_BG_OPACITY))
    log_audit("evenement.fond", target="global", details=f"{nom} ({len(octets)} octets)")
    flash("Image de fond enregistrée : elle s'applique à tous les thèmes.", "success")
    return _retour("fond")


@bp.route("/admin/evenements-visuels/fond/supprimer", methods=["POST"])
@super_admin_required
def fond_supprimer():
    ve.drop_asset("global")
    ve.set_global_background("", ve.state()["background_opacity"])
    log_audit("evenement.fond.supprime", target="global")
    flash("Image de fond retirée.", "success")
    return _retour("fond")


# ---------------------------------------------------------------------------
# Personnalisation
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels/<key>/personnaliser", methods=["GET", "POST"])
@super_admin_required
def personnaliser(key: str):
    theme = _theme_or_404(key)

    if request.method == "POST":
        erreurs = ve.apply_customization(key, request.form)
        nom = request.form.get("name", "")
        emoji = request.form.get("emoji", "")
        tagline = request.form.get("tagline", "")
        if nom or emoji or tagline:
            ve.rename_theme(key, nom or theme["name"], emoji or theme["emoji"], tagline)
        if erreurs:
            for message in erreurs:
                flash(message, "danger")
        else:
            flash(f"Personnalisation de {theme['name']} enregistrée.", "success")
        log_audit("evenement.personnalise", target=key,
                  details=f"{len(request.form)} champ(s)")
        return redirect(url_for("evenements.personnaliser", key=key))

    return render_template(
        "admin/evenement_personnaliser.html",
        theme=ve.get_theme(key),
        key=key,
        fonts=ve.FONT_CHOICES,
        radius_choices=ve.RADIUS_CHOICES,
        shadow_choices=ve.SHADOW_CHOICES,
        custom_colors=ve.CUSTOM_COLORS,
        url_fond=ve.asset_url(f"{key}:bg") if ve.has_asset(f"{key}:bg") else "",
        etat=ve.state(),
        est_actif=(ve.state()["key"] == key and ve.resolve() is not None),
        aspect=request.args.get("cadre", "ordinateur"),
    )


@bp.route("/admin/evenements-visuels/<key>/image", methods=["POST"])
@super_admin_required
def image(key: str):
    theme = _theme_or_404(key)
    role = request.form.get("role", "bg")
    if role not in ("bg", "icon"):
        abort(400)
    octets, mime, nom = _lire_image("image")
    if octets is None:
        flash(mime, "danger")
        return redirect(url_for("evenements.personnaliser", key=key))
    ve.put_asset(f"{key}:{role}", octets, mime, nom)
    log_audit("evenement.image", target=f"{key}:{role}", details=f"{nom} ({len(octets)} o)")
    flash(("Image de fond du thème enregistrée." if role == "bg" else "Icône du thème enregistrée."),
          "success")
    return redirect(url_for("evenements.personnaliser", key=key))


@bp.route("/admin/evenements-visuels/<key>/image/supprimer", methods=["POST"])
@super_admin_required
def image_supprimer(key: str):
    role = request.form.get("role", "bg")
    ve.drop_asset(f"{key}:{role}")
    log_audit("evenement.image.supprime", target=f"{key}:{role}")
    flash("Image retirée.", "success")
    return redirect(url_for("evenements.personnaliser", key=key))


# ---------------------------------------------------------------------------
# Aperçu réel (iframes sur les vraies pages, réservé au fondateur)
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels/<key>/apercu")
@super_admin_required
def apercu(key: str):
    theme = _theme_or_404(key)
    return render_template(
        "admin/evenement_apercu.html", theme=theme, key=key, etat=ve.state(),
        # Jeton signé : permet de montrer la page de CONNEXION (publique) avec
        # le thème à l'essai, sans jamais l'appliquer aux autres visiteurs.
        jeton=ve.sign_preview(key),
        est_actif=(ve.state()["key"] == key and ve.resolve() is not None),
    )


# ---------------------------------------------------------------------------
# Catalogue : ajouter, retirer, (dés)activer un univers
# ---------------------------------------------------------------------------
@bp.route("/admin/evenements-visuels/nouveau", methods=["POST"])
@super_admin_required
def nouveau():
    nom = ve._safe_text(request.form.get("name"), 80)
    if not nom:
        flash("Donnez un nom au nouvel univers.", "danger")
        return _retour("nouveau")
    import re
    import secrets

    base = re.sub(r"[^a-z0-9]+", "-", nom.lower()).strip("-")[:40] or "theme"
    key = base
    while ve.get_theme(key) is not None:
        key = f"{base[:32]}-{secrets.token_hex(2)}"

    accent = ve._safe_color(request.form.get("accent", ""), "#22d3ee")
    secondaire = ve._safe_color(request.form.get("accent_2", ""), "#7dd3fc")
    fond = ve._safe_color(request.form.get("bg", ""), "#060b18")
    palette = dict(ve.CUSTOM_BASE)
    palette.update({
        "accent": accent,
        "accent_2": secondaire,
        "bg": fond,
        "bg_2": fond,
        "header_bg": ve._alpha(fond, .78),
        "sidebar_bg": f"linear-gradient(180deg, {ve._alpha(fond, .97)}, {fond})",
        "grad": f"linear-gradient(135deg, {accent} 0%, {secondaire} 100%)",
        "glow": ve._alpha(accent, .42),
        "accent_soft": ve._alpha(accent, .14),
    })
    ligne = ve.create_theme(
        key, nom, request.form.get("emoji", "🎨"),
        request.form.get("tagline", ""), request.form.get("description", ""),
        palette, actor=g.user,
    )
    log_audit("evenement.cree", target=ligne.key)
    flash(f"Univers « {nom} » créé. Personnalisez-le puis activez-le.", "success")
    return redirect(url_for("evenements.personnaliser", key=key))


@bp.route("/admin/evenements-visuels/<key>/supprimer", methods=["POST"])
@super_admin_required
def supprimer(key: str):
    theme = _theme_or_404(key)
    if theme.get("is_builtin"):
        flash("Les univers livrés avec TIC MASTER ne peuvent pas être supprimés — "
              "ils peuvent être retirés du catalogue.", "danger")
        return _retour("themes")
    if ve.delete_theme(key):
        log_audit("evenement.supprime", target=key)
        flash(f"Univers « {theme['name']} » supprimé.", "success")
    return _retour("themes")


@bp.route("/admin/evenements-visuels/<key>/disponibilite", methods=["POST"])
@super_admin_required
def disponibilite(key: str):
    theme = _theme_or_404(key)
    actif = request.form.get("enabled") == "1"
    ve.toggle_theme(key, actif)
    log_audit("evenement.disponibilite", target=key,
              details="disponible" if actif else "retire")
    flash(f"« {theme['name']} » {'proposé' if actif else 'retiré'} dans le catalogue.", "success")
    return _retour("themes")


# ---------------------------------------------------------------------------
# Ressources publiques (images + synchronisation)
# ---------------------------------------------------------------------------
@bp.route("/evenements-visuels/asset/<slot>")
def asset(slot: str):
    """Sert une image de thème depuis la base (aucune dépendance au disque)."""
    if not slot or len(slot) > 80 or ".." in slot or "/" in slot:
        abort(404)
    ligne = VisualAsset.query.filter_by(slot=slot).first()
    if ligne is None or not ligne.data:
        abort(404)
    reponse = make_response(ligne.data)
    reponse.headers["Content-Type"] = ligne.mime or "image/png"
    reponse.headers["Cache-Control"] = "public, max-age=31536000, immutable"
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    return reponse


@bp.route("/api/evenement-visuel")
def api_etat():
    """Version courante de l'événement (synchronisation des navigateurs)."""
    version = request.args.get("v", "")
    client = int(version) if version.isdigit() else None
    charge = ve.payload(client)
    reponse = jsonify(charge)
    reponse.headers["Cache-Control"] = "no-store, max-age=0"
    return reponse
