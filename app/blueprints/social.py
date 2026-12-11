# -*- coding: utf-8 -*-
"""Messagerie interne et battles de connaissances."""
from __future__ import annotations

import random
import secrets
import string
from datetime import timedelta

from flask import (
    Blueprint, abort, current_app, flash, g, jsonify, redirect, render_template, request,
    send_from_directory, url_for,
)
from sqlalchemy import func, or_
from sqlalchemy.orm import selectinload

from ..extensions import db
from ..messaging import (
    DEFAULT_ONLINE_SECONDS, en_ligne, etiquette_classe, personnes_visibles, peut_ecrire,
    trier_en_ligne_d_abord,
)
from ..models import (
    BattleMember, BattleRoom, ConversationPref, Exercise, Message, MessageReaction,
    MessageRead, MessageTyping, Module,
    Option, Post, PostComment, PostReaction, Question, REACTION_KINDS, REACTION_LABELS,
    Subject, User, utcnow, ROLE_LABELS, ROLE_USER, STATUS_ACTIVE,
)
from .. import battle_allemagne
from ..deutsch_acces import acces_de, est_etudiant_deutsch, niveau_visible
from ..attachments import public_payload as attachment_payload, store as store_attachment, purge_expired
from ..attachments import store_gif as store_gif_payload
from ..models import GIFS, GIFTS, STICKERS, STICKER_LABELS
from ..security.core import limite_debit, login_required, log_audit
from ..utils import is_real_image, save_upload

bp = Blueprint("social", __name__)

QUESTION_SECONDS = 20
BATTLE_QUESTIONS = 5

# ---------------------------------------------------------------------------
# Build 1.039.0 — les deux arènes du Battle
# ---------------------------------------------------------------------------
#: Le Battle se divise en deux : les étudiants (matières du programme) et
#: l'Allemagne (questions du parcours « Aller en Allemagne »). Les salles
#: existantes portent « etudiants » : aucune ne change de camp.
UNIVERS_ETUDIANTS = "etudiants"
UNIVERS_ALLEMAGNE = "allemagne"
UNIVERS_LABELS = {
    UNIVERS_ETUDIANTS: "Battle Étudiants",
    UNIVERS_ALLEMAGNE: "Battle Allemagne",
}


def _battle_univers(valeur) -> str:
    """Normalise l'arène demandée (valeur inconnue = arène historique)."""
    return valeur if valeur in UNIVERS_LABELS else UNIVERS_ETUDIANTS


def _filtre_univers(query, univers: str):
    """Restreint une requête de salles à une arène.

    Les salles créées avant 1.039.0 n'ont pas de valeur : elles appartiennent
    à l'arène historique, `coalesce` évite donc de les perdre.
    """
    colonne = func.coalesce(BattleRoom.universe, UNIVERS_ETUDIANTS)
    return query.filter(colonne == univers)


def _battle_question(room: BattleRoom, index: int):
    """Question `index` d'une salle, sous une forme commune aux deux arènes.

    Renvoie ``{text, options[{id, text}], correct_id, explanation}`` ou None.
    Pour l'arène Allemagne, les identifiants d'options sont leurs positions
    (1, 2, 3…) : aucun identifiant de base n'est exposé.
    """
    tokens = room.tokens()
    if index < 0 or index >= len(tokens):
        return None
    if _battle_univers(room.universe) == UNIVERS_ALLEMAGNE:
        item = battle_allemagne.par_token(tokens[index])
        if not item:
            return None
        ids = battle_allemagne.option_ids(item)
        return {
            "key": item["token"],
            "text": item["text"],
            "options": [{"id": ids[i], "text": texte} for i, texte in enumerate(item["options"])],
            "correct_id": battle_allemagne.identifiant_correct(item),
            "explanation": item["explanation"],
            "lecon": item.get("lecon", ""),
            "niveau": item.get("niveau", ""),
        }
    if not tokens[index].isdigit():
        return None
    question = db.session.get(Question, int(tokens[index]))
    if question is None:
        return None
    correct = question.correct_option
    return {
        "key": str(question.id),
        "text": question.text,
        "options": [{"id": option.id, "text": option.text} for option in question.options],
        "correct_id": correct.id if correct else None,
        "explanation": question.explanation or "",
        "lecon": "",
        "niveau": "",
    }


# ---------------------------------------------------------------------------
# Messagerie
# ---------------------------------------------------------------------------
def _apercu_envoi(gift: str = "", fichier: dict | None = None) -> str:
    """Texte court pour la notification quand le message n'a pas de phrase."""
    if gift:
        return f"Cadeau : {GIFTS[gift][1]}"
    if fichier:
        if fichier.get("attachment_kind") == "gif":
            return "GIF animé"
        if fichier.get("attachment_kind") == "image":
            return "Image"
        return f"Fichier : {fichier.get('attachment_name', '')}"[:140]
    return "Nouveau message"


def _dm_room(a: int, b: int) -> str:
    low, high = sorted((a, b))
    return f"dm:{low}:{high}"


def _slug(text: str) -> str:
    """« Terminale A » → « terminale-a » (identifiant stable pour un salon)."""
    import unicodedata
    norm = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode()
    return "".join(c if c.isalnum() else "-" for c in norm.lower()).strip("-")[:40] or "x"


def _class_room(level: str | None = None, group: int | None = None) -> str:
    """Salon de classe : `classe:tous`, `classe:niveau:x`, `classe:groupe:n`…"""
    level = (level or "").strip()
    if level and group:
        room = f"classe:niveau:{_slug(level)}:groupe:{int(group)}"
    elif level:
        room = f"classe:niveau:{_slug(level)}"
    elif group:
        room = f"classe:groupe:{int(group)}"
    else:
        room = "classe:tous"
    return room[:60]


def _class_room_targets(room: str) -> dict:
    """Décompose un salon de classe en {level_slug, group}."""
    parts = room.split(":")
    target = {"level": None, "group": None}
    for i, part in enumerate(parts):
        if part == "niveau" and i + 1 < len(parts):
            target["level"] = parts[i + 1]
        if part == "groupe" and i + 1 < len(parts) and parts[i + 1].isdigit():
            target["group"] = int(parts[i + 1])
    return target


def _class_recipients(room: str) -> list[User]:
    """Élèves actifs visés par un salon de classe."""
    target = _class_room_targets(room)
    query = User.query.filter(User.status == STATUS_ACTIVE, User.role == "user")
    rows = query.all()
    out = []
    for user in rows:
        if target["level"] and _slug(user.study_level or "") != target["level"]:
            continue
        if target["group"] and int(user.class_group or 0) != target["group"]:
            continue
        out.append(user)
    return out


def _audience_ids(message) -> set[int]:
    """Identifiants visés par un message de classe (vide = toute la classe)."""
    brut = (getattr(message, "audience", "") or "").strip()
    if not brut:
        return set()
    out = set()
    for morceau in brut.split(","):
        morceau = morceau.strip()
        if morceau.isdigit():
            out.add(int(morceau))
    return out


def _message_visible(message, user: User) -> bool:
    """Un message de classe ciblé n'est visible que par les élèves visés.

    Les messages sans ciblage (toute la classe) restent visibles par tous,
    comme avant : aucune conversation existante ne change de camp.
    """
    if not _is_class_room(message.room) or user.is_admin:
        return True
    cibles = _audience_ids(message)
    return not cibles or user.id in cibles


def _muted(user_ids, room: str) -> set[int]:
    """Identifiants ayant mis cette conversation en sourdine (build 1.037.0).

    La sourdine est une préférence personnelle : elle ne change rien aux
    messages ni aux droits, seulement à l'envoi des notifications.
    """
    ids = [int(i) for i in user_ids if i]
    if not ids:
        return set()
    lignes = ConversationPref.query.filter(
        ConversationPref.room == room,
        ConversationPref.muted.is_(True),
        ConversationPref.user_id.in_(ids)).all()
    return {ligne.user_id for ligne in lignes}


def _condition_visibilite(user: User):
    """Condition SQL portable (SQLite **et** PostgreSQL) : messages de classe
    visibles par cette personne. ``None`` = aucune restriction (professeur).

    Un message sans ciblage (« toute la classe ») est visible par tous ; un
    message ciblé n'apparaît que pour les identifiants qu'il contient. Les
    quatre motifs couvrent : « 7 », « 7,9 », « 4,7 », « 4,7,9 ».
    """
    if user.is_admin:
        return None
    identifiant = str(user.id)
    return db.or_(
        Message.audience == "",
        Message.audience.is_(None),
        Message.audience == identifiant,
        Message.audience.like(f"{identifiant},%"),
        Message.audience.like(f"%,{identifiant}"),
        Message.audience.like(f"%,{identifiant},%"),
    )


def _class_recipients_cibles(room: str, ids) -> list[User]:
    """Sous-ensemble VALIDÉ des destinataires réels d'une classe.

    Sécurité : chaque identifiant reçu du navigateur est confronté à la liste
    calculée côté serveur. Un élève d'une autre classe, un compte désactivé
    ou un identifiant inventé est ignoré sans erreur — jamais ajouté.
    """
    autorises = {u.id: u for u in _class_recipients(room)}
    out, vus = [], set()
    for valeur in ids or []:
        try:
            identifiant = int(valeur)
        except (TypeError, ValueError):
            continue
        if identifiant in vus or identifiant not in autorises:
            continue
        vus.add(identifiant)
        out.append(autorises[identifiant])
    return out


def _class_room_label(room: str) -> str:
    """Libellé lisible : « Toute la classe », « Terminale · Groupe 3 »…"""
    target = _class_room_targets(room)
    if not target["level"] and not target["group"]:
        return "Toute la classe"
    level = ""
    if target["level"]:
        # on récupère l'orthographe réelle du niveau
        sample = next((u.study_level for u in User.query.filter(User.role == "user").limit(500)
                       if _slug(u.study_level or "") == target["level"]), target["level"])
        level = (sample or target["level"]).strip().title()
    group = f"Groupe {target['group']}" if target["group"] else ""
    return " · ".join(part for part in (level, group) if part) or "Toute la classe"


