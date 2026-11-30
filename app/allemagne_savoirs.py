# -*- coding: utf-8 -*-
"""Base de connaissances de l'assistante « Aller en Allemagne » — build 1.041.6.

**Une fiche = une question qu'un candidat se pose vraiment + la réponse
vérifiée + sa source.** Rien d'autre. Si une information n'est pas vérifiée,
elle n'est pas ici — et l'assistante dit qu'elle ne la connaît pas.

Règles de rédaction :

* chaque chiffre vient d'une source officielle, citée dans `sources` ;
* on ne promet aucun délai garanti (l'ambassade décide) ;
* on distingue toujours « ce qui est écrit » et « ce qui se passe en pratique » ;
* la date de vérification est en tête de fichier et affichée dans l'interface.

Sources relues le 17-18 novembre 2026 :
ambassade d'Allemagne à Antananarivo (fiches visa au-pair 10/2026, visa
Berufsausbildung, visa et entrée), Bundesagentur für Arbeit (Au-pair,
Chancenkarte), Auswärtiges Amt, Bundesverwaltungsamt (Spätaussiedler),
BAMF / make-it-in-germany.

⚠️ Les fiches « spätaussiedler » et « formation » ont été ajoutées après
recherche en ligne le 18/11/2026 : elles citent leurs pages, mais deux points
restent à confirmer auprès de l'ambassade (voir `vigilance`).
"""
from __future__ import annotations

#: Date de la dernière relecture des fiches.
MISE_A_JOUR = "2026-11-18"

#: Le message d'accueil de l'assistante.
ACCUEIL = (
    "Bonjour ! Moi, c'est **Aupair**, l'assistante de l'espace Aller en Allemagne. "
    "Je réponds avec des fiches vérifiées le 18/11/2026 — pas avec des suppositions.\n\n"
    "Pose-moi ta question sur le visa, les papiers, l'argent, les délais, la famille "
    "d'accueil ou l'allemand. Si je ne sais pas, je te le dirai."
)

#: Les questions proposées à l'ouverture (elles doivent toutes trouver réponse).
SUGGESTIONS = [
    {"question": "Quelles sont les fonctions de la plateforme ?",
     "cle": "fonctions"},
    {"question": "Comment voir mon bulletin ?",
     "cle": "resultats"},
    {"question": "Quels documents faut-il pour le visa au-pair ?",
     "cle": "dossier"},
    {"question": "Combien gagne un au-pair en Allemagne ?",
     "cle": "argent"},
    {"question": "Combien de temps prend le visa ?",
     "cle": "delais"},
    {"question": "Qui es-tu ?",
     "cle": "identite"},
    {"question": "Quel niveau d'allemand faut-il ?",
     "cle": "allemand"},
    {"question": "Puis-je faire une Ausbildung en Allemagne ?",
     "cle": "formation"},
    {"question": "Qu'est-ce que la Chancenkarte ?",
     "cle": "chancenkarte"},
]

#: Les sources officielles citées par les fiches.
SOURCES = [
    {"nom": "Ambassade d'Allemagne à Antananarivo — visa au-pair",
     "url": "https://antananarivo.diplo.de/mg-de/service/05-visaeinreise/2751310-2751310"},
    {"nom": "Ambassade d'Allemagne à Antananarivo — visa et entrée",
     "url": "https://antananarivo.diplo.de/mg-de/service/05-visaeinreise/1005428-1005428"},
    {"nom": "Ambassade d'Allemagne à Antananarivo — visa Berufsausbildung",
     "url": "https://antananarivo.diplo.de/mg-de/service/05-visaeinreise/2743644-2743644"},
    {"nom": "Bundesagentur für Arbeit — Au-pair",
     "url": "https://www.arbeitsagentur.de/unternehmen/arbeitskraefte/au-pair"},
    {"nom": "Bundesagentur für Arbeit — Chancenkarte",
     "url": "https://www.arbeitsagentur.de/vor-ort/zav/working-and-living-in-germany"},
    {"nom": "Make it in Germany — portail officiel du gouvernement fédéral",
     "url": "https://www.make-it-in-germany.com/fr/"},
    {"nom": "Bundesverwaltungsamt — Aufnahmeverfahren Spätaussiedler",
     "url": "https://www.bva.bund.de/DE/Services/Buerger/Migration-Integration/Spaetaussiedler"},
]

_SOURCE_PAR_NOM = {s["nom"]: s for s in SOURCES}


