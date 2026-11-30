# -*- coding: utf-8 -*-
"""EMPLOI DU TEMPS — règles métier (build 1.009.0).

Un créneau est un couple **jour + heure de début + heure de fin**, rattaché à
un cours et à un niveau. Trois garanties :

* **aucun chevauchement** : deux créneaux du même niveau ne peuvent pas se
  superposer le même jour (contrôle serveur, pas seulement à l'écran) ;
* **aucune donnée inventée** : la grille n'affiche que des créneaux réellement
  enregistrés, et le niveau affiché est celui de l'élève (ou « tous ») ;
* **export réel** : le fichier `.ics` produit par :func:`vers_ics` peut être
  importé dans Google Agenda, Outlook ou le calendrier Android — c'est
  vérifiable, pas une promesse.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from .levels import OPEN_LEVELS
from .models import JOURS_SEMAINE, ScheduleSlot, normalize_level

#: Bornes acceptées pour un créneau (06h00 → 22h00), pour éviter les saisies
#: absurdes du type « 00h00 – 00h00 ».
DEBUT_MIN = 6 * 60
FIN_MAX = 22 * 60

#: Valeurs de niveau qui signifient « tous les élèves ».
NIVEAUX_OUVERTS = tuple(v for v in OPEN_LEVELS if isinstance(v, str))


def niveau_du_creneau(creneau) -> str:
    """Niveau d'un créneau, ramené à son écriture officielle.

    Les créneaux créés avant le build 1.017.0 gardent le texte libre saisi par
    le professeur (« 6eme », « 6e », « Sixième »…). :func:`normalize_level`
    reconnaît toutes ces écritures : un élève de 6ème voit donc **tous** les
    créneaux de 6ème, quelle que soit la façon dont ils ont été tapés.
    ``""`` signifie « tous les niveaux » (y compris les anciennes valeurs).
    """
    return normalize_level(getattr(creneau, "level", "") or "")


def creneaux_visibles(user) -> list[ScheduleSlot]:
    """Créneaux que cette personne peut consulter, triés dans l'ordre de la semaine.

    Un élève ne voit que **son** niveau et les créneaux ouverts à tous ; le
    personnel voit tout (il gère les cours).

    Le tri et la comparaison de niveau sont faits en Python : une vingtaine de
    lignes tout au plus, et surtout un niveau comparé sur son **écriture
    officielle**, pas sur le texte brut. C'est ce qui manquait : un créneau
    enregistré « 6eme » restait invisible pour un élève dont la fiche porte
    « 6ème ».
    """
    lignes = ScheduleSlot.query.all()
    if user is not None and getattr(user, "role", "") == "user":
        sien = normalize_level(getattr(user, "study_level", "") or "")
        if sien:
            lignes = [c for c in lignes if niveau_du_creneau(c) in ("", sien)]
        else:
            lignes = [c for c in lignes if niveau_du_creneau(c) == ""]
    return sorted(lignes, key=lambda c: (c.weekday, c.start_min, c.end_min))


def valider_creneau(jour: int, debut: int, fin: int, niveau: str,
                    module_id: int | None) -> str:
    """Contrôles d'un créneau. Retourne un message d'erreur ou une chaîne vide."""
    if jour is None or not (0 <= jour <= 6):
        return "Choisissez un jour de la semaine."
    if not module_id:
        return "Choisissez le cours concerné."
    if debut is None or fin is None:
        return "Renseignez l'heure de début et de fin (ex. 08:00 et 10:00)."
    if debut >= fin:
        return "L'heure de fin doit être postérieure à l'heure de début."
    if debut < DEBUT_MIN or fin > FIN_MAX:
        return "Les créneaux vont de 06h00 à 22h00."
    if fin - debut > 4 * 60:
        return "Un créneau ne peut pas dépasser 4 heures."
    return ""


def conflit(jour: int, debut: int, fin: int, niveau: str,
            ignorer_id: int | None = None) -> ScheduleSlot | None:
    """Le créneau existant qui se superpose, s'il y en a un.

    Le niveau est comparé sur son **écriture officielle** : « 6eme », « 6e » et
    « 6ème » désignent le même niveau, donc bien un chevauchement — sinon deux
    cours pouvaient se superposer dans deux classes du même niveau.
    """
    cible = normalize_level(niveau or "")
    for creneau in ScheduleSlot.query.filter_by(weekday=jour).all():
        if ignorer_id and creneau.id == ignorer_id:
            continue
        if normalize_level(creneau.level or "") != cible:
            continue
        if debut < creneau.end_min and creneau.start_min < fin:
            return creneau
    return None


def grille(creneaux: list[ScheduleSlot], avec_dimanche: bool = False) -> list[dict]:
    """Semaine prête à afficher : une entrée par jour, triée par heure."""
    jours = range(7) if avec_dimanche else range(6)
    resultat = []
    for jour in jours:
        du_jour = sorted(
            (c for c in creneaux if c.weekday == jour),
            key=lambda c: (c.start_min, c.end_min),
        )
        resultat.append({"numero": jour, "libelle": JOURS_SEMAINE[jour], "creneaux": du_jour})
    return resultat


def prochain_cours(creneaux: list[ScheduleSlot], maintenant: datetime | None = None):
    """Le prochain créneau réel à venir, ou None. Sert au résumé de la page."""
    maintenant = maintenant or datetime.now()
    for decalage in range(8):
        jour = (maintenant.weekday() + decalage) % 7
        for creneau in sorted((c for c in creneaux if c.weekday == jour),
                              key=lambda c: c.start_min):
            if decalage == 0 and creneau.start_min <= maintenant.hour * 60 + maintenant.minute:
                continue
            return {"creneau": creneau, "dans": decalage}
    return None


def _echapper(texte: str) -> str:
    """Échappement imposé par la RFC 5545 (virgules, points-virgules, retours)."""
    return (str(texte or "")
            .replace("\\", "\\\\")
            .replace(";", "\\;")
            .replace(",", "\\,")
            .replace("\n", "\\n"))


def vers_ics(creneaux: list[ScheduleSlot], domaine: str = "ticmaster",
             lundi: date | None = None) -> str:
    """Calendrier au format iCalendar, une semaine réelle à partir du lundi.

    Les événements sont récurrents chaque semaine (``RRULE:FREQ=WEEKLY``) :
    l'élève importe une fois et son téléphone suit toute l'année.
    """
    lundi = lundi or (datetime.now().date() - timedelta(days=datetime.now().weekday()))
    lignes = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//TIC MASTER//Emploi du temps//FR",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:Emploi du temps — {_echapper(domaine)}",
    ]
    horodatage = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for creneau in sorted(creneaux, key=lambda c: (c.weekday, c.start_min)):
        jour = lundi + timedelta(days=creneau.weekday)
        debut = datetime.combine(jour, datetime.min.time()) + timedelta(minutes=creneau.start_min)
        fin = datetime.combine(jour, datetime.min.time()) + timedelta(minutes=creneau.end_min)
        titre = creneau.module.title if creneau.module else "Cours"
        description = f"Cours TIC MASTER — {titre}"
        if creneau.note:
            description += f" — {creneau.note}"
        lignes += [
            "BEGIN:VEVENT",
            f"UID:creneau-{creneau.id}@{_echapper(domaine)}",
            f"DTSTAMP:{horodatage}",
            f"DTSTART:{debut:%Y%m%dT%H%M%S}",
            f"DTEND:{fin:%Y%m%dT%H%M%S}",
            "RRULE:FREQ=WEEKLY",
            f"SUMMARY:{_echapper(titre)}",
            f"DESCRIPTION:{_echapper(description)}",
        ]
        if creneau.room:
            lignes.append(f"LOCATION:{_echapper(creneau.room)}")
        lignes.append("END:VEVENT")
    lignes.append("END:VCALENDAR")
    return "\r\n".join(lignes) + "\r\n"