def _is_class_room(room: str) -> bool:
    return room.startswith("classe:")


def _student_in_class(user: User, room: str) -> bool:
    target = _class_room_targets(room)
    if target["level"] and _slug(user.study_level or "") != target["level"]:
        return False
    if target["group"] and int(user.class_group or 0) != target["group"]:
        return False
    return True


def _can_access_room(user: User, room: str) -> bool:
    if room == "general":
        return True
    if _is_class_room(room):
        return True if user.is_admin else _student_in_class(user, room)
    if not room.startswith("dm:"):
        return False
    parts = room.split(":")
    if len(parts) != 3 or not all(p.isdigit() for p in parts[1:]):
        return False
    a, b = int(parts[1]), int(parts[2])
    if user.id not in (a, b):
        return False
    # V3.3 build 01 : seuls les élèves de la même classe s'écrivent ; le
    # personnel garde la main pour répondre à n'importe qui.
    autre = db.session.get(User, b if user.id == a else a)
    if autre is None:
        return False
    return peut_ecrire(user, autre)


def _conversations_for(user: User):
    """Liste des conversations privées de l'utilisateur avec aperçu."""
    rows = (
        Message.query.filter(
            Message.room.like("dm:%"),
            or_(Message.sender_id == user.id, Message.recipient_id == user.id),
            Message.deleted.is_(False),
        )
        .order_by(Message.created_at.desc())
        .limit(300)
        .all()
    )
    seen, out = set(), []
    for msg in rows:
        if msg.room in seen:
            continue
        seen.add(msg.room)
        other_id = msg.recipient_id if msg.sender_id == user.id else msg.sender_id
        other = db.session.get(User, other_id) if other_id else None
        if other and other.status == STATUS_ACTIVE and peut_ecrire(user, other):
            # Build 1.034.0 — le badge de non-lus d'une conversation privée
            # n'était jamais calculé (le gabarit lisait `item.non_lus`, que
            # personne ne remplissait) : le compteur restait donc invisible.
            non_lus = (Message.query.filter(Message.room == msg.room,
                                            Message.deleted.is_(False),
                                            Message.sender_id != user.id,
                                            ~Message.reads.any(MessageRead.user_id == user.id))
                       .count())
            out.append({"user": other, "last": msg, "non_lus": non_lus})
    return out


TYING_FENETRE = 6      # secondes : au-delà, la personne n'écrit plus
TYING_ECRITURE = 4      # secondes : au plus une écriture par personne et par salon


def _typing_names(room: str, user_id: int, fenetre: int = TYING_FENETRE) -> list[str]:
    """Personnes en train d'écrire dans ce salon (hors vous), il y a peu."""
    limite = utcnow() - timedelta(seconds=fenetre)
    rows = (db.session.query(MessageTyping)
            .filter(MessageTyping.room == room,
                    MessageTyping.user_id != user_id,
                    MessageTyping.updated_at >= limite)
            .order_by(MessageTyping.updated_at.desc())
            .limit(3)
            .all())
    noms = []
    for row in rows:
        auteur = row.user
        if auteur is not None and auteur.status == STATUS_ACTIVE:
            noms.append(auteur.full_name or auteur.username)
    return noms


def _purger_frappe() -> None:
    """Efface les états de frappe périmés (discret, jamais bloquant)."""
    try:
        limite = utcnow() - timedelta(minutes=5)
        MessageTyping.query.filter(MessageTyping.updated_at < limite).delete(
            synchronize_session=False)
        db.session.commit()
    except Exception:          # pragma: no cover — le nettoyage ne doit rien casser
        db.session.rollback()


def _non_lus_total(user: User, conversations=None, class_rooms=None) -> int:
    """Nombre total de messages non lus (privés + salons de classe).

    Sert à la pastille de l'onglet Messages de la barre de navigation.
    """
    total = 0
    for item in (conversations if conversations is not None else _conversations_for(user)):
        total += int(item.get("non_lus") or 0)
    for salle in (class_rooms if class_rooms is not None else _class_rooms_for(user)):
        total += int(salle.get("non_lus") or 0)
    return total


def _class_rooms_for(user: User) -> list[dict]:
    """Salons de classe proposés : au professeur tout, à l'élève les siens."""
    if user.is_admin:
        cibles = [{"room": "classe:tous", "label": "Toute la classe"}]
        niveaux = sorted({u.study_level for u in User.query.filter(User.role == "user",
                                                                  User.status == STATUS_ACTIVE)
                          if (u.study_level or "").strip()})
        groupes = sorted({int(u.class_group) for u in User.query.filter(
            User.role == "user", User.status == STATUS_ACTIVE, User.class_group.isnot(None))})
        for niveau in niveaux:
            cibles.append({"room": _class_room(level=niveau),
                           "label": _class_room_label(_class_room(level=niveau))})
        for groupe in groupes:
            cibles.append({"room": _class_room(group=groupe),
                           "label": _class_room_label(_class_room(group=groupe))})
    else:
        cibles = [{"room": "classe:tous", "label": "Toute la classe"}]
        if (user.study_level or "").strip():
            cibles.append({"room": _class_room(level=user.study_level),
                           "label": _class_room_label(_class_room(level=user.study_level))})
        if user.class_group:
            cibles.append({"room": _class_room(group=int(user.class_group)),
                           "label": _class_room_label(_class_room(group=int(user.class_group)))})
        if (user.study_level or "").strip() and user.class_group:
            cibles.append({"room": _class_room(level=user.study_level, group=int(user.class_group)),
                           "label": _class_room_label(_class_room(level=user.study_level,
                                                                  group=int(user.class_group)))})

    # Les salons retenus, sans doublon.
    retenus = []
    vus = set()
    for cible in cibles:
        if cible["room"] in vus:
            continue
        vus.add(cible["room"])
        retenus.append(cible)

    # Une SEULE requête pour tous les derniers messages, une seule pour les
    # non-lus. Avant : deux requêtes par salon, soit une vingtaine d'allers-
    # retours identiques pour afficher la page.
    from sqlalchemy import func as _func
    salles = [c["room"] for c in retenus]
    derniers_ids = {}
    for salle, plus_grand in (
        db.session.query(Message.room, _func.max(Message.id))
        .filter(Message.room.in_(salles), Message.deleted.is_(False))
        .group_by(Message.room)
    ):
        derniers_ids[salle] = plus_grand
    derniers = {}
    if derniers_ids:
        for message in Message.query.filter(Message.id.in_(list(derniers_ids.values()))):
            derniers[message.room] = message
    non_lus_par_salle = {}
    if derniers_ids:
        for salle, nombre in (
            db.session.query(Message.room, _func.count(Message.id))
            .filter(Message.room.in_(list(derniers_ids)),
                    Message.deleted.is_(False),
                    Message.sender_id != user.id,
                    ~Message.reads.any(MessageRead.user_id == user.id))
            .group_by(Message.room)
        ):
            non_lus_par_salle[salle] = nombre

    out, seen = [], set()
    for cible in retenus:
        seen.add(cible["room"])
        condition = _condition_visibilite(user) if _is_class_room(cible["room"]) else None
        dernier = derniers.get(cible["room"])
        if condition is not None and dernier is not None:
            # Le filtre de visibilité peut masquer le dernier message trouvé :
            # dans ce cas seulement, on refait la lecture précise du salon.
            requete = Message.query.filter_by(room=cible["room"], deleted=False).filter(condition)
            dernier = requete.order_by(Message.id.desc()).first()
        if not user.is_admin and dernier is None:
            continue            # l'élève ne voit que les classes où l'on a écrit
        non_lus = 0
        if user.is_admin:
            nombre = len(_class_recipients(cible["room"]))
            non_lus = 0
        else:
            nombre = 1
            if dernier is not None:
                if condition is None:
                    non_lus = non_lus_par_salle.get(cible["room"], 0)
                else:
                    filtre = Message.query.filter(Message.room == cible["room"],
                                                  Message.deleted.is_(False),
                                                  Message.sender_id != user.id,
                                                  ~Message.reads.any(MessageRead.user_id == user.id))
                    non_lus = filtre.filter(condition).count()
        out.append({**cible, "last": dernier, "destinataires": nombre, "non_lus": non_lus})
    return out


