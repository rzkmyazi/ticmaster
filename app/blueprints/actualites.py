# -*- coding: utf-8 -*-
"""V3.6 — ACTUALITÉS : le réseau social éducatif de TIC MASTER.

Le fondateur a demandé « un véritable réseau social éducatif intégré à TIC
MASTER », inspiré de l'expérience d'usage de Facebook mais avec **l'identité
TIC MASTER** (bleu nuit, bleu électrique, cyan).

Ce module fournit :

* le **fil d'actualité** paginé (filtres Tout / Récent / Populaires /
  Pédagogie / Annonces), avec épinglage des annonces officielles ;
* la **publication** de textes, plusieurs images, vidéos, documents PDF et
  liens externes ;
* les **stories** de 24 heures (photo ou vidéo), avec suivi des vues ;
* les **réactions** (8 emojis sur les publications, 8 sur les commentaires) ;
* les **commentaires** et leurs **réponses**, modifiables et supprimables ;
* les **partages** (fil, salon, message privé, lien) ;
* les **signalements** et la **modération** (masquer, épingler, supprimer,
  suspendre temporairement le droit de publier) ;
* des **notifications** réelles à chaque interaction.

Tout est vérifié **côté serveur** : aucun droit n'est décidé par le navigateur.
Les fichiers sont stockés **en base** (comme les photos de profil et les pièces
jointes de la messagerie) : ils suivent les sauvegardes et survivent aux
redéploiements de Render, dont le disque est effacé à chaque mise en ligne.
"""
from __future__ import annotations

import re
import secrets
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from html import escape

from flask import (
    Blueprint, Response, abort, flash, g, jsonify, redirect, render_template, request, url_for,
)
from sqlalchemy import case, func, or_
from sqlalchemy.orm import joinedload

from ..extensions import db
from ..models import (
    FEED_ALIASES, FEED_FILTERS, POST_DOC_MAX_BYTES, POST_IMAGE_MAX_BYTES, POST_KINDS,
    POST_MAX_MEDIA, POST_VIDEO_MAX_BYTES, REACTION_KINDS, REACTION_LABELS, REACTION_UI,
    STORY_MAX_BYTES, STORY_TTL_HOURS, ROLE_USER, STATUS_ACTIVE,
    CommentReaction, Message, Post, PostBlock, PostComment, PostMedia, PostReaction,
    PostReport, PostShare, Story, StoryReply, StoryView, User, utcnow,
)
from ..messaging import peut_ecrire
from ..notifications import notify, notify_many, notify_staff
from ..security.core import limite_debit, log_audit, login_required
from ..text_safety import clean_text
from ..utils import is_real_image
from ..version import infos as infos_version

bp = Blueprint("actualites", __name__, url_prefix="/actualites")

#: Nombre de publications chargées par page (défilement infini).
PAGE_SIZE = 8
#: Longueur maximale d'un texte de publication / commentaire.
MAX_BODY = 4000
MAX_COMMENT = 800

#: Commentaires de premier niveau affichés d'emblée sous une publication.
COMMENTAIRES_INITIAUX = 2
#: Réponses affichées d'emblée sous un commentaire (à n'importe quel niveau).
REPONSES_INITIALES = 2
#: Taille d'un lot demandé par « Voir les X autres commentaires / réponses ».
COMMENTAIRES_LOT = 10
COMMENTAIRES_LOT_MAX = 30
#: Types de fichiers acceptés par famille.
IMAGE_EXT = {"png", "jpg", "jpeg", "gif", "webp"}
VIDEO_EXT = {"mp4", "webm", "ogv", "mov", "m4v"}
DOC_EXT = {"pdf", "doc", "docx", "ppt", "pptx", "xls", "xlsx", "txt", "csv", "zip", "odt", "ods"}
VIDEO_MAGIC = (b"\x00\x00\x00", b"ftyp", b"RIFF")     # mp4 / mov / webm-ish
PDF_MAGIC = (b"%PDF", b"PK\x03\x04", b"\xd0\xcf\x11\xe0")

MOTIF_IMAGE = re.compile(r"\.(png|jpe?g|gif|webp)$", re.I)


# --------------------------------------------------------------------------- #
# Petits utilitaires
# --------------------------------------------------------------------------- #
def _txt(value: str | None, limit: int) -> str:
    """Texte propre : jamais de HTML, longueur bornée."""
    return clean_text(value or "", limit=limit)


def _ext(nom: str) -> str:
    return (nom.rsplit(".", 1)[-1] if "." in (nom or "") else "").lower()


def _lien_sur(value: str) -> str:
    """Un lien externe n'est conservé que s'il est http(s)."""
    lien = (value or "").strip()
    if not lien:
        return ""
    if not re.match(r"^https?://", lien, re.I):
        lien = "https://" + lien
    if len(lien) > 400:
        return ""
    # Refus des schémas dangereux (javascript:, data:)
    if re.match(r"^(javascript|data|vbscript):", lien, re.I):
        return ""
    return lien


def _post_or_404(post_id: int) -> Post:
    post = db.session.get(Post, post_id)
    if post is None or post.deleted:
        abort(404)
    if post.hidden and not (g.user.is_admin or post.author_id == g.user.id):
        abort(404)
    return post


def _peut_moderer(user) -> bool:
    return bool(user and (user.is_admin or user.is_super_admin))


def _bloque(user) -> PostBlock | None:
    """Suspension de publication encore active, s'il y en a une."""
    maintenant = utcnow()
    return (
        PostBlock.query
        .filter(PostBlock.user_id == user.id, PostBlock.lifted_at.is_(None))
        .filter(or_(PostBlock.until.is_(None), PostBlock.until > maintenant))
        .order_by(PostBlock.created_at.desc())
        .first()
    )


def _peut_voir(post: Post, user) -> bool:
    if post.deleted:
        return False
    if post.hidden and not (_peut_moderer(user) or post.author_id == user.id):
        return False
    return True


# --------------------------------------------------------------------------- #
# 1. Le fil
# --------------------------------------------------------------------------- #
def _filtre_normalise(valeur: str | None) -> str:
    """Traduit l'adresse demandée en filtre connu (alias historiques compris)."""
    cle = (valeur or "").strip().lower()
    cle = FEED_ALIASES.get(cle, cle)
    return cle if cle in FEED_FILTERS else "pour_vous"


def _score_popularite():
    """Score réel d'une publication, calculé par le moteur de base de données.

    3 points par réaction, 4 par commentaire, 3 par partage : un commentaire
    montre davantage d'intérêt qu'une réaction. Aucune valeur inventée.
    """
    reactions = (db.session.query(func.count(PostReaction.id))
                 .filter(PostReaction.post_id == Post.id)
                 .correlate(Post).scalar_subquery())
    commentaires = (db.session.query(func.count(PostComment.id))
                    .filter(PostComment.post_id == Post.id)
                    .correlate(Post).scalar_subquery())
    partages = (db.session.query(func.count(PostShare.id))
                .filter(PostShare.post_id == Post.id)
                .correlate(Post).scalar_subquery())
    return reactions * 3 + commentaires * 4 + partages * 3


def _fil_query(filtre: str, recherche: str = ""):
    """Requête du fil selon le filtre et la recherche (tout est fait en base)."""
    query = Post.query.filter(Post.deleted.is_(False))
    if filtre == "pedagogie":
        query = query.filter(Post.kind.in_(("pedagogie", "defi")))
    elif filtre == "annonces":
        query = query.filter(Post.kind.in_(("annonce", "ecole")))
    if recherche:
        terme = f"%{recherche[:60]}%"
        query = query.filter(or_(Post.body.ilike(terme), Post.link_url.ilike(terme)))
    return query


