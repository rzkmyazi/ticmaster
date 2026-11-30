# -*- coding: utf-8 -*-
"""Programme « Aller en Allemagne » — LES DÉMARCHES (build 1.041.4).

Le fondateur a demandé « des mises à jour sur l'utilisateur Aller en
Allemagne », et « que ce soit une mise à jour top ». L'espace ne contenait que
les cours de langue : il manquait le **dossier du départ** — celui qu'on doit
préparer avant même de chercher une famille.

Ce module apporte quatre choses, toutes vérifiables et datées :

1. un **dossier de démarches** (`DEMARCHES`) : visa, contrat, argent de poche,
   horaires, congés, assurance, cours d'allemand, arrivée, carte de séjour,
   cours en ligne — avec les chiffres officiels et la source de chacun ;
2. une **chronologie** du départ, du premier cours jusqu'à l'arrivée ;
3. un **calculateur de délais** : à quelle date commencer, selon la date de
   départ souhaitée et le délai constaté à l'ambassade ;
4. deux **modèles de lettre** (allemande + française) à adapter à sa situation.

Toutes les données sont de simples dicts : aucune dépendance, aucun import.
Elles sont relues par les tests (`tests/test_v10414_demarches.py`).

Sources vérifiées le 17/11/2026 :
- Ambassade d'Allemagne à Antananarivo, fiche « Visa national pour un séjour
  au-pair » (version 10/2026) ;
- Ambassade d'Allemagne à Antananarivo, « Visa et entrée » (listes d'attente) ;
- Bundesagentur für Arbeit, page « Au-pair » (nouveautés de mai 2023) et
  merkkblatt officiel ;
- Auswärtiges Amt, pages « Au-pair » des représentations allemandes ;
- Familienportal des Bundes / portails Au-pair allemands pour le budget.
"""
from __future__ import annotations

#: Date de la dernière vérification des chiffres ci-dessous.
MISE_A_JOUR = "2026-11-17"

#: Points de repère officiels, avec leur source.
CHIFFRES = [
    {"cle": "visa", "libelle": "Frais de visa national (au-pair)",
     "valeur": "75 €", "detail": "à payer en espèces, en ariary, au taux de change du jour",
     "source": "Ambassade d'Allemagne à Antananarivo — fiche visa au-pair (10/2026)"},
    {"cle": "taschengeld", "libelle": "Argent de poche minimum (Taschengeld)",
     "valeur": "280 €/mois", "detail": "en pratique 300 à 350 € — jamais réduit si les heures baissent",
     "source": "Bundesagentur für Arbeit — merkkblatt Au-pair"},
    {"cle": "sprachkurs", "libelle": "Part de la famille pour le cours d'allemand",
     "valeur": "70 €/mois", "detail": "au moins 840 € sur 12 mois, plus les trajets vers le cours",
     "source": "Bundesagentur für Arbeit — nouveautés du 1er mai 2023"},
    {"cle": "heures", "libelle": "Temps de présence",
     "valeur": "30 h/semaine", "detail": "6 h par jour au maximum, pauses comprises dans la limite",
     "source": "Bundesagentur für Arbeit — merkkblatt Au-pair"},
    {"cle": "jours_libres", "libelle": "Jours libres",
     "valeur": "1,5 jour/semaine", "detail": "dont un dimanche au moins une fois par mois",
     "source": "Bundesagentur für Arbeit — depuis mai 2023"},
    {"cle": "duree", "libelle": "Durée du séjour",
     "valeur": "6 à 12 mois", "detail": "ni prolongation, ni deuxième séjour au-pair",
     "source": "Auswärtiges Amt — Au-pair / § 12 BeschV"},
    {"cle": "age", "libelle": "Âge au dépôt de la demande",
     "valeur": "18 à 26 ans", "detail": "18 ans révolus au début, moins de 27 ans le jour du dépôt",
     "source": "Auswärtiges Amt — Au-pair / § 12 BeschV"},
    {"cle": "vacances", "libelle": "Congés payés",
     "valeur": "4 semaines/an", "detail": "proportionnellement pour un séjour de 6 à 11 mois",
     "source": "Bundesagentur für Arbeit — merkkblatt Au-pair"},
    {"cle": "allemand", "libelle": "Niveau d'allemand exigé",
     "valeur": "A1 minimum", "detail": "certificat Goethe, telc ou ÖSD — vérifié aussi à l'entretien",
     "source": "Auswärtiges Amt — Grundkenntnisse A1"},
]