@bp.route("/messages")
@login_required
def messages():
    room = request.args.get("room") or "general"
    if not _can_access_room(g.user, room):
        room = "general"

    conversations = _conversations_for(g.user)
    class_rooms = _class_rooms_for(g.user)
    # V3.3 build 01 : on ne liste que les personnes que l'on a le droit de joindre
    # (sa classe + le personnel) — les autres ne sont ni joignables ni visibles.
    fenetre = current_app.config.get("PRESENCE_ONLINE_SECONDS", DEFAULT_ONLINE_SECONDS)
    joignables = personnes_visibles(g.user)
    eleves = [p for p in joignables if p.role == ROLE_USER]
    equipe = trier_en_ligne_d_abord([p for p in joignables if p.role != ROLE_USER], fenetre)
    # Build 1.034.0 — une personne qui a DÉJÀ une conversation privée figure
    # dans « Messages privés » : on ne la répète pas dans « Ma classe ».
    # Sans cela, Bob apparaissait deux fois dans la même liste.
    deja_en_discussion = {c["user"].id for c in conversations if c.get("user")}
    eleves = [p for p in eleves if p.id not in deja_en_discussion]
    eleves_tries = trier_en_ligne_d_abord(eleves, fenetre)
    en_ligne_eleves = [p for p in eleves_tries if en_ligne(p, fenetre)]
    hors_ligne_eleves = [p for p in eleves_tries if not en_ligne(p, fenetre)]
    contacts = eleves_tries + equipe
    classe_label = etiquette_classe(g.user)
    title = "Salon général"
    class_label, class_count, is_class, class_sender = "", 0, False, None
    if room.startswith("dm:"):
        _, a, b = room.split(":")
        other_id = int(b) if int(a) == g.user.id else int(a)
        other = db.session.get(User, other_id)
        title = other.full_name or other.username if other else "Conversation"
    elif _is_class_room(room):
        is_class = True
        class_label = _class_room_label(room)
        # Build 1.037.0 — sur téléphone, « Message de classe — Toute la classe »
        # était coupé. Le titre devient le nom de la classe ; la nature du
        # salon et le nombre de destinataires passent dans le sous-titre.
        title = class_label
        class_count = len(_class_recipients(room))
        dernier = (Message.query.filter_by(room=room, deleted=False)
                   .order_by(Message.id.desc()).first())
        class_sender = dernier.sender_id if dernier else None

    # Build 1.015.0 — bandeau « En ligne · N » de la maquette : un vrai
    # décompte des membres actifs (même fenêtre de présence que les pastilles).
    depuis = utcnow() - timedelta(seconds=int(fenetre))
    en_ligne_total = (User.query.filter(User.status == STATUS_ACTIVE,
                                        User.last_seen_at.isnot(None),
                                        User.last_seen_at >= depuis).count())
    membres_total = User.query.filter(User.status == STATUS_ACTIVE).count()

    # Build 1.034.0 — sur téléphone, une seule vue à la fois : la liste des
    # conversations tant qu'aucune n'est ouverte, puis la conversation seule
    # avec un bouton retour. L'absence de `?room=` signifie « liste » : c'est
    # décidé côté serveur, donc cela fonctionne même sans JavaScript.
    vue_liste = "room" not in request.args
    non_lus_total = _non_lus_total(g.user, conversations, class_rooms)

    # Build 1.037.0 — préférences personnelles (épingler / taire / archiver) et
    # destinataires réels de la conversation ouverte (panneau « Détails »).
    prefs = ConversationPref.de(g.user.id)
    destinataires = []
    if is_class and g.user.is_admin:
        fenetre_prefs = current_app.config.get("PRESENCE_ONLINE_SECONDS", DEFAULT_ONLINE_SECONDS)
        destinataires = sorted(_class_recipients(room),
                               key=lambda u: ((u.full_name or u.username or "").lower(), u.id))
        # On transmet les vrais objets : le gabarit a besoin de l'avatar
        # (initiales, photo) — un dictionnaire ne sait pas les dessiner.
        destinataires = [(u, en_ligne(u, fenetre_prefs)) for u in destinataires]
    pref_courante = prefs.get(room)

    return render_template(
        "user/messages.html",
        vue_liste=vue_liste,
        non_lus_total=non_lus_total,
        room=room,
        title=title,
        en_ligne_total=en_ligne_total,
        membres_total=membres_total,
        conversations=conversations,
        contacts=contacts,
        class_rooms=class_rooms,
        is_class=is_class,
        class_label=class_label,
        class_count=class_count,
        class_sender=class_sender,
        # V3.3 build 01 — « Élèves en ligne » et règle de classe
        eleves_en_ligne=en_ligne_eleves,
        eleves_hors_ligne=hors_ligne_eleves,
        equipe=equipe,
        ma_classe=classe_label,
        fenetre_presence=fenetre,
        reaction_kinds={k: {"emoji": v, "label": REACTION_LABELS[k]}
                        for k, v in REACTION_KINDS.items()},
        # V3.3 build 03 — autocollants (salon), cadeaux et GIF (privé)
        stickers={k: {"emoji": v, "label": STICKER_LABELS[k]} for k, v in STICKERS.items()},
        gifts={k: {"emoji": v[0], "label": v[1]} for k, v in GIFTS.items()},
        gifs=GIFS,
        attachment_max_mo=current_app.config.get("MESSAGE_ATTACHMENT_MAX_MB", 10),
        prefs=prefs,
        pref_courante=pref_courante,
        destinataires=destinataires,
    )


def _room_total(room: str) -> int:
    """Nombre de personnes censées lire le salon (0 = non affiché)."""
    if room.startswith("dm:"):
        return 1
    if _is_class_room(room):
        return len(_class_recipients(room))
    if room == "general":
        return max(0, User.query.filter_by(status=STATUS_ACTIVE).count() - 1)
    return 0


def _mark_reads(room: str, rows, user: User) -> int:
    """Enregistre les accusés de lecture des messages affichés."""
    ids = [m.id for m in rows if m.sender_id != user.id]
    if not ids:
        return 0
    deja = {r.message_id for r in MessageRead.query.filter(
        MessageRead.user_id == user.id, MessageRead.message_id.in_(ids)).all()}
    nouveaux = [MessageRead(message_id=i, user_id=user.id) for i in ids if i not in deja]
    if nouveaux:
        db.session.add_all(nouveaux)
        db.session.commit()
    return len(nouveaux)


def _mark_delivered(room: str, rows, user: User) -> int:
    """Accusé de remise : le fil est arrivé jusqu'au destinataire (« Reçu »).

    Réservé aux conversations privées : une classe compte trop de destinataires
    pour un état de remise individuel, l'accusé de lecture suffit.
    """
    if not room.startswith("dm:"):
        return 0
    a_marquer = [m for m in rows if m.sender_id != user.id and not m.delivered_at]
    if not a_marquer:
        return 0
    maintenant = utcnow()
    for m in a_marquer:
        m.delivered_at = maintenant
    db.session.commit()
    return len(a_marquer)


def mark_dm_delivered(user: User) -> int:
    """Marque « reçu » les messages privés qui atteignent le navigateur du destinataire.

    Appelé quand le client du destinataire interroge ses notifications : le
    message est bien arrivé, même s'il n'a pas encore ouvert la conversation.
    """
    if user is None:
        return 0
    rows = (
        Message.query.filter(
            Message.recipient_id == user.id,
            Message.delivered_at.is_(None),
            Message.deleted.is_(False),
        ).limit(50).all()
    )
    if not rows:
        return 0
    maintenant = utcnow()
    for m in rows:
        m.delivered_at = maintenant
    db.session.commit()
    return len(rows)


def _reactions_map(messages, user_id: int) -> dict:
    """Réactions de plusieurs messages en **une** requête (pas de N+1)."""
    ids = [m.id for m in messages if m.id]
    if not ids:
        return {}
    rows = MessageReaction.query.filter(MessageReaction.message_id.in_(ids)).all()
    par_message: dict[int, list] = {}
    for reaction in rows:
        par_message.setdefault(reaction.message_id, []).append(reaction)
    out: dict[str, list] = {}
    for message in messages:
        comptes: dict[str, int] = {}
        miennes: set[str] = set()
        for reaction in par_message.get(message.id, []):
            comptes[reaction.kind] = comptes.get(reaction.kind, 0) + 1
            if reaction.user_id == user_id:
                miennes.add(reaction.kind)
        out[str(message.id)] = [
            {"kind": kind, "emoji": REACTION_KINDS[kind], "label": REACTION_LABELS[kind],
             "count": comptes[kind], "mine": kind in miennes}
            for kind in REACTION_KINDS if comptes.get(kind)
        ]
    return out


def _message_payload(message: Message, user: User, receipts: dict | None = None,
                     reactions: list | None = None) -> dict:
    """Forme JSON d'un message, avec transfert et état de remise."""
    receipts = receipts or {}
    auteur = message.sender
    origine = message.forwarded_from
    return {
        "id": message.id,
        "body": message.body,
        "at": message.created_at.isoformat(timespec="minutes") if message.created_at else "",
        "mine": message.sender_id == user.id,
        "reads": receipts.get(str(message.id), 0),
        "delivered": bool(message.delivered_at),
        "forwarded": {
            "author": (origine.sender.full_name or origine.sender.username)
            if (origine and origine.sender) else "un membre",
            "at": origine.created_at.strftime("%d/%m/%Y %H:%M") if (origine and origine.created_at) else "",
        } if message.forwarded_from_id else None,
        # Build 1.033.0 — réponse citée : auteur et début du message d'origine.
        # `excerpt` est calculé côté serveur : le navigateur n'a pas à fouiller
        # le fil (le message d'origine peut être plus haut que la fenêtre chargée).
        "reply": _reply_payload(message),
        "sender": {
            "id": message.sender_id,
            "name": (auteur.full_name or auteur.username) if auteur else "Inconnu",
            "initials": auteur.initials if auteur else "??",
            "role": auteur.role if auteur else "user",
            # Build 1.015.0 — la messagerie affiche le rôle et la vraie photo
            # (mini photo) de l'auteur, comme dans la maquette fournie.
            "role_label": ROLE_LABELS.get(auteur.role, auteur.role) if auteur else "",
            "avatar": (url_for("user.avatar", filename=auteur.avatar_filename)
                       if auteur and auteur.has_avatar else ""),
            "online": bool(auteur.is_online(current_app.config.get(
                "PRESENCE_ONLINE_SECONDS", DEFAULT_ONLINE_SECONDS))) if auteur else False,
        },
        # V3.3 build 01 : réactions emoji au message
        "reactions": reactions if reactions is not None else message.reaction_summary(user.id),
        # V3.3 build 03 : pièce jointe, GIF, cadeau, autocollant
        **attachment_payload(message),
    }


def _reply_payload(message: Message) -> dict | None:
    """Forme JSON de la réponse citée (build 1.033.0)."""
    if not message.reply_to_id:
        return None
    origine = message.reply_to
    if origine is None or origine.deleted:
        return {"id": message.reply_to_id, "author": "", "excerpt": "",
                "missing": True}
    auteur = origine.sender
    texte = (origine.body or "").strip()
    if not texte:
        if origine.sticker:
            texte = "Autocollant"
        elif origine.gift:
            texte = "Cadeau"
        elif origine.attachment_kind:
            texte = "Pièce jointe"
        else:
            texte = "Message"
    return {
        "id": origine.id,
        "author": (auteur.full_name or auteur.username) if auteur else "un membre",
        "excerpt": texte[:140],
        "missing": False,
    }