def _src(*noms: str) -> list[dict]:
    """Raccourci : les sources citées par leur nom exact."""
    return [_SOURCE_PAR_NOM[n] for n in noms]


#: Les fiches. Chaque clé est stable : elle sert au test et à la traçabilité.
FICHES = [
    # ------------------------------------------------------------------ visa
    {
        "cle": "visa",
        "titre": "Le visa au-pair, en résumé",
        "mots_cles": ["visa", "visa au pair", "visa aupair", "type d visa", "titre de sejour",
                      "entrer", "entree", "sejour", "long sejour", "age", "ans", "partir",
                      "conditions", "condition", "eligible", "eligibilite", "limite"],
        "resume": "Le visa au-pair est un visa national de longue durée (type D). Il se demande "
                  "**avant** le départ, à l'ambassade d'Allemagne à Antananarivo, pour un séjour "
                  "de 6 à 12 mois.",
        "points_cles": ["Âge : **18 à 26 ans** au moment du dépôt de la demande (moins de 27 ans).",
                        "Frais : 75 €, en espèces, en ariary, montant exact.",
                        "Traitement : 8 à 12 semaines après le dépôt."],
        "etapes": "Le dépôt se fait en personne, sur rendez-vous : formulaire VIDEX signé, photo "
                  "biométrique, passeport, contrat au-pair en allemand signé par la famille, "
                  "questionnaire de l'Agence fédérale pour l'emploi, attestation de domicile, CV, "
                  "lettre de motivation, diplôme du baccalauréat, justificatif d'allemand A1 et "
                  "attestation d'assurance au-pair. La page « Visa & démarches » de l'espace donne "
                  "la liste complète des 15 pièces, à cocher une par une.",
        "documents": "Les 15 pièces du dossier, dans l'ordre officiel : VIDEX, photo 45×35 mm, "
                     "passeport (3 pages vierges, validité + 3 mois), contrat en allemand, "
                     "questionnaire Au-pair de la famille, attestation de domicile de moins de "
                     "6 mois, CV, lettre de motivation, diplôme de fin d'études secondaires, "
                     "justificatif A1, assurance au-pair, fiche d'information de l'Agence fédérale, "
                     "copies des pièces d'identité des parents (si pas d'agence RAL), justificatif "
                     "de résidence habituelle (si pas de nationalité malgache ou mauricienne), "
                     "et les 75 € de frais.",
        "delais": "Le traitement prend **8 à 12 semaines** après le dépôt. Le rendez-vous, lui, "
                  "dépend de la liste d'attente : c'est le vrai goulot d'étranglement du départ.",
        "vigilance": ["On dépose au plus tôt 6 mois avant l'entrée prévue.",
                      "On n'achète pas de billet d'avion avant d'avoir le visa.",
                      "Tout document qui n'est ni allemand, ni anglais, ni français doit être "
                      "traduit en allemand.",
                      "Aucune agrafe : les pièces doivent pouvoir être retirées une par une."],
        "conseils": ["Vérifie ton âge le jour du dépôt, pas le jour du départ.",
                     "Un visa de court séjour ne permet pas de commencer : il faut le titre de séjour."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair",
                        "Bundesagentur für Arbeit — Au-pair"),
        "questions_exemples": ["Quels documents faut-il pour le visa au-pair ?",
                               "Combien coûte le visa ?",
                               "Quel âge faut-il pour être au-pair ?"],
        "questions_suivantes": ["Quels documents faut-il pour le visa au-pair ?",
                                "Combien de temps prend le visa ?",
                                "Quel niveau d'allemand faut-il ?"],
    },
    {
        "cle": "dossier",
        "titre": "Le dossier de visa, pièce par pièce",
        "mots_cles": ["document", "documents", "papier", "papiers", "piece", "pieces", "dossier",
                      "justificatif", "fournir", "apporter", "liste", "videx", "photo",
                      "passeport", "questionnaire", "traduction"],
        "resume": "Quinze pièces, en original, dans l'ordre de la fiche consulaire, sans agrafe. "
                  "La page « Visa & démarches » les affiche avec une case à cocher pour chacune.",
        "points_cles": ["Photo biométrique 45 × 35 mm, fond blanc, moins de 6 mois.",
                        "Passeport : 3 pages vierges, validité au moins 3 mois après le visa.",
                        "Attestation de domicile de la famille : moins de 6 mois."],
        "etapes": "1) VIDEX imprimé et signé. 2) Photo. 3) Passeport + copie. 4) Contrat au-pair en "
                  "allemand. 5) Questionnaire Au-pair signé par la famille. 6) Attestation de "
                  "domicile. 7) CV. 8) Lettre de motivation. 9) Diplôme du bac. 10) Justificatif "
                  "A1. 11) Assurance au-pair. 12) Fiche d'information de l'Agence fédérale. "
                  "13) Copies des identités des parents si la famille n'a pas d'agence RAL. "
                  "14) Justificatif de résidence habituelle si tu n'as pas la nationalité malgache "
                  "ou mauricienne. 15) Les 75 € en espèces.",
        "vigilance": ["Un certificat d'allemand trop ancien peut être refusé : passe-le peu avant "
                      "le dépôt.",
                      "L'assurance doit être une assurance « au-pair » : une assurance voyage ne "
                      "suffit pas.",
                      "Un dossier incomplet retarde la procédure et peut provoquer un refus."],
        "conseils": ["Classe les pièces dans l'ordre de la liste : le jour du dépôt, ça compte.",
                     "Fais deux copies de tout et garde-les chez toi, pas dans le dossier remis."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair"),
        "questions_exemples": ["Quels papiers faut-il préparer ?",
                               "Quelle photo faut-il pour le visa ?",
                               "Faut-il traduire les documents ?"],
        "questions_suivantes": ["Faut-il une assurance ?",
                                "Combien coûte le visa ?"],
    },
    # ---------------------------------------------------------------- argent
    {
        "cle": "argent",
        "titre": "Combien gagne un au-pair",
        "mots_cles": ["argent", "poche", "taschengeld", "salaire", "gagner", "gagne", "combien",
                      "remuneration", "paye", "paie", "cout", "coute", "prix", "budget", "euro",
                      "euros", "cours", "allemand cours"],
        "resume": "L'argent de poche minimum est de **280 € par mois**. En pratique, les familles "
                  "versent plutôt 300 à 350 €.",
        "points_cles": ["La famille paie **70 €/mois** pour ton cours d'allemand (au moins 840 € sur 12 mois).",
                        "Elle paie aussi les trajets vers le cours.",
                        "Chambre, repas et assurance sont fournis en plus."],
        "chiffres": ["280 €/mois minimum légal d'argent de poche.",
                     "70 €/mois de participation au cours d'allemand.",
                     "En pratique : 300 à 350 € d'argent de poche."],
        "conseils": ["L'argent de poche n'est pas un salaire : ni impôts, ni cotisations.",
                     "Il n'est jamais réduit si les heures baissent : c'est un minimum."],
        "vigilance": ["Vérifie que le montant figure dans le contrat, en allemand.",
                      "Prévois un compte bancaire allemand pour le recevoir."],
        "sources": _src("Bundesagentur für Arbeit — Au-pair"),
        "questions_exemples": ["Combien gagne un au-pair en Allemagne ?",
                               "Qui paie le cours d'allemand ?",
                               "Est-ce que le logement est payé ?"],
        "questions_suivantes": ["Combien d'heures par semaine ?",
                                "Faut-il une assurance ?"],
    },
    {
        "cle": "quotidien",
        "titre": "Les horaires, les jours libres et les congés",
        "mots_cles": ["heure", "heures", "horaire", "horaires", "travail", "travailler", "jour",
                      "jours", "libre", "conges", "vacances", "repos", "dimanche", "semaine",
                      "temps", "charge"],
        "resume": "Un au-pair travaille **30 heures par semaine**, 6 heures par jour au maximum.",
        "points_cles": ["1,5 jour libre par semaine, dont un dimanche au moins une fois par mois.",
                        "4 semaines de congés payés pour un séjour de 12 mois.",
                        "Les tâches restent familiales : garde des enfants et tâches légères."],
        "vigilance": ["Si les heures dépassent régulièrement, parle à la famille, puis à l'agence.",
                      "Un au-pair n'est ni une employée de maison, ni une nounou à plein temps."],
        "conseils": ["Écris un planning de la semaine avec la famille dès le premier jour.",
                     "Note les heures réellement faites, baby-sitting du soir compris."],
        "sources": _src("Bundesagentur für Arbeit — Au-pair"),
        "questions_exemples": ["Combien d'heures travaille un au-pair ?",
                               "Ai-je des jours libres ?",
                               "Combien de congés ai-je ?"],
        "questions_suivantes": ["Combien gagne un au-pair en Allemagne ?",
                                "Que se passe-t-il en cas de problème ?"],
    },
    {
        "cle": "assurance",
        "titre": "L'assurance au-pair",
        "mots_cles": ["assurance", "sante", "maladie", "accident", "medical", "soins", "couverture",
                      "assureur", "grossesse", "responsabilite"],
        "resume": "La famille souscrit une assurance **au-pair** qui couvre la maladie, les "
                  "accidents, la grossesse et l'accouchement. Une assurance voyage ne suffit pas.",
        "points_cles": ["C'est la famille qui la souscrit.",
                        "Elle doit couvrir toute la durée du séjour.",
                        "L'attestation doit être jointe au dossier de visa."],
        "etapes": "Demande l'attestation à la famille avant de constituer le dossier, vérifie "
                  "qu'elle couvre toute la durée, puis joins-la à ton dossier. Garde une copie "
                  "papier et une copie sur ton téléphone.",
        "vigilance": ["Une assurance de courte durée est refusée pour un séjour au-pair.",
                      "La couverture doit commencer le jour de l'arrivée ou la veille."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair"),
        "questions_exemples": ["Faut-il une assurance ?",
                               "Qui paie l'assurance maladie ?",
                               "Une assurance voyage suffit-elle ?"],
        "questions_suivantes": ["Quels documents faut-il pour le visa au-pair ?"],
    },
    # ---------------------------------------------------------------- délais
    {
        "cle": "delais",
        "titre": "Les délais : combien de temps ça prend",
        "mots_cles": ["delai", "delais", "duree", "attendre", "attente", "duree", "semaine",
                      "semaines", "mois", "longtemps", "rapide", "rendez-vous", "liste",
                      "traitement", "quand"],
        "resume": "Deux délais différents : **8 à 12 semaines** de traitement après le dépôt, et "
                  "une attente pour obtenir le rendez-vous, souvent bien plus longue.",
        "points_cles": ["Traitement : 8 à 12 semaines après le dépôt du dossier.",
                        "Dépôt possible au plus tôt 6 mois avant l'entrée prévue.",
                        "Le rendez-vous se prend sur liste d'attente : à réserver très tôt."],
        "vigilance": ["L'ambassade ne répond pas aux demandes d'avancement pendant le traitement.",
                      "Une pièce manquante donne quelques jours pour compléter, sinon le dossier "
                      "risque le refus."],
        "conseils": ["Pars de la date de départ et remonte le calendrier : la page « Visa & "
                     "démarches » le fait pour toi.",
                     "Préviens la famille de tes dates réelles : beaucoup acceptent un départ décalé."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair",
                        "Ambassade d'Allemagne à Antananarivo — visa et entrée"),
        "questions_exemples": ["Combien de temps prend le visa ?",
                               "Quand faut-il déposer le dossier ?",
                               "Le rendez-vous est-il long à obtenir ?"],
        "questions_suivantes": ["Quels documents faut-il pour le visa au-pair ?",
                                "Que faire pendant l'attente ?"],
    },
    # --------------------------------------------------------------- langue
    {
        "cle": "allemand",
        "titre": "Quel allemand faut-il, et comment l'avoir",
        "mots_cles": ["allemand", "langue", "niveau", "a1", "a2", "b1", "b2", "goethe", "telc",
                      "osd", "certificat", "examen", "apprendre", "parler", "cours", "lecons"],
        "resume": "Le niveau **A1 minimum** est exigé pour le visa au-pair : un certificat Goethe, "
                  "telc ou ÖSD, et un échange oral à l'entretien.",
        "points_cles": ["A1 pour le visa au-pair ; B1 pour une Ausbildung de 2 ans et plus.",
                        "Le parcours de l'espace va de A1 à B2, plus 9 modules spécial au-pair.",
                        "Un certificat ancien peut être refusé : passe-le peu avant le dépôt."],
        "etapes": "Commence par le niveau A1 du parcours (51 leçons), passe les évaluations, puis "
                  "présente l'examen dans un centre reconnu. Entraîne-toi à l'oral : l'ambassade "
                  "vérifie le niveau en entretien, pas seulement sur papier.",
        "conseils": ["Parle à voix haute tous les jours, même 10 minutes.",
                     "Les 9 modules « Au Pair » servent directement à l'entretien : présentation, "
                     "consignes des parents, questions de la famille."],
        "vigilance": ["Les tests passés en ligne ne sont pas acceptés comme certificat.",
                      "Le tarif de l'examen dépend du centre : demande-le au Goethe-Institut ou à "
                      "l'ambassade, il n'est pas publié pour Madagascar."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair",
                        "Ambassade d'Allemagne à Antananarivo — visa Berufsausbildung"),
        "questions_exemples": ["Quel niveau d'allemand faut-il ?",
                               "Faut-il un certificat pour le visa ?",
                               "Comment apprendre l'allemand rapidement ?"],
        "questions_suivantes": ["Combien de temps prend le visa ?",
                                "Puis-je faire une Ausbildung en Allemagne ?"],
    },
    # --------------------------------------------------------------- famille
    {
        "cle": "famille",
        "titre": "Trouver une famille d'accueil",
        "mots_cles": ["famille", "accueil", "gastfamilie", "trouver", "chercher", "agence",
                      "contrat", "entretien", "enfants", "parent", "parents", "ral", "profil"],
        "resume": "La famille doit parler allemand à la maison et avoir au moins un enfant de moins "
                  "de 18 ans. Le contrat modèle vient de l'Agence fédérale pour l'emploi.",
        "points_cles": ["L'allemand doit être la langue maternelle d'au moins un parent.",
                        "Aucun lien de parenté entre l'au-pair et la famille.",
                        "Une agence labellisée RAL allège le dossier (pas de copies d'identité)."],
        "etapes": "Prépare un profil honnête (âge, langue, expérience avec les enfants, dates), "
                  "échange en vidéo avec les parents puis avec les enfants, pose les questions qui "
                  "fâchent (horaires réels, école, devoirs, jours libres, cours d'allemand), puis "
                  "signe le contrat modèle en allemand.",
        "vigilance": ["Un entretien vidéo réussi ne remplace pas le contrat signé.",
                      "Le contrat doit préciser l'argent de poche, les horaires, l'assurance et les "
                      "congés.",
                      "Méfie-toi des familles qui refusent le contrat officiel."],
        "conseils": ["Prépare 5 questions à poser : sans elles, tu signeras à l'aveugle.",
                     "Les modules aup-07 et aup-08 préparent exactement ces échanges."],
        "sources": _src("Bundesagentur für Arbeit — Au-pair",
                        "Ambassade d'Allemagne à Antananarivo — visa au-pair"),
        "questions_exemples": ["Comment trouver une famille d'accueil ?",
                               "Quelles conditions doit remplir la famille ?",
                               "Faut-il passer par une agence ?"],
        "questions_suivantes": ["Que dire à l'entretien avec la famille ?",
                                "Quelles sont les questions fréquentes à l'entretien ?"],
    },
    {
        "cle": "entretien",
        "titre": "L'entretien et les questions qu'on te posera",
        "mots_cles": ["entretien", "questions", "question", "reponse", "repondre", "oral",
                      "simulation", "presenter", "presentation", "motivation", "interview"],
        "resume": "L'entretien se fait en allemand, à l'ambassade. Six questions reviennent "
                  "toujours ; la page « Visa & démarches » donne une réponse type pour chacune.",
        "points_cles": ["Pourquoi l'Allemagne et pourquoi au-pair.",
                        "Ce que tu feras avec les enfants, concrètement.",
                        "Combien d'heures par semaine, et que faire en cas de problème."],
        "etapes": "Prépare une présentation de 30 secondes (aup-01), une expérience réelle avec des "
                  "enfants (aup-02), tes qualités et motivations (aup-03), puis rejoue les "
                  "questions d'entretien (aup-07, aup-08, aup-09).",
        "conseils": ["Réponds court et vrai : l'ambassade évalue ton niveau réel, pas ta grammaire.",
                     "Entraîne-toi avec les phrases de la bibliothèque, à voix haute."],
        "vigilance": ["Apprendre une réponse par cœur s'entend tout de suite.",
                      "Ne promets pas de choses que le contrat ne prévoit pas."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa au-pair"),
        "questions_exemples": ["Quelles questions pose l'ambassade ?",
                               "Comment préparer mon entretien ?",
                               "Que dire pendant l'entretien ?"],
        "questions_suivantes": ["Quel niveau d'allemand faut-il ?"],
    },
    # ------------------------------------------------------------- problèmes
    {
        "cle": "probleme",
        "titre": "Si quelque chose ne va pas, sur place",
        "mots_cles": ["probleme", "problemes", "conflit", "danger", "aide", "aider", "appeler",
                      "urgent", "police", "secours", "consulat", "changer", "quitter", "abandon",
                      "isolement", "arnaque", "abuser"],
        "resume": "Parle d'abord à la famille, avec des faits et des dates. Ensuite l'agence, puis "
                  "l'Agence fédérale pour l'emploi, puis les secours si c'est urgent.",
        "points_cles": ["Police : 110. Secours : 112.",
                        "L'Agence fédérale pour l'emploi répond aux au-pairs.",
                        "Un changement de famille est possible, avec l'accord des autorités."],
        "etapes": "1) Parler à la famille avec des faits et des dates. 2) Écrire à l'agence si tu "
                  "es passé par une agence RAL. 3) Contacter l'Agence fédérale pour l'emploi. "
                  "4) En cas de danger, appeler la police (110) ou les secours (112). 5) Prévenir "
                  "le consulat, dont les coordonnées doivent être dans ton téléphone dès l'arrivée.",
        "vigilance": ["Garde une copie de tes documents hors de la maison (téléphone, courriel).",
                      "Ne quitte pas la famille sans prévenir les autorités : tu perdrais ton titre "
                      "de séjour."],
        "sources": _src("Bundesagentur für Arbeit — Au-pair"),
        "questions_exemples": ["Que faire en cas de problème avec la famille ?",
                               "Qui appeler en cas d'urgence ?",
                               "Puis-je changer de famille ?"],
        "questions_suivantes": ["Combien d'heures travaille un au-pair ?"],
    },
    # -------------------------------------------------------------- arrivée
    {
        "cle": "arrivee",
        "titre": "Les premiers jours en Allemagne",
        "mots_cles": ["arrivee", "arriver", "premier", "premiers", "jours", "mairie", "anmeldung",
                      "bureau", "etrangers", "carte", "sejour", "titre", "compte", "bancaire",
                      "inscription", "enregistrer"],
        "resume": "Trois formalités dans les premiers jours : l'enregistrement en mairie "
                  "(Anmeldung), le rendez-vous à l'office des étrangers, et l'inscription au cours "
                  "d'allemand.",
        "points_cles": ["S'enregistrer en mairie dans les jours qui suivent l'arrivée.",
                        "Demander la carte de séjour avant l'expiration du visa.",
                        "Ouvrir un compte bancaire allemand pour l'argent de poche."],
        "etapes": "Anmeldung au Bürgeramt, puis rendez-vous à l'Ausländerbehörde avec le contrat et "
                  "l'assurance, inscription au cours d'allemand (l'attestation revient à la famille), "
                  "et ouverture d'un compte bancaire allemand.",
        "vigilance": ["Un visa de court séjour ne permet pas de commencer : il faut le titre de séjour.",
                      "La famille paie les trajets vers le cours : rappelle-le gentiment si besoin."],
        "sources": _src("Bundesagentur für Arbeit — Au-pair"),
        "questions_exemples": ["Que faire en arrivant en Allemagne ?",
                               "Faut-il une carte de séjour ?",
                               "Comment ouvrir un compte bancaire ?"],
        "questions_suivantes": ["Que faire en cas de problème avec la famille ?"],
    },
    # ------------------------------------------------------------ formation
    {
        "cle": "formation",
        "titre": "L'Ausbildung (formation professionnelle)",
        "mots_cles": ["ausbildung", "formation", "apprentissage", "professionnelle", "metier",
                      "diplome", "berufsausbildung", "contrat", "b1", "aprentissage"],
        "resume": "L'Ausbildung est une formation en entreprise de 2 à 3 ans et demi, payée. Elle "
                  "demande un contrat avec une entreprise allemande et un niveau de langue plus "
                  "élevé que le Au Pair.",
        "points_cles": ["**B1** pour une formation de 2 ans et plus ; B2 pour la santé.",
                        "A2 (ou A1 + attestation de l'employeur) pour une formation de moins de 2 ans.",
                        "Le certificat de langue ne doit pas avoir plus d'un an.",
                        "Frais de visa : 75 €, en espèces, en ariary."],
        "etapes": "Trouve un contrat d'Ausbildung (Ausbildungsvertrag) avec une entreprise "
                  "formatrice, prépare ton diplôme du bac et tes justificatifs, passe un certificat "
                  "de langue reconnu, puis dépose le visa « Berufsausbildung » à l'ambassade avec "
                  "un acte de naissance original.",
        "vigilance": ["L'accord de l'Agence fédérale pour l'emploi est généralement nécessaire : "
                      "il est demandé dans le cadre du visa.",
                      "Un employeur peut demander une pré-approbation pour accélérer le dossier.",
                      "Sans contrat, pas de visa Ausbildung."],
        "conseils": ["Vise les métiers en pénurie : artisanat technique, santé, informatique.",
                     "Ton allemand doit être meilleur que pour le Au Pair : c'est le vrai frein."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa Berufsausbildung",
                        "Make it in Germany — portail officiel du gouvernement fédéral"),
        "questions_exemples": ["Puis-je faire une Ausbildung en Allemagne ?",
                               "Quel niveau d'allemand pour une Ausbildung ?",
                               "Quel visa pour une formation professionnelle ?"],
        "questions_suivantes": ["Quel niveau d'allemand faut-il ?",
                                "Qu'est-ce que la Chancenkarte ?"],
    },
    # ---------------------------------------------------------- chancenkarte
    {
        "cle": "chancenkarte",
        "titre": "La Chancenkarte (carte d'opportunité)",
        "mots_cles": ["chancenkarte", "opportunity", "carte", "opportunite", "points", "chercheur",
                      "emploi", "travail", "trouver", "qualifie", "fachkraft", "recherche"],
        "resume": "La Chancenkarte permet de venir chercher un emploi qualifié en Allemagne, sans "
                  "offre déjà signée, pendant **12 mois maximum**.",
        "points_cles": ["Deux voies : qualification reconnue, ou **6 points minimum**.",
                        "Allemand A1 **ou** anglais B2 au minimum.",
                        "Preuve de ressources : **1 091 €/mois** en 2026 (13 092 € pour 12 mois).",
                        "Pendant la recherche : 20 h/semaine de travail autorisées."],
        "etapes": "Vérifie que ta qualification est reconnue (diplôme ou formation de 2 ans "
                  "minimum), calcule tes points, prépare la preuve de ressources (compte bloqué ou "
                  "engagement d'un garant), puis dépose le visa à l'ambassade.",
        "vigilance": ["Les points ne se devinent pas : ils se calculent sur des critères écrits.",
                      "La Chancenkarte ne mène pas automatiquement à un emploi : c'est un temps de "
                      "recherche, pas une promesse.",
                      "Le montant de 1 091 €/mois est une référence 2026 : vérifie avant de déposer."],
        "sources": _src("Bundesagentur für Arbeit — Chancenkarte",
                        "Make it in Germany — portail officiel du gouvernement fédéral"),
        "questions_exemples": ["Qu'est-ce que la Chancenkarte ?",
                               "Combien d'argent pour la Chancenkarte ?",
                               "Combien de points faut-il pour la Chancenkarte ?"],
        "questions_suivantes": ["Puis-je faire une Ausbildung en Allemagne ?",
                                "Quel niveau d'allemand faut-il ?"],
    },
    # ------------------------------------------------------- spätaussiedler
    {
        "cle": "spataussiedler",
        "titre": "Le statut de Spätaussiedler (ascendance allemande)",
        "mots_cles": ["spataussiedler", "aussiedler", "ascendance", "allemand", "origine",
                      "ancetre", "ancetres", "volksdeutsch", "nationalite", "bva", "aufnahme",
                      "rapatriement", "sang"],
        "resume": "Le statut de Spätaussiedler concerne les personnes d'ascendance allemande nées "
                  "**avant le 1er janvier 1993** dans les territoires d'origine définis par la loi. "
                  "Madagascar n'en fait pas partie.",
        "points_cles": ["Naissance avant le 01/01/1993 exigée.",
                        "Résidence continue dans l'ancienne URSS ou les territoires listés par le BVFG.",
                        "La demande se dépose **avant** de quitter le pays d'origine, auprès du "
                        "Bundesverwaltungsamt (BVA)."],
        "etapes": "Si tu penses être concerné, écris au Bundesverwaltungsamt pour vérifier ton "
                  "éligibilité avant toute démarche : la demande se fait depuis le pays de "
                  "résidence, avec les actes de naissance, les preuves d'appartenance au peuple "
                  "allemand et, dès 16 ans, un extrait de casier judiciaire.",
        "vigilance": ["Madagascar ne figure pas dans les territoires d'origine du BVFG : partir de "
                      "Madagascar ne suffit pas à ouvrir ce droit.",
                      "Les descendants majeurs doivent justifier de connaissances d'allemand (A1).",
                      "Seul le BVA décide : personne d'autre ne peut promettre ce statut."],
        "sources": _src("Bundesverwaltungsamt — Aufnahmeverfahren Spätaussiedler"),
        "questions_exemples": ["Ai-je droit au statut de Spätaussiedler ?",
                               "Qui peut demander le statut d'aussiedler ?",
                               "Comment prouver une ascendance allemande ?"],
        "questions_suivantes": ["Puis-je faire une Ausbildung en Allemagne ?",
                                "Quel visa faut-il pour être au-pair ?"],
    },
    # ------------------------------------------------------------ allemagne
    {
        "cle": "autres_voies",
        "titre": "Les autres voies pour aller en Allemagne",
        "mots_cles": ["etudes", "etudier", "universite", "master", "licence", "cours de langue",
                      "visa etudiant", "travail", "travailleur", "emploi", "blue card", "saison",
                      "volontariat", "fsj", "erasmus"],
        "resume": "Au-delà du Au Pair, la fiche la plus utile est celle de l'ambassade : chaque "
                  "motif a son visa, et chacun a ses propres conditions.",
        "points_cles": ["Études : visa étudiant, avec preuve de ressources et d'admission.",
                        "Formation professionnelle : visa Berufsausbildung (voir la fiche Ausbildung).",
                        "Recherche d'emploi qualifié : Chancenkarte.",
                        "Cours de langue : visa de langue, avec inscription et ressources."],
        "vigilance": ["Aucun visa ne s'obtient sans preuve de ressources et sans assurance.",
                      "Le visa touristique ne permet ni de travailler, ni d'étudier."],
        "conseils": ["Choisis d'abord ton motif, puis le visa : l'inverse fait perdre des mois.",
                     "La page « Visa & démarches » détaille le Au Pair ; pour le reste, la fiche "
                     "officielle de l'ambassade est la référence."],
        "sources": _src("Ambassade d'Allemagne à Antananarivo — visa et entrée",
                        "Make it in Germany — portail officiel du gouvernement fédéral"),
        "questions_exemples": ["Quelles sont les autres façons d'aller en Allemagne ?",
                               "Puis-je étudier en Allemagne ?",
                               "Y a-t-il un visa pour chercher un travail ?"],
        "questions_suivantes": ["Puis-je faire une Ausbildung en Allemagne ?",
                                "Qu'est-ce que la Chancenkarte ?"],
    },
    # -------------------------------------------------------------- espace
    {
        "cle": "espace",
        "titre": "Comment utiliser cet espace",
        "mots_cles": ["espace", "site", "application", "utiliser", "fonctionne", "marche", "lecon",
                      "lecons", "module", "modules", "progression", "xp", "score", "quiz",
                      "vocabulaire", "phrase", "phrases", "ecoute", "exercice", "evaluation"],
        "resume": "L'espace a trois portes : apprendre l'allemand (A1 → B2), le parcours Au Pair "
                  "en 9 modules, et « Visa & démarches » pour le dossier réel.",
        "points_cles": ["A1 : 51 leçons ; A2 : 7 ; B1 : 5 ; B2 : 6 ; Au Pair : 9 modules.",
                        "La progression est enregistrée : tu peux fermer et revenir.",
                        "La Battle allemande permet de réviser en duel, par niveau."],
        "etapes": "Commence par le module aup-01 (se présenter), puis avance module par module. "
                  "Chaque leçon terminée ouvre la suivante et rapporte de l'XP. Les phrases et le "
                  "vocabulaire se révèlent en dehors des leçons.",
        "conseils": ["12 à 15 minutes par module : c'est fait pour être tenu.",
                     "Rejoue les exercices : le score garde ton meilleur résultat."],
        "sources": [],
        "questions_exemples": ["Comment utiliser cet espace ?",
                               "Combien y a-t-il de leçons ?",
                               "Comment progresser plus vite ?"],
        "questions_suivantes": ["Quel niveau d'allemand faut-il ?"],
    },
]

# Contrôles au chargement : une fiche incomplète doit se voir immédiatement.
for _f in FICHES:
    assert _f["cle"] and _f["titre"] and _f["resume"], _f.get("cle")
    assert _f["mots_cles"], _f["cle"]
    assert _f["questions_exemples"], _f["cle"]
assert len({_f["cle"] for _f in FICHES}) == len(FICHES)

# Chaque suggestion d'ouverture doit désigner une fiche existante — y compris
# celles de la plateforme (build 1.041.6).
_CLES = {_f["cle"] for _f in FICHES}
try:                                            # import tardif : pas de cycle
    from . import plateforme_savoirs as _plateforme
    _CLES |= {_f["cle"] for _f in _plateforme.FICHES}
except Exception:                                # pragma: no cover
    pass
for _s in SUGGESTIONS:
    assert _s["cle"] in _CLES, _s
