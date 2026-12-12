# -*- coding: utf-8 -*-
"""Chapitre 7 — Arbeitsalltag.

Le travail au quotidien : métiers, horaires, tâches, outils de communication,
téléphone professionnel, premier contact au bureau.

**Contenu original.** La progression suit celle du chapitre 7 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c07-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Was machst du beruflich? — Berufe und Aufgaben",
        "titre_fr": "Que fais-tu dans la vie ? — Métiers et tâches",
        "objectifs": [
            "Parler de son métier et de son lieu de travail.",
            "Décrire ses tâches quotidiennes au travail.",
            "Employer les prépositions bei et in + datif pour l'entreprise.",
            "Comprendre une petite annonce d'emploi.",
        ],
        "intro": (
            "En Allemagne, la première question après le nom, dans un cadre "
            "professionnel, c'est le métier. Cette leçon donne les mots pour "
            "présenter son travail, décrire ses tâches et comprendre une annonce "
            "simple. Elle introduit aussi une préposition qui piège souvent : **bei** "
            "pour l'entreprise, **in** pour le service."
        ),
        "explication": [
            {
                "titre": "1. Dire son métier — deux constructions",
                "texte": (
                    "**Sans article** (le plus courant) :\n"
                    "- *Ich bin Informatiker.* — Je suis informaticien.\n"
                    "- *Sie ist Krankenpflegerin.* — Elle est infirmière.\n\n"
                    "**Avec als** (pour insister sur le poste occupé) :\n"
                    "- *Ich arbeite **als** Informatiker bei Siemens.* — Je travaille "
                    "comme informaticien chez Siemens.\n\n"
                    "Avec **von Beruf** (formule de présentation) :\n"
                    "- *Ich bin Informatiker **von Beruf**.*\n\n"
                    "Les métiers féminins se forment avec **-in** : Lehrer → Lehrerin, "
                    "Koch → Köchin, Arzt → Ärztin."
                ),
            },
            {
                "titre": "2. Les métiers courants",
                "texte": (
                    "| Masculin | Féminin | Français |\n|---|---|---|\n"
                    "| der Lehrer | die Lehrerin | professeur |\n"
                    "| der Arzt | die Ärztin | médecin |\n"
                    "| der Krankenpfleger | die Krankenpflegerin | infirmier |\n"
                    "| der Verkäufer | die Verkäuferin | vendeur |\n"
                    "| der Koch | die Köchin | cuisinier |\n"
                    "| der Kellner | die Kellnerin | serveur |\n"
                    "| der Informatiker | die Informatikerin | informaticien |\n"
                    "| der Ingenieur | die Ingenieurin | ingénieur |\n"
                    "| der Mechaniker | die Mechanikerin | mécanicien |\n"
                    "| der Bäcker | die Bäckerin | boulanger |\n"
                    "| der Friseur | die Friseurin | coiffeur |\n"
                    "| der Fahrer | die Fahrerin | chauffeur |"
                ),
            },
            {
                "titre": "3. Où l'on travaille : bei ou in",
                "texte": (
                    "**bei** + entreprise (le nom de la société) :\n"
                    "- *Ich arbeite **bei** Siemens.* — Je travaille chez Siemens.\n"
                    "- *Sie arbeitet **bei** der Stadt Hamburg.*\n\n"
                    "**in** + service ou lieu :\n"
                    "- *Ich arbeite **in** der Produktion.* — dans la production.\n"
                    "- *Ich arbeite **im** Büro.* — au bureau.\n"
                    "- *Ich arbeite **in** einem Krankenhaus.*\n\n"
                    "Différence : **bei** désigne l'employeur, **in** désigne le "
                    "service ou le bâtiment. On peut dire les deux dans la même phrase : "
                    "*Ich arbeite bei Bosch in der Entwicklung.*"
                ),
            },
            {
                "titre": "4. Décrire ses tâches",
                "texte": (
                    "Les verbes de la vie professionnelle :\n\n"
                    "- **beraten** — conseiller : *Ich berate Kunden.*\n"
                    "- **betreuen** — s'occuper de : *Ich betreue Projekte.*\n"
                    "- **entwickeln** — développer : *Wir entwickeln Software.*\n"
                    "- **organisieren** — organiser : *Ich organisiere Termine.*\n"
                    "- **reparieren** — réparer : *Er repariert Autos.*\n"
                    "- **verkaufen** — vendre : *Sie verkauft Kleidung.*\n"
                    "- **bedienen** — servir, faire fonctionner : *Ich bediene Kunden.*\n\n"
                    "Structure : **Sujet + verbe + accusatif** :\n"
                    "- *Ich berate **die Kunden**.* · *Ich organisiere **Termine**.*"
                ),
            },
            {
                "titre": "5. Les heures de travail",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Arbeitszeit** | le temps de travail |\n"
                    "| **die Vollzeit** | le temps plein |\n"
                    "| **die Teilzeit** | le temps partiel |\n"
                    "| **die Schicht, -en** | l'équipe, le poste |\n"
                    "| **die Überstunde, -n** | l'heure supplémentaire |\n"
                    "| **der Feierabend** | la fin du travail |\n"
                    "| **der Urlaub** | les congés |\n\n"
                    "Phrases :\n"
                    "- *Ich arbeite 40 Stunden pro Woche.*\n"
                    "- *Ich habe Vollzeit / Teilzeit.*\n"
                    "- *Ich arbeite in Schichten.* — Je travaille en équipes.\n"
                    "- ***Feierabend!*** — C'est la fin de la journée ! (mot très utilisé)"
                ),
            },
            {
                "titre": "6. L'article au datif — et mit + datif",
                "texte": (
                    "Au **datif**, les articles changent de forme. C'est le cas du "
                    "destinataire, de la personne à qui l'on parle ou pour qui l'on "
                    "fait quelque chose.\n\n"
                    "| | Masculin | Neutre | Féminin | Pluriel |\n|---|---|---|---|---|\n"
                    "| Nominatif | der Mann | das Kind | die Frau | die Kollegen |\n"
                    "| **Datif** | **dem** Mann | **dem** Kind | **der** Frau | **den** Kollegen (+ -n au nom) |\n\n"
                    "Au pluriel, le nom prend en plus un **-n** : *die Kollegen → mit den "
                    "Kolleg**en***.\n\n"
                    "**Les prépositions qui imposent le datif** : *aus, bei, mit, nach, "
                    "seit, von, zu*. Sept mots à mémoriser d'un seul bloc — c'est la "
                    "liste la plus rentable du niveau A1, car elle sert ensuite toute "
                    "la vie.\n\n"
                    "**mit + datif** en situation de travail :\n"
                    "- *Ich spreche **mit dem** Chef.* — Je parle avec le chef.\n"
                    "- *Ich arbeite **mit der** Kollegin aus Hamburg.* — Je travaille "
                    "avec la collègue de Hambourg.\n"
                    "- *Ich fahre **mit dem** Bus zur Arbeit.* — Je vais au travail en bus.\n"
                    "- *Kannst du **mit mir** sprechen?* — Peux-tu parler avec moi ?\n"
                    "- *Ich komme **mit den** Unterlagen.* — Je viens avec les documents.\n\n"
                    "**Contractions obligatoires** : *bei + dem = beim* · *von + dem = "
                    "vom* · *zu + dem = zum* · *zu + der = zur*.\n"
                    "- *Ich arbeite **beim** Finanzamt.* — Je travaille à la "
                    "perception.\n"
                    "- *Ich komme **vom** Büro.* — Je viens du bureau.\n"
                    "- *Ich gehe **zum** Arzt.* — Je vais chez le médecin."
                ),
            },
            {
                "titre": "7. Bank, Medien und Ortsangaben — les mots du bureau",
                "texte": (
                    "Trois familles de vocabulaire reviennent chaque jour au travail.\n\n"
                    "**La banque (die Bank)** — indispensable dès le premier salaire :\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **das Konto** | le compte |\n"
                    "| **die Überweisung** | le virement |\n"
                    "| **das Geld abheben** | retirer de l'argent |\n"
                    "| **einzahlen** | déposer |\n"
                    "| **der Kontoauszug** | le relevé de compte |\n"
                    "| **die Gebühr, -en** | les frais |\n"
                    "| **der Dauerauftrag** | l'ordre de virement permanent |\n\n"
                    "Formules : *Ich möchte ein Konto eröffnen.* (ouvrir un compte) · "
                    "*Wo ist der nächste Automat?* · *Die Karte funktioniert nicht.*\n\n"
                    "**Les médias (die Medien)** : *die Zeitung* (le journal), *die "
                    "Zeitschrift* (le magazine), *die Nachrichten* (les informations), "
                    "*die Sendung* (l'émission), *die Webseite*, *der Blog*, *die "
                    "Anzeige* (l'annonce). On dit *in den Medien* (dans les médias) et "
                    "*über etwas berichten* (rendre compte de quelque chose).\n\n"
                    "**Les indications de lieu au travail (Ortsangaben)** — toujours "
                    "au **datif** :\n"
                    "- *im Büro* · *in der Produktion* · *am Empfang* (à l'accueil)\n"
                    "- *auf der dritten Etage* (au troisième étage)\n"
                    "- *bei der Firma Bosch* · *an der Kasse* (à la caisse)\n"
                    "- *neben dem Kopierer* (à côté de la photocopieuse)\n\n"
                    "**Point utile** : *die Abteilung* (le service) est le mot le plus "
                    "fréquent pour situer quelqu'un dans une entreprise : *Ich arbeite "
                    "in der Abteilung für Marketing.*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — métiers",
            "points": [
                {"son": "-iker final", "explication": "Se prononce « i-ka », le r final "
                                                     "devenant un a léger.",
                 "exemples": ["Informatiker → in-for-MA-ti-ka", "Mechaniker → mé-KHA-ni-ka", "Praktiker"]},
                {"son": "ie", "explication": "« i » long.",
                 "exemples": ["Ingenieur → in-gui-NIEUR", "die → dii", "vier → fir"]},
                {"son": "Kranken-", "explication": "« KRAN-ken » — le a est ouvert et court.",
                 "exemples": ["Krankenpfleger → KRAN-ken-pflé-gua", "krank → krank", "Krankenhaus → KRAN-ken-haouss"]},
                {"son": "ä / ö", "explication": "Umlauts : « è » et « eu » arrondi.",
                 "exemples": ["Ärztin → ÈRTS-tine", "Köchin → KEUKH-ine", "Bäcker → BÈ-ka"]},
                {"son": "sch", "explication": "« ch » de « chat ».",
                 "exemples": ["Schicht → chikht", "Feierabend → FAÏ-a-a-bent", "Verkäufer → fèr-KOÏ-fa"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — métiers et travail",
            "entrees": [
                {"de": "der Beruf, -e", "fr": "le métier",
                 "exemple": "Was ist Ihr Beruf?", "exemple_fr": "Quel est votre métier ?"},
                {"de": "arbeitslos", "fr": "au chômage",
                 "exemple": "Er ist arbeitslos.", "exemple_fr": "Il est au chômage."},
                {"de": "die Firma, Fimen", "fr": "l'entreprise",
                 "exemple": "Ich arbeite bei einer großen Firma.", "exemple_fr": "Je travaille dans une grande entreprise."},
                {"de": "der Betrieb, -e", "fr": "l'entreprise (usine)",
                 "exemple": "Der Betrieb ist in Bremen.", "exemple_fr": "L'entreprise est à Brême."},
                {"de": "das Büro, -s", "fr": "le bureau",
                 "exemple": "Ich arbeite im Büro.", "exemple_fr": "Je travaille au bureau."},
                {"de": "der Kollege, -n / die Kollegin, -nen", "fr": "le collègue / la collègue",
                 "exemple": "Meine Kollegin hilft mir.", "exemple_fr": "Ma collègue m'aide."},
                {"de": "der Chef, -s / die Chefin, -nen", "fr": "le chef / la cheffe",
                 "exemple": "Mein Chef ist sehr nett.", "exemple_fr": "Mon chef est très gentil."},
                {"de": "die Arbeitszeit, -en", "fr": "le temps de travail",
                 "exemple": "Die Arbeitszeit ist von neun bis fünf.", "exemple_fr": "Le temps de travail est de neuf à cinq."},
                {"de": "die Vollzeit / Teilzeit", "fr": "le temps plein / le temps partiel",
                 "exemple": "Ich arbeite Teilzeit.", "exemple_fr": "Je travaille à temps partiel."},
                {"de": "die Schicht, -en", "fr": "l'équipe, le poste",
                 "exemple": "Ich arbeite in Schichten.", "exemple_fr": "Je travaille en équipes."},
                {"de": "der Feierabend", "fr": "la fin du travail",
                 "exemple": "Schönen Feierabend!", "exemple_fr": "Bonne fin de journée !"},
                {"de": "der Urlaub, -e", "fr": "les congés",
                 "exemple": "Ich habe 30 Tage Urlaub.", "exemple_fr": "J'ai 30 jours de congés."},
                {"de": "beraten (berät)", "fr": "conseiller",
                 "exemple": "Ich berate Kunden.", "exemple_fr": "Je conseille des clients."},
                {"de": "entwickeln (entwickelt)", "fr": "développer",
                 "exemple": "Wir entwickeln Software.", "exemple_fr": "Nous développons des logiciels."},
                {"de": "organisieren (organisiert)", "fr": "organiser",
                 "exemple": "Ich organisiere Termine.", "exemple_fr": "J'organise des rendez-vous."},
                {"de": "reparieren (repariert)", "fr": "réparer",
                 "exemple": "Er repariert Autos.", "exemple_fr": "Il répare des voitures."},
                {"de": "die Ausbildung, -en", "fr": "la formation professionnelle",
                 "exemple": "Ich mache eine Ausbildung.", "exemple_fr": "Je suis une formation."},
                {"de": "das Praktikum, Praktika", "fr": "le stage",
                 "exemple": "Ich mache ein Praktikum.", "exemple_fr": "Je fais un stage."},
                {"de": "die Stelle, -n", "fr": "le poste, l'emploi",
                 "exemple": "Ich suche eine Stelle.", "exemple_fr": "Je cherche un poste."},
                {"de": "der Lebenslauf, -̈e", "fr": "le CV",
                 "exemple": "Ich schreibe meinen Lebenslauf.", "exemple_fr": "J'écris mon CV."},
                {"de": "dem (Dativ)", "fr": "l' (datif : à + article masculin ou neutre)",
                 "exemple": "Ich spreche mit dem Chef.", "exemple_fr": "Je parle avec le chef."},
                {"de": "der (Dativ féminin)", "fr": "à la (datif féminin)",
                 "exemple": "Ich arbeite mit der Kollegin.", "exemple_fr": "Je travaille avec la collègue."},
                {"de": "mit + datif", "fr": "avec + datif",
                 "exemple": "Ich fahre mit dem Bus.", "exemple_fr": "Je vais en bus."},
                {"de": "beim (= bei + dem)", "fr": "chez le, à (lieu d'emploi)",
                 "exemple": "Ich arbeite beim Finanzamt.", "exemple_fr": "Je travaille à la perception."},
                {"de": "zum / zur", "fr": "vers le / vers la (+ datif)",
                 "exemple": "Ich gehe zum Arzt.", "exemple_fr": "Je vais chez le médecin."},
                {"de": "und", "fr": "et",
                 "exemple": "Ich arbeite bei Siemens und wohne in München.",
                 "exemple_fr": "Je travaille chez Siemens et j'habite à Munich."},
                {"de": "oder", "fr": "ou",
                 "exemple": "Möchten Sie Tee oder Kaffee?", "exemple_fr": "Vous voulez du thé ou du café ?"},
                {"de": "aber", "fr": "mais",
                 "exemple": "Die Arbeit ist interessant, aber die Arbeitszeit ist lang.",
                 "exemple_fr": "Le travail est intéressant, mais les horaires sont longs."},
                {"de": "aus", "fr": "de (provenance, + datif)",
                 "exemple": "Ich komme aus der Schweiz.", "exemple_fr": "Je viens de Suisse."},
                {"de": "nach", "fr": "après / vers (+ datif)",
                 "exemple": "Nach der Besprechung rufe ich Sie an.", "exemple_fr": "Après la réunion, je vous appelle."},
                {"de": "seit", "fr": "depuis (+ datif)",
                 "exemple": "Ich arbeite seit einem Monat hier.", "exemple_fr": "Je travaille ici depuis un mois."},
                {"de": "von", "fr": "de (+ datif)",
                 "exemple": "Ich komme von der Arbeit.", "exemple_fr": "Je viens du travail."},
                {"de": "die Bank, -en", "fr": "la banque",
                 "exemple": "Die Bank ist um neun geöffnet.", "exemple_fr": "La banque ouvre à neuf heures."},
                {"de": "das Konto, Konten", "fr": "le compte (bancaire)",
                 "exemple": "Ich habe ein Konto bei der Sparkasse.",
                 "exemple_fr": "J'ai un compte à la caisse d'épargne."},
                {"de": "das Geld abheben", "fr": "retirer de l'argent",
                 "exemple": "Ich hebe Geld am Automaten ab.", "exemple_fr": "Je retire de l'argent au distributeur."},
                {"de": "überweisen (überweist)", "fr": "virer (de l'argent)",
                 "exemple": "Die Firma überweist das Gehalt am Ersten.",
                 "exemple_fr": "L'entreprise vire le salaire le 1er."},
                {"de": "der Automat, -en", "fr": "le distributeur automatique",
                 "exemple": "Der Automat ist kaputt.", "exemple_fr": "Le distributeur est en panne."},
                {"de": "die Rechnung, -en", "fr": "la facture",
                 "exemple": "Bitte bezahlen Sie die Rechnung bis Freitag.",
                 "exemple_fr": "Veuillez payer la facture avant vendredi."},
                {"de": "die Medien (pl.)", "fr": "les médias",
                 "exemple": "Die Medien berichten über die Firma.",
                 "exemple_fr": "Les médias parlent de l'entreprise."},
                {"de": "die Zeitung, -en", "fr": "le journal",
                 "exemple": "Ich lese jeden Morgen die Zeitung.",
                 "exemple_fr": "Je lis le journal chaque matin."},
                {"de": "die Nachrichten (pl.)", "fr": "les informations (journal)",
                 "exemple": "Ich höre abends die Nachrichten.", "exemple_fr": "J'écoute les informations le soir."},
                {"de": "die Webseite, -n", "fr": "le site web",
                 "exemple": "Die Webseite der Firma ist neu.",
                 "exemple_fr": "Le site de l'entreprise est nouveau."},
                {"de": "der Blog, -s", "fr": "le blog",
                 "exemple": "Ich schreibe einen Blog über mein Praktikum.",
                 "exemple_fr": "J'écris un blog sur mon stage."},
                {"de": "die Anzeige, -n", "fr": "l'annonce",
                 "exemple": "Die Anzeige steht in der Zeitung.",
                 "exemple_fr": "L'annonce paraît dans le journal."},
            ],
        },
        "erreurs": [
            {"faux": "Ich arbeite bei der Produktion.", "juste": "Ich arbeite in der Produktion.",
             "pourquoi": "bei désigne l'employeur, in le service. La production est un service, pas une entreprise."},
            {"faux": "Ich bin ein Lehrer von Beruf.", "juste": "Ich bin Lehrer von Beruf.",
             "pourquoi": "Le métier s'annonce sans article en allemand."},
            {"faux": "Ich arbeite als Lehrer bei der Schule.", "juste": "Ich arbeite als Lehrer an einer Schule.",
             "pourquoi": "Pour une école, on dit « an einer Schule ». bei s'emploie pour une entreprise."},
            {"faux": "Ich mache einen Praktikum.", "juste": "Ich mache ein Praktikum.",
             "pourquoi": "das Praktikum est neutre : ein Praktikum."},
            {"faux": "Ich spreche mit der Chef.", "juste": "Ich spreche mit dem Chef.",
             "pourquoi": "der Chef est masculin ; au datif, l'article masculin devient dem."},
            {"faux": "Die Arbeit ist gut, aber habe ich keine Zeit.", "juste": "Die Arbeit ist gut, aber ich habe keine Zeit.",
             "pourquoi": "aber ne provoque pas l'inversion : le sujet vient après aber, puis le verbe."},
        ],
        "dialogue": {
            "titre": "Erster Arbeitstag bei Siemens",
            "presentation": ("Le premier jour d'un nouveau salarié à Hambourg. La "
                             "responsable des ressources humaines le présente à "
                             "l'équipe. Vouvoiement."),
            "lignes": [
                {"qui": "Frau Brandt", "de": "Willkommen bei Siemens, Herr Rakoto!",
                 "fr": "Bienvenue chez Siemens, Monsieur Rakoto !"},
                {"qui": "Herr Rakoto", "de": "Vielen Dank. Ich freue mich sehr.",
                 "fr": "Merci beaucoup. Je me réjouis beaucoup."},
                {"qui": "Frau Brandt", "de": "Was machen Sie beruflich genau?",
                 "fr": "Que faites-vous exactement comme travail ?"},
                {"qui": "Herr Rakoto", "de": "Ich bin Informatiker. Ich entwickle Software für die Produktion.",
                 "fr": "Je suis informaticien. Je développe des logiciels pour la production."},
                {"qui": "Frau Brandt", "de": "Und wie viel Stunden arbeiten Sie pro Woche?",
                 "fr": "Et combien d'heures travaillez-vous par semaine ?"},
                {"qui": "Herr Rakoto", "de": "Vierzig Stunden, Vollzeit. Von acht bis fünf.",
                 "fr": "Quarante heures, à temps plein. De huit à cinq."},
                {"qui": "Frau Brandt", "de": "Gut. Ihr Büro ist im dritten Stock, neben Herrn Weber.",
                 "fr": "Bien. Votre bureau est au troisième étage, à côté de Monsieur Weber."},
                {"qui": "Herr Rakoto", "de": "Und wer ist mein Chef?",
                 "fr": "Et qui est mon chef ?"},
                {"qui": "Frau Brandt", "de": "Frau Klein. Sie kommt um zehn. Kaffee gibt es in der Küche.",
                 "fr": "Madame Klein. Elle arrive à dix heures. Il y a du café dans la cuisine."},
                {"qui": "Herr Rakoto", "de": "Perfekt. Ich bin bereit!",
                 "fr": "Parfait. Je suis prêt !"},
            ],
            "explications": [
                {"expression": "Was machen Sie beruflich?", "sens": "Que faites-vous dans la vie ?",
                 "note": "Question standard en Allemagne, y compris en contexte social."},
                {"expression": "im dritten Stock", "sens": "au troisième étage",
                 "note": "En Allemagne, le rez-de-chaussée est Erdgeschoss ; le 1er étage "
                         "est le premier au-dessus. Attention au décalage."},
                {"expression": "pro Woche", "sens": "par semaine",
                 "note": "pro est invariable, d'origine latine."},
                {"expression": "Ich bin bereit", "sens": "Je suis prêt",
                 "note": "bereit = prêt. S'emploie aussi pour un départ : Bist du bereit?"},
            ],
        },
        "dialogues": [
            {
                "titre": 'Erster Arbeitstag bei Siemens',
                "presentation": (
                    "Le premier jour d'un nouveau salarié à Hambourg. La responsable des ressources humaines le présente à l'équipe. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Frau Brandt', "de": 'Willkommen bei Siemens, Herr Rakoto!', "fr": 'Bienvenue chez Siemens, Monsieur Rakoto !'},
                    {"qui": 'Herr Rakoto', "de": 'Vielen Dank. Ich freue mich sehr.', "fr": 'Merci beaucoup. Je me réjouis beaucoup.'},
                    {"qui": 'Frau Brandt', "de": 'Was machen Sie beruflich genau?', "fr": 'Que faites-vous exactement comme travail ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ich bin Informatiker. Ich entwickle Software für die Produktion.', "fr": 'Je suis informaticien. Je développe des logiciels pour la production.'},
                    {"qui": 'Frau Brandt', "de": 'Und wie viel Stunden arbeiten Sie pro Woche?', "fr": "Et combien d'heures travaillez-vous par semaine ?"},
                    {"qui": 'Herr Rakoto', "de": 'Vierzig Stunden, Vollzeit. Von acht bis fünf.', "fr": 'Quarante heures, à temps plein. De huit à cinq.'},
                    {"qui": 'Frau Brandt', "de": 'Gut. Ihr Büro ist im dritten Stock, neben Herrn Weber.', "fr": 'Bien. Votre bureau est au troisième étage, à côté de Monsieur Weber.'},
                    {"qui": 'Herr Rakoto', "de": 'Und wer ist mein Chef?', "fr": 'Et qui est mon chef ?'},
                    {"qui": 'Frau Brandt', "de": 'Frau Klein. Sie kommt um zehn. Kaffee gibt es in der Küche.', "fr": 'Madame Klein. Elle arrive à dix heures. Il y a du café dans la cuisine.'},
                    {"qui": 'Herr Rakoto', "de": 'Perfekt. Ich bin bereit!', "fr": 'Parfait. Je suis prêt !'},
                ],
                "explications": [
                    {"expression": 'Was machen Sie beruflich?', "sens": 'Que faites-vous dans la vie ?', "note": 'Question standard en Allemagne, y compris en contexte social.'},
                    {"expression": 'im dritten Stock', "sens": 'au troisième étage', "note": 'En Allemagne, le rez-de-chaussée est Erdgeschoss ; le 1er étage est le premier au-dessus. Attention au décalage.'},
                    {"expression": 'pro Woche', "sens": 'par semaine', "note": "pro est invariable, d'origine latine."},
                    {"expression": 'Ich bin bereit', "sens": 'Je suis prêt', "note": "bereit = prêt. S'emploie aussi pour un départ : Bist du bereit?"},
                ],
            },
            {
                "titre": 'Im Bewerbungsgespräch bei einem Logistikunternehmen',
                "presentation": (
                    "Entretien d'embauche. On parle de formation, d'expérience et de disponibilité. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Herr Weber', "de": 'Was haben Sie studiert, Herr Rakoto?', "fr": "Qu'avez-vous étudié, Monsieur Rakoto ?"},
                    {"qui": 'Herr Rakoto', "de": 'Ich habe Informatik studiert, in Antananarivo.', "fr": "J'ai étudié l'informatique, à Antananarivo."},
                    {"qui": 'Herr Weber', "de": 'Und wo haben Sie gearbeitet?', "fr": 'Et où avez-vous travaillé ?'},
                    {"qui": 'Herr Rakoto', "de": 'Zwei Jahre bei einer Firma in Madagaskar, in der Entwicklung.', "fr": 'Deux ans dans une entreprise à Madagascar, au développement.'},
                    {"qui": 'Herr Weber', "de": 'Können Sie gut im Team arbeiten?', "fr": 'Savez-vous bien travailler en équipe ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ja, ich arbeite gern im Team. Ich betreue auch gern Projekte.', "fr": "Oui, j'aime travailler en équipe. J'aime aussi gérer des projets."},
                    {"qui": 'Herr Weber', "de": 'Und wann können Sie anfangen?', "fr": 'Et quand pouvez-vous commencer ?'},
                    {"qui": 'Herr Rakoto', "de": 'Am ersten nächsten Monats, wenn es passt.', "fr": 'Le premier du mois prochain, si cela convient.'},
                    {"qui": 'Herr Weber', "de": 'Sehr gut. Wir melden uns bis Freitag.', "fr": 'Très bien. Nous vous recontactons avant vendredi.'},
                ],
                "explications": [
                    {"expression": 'im Team arbeiten', "sens": 'travailler en équipe', "note": "im = in dem, datif. S'emploie aussi pour « im Büro »."},
                    {"expression": 'am ersten nächsten Monats', "sens": 'le premier du mois prochain', "note": 'Date : am + ordinal -ten. Ici, le génitif nächsten Monats (du mois prochain).'},
                    {"expression": 'wenn es passt', "sens": 'si cela convient', "note": 'Proposition subordonnée : le verbe à la fin.'},
                ],
            },
        ],
        "resume": (
            "Le métier s'annonce sans article : Ich bin Informatiker. Avec als pour "
            "le poste occupé : Ich arbeite als Informatiker. **bei** + entreprise "
            "(employeur), **in** + service (produktion, Büro). Les tâches : beraten, "
            "betreuen, entwickeln, organisieren, reparieren. Les horaires : Vollzeit, "
            "Teilzeit, Schicht, Überstunde, Feierabend. Et le mot que tout le monde "
            "attend à 17 h : Feierabend!"
        ),
        "essentiel": [
            "Ich bin Informatiker (sans article) · Ich arbeite als Informatiker",
            "bei + entreprise (bei Siemens) · in + service (in der Produktion)",
            "beraten · betreuen · entwickeln · organisieren · reparieren",
            "Vollzeit / Teilzeit / Schicht / Überstunde / Urlaub",
            "Feierabend! = fin de la journée de travail",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c07-l02",
        "ordre": 2,
        "minutes": 32,
        "titre_de": "Am Telefon und per E-Mail — Kommunikation im Büro",
        "titre_fr": "Au téléphone et par e-mail — La communication au bureau",
        "objectifs": [
            "Téléphoner dans un cadre professionnel : se présenter, transférer, noter.",
            "Écrire un e-mail professionnel court et correct.",
            "Comprendre les formules de politesse écrites et orales.",
            "Employer les verbes anrufen, zurückrufen, weiterleiten.",
        ],
        "intro": (
            "Au bureau allemand, le téléphone et l'e-mail ont leurs codes. Dire "
            "« Hallo » au téléphone professionnel est une faute : on donne son nom et "
            "celui de l'entreprise. Et un e-mail sans formule d'appel ni de fin est "
            "perçu comme mal élevé. Cette leçon donne les formules exactes."
        ),
        "explication": [
            {
                "titre": "1. Répondre au téléphone — la formule obligatoire",
                "texte": (
                    "Au téléphone professionnel, on ne dit jamais « Hallo ». La formule "
                    "est :\n\n"
                    "**Nom de l'entreprise + votre nom + Guten Tag**\n\n"
                    "- *Siemens, Brandt, guten Tag.*\n"
                    "- *Praxis Doktor Weber, guten Morgen.*\n\n"
                    "Si l'on est déjà en ligne : **Moment bitte** (un instant) · "
                    "**Ich verbinde Sie** (je vous passe).\n\n"
                    "Pour demander quelqu'un : **Kann ich bitte mit Herrn Weber "
                    "sprechen?** — Puis-je parler à Monsieur Weber ?\n\n"
                    "Pour épeler un nom au téléphone, on utilise souvent le tableau "
                    "d'épellation : *A wie Anton, B wie Berta…*"
                ),
            },
            {
                "titre": "2. Les verbes de la communication",
                "texte": (
                    "| Verbe | Sens | Exemple |\n|---|---|---|\n"
                    "| **anrufen** | appeler (tél.) | *Ich rufe Sie morgen an.* |\n"
                    "| **zurückrufen** | rappeler | *Ich rufe Sie zurück.* |\n"
                    "| **weiterleiten** | transférer | *Ich leite die E-Mail weiter.* |\n"
                    "| **erreichen** | joindre | *Sie können mich unter … erreichen.* |\n"
                    "| **sich melden** | se manifester | *Ich melde mich.* |\n"
                    "| **informieren** | informer | *Ich informiere Sie.* |\n"
                    "| **klären** | clarifier | *Wir klären das.* |\n\n"
                    "Les trois premiers sont **séparables** : anrufen → rufe … an, "
                    "zurückrufen → rufe … zurück, weiterleiten → leite … weiter."
                ),
            },
            {
                "titre": "3. Écrire un e-mail professionnel",
                "texte": (
                    "**Structure d'un e-mail** :\n\n"
                    "1. **Betreff** (objet) — court et précis : *Termin am Montag*\n"
                    "2. **Anrede** (formule d'appel) :\n"
                    "   - *Sehr geehrte Frau Weber,* (très formel, à une femme)\n"
                    "   - *Sehr geehrter Herr Weber,* (à un homme)\n"
                    "   - *Liebe Frau Weber,* (si l'on se connaît)\n"
                    "3. **Le corps** — une idée par paragraphe, phrases courtes\n"
                    "4. **Formule de fin** :\n"
                    "   - *Mit freundlichen Grüßen* (cordialement — standard)\n"
                    "   - *Beste Grüße* (plus amical)\n"
                    "   - *Viele Grüße* (entre collègues)\n"
                    "5. **Signature** avec nom complet\n\n"
                    "Attention : en allemand, « Sehr geehrte… » suivi de virgule, puis "
                    "la phrase commence par une **minuscule**. Et **Sie** s'écrit "
                    "toujours avec une majuscule."
                ),
            },
            {
                "titre": "4. Demander, confirmer, reporter",
                "texte": (
                    "**Demander :**\n"
                    "- *Könnten Sie mir bitte … schicken?* — Pourriez-vous m'envoyer … ?\n"
                    "- *Ich hätte eine Frage.* — J'aurais une question.\n"
                    "- *Haben Sie einen Moment?* — Avez-vous un instant ?\n\n"
                    "**Confirmer :**\n"
                    "- *Gern bestätige ich Ihnen …* — Je vous confirme volontiers …\n"
                    "- *Das ist korrekt.* — C'est exact.\n\n"
                    "**Reporter :**\n"
                    "- *Können wir das auf morgen verschieben?*\n"
                    "- *Ich melde mich, sobald ich etwas weiß.* — Je vous contacte dès "
                    "que je sais quelque chose.\n\n"
                    "**sobald** ouvre une subordonnée : le verbe va à la fin."
                ),
            },
            {
                "titre": "5. La politesse professionnelle allemande",
                "texte": (
                    "Trois règles qui surprennent les francophones :\n\n"
                    "1. **Le vouvoiement est la règle absolue**, même entre collègues "
                    "qui se connaissent depuis des années — sauf accord explicite : "
                    "*Wir können uns duzen.*\n"
                    "2. **La franchise est une politesse** : dire qu'un délai n'est pas "
                    "tenable est apprécié ; le taire est mal vu.\n"
                    "3. **La ponctualité est une politesse** : un retard s'excuse, même "
                    "de cinq minutes, et s'annonce par téléphone.\n\n"
                    "Formules utiles : *Entschuldigen Sie die Verspätung* (excusez-moi "
                    "pour le retard) · *Vielen Dank für Ihr Verständnis* (merci de "
                    "votre compréhension)."
                ),
            },
            {
                "titre": "6. Relier deux phrases : und, oder, aber",
                "texte": (
                    "Trois petites conjonctions de coordination, très fréquentes au "
                    "travail comme dans la vie quotidienne. Elles se placent **entre "
                    "les deux propositions** et ne changent pas l'ordre des mots : "
                    "sujet + verbe, comme dans une phrase normale.\n\n"
                    "| Mot | Sens | Emploi |\n|---|---|---|\n"
                    "| **und** | et | ajoute une information |\n"
                    "| **oder** | ou | propose une alternative, ou pose une question |\n"
                    "| **aber** | mais | marque une opposition, un contraste |\n\n"
                    "**und**\n"
                    "- *Ich arbeite bei Siemens **und** wohne in München.*\n"
                    "- *Ich komme um acht **und** gehe gleich ins Büro.*\n\n"
                    "**oder**\n"
                    "- *Möchten Sie Tee **oder** Kaffee?*\n"
                    "- *Wir treffen uns um elf **oder** um zwölf.*\n"
                    "- *Kommst du mit, **oder** arbeitest du noch?*\n\n"
                    "**aber** — le verbe reste en position 2, immédiatement après le sujet\n"
                    "- *Ich arbeite viel, **aber** ich habe Spaß.*\n"
                    "- *Die Stelle ist gut, **aber** ich verdiene wenig.*\n"
                    "- *Es ist spät, **aber** ich bin noch im Büro.*\n\n"
                    "**Point de vigilance** : *aber* ne déplace pas le verbe. On dit "
                    "*…, aber **ich habe** Spaß* — jamais *aber habe ich Spaß*. "
                    "L'inversion se produit avec *denn* (car), pas avec *aber*.\n\n"
                    "**En situation professionnelle** :\n"
                    "- *Ich habe den Termin am Montag **und** die Besprechung am Dienstag.*\n"
                    "- *Ist Herr Weber heute da **oder** erst morgen?*\n"
                    "- *Die Arbeit ist interessant, **aber** die Arbeitszeit ist lang.*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — au bureau",
            "points": [
                {"son": "Betreff", "explication": "« bé-TRÈF » — le double f s'entend.",
                 "exemples": ["Betreff → bé-TRÈF", "treffen → TRÈ-fen", "offen → O-fen"]},
                {"son": "Grüßen", "explication": "Le ü et le ß : « GRÜ-sseune ».",
                 "exemples": ["Grüßen → GRÜ-sseune", "Grüße → GRÜ-sse", "süß → züs"]},
                {"son": "weiter-", "explication": "« VAÏ-ta ».",
                 "exemples": ["weiterleiten → VAÏ-ta-laï-ten", "weiter → VAÏ-ta", "leiten → LAÏ-ten"]},
                {"son": "-ung final", "explication": "« oung ».",
                 "exemples": ["Zeitung → TSAÏ-toung", "Bestellung → bé-CHTÈ-loung", "Wohnung → VO-noung"]},
                {"son": "ch après e/i", "explication": "Chuintement doux.",
                 "exemples": ["erreichen → èr-RAÏ-chen", "ich → ih-ch", "gleich → glaï-ch"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — communication professionnelle",
            "entrees": [
                {"de": "der Anruf, -e", "fr": "l'appel téléphonique",
                 "exemple": "Ich habe einen Anruf bekommen.", "exemple_fr": "J'ai reçu un appel."},
                {"de": "die E-Mail, -s", "fr": "l'e-mail",
                 "exemple": "Ich schreibe eine E-Mail.", "exemple_fr": "J'écris un e-mail."},
                {"de": "der Betreff", "fr": "l'objet (d'un e-mail)",
                 "exemple": "Der Betreff ist wichtig.", "exemple_fr": "L'objet est important."},
                {"de": "die Anrede, -n", "fr": "la formule d'appel",
                 "exemple": "Die Anrede ist sehr geehrter Herr Weber.", "exemple_fr": "La formule d'appel est « sehr geehrter Herr Weber »."},
                {"de": "der Termin, -e", "fr": "le rendez-vous",
                 "exemple": "Der Termin ist am Montag.", "exemple_fr": "Le rendez-vous est lundi."},
                {"de": "die Besprechung, -en", "fr": "la réunion",
                 "exemple": "Die Besprechung ist um zehn.", "exemple_fr": "La réunion est à dix heures."},
                {"de": "anrufen (ruft an)", "fr": "appeler (au téléphone)",
                 "exemple": "Ich rufe Sie morgen an.", "exemple_fr": "Je vous appelle demain."},
                {"de": "zurückrufen (ruft zurück)", "fr": "rappeler",
                 "exemple": "Ich rufe Sie um zwei zurück.", "exemple_fr": "Je vous rappelle à deux heures."},
                {"de": "weiterleiten (leitet weiter)", "fr": "transférer",
                 "exemple": "Ich leite die E-Mail weiter.", "exemple_fr": "Je transfère l'e-mail."},
                {"de": "erreichen (erreicht)", "fr": "joindre",
                 "exemple": "Sie erreichen mich unter dieser Nummer.", "exemple_fr": "Vous me joignez à ce numéro."},
                {"de": "sich melden (meldet sich)", "fr": "se manifester, recontacter",
                 "exemple": "Ich melde mich bis Freitag.", "exemple_fr": "Je vous recontacte avant vendredi."},
                {"de": "schicken (schickt)", "fr": "envoyer",
                 "exemple": "Können Sie mir das schicken?", "exemple_fr": "Pouvez-vous me l'envoyer ?"},
                {"de": "die Nachricht, -en", "fr": "le message",
                 "exemple": "Ich habe eine Nachricht bekommen.", "exemple_fr": "J'ai reçu un message."},
                {"de": "die Frage, -n", "fr": "la question",
                 "exemple": "Ich habe eine Frage.", "exemple_fr": "J'ai une question."},
                {"de": "die Antwort, -en", "fr": "la réponse",
                 "exemple": "Danke für die Antwort.", "exemple_fr": "Merci pour la réponse."},
                {"de": "die Nummer, -n", "fr": "le numéro",
                 "exemple": "Wie ist Ihre Nummer?", "exemple_fr": "Quel est votre numéro ?"},
                {"de": "die Durchwahl, -en", "fr": "le poste direct",
                 "exemple": "Meine Durchwahl ist 123.", "exemple_fr": "Mon poste direct est 123."},
                {"de": "mit freundlichen Grüßen", "fr": "cordialement",
                 "exemple": "Mit freundlichen Grüßen, Tovo Rakoto", "exemple_fr": "Cordialement, Tovo Rakoto"},
                {"de": "sobald", "fr": "dès que",
                 "exemple": "Ich melde mich, sobald ich etwas weiß.", "exemple_fr": "Je vous contacte dès que je sais quelque chose."},
                {"de": "leider nicht möglich", "fr": "malheureusement impossible",
                 "exemple": "Das ist leider nicht möglich.", "exemple_fr": "Cela n'est malheureusement pas possible."},
            ],
        },
        "erreurs": [
            {"faux": "Hallo, hier ist Tovo.", "juste": "Guten Tag, Rakoto. Firma Weber, guten Tag.",
             "pourquoi": "Au téléphone professionnel, on donne le nom de l'entreprise et son nom. « Hallo » est réservé aux amis."},
            {"faux": "Sehr geehrte Herr Weber,", "juste": "Sehr geehrter Herr Weber,",
             "pourquoi": "La terminaison dépend du destinataire : geehrter pour un homme, geehrte pour une femme."},
            {"faux": "Mit freundlichen Grüßen. Ich hoffe auf eine Antwort.", "juste": "Mit freundlichen Grüßen\nTovo Rakoto",
             "pourquoi": "La formule de fin est suivie d'une virgule ou d'un retour à la ligne, puis de la signature. On n'ajoute pas de phrase après."},
            {"faux": "Ich leite weiter die E-Mail.", "juste": "Ich leite die E-Mail weiter.",
             "pourquoi": "Le verbe séparable envoie sa particule à la FIN : weiter."},
            {"faux": "Ich rufe Sie zurück morgen.", "juste": "Ich rufe Sie morgen zurück.",
             "pourquoi": "La particule zurück reste à la fin, après le complément de temps."},
        ],
        "dialogue": {
            "titre": "Ein Anruf im Büro",
            "presentation": ("Un client appelle une entreprise. Il veut joindre une "
                             "collaboratrice. Vouvoiement."),
            "lignes": [
                {"qui": "Die Firma", "de": "Firma Weber, guten Tag. Was kann ich für Sie tun?",
                 "fr": "Entreprise Weber, bonjour. Que puis-je faire pour vous ?"},
                {"qui": "Herr Diallo", "de": "Guten Tag. Mein Name ist Diallo. Kann ich bitte mit Frau Klein sprechen?",
                 "fr": "Bonjour. Mon nom est Diallo. Puis-je parler à Madame Klein, s'il vous plaît ?"},
                {"qui": "Die Firma", "de": "Frau Klein ist gerade in einer Besprechung. Möchten Sie warten?",
                 "fr": "Madame Klein est justement en réunion. Souhaitez-vous attendre ?"},
                {"qui": "Herr Diallo", "de": "Nein, danke. Kann sie mich zurückrufen?",
                 "fr": "Non, merci. Peut-elle me rappeler ?"},
                {"qui": "Die Firma", "de": "Natürlich. Unter welcher Nummer erreiche ich Sie?",
                 "fr": "Bien sûr. À quel numéro puis-je vous joindre ?"},
                {"qui": "Herr Diallo", "de": "Unter null eins sieben sechs, zwei drei vier fünf.",
                 "fr": "Au 0176, 2345."},
                {"qui": "Die Firma", "de": "Ich notiere: null eins sieben sechs, zwei drei vier fünf.",
                 "fr": "Je note : 0176, 2345."},
                {"qui": "Herr Diallo", "de": "Genau. Vielen Dank und einen schönen Tag!",
                 "fr": "Exactement. Merci beaucoup et bonne journée !"},
            ],
            "explications": [
                {"expression": "Was kann ich für Sie tun?", "sens": "Que puis-je faire pour vous ?",
                 "note": "Formule d'accueil standard au téléphone professionnel."},
                {"expression": "gerade", "sens": "justement, en ce moment",
                 "note": "Sie ist gerade in einer Besprechung = elle est justement en réunion."},
                {"expression": "Unter welcher Nummer…", "sens": "À quel numéro…",
                 "note": "unter + datif pour le numéro de téléphone : unter dieser Nummer."},
                {"expression": "Ich notiere", "sens": "je note",
                 "note": "notieren = noter. Très utilisé au téléphone pour montrer qu'on écrit."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Ein Anruf im Büro',
                "presentation": (
                    'Un client appelle une entreprise. Il veut joindre une collaboratrice. Vouvoiement.'
                ),
                "lignes": [
                    {"qui": 'Die Firma', "de": 'Firma Weber, guten Tag. Was kann ich für Sie tun?', "fr": 'Entreprise Weber, bonjour. Que puis-je faire pour vous ?'},
                    {"qui": 'Herr Diallo', "de": 'Guten Tag. Mein Name ist Diallo. Kann ich bitte mit Frau Klein sprechen?', "fr": "Bonjour. Mon nom est Diallo. Puis-je parler à Madame Klein, s'il vous plaît ?"},
                    {"qui": 'Die Firma', "de": 'Frau Klein ist gerade in einer Besprechung. Möchten Sie warten?', "fr": 'Madame Klein est justement en réunion. Souhaitez-vous attendre ?'},
                    {"qui": 'Herr Diallo', "de": 'Nein, danke. Kann sie mich zurückrufen?', "fr": 'Non, merci. Peut-elle me rappeler ?'},
                    {"qui": 'Die Firma', "de": 'Natürlich. Unter welcher Nummer erreiche ich Sie?', "fr": 'Bien sûr. À quel numéro puis-je vous joindre ?'},
                    {"qui": 'Herr Diallo', "de": 'Unter null eins sieben sechs, zwei drei vier fünf.', "fr": 'Au 0176, 2345.'},
                    {"qui": 'Die Firma', "de": 'Ich notiere: null eins sieben sechs, zwei drei vier fünf.', "fr": 'Je note : 0176, 2345.'},
                    {"qui": 'Herr Diallo', "de": 'Genau. Vielen Dank und einen schönen Tag!', "fr": 'Exactement. Merci beaucoup et bonne journée !'},
                ],
                "explications": [
                    {"expression": 'Was kann ich für Sie tun?', "sens": 'Que puis-je faire pour vous ?', "note": "Formule d'accueil standard au téléphone professionnel."},
                    {"expression": 'gerade', "sens": 'justement, en ce moment', "note": 'Sie ist gerade in einer Besprechung = elle est justement en réunion.'},
                    {"expression": 'Unter welcher Nummer…', "sens": 'À quel numéro…', "note": 'unter + datif pour le numéro de téléphone : unter dieser Nummer.'},
                    {"expression": 'Ich notiere', "sens": 'je note', "note": "notieren = noter. Très utilisé au téléphone pour montrer qu'on écrit."},
                ],
            },
            {
                "titre": 'Eine E-Mail schreiben',
                "presentation": (
                    'Un employé rédige un e-mail pour reporter une réunion. Il commente ses choix de formulation.'
                ),
                "lignes": [
                    {"qui": 'Tovo', "de": 'Ich schreibe eine E-Mail an Frau Klein. Wie fange ich an?', "fr": "J'écris un e-mail à Madame Klein. Comment je commence ?"},
                    {"qui": 'Fara', "de": 'Mit « Sehr geehrte Frau Klein, » — mit Komma.', "fr": 'Par « Sehr geehrte Frau Klein, » — avec une virgule.'},
                    {"qui": 'Tovo', "de": 'Und dann? Betreff zuerst?', "fr": "Et ensuite ? L'objet d'abord ?"},
                    {"qui": 'Fara', "de": 'Ja, der Betreff steht oben: „Besprechung am Montag“.', "fr": "Oui, l'objet est en haut : « Réunion de lundi »."},
                    {"qui": 'Tovo', "de": 'Ich schreibe: „Leider kann ich am Montag nicht kommen.“', "fr": "J'écris : « Malheureusement, je ne peux pas venir lundi. »"},
                    {"qui": 'Fara', "de": 'Gut. Und dann eine Alternative anbieten.', "fr": 'Bien. Et ensuite propose une alternative.'},
                    {"qui": 'Tovo', "de": '„Können wir die Besprechung auf Dienstag verschieben?“', "fr": '« Pouvons-nous reporter la réunion à mardi ? »'},
                    {"qui": 'Fara', "de": 'Perfekt. Und am Ende: „Mit freundlichen Grüßen, Tovo Rakoto“.', "fr": 'Parfait. Et à la fin : « Cordialement, Tovo Rakoto ».'},
                    {"qui": 'Tovo', "de": 'Danke! Die E-Mail ist jetzt fertig.', "fr": "Merci ! L'e-mail est prêt maintenant."},
                ],
                "explications": [
                    {"expression": 'Sehr geehrte Frau Klein', "sens": 'Madame Klein (formule très formelle)', "note": 'geehrte au féminin, geehrter au masculin. Toujours avec virgule.'},
                    {"expression": 'der Betreff steht oben', "sens": "l'objet figure en haut", "note": 'oben = en haut. Gegenüber : unten = en bas.'},
                    {"expression": 'eine Alternative anbieten', "sens": 'proposer une alternative', "note": 'anbieten est séparable : ich biete … an.'},
                ],
            },
        ],
        "resume": (
            "Au téléphone professionnel : nom de l'entreprise + votre nom + Guten Tag. "
            "Pour joindre : Kann ich bitte mit … sprechen? Pour rappeler : Kann sie "
            "mich zurückrufen? Un e-mail professionnel : Betreff, Sehr geehrte "
            "Frau/Herr …, corps, Mit freundlichen Grüßen, signature. Les verbes "
            "séparables : anrufen, zurückrufen, weiterleiten. Et deux politesses "
            "allemandes : le vouvoiement systématique et la ponctualité."
        ),
        "essentiel": [
            "Téléphone : « Firma X, nom, guten Tag » — jamais « Hallo »",
            "anrufen · zurückrufen · weiterleiten (particule à la fin)",
            "E-mail : Betreff → Sehr geehrte/r … → corps → Mit freundlichen Grüßen",
            "Sehr geehrte Frau · Sehr geehrter Herr + virgule",
            "Unter welcher Nummer erreiche ich Sie?",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c07-l03",
        "ordre": 3,
        "minutes": 30,
        "titre_de": "Bewerbung und Lebenslauf — Postuler en Allemagne",
        "titre_fr": "Candidature et CV — Postuler en Allemagne",
        "objectifs": [
            "Comprendre la structure d'une candidature allemande.",
            "Rédiger une lettre de motivation courte et correcte.",
            "Présenter son parcours à l'oral.",
            "Employer les verbes de modalité au passé (prétérit).",
        ],
        "intro": (
            "Postuler en Allemagne ne s'improvise pas : une candidature "
            "(**Bewerbung**) comprend un CV, une lettre de motivation et des "
            "diplômes, avec des codes précis. Cette leçon donne la structure, les "
            "formules et le vocabulaire pour un stage ou un premier emploi — et le "
            "prétérit des verbes de modalité, utile pour raconter son parcours."
        ),
        "explication": [
            {
                "titre": "1. Les pièces d'une candidature",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Bewerbung, -en** | la candidature |\n"
                    "| **das Anschreiben** | la lettre de motivation |\n"
                    "| **der Lebenslauf** | le CV |\n"
                    "| **das Zeugnis, -se** | le diplôme, le certificat |\n"
                    "| **die Referenz, -en** | la référence |\n"
                    "| **die Stelle, -n** | le poste |\n\n"
                    "En Allemagne, la candidature est **complète dès le premier envoi** "
                    ": on n'envoie pas un CV seul pour « voir ». Et le CV comporte "
                    "souvent une **photo** — habitude encore courante, même si elle "
                    "n'est pas obligatoire.\n\n"
                    "Aujourd'hui, la plupart des candidatures se font par e-mail : "
                    "**ein PDF**, pas de fichiers multiples."
                ),
            },
            {
                "titre": "2. La lettre de motivation — structure",
                "texte": (
                    "**Cinq parties, une page maximum :**\n\n"
                    "1. **En-tête** : vos coordonnées, puis celles de l'entreprise\n"
                    "2. **Objet** : *Bewerbung als Praktikant im Bereich IT*\n"
                    "3. **Appel** : *Sehr geehrte Frau Klein, / Sehr geehrter Herr Weber,*\n"
                    "4. **Corps** en trois paragraphes :\n"
                    "   - pourquoi cette entreprise (1-2 phrases)\n"
                    "   - ce que vous apportez (formation, expérience)\n"
                    "   - ce que vous proposez et quand vous êtes disponible\n"
                    "5. **Fin** : *Mit freundlichen Grüßen* + signature\n\n"
                    "Formules pour commencer : **mit großem Interesse habe ich Ihre "
                    "Anzeige gelesen** (j'ai lu votre annonce avec un grand intérêt)."
                ),
            },
            {
                "titre": "3. Présenter son parcours à l'oral",
                "texte": (
                    "**Formules essentielles :**\n"
                    "- **Ich habe … studiert.** — J'ai étudié …\n"
                    "- **Ich habe eine Ausbildung als … gemacht.** — J'ai fait une "
                    "formation de …\n"
                    "- **Ich habe zwei Jahre bei … gearbeitet.** — J'ai travaillé deux "
                    "ans chez …\n"
                    "- **Ich habe Erfahrung in …** — J'ai de l'expérience en …\n"
                    "- **Ich spreche fließend Deutsch.** — Je parle couramment allemand.\n\n"
                    "Les **points forts** (Stärken) : zuverlässig (fiable), "
                    "teamfähig (capable de travailler en équipe), flexibel, "
                    "motiviert, pünktlich."
                ),
            },
            {
                "titre": "4. Le prétérit des modaux — pour le passé",
                "texte": (
                    "Au parfait, les modaux sont rares ; on emploie plutôt le **prétérit** :\n\n"
                    "| Verbe | ich | du | er/sie | wir | ihr | sie/Sie |\n|---|---|---|---|---|---|---|\n"
                    "| können | **konnte** | konntest | konnte | konnten | konntet | konnten |\n"
                    "| müssen | **musste** | musstest | musste | mussten | musstet | mussten |\n"
                    "| wollen | **wollte** | wolltest | wollte | wollten | wolltet | wollten |\n"
                    "| dürfen | **durfte** | durftest | durfte | durften | durftet | durften |\n"
                    "| sollen | **sollte** | solltest | sollte | sollten | solltet | sollten |\n\n"
                    "Exemples :\n"
                    "- *Ich **konnte** nicht kommen.* — Je n'ai pas pu venir.\n"
                    "- *Ich **musste** lange warten.* — J'ai dû attendre longtemps.\n"
                    "- *Wir **wollten** Sie anrufen.* — Nous voulions vous appeler."
                ),
            },
            {
                "titre": "5. L'entretien — questions fréquentes",
                "texte": (
                    "| Question | Sens |\n|---|---|\n"
                    "| **Erzählen Sie von sich.** | Parlez-moi de vous. |\n"
                    "| **Warum möchten Sie bei uns arbeiten?** | Pourquoi voulez-vous travailler chez nous ? |\n"
                    "| **Was sind Ihre Stärken?** | Quels sont vos points forts ? |\n"
                    "| **Wo sehen Sie sich in fünf Jahren?** | Où vous voyez-vous dans cinq ans ? |\n"
                    "| **Wann können Sie anfangen?** | Quand pouvez-vous commencer ? |\n"
                    "| **Haben Sie noch Fragen?** | Avez-vous encore des questions ? |\n\n"
                    "Bonnes réponses courtes : *Ich bin zuverlässig und teamfähig.* · "
                    "*Ich kann ab dem ersten nächsten Monats anfangen.* · *Ja, ich habe "
                    "eine Frage zum Arbeitsbeginn.*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — candidature",
            "points": [
                {"son": "Bewerbung", "explication": "« bé-VÈR-boung » — wer- se prononce "
                                                    "« vèr ».",
                 "exemples": ["Bewerbung → bé-VÈR-boung", "bewerben → bé-VÈR-ben", "werden → VÈR-den"]},
                {"son": "Lebenslauf", "explication": "« LÉ-bens-laouf » — le au se prononce "
                                                     "« aou ».",
                 "exemples": ["Lebenslauf → LÉ-bens-laouf", "laufen → LAOU-fen", "auch → aou-kh"]},
                {"son": "Anschreiben", "explication": "« AN-chraï-ben » — ch + r bien séparés.",
                 "exemples": ["Anschreiben → AN-chraï-ben", "schreiben → CHRAÏ-ben", "Schreibwaren"]},
                {"son": "Zeugnis", "explication": "« TSOÏG-niss » — eu se prononce « oï ».",
                 "exemples": ["Zeugnis → TSOÏG-niss", "zeugen → TSOÏ-guen", "neun → noïn"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["pünktlich → PÜNKT-lich", "zuverlässig → TSOU-fèr-LÈ-sich", "für → für"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — candidature",
            "entrees": [
                {"de": "die Bewerbung, -en", "fr": "la candidature",
                 "exemple": "Ich schreibe eine Bewerbung.", "exemple_fr": "J'écris une candidature."},
                {"de": "sich bewerben (bewirbt sich)", "fr": "postuler, candidater",
                 "exemple": "Ich bewerbe mich um die Stelle.", "exemple_fr": "Je candidate au poste."},
                {"de": "das Anschreiben, -", "fr": "la lettre de motivation",
                 "exemple": "Das Anschreiben ist wichtig.", "exemple_fr": "La lettre de motivation est importante."},
                {"de": "der Lebenslauf, -̈e", "fr": "le CV",
                 "exemple": "Mein Lebenslauf ist auf Deutsch.", "exemple_fr": "Mon CV est en allemand."},
                {"de": "das Zeugnis, -se", "fr": "le diplôme, le certificat",
                 "exemple": "Ich schicke meine Zeugnisse.", "exemple_fr": "J'envoie mes diplômes."},
                {"de": "die Erfahrung, -en", "fr": "l'expérience",
                 "exemple": "Ich habe viel Erfahrung.", "exemple_fr": "J'ai beaucoup d'expérience."},
                {"de": "die Stärke, -n", "fr": "la force, le point fort",
                 "exemple": "Meine Stärken sind Geduld und Teamarbeit.", "exemple_fr": "Mes points forts sont la patience et le travail d'équipe."},
                {"de": "zuverlässig", "fr": "fiable",
                 "exemple": "Ich bin sehr zuverlässig.", "exemple_fr": "Je suis très fiable."},
                {"de": "teamfähig", "fr": "capable de travailler en équipe",
                 "exemple": "Sie ist teamfähig.", "exemple_fr": "Elle sait travailler en équipe."},
                {"de": "motiviert", "fr": "motivé",
                 "exemple": "Ich bin motiviert.", "exemple_fr": "Je suis motivé."},
                {"de": "das Vorstellungsgespräch, -e", "fr": "l'entretien d'embauche",
                 "exemple": "Ich habe morgen ein Vorstellungsgespräch.", "exemple_fr": "J'ai un entretien demain."},
                {"de": "die Anzeige, -n", "fr": "l'annonce",
                 "exemple": "Ich habe Ihre Anzeige gelesen.", "exemple_fr": "J'ai lu votre annonce."},
                {"de": "die Frist, -en", "fr": "le délai",
                 "exemple": "Die Frist ist der 30. Mai.", "exemple_fr": "Le délai est le 30 mai."},
                {"de": "die Verfügbarkeit", "fr": "la disponibilité",
                 "exemple": "Meine Verfügbarkeit ist ab Juni.", "exemple_fr": "Ma disponibilité est à partir de juin."},
                {"de": "konnte (können)", "fr": "pouvais / ai pu (prétérit)",
                 "exemple": "Ich konnte nicht kommen.", "exemple_fr": "Je n'ai pas pu venir."},
                {"de": "musste (müssen)", "fr": "devais / ai dû (prétérit)",
                 "exemple": "Ich musste warten.", "exemple_fr": "J'ai dû attendre."},
                {"de": "wollte (wollen)", "fr": "voulais / ai voulu (prétérit)",
                 "exemple": "Ich wollte anrufen.", "exemple_fr": "Je voulais appeler."},
                {"de": "durfte (dürfen)", "fr": "avais le droit (prétérit)",
                 "exemple": "Ich durfte nicht mitkommen.", "exemple_fr": "Je n'avais pas le droit de venir."},
                {"de": "die Absage, -n", "fr": "le refus",
                 "exemple": "Ich habe eine Absage bekommen.", "exemple_fr": "J'ai reçu un refus."},
                {"de": "die Zusage, -n", "fr": "l'acceptation",
                 "exemple": "Ich habe eine Zusage bekommen.", "exemple_fr": "J'ai été accepté."},
            ],
        },
        "erreurs": [
            {"faux": "Ich bewerbe die Stelle.", "juste": "Ich bewerbe mich um die Stelle.",
             "pourquoi": "sich bewerben est réfléchi et se construit avec um : sich um etwas bewerben."},
            {"faux": "Sehr geehrte Herr Weber", "juste": "Sehr geehrter Herr Weber",
             "pourquoi": "Au masculin, la terminaison est -r : geehrter."},
            {"faux": "Ich habe gekonnt nicht kommen.", "juste": "Ich konnte nicht kommen.",
             "pourquoi": "Au passé, on emploie le prétérit pour les modaux : konnte, pas « habe gekonnt »."},
            {"faux": "Ich schicke mein Bewerbung.", "juste": "Ich schicke meine Bewerbung.",
             "pourquoi": "die Bewerbung est féminin : meine Bewerbung."},
        ],
        "dialogue": {
            "titre": "Das Vorstellungsgespräch",
            "presentation": ("Entretien d'embauche pour un poste de développeur dans "
                             "une entreprise de Hambourg. Vouvoiement."),
            "lignes": [
                {"qui": "Frau Klein", "de": "Guten Tag, Herr Rakoto. Erzählen Sie bitte von sich.",
                 "fr": "Bonjour, Monsieur Rakoto. Parlez-moi de vous, s'il vous plaît."},
                {"qui": "Herr Rakoto", "de": "Ich bin Tovo Rakoto, ich bin dreißig. Ich habe Informatik studiert.",
                 "fr": "Je suis Tovo Rakoto, j'ai trente ans. J'ai étudié l'informatique."},
                {"qui": "Frau Klein", "de": "Und was haben Sie danach gemacht?",
                 "fr": "Et qu'avez-vous fait ensuite ?"},
                {"qui": "Herr Rakoto", "de": "Ich habe zwei Jahre bei einer Firma in Antananarivo gearbeitet.",
                 "fr": "J'ai travaillé deux ans dans une entreprise à Antananarivo."},
                {"qui": "Frau Klein", "de": "Warum möchten Sie in Deutschland arbeiten?",
                 "fr": "Pourquoi voulez-vous travailler en Allemagne ?"},
                {"qui": "Herr Rakoto", "de": "Ich möchte meine Erfahrung erweitern und mein Deutsch verbessern.",
                 "fr": "Je voudrais élargir mon expérience et améliorer mon allemand."},
                {"qui": "Frau Klein", "de": "Was sind Ihre Stärken?",
                 "fr": "Quels sont vos points forts ?"},
                {"qui": "Herr Rakoto", "de": "Ich bin zuverlässig und teamfähig. Ich lerne sehr schnell.",
                 "fr": "Je suis fiable et capable de travailler en équipe. J'apprends très vite."},
                {"qui": "Frau Klein", "de": "Gut. Und wann könnten Sie anfangen?",
                 "fr": "Bien. Et quand pourriez-vous commencer ?"},
                {"qui": "Herr Rakoto", "de": "Ab dem ersten Juni, wenn es Ihnen passt.",
                 "fr": "À partir du premier juin, si cela vous convient."},
            ],
            "explications": [
                {"expression": "Erzählen Sie von sich", "sens": "Parlez-moi de vous",
                 "note": "La question d'ouverture rituelle d'un entretien allemand. "
                         "Réponse de 2 à 3 minutes, structurée : formation, expérience, motivation."},
                {"expression": "meine Erfahrung erweitern", "sens": "élargir mon expérience",
                 "note": "erweitern = élargir. Très employé en entretien, souhait personnel."},
                {"expression": "ab dem ersten Juni", "sens": "à partir du premier juin",
                 "note": "ab + datif : ab dem ersten Juni. Formule de disponibilité."},
                {"expression": "wenn es Ihnen passt", "sens": "si cela vous convient",
                 "note": "passen + datif de politesse : Ihnen."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Das Vorstellungsgespräch',
                "presentation": (
                    "Entretien d'embauche pour un poste de développeur dans une entreprise de Hambourg. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Frau Klein', "de": 'Guten Tag, Herr Rakoto. Erzählen Sie bitte von sich.', "fr": "Bonjour, Monsieur Rakoto. Parlez-moi de vous, s'il vous plaît."},
                    {"qui": 'Herr Rakoto', "de": 'Ich bin Tovo Rakoto, ich bin dreißig. Ich habe Informatik studiert.', "fr": "Je suis Tovo Rakoto, j'ai trente ans. J'ai étudié l'informatique."},
                    {"qui": 'Frau Klein', "de": 'Und was haben Sie danach gemacht?', "fr": "Et qu'avez-vous fait ensuite ?"},
                    {"qui": 'Herr Rakoto', "de": 'Ich habe zwei Jahre bei einer Firma in Antananarivo gearbeitet.', "fr": "J'ai travaillé deux ans dans une entreprise à Antananarivo."},
                    {"qui": 'Frau Klein', "de": 'Warum möchten Sie in Deutschland arbeiten?', "fr": 'Pourquoi voulez-vous travailler en Allemagne ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ich möchte meine Erfahrung erweitern und mein Deutsch verbessern.', "fr": 'Je voudrais élargir mon expérience et améliorer mon allemand.'},
                    {"qui": 'Frau Klein', "de": 'Was sind Ihre Stärken?', "fr": 'Quels sont vos points forts ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ich bin zuverlässig und teamfähig. Ich lerne sehr schnell.', "fr": "Je suis fiable et capable de travailler en équipe. J'apprends très vite."},
                    {"qui": 'Frau Klein', "de": 'Gut. Und wann könnten Sie anfangen?', "fr": 'Bien. Et quand pourriez-vous commencer ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ab dem ersten Juni, wenn es Ihnen passt.', "fr": 'À partir du premier juin, si cela vous convient.'},
                ],
                "explications": [
                    {"expression": 'Erzählen Sie von sich', "sens": 'Parlez-moi de vous', "note": "La question d'ouverture rituelle d'un entretien allemand. Réponse de 2 à 3 minutes, structurée : formation, expérience, motivation."},
                    {"expression": 'meine Erfahrung erweitern', "sens": 'élargir mon expérience', "note": 'erweitern = élargir. Très employé en entretien, souhait personnel.'},
                    {"expression": 'ab dem ersten Juni', "sens": 'à partir du premier juin', "note": 'ab + datif : ab dem ersten Juni. Formule de disponibilité.'},
                    {"expression": 'wenn es Ihnen passt', "sens": 'si cela vous convient', "note": 'passen + datif de politesse : Ihnen.'},
                ],
            },
            {
                "titre": 'Eine Absage — und wie man reagiert',
                "presentation": (
                    "Un candidat reçoit un refus. Il répond par e-mail — et la façon de le faire compte pour l'avenir."
                ),
                "lignes": [
                    {"qui": 'Die Firma (E-Mail)', "de": 'Sehr geehrter Herr Rakoto, vielen Dank für Ihre Bewerbung.', "fr": 'Monsieur Rakoto, merci beaucoup pour votre candidature.'},
                    {"qui": 'Die Firma (E-Mail)', "de": 'Leider können wir Ihnen die Stelle nicht anbieten.', "fr": 'Malheureusement, nous ne pouvons pas vous proposer le poste.'},
                    {"qui": 'Die Firma (E-Mail)', "de": 'Wir wünschen Ihnen viel Erfolg. Mit freundlichen Grüßen, Firma Weber', "fr": 'Nous vous souhaitons beaucoup de succès. Cordialement, Entreprise Weber'},
                    {"qui": 'Tovo', "de": 'Das ist schade. Aber ich antworte höflich.', "fr": "C'est dommage. Mais je réponds poliment."},
                    {"qui": 'Tovo (E-Mail)', "de": 'Sehr geehrte Frau Klein, vielen Dank für Ihre Rückmeldung.', "fr": 'Madame Klein, merci beaucoup pour votre retour.'},
                    {"qui": 'Tovo (E-Mail)', "de": 'Ich würde mich freuen, wenn wir in Kontakt bleiben könnten.', "fr": 'Je serais heureux que nous puissions rester en contact.'},
                    {"qui": 'Tovo (E-Mail)', "de": 'Mit freundlichen Grüßen, Tovo Rakoto', "fr": 'Cordialement, Tovo Rakoto'},
                    {"qui": 'Fara', "de": 'Das ist richtig so. Man weiß nie — vielleicht gibt es später eine Stelle.', "fr": "C'est bien comme ça. On ne sait jamais — peut-être qu'il y aura un poste plus tard."},
                ],
                "explications": [
                    {"expression": 'die Rückmeldung', "sens": 'le retour (réponse)', "note": 'Formule professionnelle pour toute réponse, positive ou négative.'},
                    {"expression": 'Ich würde mich freuen', "sens": 'Je serais heureux', "note": 'Conditionnel de politesse : würde + infinitif. Très employé dans les courriers.'},
                    {"expression": 'in Kontakt bleiben', "sens": 'rester en contact', "note": 'bleiben + in + datif. Formule de fin très courante après un refus.'},
                ],
            },
        ],
        "resume": (
            "Une candidature allemande est complète dès le premier envoi : "
            "Anschreiben, Lebenslauf, Zeugnisse. La lettre : objet « Bewerbung als "
            "… », appel Sehr geehrte/r …, trois paragraphes, Mit freundlichen Grüßen. "
            "Pour raconter son parcours : Ich habe … studiert / gearbeitet. Au passé, "
            "les modaux emploient le prétérit : konnte, musste, wollte, durfte, sollte. "
            "sich bewerben um + accusatif."
        ),
        "essentiel": [
            "Bewerbung = Anschreiben + Lebenslauf + Zeugnisse (tout dès le premier envoi)",
            "Bewerbung als … · Sehr geehrte/r … · Mit freundlichen Grüßen",
            "sich bewerben um + accusatif : Ich bewerbe mich um die Stelle",
            "Prétérit des modaux : konnte, musste, wollte, durfte, sollte",
            "Points forts : zuverlässig, teamfähig, motiviert, pünktlich",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c07", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : métiers ----------------------------------------------------
_ex("c07-l01-ex01", "c07-l01", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« Ich bin ___ . » (professeur)",
         "choix": ["ein Lehrer", "Lehrer", "der Lehrer", "einen Lehrer"], "bonne": 1,
         "explication": "Le métier s'annonce sans article : Ich bin Lehrer."},
        {"q": "« Ich arbeite ___ Siemens. » (employeur)",
         "choix": ["in", "bei", "an", "auf"], "bonne": 1,
         "explication": "bei + entreprise : bei Siemens."},
        {"q": "« Ich arbeite ___ der Produktion. » (service)",
         "choix": ["bei", "in", "an", "zu"], "bonne": 1,
         "explication": "Pour un service, on emploie in + datif : in der Produktion."},
        {"q": "La forme féminine de Arzt est :",
         "choix": ["Arztin", "Ärztin", "Arzte", "Arztine"], "bonne": 1,
         "explication": "Arzt → Ärztin, avec umlaut et -in."},
        {"q": "« Ich arbeite als ___ bei Bosch. »",
         "choix": ["Informatiker", "ein Informatiker", "der Informatiker", "Informatikers"],
         "bonne": 0,
         "explication": "Après als, le métier reste sans article."},
    ])

_ex("c07-l01-ex02", "c07-l01", "appariement", "entrainement",
    "Associez chaque métier à sa traduction.",
    [
        {"q": "der Krankenpfleger", "bonne": ["l'infirmier"], "explication": "der Krankenpfleger = l'infirmier."},
        {"q": "der Verkäufer", "bonne": ["le vendeur"], "explication": "der Verkäufer = le vendeur."},
        {"q": "der Koch", "bonne": ["le cuisinier"], "explication": "der Koch = le cuisinier ; féminin Köchin."},
        {"q": "der Ingenieur", "bonne": ["l'ingénieur"], "explication": "der Ingenieur = l'ingénieur."},
        {"q": "der Bäcker", "bonne": ["le boulanger"], "explication": "der Bäcker = le boulanger."},
    ])

_ex("c07-l01-ex03", "c07-l01", "complete", "entrainement",
    "Complétez avec bei ou in (+ article si nécessaire).",
    [
        {"q": "Ich arbeite ___ Mercedes.", "bonne": ["bei"],
         "explication": "Employeur : bei Mercedes."},
        {"q": "Ich arbeite ___ Büro.", "bonne": ["im"],
         "explication": "Lieu : in dem = im Büro."},
        {"q": "Sie arbeitet ___ einem Krankenhaus.", "bonne": ["in"],
         "explication": "Lieu de travail : in einem Krankenhaus."},
        {"q": "Er arbeitet ___ der Stadt Hamburg.", "bonne": ["bei"],
         "explication": "L'employeur est la ville : bei der Stadt Hamburg."},
        {"q": "Wir arbeiten ___ der Entwicklung.", "bonne": ["in"],
         "explication": "Service : in der Entwicklung."},
    ])

_ex("c07-l01-ex04", "c07-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Je suis informaticien.",
         "bonne": ["Ich bin Informatiker.", "Ich bin Informatiker"],
         "explication": "Sans article : Ich bin Informatiker."},
        {"q": "Je travaille chez Siemens dans la production.",
         "bonne": ["Ich arbeite bei Siemens in der Produktion.", "Ich arbeite bei Siemens in der Produktion"],
         "explication": "bei + entreprise, in + service."},
        {"q": "Quel est votre métier ?",
         "bonne": ["Was ist Ihr Beruf?", "Was ist Ihr Beruf"],
         "explication": "Formule standard, avec le possessif de politesse Ihr."},
        {"q": "Je travaille à temps partiel.",
         "bonne": ["Ich arbeite Teilzeit.", "Ich arbeite Teilzeit"],
         "explication": "Teilzeit sans article : Ich arbeite Teilzeit."},
    ])

# --- Leçon 2 : communication ----------------------------------------------
_ex("c07-l02-ex01", "c07-l02", "qcm", "decouverte",
    "Choisissez la formule professionnelle correcte.",
    [
        {"q": "Au téléphone professionnel, on répond :",
         "choix": ["Hallo!", "Firma Weber, guten Tag.", "Ja?", "Wer ist da?"], "bonne": 1,
         "explication": "Nom de l'entreprise + Guten Tag. « Hallo » est réservé aux proches."},
        {"q": "Pour demander à parler à quelqu'un :",
         "choix": ["Ich will Herr Weber.", "Kann ich bitte mit Herrn Weber sprechen?",
                   "Herr Weber, bitte!", "Wo ist Herr Weber?"],
         "bonne": 1,
         "explication": "Formule de politesse avec kann ich bitte mit … sprechen?"},
        {"q": "La formule d'appel formelle à une femme :",
         "choix": ["Sehr geehrte Frau Weber,", "Sehr geehrter Frau Weber,",
                   "Liebe Frau Weber,", "Hallo Frau Weber,"],
         "bonne": 0,
         "explication": "Au féminin : sehr geehrte. Au masculin : sehr geehrter."},
        {"q": "La formule de fin standard d'un e-mail professionnel :",
         "choix": ["Tschüss", "Mit freundlichen Grüßen", "Bis bald", "Danke"],
         "bonne": 1,
         "explication": "Mit freundlichen Grüßen est la formule standard, neutre et polie."},
        {"q": "« Ich ___ Sie morgen ___ . » (rappeler)",
         "choix": ["rufe … zurück", "zurückrufe … —", "an … rufe", "rufe … an"],
         "bonne": 0,
         "explication": "zurückrufen : rufe … zurück."},
    ])

_ex("c07-l02-ex02", "c07-l02", "complete", "entrainement",
    "Complétez avec la particule correcte (an, zurück, weiter).",
    [
        {"q": "Ich rufe Sie morgen ___ . (appeler)", "bonne": ["an"],
         "explication": "anrufen : rufe … an."},
        {"q": "Ich rufe Sie später ___ . (rappeler)", "bonne": ["zurück"],
         "explication": "zurückrufen : rufe … zurück."},
        {"q": "Ich leite die E-Mail ___ . (transférer)", "bonne": ["weiter"],
         "explication": "weiterleiten : leite … weiter."},
        {"q": "Kannst du mich bitte ___ ? (appeler)", "bonne": ["anrufen"],
         "explication": "Après un modal, le verbe séparable reste entier : anrufen."},
        {"q": "Ich möchte die Nachricht ___ . (transférer)", "bonne": ["weiterleiten"],
         "explication": "Après möchten, le verbe reste entier : weiterleiten."},
    ])

_ex("c07-l02-ex03", "c07-l02", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "En Allemagne, on tutoie systématiquement ses collègues.", "bonne": False,
         "explication": "Le vouvoiement est la règle, même entre collègues, sauf accord "
                        "explicite (« Wir können uns duzen »)."},
        {"q": "« Mit freundlichen Grüßen » est la formule de fin standard d'un e-mail.",
         "bonne": True,
         "explication": "C'est la formule professionnelle neutre et polie."},
        {"q": "La ponctualité est considérée comme une politesse en Allemagne.", "bonne": True,
         "explication": "Un retard s'annonce par téléphone et s'excuse, même de cinq minutes."},
        {"q": "« Sehr geehrte Herr Weber » est correct.", "bonne": False,
         "explication": "Au masculin : Sehr geehrter Herr Weber."},
    ])

_ex("c07-l02-ex04", "c07-l02", "correction", "consolidation",
    "Corrigez chaque phrase.",
    [
        {"q": "Hallo, hier ist Tovo.", "bonne": ["Guten Tag, hier ist Tovo.", "Guten Tag, Rakoto."],
         "explication": "Au professionnel, on évite « Hallo » : Guten Tag avec son nom."},
        {"q": "Sehr geehrte Herr Weber,", "bonne": ["Sehr geehrter Herr Weber,"],
         "explication": "Masculin : geehrter."},
        {"q": "Ich leite weiter die E-Mail.", "bonne": ["Ich leite die E-Mail weiter."],
         "explication": "La particule reste à la fin."},
        {"q": "Ich rufe Sie zurück morgen.", "bonne": ["Ich rufe Sie morgen zurück."],
         "explication": "La particule à la fin, après le complément de temps."},
    ])

# --- Leçon 3 : candidature ------------------------------------------------
_ex("c07-l03-ex01", "c07-l03", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« Ich ___ mich um die Stelle. » (candidater)",
         "choix": ["bewerbe", "bewirbe", "bewerbt", "bewerben"], "bonne": 0,
         "explication": "sich bewerben : ich bewerbe mich um die Stelle."},
        {"q": "Au prétérit, « können » à la 1re personne :",
         "choix": ["konnte", "kannte", "gekonnt", "könnte"], "bonne": 0,
         "explication": "Le prétérit de können est konnte."},
        {"q": "Au prétérit, « müssen » à la 1re personne :",
         "choix": ["musste", "gemusst", "müsste", "mussten"], "bonne": 0,
         "explication": "Le prétérit de müssen est musste."},
        {"q": "Que contient une candidature allemande complète ?",
         "choix": ["Seulement un CV", "Anschreiben + Lebenslauf + Zeugnisse",
                   "Seulement une lettre", "Un appel téléphonique"],
         "bonne": 1,
         "explication": "En Allemagne, la candidature est complète dès le premier envoi."},
        {"q": "« Ich bin ___ . » (fiable)",
         "choix": ["zuverlässig", "pünktlich", "teamfähig", "motiviert"], "bonne": 0,
         "explication": "zuverlässig = fiable."},
    ])

_ex("c07-l03-ex02", "c07-l03", "complete", "entrainement",
    "Complétez avec le prétérit du modal.",
    [
        {"q": "Ich ___ nicht kommen. (können)", "bonne": ["konnte"],
         "explication": "Prétérit de können : konnte."},
        {"q": "Ich ___ lange warten. (müssen)", "bonne": ["musste"],
         "explication": "Prétérit de müssen : musste."},
        {"q": "Wir ___ Sie anrufen. (wollen)", "bonne": ["wollten"],
         "explication": "Prétérit de wollen à wir : wollten."},
        {"q": "Ich ___ nicht mitkommen. (dürfen)", "bonne": ["durfte"],
         "explication": "Prétérit de dürfen : durfte."},
        {"q": "Du ___ das nicht machen. (sollen)", "bonne": ["solltest"],
         "explication": "Prétérit de sollen à du : solltest."},
    ])

_ex("c07-l03-ex03", "c07-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Je candidate au poste.",
         "bonne": ["Ich bewerbe mich um die Stelle.", "Ich bewerbe mich um die Stelle"],
         "explication": "sich bewerben um + accusatif."},
        {"q": "J'ai étudié l'informatique.",
         "bonne": ["Ich habe Informatik studiert.", "Ich habe Informatik studiert"],
         "explication": "Perfekt : haben + studiert (pas de ge- avec -ieren)."},
        {"q": "Je n'ai pas pu venir.",
         "bonne": ["Ich konnte nicht kommen.", "Ich konnte nicht kommen"],
         "explication": "Prétérit du modal : konnte + infinitif à la fin."},
        {"q": "Je suis fiable et motivé.",
         "bonne": ["Ich bin zuverlässig und motiviert.", "Ich bin zuverlässig und motiviert"],
         "explication": "Adjectifs attributs, invariables après sein."},
    ])

# --- Leçon 1 bis : datif et conjonctions ----------------------------------
_ex("c07-l01-ex05", "c07-l01", "qcm", "entrainement",
    "Choisissez l'article correct au datif.",
    [
        {"q": "« Ich spreche mit ___ Chef. »",
         "choix": ["der", "den", "dem", "des"], "bonne": 2,
         "explication": "der Chef, masculin datif : dem."},
        {"q": "« Ich arbeite mit ___ Kollegin. »",
         "choix": ["der", "die", "dem", "den"], "bonne": 0,
         "explication": "die Kollegin, féminin datif : der."},
        {"q": "« Ich fahre mit ___ Bus. »",
         "choix": ["der", "den", "dem", "die"], "bonne": 2,
         "explication": "der Bus, masculin datif : dem."},
        {"q": "« Ich komme mit ___ Kindern. »",
         "choix": ["die", "den", "dem", "der"], "bonne": 1,
         "explication": "Pluriel datif : den Kindern, avec -n au nom."},
        {"q": "Quelle préposition ne demande PAS le datif ?",
         "choix": ["mit", "nach", "für", "seit"], "bonne": 2,
         "explication": "für demande l'accusatif ; mit, nach et seit demandent le datif."},
    ])

_ex("c07-l01-ex06", "c07-l01", "complete", "entrainement",
    "Complétez avec und, oder ou aber.",
    [
        {"q": "Ich arbeite bei Siemens ___ wohne in München. (et)", "bonne": ["und"],
         "explication": "und ajoute une information."},
        {"q": "Die Arbeit ist interessant, ___ die Arbeitszeit ist lang. (mais)", "bonne": ["aber"],
         "explication": "aber marque le contraste, sans inversion."},
        {"q": "Möchten Sie Tee ___ Kaffee? (ou)", "bonne": ["oder"],
         "explication": "oder propose une alternative."},
        {"q": "Ist Herr Weber heute da ___ erst morgen? (ou)", "bonne": ["oder"],
         "explication": "oder dans une question alternative."},
        {"q": "Es ist spät, ___ ich bin noch im Büro. (mais)", "bonne": ["aber"],
         "explication": "aber : le sujet vient après, puis le verbe."},
    ])

# --- Leçon 1 bis : banque et médias ---------------------------------------
_ex("c07-l01-ex07", "c07-l01", "qcm", "decouverte",
    "Choisissez le mot correct.",
    [
        {"q": "L'endroit où l'on retire de l'argent :",
         "choix": ["die Bank", "die Werkstatt", "der Markt", "das Amt"], "bonne": 0,
         "explication": "die Bank = la banque."},
        {"q": "« Geld ___ » signifie retirer de l'argent.",
         "choix": ["einzahlen", "abheben", "überweisen", "wechseln"], "bonne": 1,
         "explication": "abheben = retirer ; einzahlen = déposer."},
        {"q": "Le journal se dit :",
         "choix": ["die Zeitschrift", "die Zeitung", "die Nachricht", "die Sendung"],
         "bonne": 1, "explication": "die Zeitung = le journal quotidien."},
        {"q": "Les informations (radio, TV) :",
         "choix": ["die Nachrichten", "die Zeitungen", "die Blogs", "die Anzeigen"],
         "bonne": 0, "explication": "die Nachrichten = les informations."},
        {"q": "« Ich arbeite ___ der Abteilung für Marketing. »",
         "choix": ["auf", "in", "bei", "an"], "bonne": 1,
         "explication": "in + service : in der Abteilung."},
    ])

_ex("c07-l01-ex08", "c07-l01", "complete", "entrainement",
    "Complétez avec le mot du bureau.",
    [
        {"q": "Ich möchte ein ___ eröffnen. (compte)", "bonne": ["Konto"],
         "explication": "ein Konto eröffnen = ouvrir un compte."},
        {"q": "Die Firma ___ das Gehalt am Ersten. (vire)", "bonne": ["überweist"],
         "explication": "überweisen = virer. La terminaison -et à la 3e personne."},
        {"q": "Ich lese jeden Morgen die ___ . (journal)", "bonne": ["Zeitung"],
         "explication": "die Zeitung = le journal."},
        {"q": "Mein Arbeitsplatz ist im ___ in der dritten Etage. (bureau)", "bonne": ["Büro"],
         "explication": "im Büro = au bureau (datif)."},
        {"q": "Er arbeitet ___ der Baustelle. (sur le chantier)", "bonne": ["auf"],
         "explication": "auf der Baustelle : le chantier est une surface."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c07-exam", "c07-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 7 — toutes les leçons.",
    [
        {"q": "« Ich bin ___ . » (médecin, masculin)",
         "choix": ["ein Arzt", "Arzt", "der Arzt", "einen Arzt"], "bonne": 1,
         "explication": "Le métier s'annonce sans article."},
        {"q": "« Ich arbeite ___ Siemens. »",
         "choix": ["in", "bei", "an", "auf"], "bonne": 1,
         "explication": "bei + entreprise."},
        {"q": "« Ich arbeite ___ der Produktion. »",
         "choix": ["bei", "in", "an", "zu"], "bonne": 1,
         "explication": "in + service."},
        {"q": "Au téléphone professionnel :",
         "choix": ["Hallo!", "Firma Weber, guten Tag.", "Ja?", "Spreche ich!"], "bonne": 1,
         "explication": "Nom de l'entreprise + Guten Tag."},
        {"q": "Formule de fin d'e-mail professionnel :",
         "choix": ["Tschüss", "Mit freundlichen Grüßen", "Bis bald", "Danke schön"],
         "bonne": 1,
         "explication": "Mit freundlichen Grüßen."},
        {"q": "« Sehr ___ Frau Weber, »",
         "choix": ["geehrte", "geehrter", "geehrtes", "geehrt"], "bonne": 0,
         "explication": "Féminin : geehrte."},
        {"q": "« Ich ___ Sie morgen ___ . » (rappeler)",
         "choix": ["rufe … zurück", "zurückrufe … —", "an … rufe", "rufe … an"],
         "bonne": 0,
         "explication": "zurückrufen : rufe … zurück."},
        {"q": "Prétérit de können (ich) :",
         "choix": ["konnte", "kannte", "gekonnt", "könnte"], "bonne": 0,
         "explication": "konnte."},
        {"q": "Prétérit de müssen (ich) :",
         "choix": ["musste", "gemusst", "müsste", "mussen"], "bonne": 0,
         "explication": "musste."},
        {"q": "« Ich ___ mich um die Stelle. »",
         "choix": ["bewerbe", "bewirbe", "bewirbt", "bewerben"], "bonne": 0,
         "explication": "ich bewerbe mich um die Stelle."},
        {"q": "Traduisez : « Je travaille chez Siemens. »",
         "bonne": ["Ich arbeite bei Siemens.", "Ich arbeite bei Siemens"],
         "explication": "bei + entreprise."},
        {"q": "Traduisez : « Je n'ai pas pu venir. »",
         "bonne": ["Ich konnte nicht kommen.", "Ich konnte nicht kommen"],
         "explication": "konnte + infinitif à la fin."},
    ])

MODULE = [{
    "cle": "c07",
    "numero": 7,
    "genre": "chapitre",
    "titre_de": "Arbeitsalltag",
    "titre_fr": "Le quotidien au travail",
    "resume_fr": ("Parler de son métier et de ses tâches, téléphoner et écrire "
                  "professionnellement, postuler en Allemagne. Le prétérit des "
                  "verbes de modalité."),
    "objectifs": [
        "Présenter son métier et décrire ses tâches.",
        "Communiquer au téléphone et par e-mail.",
        "Comprendre une annonce et rédiger une candidature.",
        "Employer le prétérit des verbes de modalité.",
    ],
    "grammaire": "bei / in + datif\nVerbes professionnels\nVerbes séparables de la communication\nPrétérit des modaux (konnte, musste, wollte, durfte, sollte)\nStructures de la candidature",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