#: Les démarches, dans l'ordre où on les prépare.
DEMARCHES = [
    {
        "cle": "allemand",
        "titre": "L'allemand A1, avant tout le reste",
        "resume": "Sans A1, pas de visa : c'est la première condition, et la plus longue.",
        "pourquoi": (
            "L'ambassade exige un allemand au niveau A1 pour délivrer le visa au-pair, et "
            "elle vérifie ce niveau à l'entretien. Un certificat a plus de six mois n'est "
            "plus accepté à Antananarivo : mieux vaut le passer au moment du dépôt."
        ),
        "etapes": [
            "Terminer le niveau A1 du parcours Deutsch (51 leçons) et passer plusieurs évaluations.",
            "Choisir un centre reconnu : Goethe-Institut, telc, ÖSD (les tests en ligne ne comptent pas).",
            "S'entraîner sur les quatre épreuves : écouter, lire, écrire, parler.",
            "Passer l'examen et garder l'original du certificat, plus deux copies.",
        ],
        "a_savoir": [
            "Le certificat doit être un original : les copies ne sont pas acceptées.",
            "Si le certificat n'est pas en allemand, une traduction peut être demandée.",
            "Votre entretien comprend un échange oral : parlez tous les jours, à voix haute.",
        ],
        "sources": ["Auswärtiges Amt — Au-pair", "Ambassade à Antananarivo — liste des pièces"],
    },
    {
        "cle": "famille",
        "titre": "Trouver une famille d'accueil",
        "resume": "La famille doit parler allemand à la maison et avoir au moins un enfant mineur.",
        "pourquoi": (
            "Ce n'est pas une règle de confort : la loi l'impose. L'allemand doit être la "
            "langue maternelle d'au moins un parent, et un lien de parenté entre l'au-pair "
            "et la famille empêche le visa. Les agences portant le label de qualité RAL "
            "facilitent le dossier — l'ambassade vous le dira aussi."
        ),
        "etapes": [
            "Préparer un profil honnête : âge, langue, expérience avec les enfants, dates souhaitées.",
            "Échanger par visioconférence avec les parents, puis avec les enfants.",
            "Poser les questions qui fâchent : horaires réels, école, devoirs, jours libres, cours d'allemand.",
            "Signer le contrat modèle de l'Agence fédérale pour l'emploi, en allemand, tous les parents.",
        ],
        "a_savoir": [
            "Le contrat doit préciser l'argent de poche, les horaires, l'assurance et les congés.",
            "Si vous passez par une agence RAL, la copie des passeports des parents n'est pas exigée.",
            "Un entretien vidéo réussi ne remplace pas le contrat signé : c'est lui qui fait foi.",
        ],
        "sources": ["Bundesagentur für Arbeit — contrat et questionnaire", "Ambassade à Antananarivo"],
    },
    {
        "cle": "assurance",
        "titre": "L'assurance au-pair",
        "resume": "Une assurance voyage ne suffit pas : il faut une couverture maladie, accident et maternité.",
        "pourquoi": (
            "L'au-pair n'est pas salarié : il relève d'une assurance privée prise par la famille. "
            "La couverture doit inclure la maladie, la grossesse et l'accouchement, et les "
            "accidents. C'est la famille qui la souscrit, l'au-pair qui vérifie une chose : "
            "que l'attestation est bien jointe au dossier."
        ),
        "etapes": [
            "Demander à la famille l'attestation avant de constituer le dossier de visa.",
            "Vérifier que la durée couvre tout le séjour (souvent 6 à 12 mois).",
            "Garder une copie papier et une copie sur le téléphone.",
        ],
        "a_savoir": [
            "Une assurance voyage de courte durée est refusée pour un séjour au-pair.",
            "La couverture doit commencer le jour de l'arrivée ou la veille.",
        ],
        "sources": ["Ambassade à Antananarivo — liste des pièces", "Auswärtiges Amt"],
    },
    {
        "cle": "dossier",
        "titre": "Le dossier de visa, pièce par pièce",
        "resume": "Quinze pièces, en original, dans l'ordre, sans agrafe.",
        "pourquoi": (
            "L'ambassade fournit une fiche de vérification (version 10/2026) : chaque pièce "
            "est cochée à son dépôt. Un dossier incomplet retarde la procédure et peut "
            "provoquer un refus. Tous les documents sont rendus après vérification."
        ),
        "etapes": [
            "Formulaire VIDEX rempli et signé (impression papier).",
            "Photo biométrique récente, 45 × 35 mm, fond blanc.",
            "Passeport valable au moins 3 mois après le visa, 3 pages vierges, signé.",
            "Contrat au-pair en allemand, signé par tous les parents et par vous.",
            "Questionnaire « Au-pair » de l'Agence fédérale pour l'emploi, signé par la famille.",
            "Attestation de domicile de la famille (moins de 6 mois, avec les enfants et leurs dates de naissance).",
            "CV et lettre de motivation (allemand, français ou anglais).",
            "Diplôme de fin d'études secondaires.",
            "Justificatif d'allemand : A1 minimum.",
            "Attestation d'assurance maladie au-pair.",
            "Fiche d'information de l'Agence fédérale pour l'emploi imprimée.",
            "Frais de visa : 75 € en espèces, en ariary, montant exact.",
        ],
        "a_savoir": [
            "Tout document qui n'est ni allemand, ni anglais, ni français doit être traduit en allemand.",
            "Aucune agrafe : les pièces doivent pouvoir être retirées une par une.",
            "Vous pouvez déposer au plus tôt six mois avant la date d'entrée prévue.",
            "N'achetez pas de billet d'avion avant d'avoir le visa.",
        ],
        "sources": ["Ambassade à Antananarivo — fiche visa au-pair 10/2026"],
    },
    {
        "cle": "delais",
        "titre": "Les délais : le point qui décide de tout",
        "resume": "Comptez 8 à 12 semaines de traitement, et beaucoup plus pour le rendez-vous.",
        "pourquoi": (
            "C'est le piège du départ depuis Madagascar : le traitement prend 8 à 12 semaines "
            "après le dépôt, mais l'attente d'un rendez-vous est bien plus longue. La famille "
            "d'accueil, elle, compte en semaines. Seul un rétroplanning réaliste évite de "
            "perdre la place trouvée."
        ),
        "etapes": [
            "Inscrire la date de départ souhaitée, puis retirer 12 semaines de traitement.",
            "Retirer l'attente du rendez-vous : renseignez-vous sur la page de l'ambassade le jour où vous commencez.",
            "Retirer le temps de l'allemand et du certificat (souvent 8 à 12 semaines pour un vrai A1).",
            "Prévenir la famille avec ces dates : beaucoup de familles acceptent un démarrage décalé.",
            "Relancer le dossier uniquement si l'ambassade demande une pièce — jamais pour « savoir ».",
        ],
        "a_savoir": [
            "Le délai de traitement est d'environ 8 à 12 semaines après le dépôt.",
            "L'ambassade ne répond pas aux demandes d'avancement pendant ce délai.",
            "Une pièce manquante donne quelques jours pour compléter, sinon le dossier risque le refus.",
        ],
        "sources": ["Ambassade d'Allemagne à Antananarivo — visa au-pair", "Auswärtiges Amt"],
    },
    {
        "cle": "arrivee",
        "titre": "Les premiers jours en Allemagne",
        "resume": "S'enregistrer en mairie, demander la carte de séjour, s'inscrire au cours.",
        "pourquoi": (
            "Le visa au-pair est un visa national de longue durée, mais il ne dispense pas des "
            "formalités locales : l'enregistrement en mairie (Anmeldung) et la carte de séjour "
            "(Aufenthaltstitel) auprès de l'office des étrangers sont obligatoires. La famille "
            "vous accompagne en général pour la première démarche."
        ),
        "etapes": [
            "S'enregistrer en mairie (Bürgeramt) dans les jours qui suivent l'arrivée.",
            "Prendre rendez-vous à l'Ausländerbehörde avant l'expiration du visa.",
            "S'inscrire au cours d'allemand et remettre l'attestation à la famille.",
            "Ouvrir un compte bancaire allemand pour recevoir l'argent de poche.",
            "Garder tous les documents ensemble : passeport, visa, contrat, assurance.",
        ],
        "a_savoir": [
            "Un visa de court séjour ne permet pas de commencer : il faut le titre de séjour.",
            "La carte de séjour se demande sur place, avec le contrat et l'assurance.",
            "La famille paie les trajets vers le cours d'allemand : rappelez-le gentiment si besoin.",
        ],
        "sources": ["Auswärtiges Amt — Au-pair", "Bundesagentur für Arbeit"],
    },
    {
        "cle": "quotidien",
        "titre": "Le quotidien : horaires, argent, congés",
        "resume": "30 heures par semaine, 280 € minimum, 1,5 jour libre, 4 semaines de congés.",
        "pourquoi": (
            "Ces chiffres protègent les deux côtés : ils évitent les malentendus qui gâchent un "
            "séjour. Un au-pair n'est ni une employée de maison, ni une nounou à plein temps : "
            "c'est un jeune qui découvre un pays et une langue, en échange d'une aide familiale."
        ),
        "etapes": [
            "Écrire un planning de la semaine avec la famille, dès le premier jour.",
            "Noter les heures réellement faites, y compris le baby-sitting du soir.",
            "Vérifier la date de versement de l'argent de poche, chaque mois.",
            "Poser les congés avec la famille au moins un mois à l'avance.",
        ],
        "a_savoir": [
            "1,5 jour libre par semaine, dont un dimanche au moins une fois par mois.",
            "L'argent de poche n'est pas un salaire : ni impôt, ni cotisations.",
            "Les tâches restent familiales : garde des enfants, quelques tâches légères.",
        ],
        "sources": ["Bundesagentur für Arbeit — merkkblatt Au-pair", "Familienportal des Bundes"],
    },
    {
        "cle": "probleme",
        "titre": "Si quelque chose ne va pas",
        "resume": "Qui appeler, quoi faire, et comment changer de famille.",
        "pourquoi": (
            "Un séjour peut mal tourner : horaires dépassés, argent en retard, isolement, "
            "conflit avec les parents. Les recours existent, mais il faut les connaître avant "
            "de partir pour ne pas se retrouver sans solution."
        ),
        "etapes": [
            "Parler d'abord à la famille, avec des faits et des dates.",
            "Écrire à l'agence (si vous êtes passé par une agence RAL).",
            "Contacter l'Agence fédérale pour l'emploi : elle répond aux au-pairs.",
            "En cas de danger, appeler la police (110) ou les secours (112).",
            "Prévenir le consulat : les coordonnées doivent être dans votre téléphone dès l'arrivée.",
        ],
        "a_savoir": [
            "L'Agence fédérale pour l'emploi a un numéro d'appel et répond en allemand ou en anglais.",
            "Un changement de famille est possible, mais il faut l'accord des autorités.",
            "Gardez toujours une copie des documents hors de la maison (téléphone, courriel).",
        ],
        "sources": ["Bundesagentur für Arbeit", "Auswärtiges Amt"],
    },
]