def _posts_page(filtre: str, page: int, recherche: str = "") -> list[Post]:
    query = _fil_query(filtre, recherche).filter(Post.hidden.is_(False))
    if filtre == "populaires":
        query = query.order_by(Post.pinned.desc(), _score_popularite().desc(),
                               Post.created_at.desc())
    elif filtre == "recent":
        query = query.order_by(Post.created_at.desc())
    elif filtre == "pour_vous":
        # « Pour vous » : les annonces épinglées d'abord, puis ce qui a compté
        # ces deux derniers jours, puis la popularité réelle, puis la fraîcheur.
        recent = case((Post.created_at > utcnow() - timedelta(hours=48), 1), else_=0)
        query = query.order_by(Post.pinned.desc(), recent.desc(),
                               _score_popularite().desc(), Post.created_at.desc())
    else:
        query = query.order_by(Post.pinned.desc(), Post.created_at.desc())
    return (
        query.options(joinedload(Post.author), joinedload(Post.media))
        .limit(PAGE_SIZE).offset((page - 1) * PAGE_SIZE).all()
    )


def _stories_du_jour(user) -> list[dict]:
    """Stories vivantes (24 h), groupées par auteur, les non vues d'abord."""
    maintenant = utcnow()
    lignes = (
        Story.query.filter(Story.expires_at > maintenant)
        .options(joinedload(Story.author))
        .order_by(Story.created_at.desc()).limit(120).all()
    )
    vues = {v.story_id for v in StoryView.query.filter_by(user_id=user.id).all()}
    groupes: dict[int, dict] = {}
    for story in lignes:
        if story.author_id == user.id and story.id not in vues:
            vues.add(story.id)          # ses propres stories ne sont jamais « nouvelles »
        groupe = groupes.setdefault(story.author_id, {
            "auteur": story.author, "stories": [], "toutes_vues": True,
        })
        groupe["stories"].append(story)
        if story.id not in vues:
            groupe["toutes_vues"] = False
    liste = list(groupes.values())
    liste.sort(key=lambda item: (item["toutes_vues"], -max(s.created_at.timestamp() for s in item["stories"])))
    for groupe in liste:
        groupe["stories"].sort(key=lambda s: s.created_at)
        premiere = groupe["stories"][0]
        groupe["couverture"] = url_for("actualites.story_media", story_id=premiere.id)
    return liste


def _contexte_fil(filtre: str, page: int, recherche: str = "") -> dict:
    posts = _posts_page(filtre, page, recherche)
    maintenant = utcnow()
    return {
        "posts": posts,
        "page": page,
        "filtre": filtre,
        "a_suite": len(posts) == PAGE_SIZE,
        "reaction_ui": REACTION_UI,
        "reaction_kinds": REACTION_KINDS,
        "reaction_labels": REACTION_LABELS,
        "post_kinds": POST_KINDS,
        "maintenant": maintenant,
        "est_moderateur": _peut_moderer(g.user),
        "blocage": _bloque(g.user),
        "recherche": recherche,
    }


@bp.route("")
@login_required
def index():
    """Page ACTUALITÉS : stories, zone de publication, fil filtrable."""
    filtre = _filtre_normalise(request.args.get("filtre"))
    page = max(1, int(request.args.get("page") or 1))
    recherche = _txt(request.args.get("q"), 60)
    contexte = _contexte_fil(filtre, page, recherche)

    # Colonne de droite : annonces officielles, publications qui marchent,
    # membres qui publient — calculée en base, jamais inventée.
    maintenant = utcnow()
    annonces = (Post.query
                .filter(Post.deleted.is_(False), Post.hidden.is_(False),
                        Post.kind.in_(("annonce", "ecole")))
                .options(joinedload(Post.author))
                .order_by(Post.pinned.desc(), Post.created_at.desc()).limit(4).all())
    # « Ça marche en ce moment » : uniquement les publications qui ont reçu au
    # moins une réaction (un vrai signe d'intérêt). À défaut, les plus récentes.
    populaires = (db.session.query(Post)
                  .outerjoin(PostReaction, PostReaction.post_id == Post.id)
                  .filter(Post.deleted.is_(False), Post.hidden.is_(False),
                          Post.created_at > maintenant - timedelta(days=14))
                  .options(joinedload(Post.author), joinedload(Post.media))
                  .group_by(Post.id)
                  .having(func.count(PostReaction.id) > 0)
                  .order_by(func.count(PostReaction.id).desc(), Post.created_at.desc())
                  .limit(5).all())
    if not populaires:
        populaires = (Post.query
                      .filter(Post.deleted.is_(False), Post.hidden.is_(False))
                      .options(joinedload(Post.author), joinedload(Post.media))
                      .order_by(Post.created_at.desc()).limit(4).all())
    membres = (User.query.filter(User.status == STATUS_ACTIVE)
               .order_by(User.last_seen_at.is_(None), User.last_seen_at.desc())
               .limit(6).all())

    stats_miennes = {
        "publications": Post.query.filter(Post.author_id == g.user.id,
                                          Post.deleted.is_(False)).count(),
        "reactions_recues": (db.session.query(func.count(PostReaction.id))
                             .join(Post, PostReaction.post_id == Post.id)
                             .filter(Post.author_id == g.user.id,
                                     Post.deleted.is_(False)).scalar() or 0),
    }

    # Compteurs réels affichés sous chaque filtre (aucun chiffre inventé).
    compteurs_filtres = {
        "pour_vous": _fil_query("pour_vous").filter(Post.hidden.is_(False)).count(),
        "recent": _fil_query("recent").filter(Post.hidden.is_(False)).count(),
        "populaires": _fil_query("populaires").filter(Post.hidden.is_(False)).count(),
        "pedagogie": _fil_query("pedagogie").filter(Post.hidden.is_(False)).count(),
        "annonces": _fil_query("annonces").filter(Post.hidden.is_(False)).count(),
    }
    # Mes propres stories (pour le bouton « Votre story »).
    mes_stories = (Story.query.filter(Story.author_id == g.user.id,
                                      Story.expires_at > maintenant)
                   .order_by(Story.created_at.desc()).limit(1).all())

    # Les raccourcis de la navigation communautaire (colonne de gauche).
    raccourcis = [
        {"url": url_for("actualites.index"), "icon": "news", "label": "Fil d'actualité",
         "actif": True},
        {"url": url_for("social.messages"), "icon": "message", "label": "Messages"},
        {"url": url_for("user.online_users"), "icon": "users", "label": "Élèves en ligne"},
        {"url": url_for("user.announcements"), "icon": "megaphone", "label": "Annonces"},
        {"url": url_for("user.profile"), "icon": "user", "label": "Mon profil"},
    ]
    if _peut_moderer(g.user):
        raccourcis.append({"url": url_for("actualites.admin"), "icon": "shield",
                           "label": "Gestion des actualités"})

    return render_template(
        "actualites/index.html",
        stories=_stories_du_jour(g.user),
        mes_stories=mes_stories,
        stats_miennes=stats_miennes,
        filtres=FEED_FILTERS,
        compteurs_filtres=compteurs_filtres,
        raccourcis=raccourcis,
        annonces=annonces,
        populaires=populaires,
        membres=membres,
        version=infos_version(),
        **contexte,
    )


@bp.route("/api/fil")
@login_required
def api_fil():
    """Page suivante du fil, en HTML, pour le défilement infini."""
    filtre = _filtre_normalise(request.args.get("filtre"))
    page = max(1, int(request.args.get("page") or 1))
    recherche = _txt(request.args.get("q"), 60)
    contexte = _contexte_fil(filtre, page, recherche)
    html = render_template("actualites/_posts.html", **contexte)
    return jsonify({"ok": True, "html": html, "page": page,
                    "a_suite": contexte["a_suite"], "count": len(contexte["posts"])})


@bp.route("/api/nouveautes")
@login_required
def api_nouveautes():
    """Nombre de publications arrivées après la dernière visite du fil."""
    depuis = request.args.get("depuis") or ""
    try:
        moment = utcnow() - timedelta(seconds=min(86400, max(0, int(float(depuis)))))
    except (TypeError, ValueError):
        moment = utcnow() - timedelta(minutes=5)
    total = (Post.query.filter(Post.deleted.is_(False), Post.hidden.is_(False),
                               Post.created_at > moment).count())
    return jsonify({"ok": True, "nouveaux": total})