def _receipts(rows, user: User) -> dict:
    """Nombre de lecteurs pour mes propres messages (accusés de lecture)."""
    mes_ids = [m.id for m in rows if m.sender_id == user.id]
    if not mes_ids:
        return {}
    counts = dict(
        db.session.query(MessageRead.message_id, func.count(MessageRead.id))
        .filter(MessageRead.message_id.in_(mes_ids))
        .group_by(MessageRead.message_id)
        .all()
    )
    return {str(mid): int(nb) for mid, nb in counts.items()}


@bp.route("/api/messages")
@login_required
def api_messages():
    room = request.args.get("room") or "general"
    if not _can_access_room(g.user, room):
        return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403

    purge_expired()          # V3.3 build 03 : les grosses pièces jointes dépassées partent

    # Build 1.034.0 — un curseur négatif ou illisible ne doit pas renvoyer le
    # début du salon : il est ramené à 0 (chargement normal).
    after = max(0, request.args.get("after", type=int) or 0)
    # Build 1.032.0 — `before` : relire les messages PLUS ANCIENS. Jusqu'ici
    # l'API ne savait renvoyer que « ce qui est arrivé depuis » : une
    # conversation de plus de 120 messages était tronquée définitivement,
    # les plus anciens existaient en base sans aucun chemin pour les revoir.
    before = max(0, request.args.get("before", type=int) or 0)
    query = Message.query.filter_by(room=room, deleted=False)
    # Build 1.037.0 — un élève ne voit que les messages de classe qui le
    # concernent : un message adressé à trois élèves ne doit pas apparaître
    # dans l'écran des autres.
    if _is_class_room(room):
        condition = _condition_visibilite(g.user)
        if condition is not None:
            query = query.filter(condition)
    if before:
        rows = (query.filter(Message.id < before)
                .order_by(Message.id.desc()).limit(60).all())[::-1]
        _mark_reads(room, rows, g.user)
        receipts = _receipts(rows, g.user)
        carte = _reactions_map(rows, g.user.id)
        return jsonify({
            "ok": True, "room": room, "receipts": receipts,
            "delivery": {str(m.id): bool(m.delivered_at) for m in rows if m.sender_id == g.user.id},
            "total": _room_total(room), "reactions": carte, "can_react": True,
            "has_more": bool(rows), "oldest": rows[0].id if rows else 0,
            "messages": [_message_payload(m, g.user, receipts, carte.get(str(m.id), []))
                         for m in rows],
        })
    if after:
        # Rafraîchissement : uniquement ce qui est arrivé depuis le dernier vu.
        rows = (query.filter(Message.id > after)
                .order_by(Message.id.asc()).limit(120).all())
    else:
        # Premier chargement : on ouvre la conversation sur les messages les
        # PLUS RÉCENTS, puis on remet la liste dans l'ordre d'affichage.
        # Avant ce correctif, un salon de plus de 120 messages s'ouvrait sur
        # son tout début : les nouveaux messages restaient invisibles.
        rows = list(reversed(query.order_by(Message.id.desc()).limit(120).all()))

    _mark_reads(room, rows, g.user)
    _mark_delivered(room, rows, g.user)
    receipts = _receipts(rows, g.user)
    # Remise de mes propres messages (même sans lecteur encore)
    delivery = {str(m.id): bool(m.delivered_at) for m in rows if m.sender_id == g.user.id}
    total = _room_total(room)

    # Toutes les réactions du fil affiché (une seule requête) : le navigateur met
    # à jour les pastilles même quand aucun nouveau message n'arrive.
    # Build 1.041.8 — `rows` contient DÉJÀ les 120 derniers messages du salon :
    # la requête qui les relisait pour en déduire la même liste était un doublon
    # pur (elle coûtait une requête à chaque rafraîchissement, toutes les 4 s).
    carte = _reactions_map(rows, g.user.id)

    return jsonify({
        "ok": True,
        "room": room,
        "receipts": receipts,
        "delivery": delivery,
        "total": total,
        "reactions": carte,
        "can_react": True,
        # Build 1.034.0 — qui est en train d'écrire (vraie donnée, expirée seule)
        "typing": _typing_names(room, g.user.id),
        "messages": [_message_payload(m, g.user, receipts, carte.get(str(m.id), []))
                     for m in rows],
    })


@bp.route("/api/messages/destinataires")
@login_required
def api_destinataires():
    """Build 1.037.0 — QUI reçoit réellement ce message.

    Le fondateur voyait « 1 destinataire » sans jamais savoir de qui il
    s'agissait. Cette route renvoie la liste réelle, calculée sur les comptes
    actifs (aucune donnée fictive) : c'est elle qui alimente le panneau
    « Détails de la conversation » et la sélection avant envoi.
    """
    room = (request.args.get("room") or "general").strip()
    if not _can_access_room(g.user, room):
        return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403

    fenetre = current_app.config.get("PRESENCE_ONLINE_SECONDS", DEFAULT_ONLINE_SECONDS)
    if _is_class_room(room):
        # Réservé aux professeurs : un élève n'a pas à obtenir l'annuaire
        # complet de sa classe depuis cet écran.
        if not g.user.is_admin:
            return jsonify({"ok": False, "error": "Réservé aux professeurs."}), 403
        liste = sorted(_class_recipients(room),
                       key=lambda u: ((u.full_name or u.username or "").lower(), u.id))
        personnes = [{
            "id": u.id,
            "nom": u.full_name or u.username,
            "role": u.role,
            "role_label": ROLE_LABELS.get(u.role, u.role),
            "classe": etiquette_classe(u),
            "en_ligne": en_ligne(u, fenetre),
        } for u in liste]
        return jsonify({"ok": True, "type": "classe", "room": room,
                        "label": _class_room_label(room),
                        "total": len(personnes),
                        "en_ligne": sum(1 for p in personnes if p["en_ligne"]),
                        "personnes": personnes})

    if room.startswith("dm:"):
        _, a, b = room.split(":")
        autre = int(b) if int(a) == g.user.id else int(a)
        u = db.session.get(User, autre)
        if u is None:
            return jsonify({"ok": False, "error": "Conversation introuvable."}), 404
        return jsonify({"ok": True, "type": "prive", "room": room,
                        "label": u.full_name or u.username, "total": 1,
                        "en_ligne": 1 if en_ligne(u, fenetre) else 0,
                        "personnes": [{
                            "id": u.id, "nom": u.full_name or u.username, "role": u.role,
                            "role_label": ROLE_LABELS.get(u.role, u.role),
                            "classe": etiquette_classe(u),
                            "en_ligne": en_ligne(u, fenetre)}]})

    actifs = User.query.filter(User.status == STATUS_ACTIVE).count()
    return jsonify({"ok": True, "type": "general", "room": room, "label": "Salon général",
                    "total": actifs, "en_ligne": 0, "personnes": []})


@bp.route("/api/messages/prefs", methods=["GET", "POST"])
@login_required
def api_message_prefs():
    """Build 1.037.0 — épingler, mettre en sourdine, archiver.

    Préférences **personnelles** (une ligne par personne et par conversation) :
    elles ne modifient ni le message, ni les droits, ni ce que voient les
    autres. Rien n'est supprimé : décocher remet simplement le drapeau à faux.
    """
    if request.method == "GET":
        prefs = ConversationPref.de(g.user.id)
        return jsonify({"ok": True, "prefs": {
            room: {"pinned": p.pinned, "muted": p.muted, "archived": p.archived}
            for room, p in prefs.items()}})

    payload = request.get_json(silent=True) or request.form
    room = (payload.get("room") or "").strip()
    action = (payload.get("action") or "").strip()
    if action not in ("pin", "mute", "archive"):
        return jsonify({"ok": False, "error": "Action inconnue."}), 400
    if not room or not _can_access_room(g.user, room):
        return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403

    pref = ConversationPref.pour(g.user.id, room)
    if pref is None:
        pref = ConversationPref(user_id=g.user.id, room=room)
        db.session.add(pref)
    champ = {"pin": "pinned", "mute": "muted", "archive": "archived"}[action]
    valeur = payload.get("value", None)
    actuel = bool(getattr(pref, champ))
    setattr(pref, champ, (not actuel) if valeur is None else bool(valeur))
    db.session.commit()
    return jsonify({"ok": True, "room": room, "action": action,
                    "pinned": bool(pref.pinned), "muted": bool(pref.muted),
                    "archived": bool(pref.archived)})


@bp.route("/api/messages/frappe", methods=["POST"])
@login_required
def api_frappe():
    """« En train d'écrire… » — build 1.034.0.

    Écriture volontairement rare : une par personne et par salon toutes les
    quatre secondes, même si le navigateur appelle davantage. Rien n'est
    conservé au-delà de quelques minutes.
    """
    payload = request.get_json(silent=True) or request.form
    room = (payload.get("room") or "general").strip()
    if not _can_access_room(g.user, room):
        return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403

    maintenant = utcnow()
    ligne = MessageTyping.query.filter_by(user_id=g.user.id, room=room).first()
    if ligne is None:
        db.session.add(MessageTyping(user_id=g.user.id, room=room, updated_at=maintenant))
    elif (maintenant - ligne.updated_at).total_seconds() >= TYING_ECRITURE:
        ligne.updated_at = maintenant
    else:
        # Trop tôt pour réécrire : inutile de solliciter la base.
        return jsonify({"ok": True, "throttled": True})
    db.session.commit()
    if random.random() < 0.05:      # nettoyage opportuniste, une fois sur vingt
        _purger_frappe()
    return jsonify({"ok": True})


@bp.route("/api/messages/non-lus")
@login_required
def api_non_lus():
    """Total des messages non lus, pour la pastille de l'onglet Messages."""
    total = _non_lus_total(g.user)
    return jsonify({"ok": True, "total": total})


