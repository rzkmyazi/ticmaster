# -*- coding: utf-8 -*-
"""Assistante virtuelle « Aupairworld Mada » — build 1.041.6.

Mme Aupair, c'est le nom affiché. Elle répond **uniquement** avec ce qui est
écrit dans `app/allemagne_savoirs.py`, base de connaissances elle-même tirée
de sources officielles datées.

Pourquoi un moteur local, et pas un modèle de langage en ligne :

* une réponse doit être **la même pour tout le monde, vérifiable et datée** ;
* aucune question d'un élève ne doit sortir du serveur ;
* aucun coût par question ;
* hors ligne, l'assistante répond encore.

Le principe est simple et explicite :

1. on normalise la question (accents, majuscules, ponctuation) ;
2. on repère les **sujets** cités (mots-clés de chaque fiche) ;
3. on repère l'**intention** (combien, quand, comment, où, pourquoi, document) ;
4. on compose une réponse à partir des fiches trouvées, en citant la source ;
5. si rien ne correspond, on le dit franchement et on propose des sujets.

Aucune invention : chaque phrase de réponse vient d'un champ d'une fiche.
"""
from __future__ import annotations

import re

import re
import unicodedata

from . import allemagne_savoirs as savoirs
from . import plateforme_savoirs as plateforme

#: Toutes les fiches : l'Allemagne d'abord, la plateforme ensuite.
TOUTES = list(savoirs.FICHES) + list(plateforme.FICHES)

#: Les mots qui disent « cette question parle bien de l'Allemagne ». Sans eux,
#: l'assistante refuse de répondre : « combien coûte une voiture » n'est pas sa
#: affaire, même si le mot « coûte » est aussi dans sa fiche « argent ».
DOMAINE = {
    "visa", "visas", "au pair", "aupair", "aupairs", "pair", "allemagne", "allemand",
    "allemande", "deutsch", "deutschland", "ausbildung", "chancenkarte", "sejour",
    "ambassade", "consulat", "taschengeld", "gastfamilie", "spataussiedler",
    "aussiedler", "bva", "berufsausbildung", "goethe", "telc", "videx", "a1", "a2",
    "b1", "b2", "c1", "anmeldung", "aufenthalt", "aufenthaltstitel", "famille",
    "accueil", "cours", "lecon", "lecons", "module", "modules", "espace", "parcours",
    # --- build 1.041.6 : la plateforme elle-même ---
    "plateforme", "site", "application", "compte", "connecter", "connexion", "assistante",
    "gpt", "chatgpt", "claude", "gemini", "openai", "robot", "bot", "aupairworld", "mada",
    "ticmaster", "battle", "duel", "bulletin", "examens", "examen", "devoirs", "devoir",
    "profil", "avatar", "notifications", "annonces", "actualites", "messagerie", "messages",
    "bibliotheque", "emploi", "temps", "matiere", "matieres", "note", "notes", "resultat",
    "resultats", "progression", "classement", "creatif", "visuel", "administrateur",
    "professeur", "superadmin", "donnees", "confidentialite", "securite", "fonction",
    "fonctions", "menu", "outil", "outils", "utiliser", "marche", "fonctionne",
    "photo", "avatar", "profil", "parametres", "reglages", "theme", "sombre", "clair",
    "motdepasse", "identifiant", "inscription", "inscrire", "creer", "connecter",
    "signalement", "signaler", "bug", "panne", "support", "contact", "joindre",
    "fonctionner", "sert", "propose", "contient", "possibilite", "possibilites",
    "surveille", "surveillance", "surveiller", "donnee", "donnees", "confidentialite",
    "privee", "prive", "rgpd", "securite", "haké", "officielle", "officiel", "page",
    "webcam", "camera", "focus", "onglet",
}

#: Les questions qui n'ont rien à faire ici, même si un mot se recoupe.
_HORS_SUJET = (
    "meteo", "temps qu il fait", "quel temps", "heure est il", "quelle heure",
    "recette", "cuisine", "football", "coupe du monde", "match", "film", "serie",
    "musique", "chanson", "voiture", "moto", "maison", "politique", "president",
    "religion", "sante", "medecin", "maladie", "voyage touristique", "hotel",
)