# --------------------------------------------------------------------------- #
# 2. Publication
# --------------------------------------------------------------------------- #
def _enregistrer_media(post: Post, fichiers, lien: str) -> list[str]:
    """Valide et enregistre les pièces jointes. Retourne les erreurs rencontrées."""
    erreurs: list[str] = []
    position = 0
    retenus = [f for f in fichiers if f and f.filename][:POST_MAX_MEDIA]
    if len([f for f in fichiers if f and f.filename]) > POST_MAX_MEDIA:
        erreurs.append(f"{POST_MAX_MEDIA} pièces jointes au plus par publication.")

    for envoi in retenus:
        nom = envoi.filename
        ext = _ext(nom)
        if ext in IMAGE_EXT:
            famille, kind, plafond = "image", "image", POST_IMAGE_MAX_BYTES
        elif ext in VIDEO_EXT:
            famille, kind, plafond = "video", "video", POST_VIDEO_MAX_BYTES
        elif ext in DOC_EXT:
            famille, kind, plafond = "document", "document", POST_DOC_MAX_BYTES
        else:
            erreurs.append(f"« {nom[:40]} » : format non pris en charge.")
            continue

        donnees = envoi.stream.read()
        taille = len(donnees)
        if taille == 0:
            continue
        if taille > plafond:
            erreurs.append(f"« {nom[:40]} » dépasse la limite de {plafond // (1024 * 1024)} Mo.")
            continue
        # Contrôle de signature sur les octets réellement reçus.
        if famille == "image" and not is_real_image(_Flux(donnees)):
            erreurs.append(f"« {nom[:40]} » n'est pas une image valide.")
            continue
        if famille == "video" and not any(donnees.startswith(s) or s in donnees[:12]
                                          for s in VIDEO_MAGIC):
            erreurs.append(f"« {nom[:40]} » n'est pas une vidéo lisible.")
            continue
        if famille == "document" and not any(donnees.startswith(s) for s in PDF_MAGIC):
            erreurs.append(f"« {nom[:40]} » n'est pas un document valide.")
            continue

        db.session.add(PostMedia(
            post_id=post.id, kind=kind, filename=f"{secrets.token_hex(12)}.{ext}",
            name=nom[:255], mime=envoi.mimetype or "", size=taille,
            data=donnees, position=position,
        ))
        position += 1

    if lien:
        db.session.add(PostMedia(post_id=post.id, kind="link", url=lien,
                                 name=lien[:255], position=position))
    return erreurs


class _Flux:
    """Petit adaptateur de lecture pour `is_real_image`."""

    def __init__(self, donnees: bytes):
        self.donnees = donnees
        self.position = 0

    def read(self, n: int = -1) -> bytes:
        fin = len(self.donnees) if n is None or n < 0 else self.position + n
        morceau = self.donnees[self.position:fin]
        self.position = min(fin, len(self.donnees))
        return morceau

    def tell(self) -> int:
        return self.position

    def seek(self, position: int, whence: int = 0) -> int:
        self.position = position if whence == 0 else self.position + position
        return self.position


@bp.route("/publier", methods=["POST"])
@login_required
@limite_debit("publier", 12, 600, 'Vous publiez trop vite. Patientez quelques minutes avant une nouvelle publication.')
def publier():
    """Crée une publication (texte, images, vidéo, document, lien)."""
    blocage = _bloque(g.user)
    if blocage:
        fin = blocage.until.strftime("%d/%m/%Y à %H:%M") if blocage.until else "prochainement"
        return jsonify({"ok": False,
                        "error": f"Votre droit de publier est suspendu jusqu'au {fin}."}), 403

    corps = _txt(request.form.get("body"), MAX_BODY)
    kind = (request.form.get("kind") or "general").strip()
    if kind not in POST_KINDS:
        kind = "general"
    # Une annonce officielle n'est publiée que par le personnel.
    if kind in ("annonce", "ecole") and not _peut_moderer(g.user):
        kind = "pedagogie"
    lien = _lien_sur(request.form.get("link") or "")

    fichiers = request.files.getlist("files")
    if not corps and not lien and not [f for f in fichiers if f and f.filename]:
        return jsonify({"ok": False, "error": "Écrivez un texte, ajoutez un média ou un lien."}), 400
    if not corps and kind in ("annonce", "ecole"):
        return jsonify({"ok": False, "error": "Une annonce doit contenir un texte."}), 400

    post = Post(author_id=g.user.id, body=corps, kind=kind, link_url=lien)
    db.session.add(post)
    db.session.flush()                     # identifiant nécessaire pour les médias

    erreurs = _enregistrer_media(post, fichiers, lien)
    if not corps and not post.media:
        db.session.rollback()
        return jsonify({"ok": False, "error": erreurs[0] if erreurs else "Publication vide."}), 400

    db.session.commit()
    log_audit("actualite.publiee", target=f"post#{post.id}", details=f"type={kind}")

    # --- Notifications réelles ---
    titre = f"{g.user.full_name or g.user.username} a publié"
    texte = (corps or "Nouvelle publication")[:120]
    lien_fil = url_for("actualites.index") + f"#post-{post.id}"
    if kind in ("annonce", "ecole"):
        destinataires = [u.id for u in User.query.filter_by(status=STATUS_ACTIVE)
                         .filter(User.id != g.user.id).all()]
        notify_many(destinataires, "annonce", f"Annonce : {texte}",
                    f"Publié par {g.user.full_name or g.user.username}", lien_fil,
                    actor=g.user, dedupe_key=f"actualite:{post.id}")
    elif kind == "defi":
        destinataires = [u.id for u in User.query.filter_by(status=STATUS_ACTIVE,
                                                             role=ROLE_USER).all()]
        notify_many(destinataires, "defi", f"Défi : {texte}",
                    "Un nouveau défi vous attend.", lien_fil,
                    actor=g.user, dedupe_key=f"actualite:{post.id}")

    db.session.refresh(post)
    carte = render_template("actualites/_carte.html", post=post,
                            est_moderateur=_peut_moderer(g.user), maintenant=utcnow())
    return jsonify({"ok": True, "id": post.id, "html": carte,
                    "avertissements": erreurs}), 201


@bp.route("/<int:post_id>/modifier", methods=["POST"])
@login_required
@limite_debit("modifier", 40, 600)
def modifier(post_id: int):
    post = _post_or_404(post_id)
    # Règle ACTUALITÉS (build 1.005.3) : chacun ne modifie que ses contenus.
    if post.author_id != g.user.id:
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez modifier que vos publications."}), 403
    charge = request.get_json(silent=True) or request.form
    corps = _txt(charge.get("body"), MAX_BODY)
    if not corps and not post.media:
        return jsonify({"ok": False, "error": "La publication ne peut pas être vide."}), 400
    post.body = corps
    post.edited_at = utcnow()
    db.session.commit()
    log_audit("actualite.modifiee", target=f"post#{post.id}")
    return jsonify({"ok": True, "body": post.body,
                    "edited": True})


@bp.route("/<int:post_id>/supprimer", methods=["POST"])
@login_required
@limite_debit("supprimer", 30, 600)
def supprimer(post_id: int):
    post = _post_or_404(post_id)
    # Règle ACTUALITÉS (build 1.005.3) : chacun ne supprime que ses contenus,
    # administrateur et super administrateur compris.
    if post.author_id != g.user.id:
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez supprimer que vos publications."}), 403
    post.deleted = True
    db.session.commit()
    log_audit("actualite.supprimee", target=f"post#{post.id}", details=f"par={g.user.username}")
    return jsonify({"ok": True})


# --------------------------------------------------------------------------- #
# 3. Réactions
# --------------------------------------------------------------------------- #
def _resume_reactions(post: Post) -> dict:
    comptes: dict[str, int] = {}
    for reaction in post.reactions:
        comptes[reaction.kind] = comptes.get(reaction.kind, 0) + 1
    resume = [{"kind": k, "emoji": REACTION_KINDS[k], "label": REACTION_LABELS[k],
               "count": comptes[k]} for k in REACTION_UI if comptes.get(k)]
    for k, n in comptes.items():                    # anciennes réactions hors interface
        if k not in REACTION_UI:
            resume.append({"kind": k, "emoji": REACTION_KINDS.get(k, "•"),
                           "label": REACTION_LABELS.get(k, k), "count": n})
    mienne = next((r.kind for r in post.reactions if r.user_id == g.user.id), "")
    return {"summary": resume, "current": mienne,
            "total": sum(item["count"] for item in resume),
            "top": (resume[0]["emoji"] if resume else "")}