#: Rétroplanning : nombre de semaines AVANT le départ, du plus lointain au plus proche.
PLAN = [
    {"quand": "12 à 18 mois avant", "titre": "L'allemand et le projet",
     "detail": "Commencer ou reprendre l'allemand, viser le niveau A1 puis A2. Vérifier l'âge : moins de 27 ans au dépôt."},
    {"quand": "12 mois avant", "titre": "Chercher la famille et le rendez-vous",
     "detail": "Profil en ligne, échanges vidéo, contrat. S'inscrire sur la liste d'attente de l'ambassade le jour même où le projet est décidé."},
    {"quand": "8 à 10 mois avant", "titre": "Le certificat A1 et le dossier",
     "detail": "Passer l'examen d'allemand, réunir les pièces, demander les originaux, faire traduire si besoin."},
    {"quand": "3 à 6 mois avant", "titre": "Le dépôt du visa",
     "detail": "Entretien à l'ambassade, empreintes, photo, frais de 75 € en espèces. Garder le récépissé."},
    {"quand": "8 à 12 semaines", "titre": "Le traitement",
     "detail": "Ne pas relancer, sauf pièce demandée. Continuer l'allemand tous les jours : l'entretien peut être complété."},
    {"quand": "Après le visa", "titre": "Le départ",
     "detail": "Réserver le billet, prévenir la famille de l'heure d'arrivée, emporter contrats, certificats et copies."},
    {"quand": "Semaine 1 sur place", "titre": "Les formalités locales",
     "detail": "Anmeldung en mairie, rendez-vous à l'Ausländerbehörde, cours d'allemand, compte bancaire."},
]