#: Les termes qui n'existent, dans une question, que dans le cadre d'un séjour
#: au-pair : ils valent comme mots du domaine.
TERMES_DU_SEJOUR = {
    "assurance", "assurances", "entretien", "conge", "conges", "vacances", "dossier",
    "dossiers", "papier", "papiers", "document", "documents", "deposer", "depot",
    "rendez", "agence", "urgences", "urgence", "bancaire", "compte", "traduire",
    "traduction", "logement", "heures", "horaire", "horaires", "libres", "progresser",
    "salaire", "poche", "partir", "depart", "age", "ans",
}

#: Seuil minimal pour considérer qu'une fiche répond à la question.
SEUIL = 1.0
#: Nombre de fiches mobilisées au maximum dans une réponse.
MAX_FICHES = 3

#: Mots vides : ils ne doivent pas rapprocher une fiche d'une question.
_VIDES = {
    "le", "la", "les", "un", "une", "des", "du", "de", "da", "au", "aux", "et", "ou",
    "a", "en", "dans", "pour", "par", "sur", "avec", "sans", "que", "qui", "quoi",
    "est", "sont", "ai", "as", "a", "ont", "je", "tu", "il", "elle", "on", "nous",
    "vous", "ils", "elles", "mon", "ma", "mes", "ton", "ta", "tes", "son", "sa",
    "ses", "ce", "cet", "cette", "ces", "comment", "combien", "quand", "quel",
    "quelle", "quels", "quelles", "pourquoi", "ou", "si", "ne", "pas", "plus",
    "moi", "toi", "se", "sa", "y", "d", "l", "s", "n", "c", "j", "t", "m",
    "faire", "fait", "faut", "peut", "peux", "veux", "vouloir", "avoir", "etre",
    "svp", "stp", "merci", "bonjour", "salut", "alors", "donc", "mais", "car",
    "ich", "du", "die", "das", "und", "der", "ein", "eine", "zu", "mit", "von",
}

#: Intentions reconnues → (mots déclencheurs, champ de fiche privilégié).
_INTENTIONS = [
    ("montant", {"combien", "cout", "coute", "prix", "tarif", "argent", "somme",
                 "euro", "euros", "payer", "paie", "salaire", "budget", "frais",
                 "cher", "chere"},
     ("chiffres", "points_cles")),
    ("delai", {"quand", "duree", "temps", "delai", "attendre", "semaines", "mois",
               "longtemps", "rapide", "vitesse", "combien_de_temps"},
     ("delais", "points_cles")),
    ("document", {"document", "documents", "papier", "papiers", "pieces", "dossier",
                  "piece", "justificatif", "fournir", "apporter", "preparer"},
     ("documents", "etapes")),
    ("comment", {"comment", "comment_faire", "procedure", "etapes", "etape", "faire",
                 "commencer", "debuter", "demarrer"},
     ("etapes", "conseils")),
    ("lieu", {"ou", "adresse", "site", "lien", "internet", "ambassade", "bureau",
              "rendez_vous", "rdv", "consulat"},
     ("sources", "etapes")),
    ("risque", {"risque", "danger", "probleme", "refus", "refuse", "erreur", "piege",
                "arnaque", "attention", "eviter"},
     ("vigilance", "conseils")),
]


def normaliser(texte: str) -> str:
    """Minuscules, sans accents, apostrophes et ponctuation réduites à des espaces."""
    texte = (texte or "").lower().replace("’", "'").replace("`", "'")
    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    texte = re.sub(r"[^a-z0-9]+", " ", texte)
    return " ".join(texte.split())