@bp.route("/<int:post_id>/reagir", methods=["POST"])
@login_required
@limite_debit("reagir", 120, 60, 'Trop de réactions en peu de temps.')
def reagir(post_id: int):
    post = _post_or_404(post_id)
    charge = request.get_json(silent=True) or request.form
    kind = (charge.get("kind") or "").strip()
    if kind not in REACTION_KINDS:
        return jsonify({"ok": False, "error": "Réaction inconnue."}), 400

    existante = PostReaction.query.filter_by(post_id=post.id, user_id=g.user.id).first()
    if existante and existante.kind == kind:
        db.session.delete(existante)
    elif existante:
        existante.kind = kind
    else:
        db.session.add(PostReaction(post_id=post.id, user_id=g.user.id, kind=kind))
        if post.author_id != g.user.id:
            notify(post.author_id, "reaction",
                   f"{g.user.full_name or g.user.username} a réagi à votre publication",
                   f"{REACTION_LABELS[kind]} — {(post.body or '')[:90]}",
                   url_for("actualites.index") + f"#post-{post.id}", actor=g.user,
                   commit=False, dedupe_hours=0)
    db.session.commit()
    db.session.expire_all()
    return jsonify({"ok": True, **_resume_reactions(db.session.get(Post, post.id))})


# --------------------------------------------------------------------------- #
# 4. Commentaires et réponses
# --------------------------------------------------------------------------- #
@dataclass
class NoeudCommentaire:
    """Un commentaire prêt à afficher, avec ses premières réponses.

    Le serveur fabrique cet objet une seule fois ; le gabarit l'affiche et le
    navigateur ne fait qu'ouvrir ou refermer des branches déjà décidées ici.
    """

    id: int
    auteur: User
    corps: str
    cree_le: datetime
    modifie: bool
    parent_id: int | None
    profondeur: int
    est_moi: bool
    ma_reaction: str
    reactions: list
    enfants: list
    restants: int
    nb_reponses: int


def _entier(valeur, defaut: int) -> int:
    try:
        return int(valeur)
    except (TypeError, ValueError):
        return defaut


def _index_commentaires(post: Post):
    """Tous les commentaires d'une publication en deux requêtes au total.

    * la première lit les commentaires (ordre chronologique stable) ;
    * la seconde lit toutes leurs réactions.

    Le résultat est mis en cache pour la durée de la requête HTTP : les cartes
    d'un même post ne relancent jamais les mêmes SELECT.
    """
    cache = getattr(g, "_idx_commentaires", None)
    if cache is None:
        cache = {}
        g._idx_commentaires = cache
    if post.id in cache:
        return cache[post.id]
    lignes = (PostComment.query.filter_by(post_id=post.id)
              .options(joinedload(PostComment.author))
              .order_by(PostComment.created_at, PostComment.id).all())
    par_parent: dict = defaultdict(list)
    parents: dict = {}
    for c in lignes:
        par_parent[c.parent_id].append(c)
        parents[c.id] = c.parent_id
    reactions: dict = defaultdict(list)
    if lignes:
        for r in (CommentReaction.query
                  .filter(CommentReaction.comment_id.in_([c.id for c in lignes])).all()):
            reactions[r.comment_id].append(r)
    cache[post.id] = (par_parent, reactions, parents)
    return cache[post.id]


def _profondeur(comment: PostComment, parents: dict) -> int:
    """Profondeur réelle d'un commentaire (0 = commentaire de premier niveau)."""
    niveau, courant, garde = 0, parents.get(comment.id), 0
    while courant is not None and garde < 200:
        niveau += 1
        courant = parents.get(courant)
        garde += 1
    return niveau


def _noeud(comment: PostComment, par_parent, reactions, profondeur: int,
           budget: int) -> NoeudCommentaire:
    """Construit l'arbre affiché : `budget` réponses visibles par niveau."""
    enfants = par_parent.get(comment.id, []) if par_parent else []
    visibles = enfants[:budget]
    mes_reactions = reactions.get(comment.id, []) if reactions else []
    moi = getattr(g, "user", None)
    mienne = next((r.kind for r in mes_reactions if moi and r.user_id == moi.id), "")
    comptes: dict = {}
    for r in mes_reactions:
        comptes[r.kind] = comptes.get(r.kind, 0) + 1
    return NoeudCommentaire(
        id=comment.id,
        auteur=comment.author,
        corps=comment.body,
        cree_le=comment.created_at,
        modifie=bool(comment.edited_at),
        parent_id=comment.parent_id,
        profondeur=profondeur,
        est_moi=bool(moi and comment.author_id == moi.id),
        ma_reaction=mienne,
        reactions=[{"kind": k, "emoji": REACTION_KINDS.get(k, "•"), "count": n}
                   for k, n in sorted(comptes.items())],
        enfants=[_noeud(e, par_parent, reactions, profondeur + 1, budget) for e in visibles],
        restants=max(0, len(enfants) - len(visibles)),
        nb_reponses=len(enfants),
    )


@bp.app_template_global()
def arbre_commentaires(post: Post) -> dict:
    """Contexte d'affichage des commentaires d'une publication.

    Utilisé directement par `_carte.html` : deux commentaires de premier
    niveau, deux réponses par commentaire, et le compte exact de ce qui reste.
    """
    par_parent, reactions, _parents = _index_commentaires(post)
    tops = par_parent.get(None, [])
    visibles = tops[:COMMENTAIRES_INITIAUX]
    return {
        "noeuds": [_noeud(c, par_parent, reactions, 0, REPONSES_INITIALES) for c in visibles],
        "affiches": len(visibles),
        "total": len(tops),
        "total_general": sum(len(v) for v in par_parent.values()),
        "restants": max(0, len(tops) - len(visibles)),
        "initiaux": COMMENTAIRES_INITIAUX,
    }


def _commentaire_json(comment: PostComment) -> dict:
    par_parent, reactions, parents = _index_commentaires(comment.post)
    noeud = _noeud(comment, par_parent, reactions, _profondeur(comment, parents),
                   REPONSES_INITIALES)
    return {
        "id": noeud.id,
        "author": noeud.auteur.full_name or noeud.auteur.username,
        "author_id": noeud.auteur.id,
        "body": noeud.corps,
        "created": noeud.cree_le.strftime("%d/%m/%Y %H:%M"),
        "edited": noeud.modifie,
        "parent_id": noeud.parent_id,
        "profondeur": noeud.profondeur,
        "mine": noeud.est_moi,
        "my_reaction": noeud.ma_reaction,
        "reactions": noeud.reactions,
    }


def _noeud_html(noeud: NoeudCommentaire, post: Post) -> str:
    return render_template("actualites/_commentaire.html", noeuds=[noeud], post=post,
                           maintenant=utcnow())


def _notifier_auteur(post: Post, titre: str, corps: str, cle: str) -> None:
    if post.author_id != g.user.id:
        notify(post.author_id, "commentaire", titre, corps,
               url_for("actualites.index") + f"#post-{post.id}", actor=g.user,
               commit=False, dedupe_key=cle)