@bp.route("/api/messages", methods=["POST"])
@login_required
def api_send_message():
    payload = request.get_json(silent=True) or request.form
    body = (payload.get("body") or "").strip()
    room = (payload.get("room") or "general").strip()
    # V3.3 build 03 — autocollant (salon général), cadeau (privé), GIF et pièce jointe (privé)
    sticker = (payload.get("sticker") or "").strip()
    gift = (payload.get("gift") or "").strip()
    gif = (payload.get("gif") or "").strip()
    # Build 1.033.0 — réponse citée : identifiant du message auquel on répond.
    try:
        reply_to = int(payload.get("reply_to") or 0)
    except (TypeError, ValueError):
        reply_to = 0

    if sticker and sticker not in STICKERS:
        return jsonify({"ok": False, "error": "Autocollant inconnu."}), 400
    if gift and gift not in GIFTS:
        return jsonify({"ok": False, "error": "Cadeau inconnu."}), 400
    if gif and gif not in GIFS:
        return jsonify({"ok": False, "error": "GIF inconnu."}), 400

    # Le salon général n'accepte que du texte et des autocollants ; les
    # conversations privées (et les messages de classe des professeurs)
    # acceptent images, fichiers, GIF et cadeaux.
    est_prive = room.startswith("dm:")
    if sticker and est_prive:
        return jsonify({"ok": False,
                        "error": "Les autocollants s'envoient dans le salon général."}), 403
    if (gift or gif) and not est_prive:
        return jsonify({"ok": False,
                        "error": "Images, fichiers, GIF et cadeaux s'envoient en message privé. "
                                 "Le salon général, lui, accepte les autocollants."}), 403

    fichier = request.files.get("attachment")
    attachement = None
    if fichier is not None and getattr(fichier, "filename", ""):
        if not est_prive:
            return jsonify({"ok": False,
                            "error": "Impossible de joindre un fichier dans le salon général : "
                                     "réservez-le aux messages privés. Vous pouvez envoyer un "
                                     "autocollant."}), 403
        attachement, erreur = store_attachment(fichier)
        if attachement is None:
            return jsonify({"ok": False, "error": erreur}), 400
    elif gif:
        attachement = store_gif_payload(gif)
        if attachement is None:
            return jsonify({"ok": False, "error": "GIF indisponible."}), 400

    if not body and not attachement and not sticker and not gift:
        return jsonify({"ok": False, "error": "Message vide."}), 400
    if len(body) > 2000:
        return jsonify({"ok": False, "error": "Message trop long (2000 caractères maximum)."}), 400

    # Anti-spam : 20 messages / minute
    from ..security.core import limiter
    if limiter.hit(f"msg:{g.user.id}", 20, 60):
        return jsonify({"ok": False, "error": "Vous envoyez des messages trop rapidement."}), 429

    recipient_id = None
    classe = None
    audience = ""
    if room.startswith("dm:"):
        parts = room.split(":")
        if len(parts) != 3 or not all(p.isdigit() for p in parts[1:]) \
                or g.user.id not in (int(parts[1]), int(parts[2])):
            return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403
        _, a, b = parts
        recipient_id = int(b) if int(a) == g.user.id else int(a)
        destinataire = db.session.get(User, recipient_id)
        if destinataire is None:
            return jsonify({"ok": False, "error": "Destinataire introuvable."}), 404
        # V3.3 build 01 : les messages privés restent dans la classe
        if not peut_ecrire(g.user, destinataire):
            return jsonify({"ok": False,
                            "error": "Les messages privés sont réservés aux élèves de votre "
                                     "classe. Le salon général, lui, est ouvert à tous."}), 403
    elif _is_class_room(room):
        # Seul le professeur écrit à une classe ; les élèves y répondent en privé.
        if not g.user.is_admin:
            return jsonify({"ok": False, "error": "Seul un professeur peut écrire à une classe."}), 403
        classe = _class_recipients(room)
        if not classe:
            return jsonify({"ok": False, "error": "Aucun élève dans cette classe."}), 400
        # Build 1.037.0 — envoi à certains élèves seulement. La liste reçue
        # est toujours revalidée contre les inscrits réels de la classe.
        cibles_brutes = payload.get("recipients") or payload.get("to") or []
        if isinstance(cibles_brutes, str):
            cibles_brutes = [x for x in cibles_brutes.replace(";", ",").split(",") if x.strip()]
        if cibles_brutes:
            classe = _class_recipients_cibles(room, cibles_brutes)
            if not classe:
                return jsonify({"ok": False,
                                "error": "Aucun destinataire valide dans cette classe."}), 400
            audience = ",".join(str(u.id) for u in classe)
        else:
            audience = ""      # toute la classe
    elif room != "general":
        return jsonify({"ok": False, "error": "Salon inconnu."}), 400

    # La citation doit désigner un message EXISTANT et du MÊME salon : sans
    # ce contrôle, on pourrait citer (donc faire apparaître l'auteur et le
    # début d'un texte) un message d'une conversation privée à laquelle on
    # n'a pas accès.
    reply_id = None
    if reply_to:
        origine = db.session.get(Message, reply_to)
        if origine is None or origine.deleted or origine.room != room:
            return jsonify({"ok": False, "error": "Message cité introuvable dans cette conversation."}), 400
        reply_id = origine.id

    msg = Message(sender_id=g.user.id, room=room, recipient_id=recipient_id, body=body,
                  sticker=sticker, gift=gift, reply_to_id=reply_id,
                  audience=(audience if _is_class_room(room) else ""),
                  **(attachement or {}))
    db.session.add(msg)
    MessageTyping.query.filter_by(user_id=g.user.id, room=room).delete(synchronize_session=False)
    db.session.commit()

    # Notification instantanée : message privé ou message de classe
    if recipient_id and recipient_id not in _muted([recipient_id], room):
        from ..notifications import notify
        notify(
            recipient_id, "message",
            f"Nouveau message de {g.user.full_name or g.user.username}",
            (body[:140] or _apercu_envoi(gift=gift, fichier=attachement)),
            url_for("social.messages") + "?room=" + room,
            actor=g.user,
            # Chaque message a son identifiant : deux « Salut » restent deux
            # notifications distinctes, un même message n'en crée qu'une.
            dedupe_key=f"message:{msg.id}",
        )
    elif classe:
        from ..notifications import notify_many
        sourds = _muted([u.id for u in classe], room)
        destinataires_notifies = [u.id for u in classe if u.id not in sourds]
        if destinataires_notifies:
            notify_many(
                destinataires_notifies, "message",
                f"Message de classe — {_class_room_label(room)}",
                body[:140],
                url_for("social.messages", room=room),
                actor=g.user, icon="megaphone", dedupe_key=f"message:{msg.id}",
            )

    return jsonify({"ok": True, "message": _message_payload(msg, g.user),
                    "destinataires": len(classe) if classe else (1 if recipient_id else 0)}), 201


@bp.route("/api/messages/forward", methods=["POST"])
@login_required
def api_forward_message():
    """Transférer un message vers une autre conversation ou une classe.

    Le texte d'origine est conservé ; l'auteur d'origine reste affiché
    (« Message transféré de … »).
    """
    payload = request.get_json(silent=True) or request.form
    try:
        message_id = int(payload.get("message_id") or 0)
    except (TypeError, ValueError):
        message_id = 0
    target = (payload.get("room") or "").strip()

    origine = db.session.get(Message, message_id)
    if origine is None or origine.deleted:
        return jsonify({"ok": False, "error": "Message introuvable."}), 404
    if not _can_access_room(g.user, origine.room):
        return jsonify({"ok": False, "error": "Vous n'avez pas accès à ce message."}), 403
    if not target:
        return jsonify({"ok": False, "error": "Choisissez une destination."}), 400
    if target == origine.room:
        return jsonify({"ok": False, "error": "Le message est déjà dans cette conversation."}), 400

    from ..security.core import limiter
    if limiter.hit(f"msg:{g.user.id}", 20, 60):
        return jsonify({"ok": False, "error": "Vous envoyez des messages trop rapidement."}), 429

    recipient_id = None
    classe = None
    if target.startswith("dm:"):
        if not _can_access_room(g.user, target):
            return jsonify({"ok": False, "error": "Conversation non autorisée."}), 403
        _, a, b = target.split(":")
        recipient_id = int(b) if int(a) == g.user.id else int(a)
    elif _is_class_room(target):
        if not g.user.is_admin:
            return jsonify({"ok": False, "error": "Seul un professeur peut écrire à une classe."}), 403
        classe = _class_recipients(target)
        if not classe:
            return jsonify({"ok": False, "error": "Aucun élève dans cette classe."}), 400
    elif target != "general":
        return jsonify({"ok": False, "error": "Destination inconnue."}), 400

    msg = Message(sender_id=g.user.id, room=target, recipient_id=recipient_id,
                  body=origine.body, forwarded_from_id=origine.id)
    db.session.add(msg)
    db.session.commit()
    log_audit("message.forwarded", target=str(msg.id), details=f"depuis={origine.id} vers={target}")

    from ..notifications import notify, notify_many
    auteur = g.user.full_name or g.user.username
    if recipient_id:
        notify(recipient_id, "message", f"{auteur} vous a transféré un message",
               origine.body[:140], url_for("social.messages") + "?room=" + target,
               actor=g.user, dedupe_key=f"message:{msg.id}")
    elif classe:
        notify_many([u.id for u in classe], "message",
                    f"Message transféré — {_class_room_label(target)}",
                    origine.body[:140], url_for("social.messages", room=target),
                    actor=g.user, icon="megaphone", dedupe_key=f"message:{msg.id}")

    return jsonify({"ok": True, "message": _message_payload(msg, g.user), "room": target}), 201