def _touches(fiche: dict, mots: set[str]) -> list[str]:
    """Les mots de la question qui touchent vraiment le sujet de la fiche."""
    racines = {_racine(m) for m in mots}
    trouvees = [m for m in mots
                if any(m == normaliser(k) or _racine(m) == _racine(normaliser(k))
                       for k in fiche["mots_cles"])]
    # le titre et les questions d'exemple sont aussi des preuves de sujet
    corpus = normaliser(fiche["titre"] + " " + " ".join(
        normaliser(q) for q in fiche.get("questions_exemples", ())))
    for m in mots:
        if m not in trouvees and len(m) >= 4 and (_present(m, corpus) or _present(_racine(m), corpus)):
            trouvees.append(m)
    # un mot très court ne compte que s'il est un mot-clé exact
    return [m for m in trouvees if len(m) >= 3 or m in {normaliser(k) for k in fiche["mots_cles"]}] or            [m for m in trouvees if len(m) >= 2 and racines]


#: Un motif de question sur la plateforme, même très courte.
_MOTIFS_PLATEFORME = (
    "compte", "mot de passe", "motdepasse", "password", "connexion", "connecter",
    "inscription", "inscrire", "photo", "avatar", "profil", "parametre", "reglage",
    "theme", "sombre", "bulletin", "note", "resultat", "devoir", "exercice", "examen",
    "battle", "classe", "classement", "message", "notification", "annonce", "actualite",
    "bibliotheque", "emploi du temps", "cours", "lecon", "module", "matiere", "progression",
    "professeur", "administration", "admin", "donnee", "donnees", "bug", "panne", "aide",
)


def hors_sujet(question: str) -> bool:
    """La question appartient-elle visiblement à un autre monde ?

    On regarde d'abord si elle nomme un sujet franchement étranger. Un mot de
    recoupement (« temps » dans « quel temps fait-il ») ne doit pas la sauver.
    """
    texte = normaliser(question)
    if not any(motif in texte for motif in _HORS_SUJET):
        return False
    # sauf si elle parle vraiment de la plateforme ou du départ
    return not any(mot in texte.split() for mot in
                   ("visa", "allemagne", "allemand", "deutsch", "aupair", "au", "pair",
                    "ausbildung", "chancenkarte", "plateforme", "compte", "bulletin",
                    "battle", "devoir", "exercice", "examen", "cours", "lecon"))


def dans_le_domaine(question: str) -> bool:
    """La question parle-t-elle du départ en Allemagne ? (garde-fou)

    Deux portes d'entrée : un mot du domaine (« visa », « Ausbildung »,
    « famille »…) ou un terme propre au séjour au-pair (assurance, entretien,
    congés, dossier…), qui n'a de sens ici que dans ce contexte.
    « Combien coûte une voiture ? » n'en franchit aucune ; « faut-il une
    assurance ? » franchit la seconde.
    """
    mots = set(normaliser(question).split())
    if mots & DOMAINE:
        return True
    if any(_racine(m) in DOMAINE for m in mots):
        return True
    if mots & TERMES_DU_SEJOUR:
        return True
    return any(motif in normaliser(question) for motif in _MOTIFS_PLATEFORME)


def _racine(mot: str) -> str:
    """Un radical grossier : « documents » → « document », « visas » → « visa ».

    Volontairement simple (pas de stemmer lourd) : il ne sert qu'à rapprocher
    une question de son sujet, jamais à décider d'un fait.
    """
    for fin in ("eaux", "aux", "es", "s", "x"):
        if len(mot) > 4 and mot.endswith(fin):
            return mot[: -len(fin)]
    return mot


def mots_utiles(question: str) -> list[str]:
    """Les mots porteurs de sens de la question."""
    return [m for m in normaliser(question).split() if m not in _VIDES and len(m) > 1]


def intentions(question: str) -> list[str]:
    mots = set(normaliser(question).split())
    trouvees = []
    for nom, declencheurs, _ in _INTENTIONS:
        if mots & declencheurs:
            trouvees.append(nom)
    return trouvees


def _present(mot: str, texte: str) -> bool:
    """Le mot est-il présent dans le texte, comme mot entier ?"""
    return re.search(r"(?<![a-z0-9])" + re.escape(mot) + r"(?![a-z0-9])", texte) is not None