@bp.route("/<int:post_id>/commenter", methods=["POST"])
@login_required
@limite_debit("commenter", 40, 300, 'Vous commentez trop vite. Patientez un instant.')
def commenter(post_id: int):
    post = _post_or_404(post_id)
    charge = request.get_json(silent=True) or request.form
    corps = _txt(charge.get("body"), MAX_COMMENT)
    if not corps:
        return jsonify({"ok": False, "error": "Le commentaire est vide."}), 400

    parent = None
    parent_id = charge.get("parent_id")
    if parent_id not in (None, "", 0, "0"):
        parent = db.session.get(PostComment, _entier(parent_id, 0))
        # On ne répond qu'à un commentaire de la MÊME publication, à n'importe
        # quel niveau (commentaire, réponse, sous-réponse…).
        if parent is None or parent.post_id != post.id:
            return jsonify({"ok": False,
                            "error": "Le commentaire auquel vous répondez est introuvable."}), 404

    comment = PostComment(post_id=post.id, author_id=g.user.id, body=corps,
                          parent_id=parent.id if parent else None)
    db.session.add(comment)
    db.session.flush()

    if parent is not None and parent.author_id != g.user.id:
        notify(parent.author_id, "commentaire",
               f"{g.user.full_name or g.user.username} a répondu à votre commentaire",
               corps[:120], url_for("actualites.index") + f"#post-{post.id}",
               actor=g.user, commit=False, dedupe_hours=0)
    _notifier_auteur(post, f"{g.user.full_name or g.user.username} a commenté votre publication",
                     corps[:120], f"comment:{comment.id}")
    db.session.commit()
    log_audit("actualite.commentee", target=f"post#{post.id}")

    g._idx_commentaires = {}
    par_parent, reactions, parents = _index_commentaires(post)
    noeud = _noeud(comment, par_parent, reactions, _profondeur(comment, parents),
                   REPONSES_INITIALES)
    total = PostComment.query.filter_by(post_id=post.id).count()
    return jsonify({"ok": True, "comment": _commentaire_json(comment),
                    "html": _noeud_html(noeud, post), "depth": noeud.profondeur,
                    "parent_id": noeud.parent_id, "total": total}), 201


@bp.route("/<int:post_id>/commentaires")
@login_required
def api_commentaires(post_id: int):
    """Lots de commentaires de premier niveau (« Voir les X autres commentaires »)."""
    post = _post_or_404(post_id)
    offset = max(0, _entier(request.args.get("offset"), COMMENTAIRES_INITIAUX))
    limite = min(COMMENTAIRES_LOT_MAX, max(1, _entier(request.args.get("limite"),
                                                      COMMENTAIRES_LOT)))
    par_parent, reactions, _parents = _index_commentaires(post)
    tops = par_parent.get(None, [])
    tranche = tops[offset:offset + limite]
    noeuds = [_noeud(c, par_parent, reactions, 0, REPONSES_INITIALES) for c in tranche]
    suivant = offset + len(tranche)
    return jsonify({
        "ok": True,
        "html": render_template("actualites/_commentaire.html", noeuds=noeuds,
                                post=post, maintenant=utcnow()),
        "offset": suivant,
        "restants": max(0, len(tops) - suivant),
        "total": len(tops),
    })


@bp.route("/commentaire/<int:comment_id>/reponses")
@login_required
def api_reponses(comment_id: int):
    """Lots de réponses d'un commentaire, à n'importe quelle profondeur."""
    comment = db.session.get(PostComment, comment_id)
    if comment is None or comment.post.deleted:
        abort(404)
    offset = max(0, _entier(request.args.get("offset"), REPONSES_INITIALES))
    limite = min(COMMENTAIRES_LOT, max(1, _entier(request.args.get("limite"),
                                                  COMMENTAIRES_LOT)))
    par_parent, reactions, parents = _index_commentaires(comment.post)
    enfants = par_parent.get(comment.id, [])
    tranche = enfants[offset:offset + limite]
    niveau = _profondeur(comment, parents) + 1
    noeuds = [_noeud(e, par_parent, reactions, niveau, REPONSES_INITIALES) for e in tranche]
    suivant = offset + len(tranche)
    return jsonify({
        "ok": True,
        "html": render_template("actualites/_commentaire.html", noeuds=noeuds,
                                post=comment.post, maintenant=utcnow()),
        "offset": suivant,
        "restants": max(0, len(enfants) - suivant),
        "total": len(enfants),
    })


@bp.route("/commentaire/<int:comment_id>/modifier", methods=["POST"])
@login_required
@limite_debit("modifier_commentaire", 40, 300)
def modifier_commentaire(comment_id: int):
    comment = db.session.get(PostComment, comment_id)
    if comment is None or comment.post.deleted:
        abort(404)
    if comment.author_id != g.user.id:
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez modifier que vos propres commentaires."}), 403
    charge = request.get_json(silent=True) or request.form
    corps = _txt(charge.get("body"), MAX_COMMENT)
    if not corps:
        return jsonify({"ok": False, "error": "Le commentaire est vide."}), 400
    comment.body = corps
    comment.edited_at = utcnow()
    db.session.commit()
    g._idx_commentaires = {}
    par_parent, reactions, parents = _index_commentaires(comment.post)
    noeud = _noeud(comment, par_parent, reactions, _profondeur(comment, parents),
                   REPONSES_INITIALES)
    return jsonify({"ok": True, "comment": _commentaire_json(comment),
                    "html": _noeud_html(noeud, comment.post)})


@bp.route("/commentaire/<int:comment_id>/supprimer", methods=["POST"])
@login_required
@limite_debit("supprimer_commentaire", 30, 300)
def supprimer_commentaire(comment_id: int):
    """Suppression par le seul auteur — la branche entière disparaît.

    Les administrateurs n'ont **aucun** privilège ici : la règle du module
    ACTUALITÉS est « chacun ne touche qu'à ses propres contenus ».
    """
    comment = db.session.get(PostComment, comment_id)
    if comment is None:
        abort(404)
    if comment.author_id != g.user.id:
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez supprimer que vos propres commentaires."}), 403
    post = comment.post
    par_parent, _reactions, _parents = _index_commentaires(post)
    a_supprimer, pile = [], [comment.id]
    while pile:                                  # toute la descendance, sans limite
        identifiant = pile.pop()
        a_supprimer.append(identifiant)
        pile.extend(e.id for e in par_parent.get(identifiant, []))
    CommentReaction.query.filter(CommentReaction.comment_id.in_(a_supprimer)).delete(
        synchronize_session=False)
    PostComment.query.filter(PostComment.id.in_(a_supprimer)).delete(synchronize_session=False)
    db.session.commit()
    log_audit("actualite.commentaire_supprime", target=f"post#{post.id}")
    total = PostComment.query.filter_by(post_id=post.id).count()
    return jsonify({"ok": True, "supprimes": len(a_supprimer), "total": total})


@bp.route("/commentaire/<int:comment_id>/reagir", methods=["POST"])
@login_required
@limite_debit("reagir_commentaire", 120, 60, 'Trop de réactions en peu de temps.')
def reagir_commentaire(comment_id: int):
    comment = db.session.get(PostComment, comment_id)
    if comment is None or comment.post.deleted:
        abort(404)
    charge = request.get_json(silent=True) or request.form
    kind = (charge.get("kind") or "").strip()
    if kind not in REACTION_KINDS:
        return jsonify({"ok": False, "error": "Réaction inconnue."}), 400
    existante = CommentReaction.query.filter_by(comment_id=comment.id, user_id=g.user.id).first()
    if existante and existante.kind == kind:
        db.session.delete(existante)
    elif existante:
        existante.kind = kind
    else:
        db.session.add(CommentReaction(comment_id=comment.id, user_id=g.user.id, kind=kind))
        if comment.author_id != g.user.id:
            notify(comment.author_id, "reaction",
                   f"{g.user.full_name or g.user.username} a réagi à votre commentaire",
                   f"{REACTION_LABELS[kind]} — {comment.body[:80]}",
                   url_for("actualites.index") + f"#post-{comment.post_id}",
                   actor=g.user, commit=False, dedupe_hours=0)
    db.session.commit()
    return jsonify({"ok": True, "comment": _commentaire_json(comment)})


