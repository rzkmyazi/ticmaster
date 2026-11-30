# -*- coding: utf-8 -*-
"""NOTIFICATIONS INTELLIGENTES — moteur de veille (build 1.010.0).

**Ce que ce module est** : un moteur de **règles**, écrites noir sur blanc,
qui regarde les données réelles de la plateforme (devoirs, emploi du temps,
bibliothèque) et crée au bon moment la notification utile — sans jamais la
répéter.

**Ce que ce module n'est pas** : une intelligence artificielle. Aucun modèle,
aucune API externe, aucune donnée envoyée à un tiers. Le fondateur l'a exigé :
on ne prétend pas qu'une fonctionnalité d'IA fonctionne quand elle n'existe
pas. Ici, chaque alerte s'explique par une règle lisible ci-dessous.

Les cinq règles
---------------

===============  ===========================================================
``echeance``     Un devoir publié, non rendu, dont l'échéance tombe dans les
                 ``avance_heures`` (24 h par défaut) → un rappel par jour.
``cours``        Un créneau de l'emploi du temps du niveau de l'élève commence
                 dans moins de ``preavis_minutes`` (60 min) → un rappel par
                 jour et par créneau.
``nouveaute``    Une ressource de la bibliothèque publiée depuis moins de
                 48 h dans son niveau → une alerte par ressource (désactivée
                 par défaut : c'est l'élève qui choisit).
``resume``       Un seul résumé par jour, à la première visite de la journée :
                 devoirs à rendre, cours du jour, ressources récentes.
``priorite``     Les rappels d'échéance de moins de 3 h sont prioritaires : ils
                 passent même pendant les heures calmes.
===============  ===========================================================

Garde-fous
----------
* **heures calmes** ``22 h → 6 h`` (réglables) : aucune alerte pendant la nuit,
  sauf urgence (échéance < 3 h) ;
* **plafond quotidien** (8 par défaut) : la veille s'arrête, elle ne noie pas
  la cloche ;
* **déduplication** héritée de :func:`app.notifications.notify` : une clé
  stable par jour, par devoir ou par créneau ;
* **propriété stricte** : le moteur n'écrit que pour la personne dont il
  calcule la veille.

Quand tourne-t-elle ?
---------------------
La veille est **paresseuse** : elle s'exécute à la première visite de la
journée (page Notifications ou interrogation de l'API par le navigateur), au
plus une fois toutes les 10 minutes et par processus. Aucun ordonnanceur
externe n'est nécessaire — c'est aussi ce qui la rend fiable sur un
hébergement gratuit qui endort l'application. Le fondateur peut la déclencher
à la demande pour tout le monde depuis l'écran des notifications.
"""
from __future__ import annotations

import time
from datetime import date, datetime, timedelta

from flask import current_app, url_for

from .extensions import db
from .models import (
    ROLE_USER, STATUS_ACTIVE, Assignment, LibraryItem, ScheduleSlot, User, utcnow,
)
from .notifications import notify

#: Types produits par la veille (ils sont aussi déclarés dans `notifications.KINDS`).
TYPES_VEILLE = ("echeance", "cours", "nouveaute", "resume")

#: Réglages par défaut, appliqués à qui n'a jamais ouvert la page de réglages.
PREFERENCES_DEFAUT = {
    "actif": True,
    "echeance": True,
    "cours": True,
    "nouveaute": False,      # l'élève choisit de recevoir les nouveautés
    "resume": True,
    "calme_debut": 22,       # heure locale (0-23)
    "calme_fin": 6,
    "max_par_jour": 8,
    "avance_heures": 24,     # rappel d'échéance : 24 h avant
    "preavis_minutes": 60,   # rappel de cours : 1 h avant
}

#: Une échéance à moins de tant d'heures est prioritaire (passe la nuit).
SEUIL_URGENCE_H = 3

#: Clé de stockage dans `User.prefs` : aucune migration, aucun nouveau champ.
CLE_PREFS = "notifications_veille"

