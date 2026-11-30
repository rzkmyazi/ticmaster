# -*- coding: utf-8 -*-
"""Build 1.042.4 — « Mon cap départ » : la route vers l'Allemagne en un écran.

Pourquoi ce module ? La page « Visa & démarches » était juste, mais **longue** :
le calendrier — la seule chose qu'une personne vient y chercher — commençait
après 5 110 px de lecture, soit six écrans de téléphone. Et rien n'était
mémorisé : à chaque visite, il fallait re-taper sa date de départ.

Ce que fait ce module (aucune donnée inventée, tout vient de
`app.allemagne_demarches`) :

1. `cap_depart()` — l'état de la route pour **une** personne : le compte à
   rebours, les phases du calendrier, la part d'allemand réellement faite, et
   la charge hebdomadaire qui reste à tenir ;
2. `rythme_allemand()` — le rythme de leçons, mesuré sur les dates de
   `DeutschLecon`, et le verdict « à ce rythme, le A1 est-il atteint avant le
   départ ? » ;
3. `prochaine_action()` — UNE chose à faire maintenant, pas dix.

Rien n'est enregistré en base : les préférences de départ vivent dans les
`prefs` du compte (mécanisme existant), la progression dans les tables de
leçons.
"""
from __future__ import annotations

from datetime import date, timedelta

from . import allemagne_demarches as demarches

#: Clé des préférences du compte où l'on garde le cap choisi.
CLE_PREFS = "cap_depart"

#: Scénarios proposés d'un seul geste (en semaines après aujourd'hui).
#: `date_iso` est rempli par `scenarios_dates()` : le gabarit n'a aucun calcul
#: à faire, et la date proposée est toujours cohérente avec le serveur.
SCENARIOS = [
    {"cle": "rapide", "libelle": "Le plus tôt possible", "semaines": 48,
     "note": "Le minimum vérifié : 48 semaines. Rien ne doit traîner."},
    {"cle": "realiste", "libelle": "Dans un an", "semaines": 52,
     "note": "Le scénario réaliste : un an pour l'allemand, le dossier et le rendez-vous."},
    {"cle": "confort", "libelle": "Dans un an et demi", "semaines": 78,
     "note": "De la marge : le rendez-vous ne devient plus un mur."},
    {"cle": "tranquille", "libelle": "Dans deux ans", "semaines": 104,
     "note": "Le calendrier le plus prudent (88 semaines) tient sans pression."},
]

#: Clé de phase « allemand » dans le calendrier, et niveau visé pour le visa.
PHASE_ALLEMAND = "langue"
NIVEAU_VISE = "A1"

#: Le rythme se mesure sur les 8 dernières semaines, jamais sur un seul jour.
FENETRE_RYTHME_SEMAINES = 8
#: En dessous de ce nombre de leçons, on ne juge pas : on encourage.
MINIMUM_POUR_JUGER = 3


def _phases(semaines: float) -> list[dict]:
    return demarches.retroplanning(semaines)


def _total(rdv_semaines: float | None = None) -> dict:
    return demarches.delai_total(rdv_semaines)