# --------------------------------------------------------------------------- #
# 5. Partages
# --------------------------------------------------------------------------- #
@bp.route("/<int:post_id>/partager", methods=["POST"])
@login_required
@limite_debit("partager", 30, 600)
def partager(post_id: int):
    post = _post_or_404(post_id)
    charge = request.get_json(silent=True) or request.form
    cible = (charge.get("target") or "fil").strip()
    note = _txt(charge.get("note"), 400)
    reference = (charge.get("ref") or "").strip()[:120]

    if cible not in ("fil", "salon", "message", "lien"):
        return jsonify({"ok": False, "error": "Destination inconnue."}), 400

    if cible == "fil":
        # Un vrai repartage : nouvelle publication qui pointe vers l'originale.
        copie = Post(author_id=g.user.id, body=note or "",
                     kind="general", link_url=url_for("actualites.index") + f"#post-{post.id}")
        db.session.add(copie)
        db.session.flush()
        originaux = post.media[:2]
        for position, media in enumerate(originaux):
            db.session.add(PostMedia(post_id=copie.id, kind=media.kind,
                                     filename=media.filename, name=media.name,
                                     mime=media.mime, size=media.size, url=media.url,
                                     data=media.data, position=position))
        db.session.add(PostShare(post_id=post.id, user_id=g.user.id, target="fil",
                                 note=note, target_ref=str(copie.id)))
        if post.author_id != g.user.id:
            notify(post.author_id, "partage",
                   f"{g.user.full_name or g.user.username} a partagé votre publication",
                   (post.body or "")[:90], url_for("actualites.index") + f"#post-{post.id}",
                   actor=g.user, commit=False, dedupe_hours=0)
        db.session.commit()
        return jsonify({"ok": True, "message": "Publication partagée dans votre fil.",
                        "nouveau_post": copie.id})

    if cible == "salon":
        # Le salon existe-t-il ? On réutilise le message du salon choisi.
        room = reference or "general"
        texte = (note + "\n" if note else "") + "Publication partagée : " + \
                (post.body or "voir la publication")[:300] + \
                "\n" + url_for("actualites.index", _external=False) + f"#post-{post.id}"
        db.session.add(Message(room=room, sender_id=g.user.id, body=texte[:2000]))
        db.session.add(PostShare(post_id=post.id, user_id=g.user.id, target="salon",
                                 note=note, target_ref=room))
        if post.author_id != g.user.id:
            notify(post.author_id, "partage",
                   f"{g.user.full_name or g.user.username} a partagé votre publication dans un salon",
                   room, url_for("social.messages"), actor=g.user, commit=False, dedupe_hours=0)
        db.session.commit()
        return jsonify({"ok": True, "message": "Partagé dans le salon."})

    if cible == "message":
        try:
            destinataire = int(reference)
        except (TypeError, ValueError):
            return jsonify({"ok": False, "error": "Destinataire inconnu."}), 400
        cible_user = db.session.get(User, destinataire)
        if cible_user is None or cible_user.id == g.user.id:
            return jsonify({"ok": False, "error": "Destinataire inconnu."}), 400
        if not peut_ecrire(g.user, cible_user):
            return jsonify({"ok": False,
                            "error": "Vous ne pouvez pas écrire à cette personne."}), 403
        room = f"dm:{min(g.user.id, cible_user.id)}:{max(g.user.id, cible_user.id)}"
        texte = (note + "\n" if note else "") + "Publication partagée : " + \
                (post.body or "")[:300] + "\n" + url_for("actualites.index") + f"#post-{post.id}"
        db.session.add(Message(room=room, sender_id=g.user.id, body=texte[:2000]))
        db.session.add(PostShare(post_id=post.id, user_id=g.user.id, target="message",
                                 note=note, target_ref=str(cible_user.id)))
        notify(cible_user.id, "message",
               f"{g.user.full_name or g.user.username} vous a envoyé une publication",
               (post.body or "")[:90], url_for("social.messages"), actor=g.user,
               commit=False, dedupe_hours=0)
        db.session.commit()
        return jsonify({"ok": True, "message": f"Envoyé à {cible_user.full_name or cible_user.username}."})

    # lien : on renvoie l'adresse à copier (le navigateur copie, le serveur trace)
    url_public = url_for("actualites.index", _external=True) + f"#post-{post.id}"
    db.session.add(PostShare(post_id=post.id, user_id=g.user.id, target="lien",
                             note=note, target_ref=url_public[:120]))
    db.session.commit()
    return jsonify({"ok": True, "message": "Lien copié.", "url": url_public})


# --------------------------------------------------------------------------- #
# 6. Signalements
# --------------------------------------------------------------------------- #
RAISONS = {
    "info_fausse": "Information fausse",
    "harcele": "Harcèlement ou insulte",
    "hors_sujet": "Hors sujet",
    "spam": "Spam ou publicité",
    "contenu_choquant": "Contenu choquant",
    "droits": "Droits d'auteur",
    "autre": "Autre",
}


@bp.route("/<int:post_id>/signaler", methods=["POST"])
@login_required
@limite_debit("signaler", 15, 3600, 'Vous avez déjà signalé beaucoup de contenus. Merci de patienter.')
def signaler(post_id: int):
    post = _post_or_404(post_id)
    charge = request.get_json(silent=True) or request.form
    raison = (charge.get("reason") or "autre").strip()
    if raison not in RAISONS:
        raison = "autre"
    details = _txt(charge.get("details"), 400)

    deja = PostReport.query.filter_by(post_id=post.id, reporter_id=g.user.id,
                                      status="ouvert").first()
    if deja:
        return jsonify({"ok": True, "message": "Ce contenu est déjà signalé. Merci !"})

    db.session.add(PostReport(post_id=post.id, reporter_id=g.user.id,
                              reason=raison, details=details))
    db.session.commit()
    notify_staff("signalement", "Nouveau signalement",
                 f"{RAISONS[raison]} — publication de "
                 f"{post.author.full_name or post.author.username}",
                 url_for("actualites.admin"), actor=g.user,
                 dedupe_key=f"signalement:{post.id}:{g.user.id}")
    log_audit("actualite.signalee", target=f"post#{post.id}", details=raison)
    return jsonify({"ok": True, "message": "Signalement transmis à l'administration."})


# --------------------------------------------------------------------------- #
# 7. Stories
# --------------------------------------------------------------------------- #
def _story_json(story: Story, vues: set[int]) -> dict:
    return {
        "id": story.id,
        "auteur": story.author.full_name or story.author.username,
        "auteur_id": story.author_id,
        "initiale": (story.author.full_name or story.author.username)[:2].upper(),
        "legende": story.caption or "",
        "kind": story.kind,
        "url": url_for("actualites.story_media", story_id=story.id),
        "cree": story.created_at.strftime("%d/%m %H:%M"),
        "vue": story.id in vues,
        "vues": len(story.views),
        "reponses": len(story.replies) if story.author_id == g.user.id else 0,
        "mienne": story.author_id == g.user.id,
    }


@bp.route("/stories", methods=["POST"])
@login_required
@limite_debit("creer_story", 12, 3600, 'Trop de stories publiées coup sur coup.')
def creer_story():
    blocage = _bloque(g.user)
    if blocage:
        return jsonify({"ok": False, "error": "Votre droit de publier est suspendu."}), 403

    envoi = request.files.get("file")
    legende = _txt(request.form.get("caption"), 200)
    if not envoi or not envoi.filename:
        return jsonify({"ok": False, "error": "Choisissez une photo ou une vidéo."}), 400

    ext = _ext(envoi.filename)
    if ext in IMAGE_EXT:
        kind = "image"
    elif ext in VIDEO_EXT:
        kind = "video"
    else:
        return jsonify({"ok": False, "error": "Formats acceptés : image ou vidéo courte."}), 400

    donnees = envoi.stream.read()
    if not donnees or len(donnees) > STORY_MAX_BYTES:
        return jsonify({"ok": False,
                        "error": f"Fichier vide ou trop lourd (max {STORY_MAX_BYTES // (1024*1024)} Mo)."}), 400
    if kind == "image" and not is_real_image(_Flux(donnees)):
        return jsonify({"ok": False, "error": "Cette image est illisible."}), 400
    if kind == "video" and not any(donnees.startswith(s) or s in donnees[:12] for s in VIDEO_MAGIC):
        return jsonify({"ok": False, "error": "Cette vidéo est illisible."}), 400

    story = Story(author_id=g.user.id, kind=kind, name=envoi.filename[:255],
                  mime=envoi.mimetype or "", size=len(donnees), data=donnees,
                  caption=legende, expires_at=utcnow() + timedelta(hours=STORY_TTL_HOURS))
    db.session.add(story)
    db.session.commit()
    log_audit("story.publiee", target=f"story#{story.id}")
    return jsonify({"ok": True, "id": story.id, "message": "Story publiée pour 24 heures."}), 201


@bp.route("/stories/<int:story_id>")
@login_required
def story_media(story_id: int):
    """Sert la photo / vidéo d'une story vivante (jamais un fichier arbitraire)."""
    story = db.session.get(Story, story_id)
    if story is None or not story.is_alive():
        abort(404)
    return _reponse_media(story.data, story.mime or "application/octet-stream", inline=True)