#: Les phases du départ, dans l'ordre — avec la vérité des délais malgaches.
#: `parallele_avec` : la phase se fait en même temps qu'une autre.
PHASES = [
    {"cle": "langue", "libelle": "Allemand jusqu'au A1 + certificat",
     "min": 10, "max": 18,
     "note": "Se commence le premier jour : le certificat se passe quand le niveau est là."},
    {"cle": "famille", "libelle": "Trouver une famille d'accueil",
     "min": 4, "max": 16,
     "note": "Se fait en même temps que l'allemand, avec un profil et des échanges vidéo."},
    {"cle": "dossier", "libelle": "Réunir et traduire le dossier",
     "min": 2, "max": 6,
     "note": "Originaux, traductions en allemand, attestations de moins de 6 mois."},
    {"cle": "rdv", "libelle": "Attente d'un rendez-vous à l'ambassade",
     "min": 26, "max": 52,
     "note": "La liste d'attente se remplit vite : inscrivez-vous très tôt."},
    {"cle": "traitement", "libelle": "Traitement du visa après dépôt",
     "min": 8, "max": 12,
     "note": "8 à 12 semaines selon la fiche de l'ambassade (10/2026)."},
]

#: L'ordre chronologique réel, en semaines écoulées depuis le début du projet.
#: Les fenêtres se chevauchent : l'allemand et la recherche de famille se font
#: ensemble, et le dossier se boucle avant de demander le rendez-vous.
#: `FENETRES` = tout s'enchaîne vite (48 semaines) ;
#: `FENETRES_LENTES` = le même chemin avec les délais longs (88 semaines).
FENETRES = {
    "langue":     (0, 14),    # 10 semaines de cours + 4 pour le certificat
    "famille":    (0, 12),    # en parallèle de l'allemand
    "dossier":    (8, 14),    # bouclé avant la demande de rendez-vous
    "rdv":        (14, 40),   # attente minimale de 26 semaines
    "traitement": (40, 48),   # 8 semaines de traitement au plus court
}
FENETRES_LENTES = {
    "langue":     (0, 18),
    "famille":    (0, 16),
    "dossier":    (10, 24),
    "rdv":        (24, 76),   # 52 semaines d'attente, le pire cas
    "traitement": (76, 88),   # 12 semaines de traitement
}