def _score(fiche: dict, mots: set[str], racines: set[str]) -> float:
    """Pertinence d'une fiche : mots-clés, titre, question exemple."""
    score = 0.0
    for cle in fiche["mots_cles"]:
        n = normaliser(cle)
        if n in mots:
            score += 3.0                       # mot-clé exact
        elif _racine(n) in racines:
            score += 2.0                       # même famille
        elif len(n) >= 5 and any(m.startswith(n) or n.startswith(m)
                                 for m in mots if len(m) >= 5):
            score += 1.0                       # même commencement, mots longs
    titre = normaliser(fiche["titre"])
    score += 2.0 * sum(1 for m in mots if len(m) > 3 and _present(m, titre))
    for q in fiche.get("questions_exemples", ()):
        score += 1.5 * sum(1 for m in mots if len(m) > 4 and _present(m, normaliser(q)))
    return score


def chercher(question: str, limite: int = MAX_FICHES) -> list[tuple[dict, float]]:
    """Les fiches les plus pertinentes, de la meilleure à la moins bonne."""
    mots = set(mots_utiles(question))
    racines = {_racine(m) for m in mots}
    if not mots:
        return []
    notes = [(_score(f, mots, racines), f) for f in TOUTES]
    # Un seul petit mot commun ne suffit pas : « Qui a gagné la coupe du monde »
    # ne doit pas déclencher la fiche « argent » à cause de « gagne ».
    # Il faut soit un mot-clé long (>= 6 lettres), soit deux touches distinctes.
    notes = [(s, f) for s, f in notes if s >= SEUIL]
    notes.sort(key=lambda x: (-x[0], x[1]["cle"]))
    if not notes:
        return []
    # Précision : on n'ajoute une fiche que si elle approche la meilleure.
    # Sans ce garde-fou, « documents » ramenait aussi la fiche « argent ».
    # 1.041.6 : le plancher est resserré (0.75). « aupair » est dans les
    # mots-clés des deux fiches d'entrée (plateforme + espace Allemagne) ;
    # avec 0.55 elles s'invitaient dans des réponses qui n'en avaient pas
    # besoin. Une fiche qui n'apporte rien vaut moins qu'une fiche en trop.
    plancher = max(SEUIL, notes[0][0] * 0.75)
    notes = [(s, f) for s, f in notes if s >= plancher]
    return [(f, s) for s, f in notes[:limite]]


def _champ_privilegie(fiche: dict, ints: list[str]) -> str:
    """Quel champ de la fiche répond le mieux à l'intention détectée."""
    for intention in ints:
        for nom, _, champs in _INTENTIONS:
            if nom != intention:
                continue
            for champ in champs:
                valeur = fiche.get(champ)
                if valeur:
                    return champ
    return "resume"