#: Chemins de repli, utilisés **hors requête HTTP** (tâche de fond, test).
#: Dans une requête, c'est `url_for` qui construit le lien : aucun chemin n'est
#: figé tant que le routage est disponible.
_CHEMINS = {
    "devoirs.detail": "/devoirs/{devoir_id}",
    "learning.module_detail": "/cours/{slug}",
    "bibliotheque.detail": "/bibliotheque/{item_id}",
    "emploi_du_temps.index": "/emploi-du-temps",
    "notifications.index": "/notifications",
}

#: Anti-rebond en mémoire : au plus une analyse par personne toutes les 10 min.
DELAI_ANALYSE_S = 600
_derniere_analyse: dict[int, float] = {}


def _lien(endpoint: str, **valeurs) -> str:
    """Lien interne, disponible même hors requête (script, test, tâche de fond)."""
    try:
        return url_for(endpoint, **valeurs)
    except RuntimeError:
        return _CHEMINS.get(endpoint, "/notifications").format(**valeurs)


# ---------------------------------------------------------------------------
# Préférences (stockées dans User.prefs : aucune migration)
# ---------------------------------------------------------------------------
def _entier(valeur, defaut: int, mini: int, maxi: int) -> int:
    try:
        return max(mini, min(maxi, int(valeur)))
    except (TypeError, ValueError):
        return defaut


def preferences(user) -> dict:
    """Réglages effectifs : valeurs par défaut fusionnées avec celles de l'élève."""
    prefs = dict(PREFERENCES_DEFAUT)
    if user is None:
        return prefs
    enregistrees = user.get_pref(CLE_PREFS, {}) or {}
    if not isinstance(enregistrees, dict):
        return prefs

    for cle in ("actif", "echeance", "cours", "nouveaute", "resume"):
        if cle in enregistrees:
            prefs[cle] = bool(enregistrees[cle])
    prefs["calme_debut"] = _entier(enregistrees.get("calme_debut"),
                                   PREFERENCES_DEFAUT["calme_debut"], 0, 23)
    prefs["calme_fin"] = _entier(enregistrees.get("calme_fin"),
                                 PREFERENCES_DEFAUT["calme_fin"], 0, 23)
    prefs["max_par_jour"] = _entier(enregistrees.get("max_par_jour"),
                                    PREFERENCES_DEFAUT["max_par_jour"], 1, 20)
    prefs["avance_heures"] = _entier(enregistrees.get("avance_heures"),
                                     PREFERENCES_DEFAUT["avance_heures"], 1, 168)
    prefs["preavis_minutes"] = _entier(enregistrees.get("preavis_minutes"),
                                       PREFERENCES_DEFAUT["preavis_minutes"], 10, 240)
    return prefs


def enregistrer_preferences(user, formulaire) -> dict:
    """Enregistre les cases cochées. Retourne les réglages appliqués."""
    reglages = {
        "actif": formulaire.get("actif") == "1",
        "echeance": formulaire.get("echeance") == "1",
        "cours": formulaire.get("cours") == "1",
        "nouveaute": formulaire.get("nouveaute") == "1",
        "resume": formulaire.get("resume") == "1",
        "calme_debut": _entier(formulaire.get("calme_debut"),
                               PREFERENCES_DEFAUT["calme_debut"], 0, 23),
        "calme_fin": _entier(formulaire.get("calme_fin"),
                             PREFERENCES_DEFAUT["calme_fin"], 0, 23),
        "max_par_jour": _entier(formulaire.get("max_par_jour"),
                                PREFERENCES_DEFAUT["max_par_jour"], 1, 20),
        "avance_heures": _entier(formulaire.get("avance_heures"),
                                 PREFERENCES_DEFAUT["avance_heures"], 1, 168),
        "preavis_minutes": _entier(formulaire.get("preavis_minutes"),
                                   PREFERENCES_DEFAUT["preavis_minutes"], 10, 240),
    }
    user.set_pref(CLE_PREFS, reglages)
    db.session.commit()
    return preferences(user)


# ---------------------------------------------------------------------------
# Temps local de l'établissement
# ---------------------------------------------------------------------------
def _decalage() -> float:
    try:
        return float(current_app.config.get("TZ_OFFSET", 3))
    except (RuntimeError, TypeError, ValueError):   # hors contexte d'application
        return 3.0


def maintenant_local(maintenant: datetime | None = None) -> datetime:
    return (maintenant or utcnow()) + timedelta(hours=_decalage())