#: Le projet complet, en semaines : de la première leçon au visa en poche.
#: Le minimum vient du calendrier ci-dessus ; le maximum, du même chemin avec
#: les délais longs (certificat, famille, rendez-vous, traitement).
TOTAL_MIN = 48
TOTAL_MAX = 88

#: Ancien nom conservé : certaines vues lisent `DELAIS` par clé.
DELAIS = {p["cle"]: {"min": p["min"], "max": p["max"], "libelle": p["libelle"]}
          for p in PHASES}

#: Modèle de lettre de motivation (allemand), adapté d'une trame courante.
LETTRE_DE = [
    "Sehr geehrte Gastfamilie,",
    "",
    "mein Name ist {nom} und ich bin {age} Jahre alt. Ich komme aus {ville}, in Madagaskar.",
    "Ich möchte für {duree} Monate als Au-pair in Deutschland leben, um meine "
    "Deutschkenntnisse zu verbessern und eine andere Kultur kennenzulernen.",
    "",
    "Ich habe bereits Erfahrung mit Kindern: {experience}.",
    "Ich spreche {langues} und lerne seit {mois_allemand} Monaten Deutsch.",
    "In meiner Freizeit {loisirs}.",
    "",
    "Ich bin geduldig, zuverlässig und hilfsbereit. Ich koche gern, und ich helfe "
    "den Kindern gern bei den Hausaufgaben.",
    "",
    "Über ein persönliches Gespräch freue ich mich sehr.",
    "",
    "Mit freundlichen Grüßen",
    "{nom}",
]