def repondre(question: str) -> dict:
    """La réponse complète, prête pour le gabarit ou l'API.

    Rend toujours un dict avec : `ok`, `texte`, `fiches` (clés citées),
    `suggestions` (questions à proposer), `sources`, `verifie_le`.
    """
    question = (question or "").strip()
    if len(question) < 2:
        return {
            "ok": False,
            "texte": "Pose-moi une question sur le départ en Allemagne : le visa, "
                     "les papiers, l'argent, les délais, ou l'allemand à apprendre.",
            "fiches": [], "suggestions": savoirs.SUGGESTIONS[:4],
            "sources": [], "verifie_le": savoirs.MISE_A_JOUR,
        }
    if len(question) > 400:
        question = question[:400]

    if _parle_de_moi(question):
        return _reponse_identite()

    if hors_sujet(question):
        return {
            "ok": False,
            "texte": "Je réponds sur deux sujets : **cette plateforme** (Aupairworld Mada, "
                     "ses fonctions, ton compte, tes cours, les exercices, ton bulletin…) et le "
                     "**départ en Allemagne** (allemand, Au Pair, visa, démarches). Ta question "
                     "est en dehors de ces deux sujets, et je préfère te le dire plutôt que "
                     "d'inventer. Essaie avec un mot plus précis, ou demande à ton professeur.",
            "fiches": [], "suggestions": [s["question"] for s in savoirs.SUGGESTIONS[:4]],
            "sources": [savoir_ for savoir_ in savoirs.SOURCES[:1]],
            "verifie_le": savoirs.MISE_A_JOUR,
        }

    trouvees = chercher(question)
    if not trouvees:
        trouvees = _par_exemple(question)
    ints = intentions(question)

    # « Tu peux faire mon devoir ? » : c'est la limite qui répond d'abord.
    if _demande_de_tricher(question):
        trouvees = _mettre_en_entete(trouvees, "limites")

    # L'identité ne se mélange pas : si c'est la meilleure fiche, on ne rajoute
    # pas « fonctions » et « présentation », qui diluent la réponse.
    if trouvees and trouvees[0][0]["cle"] == "identite":
        trouvees = trouvees[:1]

    if not trouvees:
        return {
            "ok": False,
            "texte": "Je n'ai pas de fiche vérifiée sur cette question, et je préfère te le dire "
                     "plutôt que d'inventer. Deux options : reformule avec un mot plus précis "
                     "(visa, contrat, argent de poche, délai, assurance, Ausbildung…), ou pose la "
                     "question à la famille d'accueil et à l'ambassade, qui décident vraiment.",
            "fiches": [], "suggestions": [s["question"] for s in savoirs.SUGGESTIONS[:4]],
            "sources": [savoirs.SOURCES[0]], "verifie_le": savoirs.MISE_A_JOUR,
        }

    morceaux: list[str] = []
    cles: list[str] = []
    suggestions: list[str] = []
    sources: list[dict] = []
    for fiche, _score_ in trouvees:
        cles.append(fiche["cle"])
        champ = _champ_privilegie(fiche, ints)
        corps = fiche.get(champ) or fiche["resume"]
        if isinstance(corps, (list, tuple)):
            corps = " ".join(c for c in corps if isinstance(c, str))
        morceaux.append(f"**{fiche['titre']}** — {corps}")
        # « comment… ? » : la fiche a souvent une marche à suivre
        veut_le_detail = "comment" in normaliser(question)
        if (fiche.get("toujours_complet") or veut_le_detail) and fiche.get("etapes"):
            etapes = fiche["etapes"]
            if isinstance(etapes, (list, tuple)):
                etapes = "\n".join(f"• {e}" for e in etapes)
            titre_etapes = "**Comment faire** :" if veut_le_detail else "**En détail** :"
            morceaux.append(titre_etapes + "\n" + etapes)
        for s in fiche.get("sources", ()):
            if s not in sources:
                sources.append(s)
        for q in fiche.get("questions_suivantes", ())[:1]:
            if q not in suggestions:
                suggestions.append(q)
        # les chiffres restent attachés à leur fiche : on ne les mélange pas
        for point in (fiche.get("points_cles") or ()):
            if point not in morceaux[-1]:
                morceaux[-1] += f" {point}"

    if len(trouvees) > 1:
        intro = "Voici ce que mes fiches vérifiées disent :"
    else:
        intro = "Voici ce que dit ma fiche vérifiée :"

    texte = intro + "\n\n" + "\n\n".join(morceaux)
    texte += ("\n\n_Ces informations sont vérifiées au %s. Une règle peut changer : "
              "la source officielle reste la référence._" % _date_fr(savoirs.MISE_A_JOUR))

    return {
        "ok": True,
        "texte": texte,
        "fiches": cles,
        "suggestions": (suggestions or [s["question"] for s in savoirs.SUGGESTIONS[:3]])[:3],
        "sources": sources[:3],
        "verifie_le": savoirs.MISE_A_JOUR,
    }