@bp.route("/stories/<int:story_id>/vue", methods=["POST"])
@login_required
@limite_debit("story_vue", 300, 3600)
def story_vue(story_id: int):
    story = db.session.get(Story, story_id)
    if story is None or not story.is_alive():
        abort(404)
    if not StoryView.query.filter_by(story_id=story.id, user_id=g.user.id).first():
        db.session.add(StoryView(story_id=story.id, user_id=g.user.id))
        db.session.commit()
    return jsonify({"ok": True})


@bp.route("/api/stories")
@login_required
def api_stories():
    groupes = _stories_du_jour(g.user)
    vues = {v.story_id for v in StoryView.query.filter_by(user_id=g.user.id).all()}
    return jsonify({"ok": True, "groupes": [
        {"auteur": item["auteur"].display_name,
         "auteur_id": item["auteur"].id,
         "avatar": url_for("user.avatar", filename=item["auteur"].avatar_filename)
         if item["auteur"].has_avatar else "",
         "toutes_vues": item["toutes_vues"],
         "stories": [_story_json(s, vues) for s in item["stories"]]}
        for item in groupes
    ]})


@bp.route("/stories/<int:story_id>/repondre", methods=["POST"])
@login_required
@limite_debit("repondre_story", 60, 600)
def repondre_story(story_id: int):
    """Répond à une story : la réponse part en message privé à l'auteur.

    Build 1.005.2 — même logique que les autres réseaux sociaux : la réponse
    n'est pas publique, elle arrive dans la conversation privée et déclenche
    une notification réelle.
    """
    story = db.session.get(Story, story_id)
    if story is None or not story.is_alive():
        abort(404)
    charge = request.get_json(silent=True) or request.form
    corps = _txt(charge.get("body"), 400)
    if not corps:
        return jsonify({"ok": False, "error": "Message vide."}), 400

    auteur = story.author
    if auteur.id == g.user.id:
        return jsonify({"ok": False, "error": "C'est votre story."}), 400
    if not peut_ecrire(g.user, auteur):
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez pas écrire à cette personne."}), 403

    db.session.add(StoryReply(story_id=story.id, author_id=g.user.id, body=corps))
    room = f"dm:{min(g.user.id, auteur.id)}:{max(g.user.id, auteur.id)}"
    db.session.add(Message(room=room, sender_id=g.user.id,
                           body=f"Réponse à votre story : {corps}"[:2000]))
    db.session.commit()

    notify(auteur.id, "message",
           f"Réponse de {g.user.display_name} à votre story",
           corps[:120], url_for("social.messages"), actor=g.user,
           dedupe_hours=0)
    log_audit("story.reponse", target=f"story#{story.id}")
    return jsonify({"ok": True, "message": "Réponse envoyée à "
                    f"{auteur.display_name}."}), 201


@bp.route("/api/version")
@login_required
def api_version():
    """Version et build affichés dans l'interface (« V3.6 build 1.005.2 »)."""
    return jsonify({"ok": True, **infos_version()})


# --------------------------------------------------------------------------- #
# 8. Médias des publications
# --------------------------------------------------------------------------- #
def _reponse_media(donnees: bytes, mime: str, inline: bool = True):
    from flask import Response
    reponse = Response(donnees or b"", mimetype=mime or "application/octet-stream")
    reponse.headers["Content-Disposition"] = ("inline" if inline else "attachment")
    reponse.headers["Cache-Control"] = "private, max-age=86400"
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    return reponse


@bp.route("/media/<int:media_id>")
@login_required
def media(media_id: int):
    """Image ou vidéo d'une publication."""
    media_ = db.session.get(PostMedia, media_id)
    if media_ is None or media_.data is None:
        abort(404)
    if not _peut_voir(media_.post, g.user):
        abort(404)
    return _reponse_media(media_.data, media_.mime, inline=True)


@bp.route("/document/<int:media_id>")
@login_required
def document(media_id: int):
    """Document joint : téléchargé, jamais exécuté dans la page."""
    media_ = db.session.get(PostMedia, media_id)
    if media_ is None or media_.data is None:
        abort(404)
    if not _peut_voir(media_.post, g.user):
        abort(404)
    from flask import Response
    reponse = Response(media_.data, mimetype=media_.mime or "application/octet-stream")
    nom = (media_.name or "document").replace('"', "")
    reponse.headers["Content-Disposition"] = f'attachment; filename="{nom}"'
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    reponse.headers["Cache-Control"] = "private, max-age=86400"
    return reponse


# --------------------------------------------------------------------------- #
# 9. Espace administrateur — GESTION DES ACTUALITÉS
# --------------------------------------------------------------------------- #
def _admin_required():
    if not _peut_moderer(g.user):
        abort(403)


@bp.route("/admin")
@login_required
def admin():
    """Tableau de bord de la communauté : publications, signalements, stats."""
    _admin_required()
    filtre = (request.args.get("etat") or "tous").strip()
    recherche = (request.args.get("q") or "").strip()

    query = Post.query
    if filtre == "masquees":
        query = query.filter(Post.hidden.is_(True))
    elif filtre == "epinglees":
        query = query.filter(Post.pinned.is_(True))
    elif filtre == "signalees":
        signalees = db.session.query(PostReport.post_id).filter(PostReport.status == "ouvert")
        query = query.filter(Post.id.in_(signalees))
    elif filtre == "supprimees":
        query = query.filter(Post.deleted.is_(True))
    else:
        query = query.filter(Post.deleted.is_(False))
    if recherche:
        query = query.join(User, Post.author_id == User.id).filter(or_(
            Post.body.ilike(f"%{recherche}%"),
            User.username.ilike(f"%{recherche}%"),
            User.full_name.ilike(f"%{recherche}%"),
        ))

    posts = (query.options(joinedload(Post.author), joinedload(Post.media))
             .order_by(Post.pinned.desc(), Post.created_at.desc()).limit(120).all())
    signalements = (PostReport.query.filter_by(status="ouvert")
                    .options(joinedload(PostReport.reporter), joinedload(PostReport.post))
                    .order_by(PostReport.created_at.desc()).limit(60).all())
    blocages = (PostBlock.query.filter(PostBlock.lifted_at.is_(None))
                .options(joinedload(PostBlock.user))
                .order_by(PostBlock.created_at.desc()).limit(40).all())

    maintenant = utcnow()
    stats = {
        "publications": Post.query.filter(Post.deleted.is_(False)).count(),
        "masquees": Post.query.filter(Post.hidden.is_(True)).count(),
        "epinglees": Post.query.filter(Post.pinned.is_(True)).count(),
        "reactions": PostReaction.query.count() + CommentReaction.query.count(),
        "commentaires": PostComment.query.count(),
        "partages": PostShare.query.count(),
        "signalements_ouverts": PostReport.query.filter_by(status="ouvert").count(),
        "stories_vivantes": Story.query.filter(Story.expires_at > maintenant).count(),
        "auteurs_7_jours": db.session.query(func.count(func.distinct(Post.author_id))).filter(
            Post.created_at > maintenant - timedelta(days=7), Post.deleted.is_(False)).scalar() or 0,
        "publications_7_jours": Post.query.filter(
            Post.created_at > maintenant - timedelta(days=7), Post.deleted.is_(False)).count(),
    }
    return render_template("actualites/admin.html", posts=posts, stats=stats,
                           signalements=signalements, blocages=blocages,
                           raisons=RAISONS, filtre=filtre, q=recherche,
                           post_kinds=POST_KINDS)


@bp.route("/admin/<int:post_id>/masquer", methods=["POST"])
@login_required
def admin_masquer(post_id: int):
    _admin_required()
    post = db.session.get(Post, post_id) or abort(404)
    if post.author_id != g.user.id:
        abort(403)          # ACTUALITÉS : aucune action sur le contenu d'autrui
    post.hidden = not post.hidden
    post.moderated_by_id = g.user.id
    post.moderated_reason = _txt(request.form.get("reason"), 200)
    db.session.commit()
    log_audit("actualite.masquee" if post.hidden else "actualite.rendue",
              target=f"post#{post.id}", details=f"par={g.user.username}")
    if post.author_id != g.user.id and post.hidden:
        notify(post.author_id, "moderation", "Votre publication a été masquée",
               post.moderated_reason or "Décision de modération.",
               url_for("actualites.index"), actor=g.user)
    return redirect(url_for("actualites.admin", etat=request.form.get("etat") or "tous"))