#: Le même courrier en français, pour le relire avant l'entretien.
LETTRE_FR = [
    "Chère famille d'accueil,",
    "",
    "Je m'appelle {nom} et j'ai {age} ans. Je viens de {ville}, à Madagascar.",
    "Je souhaite vivre {duree} mois comme au-pair en Allemagne pour améliorer mon allemand "
    "et découvrir une autre culture.",
    "",
    "J'ai déjà de l'expérience avec les enfants : {experience}.",
    "Je parle {langues} et j'apprends l'allemand depuis {mois_allemand} mois.",
    "Pendant mon temps libre, {loisirs}.",
    "",
    "Je suis patiente, fiable et serviable. J'aime cuisiner et aider les enfants à faire "
    "leurs devoirs.",
    "",
    "Je serais très heureuse de vous rencontrer.",
    "",
    "Cordialement,",
    "{nom}",
]

#: Questions posées en entretien de visa, avec une réponse type à personnaliser.
QUESTIONS = [
    {"question": "Pourquoi voulez-vous être au-pair en Allemagne ?",
     "aide": "Reliez le projet à votre avenir : langue, métier, études. Une phrase suffit.",
     "exemple": "Ich möchte mein Deutsch verbessern und später in Deutschland studieren."},
    {"question": "Que ferez-vous avec les enfants ?",
     "aide": "Citez trois activités concrètes : école, repas, jeux, devoirs.",
     "exemple": "Ich bringe die Kinder in den Kindergarten, wir spielen und ich lese Geschichten vor."},
    {"question": "Combien d'heures travaillerez-vous par semaine ?",
     "aide": "La réponse officielle : 30 heures, 6 heures par jour au maximum.",
     "exemple": "Dreißig Stunden pro Woche, höchstens sechs Stunden pro Tag."},
    {"question": "Que ferez-vous en cas de problème ?",
     "aide": "Montrez que vous connaissez les recours : agence, Agence fédérale, consulat.",
     "exemple": "Ich spreche mit der Familie, und wenn es nicht klappt, rufe ich die Agentur für Arbeit an."},
    {"question": "Que savez-vous faire dans une maison ?",
     "aide": "Restez sur les tâches familiales : repas simples, rangement, lessive des enfants.",
     "exemple": "Ich koche einfache Gerichte, ich räume auf und ich wasche die Kinderwäsche."},
    {"question": "Pourquoi cette famille et pas une autre ?",
     "aide": "Une raison précise : l'âge des enfants, la ville, le cours d'allemand, la campagne.",
     "exemple": "Die Familie hat zwei kleine Kinder, und die Stadt hat einen guten Deutschkurs."},
]

#: Sources affichées sur la page, avec l'adresse à cliquer.
SOURCES = [
    {"nom": "Ambassade d'Allemagne à Antananarivo — visa au-pair",
     "url": "https://antananarivo.diplo.de/mg-de/service/05-visaeinreise/2751310-2751310",
     "detail": "Liste officielle des pièces, frais, délais (fiche 10/2026)."},
    {"nom": "Ambassade d'Allemagne à Antananarivo — visa et entrée",
     "url": "https://antananarivo.diplo.de/mg-de/service/05-visaeinreise/1005428-1005428",
     "detail": "Rendez-vous, listes d'attente, délais constatés depuis Madagascar."},
    {"nom": "Bundesagentur für Arbeit — Au-pair",
     "url": "https://www.arbeitsagentur.de/unternehmen/arbeitskraefte/au-pair",
     "detail": "Contrat modèle, questionnaire famille, règles de mai 2023."},
    {"nom": "Auswärtiges Amt — Au-pair",
     "url": "https://www.auswaertiges-amt.de/fr",
     "detail": "Conditions générales : âge, langue, durée, famille d'accueil."},
]