# ---------------------------------------------------------------------------
# 1. Le rythme d'allemand, mesuré
# ---------------------------------------------------------------------------
def rythme_allemand(terminees: list[date], faites: int, total_lecons: int,
                    semaines_restantes: float | None) -> dict:
    """Où en est l'allemand, à quel rythme, et est-ce assez ?

    `terminees` = les dates (réelles, en base) des leçons finies. On ne devine
    rien : sans historique suffisant, on le dit et on ne juge pas.

    Rend un dictionnaire lisible par le gabarit :
      `part`, `faites`, `total`, `rythme` (leçons/semaine), `par_semaine_requis`,
      `verdict` (`assez` / `juste` / `insuffisant` / `inconnu`), `phrase`.
    """
    faites = max(0, int(faites or 0))
    total_lecons = max(1, int(total_lecons or 1))
    part = round(100 * faites / total_lecons)
    reste = max(0, total_lecons - faites)

    # --- le rythme constaté ------------------------------------------------
    rythme = None
    if terminees:
        dates = sorted(d for d in terminees if d is not None)
        if dates:
            premier = dates[0]
            aujourd_hui = date.today()
            jours = max(1, (aujourd_hui - premier).days)
            semaines_observees = max(1.0, min(jours / 7.0, FENETRE_RYTHME_SEMAINES))
            # Les leçons de la fenêtre seulement : un ancien élève qui revient
            # ne doit pas afficher un rythme qu'il n'a plus.
            seuil = aujourd_hui - timedelta(weeks=int(semaines_observees))
            dans_fenetre = [d for d in dates if d >= seuil]
            base = len(dans_fenetre) if dans_fenetre else len(dates)
            if base >= MINIMUM_POUR_JUGER:
                rythme = round(base / semaines_observees, 1)

    # --- ce qu'il faudrait tenir -------------------------------------------
    requis = None
    if semaines_restantes and semaines_restantes > 0 and reste:
        # Le certificat A1 se prépare en ~10 semaines avant l'examen : on ne
        # laisse pas les leçons jusqu'au dernier jour.
        marge = max(1.0, float(semaines_restantes) - 10)
        requis = round(reste / marge, 1)

    verdict, phrase = "inconnu", ""
    if part >= 100:
        verdict = "assez"
        phrase = ("Le parcours est terminé : ton allemand est prêt pour l'entretien. "
                  "Garde la pratique orale avec les phrases d'entretien.")
    elif rythme is None:
        phrase = ("Encore %d leçon(s) pour finir le %s. Termine quelques leçons et je "
                  "mesurerai ton rythme réel — je ne juge pas sur une seule." % (reste, NIVEAU_VISE))
    elif requis is None:
        phrase = ("À ton rythme de %.1f leçon(s) par semaine, tu tiendras les %d leçons "
                  "qui restent." % (rythme, reste))
        verdict = "assez"
    else:
        if rythme >= requis * 1.15:
            verdict = "assez"
            phrase = ("À %.1f leçon(s) par semaine, tu es au-dessus du nécessaire "
                      "(%.1f) : le %s sera prêt avant le départ." % (rythme, requis, NIVEAU_VISE))
        elif rythme >= requis:
            verdict = "juste"
            phrase = ("C'est juste : %.1f leçon(s) par semaine contre %.1f nécessaires. "
                      "Une semaine d'arrêt et le calendrier glisse." % (rythme, requis))
        else:
            verdict = "insuffisant"
            manque = round((requis - rythme) * max(1.0, (semaines_restantes or 1) - 10) / 7, 0)
            phrase = ("À ce rythme (%.1f leçon(s) par semaine), les %d leçons restantes "
                      "n'arriveront pas avant le départ : il en faudrait %.1f. "
                      "Ajoute environ %d leçons sur le prochain mois, ou vise une date "
                      "plus tardive." % (rythme, reste, requis, max(1, int(manque))))

    return {"faites": faites, "total": total_lecons, "part": part, "reste": reste,
            "rythme": rythme, "par_semaine_requis": requis, "verdict": verdict,
            "phrase": phrase}


# ---------------------------------------------------------------------------
# 2. La prochaine action : une seule, la plus utile maintenant
# ---------------------------------------------------------------------------
def prochaine_action(phases: list[dict], allemand: dict, statut_demande: str = "",
                     depart: date | None = None) -> dict:
    """La chose à faire aujourd'hui, déduite du calendrier — pas une liste.

    Ordre de priorité : un retard d'abord, puis l'allemand s'il n'avance pas
    assez vite, puis la première phase ouverte, sinon l'entretien.
    """
    retard = [p for p in phases if p["etat"] == "retard"]
    if retard:
        p = retard[0]
        return {"cle": p["cle"], "titre": "Rattraper : " + p["libelle"],
                "detail": "La fenêtre recommandée est passée. Commence cette étape "
                          "cette semaine, ou décale la date de départ avec ta famille.",
                "lien": "allemagne.demarches_page", "ancre": "demarches",
                "bouton": "Voir cette étape", "urgence": "haute"}

    if allemand.get("verdict") in ("insuffisant", "juste"):
        return {"cle": "allemand", "titre": "Faire tes leçons d'allemand",
                "detail": allemand.get("phrase", ""),
                "lien": "allemagne.dashboard", "ancre": None,
                "bouton": "Continuer mes leçons", "urgence": "haute"}

    # La première phase ouverte, SAUF l'allemand déjà en bonne voie : proposer
    # «continue l'allemand» juste après avoir écrit «ton rythme suffit» serait
    # contradictoire. On passe alors à l'étape suivante du calendrier.
    for p in phases:
        if p["cle"] == PHASE_ALLEMAND and allemand.get("verdict") == "assez":
            continue
        if p["etat"] in ("maintenant", "bientot"):
            return {"cle": p["cle"], "titre": p["libelle"], "detail": p["note"],
                    "lien": "allemagne.demarches_page", "ancre": "demarches",
                    "bouton": "Voir comment faire", "urgence": "moyenne"}

    return {"cle": "entretien", "titre": "Préparer l'entretien",
            "detail": "Rien n'est en retard. Entretiens l'allemand à l'oral : c'est ce "
                      "que l'ambassade vérifie le jour J.",
            "lien": "allemagne.phrases", "ancre": None,
            "bouton": "Phrases d'entretien", "urgence": "basse"}