@bp.route("/admin/<int:post_id>/epingler", methods=["POST"])
@login_required
def admin_epingler(post_id: int):
    _admin_required()
    post = db.session.get(Post, post_id) or abort(404)
    if post.author_id != g.user.id:
        abort(403)          # ACTUALITÉS : aucune action sur le contenu d'autrui
    post.pinned = not post.pinned
    post.pinned_at = utcnow() if post.pinned else None
    db.session.commit()
    log_audit("actualite.epinglee" if post.pinned else "actualite.desepinglee",
              target=f"post#{post.id}", details=f"par={g.user.username}")
    if post.pinned and post.author_id != g.user.id:
        notify(post.author_id, "system", "Votre publication a été épinglée",
               "Elle apparaît en tête du fil d'actualité.",
               url_for("actualites.index") + f"#post-{post.id}", actor=g.user)
    return redirect(url_for("actualites.admin", etat=request.form.get("etat") or "tous"))


@bp.route("/admin/<int:post_id>/supprimer", methods=["POST"])
@login_required
def admin_supprimer(post_id: int):
    _admin_required()
    post = db.session.get(Post, post_id) or abort(404)
    if post.author_id != g.user.id:
        abort(403)          # ACTUALITÉS : aucune action sur le contenu d'autrui
    post.deleted = True
    post.moderated_by_id = g.user.id
    post.moderated_reason = _txt(request.form.get("reason"), 200)
    db.session.commit()
    log_audit("actualite.supprimee_moderation", target=f"post#{post.id}",
              details=f"par={g.user.username}")
    if post.author_id != g.user.id:
        notify(post.author_id, "moderation", "Votre publication a été supprimée",
               post.moderated_reason or "Décision de modération.",
               url_for("actualites.index"), actor=g.user)
    return redirect(url_for("actualites.admin", etat=request.form.get("etat") or "tous"))


@bp.route("/admin/signalement/<int:report_id>/traiter", methods=["POST"])
@login_required
def admin_traiter(report_id: int):
    _admin_required()
    signalement = db.session.get(PostReport, report_id) or abort(404)
    signalement.status = "traite"
    signalement.treated_at = utcnow()
    signalement.treated_by_id = g.user.id
    db.session.commit()
    log_audit("signalement.traite", target=f"report#{report_id}")
    return redirect(url_for("actualites.admin", etat="signalees"))


@bp.route("/admin/bloquer/<int:user_id>", methods=["POST"])
@login_required
def admin_bloquer(user_id: int):
    """Suspend temporairement le droit de publier (1 h à 30 jours)."""
    _admin_required()
    cible = db.session.get(User, user_id) or abort(404)
    if cible.is_super_admin:
        abort(403)
    heures = max(1, min(24 * 30, int(request.form.get("hours") or 24)))
    motif = _txt(request.form.get("reason"), 200)
    db.session.add(PostBlock(user_id=cible.id, reason=motif, by_id=g.user.id,
                             until=utcnow() + timedelta(hours=heures)))
    db.session.commit()
    log_audit("publication.suspendue", target=f"user#{cible.id}",
              details=f"{heures} h — {motif}")
    notify(cible.id, "moderation", "Votre droit de publier est suspendu",
           f"Pendant {heures} h. Motif : {motif or 'non précisé'}.", "",
           actor=g.user)
    return redirect(url_for("actualites.admin"))


@bp.route("/admin/debloquer/<int:block_id>", methods=["POST"])
@login_required
def admin_debloquer(block_id: int):
    _admin_required()
    blocage = db.session.get(PostBlock, block_id) or abort(404)
    blocage.lifted_at = utcnow()
    db.session.commit()
    log_audit("publication.retablie", target=f"block#{block_id}")
    return redirect(url_for("actualites.admin"))


@bp.route("/admin/annonce", methods=["POST"])
@login_required
def admin_annonce():
    """Publie une annonce officielle, épinglée, signée par l'utilisation."""
    _admin_required()
    corps = _txt(request.form.get("body"), MAX_BODY)
    titre = _txt(request.form.get("title"), 120)
    if not corps:
        flash("Le texte de l'annonce est vide.", "error")
        return redirect(url_for("actualites.admin"))
    post = Post(author_id=g.user.id, kind="annonce", pinned=True, pinned_at=utcnow(),
                body=f"{titre}\n\n{corps}" if titre else corps)
    db.session.add(post)
    db.session.flush()
    lien = _lien_sur(request.form.get("link") or "")
    if lien:
        db.session.add(PostMedia(post_id=post.id, kind="link", url=lien, name=lien[:255]))
    destinataires = [u.id for u in User.query.filter_by(status=STATUS_ACTIVE)
                     .filter(User.id != g.user.id).all()]
    notify_many(destinataires, "annonce", f"Annonce officielle : {titre or corps[:60]}",
                corps[:200], url_for("actualites.index") + f"#post-{post.id}",
                actor=g.user, dedupe_key=f"actualite:{post.id}")
    db.session.commit()
    log_audit("actualite.annonce_officielle", target=f"post#{post.id}")
    return redirect(url_for("actualites.admin"))


# --------------------------------------------------------------------------- #
# 10. Aides à l'interface : destinataires, salons, modération rapide
# --------------------------------------------------------------------------- #
@bp.route("/api/destinataires")
@login_required
def api_destinataires():
    """Personnes à qui l'on a le droit d'envoyer une publication.

    On réutilise la règle de la messagerie (`peut_ecrire`) : un élève n'écrit
    qu'aux membres de sa classe et au personnel, exactement comme dans les
    messages privés. Aucune liste n'est inventée côté navigateur.
    """
    from ..messaging import personnes_visibles
    personnes = personnes_visibles(g.user, limite=60)
    return jsonify({"ok": True, "personnes": [
        {"id": p.id, "nom": p.display_name, "role": p.role_label}
        for p in personnes if p.id != g.user.id
    ]})


@bp.route("/api/salons")
@login_required
def api_salons():
    """Salons où l'on peut partager : le salon général et sa classe."""
    from ..messaging import cle_classe, etiquette_classe
    salons = [{"id": "general", "label": "Salon général"}]
    try:
        cle, _niveau = cle_classe(g.user)
        if cle:
            salons.append({"id": cle, "label": etiquette_classe(g.user) or "Ma classe"})
    except Exception:            # un compte sans classe n'a que le salon général
        pass
    return jsonify({"ok": True, "salons": salons})


@bp.route("/<int:post_id>/action", methods=["POST"])
@login_required
def action_rapide(post_id: int):
    """Épingler / masquer sa propre publication depuis le fil."""
    post = db.session.get(Post, post_id) or abort(404)
    if post.author_id != g.user.id:
        return jsonify({"ok": False,
                        "error": "Vous ne pouvez agir que sur vos publications."}), 403
    action = (request.get_json(silent=True) or {}).get("action") or request.form.get("action")
    if action == "pin":
        post.pinned = not post.pinned
        post.pinned_at = utcnow() if post.pinned else None
        log_audit("actualite.epinglee" if post.pinned else "actualite.desepinglee",
                  target=f"post#{post.id}", details=f"par={g.user.username}")
        db.session.commit()
        return jsonify({"ok": True, "pinned": post.pinned})
    if action == "hide":
        post.hidden = not post.hidden
        post.moderated_by_id = g.user.id
        log_audit("actualite.masquee" if post.hidden else "actualite.rendue",
                  target=f"post#{post.id}", details=f"par={g.user.username}")
        db.session.commit()
        if post.hidden and post.author_id != g.user.id:
            notify(post.author_id, "moderation", "Votre publication a été masquée",
                   "Décision de l'équipe de modération.", url_for("actualites.index"),
                   actor=g.user)
        return jsonify({"ok": True, "hidden": post.hidden})
    return jsonify({"ok": False, "error": "Action inconnue."}), 400