@bp.route("/api/messages/<int:message_id>/react", methods=["POST"])
@login_required
def api_message_react(message_id: int):
    """V3.3 build 01 — réagir à un message (emoji), dans le salon général.

    Une seule réaction par personne et par message : recliquer sur la même
    réaction la retire, en choisir une autre la remplace.
    """
    message = db.session.get(Message, message_id)
    if message is None or message.deleted or not _can_access_room(g.user, message.room):
        return jsonify({"ok": False, "error": "Message introuvable dans cette conversation."}), 404

    payload = request.get_json(silent=True) or request.form
    kind = (payload.get("kind") or "").strip()
    if kind not in REACTION_KINDS:
        return jsonify({"ok": False, "error": "Réaction inconnue."}), 400

    existing = MessageReaction.query.filter_by(message_id=message.id,
                                               user_id=g.user.id).first()
    if existing is None:
        db.session.add(MessageReaction(message_id=message.id, user_id=g.user.id, kind=kind))
        etat = "ajoutée"
    elif existing.kind == kind:               # même emoji : on retire la réaction
        db.session.delete(existing)
        etat = "retirée"
    else:                                     # un autre emoji : on remplace
        existing.kind = kind
        etat = "changée"
    db.session.commit()

    message = db.session.get(Message, message_id)
    return jsonify({
        "ok": True,
        "id": message.id,
        "state": etat,
        "reactions": message.reaction_summary(g.user.id),
    })


# ---------------------------------------------------------------------------
# Battle
# ---------------------------------------------------------------------------
def _new_code() -> str:
    alphabet = string.ascii_uppercase + string.digits
    while True:
        code = "".join(secrets.choice(alphabet) for _ in range(6))
        if not BattleRoom.query.filter_by(code=code).first():
            return code


def _question_pool(limit: int = 40, subject_id: int | None = None):
    """Questions de battle, éventuellement limitées à une matière.

    V2.5 : les élèves choisissent le thème (TIC, Histoire-Géographie, EPS,
    Anglais…). La sélection reste **côté serveur** : le client envoie un
    identifiant de matière, jamais une liste de questions.
    """
    query = (
        Question.query.join(Exercise, Question.exercise_id == Exercise.id)
        .filter(Exercise.published.is_(True))
    )
    if subject_id is not None:
        query = query.join(Module, Exercise.module_id == Module.id)
        query = query.filter(Module.subject_id == subject_id)
    # Build 1.041.8 — `selectinload` : les options des 40 questions arrivent en
    # **une** requête au lieu d'une par question. Mesuré sur /battle : 48
    # requêtes sur la table `options` pour 5 questions affichées, 64 requêtes
    # au total ; ici on tombe autour de 20.
    rows = query.options(selectinload(Question.options)).order_by(func.random()).limit(limit).all()
    return [q for q in rows if len(q.options) >= 2]


def _battle_subject(slug: str):
    """Retourne la matière active demandée (ou None)."""
    if not slug:
        return None
    return Subject.query.filter_by(slug=slug, is_active=True).first()


def _all_answered(room: BattleRoom) -> bool:
    """Tous les joueurs présents ont-ils répondu à la question courante ?"""
    members = [m for m in room.members if m.user and m.user.status == STATUS_ACTIVE]
    if not members:
        return False
    return all((m.answered_index if m.answered_index is not None else -1) >= room.current_index
               for m in members)


def _advance_if_needed(room: BattleRoom) -> None:
    """Avancement autoritaire côté serveur : impossible à accélérer depuis le client.

    Deux causes d'avancement : les 20 secondes sont écoulées, **ou** tout le
    monde a répondu — on ne fait jamais patienter les joueurs pour rien.
    """
    if room.status != "running" or not room.question_started_at:
        return
    qids = room.tokens()
    now = utcnow()
    changed = False
    while room.status == "running":
        ecoule = (now - room.question_started_at).total_seconds() >= QUESTION_SECONDS
        if not ecoule and not _all_answered(room):
            break
        room.current_index += 1
        room.question_started_at = (
            room.question_started_at + timedelta(seconds=QUESTION_SECONDS) if ecoule else now
        )
        changed = True
        if room.current_index >= len(qids):
            room.status = "finished"
            room.finished_at = now
            break
    if changed:
        db.session.commit()


def _niveaux_de_salle(room: BattleRoom) -> set:
    """Niveaux réellement présents dans les questions d'une salle allemande."""
    niveaux = set()
    for jeton in room.tokens():
        item = battle_allemagne.par_token(jeton)
        if item:
            niveaux.add(item["niveau"])
    return niveaux


def _refus_niveau_salle(room: BattleRoom):
    """Build 1.040.0 — un A1 n'affronte pas du B2 sans autorisation.

    La règle est vérifiée côté serveur à chaque appel : cacher le bouton ne
    suffit pas, un code de salle peut arriver par un autre chemin.
    """
    if _battle_univers(room.universe) != UNIVERS_ALLEMAGNE:
        return None
    if not est_etudiant_deutsch(g.user):
        return None
    interdits = sorted(n for n in _niveaux_de_salle(room) if not niveau_visible(g.user, n))
    if not interdits:
        return None
    return jsonify({
        "ok": False, "verrou": True, "niveaux": interdits,
        "error": ("Ce défi porte sur un niveau que tu ne suis pas encore (%s). "
                  "Demande l'autorisation à ton administrateur." % ", ".join(interdits)),
    }), 403


def payload_waiting_for(room: BattleRoom) -> int:
    """Nombre de joueurs qui n'ont pas encore répondu à la question courante."""
    if room.status != "running":
        return 0
    return sum(
        1 for m in room.members
        if m.user_id != g.user.id
        and (m.answered_index if m.answered_index is not None else -1) < room.current_index
    )


def _room_state(room: BattleRoom) -> dict:
    _advance_if_needed(room)
    qids = room.tokens()
    member = BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first()

    question = None
    seconds_left = 0
    if room.status == "running" and room.current_index < len(qids):
        question = _battle_question(room, room.current_index)
        if room.question_started_at:
            elapsed = (utcnow() - room.question_started_at).total_seconds()
            seconds_left = max(0, int(QUESTION_SECONDS - elapsed))

    members = []
    for m in room.members:
        answered = m.answered_index >= room.current_index
        members.append({
            "id": m.user_id,
            "name": (m.user.full_name or m.user.username) if m.user else "?",
            "initials": m.user.initials if m.user else "?",
            "score": m.score,
            "answered": answered,
            "is_me": m.user_id == g.user.id,
        })

    autres = [m for m in room.members if m.user_id != g.user.id]
    payload = {
        "ok": True,
        "waiting_for": sum(
            1 for m in autres
            if room.status == "running"
            and (m.answered_index if m.answered_index is not None else -1) < room.current_index
        ),
        "room": {
            "id": room.id,
            "code": room.code,
            "name": room.name,
            "mode": room.mode,
            "status": room.status,
            "is_owner": room.owner_id == g.user.id,
            "universe": _battle_univers(room.universe),
        },
        "members": sorted(members, key=lambda x: -x["score"]),
        "index": room.current_index,
        "count": len(qids),
        "seconds_left": seconds_left,
        "my_answered": bool(member and member.answered_index >= room.current_index),
    }

    if question and room.status == "running":
        payload["question"] = {
            "id": question["key"],
            "text": question["text"],
            "options": question["options"],
        }

    if room.status == "finished":
        # Correction finale — la bonne réponse n'arrive qu'une fois la partie close.
        corrections = []
        for index in range(len(qids)):
            item = _battle_question(room, index)
            if not item:
                continue
            justes = [option for option in item["options"] if option["id"] == item["correct_id"]]
            corrections.append({
                "text": item["text"],
                "correct": justes[0]["text"] if justes else "",
                "explanation": item["explanation"],
            })
        payload["corrections"] = corrections
        payload["ranking"] = sorted(members, key=lambda x: -x["score"])
    return payload


#: Règle de rôle : les comptes d'administration ne jouent jamais.
BATTLE_STAFF_MESSAGE = (
    "Votre compte d'administration ne participe pas aux battles : vous les "
    "acceptez, vous refusez, et vous composez leurs questions."
)


def _refus_personnel():
    """Réponse 403 si l'utilisateur est administrateur ou super administrateur.

    Le super administrateur est un professeur : il valide les battles des
    élèves (solo ou groupe) et gère les questions. Il ne crée pas de battle,
    n'en rejoint aucune et ne répond à aucune question.
    """
    if g.user is not None and g.user.is_admin:
        return jsonify({"ok": False, "error": BATTLE_STAFF_MESSAGE, "staff": True}), 403
    return None


@bp.route("/battle")
@login_required
def battle_home():
    # Le personnel ne joue pas : son écran de battle est la validation.
    if g.user.is_admin:
        from flask import flash

        flash(BATTLE_STAFF_MESSAGE, "info")
        return redirect(url_for("admin.battles"))

    # Build 1.039.0 — cette page est l'arène « Étudiants » : elle ne montre
    # que ses salles, l'arène Allemagne a sa propre page.
    my_rooms = _filtre_univers(
        BattleRoom.query.join(BattleMember, BattleMember.room_id == BattleRoom.id)
        .filter(BattleMember.user_id == g.user.id),
        UNIVERS_ETUDIANTS,
    ).order_by(BattleRoom.created_at.desc()).limit(12).all()
    open_rooms = _filtre_univers(
        BattleRoom.query.filter(BattleRoom.status.in_(["lobby", "running"])),
        UNIVERS_ETUDIANTS,
    ).order_by(BattleRoom.created_at.desc()).limit(12).all()
    pending = [room for room in my_rooms if room.status == "pending"]
    refused = [room for room in my_rooms if room.status == "refused"]
    # V2.5 — matières proposées au choix + nombre de questions disponibles
    subjects = Subject.query.filter_by(is_active=True).order_by(Subject.order_index).all()
    matieres = [
        {"subject": m, "questions": len(_question_pool(subject_id=m.id))}
        for m in subjects
    ]

    return render_template("user/battle.html", my_rooms=my_rooms, open_rooms=open_rooms,
                           pending=pending, refused=refused,
                           can_approve=bool(g.user.is_admin),
                           matieres=matieres, required=BATTLE_QUESTIONS,
                           arene=UNIVERS_ETUDIANTS,
                           allemagne_resume=battle_allemagne.resume())