# ---------------------------------------------------------------------------
# 3. Le cap complet
# ---------------------------------------------------------------------------
def semaines_avant(depart: date | None, aujourd_hui: date | None = None) -> int | None:
    if not depart:
        return None
    aujourd_hui = aujourd_hui or date.today()
    if depart <= aujourd_hui:
        return None
    return (depart - aujourd_hui).days // 7


def cap_depart(depart: date | None, aujourd_hui: date | None = None,
               rdv_semaines: float | None = None, allemand: dict | None = None,
               statut_demande: str = "") -> dict:
    """Toute la route en un dictionnaire, prêt pour le gabarit."""
    aujourd_hui = aujourd_hui or date.today()
    semaines = semaines_avant(depart, aujourd_hui)
    allemand = allemand or {}
    if semaines is None:
        phases = _phases(52)
        total = _total(rdv_semaines)
        return {"defini": False, "semaines": None, "depart": None,
                "mois": None, "aujourd_hui": aujourd_hui,
                "phases": phases, "total": total, "derive": False,
                "retards": [], "allemand": allemand,
                "message": ("Aucune date de départ enregistrée : le calendrier ci-dessous "
                            "prend le scénario d'un an. Choisis ta date pour un compte à rebours exact."),
                "action": prochaine_action(phases, allemand, statut_demande, depart),
                "annee_allemagne": None}

    phases = _phases(semaines)
    total = _total(rdv_semaines)
    message = demarches.message_calendrier(semaines, phases, total)
    retards = [p for p in phases if p["etat"] == "retard"]
    # « Le 14/11/2027 » — la date est déjà passée dans le mois du départ.
    try:
        mois = depart.strftime("%B %Y") if depart else None
    except Exception:                                    # pragma: no cover
        mois = None
    return {
        "defini": True,
        "depart": depart,
        "depart_txt": depart.strftime("%d/%m/%Y") if depart else "",
        "semaines": semaines,
        "jours": (depart - aujourd_hui).days if depart else None,
        "mois": mois,
        "aujourd_hui": aujourd_hui,
        "phases": phases,
        "total": total,
        "derive": semaines < demarches.TOTAL_MIN,
        "retards": retards,
        "allemand": allemand,
        "message": message,
        "action": prochaine_action(phases, allemand, statut_demande, depart),
        "annee_allemagne": _annee_allemagne(phases),
    }


def _annee_allemagne(phases: list[dict]) -> dict | None:
    """La phrase d'attente : « l'allemand démarre maintenant, le visa part dans
    X semaines ». Utile quand tout tient, rassurant quand le calendrier est long."""
    if not phases:
        return None
    langue = next((p for p in phases if p["cle"] == PHASE_ALLEMAND), None)
    visa = next((p for p in phases if p["cle"] == "rdv"), None)
    if langue is None or visa is None:
        return None
    return {"allemand_semaine": langue["reste_min"],
            "visa_semaine": visa["reste_min"],
            "texte": ("L'allemand commence maintenant ; la demande de rendez-vous part dans "
                      "%d semaines." % max(0, visa["reste_min"]))}


# ---------------------------------------------------------------------------
# 4. Lecture et écriture du cap choisi (dans les prefs du compte)
# ---------------------------------------------------------------------------
def lire_cap(utilisateur) -> dict:
    """Le cap enregistré pour ce compte : {depart: 'AAAA-MM-JJ', rdv: 12|...}."""
    try:
        brut = utilisateur.get_pref(CLE_PREFS, {}) or {}
    except Exception:                                    # pragma: no cover
        return {}
    return brut if isinstance(brut, dict) else {}


def ecrire_cap(utilisateur, depart_txt: str | None, rdv: float | None) -> None:
    """Enregistre le cap. Chaîne vide = on efface la date (retour au scénario)."""
    cap: dict = {}
    if depart_txt:
        cap["depart"] = depart_txt
    if rdv is not None:
        cap["rdv"] = rdv
    utilisateur.set_pref(CLE_PREFS, cap)


def depart_du_cap(utilisateur) -> date | None:
    brut = (lire_cap(utilisateur).get("depart") or "").strip()
    try:
        return date.fromisoformat(brut) if brut else None
    except ValueError:
        return None


def rdv_du_cap(utilisateur) -> float | None:
    valeur = lire_cap(utilisateur).get("rdv")
    try:
        return float(valeur) if valeur not in (None, "") else None
    except (TypeError, ValueError):
        return None


def scenarios_dates(aujourd_hui: date | None = None) -> list[dict]:
    """Les quatre scénarios, chacun avec sa date de départ concrète."""
    aujourd_hui = aujourd_hui or date.today()
    return [{**sc, "date_iso": (aujourd_hui + timedelta(weeks=sc["semaines"])).isoformat()}
            for sc in SCENARIOS]
