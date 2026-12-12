# -*- coding: utf-8 -*-
"""Chapitre 10 — Studium und Beruf.

Études et métiers : décrire sa formation, parler de ses études, raconter une
journée de travail au passé, téléphoner pour une formation, et comprendre une
offre d'emploi.

Le parfait a déjà été installé au chapitre 6 : ce chapitre l'approfondit au
lieu de l'introduire — notamment les verbes en -ieren, qui ne prennent jamais
de ge-, et l'emploi de haben et sein comme auxiliaires.

**Contenu original.** La progression suit celle du chapitre 10 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c10-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Was studierst du? — Studium und Ausbildung",
        "titre_fr": "Qu'étudies-tu ? — Études et formation",
        "objectifs": [
            "Parler de ses études et de sa formation.",
            "Distinguer Studium, Ausbildung et Praktikum.",
            "Employer les verbes en -ieren au présent.",
            "Décrire son parcours en trois phrases.",
        ],
        "intro": (
            "En Allemagne, la frontière entre **Studium** (études supérieures) et "
            "**Ausbildung** (formation professionnelle en alternance) structure "
            "toute la vie active. On ne se présente pas de la même façon selon le "
            "chemin suivi, et les mots *Student*, *Azubi*, *Praktikant* ne sont pas "
            "interchangeables. Cette leçon donne le vocabulaire exact et les "
            "verbes pour raconter son parcours."
        ),
        "explication": [
            {
                "titre": "1. Trois chemins, trois mots",
                "texte": (
                    "| Allemand | Français | Durée |\n|---|---|---|\n"
                    "| **das Studium** | les études supérieures | 3 à 5 ans, à l'université |\n"
                    "| **die Ausbildung** | la formation professionnelle | 2 à 3 ans, en alternance |\n"
                    "| **das Praktikum** | le stage | quelques semaines à 6 mois |\n"
                    "| **die Lehre** | l'apprentissage | 2 à 4 ans (Suisse, Autriche) |\n"
                    "| **die Weiterbildung** | la formation continue | variable, en cours d'emploi |\n\n"
                    "Les personnes : **der Student / die Studentin** (étudiant), **der "
                    "Azubi** (apprenti, de *Auszubildender*), **der Praktikant / die "
                    "Praktikantin** (stagiaire).\n\n"
                    "**Point culturel** : l'**Ausbildung** est une voie prestigieuse en "
                    "Allemagne, pas une voie de relégation. Le système dual — deux "
                    "jours à l'école professionnelle, trois jours en entreprise — "
                    "forme la majorité des actifs et s'accompagne d'un salaire dès la "
                    "première année."
                ),
            },
            {
                "titre": "2. Die Fächer — les matières",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Informatik** | l'informatique |\n"
                    "| **die Medizin** | la médecine |\n"
                    "| **die Wirtschaft** | l'économie, le commerce |\n"
                    "| **das Recht / die Jura** | le droit |\n"
                    "| **die Mathematik** | les mathématiques |\n"
                    "| **die Biologie** | la biologie |\n"
                    "| **die Germanistik** | les études germaniques |\n"
                    "| **das Ingenieurwesen** | l'ingénierie |\n"
                    "| **die Erziehungswissenschaft** | les sciences de l'éducation |\n\n"
                    "Pour dire sa matière : **Ich studiere Informatik.** — sans "
                    "article, comme pour les métiers. On ajoute **auf Lehramt** si "
                    "l'on se destine à l'enseignement : *Ich studiere Germanistik auf "
                    "Lehramt.*\n\n"
                    "**Les lieux** : *die Universität* (l'université), *die "
                    "Fachhochschule* (l'école supérieure appliquée), *der Campus*, "
                    "*das Seminar* (le cours), *die Vorlesung* (le cours magistral), "
                    "*die Bibliothek* (la bibliothèque), *das Semester* (le semestre)."
                ),
            },
            {
                "titre": "3. Les verbes en -ieren",
                "texte": (
                    "Une famille de verbes très réguliers, très fréquente dans les "
                    "études et le travail : **studieren, telefonieren, "
                    "organisieren, informieren, reparieren, funktionieren, "
                    "präsentieren, diskutieren, absolvieren**.\n\n"
                    "**Conjugaison** — pas de ge- au participe passé, et surtout "
                    "**pas de préfixe ge-** non plus au participe :\n"
                    "| | Présent | Parfait |\n|---|---|---|\n"
                    "| ich | studiere | habe studiert |\n"
                    "| du | studierst | hast studiert |\n"
                    "| er/sie | studiert | hat studiert |\n"
                    "| wir | studieren | haben studiert |\n"
                    "| ihr | studiert | habt studiert |\n"
                    "| sie/Sie | studieren | haben studiert |\n\n"
                    "Règle : **studiert**, jamais *gestudiert*. \n\n"
                    "Exemples :\n"
                    "- *Ich **studiere** Informatik in Antananarivo.*\n"
                    "- *Ich **habe** in Hamburg **studiert**.*\n"
                    "- *Sie **hat** einen Termin **organisiert**.*\n"
                    "- *Der Drucker **funktioniert** nicht.* — L'imprimante ne marche pas.\n"
                    "- *Ich **muss** das Projekt **präsentieren**.*"
                ),
            },
            {
                "titre": "4. Se présenter en trois phrases",
                "texte": (
                    "Une présentation professionnelle courte suit toujours le même "
                    "ordre : formation → expérience → projet.\n\n"
                    "**1. La formation**\n"
                    "- *Ich **studiere** Informatik im dritten Semester.*\n"
                    "- *Ich **habe** eine Ausbildung als Elektriker **gemacht**.*\n"
                    "- *Ich **habe** mein Studium **abgeschlossen**.* — J'ai terminé mes études.\n\n"
                    "**2. L'expérience**\n"
                    "- *Ich **habe** drei Monate bei Siemens **gearbeitet**.*\n"
                    "- *Ich **habe** ein Praktikum in einer Bank **gemacht**.*\n"
                    "- *Ich **arbeite** seit zwei Jahren als Programmierer.*\n\n"
                    "**3. Le projet**\n"
                    "- *Ich **möchte** im Bereich erneuerbare Energien **arbeiten**.*\n"
                    "- *Ich **suche** eine Stelle als Ingenieurin.*\n"
                    "- *Ich **will** mein Deutsch **verbessern**.*\n\n"
                    "**Formule complète** : *Ich heiße Ravaka Rakoto. Ich studiere "
                    "Informatik im fünften Semester und habe schon ein Praktikum bei "
                    "einer Softwarefirma gemacht. Ich möchte später im Bereich "
                    "künstliche Intelligenz arbeiten.*"
                ),
            },
            {
                "titre": "5. Le vocabulaire de l'offre d'emploi",
                "texte": (
                    "Une annonce (**die Stellenanzeige**) se lit toujours dans le même "
                    "ordre :\n\n"
                    "1. **die Stelle** — le poste : *Wir suchen eine/n Ingenieur/in*\n"
                    "2. **die Aufgaben** — les missions : *Sie entwickeln Software*\n"
                    "3. **das Profil** — le profil attendu : *Sie haben ein abgeschlossenes Studium*\n"
                    "4. **wir bieten** — ce que l'on propose : *Wir bieten flexible Arbeitszeiten*\n"
                    "5. **die Bewerbung** — comment postuler : *Senden Sie Ihre Unterlagen an …*\n\n"
                    "**Mots clés** : *die Anstellung* (l'embauche), *der Arbeitsvertrag* "
                    "(le contrat de travail), *die Probezeit* (la période d'essai, "
                    "souvent 6 mois), *die Kündigungsfrist* (le délai de préavis), "
                    "*der Verdienst / das Gehalt* (le salaire), *die Kündigung* (la "
                    "démission, la rupture), *der Feiertag* (le jour férié), *der "
                    "Urlaubsanspruch* (le droit à congés).\n\n"
                    "**Attention** : **der Job** désigne un petit boulot ou un emploi "
                    "alimentaire ; **die Stelle** désigne un poste dans une carrière. "
                    "Dans une candidature sérieuse, on écrit toujours *Stelle*."
                ),
            },
            {
                "titre": "6. Arbeitsorte — où l'on travaille",
                "texte": (
                    "Le vocabulaire du lieu de travail est plus précis en allemand "
                    "qu'en français : il distingue le **bâtiment**, le **service** et "
                    "le **site**.\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **das Büro, -s** | le bureau |\n"
                    "| **die Werkstatt, -̈en** | l'atelier |\n"
                    "| **die Fabrik, -en** | l'usine |\n"
                    "| **die Baustelle, -n** | le chantier |\n"
                    "| **das Labor, -e** | le laboratoire |\n"
                    "| **das Krankenhaus** | l'hôpital |\n"
                    "| **die Filiale, -n** | l'agence, la succursale |\n"
                    "| **die Zentrale, -n** | le siège |\n"
                    "| **der Betrieb** | l'entreprise (au sens d'unité de production) |\n"
                    "| **die Abteilung, -en** | le service |\n"
                    "| **der Arbeitsplatz, -̈e** | le poste de travail |\n"
                    "| **das Homeoffice** | le télétravail |\n\n"
                    "**Les prépositions** :\n"
                    "- **bei** + nom d'entreprise : *Ich arbeite **bei** VW.*\n"
                    "- **in** + bâtiment ou service : *Ich arbeite **in** der Produktion.*\n"
                    "- **auf** + chantier : *Ich arbeite **auf** der Baustelle.* (surface)\n"
                    "- **im** + Büro : *Ich arbeite **im** Büro.*\n"
                    "- **zu Hause / im Homeoffice** : télétravail\n\n"
                    "**Combinaisons réelles** :\n"
                    "- *Ich arbeite bei Siemens in der Entwicklung am Standort München.*\n"
                    "  (entreprise → service → site)\n"
                    "- *Sie arbeitet in der Abteilung für Qualitätssicherung.*\n"
                    "- *Er ist Bauingenieur und oft auf der Baustelle.*\n\n"
                    "**Point culturel** : **der Standort** (le site, l'implantation) est "
                    "un mot clé des annonces : *Standort Hamburg* signifie que le poste "
                    "est basé à Hambourg. Une entreprise peut avoir plusieurs Standorte, "
                    "un seul siège (**die Zentrale**)."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — études et métiers",
            "points": [
                {"son": "-ieren", "explication": "« -IREN » : le -ie est long, l'accent "
                                                 "tombe sur la syllabe -ie-.",
                 "exemples": ["studieren → chtou-DI-ren", "telefonieren → té-lé-fo-NI-ren",
                              "organisieren → or-ga-ni-ZI-ren"]},
                {"son": "Studium", "explication": "« CHTOU-di-oum » — accent sur la "
                                                  "première syllabe.",
                 "exemples": ["Studium → CHTOU-di-oum", "Universität → ou-ni-vèr-zi-TÈT",
                              "Semester → zé-MÈS-ta"]},
                {"son": "die", "explication": "« dii » : toujours un i long en allemand standard.",
                 "exemples": ["die Ausbildung → dii AOUS-bil-doung", "die Lehre → dii LÉ-re",
                              "die Stelle → dii CHTÈ-le"]},
                {"son": "ü", "explication": "Lèvres en « ou », langue en « i ».",
                 "exemples": ["die Prüfung → dii PRÜ-foung", "die Übung → dii Ü-boung",
                              "für → für"]},
                {"son": "ch après a, o, u", "explication": "Raclement doux au fond de la "
                                                          "gorge, près du « r » français de « Paris ».",
                 "exemples": ["die Fachhochschule → FACH-hoch-chou-le", "der Beruf → bè-ROUF",
                              "die Buchhaltung → BOUCH-hal-toung"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — études et formation",
            "entrees": [
                {"de": "das Studium", "fr": "les études supérieures",
                 "exemple": "Ich beginne mein Studium im Oktober.",
                 "exemple_fr": "Je commence mes études en octobre."},
                {"de": "studieren (studiert)", "fr": "étudier (à l'université)",
                 "exemple": "Ich studiere Informatik.", "exemple_fr": "J'étudie l'informatique."},
                {"de": "die Ausbildung, -en", "fr": "la formation professionnelle",
                 "exemple": "Sie macht eine Ausbildung als Bankkauffrau.",
                 "exemple_fr": "Elle fait une formation de banquière."},
                {"de": "das Praktikum, Praktika", "fr": "le stage",
                 "exemple": "Ich habe ein Praktikum bei Siemens gemacht.",
                 "exemple_fr": "J'ai fait un stage chez Siemens."},
                {"de": "der Student, -en / die Studentin", "fr": "l'étudiant / l'étudiante",
                 "exemple": "Sie ist Studentin im dritten Semester.",
                 "exemple_fr": "Elle est étudiante au troisième semestre."},
                {"de": "der Azubi, -s", "fr": "l'apprenti",
                 "exemple": "Als Azubi verdient man wenig.",
                 "exemple_fr": "En tant qu'apprenti, on gagne peu."},
                {"de": "der Praktikant, -en", "fr": "le stagiaire",
                 "exemple": "Der Praktikant bekommt einen Platz im Büro.",
                 "exemple_fr": "Le stagiaire reçoit une place au bureau."},
                {"de": "das Fach, -̈er", "fr": "la matière, la discipline",
                 "exemple": "Mein Fach ist Mathematik.", "exemple_fr": "Ma matière est les mathématiques."},
                {"de": "das Semester, -", "fr": "le semestre",
                 "exemple": "Das Sommersemester beginnt im April.",
                 "exemple_fr": "Le semestre d'été commence en avril."},
                {"de": "die Vorlesung, -en", "fr": "le cours magistral",
                 "exemple": "Die Vorlesung ist am Montag um acht.",
                 "exemple_fr": "Le cours magistral est lundi à huit heures."},
                {"de": "das Seminar, -e", "fr": "le séminaire (cours)",
                 "exemple": "Das Seminar hat zwanzig Studenten.",
                 "exemple_fr": "Le séminaire compte vingt étudiants."},
                {"de": "die Prüfung, -en", "fr": "l'examen",
                 "exemple": "Ich habe die Prüfung bestanden.",
                 "exemple_fr": "J'ai réussi l'examen."},
                {"de": "abschließen (schließt ab)", "fr": "terminer, conclure",
                 "exemple": "Ich habe mein Studium abgeschlossen.",
                 "exemple_fr": "J'ai terminé mes études."},
                {"de": "die Bewerbung, -en", "fr": "la candidature",
                 "exemple": "Ich schreibe eine Bewerbung.",
                 "exemple_fr": "J'écris une candidature."},
                {"de": "die Stelle, -n", "fr": "le poste (dans une carrière)",
                 "exemple": "Ich suche eine Stelle als Ingenieurin.",
                 "exemple_fr": "Je cherche un poste d'ingénieure."},
                {"de": "die Stellenanzeige, -n", "fr": "l'offre d'emploi",
                 "exemple": "Die Stellenanzeige ist online.",
                 "exemple_fr": "L'offre d'emploi est en ligne."},
                {"de": "die Probezeit, -en", "fr": "la période d'essai",
                 "exemple": "Die Probezeit ist sechs Monate.",
                 "exemple_fr": "La période d'essai est de six mois."},
                {"de": "das Gehalt, -̈er", "fr": "le salaire (mensuel)",
                 "exemple": "Das Gehalt ist 2.500 Euro brutto.",
                 "exemple_fr": "Le salaire est de 2 500 euros brut."},
                {"de": "die Weiterbildung, -en", "fr": "la formation continue",
                 "exemple": "Meine Firma zahlt die Weiterbildung.",
                 "exemple_fr": "Mon entreprise paie la formation continue."},
                {"de": "das Vorstellungsgespräch, -e", "fr": "l'entretien d'embauche",
                 "exemple": "Ich habe morgen ein Vorstellungsgespräch.",
                 "exemple_fr": "J'ai un entretien d'embauche demain."},
                {"de": "das Büro, -s", "fr": "le bureau",
                 "exemple": "Ich arbeite im Büro in der dritten Etage.",
                 "exemple_fr": "Je travaille au bureau du troisième étage."},
                {"de": "die Werkstatt, -̈en", "fr": "l'atelier",
                 "exemple": "Er arbeitet in der Werkstatt.",
                 "exemple_fr": "Il travaille à l'atelier."},
                {"de": "die Fabrik, -en", "fr": "l'usine",
                 "exemple": "Die Fabrik liegt außerhalb der Stadt.",
                 "exemple_fr": "L'usine est en dehors de la ville."},
                {"de": "die Baustelle, -n", "fr": "le chantier",
                 "exemple": "Sie arbeiten auf der Baustelle.",
                 "exemple_fr": "Ils travaillent sur le chantier."},
                {"de": "das Labor, -e", "fr": "le laboratoire",
                 "exemple": "Die Chemikerin arbeitet im Labor.",
                 "exemple_fr": "La chimiste travaille au laboratoire."},
                {"de": "die Filiale, -n", "fr": "l'agence, la succursale",
                 "exemple": "Die Bank hat drei Filialen in Hamburg.",
                 "exemple_fr": "La banque a trois agences à Hambourg."},
                {"de": "die Zentrale, -n", "fr": "le siège",
                 "exemple": "Die Zentrale ist in Berlin.",
                 "exemple_fr": "Le siège est à Berlin."},
                {"de": "der Standort, -e", "fr": "le site, l'implantation",
                 "exemple": "Der Standort Hamburg sucht Ingenieure.",
                 "exemple_fr": "Le site de Hambourg recrute des ingénieurs."},
                {"de": "die Abteilung, -en", "fr": "le service (d'entreprise)",
                 "exemple": "Ich arbeite in der Abteilung für Marketing.",
                 "exemple_fr": "Je travaille au service marketing."},
                {"de": "der Betrieb, -e", "fr": "l'entreprise (unité de production)",
                 "exemple": "Der Betrieb hat achtzig Mitarbeiter.",
                 "exemple_fr": "L'entreprise compte quatre-vingts salariés."},
                {"de": "der Arbeitsplatz, -̈e", "fr": "le poste de travail",
                 "exemple": "Mein Arbeitsplatz ist am Fenster.",
                 "exemple_fr": "Mon poste de travail est près de la fenêtre."},
                {"de": "das Homeoffice", "fr": "le télétravail",
                 "exemple": "Ich arbeite zwei Tage im Homeoffice.",
                 "exemple_fr": "Je télétravaille deux jours par semaine."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe gestudiert.", "juste": "Ich habe studiert.",
             "pourquoi": "Les verbes en -ieren ne prennent jamais ge- au participe passé."},
            {"faux": "Ich studiere die Informatik.", "juste": "Ich studiere Informatik.",
             "pourquoi": "Les matières se disent sans article, comme les métiers : Ich studiere Informatik."},
            {"faux": "Ich mache ein Studium.", "juste": "Ich mache ein Praktikum / Ich studiere.",
             "pourquoi": "Le Studium se fait avec studieren, pas avec machen. Macht s'emploie pour une Ausbildung ou un Praktikum."},
            {"faux": "Ich suche einen Job (dans une candidature sérieuse).", "juste": "Ich suche eine Stelle.",
             "pourquoi": "der Job est familier. Pour une candidature, on écrit Stelle."},
        ],
        "dialogue": {
            "titre": "Im Studentenbüro — sich anmelden",
            "presentation": ("Une étudiante s'inscrit au secrétariat de la faculté. "
                             "Vouvoiement."),
            "lignes": [
                {"qui": "Die Sekretärin", "de": "Guten Tag! Was kann ich für Sie tun?",
                 "fr": "Bonjour ! Que puis-je faire pour vous ?"},
                {"qui": "Ravaka", "de": "Guten Tag. Ich möchte mich für das Semester anmelden.",
                 "fr": "Bonjour. Je voudrais m'inscrire pour le semestre."},
                {"qui": "Die Sekretärin", "de": "Gern. Wie heißen Sie und was studieren Sie?",
                 "fr": "Volontiers. Comment vous appelez-vous et qu'étudiez-vous ?"},
                {"qui": "Ravaka", "de": "Ravaka Rakoto. Ich studiere Informatik, im dritten Semester.",
                 "fr": "Ravaka Rakoto. J'étudie l'informatique, au troisième semestre."},
                {"qui": "Die Sekretärin", "de": "Und Sie haben schon die Prüfungen gemacht?",
                 "fr": "Et vous avez déjà passé les examens ?"},
                {"qui": "Ravaka", "de": "Ja, zwei. Aber ich habe die dritte nicht bestanden.",
                 "fr": "Oui, deux. Mais je n'ai pas réussi le troisième."},
                {"qui": "Die Sekretärin", "de": "Das ist kein Problem. Sie können die Prüfung im Juli wiederholen.",
                 "fr": "Ce n'est pas un problème. Vous pouvez repasser l'examen en juillet."},
                {"qui": "Ravaka", "de": "Sehr gut. Und wo ist die Bibliothek?",
                 "fr": "Très bien. Et où est la bibliothèque ?"},
                {"qui": "Die Sekretärin", "de": "Gleich neben dem Eingang, im Erdgeschoss.",
                 "fr": "Juste à côté de l'entrée, au rez-de-chaussée."},
                {"qui": "Ravaka", "de": "Danke schön. Dann fange ich heute an!",
                 "fr": "Merci beaucoup. Alors je commence aujourd'hui !"},
                {"qui": "Die Sekretärin", "de": "Viel Erfolg!",
                 "fr": "Bonne chance !"},
            ],
            "explications": [
                {"expression": "Was kann ich für Sie tun?", "sens": "Que puis-je faire pour vous ?",
                 "note": "Formule d'accueil standard dans un service administratif. "
                         "Toujours au vouvoiement."},
                {"expression": "die Prüfung wiederholen", "sens": "repasser l'examen",
                 "note": "wiederholen signifie « refaire ». Ne pas confondre avec "
                         "wieder hören (entendre de nouveau)."},
                {"expression": "im Erdgeschoss", "sens": "au rez-de-chaussée",
                 "note": "En Allemagne, le rez-de-chaussée est l'Erdgeschoss ; le "
                         "1er étage se dit erster Stock."},
                {"expression": "Viel Erfolg!", "sens": "Bonne chance !",
                 "note": "Souhait standard avant un examen ou un entretien. On le "
                         "préfère à « Viel Glück », qui suggère que la chance décide."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Im Studentenbüro — sich anmelden',
                "presentation": (
                    "Une étudiante s'inscrit au secrétariat de la faculté. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Die Sekretärin', "de": 'Guten Tag! Was kann ich für Sie tun?', "fr": 'Bonjour ! Que puis-je faire pour vous ?'},
                    {"qui": 'Ravaka', "de": 'Guten Tag. Ich möchte mich für das Semester anmelden.', "fr": "Bonjour. Je voudrais m'inscrire pour le semestre."},
                    {"qui": 'Die Sekretärin', "de": 'Gern. Wie heißen Sie und was studieren Sie?', "fr": "Volontiers. Comment vous appelez-vous et qu'étudiez-vous ?"},
                    {"qui": 'Ravaka', "de": 'Ravaka Rakoto. Ich studiere Informatik, im dritten Semester.', "fr": "Ravaka Rakoto. J'étudie l'informatique, au troisième semestre."},
                    {"qui": 'Die Sekretärin', "de": 'Und Sie haben schon die Prüfungen gemacht?', "fr": 'Et vous avez déjà passé les examens ?'},
                    {"qui": 'Ravaka', "de": 'Ja, zwei. Aber ich habe die dritte nicht bestanden.', "fr": "Oui, deux. Mais je n'ai pas réussi le troisième."},
                    {"qui": 'Die Sekretärin', "de": 'Das ist kein Problem. Sie können die Prüfung im Juli wiederholen.', "fr": "Ce n'est pas un problème. Vous pouvez repasser l'examen en juillet."},
                    {"qui": 'Ravaka', "de": 'Sehr gut. Und wo ist die Bibliothek?', "fr": 'Très bien. Et où est la bibliothèque ?'},
                    {"qui": 'Die Sekretärin', "de": 'Gleich neben dem Eingang, im Erdgeschoss.', "fr": "Juste à côté de l'entrée, au rez-de-chaussée."},
                    {"qui": 'Ravaka', "de": 'Danke schön. Dann fange ich heute an!', "fr": "Merci beaucoup. Alors je commence aujourd'hui !"},
                    {"qui": 'Die Sekretärin', "de": 'Viel Erfolg!', "fr": 'Bonne chance !'},
                ],
                "explications": [
                    {"expression": 'Was kann ich für Sie tun?', "sens": 'Que puis-je faire pour vous ?', "note": "Formule d'accueil standard dans un service administratif. Toujours au vouvoiement."},
                    {"expression": 'die Prüfung wiederholen', "sens": "repasser l'examen", "note": 'wiederholen signifie « refaire ». Ne pas confondre avec wieder hören (entendre de nouveau).'},
                    {"expression": 'im Erdgeschoss', "sens": 'au rez-de-chaussée', "note": "En Allemagne, le rez-de-chaussée est l'Erdgeschoss ; le 1er étage se dit erster Stock."},
                    {"expression": 'Viel Erfolg!', "sens": 'Bonne chance !', "note": 'Souhait standard avant un examen ou un entretien. On le préfère à « Viel Glück », qui suggère que la chance décide.'},
                ],
            },
            {
                "titre": "Ein Praktikum bei einer Softwarefirma",
                "presentation": ("Un étudiant se renseigne sur un stage dans une "
                                 "entreprise. Vouvoiement professionnel."),
                "lignes": [
                    {"qui": "Herr Krause", "de": "Sie interessieren sich für unser Praktikum?",
                     "fr": "Le stage chez nous vous intéresse ?"},
                    {"qui": "Tovo", "de": "Ja, sehr. Ich studiere Informatik im fünften Semester.",
                     "fr": "Oui, beaucoup. J'étudie l'informatique au cinquième semestre."},
                    {"qui": "Herr Krause", "de": "Und was haben Sie schon gemacht?",
                     "fr": "Et qu'avez-vous déjà fait ?"},
                    {"qui": "Tovo", "de": "Ich habe ein Praktikum in einer Bank gemacht und zwei Apps programmiert.",
                     "fr": "J'ai fait un stage dans une banque et programmé deux applications."},
                    {"qui": "Herr Krause", "de": "Interessant. Wie lange können Sie bei uns bleiben?",
                     "fr": "Intéressant. Combien de temps pouvez-vous rester chez nous ?"},
                    {"qui": "Tovo", "de": "Drei Monate, von Juli bis September.",
                     "fr": "Trois mois, de juillet à septembre."},
                    {"qui": "Herr Krause", "de": "Und Sie sprechen Deutsch?",
                     "fr": "Et vous parlez allemand ?"},
                    {"qui": "Tovo", "de": "Ich lerne seit zwei Jahren. Mein Deutsch wird jeden Tag besser.",
                     "fr": "J'apprends depuis deux ans. Mon allemand s'améliore chaque jour."},
                    {"qui": "Herr Krause", "de": "Sehr gut. Schicken Sie uns bitte Ihre Unterlagen.",
                     "fr": "Très bien. Envoyez-nous vos documents s'il vous plaît."},
                    {"qui": "Tovo", "de": "Mache ich heute noch. Vielen Dank!",
                     "fr": "Je le fais aujourd'hui même. Merci beaucoup !"},
                ],
                "explications": [
                    {"expression": "sich interessieren für", "sens": "s'intéresser à",
                     "note": "Verbe pronominal + für + accusatif : Ich interessiere mich für das Praktikum."},
                    {"expression": "von Juli bis September", "sens": "de juillet à septembre",
                     "note": "von … bis … pour une durée. Pour les heures : von neun bis fünf."},
                    {"expression": "Mache ich heute noch.", "sens": "Je le fais aujourd'hui même.",
                     "note": "Tournure orale où le verbe passe en tête : le sujet reste sous-entendu."},
                ],
            },
        ],
        "resume": (
            "Trois chemins : **Studium** (université), **Ausbildung** (alternance), "
            "**Praktikum** (stage). Les matières se disent **sans article** : *Ich "
            "studiere Informatik*. Les verbes en **-ieren** ne prennent **jamais** "
            "ge- : *studiert*, pas *gestudiert*. Se présenter en trois temps : "
            "formation → expérience → projet. Et dans une candidature, on écrit "
            "**Stelle**, jamais *Job*."
        ),
        "essentiel": [
            "Studium · Ausbildung · Praktikum · Azubi · Praktikant",
            "Ich studiere Informatik (sans article)",
            "Participe des verbes en -ieren : studiert, organisiert, repariert",
            "Se présenter : formation → expérience → projet",
            "Stelle (candidature) ≠ Job (petit boulot)",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c10-l02",
        "ordre": 2,
        "minutes": 32,
        "titre_de": "Wie war dein Tag? — Von einem Tag berichten",
        "titre_fr": "Comment s'est passée ta journée ? — Raconter une journée",
        "objectifs": [
            "Raconter une journée de travail au parfait.",
            "Employer correctement haben et sein comme auxiliaires.",
            "Distinguer les verbes de position et de mouvement.",
            "Enchaîner les étapes d'une journée.",
        ],
        "intro": (
            "Raconter sa journée est l'exercice le plus fréquent d'un entretien de "
            "stage ou d'un cours d'allemand. Le parfait a été installé au chapitre "
            "6 ; ici, on l'emploie pour un récit suivi, en choisissant le bon "
            "auxiliaire. C'est le point où l'on se trompe le plus : **sein** pour "
            "les déplacements et les changements d'état, **haben** pour tout le "
            "reste."
        ),
        "explication": [
            {
                "titre": "1. Rappel : la place du participe",
                "texte": (
                    "Le participe passé va **à la fin** de la phrase :\n"
                    "- *Ich **habe** heute Morgen einen Termin **gehabt**.*\n"
                    "- *Ich **bin** um sieben **aufgestanden**.*\n"
                    "- *Am Abend **habe** ich noch zwei Stunden **gearbeitet**.*\n\n"
                    "Si la phrase est introduite par un complément, le sujet passe "
                    "après l'auxiliaire : *Am Abend **habe ich** …* et non *Am Abend "
                    "ich habe …*.\n\n"
                    "**Les marqueurs de temps du récit** : *zuerst* (d'abord), *dann* "
                    "(ensuite), *danach* (après cela), *anschließend* (à la suite), "
                    "*zum Schluss* (pour finir), *schließlich* (enfin)."
                ),
            },
            {
                "titre": "2. haben ou sein — la règle",
                "texte": (
                    "**sein** s'emploie avec :\n"
                    "1. **les déplacements d'un point A à un point B** : *gehen, "
                    "fahren, kommen, fliegen, reisen, laufen*\n"
                    "   → *Ich **bin** zur Arbeit **gefahren**.*\n"
                    "2. **les changements d'état** : *aufstehen* (se lever), "
                    "*einschlafen* (s'endormir), *aufwachen* (se réveiller), "
                    "*sterben* (mourir), *wachsen* (grandir)\n"
                    "   → *Ich **bin** um sechs **aufgestanden**.*\n"
                    "3. **deux verbes irréguliers** : *sein* et *bleiben*\n"
                    "   → *Ich **bin** zu Hause **geblieben**.* · *Ich **bin** in "
                    "Hamburg **gewesen**.*\n\n"
                    "**haben** s'emploie avec **tout le reste** : les verbes "
                    "transitifs, les verbes d'état, les verbes en -ieren.\n"
                    "   → *Ich **habe** einen Bericht **geschrieben**.* · *Ich **habe** "
                    "drei Stunden **gearbeitet**.*\n\n"
                    "**Piège classique** : *fahren* et *gehen* prennent **sein**, "
                    "même sans complément exprimé. *Ich bin nach Hause gegangen.* "
                    "Mais *ich habe das Auto gefahren* (conduire un véhicule, "
                    "transitif) prend **haben**."
                ),
            },
            {
                "titre": "3. Les verbes séparables au parfait",
                "texte": (
                    "La particule reste collée au participe : **auf**gestanden, "
                    "**ein**gekauft, **an**gerufen, **zurück**gerufen, "
                    "**fern**gesehen.\n\n"
                    "| Infinitif | Parfait |\n|---|---|\n"
                    "| aufstehen | ist aufgestanden |\n"
                    "| anfangen | hat angefangen |\n"
                    "| anrufen | hat angerufen |\n"
                    "| einkaufen | hat eingekauft |\n"
                    "| aufhören | hat aufgehört |\n"
                    "| fernsehen | hat ferngesehen |\n"
                    "| mitkommen | ist mitgekommen |\n\n"
                    "**Verbes inséparables** — pas de ge- du tout : *besuchen → "
                    "besucht*, *verstehen → verstanden*, *bekommen → bekommen*, "
                    "*erklären → erklärt*, *vergessen → vergessen*.\n"
                    "→ *Ich **habe** die Bibliothek **besucht**.* (jamais *gebesucht*)"
                ),
            },
            {
                "titre": "4. Raconter une journée — le modèle",
                "texte": (
                    "**Une journée de stage, au parfait :**\n\n"
                    "*Gestern **bin** ich um sechs Uhr **aufgestanden**. Zuerst **habe** "
                    "ich gefrühstückt, dann **bin** ich mit dem Fahrrad ins Büro "
                    "**gefahren**. Um acht Uhr **hat** die Besprechung "
                    "**angefangen**. Ich **habe** zwei Stunden E-Mails "
                    "**geschrieben** und einen Bericht **vorbereitet**. Am Mittag "
                    "**habe** ich mit meiner Kollegin **gegessen**. Danach **habe** "
                    "ich einen Kunden **angerufen**. Um sechs Uhr **bin** ich nach "
                    "Hause **gegangen*, und am Abend **habe** ich noch Deutsch "
                    "**gelernt**.*\n\n"
                    "**Compter les occurrences** : sept fois *haben*, trois fois "
                    "*sein*. Chaque *sein* correspond à un déplacement ou à un "
                    "changement d'état (aufstehen, fahren, gehen)."
                ),
            },
            {
                "titre": "5. Les verbes de position et de mouvement",
                "texte": (
                    "Deux familles à ne pas confondre — elles changent d'auxiliaire "
                    "et, pour certaines, de sens.\n\n"
                    "| Verbe d'état | Verbe de mouvement |\n|---|---|\n"
                    "| **stehen** (être debout) | **stellen** (mettre debout) |\n"
                    "| **liegen** (être couché, posé) | **legen** (poser) |\n"
                    "| **sitzen** (être assis) | **setzen** (asseoir) |\n"
                    "| **hängen** (être suspendu) | **hängen** (accrocher) |\n\n"
                    "Au parfait :\n"
                    "- *Die Flasche **hat** auf dem Tisch **gestanden**.*\n"
                    "- *Ich **habe** die Flasche auf den Tisch **gestellt**.*\n"
                    "- *Ich **habe** den ganzen Tag **gesessen**.* — J'ai été assis "
                    "toute la journée.\n"
                    "- *Ich **habe** mich auf den Stuhl **gesetzt**.* — Je me suis assis.\n\n"
                    "**Note** : *sitzen* et *stehen* prennent **haben**, pas sein — "
                    "ce sont des verbes d'état, pas de déplacement."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — le récit",
            "points": [
                {"son": "aufgestanden", "explication": "« AOUF-gué-chtan-den » — le "
                                                       "participe porte l'accent sur la particule.",
                 "exemples": ["aufgestanden → AOUF-gué-chtan-den",
                              "eingekauft → AÏN-gué-kaouft",
                              "angerufen → AN-gué-rou-fen"]},
                {"son": "ge-", "explication": "Toujours « gué- », jamais « jé- ».",
                 "exemples": ["gemacht → gué-MACHT", "gegessen → gué-GUÈS-sen",
                              "gearbeitet → gué-AR-baï-tet"]},
                {"son": "-iert", "explication": "« -irt » : i long, t final bien marqué.",
                 "exemples": ["studiert → chtou-DIRT", "organisiert → or-ga-ni-ZIRT",
                              "funktioniert → founk-tsio-NIRT"]},
                {"son": "geblieben", "explication": "« gué-BLI-ben » — ie long.",
                 "exemples": ["geblieben → gué-BLI-ben", "geschrieben → gué-CHRI-ben",
                              "geliehen → gué-LI-en"]},
                {"son": "Schließlich", "explication": "« CHLICH-lich » — deux chuintements doux.",
                 "exemples": ["schließlich → CHLICH-lich", "zuerst → tsou-ÈRST",
                              "danach → da-NACH"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — raconter une journée",
            "entrees": [
                {"de": "aufstehen (steht auf)", "fr": "se lever",
                 "exemple": "Ich bin um sechs aufgestanden.", "exemple_fr": "Je me suis levé à six heures."},
                {"de": "aufwachen (wacht auf)", "fr": "se réveiller",
                 "exemple": "Ich bin um fünf aufgewacht.", "exemple_fr": "Je me suis réveillé à cinq heures."},
                {"de": "einschlafen (schläft ein)", "fr": "s'endormir",
                 "exemple": "Ich bin schnell eingeschlafen.", "exemple_fr": "Je me suis vite endormi."},
                {"de": "anfangen (fängt an)", "fr": "commencer",
                 "exemple": "Die Besprechung hat um acht angefangen.",
                 "exemple_fr": "La réunion a commencé à huit heures."},
                {"de": "aufhören (hört auf)", "fr": "arrêter, cesser",
                 "exemple": "Ich habe um sechs aufgehört.", "exemple_fr": "J'ai arrêté à six heures."},
                {"de": "vorbereiten (bereitet vor)", "fr": "préparer",
                 "exemple": "Ich habe den Bericht vorbereitet.", "exemple_fr": "J'ai préparé le rapport."},
                {"de": "der Bericht, -e", "fr": "le rapport",
                 "exemple": "Der Bericht ist fertig.", "exemple_fr": "Le rapport est prêt."},
                {"de": "die Besprechung, -en", "fr": "la réunion",
                 "exemple": "Die Besprechung dauert eine Stunde.",
                 "exemple_fr": "La réunion dure une heure."},
                {"de": "der Kunde, -n / die Kundin", "fr": "le client / la cliente",
                 "exemple": "Ich habe einen Kunden angerufen.", "exemple_fr": "J'ai appelé un client."},
                {"de": "die E-Mail schreiben", "fr": "écrire un e-mail",
                 "exemple": "Ich habe zehn E-Mails geschrieben.", "exemple_fr": "J'ai écrit dix e-mails."},
                {"de": "besuchen (besucht)", "fr": "rendre visite, fréquenter",
                 "exemple": "Ich habe die Universität besucht.", "exemple_fr": "J'ai fréquenté l'université."},
                {"de": "verstehen (versteht)", "fr": "comprendre",
                 "exemple": "Ich habe alles verstanden.", "exemple_fr": "J'ai tout compris."},
                {"de": "bekommen (bekommt)", "fr": "recevoir, obtenir",
                 "exemple": "Ich habe eine Antwort bekommen.", "exemple_fr": "J'ai reçu une réponse."},
                {"de": "erklären (erklärt)", "fr": "expliquer",
                 "exemple": "Der Chef hat das Projekt erklärt.", "exemple_fr": "Le chef a expliqué le projet."},
                {"de": "vergessen (vergisst)", "fr": "oublier",
                 "exemple": "Ich habe den Termin vergessen.", "exemple_fr": "J'ai oublié le rendez-vous."},
                {"de": "zuerst", "fr": "d'abord",
                 "exemple": "Zuerst habe ich gefrühstückt.", "exemple_fr": "D'abord, j'ai pris le petit-déjeuner."},
                {"de": "dann / danach", "fr": "ensuite / après cela",
                 "exemple": "Danach bin ich ins Büro gefahren.", "exemple_fr": "Après cela, je suis allé au bureau."},
                {"de": "zum Schluss", "fr": "pour finir",
                 "exemple": "Zum Schluss habe ich aufgeräumt.", "exemple_fr": "Pour finir, j'ai rangé."},
                {"de": "schließlich", "fr": "finalement",
                 "exemple": "Schließlich bin ich nach Hause gegangen.", "exemple_fr": "Finalement, je suis rentré."},
                {"de": "die Pause, -n", "fr": "la pause",
                 "exemple": "Wir haben eine Pause gemacht.", "exemple_fr": "Nous avons fait une pause."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe nach Hause gegangen.", "juste": "Ich bin nach Hause gegangen.",
             "pourquoi": "gehen est un déplacement : auxiliaire sein."},
            {"faux": "Ich bin drei Stunden gearbeitet.", "juste": "Ich habe drei Stunden gearbeitet.",
             "pourquoi": "arbeiten n'est pas un déplacement : auxiliaire haben."},
            {"faux": "Ich habe die Bibliothek gebesucht.", "juste": "Ich habe die Bibliothek besucht.",
             "pourquoi": "besuchen est inséparable : le participe ne prend jamais ge-."},
            {"faux": "Ich habe gestanden um sechs Uhr. (pour « je me suis levé »)", "juste": "Ich bin um sechs Uhr aufgestanden.",
             "pourquoi": "stehen signifie être debout (état). Se lever est aufstehen, un changement d'état avec sein."},
        ],
        "dialogue": {
            "titre": "Was hast du gestern gemacht?",
            "presentation": ("Deux colocataires racontent leur journée. Tutoiement."),
            "lignes": [
                {"qui": "Mia", "de": "Und? Wie war dein Tag?",
                 "fr": "Alors ? Comment s'est passée ta journée ?"},
                {"qui": "Tovo", "de": "Anstrengend! Ich bin um halb sechs aufgestanden.",
                 "fr": "Épuisante ! Je me suis levé à cinq heures et demie."},
                {"qui": "Mia", "de": "So früh? Warum das denn?",
                 "fr": "Si tôt ? Mais pourquoi ?"},
                {"qui": "Tovo", "de": "Ich habe einen Vortrag vorbereitet. Der Chef hat ihn um neun sehen wollen.",
                 "fr": "Je préparais une présentation. Le chef a voulu la voir à neuf heures."},
                {"qui": "Mia", "de": "Und? Ist es gut gelaufen?",
                 "fr": "Et alors ? Ça s'est bien passé ?"},
                {"qui": "Tovo", "de": "Ja! Er hat gesagt: « Sehr gute Arbeit. »",
                 "fr": "Oui ! Il a dit : « Très bon travail. »"},
                {"qui": "Mia", "de": "Super! Ich habe nur E-Mails geschrieben und zwei Kunden angerufen.",
                 "fr": "Super ! Moi, j'ai seulement écrit des e-mails et appelé deux clients."},
                {"qui": "Tovo", "de": "Und abends? Bist du noch ausgegangen?",
                 "fr": "Et le soir ? Tu es encore sortie ?"},
                {"qui": "Mia", "de": "Nein, ich bin zu Hause geblieben und habe ferngesehen.",
                 "fr": "Non, je suis restée à la maison et j'ai regardé la télé."},
                {"qui": "Tovo", "de": "Vernünftig. Ich bin um zehn ins Bett gegangen — völlig fertig.",
                 "fr": "Raisonnable. Moi, je me suis couché à dix heures — complètement épuisé."},
            ],
            "explications": [
                {"expression": "Warum das denn?", "sens": "Mais pourquoi ?",
                 "note": "denn renforce la question, sans la rendre agressive. Très "
                         "fréquent à l'oral."},
                {"expression": "Ist es gut gelaufen?", "sens": "Ça s'est bien passé ?",
                 "note": "es läuft gut / schlecht pour un événement. gelaufen est le "
                         "participe de laufen (ici au sens figuré)."},
                {"expression": "völlig fertig", "sens": "complètement épuisé",
                 "note": "fertig seul signifie « prêt » ; avec völlig, il signifie "
                         "« épuisé ». Le contexte tranche."},
                {"expression": "vernünftig", "sens": "raisonnable, sage",
                 "note": "Qualifie une décision sensée. Se dit aussi d'une personne."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Was hast du gestern gemacht?',
                "presentation": (
                    'Deux colocataires racontent leur journée. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Mia', "de": 'Und? Wie war dein Tag?', "fr": "Alors ? Comment s'est passée ta journée ?"},
                    {"qui": 'Tovo', "de": 'Anstrengend! Ich bin um halb sechs aufgestanden.', "fr": 'Épuisante ! Je me suis levé à cinq heures et demie.'},
                    {"qui": 'Mia', "de": 'So früh? Warum das denn?', "fr": 'Si tôt ? Mais pourquoi ?'},
                    {"qui": 'Tovo', "de": 'Ich habe einen Vortrag vorbereitet. Der Chef hat ihn um neun sehen wollen.', "fr": 'Je préparais une présentation. Le chef a voulu la voir à neuf heures.'},
                    {"qui": 'Mia', "de": 'Und? Ist es gut gelaufen?', "fr": "Et alors ? Ça s'est bien passé ?"},
                    {"qui": 'Tovo', "de": 'Ja! Er hat gesagt: « Sehr gute Arbeit. »', "fr": 'Oui ! Il a dit : « Très bon travail. »'},
                    {"qui": 'Mia', "de": 'Super! Ich habe nur E-Mails geschrieben und zwei Kunden angerufen.', "fr": "Super ! Moi, j'ai seulement écrit des e-mails et appelé deux clients."},
                    {"qui": 'Tovo', "de": 'Und abends? Bist du noch ausgegangen?', "fr": 'Et le soir ? Tu es encore sortie ?'},
                    {"qui": 'Mia', "de": 'Nein, ich bin zu Hause geblieben und habe ferngesehen.', "fr": "Non, je suis restée à la maison et j'ai regardé la télé."},
                    {"qui": 'Tovo', "de": 'Vernünftig. Ich bin um zehn ins Bett gegangen — völlig fertig.', "fr": 'Raisonnable. Moi, je me suis couché à dix heures — complètement épuisé.'},
                ],
                "explications": [
                    {"expression": 'Warum das denn?', "sens": 'Mais pourquoi ?', "note": "denn renforce la question, sans la rendre agressive. Très fréquent à l'oral."},
                    {"expression": 'Ist es gut gelaufen?', "sens": "Ça s'est bien passé ?", "note": 'es läuft gut / schlecht pour un événement. gelaufen est le participe de laufen (ici au sens figuré).'},
                    {"expression": 'völlig fertig', "sens": 'complètement épuisé', "note": 'fertig seul signifie « prêt » ; avec völlig, il signifie « épuisé ». Le contexte tranche.'},
                    {"expression": 'vernünftig', "sens": 'raisonnable, sage', "note": "Qualifie une décision sensée. Se dit aussi d'une personne."},
                ],
            },
            {
                "titre": "Ein Tag im Büro — der Bericht",
                "presentation": ("Un employé raconte sa journée à sa sœur, au "
                                 "téléphone. Tutoiement."),
                "lignes": [
                    {"qui": "Lena", "de": "Na, wie war's im Büro?",
                     "fr": "Alors, comment c'était au bureau ?"},
                    {"qui": "Jonas", "de": "Streng. Ich habe von acht bis sechs gearbeitet.",
                     "fr": "Intense. J'ai travaillé de huit heures à six heures."},
                    {"qui": "Lena", "de": "Und was hast du genau gemacht?",
                     "fr": "Et qu'est-ce que tu as fait exactement ?"},
                    {"qui": "Jonas", "de": "Zuerst habe ich den Bericht geschrieben, dann habe ich zwei Kunden angerufen.",
                     "fr": "D'abord j'ai écrit le rapport, ensuite j'ai appelé deux clients."},
                    {"qui": "Lena", "de": "Und die Besprechung? Ist sie gut gelaufen?",
                     "fr": "Et la réunion ? Elle s'est bien passée ?"},
                    {"qui": "Jonas", "de": "Nicht so gut. Der Chef ist zu spät gekommen.",
                     "fr": "Pas très bien. Le chef est arrivé en retard."},
                    {"qui": "Lena", "de": "Oh nein. Und dann?",
                     "fr": "Oh non. Et ensuite ?"},
                    {"qui": "Jonas", "de": "Dann haben wir alles diskutiert und einen neuen Termin gemacht.",
                     "fr": "Ensuite nous avons tout discuté et fixé un nouveau rendez-vous."},
                    {"qui": "Lena", "de": "Immerhin. Bist du jetzt zu Hause?",
                     "fr": "C'est déjà ça. Tu es rentré maintenant ?"},
                    {"qui": "Jonas", "de": "Ja, ich bin gerade gekommen. Ich bin völlig fertig!",
                     "fr": "Oui, je viens d'arriver. Je suis complètement épuisé !"},
                ],
                "explications": [
                    {"expression": "Na, wie war's?", "sens": "Alors, comment c'était ?",
                     "note": "wie war's = wie war es. Formule orale très courante."},
                    {"expression": "Streng", "sens": "dur, intense",
                     "note": "Se dit d'une journée de travail chargée, ou d'un "
                             "professeur sévère. Ici : journée éprouvante."},
                    {"expression": "gerade", "sens": "juste, à l'instant",
                     "note": "Ich bin gerade gekommen = je viens d'arriver. Ne pas "
                             "confondre avec gleich (tout de suite)."},
                ],
            },
        ],
        "resume": (
            "Le participe va **à la fin**. L'auxiliaire est **sein** pour les "
            "déplacements (gehen, fahren, kommen) et les changements d'état "
            "(aufstehen, einschlafen), plus sein et bleiben ; **haben** pour tout "
            "le reste. Les verbes séparables gardent leur particule devant : "
            "*aufgestanden*, *angerufen*. Les verbes inséparables (be-, ver-, er-) "
            "et en -ieren ne prennent **jamais** ge-. Enfin, *sitzen* et *stehen* "
            "sont des états : auxiliaire **haben**."
        ),
        "essentiel": [
            "sein : gehen, fahren, kommen, aufstehen, einschlafen, sein, bleiben",
            "haben : tout le reste, y compris arbeiten, sitzen, stehen",
            "Participe séparable : aufgestanden, angerufen, eingekauft",
            "Jamais de ge- avec be-, ver-, er- et -ieren : besucht, verstanden, studiert",
            "Marqueurs : zuerst → dann → danach → zum Schluss",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c10-l03",
        "ordre": 3,
        "minutes": 32,
        "titre_de": "Telefonieren und nachfragen — Studium und Beruf",
        "titre_fr": "Téléphoner et se renseigner — études et métiers",
        "objectifs": [
            "Téléphoner pour se renseigner sur une formation ou un poste.",
            "Poser des questions précises et reformuler.",
            "Comprendre une réponse administrative au téléphone.",
            "Laisser un message et confirmer par écrit.",
        ],
        "intro": (
            "Au téléphone, sans les lèvres ni les gestes, l'allemand administratif "
            "devient vite opaque. Cette leçon donne les formules fixes d'un appel "
            "de renseignement — comment se présenter, demander à qui l'on parle, "
            "faire répéter, reformuler et laisser un message. Ce sont les mêmes "
            "phrases dans une université, une entreprise ou un service public."
        ),
        "explication": [
            {
                "titre": "1. Ouvrir l'appel — les formules fixes",
                "texte": (
                    "**Celui qui reçoit** se présente en trois mots : *établissement, "
                    "nom, bonjour*. Jamais *Hallo* au téléphone professionnel.\n"
                    "> *Universität Hamburg, Weber, guten Tag.*\n"
                    "> *Firma Bosch, Personalabteilung, Schmidt. Guten Tag.*\n\n"
                    "**Celui qui appelle** se présente de la même façon :\n"
                    "> *Guten Tag. Mein Name ist Rakoto. Ich rufe wegen der "
                    "Stellenanzeige an.*\n\n"
                    "**Demander son interlocuteur** :\n"
                    "- *Kann ich bitte mit Herrn Weber sprechen?*\n"
                    "- *Spreche ich mit Frau Doktor Klein?*\n"
                    "- *Sind Sie Herr Krause?*\n\n"
                    "**Réponses** :\n"
                    "- *Am Apparat.* — Lui-même / c'est moi.\n"
                    "- *Einen Moment, bitte, ich verbinde.* — Un instant, je vous passe.\n"
                    "- *Es tut mir leid, er ist nicht im Haus.* — Il n'est pas là.\n"
                    "- *Möchten Sie eine Nachricht hinterlassen?* — Voulez-vous laisser un message ?"
                ),
            },
            {
                "titre": "2. Faire répéter et reformuler",
                "texte": (
                    "Demander de répéter n'est pas impoli — c'est professionnel : "
                    "mieux vaut une précision demandée qu'une erreur commise.\n\n"
                    "| Formule | Sens |\n|---|---|\n"
                    "| **Wie bitte?** | Pardon ? (neutre) |\n"
                    "| **Könnten Sie das bitte wiederholen?** | Pourriez-vous répéter ? |\n"
                    "| **Könnten Sie bitte langsamer sprechen?** | Pourriez-vous parler plus lentement ? |\n"
                    "| **Wie schreibt man das?** | Comment cela s'écrit-il ? |\n"
                    "| **Habe ich das richtig verstanden: … ?** | Ai-je bien compris : … ? |\n"
                    "| **Sie meinen also, dass … ?** | Vous voulez donc dire que … ? |\n\n"
                    "**Reformuler** est la compétence la plus utile : on répète "
                    "l'information avec ses propres mots et on attend confirmation. "
                    "> *— Der Termin ist am Donnerstag um 14 Uhr.*\n"
                    "> *— Habe ich das richtig verstanden: Donnerstag, 14 Uhr?*\n"
                    "> *— Genau.*"
                ),
            },
            {
                "titre": "3. Les questions d'un appel de renseignement",
                "texte": (
                    "**Sur une formation** :\n"
                    "- *Welche Voraussetzungen braucht man für das Studium?* — Quelles "
                    "conditions faut-il ?\n"
                    "- *Wann ist der Bewerbungsschluss?* — Quand est la date limite de "
                    "candidature ?\n"
                    "- *Wie lange dauert die Ausbildung?* — Combien de temps dure la formation ?\n"
                    "- *Kostet das Studium etwas?* — Les études coûtent-elles quelque chose ?\n\n"
                    "**Sur un poste** :\n"
                    "- *Ist die Stelle noch frei?*\n"
                    "- *Wie viele Stunden pro Woche sind es?* — Combien d'heures par semaine ?\n"
                    "- *Ab wann soll die Stelle besetzt werden?* — À partir de quand le "
                    "poste doit-il être pourvu ?\n"
                    "- *An wen soll ich die Unterlagen schicken?* — À qui envoyer les documents ?\n"
                    "- *Gibt es eine Probezeit?*\n\n"
                    "**Sur un rendez-vous** :\n"
                    "- *Könnten wir einen Termin vereinbaren?*\n"
                    "- *Hätten Sie nächste Woche Zeit?*\n"
                    "- *Passt es Ihnen am Dienstag um zehn?* — Le mardi à dix vous convient-il ?"
                ),
            },
            {
                "titre": "4. Laisser un message",
                "texte": (
                    "Structure en quatre temps : qui, pourquoi, quoi, comment vous "
                    "joindre.\n\n"
                    "> *Guten Tag, hier ist Ravaka Rakoto. Ich rufe wegen der Stelle "
                    "als Informatikerin an. Könnten Sie mich bitte zurückrufen? Meine "
                    "Nummer ist null eins sieben sechs, vier fünf sechs sieben acht. "
                    "Vielen Dank und auf Wiederhören.*\n\n"
                    "**Vocabulaire du message** : *die Nachricht* (le message), "
                    "*zurückrufen* (rappeler), *die Durchwahl* (le poste interne), "
                    "*die Mailbox* (la messagerie), *erreichbar sein* (être joignable).\n"
                    "- *Wann sind Sie erreichbar?* — Quand êtes-vous joignable ?\n"
                    "- *Ich bin vormittags erreichbar.* — Je suis joignable le matin.\n\n"
                    "**Confirmer par écrit** — toujours après un appel important :\n"
                    "> *Betreff: Telefonat vom 12. Mai — Zusammenfassung*\n"
                    "> *Sehr geehrte Frau Weber, vielen Dank für das Gespräch. Wie "
                    "besprochen sende ich Ihnen meine Unterlagen bis Freitag. Mit "
                    "freundlichen Grüßen, Ravaka Rakoto*\n\n"
                    "**Wie besprochen** (comme convenu) est la formule qui fait le lien "
                    "entre l'appel et l'écrit."
                ),
            },
            {
                "titre": "5. La politesse téléphonique allemande",
                "texte": (
                    "Quelques habitudes qui surprennent :\n\n"
                    "1. **On se nomme immédiatement.** Ne pas donner son nom au début "
                    "d'un appel professionnel est considéré comme impoli.\n"
                    "2. **Pas de « Hallo » professionnel.** *Hallo* est réservé aux "
                    "amis et à la famille. Au travail : *Guten Tag*.\n"
                    "3. **On annonce pourquoi on appelle** dans la première phrase. "
                    "L'interlocuteur doit savoir en dix secondes de quoi il s'agit.\n"
                    "4. **On termine par une formule** : *Vielen Dank, auf "
                    "Wiederhören* — jamais un simple *Tschüss* dans un cadre "
                    "administratif.\n"
                    "5. **On rappelle** si l'on a promis de le faire. Un rendez-vous "
                    "téléphonique non tenu se remarque."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — au téléphone",
            "points": [
                {"son": "Durchwahl", "explication": "« DOURCH-vall » — le ch final est "
                                                    "raclé, le w se prononce v.",
                 "exemples": ["Durchwahl → DOURCH-vall", "Wahl → vall", "wählen → VÈ-len"]},
                {"son": "Apparat", "explication": "« a-pa-RAT » — accent sur la dernière syllabe.",
                 "exemples": ["Apparat → a-pa-RAT", "Telefonat → té-lé-fo-NAT",
                              "Vertrag → fèr-TRAK"]},
                {"son": "erreichbar", "explication": "« èr-RAÏCH-bar » — le ch après le ï est doux.",
                 "exemples": ["erreichbar → èr-RAÏCH-bar", "gleich → glaïch",
                              "sprechen → CHPRÉ-chen"]},
                {"son": "Nachricht", "explication": "« NA-chricht » — accent sur la première syllabe.",
                 "exemples": ["Nachricht → NA-chricht", "richtig → RICH-tich",
                              "sprechen → CHPRÉ-chen"]},
                {"son": "Sehr geehrte", "explication": "« zér gué-ÉR-te » — le g de geehrte se "
                                                      "prononce « gu » (voyelle qui suit).",
                 "exemples": ["Sehr geehrte → zér gué-ÉR-te", "gern → guèrn",
                              "geben → GUÉ-ben"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — téléphone administratif",
            "entrees": [
                {"de": "anrufen (ruft an)", "fr": "appeler (au téléphone)",
                 "exemple": "Ich rufe morgen die Universität an.",
                 "exemple_fr": "J'appelle l'université demain."},
                {"de": "zurückrufen (ruft zurück)", "fr": "rappeler",
                 "exemple": "Ich rufe Sie um zwei zurück.", "exemple_fr": "Je vous rappelle à deux heures."},
                {"de": "verbinden (verbindet)", "fr": "passer (un appel)",
                 "exemple": "Ich verbinde Sie mit Frau Weber.",
                 "exemple_fr": "Je vous passe Madame Weber."},
                {"de": "die Durchwahl, -en", "fr": "le poste (numéro interne)",
                 "exemple": "Meine Durchwahl ist 214.", "exemple_fr": "Mon poste est le 214."},
                {"de": "die Nachricht, -en", "fr": "le message",
                 "exemple": "Möchten Sie eine Nachricht hinterlassen?",
                 "exemple_fr": "Voulez-vous laisser un message ?"},
                {"de": "hinterlassen (hinterlässt)", "fr": "laisser (un message)",
                 "exemple": "Ich habe eine Nachricht hinterlassen.",
                 "exemple_fr": "J'ai laissé un message."},
                {"de": "erreichbar", "fr": "joignable",
                 "exemple": "Wann sind Sie erreichbar?", "exemple_fr": "Quand êtes-vous joignable ?"},
                {"de": "der Termin vereinbaren", "fr": "fixer un rendez-vous",
                 "exemple": "Können wir einen Termin vereinbaren?",
                 "exemple_fr": "Pouvons-nous fixer un rendez-vous ?"},
                {"de": "der Bewerbungsschluss", "fr": "la date limite de candidature",
                 "exemple": "Der Bewerbungsschluss ist der 31. Mai.",
                 "exemple_fr": "La date limite de candidature est le 31 mai."},
                {"de": "die Voraussetzung, -en", "fr": "la condition préalable",
                 "exemple": "Welche Voraussetzungen braucht man?",
                 "exemple_fr": "Quelles conditions faut-il ?"},
                {"de": "die Personalabteilung, -en", "fr": "le service du personnel",
                 "exemple": "Ich rufe die Personalabteilung an.",
                 "exemple_fr": "J'appelle le service du personnel."},
                {"de": "die Besetzung, -en", "fr": "l'attribution (d'un poste)",
                 "exemple": "Ab wann ist die Stelle zur Besetzung frei?",
                 "exemple_fr": "À partir de quand le poste est-il à pourvoir ?"},
                {"de": "Wie bitte?", "fr": "Pardon ?",
                 "exemple": "Wie bitte? Könnten Sie das wiederholen?",
                 "exemple_fr": "Pardon ? Pourriez-vous répéter ?"},
                {"de": "Wie schreibt man das?", "fr": "Comment cela s'écrit-il ?",
                 "exemple": "Rakoto — wie schreibt man das?",
                 "exemple_fr": "Rakoto — comment cela s'écrit-il ?"},
                {"de": "Habe ich das richtig verstanden?", "fr": "Ai-je bien compris ?",
                 "exemple": "Habe ich das richtig verstanden: Montag, acht Uhr?",
                 "exemple_fr": "Ai-je bien compris : lundi, huit heures ?"},
                {"de": "Sie meinen also, dass …", "fr": "Vous voulez donc dire que …",
                 "exemple": "Sie meinen also, dass ich mich noch bewerben kann?",
                 "exemple_fr": "Vous voulez donc dire que je peux encore postuler ?"},
                {"de": "wie besprochen", "fr": "comme convenu",
                 "exemple": "Wie besprochen sende ich die Unterlagen.",
                 "exemple_fr": "Comme convenu, j'envoie les documents."},
                {"de": "Sehr geehrte Frau … / Sehr geehrter Herr …", "fr": "Madame / Monsieur (lettre formelle)",
                 "exemple": "Sehr geehrte Frau Weber, vielen Dank.", "exemple_fr": "Madame Weber, merci beaucoup."},
                {"de": "Mit freundlichen Grüßen", "fr": "Cordialement",
                 "exemple": "Mit freundlichen Grüßen, Ravaka Rakoto",
                 "exemple_fr": "Cordialement, Ravaka Rakoto"},
                {"de": "auf Wiederhören", "fr": "au revoir (au téléphone)",
                 "exemple": "Vielen Dank, auf Wiederhören!", "exemple_fr": "Merci beaucoup, au revoir !"},
            ],
        },
        "erreurs": [
            {"faux": "Hallo, wer ist da? (appel professionnel)", "juste": "Guten Tag, hier ist Rakoto. Spreche ich mit Frau Weber?",
             "pourquoi": "Hallo est réservé au privé. Au travail, on se nomme immédiatement et on emploie Guten Tag."},
            {"faux": "Ich habe ihn angerufen und ich will zurückrufen ihn.", "juste": "Ich habe ihn angerufen und ich rufe ihn zurück.",
             "pourquoi": "Au présent, zurückrufen se sépare : ich rufe … zurück. L'infinitif ne vient pas en fin de phrase après will."},
            {"faux": "Sehr geehrte Frau Weber! (avec point d'exclamation)", "juste": "Sehr geehrte Frau Weber,",
             "pourquoi": "Dans une lettre allemande, la formule d'appel se termine par une virgule, et le texte suivant commence par une minuscule."},
            {"faux": "Ich bin nicht im Haus (pour « je ne suis pas disponible »)", "juste": "Ich bin gerade nicht erreichbar.",
             "pourquoi": "« Nicht im Haus » se dit de quelqu'un qui est sorti du bâtiment. Pour l'indisponibilité, on emploie nicht erreichbar."},
        ],
        "dialogue": {
            "titre": "Ein Anruf bei der Personalabteilung",
            "presentation": ("Une candidate appelle au sujet d'une offre d'emploi. "
                             "Vouvoiement professionnel."),
            "lignes": [
                {"qui": "Die Firma", "de": "Techno GmbH, Personalabteilung, Weber, guten Tag.",
                 "fr": "Techno SARL, service du personnel, Weber, bonjour."},
                {"qui": "Ravaka", "de": "Guten Tag, Frau Weber. Mein Name ist Rakoto. Ich rufe wegen der Stellenanzeige an.",
                 "fr": "Bonjour, Madame Weber. Je m'appelle Rakoto. J'appelle au sujet de l'offre d'emploi."},
                {"qui": "Frau Weber", "de": "Ja, die Stelle als Informatikerin ist noch frei.",
                 "fr": "Oui, le poste d'informaticienne est encore libre."},
                {"qui": "Ravaka", "de": "Sehr gut. Welche Voraussetzungen brauchen Sie?",
                 "fr": "Très bien. Quelles conditions exigez-vous ?"},
                {"qui": "Frau Weber", "de": "Ein abgeschlossenes Studium und Deutschkenntnisse.",
                 "fr": "Des études terminées et des connaissances en allemand."},
                {"qui": "Ravaka", "de": "Habe ich das richtig verstanden: das Studium muss fertig sein?",
                 "fr": "Ai-je bien compris : les études doivent être terminées ?"},
                {"qui": "Frau Weber", "de": "Genau. Wann könnten Sie anfangen?",
                 "fr": "Exactement. Quand pourriez-vous commencer ?"},
                {"qui": "Ravaka", "de": "Ab dem ersten September, wenn es Ihnen passt.",
                 "fr": "À partir du 1er septembre, si cela vous convient."},
                {"qui": "Frau Weber", "de": "Gut. Schicken Sie uns bitte Ihre Unterlagen bis Freitag.",
                 "fr": "Bien. Envoyez-nous vos documents jusqu'à vendredi."},
                {"qui": "Ravaka", "de": "Mache ich. Und an wen soll ich sie schicken?",
                 "fr": "Je le fais. Et à qui dois-je les envoyer ?"},
                {"qui": "Frau Weber", "de": "An mich. Meine Durchwahl ist 214.", "fr": "À moi. Mon poste est le 214."},
            ],
            "explications": [
                {"expression": "Frau Weber, guten Tag", "sens": "Madame Weber, bonjour",
                 "note": "L'ordre est fixe : nom, puis salutation. Ne jamais dire "
                         "« Guten Tag, Weber »."},
                {"expression": "Habe ich das richtig verstanden?", "sens": "Ai-je bien compris ?",
                 "note": "La reformulation est une compétence attendue : elle évite "
                         "les malentendus et montre l'écoute."},
                {"expression": "wenn es Ihnen passt", "sens": "si cela vous convient",
                 "note": "passen + datif : passt es Ihnen? C'est la formule la plus "
                         "diplomatique pour proposer une date."},
                {"expression": "Durchwahl", "sens": "poste interne",
                 "note": "Quand on vous donne une Durchwahl, c'est qu'il faut "
                         "rappeler directement sans repasser par l'accueil."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Ein Anruf bei der Personalabteilung',
                "presentation": (
                    "Une candidate appelle au sujet d'une offre d'emploi. Vouvoiement professionnel."
                ),
                "lignes": [
                    {"qui": 'Die Firma', "de": 'Techno GmbH, Personalabteilung, Weber, guten Tag.', "fr": 'Techno SARL, service du personnel, Weber, bonjour.'},
                    {"qui": 'Ravaka', "de": 'Guten Tag, Frau Weber. Mein Name ist Rakoto. Ich rufe wegen der Stellenanzeige an.', "fr": "Bonjour, Madame Weber. Je m'appelle Rakoto. J'appelle au sujet de l'offre d'emploi."},
                    {"qui": 'Frau Weber', "de": 'Ja, die Stelle als Informatikerin ist noch frei.', "fr": "Oui, le poste d'informaticienne est encore libre."},
                    {"qui": 'Ravaka', "de": 'Sehr gut. Welche Voraussetzungen brauchen Sie?', "fr": 'Très bien. Quelles conditions exigez-vous ?'},
                    {"qui": 'Frau Weber', "de": 'Ein abgeschlossenes Studium und Deutschkenntnisse.', "fr": 'Des études terminées et des connaissances en allemand.'},
                    {"qui": 'Ravaka', "de": 'Habe ich das richtig verstanden: das Studium muss fertig sein?', "fr": 'Ai-je bien compris : les études doivent être terminées ?'},
                    {"qui": 'Frau Weber', "de": 'Genau. Wann könnten Sie anfangen?', "fr": 'Exactement. Quand pourriez-vous commencer ?'},
                    {"qui": 'Ravaka', "de": 'Ab dem ersten September, wenn es Ihnen passt.', "fr": 'À partir du 1er septembre, si cela vous convient.'},
                    {"qui": 'Frau Weber', "de": 'Gut. Schicken Sie uns bitte Ihre Unterlagen bis Freitag.', "fr": "Bien. Envoyez-nous vos documents jusqu'à vendredi."},
                    {"qui": 'Ravaka', "de": 'Mache ich. Und an wen soll ich sie schicken?', "fr": 'Je le fais. Et à qui dois-je les envoyer ?'},
                    {"qui": 'Frau Weber', "de": 'An mich. Meine Durchwahl ist 214.', "fr": 'À moi. Mon poste est le 214.'},
                ],
                "explications": [
                    {"expression": 'Frau Weber, guten Tag', "sens": 'Madame Weber, bonjour', "note": "L'ordre est fixe : nom, puis salutation. Ne jamais dire « Guten Tag, Weber »."},
                    {"expression": 'Habe ich das richtig verstanden?', "sens": 'Ai-je bien compris ?', "note": "La reformulation est une compétence attendue : elle évite les malentendus et montre l'écoute."},
                    {"expression": 'wenn es Ihnen passt', "sens": 'si cela vous convient', "note": "passen + datif : passt es Ihnen? C'est la formule la plus diplomatique pour proposer une date."},
                    {"expression": 'Durchwahl', "sens": 'poste interne', "note": "Quand on vous donne une Durchwahl, c'est qu'il faut rappeler directement sans repasser par l'accueil."},
                ],
            },
            {
                "titre": "Eine Nachricht auf der Mailbox",
                "presentation": ("Un étudiant laisse un message pour obtenir un "
                                 "rendez-vous avec un conseiller d'orientation. "
                                 "Vouvoiement."),
                "lignes": [
                    {"qui": "Die Mailbox", "de": "Sie haben folgende Nachricht: ",
                     "fr": "Vous avez le message suivant :"},
                    {"qui": "Tovo", "de": "Guten Tag, hier ist Tovo Rakoto.",
                     "fr": "Bonjour, ici Tovo Rakoto."},
                    {"qui": "Tovo", "de": "Ich rufe wegen eines Termins für die Studienberatung an.",
                     "fr": "J'appelle pour un rendez-vous avec le conseil d'orientation."},
                    {"qui": "Tovo", "de": "Ich studiere Informatik im fünften Semester.",
                     "fr": "J'étudie l'informatique au cinquième semestre."},
                    {"qui": "Tovo", "de": "Ich brauche Informationen über ein Praktikum im Ausland.",
                     "fr": "J'ai besoin d'informations sur un stage à l'étranger."},
                    {"qui": "Tovo", "de": "Könnten Sie mich bitte zurückrufen?",
                     "fr": "Pourriez-vous me rappeler, s'il vous plaît ?"},
                    {"qui": "Tovo", "de": "Meine Nummer ist null eins sieben sechs, vier fünf sechs sieben acht.",
                     "fr": "Mon numéro est le 0176 4567 8."},
                    {"qui": "Tovo", "de": "Ich bin vormittags erreichbar, bis zwölf Uhr.",
                     "fr": "Je suis joignable le matin, jusqu'à midi."},
                    {"qui": "Tovo", "de": "Vielen Dank und auf Wiederhören.",
                     "fr": "Merci beaucoup et au revoir."},
                    {"qui": "Die Mailbox", "de": "Nachricht gespeichert. Auf Wiederhören.",
                     "fr": "Message enregistré. Au revoir."},
                ],
                "explications": [
                    {"expression": "die Studienberatung", "sens": "le conseil / service d'orientation",
                     "note": "Service présent dans toutes les universités allemandes, gratuit."},
                    {"expression": "im Ausland", "sens": "à l'étranger",
                     "note": "das Ausland = l'étranger. Attention : im Ausland (neutre, datif)."},
                    {"expression": "Nachricht gespeichert", "sens": "Message enregistré",
                     "note": "Formule automatique des boîtes vocales. Utile à reconnaître."},
                ],
            },
        ],
        "resume": (
            "Au téléphone : **on se nomme immédiatement**, on dit *Guten Tag* et "
            "jamais *Hallo*, on annonce son motif dès la première phrase. Pour "
            "faire répéter : *Wie bitte?* · *Könnten Sie das wiederholen?* · *Wie "
            "schreibt man das?* Pour vérifier : *Habe ich das richtig verstanden: "
            "… ?* Pour laisser un message : nom → motif → demande de rappel → "
            "numéro → disponibilité. Et l'on termine par *auf Wiederhören*, puis "
            "l'on confirme par écrit avec *wie besprochen*."
        ),
        "essentiel": [
            "Se nommer dès le début : Guten Tag, hier ist … — jamais Hallo",
            "Könnten Sie das bitte wiederholen? · Wie schreibt man das?",
            "Habe ich das richtig verstanden: … ? (reformuler)",
            "Laisser un message : nom → motif → numéro → disponibilité",
            "Sehr geehrte Frau …, (virgule) puis minuscule · Mit freundlichen Grüßen",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c10", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : études et formation ----------------------------------------
_ex("c10-l01-ex01", "c10-l01", "qcm", "decouverte",
    "Choisissez le mot correct.",
    [
        {"q": "Les études supérieures à l'université :",
         "choix": ["die Ausbildung", "das Studium", "das Praktikum", "die Lehre"], "bonne": 1,
         "explication": "das Studium = les études supérieures ; die Ausbildung = la formation en alternance."},
        {"q": "Un stage de trois mois dans une entreprise :",
         "choix": ["das Studium", "die Ausbildung", "das Praktikum", "die Prüfung"], "bonne": 2,
         "explication": "das Praktikum = le stage."},
        {"q": "Un apprenti se dit :",
         "choix": ["der Azubi", "der Student", "der Praktikant", "der Professor"], "bonne": 0,
         "explication": "der Azubi, abréviation de Auszubildender."},
        {"q": "Quel est le participe correct de « studieren » ?",
         "choix": ["gestudiert", "studiert", "studierte", "studiere"], "bonne": 1,
         "explication": "Les verbes en -ieren ne prennent jamais ge- : studiert."},
        {"q": "« Ich studiere ___ Informatik. »",
         "choix": ["die", "der", "das", "(sans article)"], "bonne": 3,
         "explication": "Les matières se disent sans article, comme les métiers."},
    ])

_ex("c10-l01-ex02", "c10-l01", "appariement", "entrainement",
    "Associez chaque formation à sa durée ou à sa définition.",
    [
        {"q": "das Studium", "bonne": ["les études à l'université"],
         "explication": "Études supérieures, 3 à 5 ans."},
        {"q": "die Ausbildung", "bonne": ["la formation en alternance"],
         "explication": "2 à 3 ans, école + entreprise, rémunérée."},
        {"q": "das Praktikum", "bonne": ["le stage"],
         "explication": "De quelques semaines à 6 mois."},
        {"q": "die Weiterbildung", "bonne": ["la formation continue"],
         "explication": "En cours d'emploi, pour se perfectionner."},
        {"q": "der Azubi", "bonne": ["l'apprenti"],
         "explication": "De Auszubildender. Suit une Ausbildung."},
    ])

_ex("c10-l01-ex03", "c10-l01", "complete", "entrainement",
    "Complétez avec le verbe en -ieren qui convient.",
    [
        {"q": "Ich ___ Informatik in Antananarivo. (étudier)", "bonne": ["studiere"],
         "explication": "studieren : ich studiere, sans ge- au parfait."},
        {"q": "Sie hat den Termin ___. (organiser)", "bonne": ["organisiert"],
         "explication": "Participe des verbes en -ieren : organisieren → organisiert."},
        {"q": "Der Drucker ___ nicht. (fonctionner)", "bonne": ["funktioniert"],
         "explication": "funktionieren → funktioniert."},
        {"q": "Ich habe drei Jahre in Hamburg ___. (étudier)", "bonne": ["studiert"],
         "explication": "Jamais « gestudiert » : les verbes en -ieren n'ont pas de ge-."},
        {"q": "Ich muss das Projekt morgen ___. (présenter)", "bonne": ["präsentieren"],
         "explication": "Avec müssen, l'infinitif va à la fin."},
    ])

_ex("c10-l01-ex04", "c10-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "J'étudie l'informatique au troisième semestre.",
         "bonne": ["Ich studiere Informatik im dritten Semester.",
                   "Ich studiere Informatik im dritten Semester"],
         "explication": "Informatik sans article ; im dritten Semester (datif)."},
        {"q": "J'ai fait un stage chez Siemens.",
         "bonne": ["Ich habe ein Praktikum bei Siemens gemacht.",
                   "Ich habe ein Praktikum bei Siemens gemacht"],
         "explication": "bei + entreprise ; parfait : habe … gemacht."},
        {"q": "J'ai terminé mes études.",
         "bonne": ["Ich habe mein Studium abgeschlossen.",
                   "Ich habe mein Studium abgeschlossen"],
         "explication": "abschließen + accusatif : sein Studium abschließen."},
        {"q": "Je cherche un poste d'ingénieur.",
         "bonne": ["Ich suche eine Stelle als Ingenieur.",
                   "Ich suche eine Stelle als Ingenieur", "Ich suche eine Stelle als Ingenieurin.",
                   "Ich suche eine Stelle als Ingenieurin"],
         "explication": "als + métier sans article. Stelle, jamais Job dans une candidature."},
    ])

# --- Leçon 2 : raconter une journée ---------------------------------------
_ex("c10-l02-ex01", "c10-l02", "qcm", "entrainement",
    "Choisissez l'auxiliaire correct : haben ou sein.",
    [
        {"q": "« Ich ___ nach Hause gegangen. »",
         "choix": ["habe", "bin", "ist", "hat"], "bonne": 1,
         "explication": "gehen est un déplacement : auxiliaire sein."},
        {"q": "« Ich ___ drei Stunden gearbeitet. »",
         "choix": ["habe", "bin", "ist", "wird"], "bonne": 0,
         "explication": "arbeiten n'est pas un déplacement : haben."},
        {"q": "« Sie ___ um sechs aufgestanden. »",
         "choix": ["hat", "hatte", "ist", "sind"], "bonne": 2,
         "explication": "aufstehen est un changement d'état : sein → ist."},
        {"q": "« Wir ___ einen Bericht geschrieben. »",
         "choix": ["sind", "haben", "seid", "waren"], "bonne": 1,
         "explication": "schreiben est transitif : haben."},
        {"q": "« Er ___ zu Hause geblieben. »",
         "choix": ["hat", "ist", "habe", "sind"], "bonne": 1,
         "explication": "bleiben prend sein, comme sein lui-même."},
    ])

_ex("c10-l02-ex02", "c10-l02", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "Les verbes en -ier- prennent ge- au participe passé.", "bonne": False,
         "explication": "Jamais : studiert, organisiert, repariert."},
        {"q": "« sitzen » et « stehen » demandent haben.", "bonne": True,
         "explication": "Ce sont des verbes d'état, pas de déplacement."},
        {"q": "« Ich bin gestanden » signifie « je me suis levé ».", "bonne": False,
         "explication": "stehen = être debout. Se lever est aufstehen : Ich bin aufgestanden."},
        {"q": "Le participe d'un verbe séparable garde la particule devant.", "bonne": True,
         "explication": "aufgestanden, angerufen, eingekauft."},
        {"q": "« besuchen » donne « gebesucht » au parfait.", "bonne": False,
         "explication": "be- est inséparable : le participe est besucht."},
    ])

_ex("c10-l02-ex03", "c10-l02", "correction", "consolidation",
    "Corrigez chaque phrase.",
    [
        {"q": "Ich habe nach Hause gegangen.", "bonne": ["Ich bin nach Hause gegangen."],
         "explication": "gehen : auxiliaire sein."},
        {"q": "Ich bin drei Stunden gearbeitet.", "bonne": ["Ich habe drei Stunden gearbeitet."],
         "explication": "arbeiten : auxiliaire haben."},
        {"q": "Ich habe gestudiert.", "bonne": ["Ich habe studiert."],
         "explication": "Pas de ge- avec les verbes en -ieren."},
        {"q": "Ich habe die Bibliothek gebesucht.", "bonne": ["Ich habe die Bibliothek besucht."],
         "explication": "besuchen est inséparable : besucht."},
    ])

_ex("c10-l02-ex04", "c10-l02", "complete", "entrainement",
    "Complétez avec le participe correct.",
    [
        {"q": "Ich bin um sechs ___ . (aufstehen)", "bonne": ["aufgestanden"],
         "explication": "aufstehen → aufgestanden, avec sein."},
        {"q": "Die Besprechung hat um acht ___ . (anfangen)", "bonne": ["angefangen"],
         "explication": "anfangen → angefangen, avec haben."},
        {"q": "Ich habe zwei Kunden ___ . (anrufen)", "bonne": ["angerufen"],
         "explication": "anrufen → angerufen."},
        {"q": "Wir haben alles ___ . (verstehen)", "bonne": ["verstanden"],
         "explication": "ver- est inséparable : verstanden, sans ge-."},
        {"q": "Sie hat drei Monate in Berlin ___ . (studieren)", "bonne": ["studiert"],
         "explication": "studieren → studiert, jamais gestudiert."},
    ])

# --- Leçon 3 : téléphoner --------------------------------------------------
_ex("c10-l03-ex01", "c10-l03", "qcm", "decouverte",
    "Choisissez la formule correcte au téléphone.",
    [
        {"q": "Comment ouvrir un appel professionnel ?",
         "choix": ["Hallo!", "Guten Tag, hier ist Rakoto.", "Ja?", "Wer ist da?"], "bonne": 1,
         "explication": "On se nomme immédiatement, avec Guten Tag."},
        {"q": "Que répond celui qui est appelé en personne ?",
         "choix": ["Bin da.", "Am Apparat.", "Ich bin.", "Ja, bitte."], "bonne": 1,
         "explication": "Am Apparat = c'est moi, au bout du fil."},
        {"q": "Pour demander de répéter :",
         "choix": ["Könnten Sie das bitte wiederholen?", "Sprechen Sie nicht.",
                   "Ich verstehe nicht Deutsch.", "Noch einmal bitte nicht."],
         "bonne": 0, "explication": "Formule polie et professionnelle."},
        {"q": "Comment vérifier une information ?",
         "choix": ["Ist das so?", "Habe ich das richtig verstanden: … ?",
                   "Was?", "Sagen Sie noch etwas."],
         "bonne": 1, "explication": "La reformulation est la compétence clé du téléphone."},
        {"q": "Comment termine-t-on un appel administratif ?",
         "choix": ["Tschüss!", "Auf Wiederhören!", "Bis dann!", "Ciao!"], "bonne": 1,
         "explication": "Au téléphone, Wiederhören remplace Wiedersehen."},
    ])

_ex("c10-l03-ex02", "c10-l03", "complete", "entrainement",
    "Complétez l'appel.",
    [
        {"q": "Guten Tag, mein ___ ist Rakoto. (nom)", "bonne": ["Name"],
         "explication": "Mein Name ist … est la formule pour se présenter au téléphone."},
        {"q": "Ich rufe ___ der Stellenanzeige an. (au sujet de)", "bonne": ["wegen"],
         "explication": "wegen + génitif/datif : au sujet de."},
        {"q": "Könnten Sie mich bitte ___ ? (rappeler)", "bonne": ["zurückrufen"],
         "explication": "zurückrufen = rappeler. Verbe séparable."},
        {"q": "Ich bin vormittags ___ . (joignable)", "bonne": ["erreichbar"],
         "explication": "erreichbar = joignable."},
        {"q": "Mit freundlichen ___ , Rakoto (salutations)", "bonne": ["Grüßen"],
         "explication": "La formule de fin de lettre : Mit freundlichen Grüßen."},
    ])

_ex("c10-l03-ex03", "c10-l03", "traduction", "consolidation",
    "Traduisez en allemand (registre professionnel).",
    [
        {"q": "Pourrais-je parler à Madame Weber ?",
         "bonne": ["Könnte ich bitte mit Frau Weber sprechen?",
                   "Könnte ich bitte mit Frau Weber sprechen",
                   "Kann ich bitte mit Frau Weber sprechen?",
                   "Kann ich bitte mit Frau Weber sprechen"],
         "explication": "Könnte ich bitte mit … sprechen? — le conditionnel adoucit."},
        {"q": "Quand êtes-vous joignable ?",
         "bonne": ["Wann sind Sie erreichbar?", "Wann sind Sie erreichbar"],
         "explication": "erreichbar sein : être joignable."},
        {"q": "Je vous appelle demain.",
         "bonne": ["Ich rufe Sie morgen an.", "Ich rufe Sie morgen an"],
         "explication": "anrufen : particule à la fin."},
        {"q": "Merci beaucoup et au revoir (au téléphone).",
         "bonne": ["Vielen Dank und auf Wiederhören.", "Vielen Dank und auf Wiederhören",
                   "Vielen Dank und auf Wiederhören!"],
         "explication": "Formule finale standard d'un appel professionnel."},
    ])

# --- Leçon 1 bis : les lieux de travail -----------------------------------
_ex("c10-l01-ex05", "c10-l01", "qcm", "decouverte",
    "Choisissez le lieu de travail qui correspond.",
    [
        {"q": "On y répare des machines :",
         "choix": ["das Büro", "die Werkstatt", "die Filiale", "das Labor"],
         "bonne": 1, "explication": "die Werkstatt = l'atelier."},
        {"q": "On y fait de la recherche :",
         "choix": ["das Labor", "die Baustelle", "die Zentrale", "die Fabrik"],
         "bonne": 0, "explication": "das Labor = le laboratoire."},
        {"q": "Le siège d'une entreprise :",
         "choix": ["die Filiale", "die Zentrale", "der Standort", "der Betrieb"],
         "bonne": 1, "explication": "die Zentrale = le siège ; die Filiale = l'agence."},
        {"q": "Un chantier se dit :",
         "choix": ["die Fabrik", "die Baustelle", "die Werkstatt", "das Büro"],
         "bonne": 1, "explication": "die Baustelle = le chantier. On dit auf der Baustelle."},
        {"q": "« Standort Hamburg » signifie :",
         "choix": ["à Hambourg même", "le site de Hambourg", "l'agence de Hambourg uniquement",
                   "un poste à Hambourg"],
         "bonne": 1, "explication": "der Standort = le site, l'implantation."},
    ])

_ex("c10-l01-ex06", "c10-l01", "complete", "entrainement",
    "Complétez avec la préposition correcte.",
    [
        {"q": "Ich arbeite ___ Siemens. (entreprise)", "bonne": ["bei"],
         "explication": "bei + nom d'entreprise."},
        {"q": "Ich arbeite ___ der Abteilung für Marketing. (service)", "bonne": ["in"],
         "explication": "in + service : in der Abteilung."},
        {"q": "Er arbeitet ___ der Baustelle. (chantier)", "bonne": ["auf"],
         "explication": "auf der Baustelle : le chantier est une surface."},
        {"q": "Ich arbeite ___ Büro. (bureau)", "bonne": ["im"],
         "explication": "in + dem = im Büro."},
        {"q": "Sie arbeitet zwei Tage ___ Homeoffice. (télétravail)", "bonne": ["im"],
         "explication": "im Homeoffice = en télétravail."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c10-exam", "c10-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 10 — toutes les leçons.",
    [
        {"q": "Les études supérieures :",
         "choix": ["die Ausbildung", "das Studium", "das Praktikum", "die Lehre"], "bonne": 1,
         "explication": "das Studium = études à l'université."},
        {"q": "Un apprenti :",
         "choix": ["der Azubi", "der Student", "der Praktikant", "der Chef"], "bonne": 0,
         "explication": "der Azubi = apprenti en Ausbildung."},
        {"q": "Participe de « studieren » :",
         "choix": ["gestudiert", "studiert", "studieren", "studierte"], "bonne": 1,
         "explication": "Pas de ge- avec les verbes en -ieren."},
        {"q": "« Ich ___ nach Hause gegangen. »",
         "choix": ["habe", "bin", "hat", "ist"], "bonne": 1,
         "explication": "gehen : déplacement, auxiliaire sein."},
        {"q": "« Ich ___ drei Stunden gearbeitet. »",
         "choix": ["bin", "habe", "sind", "ist"], "bonne": 1,
         "explication": "arbeiten : auxiliaire haben."},
        {"q": "Participe de « aufstehen » :",
         "choix": ["gestanden", "aufgestanden", "aufstehen", "gesteht"], "bonne": 1,
         "explication": "Verbe séparable : particule + ge- + participe."},
        {"q": "Participe de « verstehen » :",
         "choix": ["geverstanden", "verstanden", "verstehend", "gestanden"], "bonne": 1,
         "explication": "ver- est inséparable : pas de ge-."},
        {"q": "Comment ouvrir un appel professionnel ?",
         "choix": ["Hallo!", "Guten Tag, hier ist Rakoto.", "Wer da?", "Ja, bitte."], "bonne": 1,
         "explication": "On se nomme immédiatement."},
        {"q": "Pour reformuler et vérifier :",
         "choix": ["Wie bitte?", "Habe ich das richtig verstanden?",
                   "Sprechen Sie bitte schneller.", "Nein."],
         "bonne": 1, "explication": "La reformulation confirme l'information reçue."},
        {"q": "Dans une candidature, « poste » se dit :",
         "choix": ["der Job", "die Stelle", "die Arbeit", "der Platz"], "bonne": 1,
         "explication": "der Job est familier ; on écrit die Stelle."},
        {"q": "Traduisez : « J'ai fait un stage chez Siemens. »",
         "bonne": ["Ich habe ein Praktikum bei Siemens gemacht.",
                   "Ich habe ein Praktikum bei Siemens gemacht"],
         "explication": "bei + entreprise, parfait avec haben."},
        {"q": "Traduisez : « Quand êtes-vous joignable ? »",
         "bonne": ["Wann sind Sie erreichbar?", "Wann sind Sie erreichbar"],
         "explication": "erreichbar = joignable."},
    ])

MODULE = [{
    "cle": "c10",
    "numero": 10,
    "genre": "chapitre",
    "titre_de": "Studium und Beruf",
    "titre_fr": "Études et métier",
    "resume_fr": ("Parler de ses études et de sa formation, raconter une journée de "
                  "travail au passé, téléphoner pour se renseigner. Approfondissement "
                  "du parfait, verbes en -ieren."),
    "objectifs": [
        "Distinguer Studium, Ausbildung et Praktikum.",
        "Parler de ses matières et de son parcours.",
        "Raconter une journée de travail au parfait.",
        "Choisir le bon auxiliaire : haben ou sein.",
        "Téléphoner et se renseigner en allemand professionnel.",
    ],
    "grammaire": "Verbes en -ieren (jamais de ge-)\nParfait : haben ou sein\nParticipes séparables et inséparables\nVerbes de position (haben) et de mouvement\nFormules du téléphone professionnel",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