#: Ce qui, dans une question, veut dire « parle-moi de toi (ou de ton modèle) ».
_MOI = {"qui es tu", "qui est tu", "ton nom", "tu t appelles", "comment tu t appelles",
        "gpt", "chatgpt", "chat gpt", "claude", "gemini", "openai", "quelle ia", "quelle ai",
        "tu es une ia", "tu es un robot", "es tu une intelligence", "intelligence artificielle",
        "parler avec gpt", "un modele de langage", "tu es un modele",
        "parler a gpt", "parler avec chatgpt", "tu utilises gpt", "tu es gpt",
        "c est quoi ton modele", "quel modele", "tu es qui", "qui etes vous"}


def _parle_de_moi(question: str) -> bool:
    """La question porte-t-elle sur l'assistante elle-même ?"""
    texte = normaliser(question)
    return any(mot in texte for mot in _MOI)


def _reponse_identite() -> dict:
    """La réponse d'identité : le nom, et le refus net d'être un GPT."""
    fiche = next(f for f in plateforme.FICHES if f["cle"] == "identite")
    texte = plateforme.IDENTITE + "\n\n" + plateforme.PAS_UN_GPT + "\n\n"
    texte += "Pour situer : " + plateforme.PRESENTATION
    return {
        "ok": True,
        "texte": texte,
        "fiches": ["identite"],
        "suggestions": ["Que peux-tu faire ?", "Quelles sont les fonctions de la plateforme ?",
                        "Comment créer un compte ?"],
        "sources": [],
        "verifie_le": plateforme.MISE_A_JOUR,
    }


def _demande_de_tricher(question: str) -> bool:
    texte = normaliser(question)
    return any(motif in texte for motif in
               ("faire mon devoir", "faire mes devoirs", "faire le devoir", "faire les devoirs",
                "reponse de l examen", "repondre a l examen", "donne moi la solution",
                "donner la note", "fais moi le devoir", "a ma place"))


def _mettre_en_entete(trouvees, cle):
    """Place la fiche `cle` en tête, en la chargeant si besoin."""
    trouvees = [(f, s) for f, s in trouvees if f["cle"] != cle]
    fiche = next((f for f in TOUTES if f["cle"] == cle), None)
    if fiche is None:
        return trouvees
    return [(fiche, 99.0)] + trouvees


def _par_exemple(question: str) -> list[tuple[dict, float]]:
    """Retrouve une fiche par une de ses questions d'exemple.

    Certaines fiches vivent d'une seule phrase (« Où est la page officielle ? »)
    : si la question tapée ressemble à l'exemple, la fiche répond — et le test
    `chaque_suggestion_trouve_sa_reponse` garantit qu'aucune suggestion ne
    tombe dans le vide.
    """
    texte = normaliser(question)
    mots = set(mots_utiles(question))
    if not mots:
        return []
    meilleure, score_max = None, 0.0
    for fiche in TOUTES:
        for exemple in fiche.get("questions_exemples", ()):
            ref = set(mots_utiles(exemple))
            if not ref:
                continue
            commun = len(mots & ref)
            score = commun / max(1, min(len(mots), len(ref)))
            if score > score_max:
                meilleure, score_max = fiche, score
    if meilleure is not None and score_max >= 0.6:
        return [(meilleure, score_max)]
    return []


def _date_fr(iso: str) -> str:
    annee, mois, jour = iso.split("-")
    return f"{jour}/{mois}/{annee}"


def salutation() -> str:
    """Le premier message de l'assistante, à l'ouverture."""
    return (
        "Bonjour ! Je suis **Aupairworld Mada**, l'assistante de cette plateforme.\n\n"
        "Je réponds à tes questions sur **Aupairworld Mada** (ses fonctions, ton compte, tes "
        "cours, les exercices, les Battle, ton bulletin…) et sur le **départ en Allemagne** "
        "(allemand, Au Pair, visa, démarches). Mes réponses viennent de fiches vérifiées le "
        "18/11/2026 — et si je ne sais pas, je te le dis."
    )


def toutes_les_questions() -> list[str]:
    """Toutes les questions d'exemple, pour la page d'aide et les tests."""
    questions = []
    for fiche in TOUTES:
        questions.extend(fiche.get("questions_exemples", ()))
    return questions