@bp.route("/battle/allemagne")
@login_required
def battle_allemagne_home():
    """Arène « Battle Allemagne » : mêmes règles, questions du parcours allemand."""
    if g.user.is_admin:
        from flask import flash

        flash(BATTLE_STAFF_MESSAGE, "info")
        return redirect(url_for("admin.battles"))

    my_rooms = _filtre_univers(
        BattleRoom.query.join(BattleMember, BattleMember.room_id == BattleRoom.id)
        .filter(BattleMember.user_id == g.user.id),
        UNIVERS_ALLEMAGNE,
    ).order_by(BattleRoom.created_at.desc()).limit(12).all()
    open_rooms = _filtre_univers(
        BattleRoom.query.filter(BattleRoom.status.in_(["lobby", "running"])),
        UNIVERS_ALLEMAGNE,
    ).order_by(BattleRoom.created_at.desc()).limit(12).all()
    pending = [room for room in my_rooms if room.status == "pending"]
    refused = [room for room in my_rooms if room.status == "refused"]

    # Niveau lisible de chaque salle : il vient de la première question tirée.
    niveaux_salles = {}
    for room in my_rooms + open_rooms:
        item = battle_allemagne.par_token((room.tokens() or [""])[0])
        niveaux_salles[room.id] = item["niveau"] if item else ""

    # Build 1.040.0 — classement de l'arène allemande, calculé sur les scores
    # réellement enregistrés (battle_members + salles de l'arène Allemagne).
    # Aucun chiffre inventé ; les comptes suspendus ne figurent pas.
    classement = (
        db.session.query(
            User.id, User.full_name, User.username, User.deutsch_level,
            func.coalesce(func.sum(BattleMember.score), 0).label("points"),
            func.count(BattleMember.id).label("parties"),
        )
        .join(BattleMember, BattleMember.user_id == User.id)
        .join(BattleRoom, BattleRoom.id == BattleMember.room_id)
        .filter(func.coalesce(BattleRoom.universe, UNIVERS_ETUDIANTS) == UNIVERS_ALLEMAGNE)
        .filter(User.status == STATUS_ACTIVE)
        .filter(User.role != "super_admin")
        .group_by(User.id, User.full_name, User.username, User.deutsch_level)
        .order_by(func.coalesce(func.sum(BattleMember.score), 0).desc(),
                  func.count(BattleMember.id).desc())
        .limit(10)
        .all()
    )

    return render_template(
        "user/battle_allemagne.html",
        my_rooms=my_rooms, open_rooms=open_rooms, pending=pending, refused=refused,
        classement=classement, can_approve=False, arene=UNIVERS_ALLEMAGNE,
        niveaux=[item for item in battle_allemagne.niveaux_disponibles()
                 if niveau_visible(g.user, item["cle"])],
        acces=acces_de(g.user),
        niveaux_salles=niveaux_salles,
        resume=battle_allemagne.resume(), required=battle_allemagne.BATTLE_QUESTIONS,
    )


@bp.route("/battle/<code>")
@login_required
def battle_room(code: str):
    if g.user.is_admin:
        from flask import flash

        flash(BATTLE_STAFF_MESSAGE, "info")
        return redirect(url_for("admin.battles"))
    room = BattleRoom.query.filter_by(code=code.upper()).first_or_404()
    member = BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first()
    if not member and room.mode == "solo":
        abort(403)
    return render_template("user/battle_room.html", room=room, is_member=bool(member))


@bp.route("/api/battle/create", methods=["POST"])
@login_required
def api_create_battle():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    payload = request.get_json(silent=True) or {}
    mode = payload.get("mode") if payload.get("mode") in ("solo", "group") else "solo"
    name = (payload.get("name") or "").strip()[:120]

    # Build 1.039.0 — l'élève choisit son arène : Étudiants (matières) ou
    # Allemagne (questions du parcours « Aller en Allemagne »).
    univers = _battle_univers(payload.get("universe"))
    niveau = (payload.get("niveau") or "").strip().upper()
    matiere = None
    if univers == UNIVERS_ALLEMAGNE:
        niveaux = {item["cle"] for item in battle_allemagne.niveaux_disponibles()}
        if niveau and niveau not in niveaux:
            return jsonify({"ok": False, "error": "Niveau d'allemand inconnu."}), 400
        if niveau and not niveau_visible(g.user, niveau):
            return jsonify({"ok": False, "verrou": True,
                            "error": "Tu n'as pas accès à ce niveau : la battle "
                                     "allemande ne peut pas porter dessus."}), 403
    else:
        niveau = ""
        # V2.5 — la battle porte sur une matière choisie par l'élève.
        matiere_slug = (payload.get("subject") or "").strip()
        matiere = _battle_subject(matiere_slug)
        if matiere_slug and matiere is None:
            return jsonify({"ok": False, "error": "Matière inconnue ou masquée."}), 400

    # Un seul battle actif à la fois par utilisateur et par arène (les parties
    # terminées ou périmées ne bloquent plus la création d'une nouvelle battle)
    active = _filtre_univers(
        BattleRoom.query.join(BattleMember, BattleMember.room_id == BattleRoom.id)
        .filter(BattleMember.user_id == g.user.id,
                BattleRoom.status.in_(["pending", "lobby", "running"])),
        univers,
    ).first()
    if active is not None:
        _advance_if_needed(active)   # une partie dont le temps est écoulé est clôturée
        if active.status in ("finished", "refused"):
            active = None
    if active:
        return jsonify({"ok": True, "code": active.code, "existing": True})

    # La sélection des questions se fait toujours ici, jamais dans le navigateur.
    if univers == UNIVERS_ALLEMAGNE:
        tirees = battle_allemagne.question(BATTLE_QUESTIONS, niveau)
        if len(tirees) < BATTLE_QUESTIONS:
            dispo = battle_allemagne.compter(niveau)
            libelle = f"le niveau {niveau}" if niveau else "l'arène Allemagne"
            return jsonify({"ok": False,
                            "error": f"Pas encore assez de questions en {libelle} "
                                     f"({dispo} sur {BATTLE_QUESTIONS} requises)."}), 400
        picked = [item["token"] for item in tirees]
    else:
        pool = _question_pool(subject_id=matiere.id if matiere else None)
        if len(pool) < BATTLE_QUESTIONS:
            manque = (f"Pas encore assez de questions en {matiere.name} "
                      f"({len(pool)} sur {BATTLE_QUESTIONS} requises).") if matiere else \
                     "Pas assez de questions disponibles pour lancer une battle."
            return jsonify({"ok": False, "error": manque}), 400
        picked = [str(q.id) for q in random.sample(pool, BATTLE_QUESTIONS)]
    if mode == "solo":
        # Règle : le nom du battle solo est le nom de l'utilisateur
        name = g.user.full_name or g.user.username
    elif not name:
        name = f"Groupe de {g.user.full_name or g.user.username}"

    # Règle : toute battle est une demande déposée par un élève. Seul un
    # administrateur ou le super administrateur peut l'accepter.
    status = "pending"
    room = BattleRoom(
        name=name[:120],
        mode=mode,
        code=_new_code(),
        owner_id=g.user.id,
        status=status,
        question_count=len(picked),
        question_ids=",".join(picked),
        subject_id=matiere.id if matiere else None,
        universe=univers,
    )
    db.session.add(room)
    db.session.flush()
    db.session.add(BattleMember(room_id=room.id, user_id=g.user.id))
    db.session.commit()
    log_audit("battle.created", target=room.code,
              details=f"mode={mode} statut={status} arene={univers} "
                      f"matiere={matiere.slug if matiere else ('allemagne ' + (niveau or 'tous'))}")

    if status == "pending":
        from ..notifications import notify_staff
        if univers == UNIVERS_ALLEMAGNE:
            sujet = f"— Allemagne {niveau} " if niveau else "— Allemagne "
        else:
            sujet = f"— {matiere.name} " if matiere else ""
        notify_staff(
            "battle", "Battle à valider",
            f"{g.user.full_name or g.user.username} demande une battle "
            f"{sujet}({mode}, code {room.code}).",
            url_for("admin.battles"), actor=g.user,
            dedupe_key=f"battle-a-valider:{room.id}",
        )
    return jsonify({"ok": True, "code": room.code, "status": room.status,
                    "universe": univers,
                    "pending": room.status == "pending"}), 201


@bp.route("/api/battle/join", methods=["POST"])
@login_required
def api_join_battle():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    payload = request.get_json(silent=True) or {}
    code = (payload.get("code") or "").strip().upper()
    room = BattleRoom.query.filter_by(code=code).first()
    if not room:
        return jsonify({"ok": False, "error": "Aucune battle ne correspond à ce code."}), 404
    if room.status == "finished":
        return jsonify({"ok": False, "error": "Cette battle est déjà terminée."}), 400
    if room.status == "refused":
        return jsonify({"ok": False, "error": "Cette battle a été refusée par l'administration."}), 403
    if room.status == "pending":
        return jsonify({"ok": False,
                        "error": "Cette battle attend la validation de l'administration."}), 403
    if room.mode == "solo" and room.owner_id != g.user.id:
        return jsonify({"ok": False, "error": "Une battle solo est strictement personnelle."}), 403

    refus_niveau = _refus_niveau_salle(room)
    if refus_niveau is not None:
        return refus_niveau

    member = BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first()
    if not member:
        db.session.add(BattleMember(room_id=room.id, user_id=g.user.id))
        db.session.commit()
        log_audit("battle.joined", target=room.code)

        from ..notifications import notify
        notify(
            room.owner_id, "battle",
            f"{g.user.full_name or g.user.username} a rejoint votre battle",
            f"Groupe « {room.name} » · code {room.code}",
            url_for("social.battle_room", code=room.code), actor=g.user,
            dedupe_key=f"battle-join:{room.id}:{g.user.id}",
        )
    return jsonify({"ok": True, "code": room.code})


