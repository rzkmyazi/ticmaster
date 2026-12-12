# -*- coding: utf-8 -*-
"""Chapitre 2 — Freunde, Kollegen und ich.

Loisirs et goûts, métiers, famille, les articles der/die/das et les possessifs,
les verbes de modalité, le nombre de 20 à 100 et les quantités.

**Contenu original.** La progression suit celle du chapitre 2 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c02-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Was machst du gern? — Hobbys und Interessen",
        "titre_fr": "Qu'est-ce que tu aimes faire ? — Loisirs et centres d'intérêt",
        "objectifs": [
            "Parler de ses loisirs et de ses goûts avec gern, lieber, am liebsten.",
            "Conjuguer les verbes réguliers au présent (spielen, lesen, treffen…).",
            "Utiliser les verbes de modalité können et mögen.",
            "Poser une question fermée et y répondre (Ja / Nein / Doch).",
        ],
        "intro": (
            "La première conversation qu'on a vraiment en Allemagne — dans un cours, "
            "dans une colocation, à la pause — porte sur ce qu'on aime faire. Cette "
            "leçon donne les mots des loisirs et surtout les trois petits mots qui "
            "mesurent le goût : **gern**, **lieber**, **am liebsten**. Avec eux, tu "
            "peux dire en une phrase ce que tu aimes, ce que tu préfères, et ce que "
            "tu adores."
        ),
        "explication": [
            {
                "titre": "1. Les verbes réguliers au présent — la règle de base",
                "texte": (
                    "Un verbe à l'infinitif se termine en **-en** (machen, spielen, "
                    "lernen). On enlève cette terminaison et on ajoute :\n\n"
                    "| Personne | Terminaison | machen |\n|---|---|---|\n"
                    "| ich | -e | mache |\n"
                    "| du | -st | machst |\n"
                    "| er/sie/es | -t | macht |\n"
                    "| wir | -en | machen |\n"
                    "| ihr | -t | macht |\n"
                    "| sie/Sie | -en | machen |\n\n"
                    "Attention : aux 1re et 3e personnes du pluriel, la forme est "
                    "**identical à l'infinitif** (machen). Seule la place dans la phrase "
                    "dit qui fait quoi."
                ),
            },
            {
                "titre": "2. gern, lieber, am liebsten — l'échelle du goût",
                "texte": (
                    "Ces trois adverbes répondent à la question *Was machst du gern?*\n\n"
                    "- **gern** — volontiers, avec plaisir : *Ich spiele gern Fußball.*\n"
                    "- **lieber** — plutôt, de préférence : *Ich spiele lieber Tennis.*\n"
                    "- **am liebsten** — le plus : *Am liebsten lese ich Bücher.*\n\n"
                    "Ils se placent **après le verbe** : Sujet + verbe + gern + "
                    "complément. *Ich koche gern.* Et l'échelle est toujours "
                    "gern < lieber < am liebsten.\n\n"
                    "Pour refuser, on emploie **nicht gern** : *Ich sehe nicht gern "
                    "Fernsehen* (je n'aime pas regarder la télévision)."
                ),
            },
            {
                "titre": "3. Les verbes irréguliers : lesen, treffen, essen",
                "texte": (
                    "Trois verbes très fréquents changent de voyelle à la 2e et 3e "
                    "personne du singulier : **e → i** ou **e → ie**.\n\n"
                    "| Infinitif | du | er/sie/es |\n|---|---|---|\n"
                    "| **lesen** (lire) | liest | liest |\n"
                    "| **treffen** (rencontrer) | trifft | trifft |\n"
                    "| **essen** (manger) | isst | isst |\n"
                    "| **fahren** (aller en véhicule) | fährst | fährt |\n"
                    "| **schlafen** (dormir) | schläfst | schläft |\n\n"
                    "Attention à **treffen** : du **triffst** Freunde — la consonne "
                    "double disparaît devant -st. Et **essen** : du **isst** (un seul s "
                    "à l'écrit, deux à l'oral)."
                ),
            },
            {
                "titre": "4. können et mögen — les verbes de modalité",
                "texte": (
                    "Les verbes de modalité sont **irréguliers** et modifient un autre "
                    "verbe, qui part **à la fin** de la phrase à l'infinitif.\n\n"
                    "**können** (pouvoir, savoir) : ich **kann**, du **kannst**, er "
                    "**kann**, wir können, ihr könnt, sie können.\n"
                    "**mögen** (aimer, apprécier) : ich **mag**, du **magst**, er **mag**, "
                    "wir mögen, ihr mögt, sie mögen.\n\n"
                    "Exemples :\n"
                    "- *Ich **kann** gut kochen.* — Je sais bien cuisiner.\n"
                    "- *Ich **mag** Schokolade.* — J'aime le chocolat.\n"
                    "- *Kannst du schwimmen?* — Sais-tu nager ?\n\n"
                    "Remarque : ich et er/sie/es **n'ont pas de terminaison** avec können "
                    "et mögen (kann, mag) — c'est la marque des verbes de modalité."
                ),
            },
            {
                "titre": "5. La question fermée et les trois réponses",
                "texte": (
                    "Une question **fermée** commence par le verbe, sans mot "
                    "interrogatif : *Spielst du Fußball?* *Kommst du aus Berlin?*\n\n"
                    "Trois réponses possibles — et la troisième n'existe pas en français :\n\n"
                    "- **Ja** — oui : *Ja, ich spiele Fußball.*\n"
                    "- **Nein** — non : *Nein, ich spiele nicht Fußball.*\n"
                    "- **Doch** — si ! (pour contredire une question négative) :\n"
                    "  *Du spielst nicht Fußball? — **Doch**, ich spiele Fußball!*\n\n"
                    "**Doch** est une des fiertés de l'allemand : il répond « si » à une "
                    "question posée à la forme négative. En français, on dit aussi « si », "
                    "mais l'allemand en fait un mot à part entière, très utilisé."
                ),
            },
            {
                "titre": "6. Die Wochentage — les jours de la semaine",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Montag** | lundi |\n"
                    "| **der Dienstag** | mardi |\n"
                    "| **der Mittwoch** | mercredi |\n"
                    "| **der Donnerstag** | jeudi |\n"
                    "| **der Freitag** | vendredi |\n"
                    "| **der Samstag** (ou *Sonnabend* dans le nord) | samedi |\n"
                    "| **der Sonntag** | dimanche |\n\n"
                    "Tous **masculins**. Origine : *Sonntag* (jour du soleil) et "
                    "*Montag* (jour de la lune) viennent de l'astronomie ; *Mittwoch* "
                    "signifie littéralement « milieu de la semaine » — c'est le seul "
                    "jour qui ne porte pas le nom d'un dieu germanique, un choix "
                    "volontaire de l'Église au Moyen Âge.\n\n"
                    "**Situer dans la semaine** :\n"
                    "- *am Montag* — lundi (accompli ou habitude) : *Am Montag arbeite ich.*\n"
                    "- *am Montag abend* — lundi soir\n"
                    "- *jeden Montag* — tous les lundis : *Jeden Montag spiele ich Fußball.*\n"
                    "- *Montag**s*** — le lundi (habitude, sans préposition) : *Montags "
                    "ist das Museum geschlossen.*\n"
                    "- *diesen / nächsten / letzten Montag* — ce lundi / lundi prochain / "
                    "lundi dernier (accusatif, sans am)\n\n"
                    "**Attention** : *am Montag* pour un jour précis, *montags* pour "
                    "une habitude. Et *Mittwoch* a bien deux d : Mitt-woch.\n\n"
                    "**Dans la conversation** : *Welcher Tag ist heute?* — Quel jour "
                    "sommes-nous ? · *Heute ist Dienstag.* · *Am Wochenende* — le "
                    "week-end (*das Wochenende*, neutre)."
                ),
            },
            {
                "titre": "7. Sich verabreden — se donner rendez-vous",
                "texte": (
                    "**sich verabreden** signifie « convenir d'un rendez-vous ». Le "
                    "verbe est **pronominaux** et **séparable** : la particule *ver-* "
                    "reste attachée, mais le verbe se conjugue normalement.\n\n"
                    "| Personne | sich verabreden |\n|---|---|\n"
                    "| ich | verabrede mich |\n"
                    "| du | verabredest dich |\n"
                    "| er / sie | verabredet sich |\n"
                    "| wir | verabreden uns |\n"
                    "| ihr | verabredet euch |\n"
                    "| sie / Sie | verabreden sich |\n\n"
                    "Exemples :\n"
                    "- *Ich **verabrede mich** mit Mia.* — Je prends rendez-vous avec Mia.\n"
                    "- *Wir **haben uns** für acht Uhr **verabredet**.* — Nous nous "
                    "sommes donné rendez-vous à huit heures.\n"
                    "- *Wollen wir uns morgen **verabreden**?* — On se donne rendez-vous demain ?\n\n"
                    "**Les formules pour proposer un rendez-vous** :\n"
                    "- **Hast du am Samstag Zeit?** — Tu as du temps samedi ?\n"
                    "- **Hast du Lust, ins Kino zu gehen?** — Ça te dit d'aller au cinéma ?\n"
                    "- **Wollen wir uns um sieben treffen?** — On se retrouve à sept heures ?\n"
                    "- **Passt es dir um acht?** — Huit heures te convient ?\n\n"
                    "**Accepter** : *Ja, gern!* · *Abgemacht!* (entendu !) · *Das passt mir gut.*\n"
                    "**Refuser** : *Leider habe ich keine Zeit.* · *Das passt mir nicht, "
                    "aber Donnerstag wäre gut.*\n\n"
                    "**Ne pas confondre** :\n"
                    "- **sich verabreden** — convenir d'un rendez-vous (réciproque)\n"
                    "- **verabschieden** — saluer quelqu'un qui part, prendre congé\n"
                    "- **sich verabreden mit** + datif : la personne avec qui l'on convient"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — loisirs et goûts",
            "points": [
                {"son": "gern", "explication": "Le g se prononce « gu » doux, le r final "
                                               "devient un a léger.",
                 "exemples": ["gern → guè-rn", "lieber → LI-beu", "am liebsten → am LIP-steune"]},
                {"son": "ß après une voyelle longue", "explication": "Sifflement long, "
                                                                    "comme « s » dans « base ».",
                 "exemples": ["Fußball → FOUS-bal", "süß → züs", "heißen → HAÏ-sseune"]},
                {"son": "ch après i", "explication": "Chuintement fin, proche de « chien ».",
                 "exemples": ["ich → ih-ch", "Zeichnen → TSAÏCH-nen", "Bücher → BÜ-cheu"]},
                {"son": "eu / äu", "explication": "Se prononce « oï ».",
                 "exemples": ["Freunde → FROÏN-de", "Bäume → BOÏ-me", "heute → HOÏ-te"]},
                {"son": "sp au début", "explication": "Se prononce « chp ».",
                 "exemples": ["spielen → CHPI-leune", "Sport → CHPORT", "sprechen → CHPRÉ-chen"]},
                {"son": "st au début", "explication": "Se prononce « cht ».",
                 "exemples": ["Student → CHTOU-dent", "Stunde → CHTOUN-de", "stehen → CHTÉ-hen"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — loisirs et goûts",
            "entrees": [
                {"de": "das Hobby, -s", "fr": "le loisir, le passe-temps",
                 "exemple": "Mein Hobby ist Musik.", "exemple_fr": "Mon passe-temps est la musique."},
                {"de": "die Freizeit", "fr": "le temps libre",
                 "exemple": "In meiner Freizeit lese ich.", "exemple_fr": "Pendant mon temps libre, je lis."},
                {"de": "spielen (spielt)", "fr": "jouer",
                 "exemple": "Ich spiele gern Fußball.", "exemple_fr": "J'aime jouer au football."},
                {"de": "Fußball", "fr": "le football",
                 "exemple": "Spielst du Fußball?", "exemple_fr": "Joues-tu au football ?"},
                {"de": "Musik hören", "fr": "écouter de la musique",
                 "exemple": "Am liebsten höre ich Musik.", "exemple_fr": "Ce que j'aime le plus, c'est écouter de la musique."},
                {"de": "lesen (liest)", "fr": "lire",
                 "exemple": "Ich lese gern Bücher.", "exemple_fr": "J'aime lire des livres."},
                {"de": "das Buch, -̈er", "fr": "le livre",
                 "exemple": "Das Buch ist interessant.", "exemple_fr": "Le livre est intéressant."},
                {"de": "kochen (kocht)", "fr": "cuisiner",
                 "exemple": "Ich koche gern.", "exemple_fr": "J'aime cuisiner."},
                {"de": "tanzen (tanzt)", "fr": "danser",
                 "exemple": "Tanzt du gern?", "exemple_fr": "Aimes-tu danser ?"},
                {"de": "schwimmen (schwimmt)", "fr": "nager",
                 "exemple": "Ich schwimme jeden Samstag.", "exemple_fr": "Je nage chaque samedi."},
                {"de": "treffen (trifft)", "fr": "rencontrer, retrouver",
                 "exemple": "Ich treffe Freunde im Café.", "exemple_fr": "Je retrouve des amis au café."},
                {"de": "reisen (reist)", "fr": "voyager",
                 "exemple": "Am liebsten reise ich.", "exemple_fr": "Ce que j'aime le plus, c'est voyager."},
                {"de": "gern", "fr": "volontiers, avec plaisir",
                 "exemple": "Ich spiele gern Tennis.", "exemple_fr": "J'aime jouer au tennis."},
                {"de": "lieber", "fr": "plutôt, de préférence",
                 "exemple": "Lieber spiele ich Tennis.", "exemple_fr": "Je préfère jouer au tennis."},
                {"de": "am liebsten", "fr": "le plus, par-dessus tout",
                 "exemple": "Am liebsten lese ich.", "exemple_fr": "Ce que j'aime le plus, c'est lire."},
                {"de": "nicht gern", "fr": "pas volontiers, ne pas aimer",
                 "exemple": "Ich sehe nicht gern Fernsehen.", "exemple_fr": "Je n'aime pas regarder la télévision."},
                {"de": "das Fernsehen", "fr": "la télévision",
                 "exemple": "Siehst du gern Fernsehen?", "exemple_fr": "Aimes-tu regarder la télévision ?"},
                {"de": "können (kann)", "fr": "pouvoir, savoir (faire)",
                 "exemple": "Ich kann gut kochen.", "exemple_fr": "Je sais bien cuisiner."},
                {"de": "mögen (mag)", "fr": "aimer, apprécier",
                 "exemple": "Ich mag Schokolade.", "exemple_fr": "J'aime le chocolat."},
                {"de": "interessant", "fr": "intéressant",
                 "exemple": "Fußball ist interessant.", "exemple_fr": "Le football est intéressant."},
                {"de": "der Montag, -e", "fr": "lundi",
                 "exemple": "Am Montag habe ich Deutsch.", "exemple_fr": "Lundi, j'ai allemand."},
                {"de": "der Dienstag, -e", "fr": "mardi",
                 "exemple": "Am Dienstag arbeite ich bis sechs.", "exemple_fr": "Mardi, je travaille jusqu'à six heures."},
                {"de": "der Mittwoch, -e", "fr": "mercredi",
                 "exemple": "Am Mittwoch ist das Museum gratis.", "exemple_fr": "Le mercredi, le musée est gratuit."},
                {"de": "der Donnerstag, -e", "fr": "jeudi",
                 "exemple": "Am Donnerstag spielen wir Fußball.", "exemple_fr": "Jeudi, nous jouons au football."},
                {"de": "der Freitag, -e", "fr": "vendredi",
                 "exemple": "Am Freitag bin ich frei.", "exemple_fr": "Vendredi, je suis libre."},
                {"de": "der Samstag, -e", "fr": "samedi",
                 "exemple": "Am Samstag machen wir eine Party.", "exemple_fr": "Samedi, nous faisons une fête."},
                {"de": "der Sonntag, -e", "fr": "dimanche",
                 "exemple": "Am Sonntag schlafe ich lange.", "exemple_fr": "Dimanche, je dors longtemps."},
                {"de": "montags / dienstags", "fr": "le lundi / le mardi (habitude)",
                 "exemple": "Montags ist das Museum geschlossen.", "exemple_fr": "Le lundi, le musée est fermé."},
                {"de": "das Wochenende, -n", "fr": "le week-end",
                 "exemple": "Am Wochenende besuche ich Freunde.", "exemple_fr": "Le week-end, je rends visite à des amis."},
                {"de": "welcher Tag ist heute?", "fr": "quel jour sommes-nous ?",
                 "exemple": "Welcher Tag ist heute? — Dienstag.", "exemple_fr": "Quel jour sommes-nous ? — Mardi."},
                {"de": "nächsten Montag", "fr": "lundi prochain",
                 "exemple": "Nächsten Montag fangen die Kurse an.", "exemple_fr": "Lundi prochain, les cours commencent."},
                {"de": "jeden Tag", "fr": "chaque jour",
                 "exemple": "Ich lerne jeden Tag Vokabeln.", "exemple_fr": "J'apprends du vocabulaire chaque jour."},
                {"de": "sich verabreden (verabredet sich)", "fr": "se donner rendez-vous",
                 "exemple": "Ich verabrede mich mit Mia.", "exemple_fr": "Je prends rendez-vous avec Mia."},
                {"de": "Hast du Zeit?", "fr": "Tu as du temps ?",
                 "exemple": "Hast du am Samstag Zeit?", "exemple_fr": "Tu as du temps samedi ?"},
                {"de": "Hast du Lust?", "fr": "Ça te dit ?",
                 "exemple": "Hast du Lust, ins Kino zu gehen?", "exemple_fr": "Ça te dit d'aller au cinéma ?"},
                {"de": "Abgemacht!", "fr": "Entendu ! / D'accord !",
                 "exemple": "Um sieben? Abgemacht!", "exemple_fr": "À sept heures ? Entendu !"},
                {"de": "Passt es dir?", "fr": "Ça te convient ?",
                 "exemple": "Passt es dir um acht?", "exemple_fr": "Huit heures te convient ?"},
                {"de": "Das passt mir gut.", "fr": "Cela me convient.",
                 "exemple": "Donnerstag? Das passt mir gut.", "exemple_fr": "Jeudi ? Cela me convient."},
                {"de": "sich treffen (trifft sich)", "fr": "se retrouver, se voir",
                 "exemple": "Wir treffen uns um sieben vor dem Kino.",
                 "exemple_fr": "On se retrouve à sept heures devant le cinéma."},
                {"de": "sich verabschieden", "fr": "prendre congé, dire au revoir",
                 "exemple": "Ich verabschiede mich von meinen Kollegen.",
                 "exemple_fr": "Je prends congé de mes collègues."},
                {"de": "die Verabredung, -en", "fr": "le rendez-vous (entre amis)",
                 "exemple": "Ich habe eine Verabredung mit Tovo.",
                 "exemple_fr": "J'ai un rendez-vous avec Tovo."},
                {"de": "der Vorschlag, -̈e", "fr": "la proposition",
                 "exemple": "Das ist ein guter Vorschlag.", "exemple_fr": "C'est une bonne proposition."},
                {"de": "vorschlagen (schlägt vor)", "fr": "proposer",
                 "exemple": "Ich schlage acht Uhr vor.", "exemple_fr": "Je propose huit heures."},
                {"de": "Leider habe ich keine Zeit.", "fr": "Malheureusement, je n'ai pas le temps.",
                 "exemple": "Leider habe ich keine Zeit, aber Freitag?", "exemple_fr": "Je n'ai pas le temps, mais vendredi ?"},
            ],
        },
        "erreurs": [
            {"faux": "Ich spiele gern Fußball gern.", "juste": "Ich spiele gern Fußball.",
             "pourquoi": "Un seul adverbe de goût par phrase. Répéter gern ne renforce rien, ça alourdit."},
            {"faux": "Ich lese gern Bücher lesen.", "juste": "Ich lese gern Bücher.",
             "pourquoi": "L'infinitif ne se répète pas. Un seul verbe conjugué suffit à porter la phrase."},
            {"faux": "Du treffst Freunde.", "juste": "Du triffst Freunde.",
             "pourquoi": "treffen change de voyelle (e → i) et perd un f devant la terminaison : du triffst."},
            {"faux": "Ich kann kochen gut.", "juste": "Ich kann gut kochen.",
             "pourquoi": "Avec un verbe de modalité, l'infinitif va à la FIN : kann … kochen. Les compléments passent devant lui."},
            {"faux": "Du magst spielen Fußball?", "juste": "Magst du Fußball spielen?",
             "pourquoi": "Dans une question, le verbe de modalité passe en tête et l'infinitif reste à la fin."},
            {"faux": "In Montag habe ich Deutsch.", "juste": "Am Montag habe ich Deutsch.",
             "pourquoi": "Pour un jour, on emploie am (an + dem), jamais in."},
        ],
        "dialogue": {
            "titre": "In der Mittagspause",
            "presentation": ("Pause de midi dans une entreprise à Cologne. Deux collègues "
                             "se découvrent des loisirs. Tutoiement : ils ont le même âge."),
            "lignes": [
                {"qui": "Tim", "de": "Was machst du am Wochenende?",
                 "fr": "Que fais-tu ce week-end ?"},
                {"qui": "Fara", "de": "Ich spiele gern Fußball. Und du?",
                 "fr": "J'aime jouer au football. Et toi ?"},
                {"qui": "Tim", "de": "Ich spiele lieber Basketball. Fußball ist nichts für mich.",
                 "fr": "Je préfère le basket. Le football, ce n'est pas pour moi."},
                {"qui": "Fara", "de": "Schade! Kannst du schwimmen?",
                 "fr": "Dommage ! Sais-tu nager ?"},
                {"qui": "Tim", "de": "Ja, ich schwimme sehr gern. Am liebsten im See.",
                 "fr": "Oui, j'aime beaucoup nager. Surtout dans le lac."},
                {"qui": "Fara", "de": "Ich auch! Ich mag die Natur.",
                 "fr": "Moi aussi ! J'aime la nature."},
                {"qui": "Tim", "de": "Hörst du auch Musik?",
                 "fr": "Tu écoutes aussi de la musique ?"},
                {"qui": "Fara", "de": "Ja, aber ich lese lieber. Ich lese jeden Abend.",
                 "fr": "Oui, mais je préfère lire. Je lis chaque soir."},
            ],
            "explications": [
                {"expression": "Das ist nichts für mich", "sens": "Ce n'est pas pour moi",
                 "note": "Formule polie pour refuser une activité sans la dévaloriser."},
                {"expression": "Schade!", "sens": "Dommage !",
                 "note": "Se dit quand une information déçoit un peu. Très fréquent."},
                {"expression": "am Wochenende", "sens": "le week-end",
                 "note": "an + dem = am, au datif. Toujours « am Wochenende »."},
                {"expression": "jeden Abend", "sens": "chaque soir",
                 "note": "jeder au masculin accusatif : jeden Abend, jeden Tag, jeden Montag."},
            ],
        },
        "dialogues": [
            {
                "titre": 'In der Mittagspause',
                "presentation": (
                    'Pause de midi dans une entreprise à Cologne. Deux collègues se découvrent des loisirs. Tutoiement : ils ont le même âge.'
                ),
                "lignes": [
                    {"qui": 'Tim', "de": 'Was machst du am Wochenende?', "fr": 'Que fais-tu ce week-end ?'},
                    {"qui": 'Fara', "de": 'Ich spiele gern Fußball. Und du?', "fr": "J'aime jouer au football. Et toi ?"},
                    {"qui": 'Tim', "de": 'Ich spiele lieber Basketball. Fußball ist nichts für mich.', "fr": "Je préfère le basket. Le football, ce n'est pas pour moi."},
                    {"qui": 'Fara', "de": 'Schade! Kannst du schwimmen?', "fr": 'Dommage ! Sais-tu nager ?'},
                    {"qui": 'Tim', "de": 'Ja, ich schwimme sehr gern. Am liebsten im See.', "fr": "Oui, j'aime beaucoup nager. Surtout dans le lac."},
                    {"qui": 'Fara', "de": 'Ich auch! Ich mag die Natur.', "fr": "Moi aussi ! J'aime la nature."},
                    {"qui": 'Tim', "de": 'Hörst du auch Musik?', "fr": 'Tu écoutes aussi de la musique ?'},
                    {"qui": 'Fara', "de": 'Ja, aber ich lese lieber. Ich lese jeden Abend.', "fr": 'Oui, mais je préfère lire. Je lis chaque soir.'},
                ],
                "explications": [
                    {"expression": 'Das ist nichts für mich', "sens": "Ce n'est pas pour moi", "note": 'Formule polie pour refuser une activité sans la dévaloriser.'},
                    {"expression": 'Schade!', "sens": 'Dommage !', "note": 'Se dit quand une information déçoit un peu. Très fréquent.'},
                    {"expression": 'am Wochenende', "sens": 'le week-end', "note": 'an + dem = am, au datif. Toujours « am Wochenende ».'},
                    {"expression": 'jeden Abend', "sens": 'chaque soir', "note": 'jeder au masculin accusatif : jeden Abend, jeden Tag, jeden Montag.'},
                ],
            },
            {
                "titre": 'Auf einer Party im Wohnheim',
                "presentation": (
                    'Soirée dans une résidence étudiante à Dresde. Deux étudiantes qui ne se connaissent pas encore se parlent. Tutoiement : ce sont des étudiants du même âge.'
                ),
                "lignes": [
                    {"qui": 'Nina', "de": 'Du bist neu hier, oder? Ich bin Nina.', "fr": "Tu es nouveau ici, non ? Moi, c'est Nina."},
                    {"qui": 'Sahondra', "de": 'Ja, ich heiße Sahondra. Freut mich!', "fr": "Oui, je m'appelle Sahondra. Enchantée !"},
                    {"qui": 'Nina', "de": 'Was machst du in deiner Freizeit?', "fr": 'Que fais-tu pendant ton temps libre ?'},
                    {"qui": 'Sahondra', "de": 'Ich tanze gern und ich spiele Gitarre.', "fr": "J'aime danser et je joue de la guitare."},
                    {"qui": 'Nina', "de": 'Toll! Ich tanze auch gern, aber ich kann nicht singen.', "fr": "Génial ! J'aime aussi danser, mais je ne sais pas chanter."},
                    {"qui": 'Sahondra', "de": 'Ich auch nicht! Magst du Sport?', "fr": 'Moi non plus ! Tu aimes le sport ?'},
                    {"qui": 'Nina', "de": 'Ja, ich schwimme. Aber ich spiele nicht gern Fußball.', "fr": "Oui, je nage. Mais je n'aime pas jouer au football."},
                    {"qui": 'Sahondra', "de": 'Super, wir können zusammen schwimmen gehen!', "fr": 'Super, on peut aller nager ensemble !'},
                ],
                "explications": [
                    {"expression": 'Toll!', "sens": 'Génial ! Super !', "note": "Exclamation d'enthousiasme très courante. Moins fort que « fantastisch »."},
                    {"expression": 'Ich auch nicht', "sens": 'Moi non plus', "note": 'Réponse négative à une phrase négative. Pour une phrase positive : « Ich auch » (moi aussi).'},
                    {"expression": 'zusammen', "sens": 'ensemble', "note": "Se place avant le verbe à l'infinitif : zusammen schwimmen gehen."},
                ],
            },
        ],
        "resume": (
            "Pour parler de ses loisirs, on emploie **gern**, **lieber**, **am "
            "liebsten** — l'échelle du goût, toujours après le verbe. Les verbes "
            "réguliers prennent -e, -st, -t, -en, -t, -en ; les verbes comme lesen, "
            "treffen, essen changent de voyelle à la 2e et 3e personne (liest, "
            "trifft, isst). Les verbes de modalité **können** et **mögen** sont "
            "irréguliers et n'ont pas de terminaison à ich et er/sie/es. Une "
            "question fermée commence par le verbe, et l'on peut y répondre par "
            "**ja**, **nein** ou **doch** — le mot qui dit « si ! » à une question "
            "négative."
        ),
        "essentiel": [
            "gern (volontiers) < lieber (plutôt) < am liebsten (le plus)",
            "Verbes réguliers : -e, -st, -t, -en, -t, -en",
            "lesen → du liest · treffen → du triffst · essen → du isst",
            "können : ich kann, du kannst, er kann — sans terminaison à ich/er",
            "Avec un modal, l'infinitif va à la FIN : Ich kann gut kochen.",
            "Question fermée : verbe en tête (Spielst du Fußball?)",
            "Doch = « si ! » en réponse à une question négative.",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c02-l02",
        "ordre": 2,
        "minutes": 30,
        "titre_de": "Das ist mein Freund — Familie und Possessivartikel",
        "titre_fr": "Voici mon ami — La famille et les possessifs",
        "objectifs": [
            "Nommer les membres de la famille et présenter quelqu'un.",
            "Employer les articles possessifs mein, dein, sein, ihr, unser, euer, Ihr.",
            "Comprendre les trois genres : der, die, das.",
            "Utiliser les articles indéfinis ein / eine et la négation kein / keine.",
        ],
        "intro": (
            "Présenter sa famille, c'est la deuxième conversation qu'on a en "
            "Allemagne — et la première qu'on a avec une famille d'accueil. Cette "
            "leçon installe les trois genres (der, die, das), les possessifs "
            "(mein, dein, sein, ihr) et la négation des noms (kein). Trois "
            "mécanismes qui reviennent dans chaque phrase, jusqu'au B1."
        ),
        "explication": [
            {
                "titre": "1. Les trois genres : der, die, das",
                "texte": (
                    "Chaque nom allemand a un genre, et ce genre décide de la forme "
                    "de l'article, de l'adjectif et du possessif. Il faut donc "
                    "apprendre **le nom avec son article** : non pas « Vater » mais "
                    "« **der** Vater ».\n\n"
                    "| Genre | Article | Exemples |\n|---|---|---|\n"
                    "| masculin | **der** | der Vater, der Bruder, der Sohn |\n"
                    "| féminin | **die** | die Mutter, die Schwester, die Tochter |\n"
                    "| neutre | **das** | das Kind, das Baby, das Mädchen |\n"
                    "| pluriel | **die** | die Eltern, die Kinder, die Geschwister |\n\n"
                    "Le neutre n'a rien à voir avec le « neutre » français : **das "
                    "Mädchen** (la jeune fille) est neutre, tout comme **das Kind**. "
                    "Ce n'est pas une question de sens, c'est une propriété du mot."
                ),
            },
            {
                "titre": "2. Les possessifs — une terminaison qui suit le nom",
                "texte": (
                    "| Personne | Masculin/Neutre | Féminin/Pluriel |\n|---|---|---|\n"
                    "| ich | **mein** Vater | **meine** Mutter |\n"
                    "| du | **dein** Bruder | **deine** Schwester |\n"
                    "| er/es | **sein** Sohn | **seine** Tochter |\n"
                    "| sie | **ihr** Mann | **ihre** Frau |\n"
                    "| wir | **unser** Vater | **unsere** Mutter |\n"
                    "| ihr | **euer** Bruder | **eure** Schwester |\n"
                    "| sie/Sie | **ihr / Ihr** Kind | **ihre / Ihre** Familie |\n\n"
                    "La règle est simple : **-e** devant un nom féminin ou un pluriel, "
                    "rien devant un nom masculin ou neutre.\n\n"
                    "Attention à deux pièges : **ihr** peut signifier « son » (à elle) "
                    "ou « votre » (à vous, familier) ou « leur » ; seul le contexte "
                    "tranche. Et **euer** perd son -e- devant une terminaison : "
                    "*euer Vater* mais *eure Mutter*."
                ),
            },
            {
                "titre": "3. ein / eine / einen et la négation kein",
                "texte": (
                    "L'article indéfini suit le genre : **ein** Vater, **eine** "
                    "Mutter, **ein** Kind.\n\n"
                    "Sa négation n'est pas « nicht ein » mais **kein**, qui prend la "
                    "même terminaison : **kein** Vater, **keine** Mutter, **kein** Kind, "
                    "**keine** Kinder.\n\n"
                    "- *Das ist ein Bruder.* → *Das ist **kein** Bruder.*\n"
                    "- *Ich habe eine Schwester.* → *Ich habe **keine** Schwester.*\n\n"
                    "La distinction avec **nicht** est essentielle :\n"
                    "- **nicht** nie un verbe, un adjectif ou une phrase entière :\n"
                    "  *Ich arbeite **nicht**.* *Das ist **nicht** gut.*\n"
                    "- **kein** nie un nom précédé d'un article indéfini ou sans article :\n"
                    "  *Ich habe **kein** Auto.*"
                ),
            },
            {
                "titre": "4. Présenter quelqu'un — les formules",
                "texte": (
                    "Trois formules pour présenter une personne :\n\n"
                    "- **Das ist mein Bruder.** — Voici mon frère. (la plus simple)\n"
                    "- **Das ist Herr Keller, mein Lehrer.** — Voici M. Keller, mon "
                    "professeur. (nom + fonction)\n"
                    "- **Ich möchte dir Lena vorstellen.** — Je te présente Lena. "
                    "(registre soutenu)\n\n"
                    "Pour demander qui est quelqu'un : **Wer ist das?** — Wer ist "
                    "das? répond « qui », tandis que Was ist das? répond « quoi » "
                    "(pour un objet ou une fonction)."
                ),
            },
            {
                "titre": "5. Les métiers — avec ou sans article",
                "texte": (
                    "En allemand, on dit son métier **sans article** :\n\n"
                    "- *Ich bin Lehrer.* (je suis professeur)\n"
                    "- *Sie ist Ärztin.* (elle est médecin)\n"
                    "- *Er ist Student.* (il est étudiant)\n\n"
                    "La forme féminine se construit avec **-in** : Lehrer → Lehrerin, "
                    "Arzt → Ärztin, Student → Studentin. C'est une règle très "
                    "productive, et elle s'applique aussi aux nationalités : "
                    "Deutscher → Deutsche."
                ),
            },
            {
                "titre": "6. Ein Formular ausfüllen — remplir un formulaire",
                "texte": (
                    "Dès l'arrivée en Allemagne, on remplit des formulaires : "
                    "inscription à un cours, **Anmeldung** en mairie, dossier de "
                    "sécurité sociale. Les mêmes champs reviennent toujours.\n\n"
                    "| Champ du formulaire | Ce qu'on écrit |\n|---|---|\n"
                    "| **Familienname / Nachname** | Le nom de famille |\n"
                    "| **Vorname** | Le prénom |\n"
                    "| **Geburtsdatum** | La date de naissance : *12.05.2004* |\n"
                    "| **Geburtsort** | Le lieu de naissance |\n"
                    "| **Staatsangehörigkeit** | La nationalité : *madagassisch* |\n"
                    "| **Familienstand** | La situation de famille : *ledig* (célibataire), *verheiratet* (marié), *geschieden* (divorcé) |\n"
                    "| **Anschrift** | L'adresse : rue, numéro, code postal, ville |\n"
                    "| **Telefon / E-Mail** | Les coordonnées |\n"
                    "| **Unterschrift** | La signature — toujours à la fin |\n\n"
                    "**Deux pièges concrets :**\n"
                    "1. **La date s'écrit à l'envers** : jour.mois.année → *12.05.2004* "
                    "pour le 12 mai 2004. Un formulaire allemand ne comprendra pas "
                    "*05/12/2004*.\n"
                    "2. **Une case à cocher se remplit d'une croix** (✗), jamais d'un "
                    "point ni d'une coche ✓ — qui, elle, sert à sélectionner à l'écran.\n\n"
                    "**Vocabulaire du formulaire** : *ausfüllen* (remplir), *das Feld* "
                    "(le champ), *die Zeile* (la ligne), *die Unterschrift* (la "
                    "signature), *unterschreiben* (signer), *ankreuzen* (cocher), "
                    "*die Angaben* (les informations).\n\n"
                    "**Phrases utiles au guichet** : *Können Sie mir bitte helfen?* · "
                    "*Was muss ich hier schreiben?* (qu'est-ce que je dois écrire "
                    "ici ?) · *Ist das so richtig?* (est-ce correct ainsi ?)"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — famille et métiers",
            "points": [
                {"son": "ie (long)", "explication": "Un « i » long, l'inverse de ei.",
                 "exemples": ["die → dii", "Familie → fa-MI-li-e", "vier → fir"]},
                {"son": "z", "explication": "Toujours « ts ».",
                 "exemples": ["zwei → tswaï", "Eltern → ÈL-tern", "zusammen → tsou-ZA-men"]},
                {"son": "-er final", "explication": "Devient un « a » léger, jamais « èr ».",
                 "exemples": ["Vater → FA-ta", "Bruder → BROU-da", "Lehrer → LÈ-rha"]},
                {"son": "ä", "explication": "Un « è » ouvert.",
                 "exemples": ["Mädchen → MÈD-chen", "Ärztin → ÈRTS-tine", "spät → chpète"]},
                {"son": "eu", "explication": "Se prononce « oï ».",
                 "exemples": ["Freund → FROÏND", "euer → OÏ-a", "neun → noïn"]},
                {"son": "v dans Vater", "explication": "Se prononce « f ».",
                 "exemples": ["Vater → FA-ta", "vier → fir", "von → fon"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — la famille et les métiers",
            "entrees": [
                {"de": "der Vater, -̈", "fr": "le père",
                 "exemple": "Mein Vater wohnt in Antananarivo.", "exemple_fr": "Mon père habite à Antananarivo."},
                {"de": "die Mutter, -̈", "fr": "la mère",
                 "exemple": "Meine Mutter arbeitet im Krankenhaus.", "exemple_fr": "Ma mère travaille à l'hôpital."},
                {"de": "die Eltern (pl.)", "fr": "les parents",
                 "exemple": "Meine Eltern sind Lehrer.", "exemple_fr": "Mes parents sont professeurs."},
                {"de": "der Bruder, -̈", "fr": "le frère",
                 "exemple": "Ich habe einen Bruder.", "exemple_fr": "J'ai un frère."},
                {"de": "die Schwester, -n", "fr": "la sœur",
                 "exemple": "Meine Schwester ist Studentin.", "exemple_fr": "Ma sœur est étudiante."},
                {"de": "die Geschwister (pl.)", "fr": "les frères et sœurs",
                 "exemple": "Ich habe zwei Geschwister.", "exemple_fr": "J'ai deux frères et sœurs."},
                {"de": "der Sohn, -̈e", "fr": "le fils",
                 "exemple": "Ihr Sohn ist fünf.", "exemple_fr": "Son fils a cinq ans."},
                {"de": "die Tochter, -̈", "fr": "la fille (d'une famille)",
                 "exemple": "Das ist meine Tochter.", "exemple_fr": "Voici ma fille."},
                {"de": "das Kind, -er", "fr": "l'enfant",
                 "exemple": "Das Kind spielt im Garten.", "exemple_fr": "L'enfant joue dans le jardin."},
                {"de": "die Familie, -n", "fr": "la famille",
                 "exemple": "Meine Familie ist groß.", "exemple_fr": "Ma famille est grande."},
                {"de": "der Mann, -̈er", "fr": "l'homme, le mari",
                 "exemple": "Mein Mann kocht gern.", "exemple_fr": "Mon mari aime cuisiner."},
                {"de": "die Frau, -en", "fr": "la femme, l'épouse",
                 "exemple": "Meine Frau arbeitet hier.", "exemple_fr": "Ma femme travaille ici."},
                {"de": "der Freund, -e / die Freundin, -nen", "fr": "l'ami / l'amie",
                 "exemple": "Das ist mein Freund.", "exemple_fr": "Voici mon ami."},
                {"de": "der Kollege, -n / die Kollegin, -nen", "fr": "le collègue / la collègue",
                 "exemple": "Mein Kollege ist heute nicht da.", "exemple_fr": "Mon collègue n'est pas là aujourd'hui."},
                {"de": "der Lehrer, - / die Lehrerin, -nen", "fr": "le professeur / la professeure",
                 "exemple": "Er ist Lehrer von Beruf.", "exemple_fr": "Il est professeur de métier."},
                {"de": "der Arzt, -̈e / die Ärztin, -nen", "fr": "le médecin / la médecin",
                 "exemple": "Sie ist Ärztin.", "exemple_fr": "Elle est médecin."},
                {"de": "der Student, -en / die Studentin, -nen", "fr": "l'étudiant / l'étudiante",
                 "exemple": "Ich bin Student.", "exemple_fr": "Je suis étudiant."},
                {"de": "der Beruf, -e", "fr": "le métier",
                 "exemple": "Was ist Ihr Beruf?", "exemple_fr": "Quel est votre métier ?"},
                {"de": "arbeiten (arbeitet)", "fr": "travailler",
                 "exemple": "Ich arbeite in einem Büro.", "exemple_fr": "Je travaille dans un bureau."},
                {"de": "groß", "fr": "grand",
                 "exemple": "Meine Familie ist groß.", "exemple_fr": "Ma famille est grande."},
                {"de": "das Formular, -e", "fr": "le formulaire",
                 "exemple": "Bitte füllen Sie das Formular aus.", "exemple_fr": "Veuillez remplir le formulaire, s'il vous plaît."},
                {"de": "ausfüllen (füllt aus)", "fr": "remplir (un formulaire)",
                 "exemple": "Ich fülle das Formular aus.", "exemple_fr": "Je remplis le formulaire."},
                {"de": "das Feld, -er", "fr": "le champ, la case",
                 "exemple": "Schreiben Sie Ihren Namen in dieses Feld.", "exemple_fr": "Écrivez votre nom dans ce champ."},
                {"de": "die Anmeldung, -en", "fr": "l'inscription, l'enregistrement",
                 "exemple": "Die Anmeldung ist am Montag.", "exemple_fr": "L'inscription est lundi."},
                {"de": "das Geburtsdatum", "fr": "la date de naissance",
                 "exemple": "Mein Geburtsdatum ist der 12.05.2004.", "exemple_fr": "Ma date de naissance est le 12/05/2004."},
                {"de": "der Geburtsort, -e", "fr": "le lieu de naissance",
                 "exemple": "Mein Geburtsort ist Antananarivo.", "exemple_fr": "Mon lieu de naissance est Antananarivo."},
                {"de": "die Staatsangehörigkeit", "fr": "la nationalité",
                 "exemple": "Meine Staatsangehörigkeit ist madagassisch.", "exemple_fr": "Ma nationalité est malgache."},
                {"de": "der Familienstand", "fr": "la situation de famille",
                 "exemple": "Familienstand: ledig.", "exemple_fr": "Situation de famille : célibataire."},
                {"de": "die Anschrift, -en", "fr": "l'adresse postale",
                 "exemple": "Wie ist Ihre Anschrift?", "exemple_fr": "Quelle est votre adresse ?"},
                {"de": "die Unterschrift, -en", "fr": "la signature",
                 "exemple": "Hier fehlt Ihre Unterschrift.", "exemple_fr": "Votre signature manque ici."},
                {"de": "unterschreiben (unterschreibt)", "fr": "signer",
                 "exemple": "Unterschreiben Sie bitte hier.", "exemple_fr": "Signez ici, s'il vous plaît."},
                {"de": "ankreuzen (kreuzt an)", "fr": "cocher (d'une croix)",
                 "exemple": "Kreuzen Sie die richtige Antwort an.", "exemple_fr": "Cochez la bonne réponse."},
            ],
        },
        "erreurs": [
            {"faux": "Das ist mein Mutter.", "juste": "Das ist meine Mutter.",
             "pourquoi": "Mutter est féminin (die Mutter) : le possessif prend -e, donc meine."},
            {"faux": "Ich bin ein Lehrer.", "juste": "Ich bin Lehrer.",
             "pourquoi": "Le métier s'annonce sans article en allemand. Ajouter « ein » donne un sens de « un parmi d'autres » qui n'est pas voulu."},
            {"faux": "Ich habe nicht Geschwister.", "juste": "Ich habe keine Geschwister.",
             "pourquoi": "Devant un nom sans article, la négation est kein/keine, jamais nicht."},
            {"faux": "Das ist mein Bruder, er ist Lehrer.", "juste": "Das ist mein Bruder. Er ist Lehrer.",
             "pourquoi": "Deux phrases indépendantes : en allemand, on les sépare par un point, pas par une virgule."},
            {"faux": "Mein Vater ist eine Arzt.", "juste": "Mein Vater ist Arzt.",
             "pourquoi": "Le métier s'emploie sans article, et sans marque de genre rattachée au verbe."},
            {"faux": "Geburtsdatum: 05/12/2004", "juste": "Geburtsdatum: 12.05.2004",
             "pourquoi": "En Allemagne, la date s'écrit jour.mois.année, séparée par des points. L'ordre américain mois/jour est illisible pour un guichet."},
            {"faux": "ein Formular machen", "juste": "ein Formular ausfüllen",
             "pourquoi": "« Remplir un formulaire » se dit ausfüllen. « Machen » est trop vague pour un document officiel."},
        ],
        "dialogue": {
            "titre": "Das ist meine Familie",
            "presentation": ("Une nouvelle élève montre une photo de famille à sa "
                             "professeure, pendant la pause. Tutoiement avec la "
                             "professeure, qui a le même âge."),
            "lignes": [
                {"qui": "Lea", "de": "Ist das deine Familie?",
                 "fr": "C'est ta famille ?"},
                {"qui": "Sahondra", "de": "Ja. Das ist meine Mutter und das ist mein Vater.",
                 "fr": "Oui. Voici ma mère, et voici mon père."},
                {"qui": "Lea", "de": "Und wer ist das?",
                 "fr": "Et qui est-ce ?"},
                {"qui": "Sahondra", "de": "Das ist meine Schwester. Sie ist Studentin.",
                 "fr": "C'est ma sœur. Elle est étudiante."},
                {"qui": "Lea", "de": "Und der Junge? Dein Bruder?",
                 "fr": "Et le garçon ? Ton frère ?"},
                {"qui": "Sahondra", "de": "Nein, das ist mein Cousin. Ich habe keinen Bruder.",
                 "fr": "Non, c'est mon cousin. Je n'ai pas de frère."},
                {"qui": "Lea", "de": "Und deine Eltern? Wo wohnen sie?",
                 "fr": "Et tes parents ? Où habitent-ils ?"},
                {"qui": "Sahondra", "de": "Sie wohnen in Antananarivo, mit meiner Großmutter.",
                 "fr": "Ils habitent à Antananarivo, avec ma grand-mère."},
            ],
            "explications": [
                {"expression": "Wer ist das?", "sens": "Qui est-ce ?",
                 "note": "Wer pour une personne, Was pour une chose. La formule marche "
                         "aussi pour présenter quelqu'un."},
                {"expression": "keinen Bruder", "sens": "pas de frère",
                 "note": "kein prend ici la terminaison -en : Bruder est masculin "
                         "singulier et se trouve à l'accusatif (complément de haben)."},
                {"expression": "sie", "sens": "ils / elles",
                 "note": "Ici, sie est le pluriel « ils » et non le féminin « elle » : "
                         "il renvoie à « die Eltern »."},
                {"expression": "mit meiner Großmutter", "sens": "avec ma grand-mère",
                 "note": "mit est suivi du datif : die Großmutter → meiner Großmutter."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Das ist meine Familie',
                "presentation": (
                    'Une nouvelle élève montre une photo de famille à sa professeure, pendant la pause. Tutoiement avec la professeure, qui a le même âge.'
                ),
                "lignes": [
                    {"qui": 'Lea', "de": 'Ist das deine Familie?', "fr": "C'est ta famille ?"},
                    {"qui": 'Sahondra', "de": 'Ja. Das ist meine Mutter und das ist mein Vater.', "fr": 'Oui. Voici ma mère, et voici mon père.'},
                    {"qui": 'Lea', "de": 'Und wer ist das?', "fr": 'Et qui est-ce ?'},
                    {"qui": 'Sahondra', "de": 'Das ist meine Schwester. Sie ist Studentin.', "fr": "C'est ma sœur. Elle est étudiante."},
                    {"qui": 'Lea', "de": 'Und der Junge? Dein Bruder?', "fr": 'Et le garçon ? Ton frère ?'},
                    {"qui": 'Sahondra', "de": 'Nein, das ist mein Cousin. Ich habe keinen Bruder.', "fr": "Non, c'est mon cousin. Je n'ai pas de frère."},
                    {"qui": 'Lea', "de": 'Und deine Eltern? Wo wohnen sie?', "fr": 'Et tes parents ? Où habitent-ils ?'},
                    {"qui": 'Sahondra', "de": 'Sie wohnen in Antananarivo, mit meiner Großmutter.', "fr": 'Ils habitent à Antananarivo, avec ma grand-mère.'},
                ],
                "explications": [
                    {"expression": 'Wer ist das?', "sens": 'Qui est-ce ?', "note": "Wer pour une personne, Was pour une chose. La formule marche aussi pour présenter quelqu'un."},
                    {"expression": 'keinen Bruder', "sens": 'pas de frère', "note": "kein prend ici la terminaison -en : Bruder est masculin singulier et se trouve à l'accusatif (complément de haben)."},
                    {"expression": 'sie', "sens": 'ils / elles', "note": 'Ici, sie est le pluriel « ils » et non le féminin « elle » : il renvoie à « die Eltern ».'},
                    {"expression": 'mit meiner Großmutter', "sens": 'avec ma grand-mère', "note": 'mit est suivi du datif : die Großmutter → meiner Großmutter.'},
                ],
            },
            {
                "titre": 'Im Bewerbungsgespräch',
                "presentation": (
                    'Un entretien pour un stage dans une entreprise de logistique à Hambourg. Vouvoiement obligatoire. On parle du parcours, de la famille et du métier des parents — chose courante en Allemagne.'
                ),
                "lignes": [
                    {"qui": 'Frau Brandt', "de": 'Guten Tag, Herr Rakoto. Erzählen Sie bitte von sich.', "fr": "Bonjour, Monsieur Rakoto. Parlez-moi de vous, s'il vous plaît."},
                    {"qui": 'Herr Rakoto', "de": 'Guten Tag. Ich bin Tovo Rakoto, ich bin dreißig Jahre alt.', "fr": "Bonjour. Je suis Tovo Rakoto, j'ai trente ans."},
                    {"qui": 'Frau Brandt', "de": 'Was ist Ihr Beruf?', "fr": 'Quel est votre métier ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ich bin Informatiker. Ich arbeite in Antananarivo.', "fr": 'Je suis informaticien. Je travaille à Antananarivo.'},
                    {"qui": 'Frau Brandt', "de": 'Und Ihre Familie? Sind Sie verheiratet?', "fr": 'Et votre famille ? Êtes-vous marié ?'},
                    {"qui": 'Herr Rakoto', "de": 'Ja. Meine Frau ist Ärztin, wir haben zwei Kinder.', "fr": 'Oui. Ma femme est médecin, nous avons deux enfants.'},
                    {"qui": 'Frau Brandt', "de": 'Und Ihre Eltern? Wo wohnen sie?', "fr": 'Et vos parents ? Où habitent-ils ?'},
                    {"qui": 'Herr Rakoto', "de": 'Meine Eltern wohnen in Antsirabe. Mein Vater ist Rentner.', "fr": 'Mes parents habitent à Antsirabe. Mon père est retraité.'},
                    {"qui": 'Frau Brandt', "de": 'Danke. Wir melden uns nächste Woche.', "fr": 'Merci. Nous vous recontactons la semaine prochaine.'},
                ],
                "explications": [
                    {"expression": 'Erzählen Sie von sich', "sens": 'Parlez-moi de vous', "note": "Formule classique d'entretien. von + sich (datif) : von sich."},
                    {"expression": 'Sind Sie verheiratet?', "sens": 'Êtes-vous marié ?', "note": 'verheiratet est un adjectif, pas un verbe. On emploie sein.'},
                    {"expression": 'Wir melden uns', "sens": 'Nous vous recontactons', "note": "sich melden = reprendre contact. Formule de fin d'entretien, ni positive ni négative."},
                ],
            },
        ],
        "resume": (
            "Chaque nom a un genre : der, die, das — on l'apprend avec le nom. Les "
            "possessifs prennent **-e** devant un nom féminin ou pluriel (meine "
            "Mutter, deine Eltern) et rien devant un masculin ou un neutre (mein "
            "Vater, dein Kind). La négation d'un nom est **kein / keine**, pas "
            "nicht : Ich habe keine Geschwister. Les métiers s'annoncent sans "
            "article : Ich bin Lehrer. Un nom allemand s'apprend toujours avec son "
            "article et son pluriel."
        ),
        "essentiel": [
            "der / die / das — le genre fait partie du mot",
            "mein, dein, sein, ihr, unser, euer, Ihr + -e au féminin et au pluriel",
            "ein / eine — kein / keine (jamais « nicht ein »)",
            "Ich bin Lehrer (sans article), Sie ist Ärztin (-in au féminin)",
            "Wer ist das? (personne) · Was ist das? (chose)",
            "Das Mädchen est neutre — le genre n'est pas le sexe.",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c02-l03",
        "ordre": 3,
        "minutes": 28,
        "titre_de": "Zahlen bis hundert und Preise",
        "titre_fr": "Les nombres jusqu'à cent et les prix",
        "objectifs": [
            "Compter et comprendre les nombres de 20 à 100.",
            "Demander et dire un prix, payer.",
            "Employer les mots de la quantité : ein Kilo, ein Liter, eine Flasche.",
            "Écrire et comprendre les prix avec les centimes.",
        ],
        "intro": (
            "Au supermarché, dans un café ou sur un marché, les nombres reviennent "
            "en permanence — et c'est là qu'on se rend compte que l'allemand compte "
            "à l'envers : 21 se dit « un-et-vingt ». Cette leçon consolide les "
            "nombres jusqu'à cent, donne les mots des quantités et les formules du "
            "commerce : demander le prix, payer, remercier."
        ),
        "explication": [
            {
                "titre": "1. Les dizaines — la liste à connaître",
                "texte": (
                    "| Nombre | Allemand |\n|---|---|\n"
                    "| 20 | **zwanzig** |\n| 30 | **dreißig** |\n| 40 | **vierzig** |\n"
                    "| 50 | **fünfzig** |\n| 60 | **sechzig** |\n| 70 | **siebzig** |\n"
                    "| 80 | **achtzig** |\n| 90 | **neunzig** |\n| 100 | **hundert** |\n\n"
                    "Deux formes irrégulières : **dreißig** (avec ß, et non "
                    "« dreizig ») et **sechzig / siebzig** (le radical de sechs et "
                    "sieben perd une lettre)."
                ),
            },
            {
                "titre": "2. Entre deux dizaines : unité + und + dizaine",
                "texte": (
                    "C'est l'inversion systématique :\n\n"
                    "- 21 = **einundzwanzig**\n- 32 = **zweiunddreißig**\n"
                    "- 45 = **fünfundvierzig**\n- 58 = **achtundfünfzig**\n"
                    "- 67 = **siebenundsechzig**\n- 99 = **neunundneunzig**\n\n"
                    "Tout s'écrit **en un seul mot**. À l'oral, on entend d'abord "
                    "l'unité puis la dizaine — d'où les confusions au téléphone : "
                    "42 (zweiundvierzig) et 24 (vierundzwanzig) se ressemblent. Dans "
                    "ces cas, on répète ou on écrit."
                ),
            },
            {
                "titre": "3. Les prix : virgule et centimes",
                "texte": (
                    "En Allemagne, on sépare les euros des centimes par une **virgule**, "
                    "pas un point :\n\n"
                    "- 3,50 € se lit : **drei Euro fünfzig**\n"
                    "- 12,99 € se lit : **zwölf Euro neunundneunzig**\n"
                    "- 1,20 € se lit : **ein Euro zwanzig**\n\n"
                    "On ne prononce pas « Komma ». Pour dire « ça coûte » : **Das kostet "
                    "…** ou **Das macht …** (le commerçant dit « ça fait… »).\n\n"
                    "Vocabulaire du paiement : **bar** (en espèces), **mit Karte** "
                    "(par carte), **die Rechnung** (l'addition), **die Quittung** (le "
                    "ticket de caisse)."
                ),
            },
            {
                "titre": "4. Les quantités",
                "texte": (
                    "Pour acheter, on emploie des expressions de quantité :\n\n"
                    "- **ein Kilo** (un kilo) : *ein Kilo Tomaten*\n"
                    "- **ein Liter** (un litre) : *ein Liter Milch*\n"
                    "- **eine Flasche** (une bouteille) : *eine Flasche Wasser*\n"
                    "- **ein Glas** (un verre) : *ein Glas Saft*\n"
                    "- **ein Stück** (un morceau, une pièce) : *ein Stück Kuchen*\n"
                    "- **ein Paar** (une paire) : *ein Paar Schuhe*\n\n"
                    "Attention : **ein** devant Kilo, Liter, Glas (neutres), **eine** "
                    "devant Flasche (féminin). Ces noms de mesure se déclinent ensuite "
                    "au datif après la préposition : *mit einer Flasche Wasser*."
                ),
            },
            {
                "titre": "5. Demander le prix — les formules",
                "texte": (
                    "**Was kostet das?** (familier) · **Wie viel kostet das?** (neutre) "
                    "· **Was macht das?** (commerçant)\n\n"
                    "Réponses :\n"
                    "- **Das kostet drei Euro fünfzig.** — Ça coûte 3,50 €.\n"
                    "- **Zusammen zwölf Euro, bitte.** — Douze euros en tout, s'il vous plaît.\n"
                    "- **Das ist zu teuer.** — C'est trop cher.\n"
                    "- **Das ist günstig / billig.** — C'est bon marché.\n\n"
                    "À la caisse : **Zahlen bitte!** — vous payez, s'il vous plaît !"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — nombres et prix",
            "points": [
                {"son": "z", "explication": "Toujours « ts ».",
                 "exemples": ["zwanzig → TSVAN-tsig", "zehn → tsé-n", "zusammen → tsou-ZA-men"]},
                {"son": "ei", "explication": "« aï ».",
                 "exemples": ["einundzwanzig → AÏN-ount-tsvan-tsig", "drei → draï", "Preis → praïs"]},
                {"son": "-zig final", "explication": "Le g final devient un « ch » doux.",
                 "exemples": ["zwanzig → TSVAN-tsi-ch", "vierzig → FIR-tsi-ch", "billig → BI-li-ch"]},
                {"son": "ß", "explication": "« s » dur et long.",
                 "exemples": ["dreißig → DRAÏ-sig", "süß → züs", "Straße → CHTRA-sse"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["fünfzig → FÜNF-tsig", "gemüse → gué-MÜ-ze", "Brötchen → BRÖT-chen"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — achats et prix",
            "entrees": [
                {"de": "der Euro, -s", "fr": "l'euro",
                 "exemple": "Das kostet drei Euro.", "exemple_fr": "Ça coûte trois euros."},
                {"de": "der Cent, -s", "fr": "le centime",
                 "exemple": "Das kostet fünfzig Cent.", "exemple_fr": "Ça coûte cinquante centimes."},
                {"de": "kosten (kostet)", "fr": "coûter",
                 "exemple": "Wie viel kostet das?", "exemple_fr": "Combien ça coûte ?"},
                {"de": "bezahlen (bezahlt)", "fr": "payer",
                 "exemple": "Ich möchte bezahlen.", "exemple_fr": "Je voudrais payer."},
                {"de": "die Kasse, -n", "fr": "la caisse",
                 "exemple": "Die Kasse ist dort.", "exemple_fr": "La caisse est là-bas."},
                {"de": "die Quittung, -en", "fr": "le ticket de caisse",
                 "exemple": "Die Quittung, bitte.", "exemple_fr": "Le ticket, s'il vous plaît."},
                {"de": "das Kilo, -s", "fr": "le kilo",
                 "exemple": "Ein Kilo Tomaten, bitte.", "exemple_fr": "Un kilo de tomates, s'il vous plaît."},
                {"de": "der Liter, -", "fr": "le litre",
                 "exemple": "Ein Liter Milch.", "exemple_fr": "Un litre de lait."},
                {"de": "die Flasche, -n", "fr": "la bouteille",
                 "exemple": "Eine Flasche Wasser, bitte.", "exemple_fr": "Une bouteille d'eau, s'il vous plaît."},
                {"de": "das Glas, -̈er", "fr": "le verre",
                 "exemple": "Ein Glas Saft.", "exemple_fr": "Un verre de jus."},
                {"de": "das Stück, -e", "fr": "le morceau, la pièce",
                 "exemple": "Ein Stück Kuchen.", "exemple_fr": "Un morceau de gâteau."},
                {"de": "das Brot, -e", "fr": "le pain",
                 "exemple": "Das Brot kostet zwei Euro.", "exemple_fr": "Le pain coûte deux euros."},
                {"de": "die Milch", "fr": "le lait",
                 "exemple": "Ich trinke Milch.", "exemple_fr": "Je boive du lait."},
                {"de": "teuer", "fr": "cher",
                 "exemple": "Das ist zu teuer.", "exemple_fr": "C'est trop cher."},
                {"de": "günstig / billig", "fr": "bon marché",
                 "exemple": "Das ist sehr günstig.", "exemple_fr": "C'est très bon marché."},
                {"de": "der Supermarkt, -̈e", "fr": "le supermarché",
                 "exemple": "Ich gehe in den Supermarkt.", "exemple_fr": "Je vais au supermarché."},
                {"de": "der Markt, -̈e", "fr": "le marché",
                 "exemple": "Der Markt ist am Samstag.", "exemple_fr": "Le marché a lieu le samedi."},
                {"de": "brauchen (braucht)", "fr": "avoir besoin de",
                 "exemple": "Ich brauche zwei Euro.", "exemple_fr": "J'ai besoin de deux euros."},
                {"de": "zusammen", "fr": "ensemble, en tout",
                 "exemple": "Zusammen fünf Euro.", "exemple_fr": "Cinq euros en tout."},
                {"de": "bar", "fr": "en espèces",
                 "exemple": "Ich bezahle bar.", "exemple_fr": "Je paie en espèces."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe zwanzig und eins Jahre.", "juste": "Ich bin einundzwanzig Jahre alt.",
             "pourquoi": "Le nombre s'écrit en un mot (einundzwanzig) et l'âge se donne avec sein, pas haben."},
            {"faux": "Das kostet 3.50 Euro gesagt « drei Punkt fünf ».", "juste": "drei Euro fünfzig",
             "pourquoi": "Les prix se disent avec « Euro » et « fünfzig » ; le point décimal allemand est une virgule, et on ne prononce ni « Punkt » ni « Komma »."},
            {"faux": "Ich möchte zahlen bar.", "juste": "Ich möchte bar zahlen.",
             "pourquoi": "L'infinitif se place à la fin après un modal : möchte … zahlen."},
            {"faux": "Eine Kilo Tomaten, bitte.", "juste": "Ein Kilo Tomaten, bitte.",
             "pourquoi": "Kilo est neutre (das Kilo) : ein. Eine s'emploie devant un nom féminin (eine Flasche)."},
        ],
        "dialogue": {
            "titre": "Auf dem Wochenmarkt",
            "presentation": ("Sur le marché d'un quartier de Munich, une cliente achète "
                             "des fruits et du pain. Vouvoiement : c'est un commerce."),
            "lignes": [
                {"qui": "Die Verkäuferin", "de": "Guten Morgen! Was darf es sein?",
                 "fr": "Bonjour ! Qu'est-ce que je vous sers ?"},
                {"qui": "Ravaka", "de": "Guten Morgen. Ein Kilo Tomaten, bitte.",
                 "fr": "Bonjour. Un kilo de tomates, s'il vous plaît."},
                {"qui": "Die Verkäuferin", "de": "Gern. Noch etwas?",
                 "fr": "Avec plaisir. Autre chose ?"},
                {"qui": "Ravaka", "de": "Ja, ein Stück Käse und zwei Brötchen.",
                 "fr": "Oui, un morceau de fromage et deux petits pains."},
                {"qui": "Die Verkäuferin", "de": "Das macht zusammen acht Euro fünfzig.",
                 "fr": "Ça fait huit euros cinquante en tout."},
                {"qui": "Ravaka", "de": "Wie viel? Acht Euro fünfzig?",
                 "fr": "Combien ? Huit euros cinquante ?"},
                {"qui": "Die Verkäuferin", "de": "Genau. Bar oder mit Karte?",
                 "fr": "Exactement. En espèces ou par carte ?"},
                {"qui": "Ravaka", "de": "Bar, bitte. Hier sind zehn Euro.",
                 "fr": "En espèces, s'il vous plaît. Voici dix euros."},
                {"qui": "Die Verkäuferin", "de": "Danke, und einen Euro fünfzig zurück. Einen schönen Tag!",
                 "fr": "Merci, et un euro cinquante de retour. Bonne journée !"},
            ],
            "explications": [
                {"expression": "Was darf es sein?", "sens": "Qu'est-ce que je vous sers ?",
                 "note": "Formule de commerçant, très polie. S'emploie aussi au café."},
                {"expression": "Das macht zusammen …", "sens": "Ça fait … en tout",
                 "note": "« Machen » sert à donner le total, comme le « ça fait » français."},
                {"expression": "zurück", "sens": "de retour (la monnaie)",
                 "note": "On dit souvent « fünfzig zurück » pour rendre la monnaie."},
                {"expression": "Einen schönen Tag!", "sens": "Bonne journée !",
                 "note": "Formule de politesse en fin d'échange commercial. "
                         "Aussi : Einen schönen Abend!"},
            ],
        },
        "dialogues": [
            {
                "titre": 'Auf dem Wochenmarkt',
                "presentation": (
                    "Sur le marché d'un quartier de Munich, une cliente achète des fruits et du pain. Vouvoiement : c'est un commerce."
                ),
                "lignes": [
                    {"qui": 'Die Verkäuferin', "de": 'Guten Morgen! Was darf es sein?', "fr": "Bonjour ! Qu'est-ce que je vous sers ?"},
                    {"qui": 'Ravaka', "de": 'Guten Morgen. Ein Kilo Tomaten, bitte.', "fr": "Bonjour. Un kilo de tomates, s'il vous plaît."},
                    {"qui": 'Die Verkäuferin', "de": 'Gern. Noch etwas?', "fr": 'Avec plaisir. Autre chose ?'},
                    {"qui": 'Ravaka', "de": 'Ja, ein Stück Käse und zwei Brötchen.', "fr": 'Oui, un morceau de fromage et deux petits pains.'},
                    {"qui": 'Die Verkäuferin', "de": 'Das macht zusammen acht Euro fünfzig.', "fr": 'Ça fait huit euros cinquante en tout.'},
                    {"qui": 'Ravaka', "de": 'Wie viel? Acht Euro fünfzig?', "fr": 'Combien ? Huit euros cinquante ?'},
                    {"qui": 'Die Verkäuferin', "de": 'Genau. Bar oder mit Karte?', "fr": 'Exactement. En espèces ou par carte ?'},
                    {"qui": 'Ravaka', "de": 'Bar, bitte. Hier sind zehn Euro.', "fr": "En espèces, s'il vous plaît. Voici dix euros."},
                    {"qui": 'Die Verkäuferin', "de": 'Danke, und einen Euro fünfzig zurück. Einen schönen Tag!', "fr": 'Merci, et un euro cinquante de retour. Bonne journée !'},
                ],
                "explications": [
                    {"expression": 'Was darf es sein?', "sens": "Qu'est-ce que je vous sers ?", "note": "Formule de commerçant, très polie. S'emploie aussi au café."},
                    {"expression": 'Das macht zusammen …', "sens": 'Ça fait … en tout', "note": '« Machen » sert à donner le total, comme le « ça fait » français.'},
                    {"expression": 'zurück', "sens": 'de retour (la monnaie)', "note": 'On dit souvent « fünfzig zurück » pour rendre la monnaie.'},
                    {"expression": 'Einen schönen Tag!', "sens": 'Bonne journée !', "note": "Formule de politesse en fin d'échange commercial. Aussi : Einen schönen Abend!"},
                ],
            },
            {
                "titre": 'Im Café — die Rechnung',
                "presentation": (
                    "Dans un café de Vienne, deux amies commandent puis demandent l'addition. Tutoiement entre elles, vouvoiement avec le serveur."
                ),
                "lignes": [
                    {"qui": 'Der Kellner', "de": 'Guten Tag. Was möchten Sie trinken?', "fr": 'Bonjour. Que souhaitez-vous boire ?'},
                    {"qui": 'Nina', "de": 'Einen Kaffee, bitte. Und du, Sahondra?', "fr": "Un café, s'il vous plaît. Et toi, Sahondra ?"},
                    {"qui": 'Sahondra', "de": 'Ich möchte einen Tee mit Milch.', "fr": 'Je voudrais un thé au lait.'},
                    {"qui": 'Der Kellner', "de": 'Sehr gern. Möchten Sie auch ein Stück Kuchen?', "fr": 'Avec plaisir. Souhaitez-vous aussi un morceau de gâteau ?'},
                    {"qui": 'Nina', "de": 'Ja, ein Stück Apfelkuchen bitte. Für uns beide.', "fr": 'Oui, un morceau de gâteau aux pommes. Pour nous deux.'},
                    {"qui": 'Der Kellner', "de": 'Sehr gern. Das ist dann sieben Euro vierzig.', "fr": 'Avec plaisir. Cela fait sept euros quarante.'},
                    {"qui": 'Sahondra', "de": 'Die Rechnung, bitte!', "fr": "L'addition, s'il vous plaît !"},
                    {"qui": 'Der Kellner', "de": 'Zusammen oder getrennt?', "fr": 'Ensemble ou séparément ?'},
                    {"qui": 'Nina', "de": 'Getrennt, bitte. Danke schön!', "fr": "Séparément, s'il vous plaît. Merci beaucoup !"},
                ],
                "explications": [
                    {"expression": 'Die Rechnung, bitte', "sens": "L'addition, s'il vous plaît", "note": 'Formule standard au restaurant. On peut aussi faire un signe de la main, mais la phrase est plus polie.'},
                    {"expression": 'zusammen oder getrennt?', "sens": 'ensemble ou séparément ?', "note": 'Question posée systématiquement dans les cafés allemands.'},
                    {"expression": 'Für uns beide', "sens": 'Pour nous deux', "note": 'beide = les deux. Après für : für uns beide.'},
                ],
            },
        ],
        "resume": (
            "Les dizaines : zwanzig, dreißig, vierzig, fünfzig, sechzig, siebzig, "
            "achtzig, neunzig, hundert. Entre deux dizaines, l'allemand inverse : "
            "einundzwanzig (21), zweiunddreißig (32). Les prix se disent avec « Euro » "
            "et le nombre de centimes : drei Euro fünfzig. Les quantités s'expriment "
            "avec ein Kilo, ein Liter, eine Flasche, ein Stück — l'article suit le "
            "genre du nom de mesure. Au commerce : Was kostet das? · Das macht "
            "zusammen … · Bar oder mit Karte?"
        ),
        "essentiel": [
            "20 zwanzig · 30 dreißig · 40 vierzig · 50 fünfzig · 100 hundert",
            "21 = einundzwanzig — unité + und + dizaine, en un mot",
            "3,50 € = drei Euro fünfzig (virgule, jamais prononcée)",
            "ein Kilo · ein Liter · ein Glas (neutres) · eine Flasche (féminin)",
            "Was kostet das? · Das macht zusammen … · Die Rechnung, bitte!",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c02", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : loisirs et goûts -------------------------------------------
_ex("c02-l01-ex01", "c02-l01", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« Ich ___ gern Fußball. » (spielen)",
         "choix": ["spielt", "spiele", "spielst", "spielen"], "bonne": 1,
         "explication": "1re personne du singulier : spielen → spiele."},
        {"q": "« Was machst du ___? » (ce que tu aimes le plus)",
         "choix": ["gern", "lieber", "am liebsten", "nicht gern"], "bonne": 2,
         "explication": "am liebsten exprime le plus haut degré du goût."},
        {"q": "« Du ___ gern Bücher. » (lesen)",
         "choix": ["lest", "liest", "lese", "lesen"], "bonne": 1,
         "explication": "lesen change e → ie : du liest."},
        {"q": "« Ich ___ gut kochen. » (savoir faire)",
         "choix": ["kann", "kannst", "könne", "mag"], "bonne": 0,
         "explication": "können à la 1re personne : kann, sans terminaison."},
        {"q": "« ___ du Sport? — Nein, ich mache keinen Sport. »",
         "choix": ["Machst", "Mach", "Mache", "Macht"], "bonne": 0,
         "explication": "Question fermée : le verbe passe en tête, 2e personne du singulier = machst."},
    ])

_ex("c02-l01-ex02", "c02-l01", "complete", "entrainement",
    "Complétez avec la forme correcte du verbe entre parenthèses.",
    [
        {"q": "Ich ___ gern Musik. (hören)", "bonne": ["höre", "hoere"],
         "explication": "Verbe régulier à la 1re personne : höre."},
        {"q": "Du ___ gern Bücher. (lesen)", "bonne": ["liest"],
         "explication": "lesen est irrégulier : e → ie. Du liest."},
        {"q": "Er ___ Freunde im Café. (treffen)", "bonne": ["trifft"],
         "explication": "treffen : e → i et le f double disparaît devant la terminaison → trifft."},
        {"q": "Wir ___ jeden Tag Tennis. (spielen)", "bonne": ["spielen"],
         "explication": "1re personne du pluriel : la terminaison -en, identique à l'infinitif."},
        {"q": "___ du schwimmen? (können)", "bonne": ["kannst"],
         "explication": "können à la 2e personne du singulier : kannst."},
        {"q": "Ich ___ Schokolade. (mögen)", "bonne": ["mag"],
         "explication": "mögen à la 1re personne : mag, sans terminaison."},
    ])

_ex("c02-l01-ex03", "c02-l01", "vrai_faux", "decouverte",
    "Vrai ou faux ?",
    [
        {"q": "« gern » signifie « avec plaisir » et se place après le verbe.", "bonne": True,
         "explication": "Exact : Ich spiele gern Fußball."},
        {"q": "« Du treffst Freunde » est correct.", "bonne": False,
         "explication": "treffen change de voyelle : du triffst."},
        {"q": "« doch » répond « si ! » à une question négative.", "bonne": True,
         "explication": "Exact. C'est le mot qui n'a pas d'équivalent direct en français."},
        {"q": "« Ich kann gut kochen » place l'infinitif en position 2.", "bonne": False,
         "explication": "Avec un modal, l'infinitif va à la FIN : Ich kann gut kochen."},
    ])

_ex("c02-l01-ex04", "c02-l01", "traduction", "entrainement",
    "Traduisez en allemand.",
    [
        {"q": "J'aime lire.", "bonne": ["Ich lese gern.", "Ich lese gern"],
         "explication": "gern après le verbe : lesen → lese, + gern."},
        {"q": "Je préfère danser.", "bonne": ["Ich tanze lieber.", "Ich tanze lieber"],
         "explication": "lieber = de préférence, après le verbe."},
        {"q": "Qu'est-ce que tu aimes faire ?", "bonne": ["Was machst du gern?", "Was machst du gern"],
         "explication": "Was + machst + du + gern."},
        {"q": "Sais-tu nager ?", "bonne": ["Kannst du schwimmen?", "Kannst du schwimmen"],
         "explication": "Modal en tête de question, infinitif à la fin : Kannst du schwimmen?"},
    ])

_ex("c02-l01-ex05", "c02-l01", "ordre", "entrainement",
    "Remettez les mots dans l'ordre.",
    [
        {"q": "gern / ich / spiele / Fußball",
         "bonne": ["Ich spiele gern Fußball.", "Ich spiele gern Fußball"],
         "explication": "Sujet + verbe + gern + complément."},
        {"q": "kann / ich / kochen / gut",
         "bonne": ["Ich kann gut kochen.", "Ich kann gut kochen"],
         "explication": "Modal en 2e position, complément adverbial devant, infinitif à la fin."},
        {"q": "du / was / machst / gern",
         "bonne": ["Was machst du gern?", "Was machst du gern"],
         "explication": "Question en W- : mot interrogatif + verbe + sujet + complément."},
    ])

# --- Leçon 2 : famille et possessifs --------------------------------------
_ex("c02-l02-ex01", "c02-l02", "qcm", "decouverte",
    "Choisissez l'article ou le possessif correct.",
    [
        {"q": "« ___ Mutter » (la mère)",
         "choix": ["der", "die", "das", "den"], "bonne": 1,
         "explication": "Mutter est féminin : die Mutter."},
        {"q": "« Das ist ___ Bruder. » (mon frère)",
         "choix": ["mein", "meine", "meinen", "meiner"], "bonne": 0,
         "explication": "Bruder est masculin au nominatif : mein Bruder."},
        {"q": "« Das ist ___ Schwester. » (ma sœur)",
         "choix": ["mein", "meine", "meinen", "meiner"], "bonne": 1,
         "explication": "Schwester est féminin : le possessif prend -e, donc meine."},
        {"q": "« Ich habe ___ Bruder. » (je n'ai pas de frère)",
         "choix": ["nicht einen", "kein", "keinen", "keine"], "bonne": 2,
         "explication": "kein + masculin à l'accusatif (complément de haben) = keinen."},
        {"q": "« Sie ist ___ . » (elle est médecin)",
         "choix": ["eine Ärztin", "Ärztin", "die Ärztin", "ein Arzt"], "bonne": 1,
         "explication": "Le métier s'annonce sans article : Sie ist Ärztin."},
    ])

_ex("c02-l02-ex02", "c02-l02", "complete", "entrainement",
    "Complétez avec le possessif qui convient (ich, du, er, sie, wir).",
    [
        {"q": "Ich heiße Tovo. ___ Vater ist Lehrer. (ich)", "bonne": ["Mein", "mein"],
         "explication": "Vater est masculin : mein Vater."},
        {"q": "Wie heißt ___ Mutter? (du)", "bonne": ["deine"],
         "explication": "Mutter est féminin : deine Mutter."},
        {"q": "Er liebt ___ Frau. (er)", "bonne": ["seine"],
         "explication": "Féminin à l'accusatif : seine Frau."},
        {"q": "Sie besucht ___ Eltern. (sie, elle)", "bonne": ["ihre"],
         "explication": "Pluriel : ihre Eltern."},
        {"q": "___ Familie ist groß. (wir)", "bonne": ["Unsere", "unsere"],
         "explication": "Familie est féminin : unsere Familie."},
    ])

_ex("c02-l02-ex03", "c02-l02", "correction", "consolidation",
    "Corrigez chaque phrase : trouvez la faute et donnez la bonne forme.",
    [
        {"q": "Das ist mein Mutter.", "bonne": ["Das ist meine Mutter.", "Das ist meine Mutter"],
         "explication": "Mutter est féminin : meine."},
        {"q": "Ich habe nicht Geschwister.", "bonne": ["Ich habe keine Geschwister.", "Ich habe keine Geschwister"],
         "explication": "Devant un nom, la négation est kein/keine → keine Geschwister."},
        {"q": "Ich bin ein Lehrer.", "bonne": ["Ich bin Lehrer.", "Ich bin Lehrer"],
         "explication": "Le métier s'annonce sans article."},
        {"q": "Sein Schwester ist Studentin.", "bonne": ["Seine Schwester ist Studentin.", "Seine Schwester ist Studentin"],
         "explication": "Schwester est féminin : seine."},
        {"q": "Das ist mein Vater, er ist Arzt.", "bonne": ["Das ist mein Vater. Er ist Arzt.", "Das ist mein Vater. Er ist Arzt"],
         "explication": "Deux phrases indépendantes : un point, pas une virgule."},
    ])

_ex("c02-l02-ex04", "c02-l02", "appariement", "entrainement",
    "Associez chaque mot à sa traduction.",
    [
        {"q": "der Bruder", "bonne": ["le frère"], "explication": "der Bruder = le frère (masculin)."},
        {"q": "die Tochter", "bonne": ["la fille"], "explication": "die Tochter = la fille (d'une famille)."},
        {"q": "das Kind", "bonne": ["l'enfant"], "explication": "das Kind = l'enfant (neutre)."},
        {"q": "die Eltern", "bonne": ["les parents"], "explication": "die Eltern = les parents (pluriel)."},
        {"q": "der Beruf", "bonne": ["le métier"], "explication": "der Beruf = le métier."},
    ])

# --- Leçon 3 : nombres et prix ---------------------------------------------
_ex("c02-l03-ex01", "c02-l03", "correction", "decouverte",
    "Écrivez le nombre en chiffres.",
    [
        {"q": "zwanzig", "bonne": ["20"], "explication": "zwanzig = 20."},
        {"q": "dreißig", "bonne": ["30"], "explication": "dreißig = 30, avec ß."},
        {"q": "vierzig", "bonne": ["40"], "explication": "vierzig = 40."},
        {"q": "sechzig", "bonne": ["60"], "explication": "sechzig = 60 — le radical perd son -s."},
        {"q": "siebzig", "bonne": ["70"], "explication": "siebzig = 70 — sieben perd son -en."},
        {"q": "hundert", "bonne": ["100"], "explication": "hundert = 100."},
        {"q": "zweiundvierzig", "bonne": ["42"], "explication": "zwei + und + vierzig : 2 puis 40 = 42."},
        {"q": "vierundzwanzig", "bonne": ["24"], "explication": "vier + und + zwanzig : 4 puis 20 = 24."},
    ])

_ex("c02-l03-ex02", "c02-l03", "complete", "entrainement",
    "Écrivez le nombre en toutes lettres.",
    [
        {"q": "21 → ___", "bonne": ["einundzwanzig"], "explication": "ein + und + zwanzig."},
        {"q": "35 → ___", "bonne": ["fünfunddreißig", "fuenfunddreissig"],
         "explication": "fünf + und + dreißig."},
        {"q": "58 → ___", "bonne": ["achtundfünfzig", "achtundfuenfzig"],
         "explication": "acht + und + fünfzig."},
        {"q": "99 → ___", "bonne": ["neunundneunzig"], "explication": "neun + und + neunzig."},
    ])

_ex("c02-l03-ex03", "c02-l03", "qcm", "entrainement",
    "Choisissez la bonne compréhension du prix.",
    [
        {"q": "« Das kostet drei Euro fünfzig. » Combien ?",
         "choix": ["3,05 €", "3,50 €", "3 500 €", "35 €"], "bonne": 1,
         "explication": "drei Euro fünfzig = 3 euros et 50 centimes = 3,50 €."},
        {"q": "« Das macht zusammen zwölf Euro. » Combien ?",
         "choix": ["2 €", "12 €", "20 €", "120 €"], "bonne": 1,
         "explication": "zwölf = 12."},
        {"q": "Quelle expression correspond à « une bouteille d'eau » ?",
         "choix": ["ein Kilo Wasser", "eine Flasche Wasser", "ein Glas Wasser", "ein Stück Wasser"],
         "bonne": 1,
         "explication": "Flasche = bouteille, et elle est féminine : eine Flasche Wasser."},
        {"q": "Le commerçant dit « Bar oder mit Karte? ». Il demande :",
         "choix": ["combien de bouteilles", "en espèces ou par carte",
                   "si vous voulez un sac", "si vous avez la monnaie"],
         "bonne": 1,
         "explication": "bar = en espèces, mit Karte = par carte bancaire."},
    ])

_ex("c02-l03-ex04", "c02-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Combien ça coûte ?",
         "bonne": ["Was kostet das?", "Was kostet das", "Wie viel kostet das?", "Wie viel kostet das"],
         "explication": "Was kostet das? (ou Wie viel kostet das?)."},
        {"q": "Un kilo de tomates, s'il vous plaît.",
         "bonne": ["Ein Kilo Tomaten, bitte.", "Ein Kilo Tomaten, bitte"],
         "explication": "Kilo est neutre : ein Kilo Tomaten."},
        {"q": "J'ai besoin de deux euros.",
         "bonne": ["Ich brauche zwei Euro.", "Ich brauche zwei Euro"],
         "explication": "brauchen à la 1re personne : brauche."},
        {"q": "C'est trop cher.",
         "bonne": ["Das ist zu teuer.", "Das ist zu teuer"],
         "explication": "zu + adjectif = trop : zu teuer."},
    ])

# --- Leçon 2 bis : le formulaire ------------------------------------------
_ex("c02-l02-ex05", "c02-l02", "qcm", "decouverte",
    "Choisissez le champ du formulaire qui correspond.",
    [
        {"q": "On demande votre nom de famille. Quel champ ?",
         "choix": ["Vorname", "Familienname", "Geburtsort", "Anschrift"], "bonne": 1,
         "explication": "Familienname (ou Nachname) = nom de famille."},
        {"q": "On demande votre date de naissance :",
         "choix": ["Geburtsdatum", "Geburtsort", "Familienstand", "Unterschrift"],
         "bonne": 0, "explication": "Geburtsdatum = date de naissance."},
        {"q": "On demande votre nationalité :",
         "choix": ["Anschrift", "Staatsangehörigkeit", "Vorname", "Unterschrift"],
         "bonne": 1, "explication": "Staatsangehörigkeit = nationalité."},
        {"q": "Comment écrit-on le 12 mai 2004 sur un formulaire allemand ?",
         "choix": ["05/12/2004", "2004-05-12", "12.05.2004", "12/05/2004"], "bonne": 2,
         "explication": "Jour.mois.année, séparés par des points : 12.05.2004."},
        {"q": "Comment remplit-on une case à cocher allemande ?",
         "choix": ["d'un point", "d'une croix ✗", "d'une coche ✓", "en écrivant « ja »"],
         "bonne": 1, "explication": "On met une croix (ankreuzen), jamais un point ni une coche."},
    ])

_ex("c02-l02-ex06", "c02-l02", "complete", "entrainement",
    "Complétez avec le verbe du formulaire.",
    [
        {"q": "Bitte ___ Sie das Formular aus. (remplir)", "bonne": ["füllen"],
         "explication": "ausfüllen : le verbe se sépare, füllen … aus."},
        {"q": "Bitte ___ Sie hier. (signer)", "bonne": ["unterschreiben"],
         "explication": "unterschreiben = signer (insépareble)."},
        {"q": "Meine ___ ist Antananarivo. (lieu de naissance)", "bonne": ["Geburtsort"],
         "explication": "der Geburtsort = le lieu de naissance."},
        {"q": "Familienstand: ___ . (célibataire)", "bonne": ["ledig"],
         "explication": "ledig = célibataire, verheiratet = marié(e)."},
        {"q": "Hier fehlt Ihre ___ . (signature)", "bonne": ["Unterschrift"],
         "explication": "die Unterschrift = la signature."},
    ])

# --- Leçon 1 bis : les jours de la semaine ---------------------------------
_ex("c02-l01-ex06", "c02-l01", "qcm", "decouverte",
    "Choisissez le jour de la semaine.",
    [
        {"q": "Le troisième jour de la semaine (lundi = 1) :",
         "choix": ["der Dienstag", "der Mittwoch", "der Donnerstag", "der Freitag"],
         "bonne": 1, "explication": "Mittwoch = milieu de la semaine, mercredi."},
        {"q": "Le jour qui précède le week-end :",
         "choix": ["der Donnerstag", "der Freitag", "der Samstag", "der Sonntag"],
         "bonne": 1, "explication": "Freitag, puis Samstag et Sonntag forment le week-end."},
        {"q": "« Am ___ arbeite ich nicht. » (dimanche)",
         "choix": ["Sonntag", "Montag", "Dienstag", "Mittwoch"], "bonne": 0,
         "explication": "Sonntag = dimanche. En Allemagne, presque tout est fermé."},
        {"q": "Quel jour a deux « d » ?",
         "choix": ["Montag", "Mittwoch", "Donnerstag", "Freitag"], "bonne": 1,
         "explication": "Mittwoch : Mitt + woch."},
        {"q": "Quel est le genre de « Montag » ?",
         "choix": ["der", "die", "das", "aucun"], "bonne": 0,
         "explication": "Tous les jours sont masculins : der Montag, der Dienstag…"},
    ])

_ex("c02-l01-ex07", "c02-l01", "complete", "entrainement",
    "Complétez avec la préposition correcte (am / jeden / nächsten).",
    [
        {"q": "___ Montag habe ich Deutsch. (lundi prochain)", "bonne": ["Am"],
         "explication": "am + jour pour une date précise."},
        {"q": "Ich spiele ___ Montag Fußball. (tous les lundis)", "bonne": ["jeden"],
         "explication": "jeden Montag = tous les lundis (accusatif)."},
        {"q": "___ Freitag fahren wir nach Hamburg. (vendredi prochain)", "bonne": ["Nächsten", "nächsten"],
         "explication": "nächsten Freitag = vendredi prochain, sans am."},
        {"q": "___ Wochenende bin ich zu Hause. (le week-end)", "bonne": ["Am"],
         "explication": "am Wochenende = le week-end."},
        {"q": "Das Museum ist ___ geschlossen. (le lundi, habitude)", "bonne": ["montags"],
         "explication": "montags = le lundi (habitude), sans préposition."},
    ])

# --- Leçon 1 ter : se donner rendez-vous ----------------------------------
_ex("c02-l01-ex08", "c02-l01", "complete", "entrainement",
    "Complétez la conversation.",
    [
        {"q": "___ du am Samstag Zeit? (avoir)", "bonne": ["Hast"],
         "explication": "Hast du Zeit? = tu as du temps ?"},
        {"q": "Um sieben? ___ ! (entendu)", "bonne": ["Abgemacht"],
         "explication": "Abgemacht! = entendu, d'accord."},
        {"q": "___ es dir um acht? (convenir)", "bonne": ["Passt"],
         "explication": "passt es dir? = ça te convient ?"},
        {"q": "Ich verabrede ___ mit Mia. (pronom)", "bonne": ["mich"],
         "explication": "sich verabreden : ich verabrede mich."},
        {"q": "Wir treffen ___ um sieben. (pronom)", "bonne": ["uns"],
         "explication": "sich treffen : wir treffen uns."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c02-exam", "c02-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 2 — toutes les leçons.",
    [
        {"q": "« Ich ___ gern Musik. »",
         "choix": ["hört", "höre", "hörst", "hören"], "bonne": 1,
         "explication": "hören à la 1re personne : höre."},
        {"q": "« Du ___ gern Bücher. » (lesen)",
         "choix": ["lest", "liest", "lese", "lesen"], "bonne": 1,
         "explication": "lesen : e → ie → du liest."},
        {"q": "« Ich kann gut ___ . »",
         "choix": ["koche", "kochen", "kochst", "gekocht"], "bonne": 1,
         "explication": "Après un modal, l'infinitif à la fin : kann … kochen."},
        {"q": "Une question négative « Du spielst nicht Fußball? » peut recevoir la réponse :",
         "choix": ["Ja", "Nein", "Doch", "Nicht"], "bonne": 2,
         "explication": "Doch contredit une question négative : « si ! »."},
        {"q": "« Das ist ___ Mutter. » (ma mère)",
         "choix": ["mein", "meine", "meinen", "meiner"], "bonne": 1,
         "explication": "Mutter est féminin : meine."},
        {"q": "« Ich habe ___ Geschwister. » (je n'ai pas de frères et sœurs)",
         "choix": ["nicht", "kein", "keine", "keinen"], "bonne": 2,
         "explication": "Geschwister est pluriel : keine."},
        {"q": "Quel possessif correspond à « sie » (elle) devant un nom masculin ?",
         "choix": ["sein", "ihr", "ihre", "unser"], "bonne": 1,
         "explication": "Devant un masculin, le possessif de sie est ihr (sans -e)."},
        {"q": "Comment dit-on « 42 » ?",
         "choix": ["vierundzwanzig", "zweiundvierzig", "zweiundzwanzig", "vierzig zwei"],
         "bonne": 1,
         "explication": "zwei + und + vierzig = 42. Attention à ne pas confondre avec 24."},
        {"q": "Comment dit-on « 70 » ?",
         "choix": ["siebenzig", "siebzig", "siebenzehn", "sechzig"], "bonne": 1,
         "explication": "siebzig — sieben perd son -en."},
        {"q": "« Das macht zusammen acht Euro fünfzig » =",
         "choix": ["8,05 €", "8,50 €", "85 €", "8 €"], "bonne": 1,
         "explication": "acht Euro fünfzig = 8,50 €."},
        {"q": "Traduisez : « Sais-tu nager ? »",
         "bonne": ["Kannst du schwimmen?", "Kannst du schwimmen"],
         "explication": "Modal en tête, infinitif à la fin."},
        {"q": "Traduisez : « Je n'ai pas de frère. »",
         "bonne": ["Ich habe keinen Bruder.", "Ich habe keinen Bruder"],
         "explication": "kein + masculin accusatif = keinen Bruder."},
    ])

MODULE = [{
    "cle": "c02",
    "numero": 2,
    "genre": "chapitre",
    "titre_de": "Freunde, Kollegen und ich",
    "titre_fr": "Amis, collègues et moi",
    "resume_fr": ("Parler de ses loisirs avec gern, lieber, am liebsten. Dire son métier "
                  "et présenter sa famille. Maîtriser der/die/das, les possessifs et la "
                  "négation kein. Compter jusqu'à cent et acheter."),
    "objectifs": [
        "Parler de ses goûts et de ses loisirs.",
        "Conjuguer les verbes réguliers et les principaux irréguliers.",
        "Utiliser les verbes de modalité können et mögen.",
        "Présenter sa famille et son métier.",
        "Compter de 20 à 100, dire un prix et acheter.",
    ],
    "grammaire": "Verbes réguliers au présent\nVerbes irréguliers : lesen, treffen, essen\nkönnen et mögen\nArticles der/die/das et ein/eine\nPossessifs mein, dein, sein, ihr\nNégation kein/keine",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