def est_heure_calme(moment_local: datetime, prefs: dict) -> bool:
    """Vrai si l'heure locale tombe dans la plage calme (gère le passage minuit)."""
    debut, fin = prefs["calme_debut"], prefs["calme_fin"]
    if debut == fin:
        return False
    heure = moment_local.hour
    if debut < fin:
        return debut <= heure < fin
    return heure >= debut or heure < fin


# ---------------------------------------------------------------------------
# Les règles : quelles alertes mérite cette personne, maintenant ?
# ---------------------------------------------------------------------------
def _devoirs_a_rendre(user, prefs: dict, maintenant: datetime) -> list[dict]:
    """Devoirs publiés, non rendus, dont l'échéance approche."""
    from .devoirs import devoirs_visibles

    if getattr(user, "role", "") != ROLE_USER:
        return []

    limite = maintenant + timedelta(hours=prefs["avance_heures"])
    devoirs = (
        devoirs_visibles(user)
        .filter(Assignment.status == "publie")
        .filter(Assignment.due_at.isnot(None), Assignment.due_at > maintenant)
        .filter(Assignment.due_at <= limite)
        .order_by(Assignment.due_at.asc())
        .all()
    )
    jour = maintenant_local(maintenant).date().isoformat()
    alertes = []
    for devoir in devoirs:
        if devoir.rendu_de(user.id) is not None:
            continue                      # déjà déposé : plus de rappel
        reste = devoir.due_at - maintenant
        heures = max(0, int(reste.total_seconds() // 3600))
        urgent = reste <= timedelta(hours=SEUIL_URGENCE_H)
        cours = devoir.module.title if devoir.module else "votre cours"
        alertes.append({
            "type": "echeance",
            "titre": f"Devoir à rendre : {devoir.title}",
            "corps": (f"{cours} — il reste {heures} h." if heures
                      else f"{cours} — échéance dans moins d'une heure."),
            "url": _lien("devoirs.detail", devoir_id=devoir.id),
            "cle": f"veille:echeance:{devoir.id}:{jour}",
            "priorite": "haute" if urgent else "normale",
            "urgent": urgent,
        })
    return alertes


def _cours_imminents(user, prefs: dict, maintenant: datetime) -> list[dict]:
    """Créneaux de l'emploi du temps qui commencent dans le préavis."""
    if getattr(user, "role", "") != ROLE_USER:
        return []

    local = maintenant_local(maintenant)
    minute_courante = local.hour * 60 + local.minute
    creneaux = ScheduleSlot.query.filter_by(weekday=local.weekday()).all()

    niveau = (getattr(user, "study_level", "") or "").strip()
    alertes = []
    for creneau in creneaux:
        if creneau.level and niveau and creneau.level != niveau:
            continue                      # pas le niveau de l'élève
        if creneau.level and not niveau:
            continue                      # élève sans niveau : seulement « tous »
        delai = creneau.start_min - minute_courante
        if not (0 <= delai <= prefs["preavis_minutes"]):
            continue
        if creneau.end_min <= minute_courante:
            continue
        cours = creneau.module.title if creneau.module else "Cours"
        salle = f" — {creneau.room}" if creneau.room else ""
        alertes.append({
            "type": "cours",
            "titre": f"Cours dans {delai} min : {cours}",
            "corps": f"{creneau.plage}{salle}",
            "url": (_lien("learning.module_detail", slug=creneau.module.slug)
                    if creneau.module else _lien("emploi_du_temps.index")),
            "cle": f"veille:cours:{creneau.id}:{local.date().isoformat()}",
            "priorite": "haute" if delai <= 15 else "normale",
            "urgent": delai <= 15,
        })
    return alertes


def _nouveautes(user, prefs: dict, maintenant: datetime) -> list[dict]:
    """Ressources récemment publiées dans le niveau de l'élève."""
    if not prefs["nouveaute"] or getattr(user, "role", "") != ROLE_USER:
        return []

    from .bibliotheque import OPEN_VALUES

    depuis = maintenant - timedelta(hours=48)
    niveau = (getattr(user, "study_level", "") or "").strip()
    requete = LibraryItem.query.filter(
        LibraryItem.status == "publie", LibraryItem.created_at >= depuis)
    if niveau:
        requete = requete.filter(db.or_(LibraryItem.level.in_(OPEN_VALUES),
                                        LibraryItem.level == niveau))
    else:
        requete = requete.filter(LibraryItem.level.in_(OPEN_VALUES))

    alertes = []
    for item in requete.order_by(LibraryItem.created_at.desc()).limit(5).all():
        alertes.append({
            "type": "nouveaute",
            "titre": f"Nouvelle ressource : {item.title}",
            "corps": (item.summary or "")[:180],
            "url": _lien("bibliotheque.detail", item_id=item.id),
            "cle": f"veille:nouveaute:{item.id}",
            "priorite": "basse",
            "urgent": False,
        })
    return alertes


def _resume_du_jour(user, prefs: dict, maintenant: datetime) -> list[dict]:
    """Un seul résumé par jour, avec des chiffres réels."""
    if not prefs["resume"] or getattr(user, "role", "") != ROLE_USER:
        return []

    from .devoirs import devoirs_visibles

    local = maintenant_local(maintenant)
    a_rendre = (
        devoirs_visibles(user)
        .filter(Assignment.status == "publie", Assignment.due_at.isnot(None),
                Assignment.due_at > maintenant,
                Assignment.due_at <= maintenant + timedelta(days=7))
        .all()
    )
    a_rendre = [d for d in a_rendre if d.rendu_de(user.id) is None]

    niveau = (getattr(user, "study_level", "") or "").strip()
    cours_jour = [
        c for c in ScheduleSlot.query.filter_by(weekday=local.weekday()).all()
        if (not c.level) or (niveau and c.level == niveau)
    ]

    if not a_rendre and not cours_jour:
        return []                         # rien à dire : pas de notification inutile

    morceaux = []
    if cours_jour:
        premier = min(c.start_min for c in cours_jour)
        morceaux.append(f"{len(cours_jour)} cours aujourd'hui (dès {premier // 60:02d}h{premier % 60:02d})")
    if a_rendre:
        morceaux.append(f"{len(a_rendre)} devoir{'s' if len(a_rendre) > 1 else ''} à rendre cette semaine")

    return [{
        "type": "resume",
        "titre": "Votre journée en un coup d'œil",
        "corps": " · ".join(morceaux) + ".",
        "url": _lien("notifications.index"),
        "cle": f"veille:resume:{local.date().isoformat()}",
        "priorite": "basse",
        "urgent": False,
    }]


#: Les règles, dans l'ordre d'exécution (les plus importantes d'abord).
REGLES = (
    ("echeance", _devoirs_a_rendre),
    ("cours", _cours_imminents),
    ("nouveaute", _nouveautes),
    ("resume", _resume_du_jour),
)


def candidats(user, prefs: dict | None = None, maintenant: datetime | None = None) -> list[dict]:
    """Toutes les alertes que les règles proposent pour cette personne."""
    if user is None:
        return []
    prefs = prefs or preferences(user)
    if not prefs["actif"]:
        return []
    maintenant = maintenant or utcnow()
    alertes: list[dict] = []
    for cle, regle in REGLES:
        if not prefs.get(cle, True):
            continue
        alertes.extend(regle(user, prefs, maintenant))
    return alertes


# ---------------------------------------------------------------------------
# Application : création réelle des notifications
# ---------------------------------------------------------------------------
def _envoyees_aujourdhui(user, maintenant: datetime) -> int:
    """Combien d'alertes de veille cette personne a déjà reçues aujourd'hui."""
    from .models import Notification

    debut_local = datetime.combine(maintenant_local(maintenant).date(), datetime.min.time())
    debut_utc = debut_local - timedelta(hours=_decalage())
    return Notification.query.filter(
        Notification.user_id == user.id,
        Notification.dedupe_key.like("veille:%"),
        Notification.created_at >= debut_utc,
    ).count()


def appliquer(user, maintenant: datetime | None = None, prefs: dict | None = None) -> int:
    """Crée les notifications utiles. Retourne le nombre réellement créées."""
    if user is None:
        return 0
    prefs = prefs or preferences(user)
    if not prefs["actif"]:
        return 0

    maintenant = maintenant or utcnow()
    deja = _envoyees_aujourdhui(user, maintenant)
    plafond = prefs["max_par_jour"]
    if deja >= plafond:
        return 0

    local = maintenant_local(maintenant)
    calme = est_heure_calme(local, prefs)

    creees = 0
    for alerte in candidats(user, prefs, maintenant):
        if deja + creees >= plafond:
            break
        # Pendant les heures calmes, seules les urgences passent.
        if calme and not alerte["urgent"]:
            continue
        row = notify(
            user.id, alerte["type"], alerte["titre"], alerte["corps"],
            # `dedupe_hours=None` = clé **permanente** : un rappel d'échéance ne
            # revient pas le lendemain pour le même devoir (la clé porte la date).
            url=alerte["url"], dedupe_key=alerte["cle"], dedupe_hours=None,
            commit=False,
        )
        if row is not None:
            creees += 1
    if creees:
        db.session.commit()
    return creees


def veille(user, maintenant: datetime | None = None, force: bool = False) -> int:
    """Point d'entrée appelé par les pages : analyse au plus toutes les 10 min."""
    if user is None or getattr(user, "role", "") != ROLE_USER:
        return 0
    if getattr(user, "status", STATUS_ACTIVE) != STATUS_ACTIVE:
        return 0

    maintenant_ts = time.monotonic()
    if not force:
        dernier = _derniere_analyse.get(user.id)
        if dernier is not None and maintenant_ts - dernier < DELAI_ANALYSE_S:
            return 0

    _derniere_analyse[user.id] = maintenant_ts
    return appliquer(user, maintenant)


def veille_pour_tous(maintenant: datetime | None = None) -> dict:
    """Déclenchement manuel par le fondateur : bilan chiffré, jamais silencieux."""
    eleves = User.query.filter(User.role == ROLE_USER, User.status == STATUS_ACTIVE).all()
    total = 0
    par_type: dict[str, int] = {}
    for eleve in eleves:
        prefs = preferences(eleve)
        avant = total
        total += appliquer(eleve, maintenant, prefs)
        if total > avant:
            for alerte in candidats(eleve, prefs, maintenant)[:total - avant]:
                par_type[alerte["type"]] = par_type.get(alerte["type"], 0) + 1
    return {"eleves": len(eleves), "creees": total, "par_type": par_type}


def oublier_cache() -> None:
    """Vide l'anti-rebond en mémoire (utile aux tests et après un import)."""
    _derniere_analyse.clear()


# ---------------------------------------------------------------------------
# Affichage
# ---------------------------------------------------------------------------
PRIORITES = {
    "haute": {"label": "Urgent", "ordre": 0},
    "normale": {"label": "À faire", "ordre": 1},
    "basse": {"label": "Information", "ordre": 2},
}

LIBELLES_REGLES = {
    "echeance": "Un rappel par devoir non rendu : 24 h avant l'échéance, puis chaque jour.",
    "cours": "Un rappel avant chaque créneau de votre emploi du temps.",
    "nouveaute": "Une alerte quand une ressource récente paraît dans votre bibliothèque.",
    "resume": "Un seul résumé par jour, à votre première visite.",
}


def priorite_de(notification) -> str:
    """Priorité affichée, déduite de la clé de déduplication."""
    cle = notification.dedupe_key or ""
    if cle.startswith("veille:echeance"):
        return "haute"
    if cle.startswith("veille:cours"):
        return "haute"
    if cle.startswith("veille:"):
        return "basse"
    if notification.kind in ("note", "devoir", "moderation", "compte"):
        return "haute"
    return "normale"


def est_regle(notification) -> bool:
    return (notification.dedupe_key or "").startswith("veille:")


def regle_de(notification) -> str:
    cle = notification.dedupe_key or ""
    if cle.startswith("veille:echeance"):
        return "echeance"
    if cle.startswith("veille:cours"):
        return "cours"
    if cle.startswith("veille:nouveaute"):
        return "nouveaute"
    if cle.startswith("veille:resume"):
        return "resume"
    return ""


def prochaine_analyse() -> str:
    """Phrase honnête sur le moment où la veille s'exécute."""
    return ("La veille s'exécute à votre première visite de la journée, puis au "
            "plus une fois toutes les 10 minutes. Aucun robot externe, aucune "
            "donnée envoyée à un tiers.")