@bp.route("/api/battle/rename", methods=["POST"])
@login_required
def api_rename_battle():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    payload = request.get_json(silent=True) or {}
    code = (payload.get("code") or "").strip().upper()
    name = (payload.get("name") or "").strip()[:120]
    room = BattleRoom.query.filter_by(code=code).first_or_404()

    if room.mode == "solo":
        return jsonify({"ok": False, "error": "Le nom d'une battle solo est celui de l'utilisateur."}), 400
    if not name:
        return jsonify({"ok": False, "error": "Le nom du groupe ne peut pas être vide."}), 400

    member = BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first()
    if not member:
        return jsonify({"ok": False, "error": "Vous ne participez pas à cette battle."}), 403
    if room.owner_id != g.user.id:
        return jsonify({"ok": False, "error": "Seul le créateur peut renommer le groupe."}), 403

    room.name = name
    db.session.commit()
    log_audit("battle.renamed", target=room.code, details=name)
    return jsonify({"ok": True, "name": room.name})


@bp.route("/api/battle/start", methods=["POST"])
@login_required
def api_start_battle():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    payload = request.get_json(silent=True) or {}
    room = BattleRoom.query.filter_by(code=(payload.get("code") or "").strip().upper()).first_or_404()
    if room.owner_id != g.user.id:
        return jsonify({"ok": False, "error": "Seul le créateur peut lancer la battle."}), 403
    if room.status == "pending":
        return jsonify({"ok": False,
                        "error": "Votre demande de battle doit d'abord être acceptée par "
                                 "l'administration."}), 403
    if room.status == "refused":
        return jsonify({"ok": False, "error": "Cette battle a été refusée par l'administration."}), 403
    if room.status != "lobby":
        return jsonify({"ok": False, "error": "La battle a déjà démarré."}), 400

    room.status = "running"
    room.current_index = 0
    room.question_started_at = utcnow()
    for member in room.members:
        member.score = 0
        member.answered_index = -1
    db.session.commit()
    log_audit("battle.started", target=room.code)

    from ..notifications import notify_many
    notify_many(
        [m.user_id for m in room.members], "battle",
        f"La battle « {room.name} » démarre",
        f"{room.question_count} questions · 20 secondes par question. À vous de jouer !",
        url_for("social.battle_room", code=room.code), actor=g.user, icon="zap",
        # Un redémarrage volontaire mérite une nouvelle notification.
        dedupe_hours=0,
    )
    return jsonify({"ok": True})


@bp.route("/api/battle/state")
@login_required
def api_battle_state():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    code = (request.args.get("code") or "").upper()
    room = BattleRoom.query.filter_by(code=code).first_or_404()
    refus_niveau = _refus_niveau_salle(room)
    if refus_niveau is not None:
        return refus_niveau
    if not BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first():
        return jsonify({"ok": False, "error": "Vous ne participez pas à cette battle."}), 403
    return jsonify(_room_state(room))


@bp.route("/api/battle/answer", methods=["POST"])
@login_required
def api_battle_answer():
    refus = _refus_personnel()
    if refus is not None:
        return refus
    payload = request.get_json(silent=True) or {}
    room = BattleRoom.query.filter_by(code=(payload.get("code") or "").strip().upper()).first_or_404()
    refus_niveau = _refus_niveau_salle(room)
    if refus_niveau is not None:
        return refus_niveau
    option_id = payload.get("option_id")

    member = BattleMember.query.filter_by(room_id=room.id, user_id=g.user.id).first()
    if not member:
        return jsonify({"ok": False, "error": "Vous ne participez pas à cette battle."}), 403

    _advance_if_needed(room)
    if room.status != "running":
        return jsonify({"ok": False, "error": "La battle n'est pas en cours."}), 400
    if member.answered_index >= room.current_index:
        return jsonify({"ok": False, "error": "Vous avez déjà répondu à cette question."}), 400

    question = _battle_question(room, room.current_index)
    if not question:
        return jsonify({"ok": False, "error": "Plus de questions."}), 400

    try:
        choix = int(option_id)
    except (TypeError, ValueError):
        choix = None
    if choix is None or not any(option["id"] == choix for option in question["options"]):
        return jsonify({"ok": False, "error": "Réponse invalide."}), 400

    correct = choix == question["correct_id"]
    if correct:
        member.score = (member.score or 0) + 1
    member.answered_index = room.current_index
    member.last_answer_correct = correct
    db.session.commit()

    # Si c'était le dernier joueur à répondre, la question suivante part
    # immédiatement : plus de temps mort artificiel de 20 secondes.
    _advance_if_needed(room)
    return jsonify({"ok": True, "correct": correct, "score": member.score,
                    "waiting_for": payload_waiting_for(room)})


# ---------------------------------------------------------------------------
# Fil d'actualité : publications, réactions emoji, commentaires
# ---------------------------------------------------------------------------
IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
_is_real_image = is_real_image


def _feed_posts(limit: int = 30):
    return (
        Post.query.filter_by(deleted=False)
        .order_by(Post.created_at.desc())
        .limit(limit)
        .all()
    )


@bp.route("/api/posts")
@login_required
def api_posts_list():
    """Renvoie le fil rendu en HTML (rafraîchissement sans recharger la page)."""
    posts = _feed_posts()
    return jsonify({
        "ok": True,
        "count": len(posts),
        "html": render_template("partials/feed.html", posts=posts, reaction_kinds=REACTION_KINDS),
    })


@bp.route("/api/posts", methods=["POST"])
@login_required
@limite_debit("api_post_create", 12, 600, 'Vous publiez trop vite. Patientez quelques minutes.')
def api_post_create():
    body = (request.form.get("body") or "").strip()[:2000]
    upload = request.files.get("image")

    stored = ""
    original, size = "", 0
    if upload and upload.filename:
        name = upload.filename
        ext = (name.rsplit(".", 1)[-1] if "." in name else "").lower()
        if ext not in IMAGE_EXTENSIONS:
            return jsonify({"ok": False, "error": "Format d'image non pris en charge (PNG, JPG, GIF, WEBP)."}), 400
        if not _is_real_image(upload.stream):
            return jsonify({"ok": False, "error": "Ce fichier n'est pas une image valide."}), 400
        stored, original, size = save_upload(upload)
        if not stored:
            return jsonify({"ok": False, "error": "L'envoi de l'image a échoué."}), 400

    if not body and not stored:
        return jsonify({"ok": False, "error": "Écrivez un message ou ajoutez une photo."}), 400

    post = Post(author_id=g.user.id, body=body, image_filename=stored or "",
                image_name=original, image_size=size or 0)
    db.session.add(post)
    db.session.commit()
    log_audit("post.created", target=str(post.id), details=f"photo={'oui' if stored else 'non'}")
    return jsonify({"ok": True, "id": post.id}), 201


@bp.route("/api/posts/<int:post_id>/react", methods=["POST"])
@login_required
def api_post_react(post_id: int):
    payload = request.get_json(silent=True) or {}
    kind = (payload.get("kind") or "").strip()
    if kind not in REACTION_KINDS:
        return jsonify({"ok": False, "error": "Réaction inconnue."}), 400
    post = db.session.get(Post, post_id)
    if post is None or post.deleted:
        return jsonify({"ok": False, "error": "Publication introuvable."}), 404

    existing = PostReaction.query.filter_by(post_id=post.id, user_id=g.user.id).first()
    if existing and existing.kind == kind:
        db.session.delete(existing)          # même emoji : on retire sa réaction
        current = ""
    elif existing:
        existing.kind = kind                 # changement de réaction
        current = kind
    else:
        db.session.add(PostReaction(post_id=post.id, user_id=g.user.id, kind=kind))
        current = kind
    db.session.commit()

    db.session.expire_all()
    summary = db.session.get(Post, post.id).reaction_summary()
    return jsonify({
        "ok": True,
        "current": current,
        "total": sum(item["count"] for item in summary),
        "summary": summary,
    })


@bp.route("/api/posts/<int:post_id>/comment", methods=["POST"])
@login_required
def api_post_comment(post_id: int):
    payload = request.get_json(silent=True) or {}
    body = (payload.get("body") or "").strip()[:600]
    if not body:
        return jsonify({"ok": False, "error": "Le commentaire est vide."}), 400
    post = db.session.get(Post, post_id)
    if post is None or post.deleted:
        return jsonify({"ok": False, "error": "Publication introuvable."}), 404

    comment = PostComment(post_id=post.id, author_id=g.user.id, body=body)
    db.session.add(comment)
    db.session.commit()
    log_audit("post.commented", target=str(post.id))
    return jsonify({"ok": True, "id": comment.id}), 201


@bp.route("/api/posts/<int:post_id>/delete", methods=["POST"])
@login_required
def api_post_delete(post_id: int):
    post = db.session.get(Post, post_id)
    if post is None or post.deleted:
        return jsonify({"ok": False, "error": "Publication introuvable."}), 404
    if post.author_id != g.user.id and not g.user.is_admin:
        return jsonify({"ok": False, "error": "Vous ne pouvez supprimer que vos publications."}), 403
    post.deleted = True
    db.session.commit()
    log_audit("post.deleted", target=str(post.id), details=f"par={g.user.username}")
    return jsonify({"ok": True})


@bp.route("/media/<path:filename>")
@login_required
def media(filename: str):
    """Sert une photo de publication (inline), jamais un fichier arbitraire."""
    if "/" in filename or "\\" in filename or filename.startswith("."):
        abort(404)
    post = Post.query.filter_by(image_filename=filename).first()
    if post is None:
        abort(404)
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename, as_attachment=False)