#: Les pièces du dossier de visa, dans l'ordre officiel de la fiche d'Antananarivo.
PIECES = [
    {"cle": "videx", "nom": "Formulaire VIDEX, imprimé et signé",
     "detail": "À remplir sur videx.diplo.de, puis à imprimer — le PDF seul n'est pas accepté."},
    {"cle": "photo", "nom": "Photo biométrique de moins de 6 mois",
     "detail": "45 × 35 mm, fond blanc, tête découverte, sans sourire."},
    {"cle": "passeport", "nom": "Passeport valable + 3 pages vierges",
     "detail": "Validité au moins 3 mois après la fin du visa, signé, plus une copie de la page d'identité."},
    {"cle": "contrat", "nom": "Contrat au-pair en allemand",
     "detail": "Noms complets des parents, dates et durée, argent de poche, horaires, assurance, congés — signé par tous."},
    {"cle": "questionnaire", "nom": "Questionnaire Au-pair de la famille",
     "detail": "Formulaire de l'Agence fédérale pour l'emploi (Bundesagentur für Arbeit), signé par les parents."},
    {"cle": "domicile", "nom": "Attestation de domicile de la famille",
     "detail": "Moins de 6 mois, avec toutes les personnes du foyer et leurs dates de naissance."},
    {"cle": "cv", "nom": "CV (allemand, français ou anglais)",
     "detail": "Chronologique, avec les expériences avec les enfants et les langues parlées."},
    {"cle": "lettre", "nom": "Lettre de motivation",
     "detail": "Une page, écrite par vous : pourquoi ce pays, cette famille, cette langue."},
    {"cle": "diplome", "nom": "Diplôme de fin d'études secondaires",
     "detail": "Le baccalauréat ou l'équivalent ; traduisez en allemand si le document n'est pas lisible en DE/EN/FR."},
    {"cle": "allemand", "nom": "Justificatif d'allemand A1",
     "detail": "Certificat Goethe, telc ou ÖSD ; un certificat ancien peut être refusé, passez-le peu avant le dépôt."},
    {"cle": "assurance", "nom": "Attestation d'assurance au-pair",
     "detail": "Maladie, accident, grossesse et responsabilité civile — une assurance voyage ne suffit pas."},
    {"cle": "fiche", "nom": "Fiche d'information de l'Agence fédérale",
     "detail": "Document remis par la famille, à imprimer et à joindre au dossier."},
    {"cle": "identites", "nom": "Copies des pièces d'identité des parents",
     "detail": "Seulement si la famille n'a pas d'agence labellisée RAL."},
    {"cle": "residence", "nom": "Justificatif de résidence habituelle",
     "detail": "Seulement si vous n'avez pas la nationalité malgache ou mauricienne."},
    {"cle": "frais", "nom": "75 € de frais de visa",
     "detail": "En espèces, en ariary, montant exact, billets en très bon état."},
]


def demarche(cle: str):
    """Une démarche par sa clé (None si inconnue)."""
    return next((d for d in DEMARCHES if d["cle"] == cle), None)


def chiffre(cle: str):
    """Un point de repère chiffré par sa clé (None si inconnu)."""
    return next((c for c in CHIFFRES if c["cle"] == cle), None)


def delai_total(reste_rdv: float | None = None) -> dict:
    """Durée totale du projet, en semaines.

    Sans rendez-vous, on prend la fourchette complète (46 à 88 semaines) : le
    rendez-vous est le vrai goulot d'étranglement depuis Madagascar. Si la
    personne a déjà sa date, on retire l'attente déjà purgée.
    """
    mini, maxi = TOTAL_MIN, TOTAL_MAX
    if reste_rdv is not None:
        attente = FENETRES["rdv"][1] - FENETRES["rdv"][0]     # 52 semaines
        gain_min = max(0.0, attente - max(0.0, reste_rdv))
        mini = max(TOTAL_MIN - gain_min, 30)
        maxi = max(TOTAL_MAX - gain_min, 30)
    return {"min": round(mini), "max": round(maxi),
            "mois_min": round(mini / 4.33, 1), "mois_max": round(maxi / 4.33, 1)}


def retroplanning(semaines_avant_depart: float) -> list[dict]:
    """Où en est le projet quand il reste N semaines avant le départ.

    On ne devine pas l'ordre : on lit le calendrier.

    * Si N est plus grand que le projet le plus long (88 semaines), on prend le
      calendrier prudent et on décale tout du temps disponible en trop.
    * Sinon, on prend le calendrier rapide : s'il ne tient pas dans N, les
      étapes concernées sont « en retard », et le reste est décalé pour tenir.

    Pour chaque phase : ``reste_min`` = semaines avant son début, ``reste`` =
    semaines avant sa fin. L'état suit ces deux nombres.
    """
    if semaines_avant_depart >= TOTAL_MAX:
        fenetres, decalage = FENETRES_LENTES, semaines_avant_depart - TOTAL_MAX
    else:
        fenetres = FENETRES
        # On ne recule jamais le calendrier dans le passé : si le délai est plus
        # court que le minimum, on montre le chemin le plus rapide et on signale
        # que rien ne tient.
        decalage = max(0, semaines_avant_depart - TOTAL_MIN)
    resultat = []
    for p in PHASES:
        debut, fin = fenetres[p["cle"]]
        debut_i, fin_i = debut + decalage, fin + decalage
        reste_min, reste = round(debut_i), round(fin_i)
        if semaines_avant_depart < TOTAL_MIN or fin_i < 0:
            etat = "retard"
        elif debut_i <= 0:
            etat = "maintenant"
        elif debut_i <= 16:
            etat = "bientot"
        else:
            etat = "a_venir"
        resultat.append({"cle": p["cle"], "libelle": p["libelle"], "note": p["note"],
                         "debut": round(debut_i), "fin": round(fin_i),
                         "duree_min": p["min"], "duree_max": p["max"],
                         "reste_min": reste_min, "reste": reste, "etat": etat})
    rang = {"retard": 0, "maintenant": 1, "bientot": 2, "a_venir": 3}
    resultat.sort(key=lambda j: (rang[j["etat"]], j["reste_min"]))
    return resultat


def message_calendrier(semaines: float, etapes: list[dict], total: dict) -> str:
    """La phrase du calendrier — la même côté serveur et côté navigateur."""
    retards = [e for e in etapes if e["etat"] == "retard"]
    if semaines < TOTAL_MIN or retards:
        premier = retards[0]["libelle"] if retards else "l'allemand"
        return ("%d semaines nous séparent du départ et il en faut au moins %d : une étape ne tient "
                "plus dans ce délai (« %s »). Décalez la date avec la famille, ou visez un départ "
                "plus tardif — le projet complet demande %d à %d semaines."
                % (semaines, TOTAL_MIN, premier, total["min"], total["max"]))
    if semaines >= TOTAL_MAX:
        marge = round(semaines - TOTAL_MAX)
        # L'allemand est la première phase : sa marge de début est l'échéance
        # pour s'y mettre.
        depart_ideal = next((e["reste_min"] for e in etapes if e["cle"] == "langue"), 0)
        return ("%d semaines nous séparent du départ : le projet complet tient en %d à %d semaines. "
                "Vous avez %d semaines de marge : commencez l'allemand d'ici %d semaines."
                % (semaines, total["min"], total["max"], marge, max(0, depart_ideal)))
    demarrage = min((e["reste_min"] for e in etapes), default=0)
    if demarrage <= 0:
        return ("%d semaines nous séparent du départ : c'est la fourchette basse (%d à %d semaines). "
                "Il faut commencer l'allemand immédiatement et que le rendez-vous tombe tôt — sinon, "
                "décalez la date avec la famille." % (semaines, total["min"], total["max"]))
    return ("%d semaines nous séparent du départ : c'est dans la fourchette (%d à %d semaines). "
            "Commencez l'allemand dans les %d prochaines semaines — après, le rendez-vous et le "
            "traitement ne rentreraient plus."
            % (semaines, total["min"], total["max"], demarrage))


# Contrôles au chargement : une démarche incomplète doit se voir tout de suite.
for _d in DEMARCHES:
    assert _d.get("titre") and _d.get("resume") and _d.get("pourquoi"), _d.get("cle")
    assert len(_d.get("etapes") or []) >= 3, _d.get("cle")
    assert _d.get("a_savoir"), _d.get("cle")
    assert _d.get("sources"), _d.get("cle")
assert len({_d["cle"] for _d in DEMARCHES}) == len(DEMARCHES)
assert len({_c["cle"] for _c in CHIFFRES}) == len(CHIFFRES)
