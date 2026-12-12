"""Chapitre 1 — Guten Tag!

Salutations, présentations, pays et langues, alphabet, nombres de 0 à 20,
téléphone et adresse e-mail. Grammaire : pronoms personnels, sein, heißen,
kommen, wohnen, sprechen, questions en W-, phrase déclarative.

**Contenu original.** La progression suit celle du chapitre 1 du manuel de
référence ; les dialogues, les phrases d'exemple et les exercices sont écrits
pour TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c01-l01",
        "ordre": 1,
        "minutes": 30,
        "titre_de": "Guten Tag! — Saluer et se présenter",
        "titre_fr": "Bonjour ! — Saluer et se présenter",
        "objectifs": [
            "Saluer et prendre congé selon le moment de la journée et le degré de politesse.",
            "Se présenter : donner son nom, demander celui de l'autre.",
            "Utiliser les verbes sein et heißen au présent.",
            "Distinguer le tutoiement (du) du vouvoiement (Sie).",
        ],
        "intro": (
            "En Allemagne, la première phrase échangée compte : elle dit si l'on se "
            "tutoie ou se vouvoie, et si l'on se place sur un terrain amical ou "
            "professionnel. Un stagiaire qui arrive dans une famille d'accueil, un "
            "élève qui rencontre son professeur, un jeune qui écrit à une famille : "
            "trois situations, trois façons de saluer. Cette leçon donne les mots "
            "exacts, et surtout la règle qui décide lequel choisir."
        ),
        "explication": [
            {
                "titre": "1. Saluer selon l'heure et le registre",
                "texte": (
                    "**Guten Morgen** s'emploie jusqu'à environ 10 h. **Guten Tag** "
                    "couvre le reste de la journée et reste la formule neutre, celle "
                    "qu'on entend partout : commerces, administrations, cours. "
                    "**Guten Abend** à partir de la fin d'après-midi. **Gute Nacht** "
                    "ne sert qu'au moment d'aller se coucher — jamais pour dire au "
                    "revoir à quelqu'un qui s'en va. Pour cela : **Auf Wiedersehen** "
                    "(formel) ou **Tschüss** (familier, très courant).\n\n"
                    "Le matin, en famille ou entre amis, on entendra aussi **Morgen!** "
                    "et, dans le sud, **Grüß Gott**. En Suisse et en Autriche : "
                    "**Grüezi** et **Servus**. Ce sont des variantes régionales : les "
                    "comprendre suffit, on n'est pas obligé de les employer."
                ),
            },
            {
                "titre": "2. du ou Sie : la décision qui commande tout le reste",
                "texte": (
                    "**du** pour la famille, les amis, les enfants, les jeunes entre "
                    "eux, et très souvent entre collègues de même âge. **Sie** "
                    "(toujours avec une majuscule) pour un adulte inconnu, un "
                    "professeur, un supérieur, un commerçant, une administration.\n\n"
                    "La règle pratique : dans le doute, vouvoie. On ne froisse jamais "
                    "quelqu'un en vouvoyant ; l'inverse est vrai. Et l'on attend "
                    "généralement que l'aîné ou le supérieur propose : "
                    "**Wir können uns duzen** — « on peut se tutoyer »."
                ),
            },
            {
                "titre": "3. Le verbe sein — être, le verbe le plus irrégulier",
                "texte": (
                    "**sein** est irrégulier mais indispensable : c'est lui qui "
                    "permet de dire qui l'on est. Apprends-le par cœur, il revient "
                    "à chaque phrase de présentation.\n\n"
                    "| Personne | Forme | Exemple |\n"
                    "|---|---|---|\n"
                    "| ich | **bin** | Ich bin Ravaka. |\n"
                    "| du | **bist** | Du bist Student. |\n"
                    "| er / sie / es | **ist** | Er ist Lehrer. |\n"
                    "| wir | **sind** | Wir sind aus Madagaskar. |\n"
                    "| ihr | **seid** | Ihr seid Freunde. |\n"
                    "| sie / Sie | **sind** | Sie sind Frau Keller. |\n\n"
                    "Remarque : **sie** (elle / ils / elles) et **Sie** (vouvoiement) "
                    "ont la même forme verbale. Seule la majuscule les distingue à "
                    "l'écrit — et le contexte à l'oral."
                ),
            },
            {
                "titre": "4. heißen — s'appeler",
                "texte": (
                    "Le verbe **heißen** sert à donner son nom. Il est irrégulier au "
                    "passage de **du** et **er/sie/es** : le -ß devient -ss.\n\n"
                    "| Personne | Forme |\n|---|---|\n"
                    "| ich | heiße |\n"
                    "| du | heißt |\n"
                    "| er/sie/es | heißt |\n"
                    "| wir | heißen |\n"
                    "| ihr | heißt |\n"
                    "| sie/Sie | heißen |\n\n"
                    "Deux formules pour demander le nom : **Wie heißt du?** (tutoiement, "
                    "le plus courant entre jeunes) et **Wie heißen Sie?** (vouvoiement). "
                    "Pour demander le nom d'une tierce personne : **Wie heißt er?**"
                ),
            },
            {
                "titre": "5. La phrase déclarative : le verbe en position 2",
                "texte": (
                    "C'est la règle de base de toute la grammaire allemande, et elle "
                    "s'applique dès la première phrase.\n\n"
                    "**Règle** : dans une phrase déclarative, le verbe conjugué occupe "
                    "la **deuxième position**. Le sujet peut passer derrière lui si "
                    "autre chose commence la phrase.\n\n"
                    "- Ich **bin** aus Madagaskar. (verbe en 2e position)\n"
                    "- Ich **heiße** Ravaka.\n"
                    "- **Heute** bin ich in Berlin. (l'adverbe passe en tête, le verbe "
                    "reste en 2e position, le sujet passe après)\n"
                    "- **Aus Madagaskar** bin ich. (idem)\n\n"
                    "Cette inversion surprend les francophones : on n'ajoute pas de "
                    "mots, on déplace le sujet. Le verbe ne bouge jamais de sa "
                    "deuxième place."
                ),
            },
            {
                "titre": "6. Les questions en W-",
                "texte": (
                    "Sept mots interrogatifs commencent par **W-** : ils servent à "
                    "demander une information précise.\n\n"
                    "| Mot | Sens | Exemple |\n"
                    "|---|---|---|\n"
                    "| **Wer** | qui | Wer ist das? |\n"
                    "| **Wie** | comment | Wie heißt du? |\n"
                    "| **Wo** | où (sans mouvement) | Wo wohnst du? |\n"
                    "| **Woher** | d'où | Woher kommst du? |\n"
                    "| **Wohin** | vers où | Wohin gehst du? |\n"
                    "| **Was** | quoi | Was ist das? |\n"
                    "| **Welche** | quel(s)/quelle(s) | Welche Sprache sprichst du? |\n\n"
                    "Structure : **mot interrogatif + verbe + sujet + … ?**\n"
                    "La question en W- commence par le mot interrogatif, et le verbe "
                    "vient juste après. C'est la même position 2 qu'à la phrase "
                    "déclarative."
                ),
            },
            {
                "titre": "7. kommen, wohnen, sprechen — les trois verbes du profil",
                "texte": (
                    "Ces trois verbes reviennent dès la première rencontre.\n\n"
                    "**kommen** (venir, être originaire de) : ich komme, du kommst, "
                    "er kommt, wir kommen, ihr kommt, sie kommen.\n"
                    "**wohnen** (habiter) : ich wohne, du wohnst, er wohnt…\n"
                    "**sprechen** (parler) — **irrégulier** : ich spreche, du **sprichst**, "
                    "er **spricht**, wir sprechen, ihr sprecht, sie sprechen.\n\n"
                    "Attention à la voyelle : au passage de **du** et **er/sie/es**, le "
                    "**e** de sprechen devient **i**. On dit *Du sprichst Deutsch*, "
                    "jamais *Du sprechst*."
                ),
            },
            {
                "titre": "8. Nach dem Befinden fragen — et y répondre",
                "texte": (
                    "La question rituelle, après le bonjour : **Wie geht es dir?** "
                    "(tutoiement) ou **Wie geht es Ihnen?** (vouvoiement). On les "
                    "entend le plus souvent contractées, à l'oral comme à l'écrit "
                    "familier : **Wie geht's?** et **Wie geht's Ihnen?**\n\n"
                    "**Réponses positives**\n"
                    "- *Danke, gut.* — Merci, bien.\n"
                    "- *Sehr gut, danke.* — Très bien, merci.\n"
                    "- *Es geht.* — Ça va. (neutre, légèrement réservé)\n"
                    "- *Nicht schlecht!* — Pas mal !\n\n"
                    "**Réponses négatives**\n"
                    "- *Nicht so gut.* — Pas très bien.\n"
                    "- *Es geht so.* — Comme ci comme ça.\n"
                    "- *Schlecht, leider.* — Mal, malheureusement.\n\n"
                    "**La règle sociale** : à *Wie geht's?*, on répond **deux mots**, "
                    "puis on **renvoie la question** : *Und dir?* / *Und Ihnen?* Un "
                    "Allemand qui répond longuement à cette question surprend. Ce "
                    "n'est pas une question médicale, c'est un signe de politesse — "
                    "la même fonction que « ça va ? » en français.\n\n"
                    "**Nuance importante** : *Wie geht es dir?* n'est pas *Wie alt "
                    "bist du?* (l'âge) ni *Woher kommst du?* (l'origine). Les trois "
                    "questions se suivent souvent dans une première rencontre : "
                    "nom → origine → langue → âge → santé.\n\n"
                    "**Autres formules de politesse de la première rencontre** :\n"
                    "- *Freut mich!* / *Sehr erfreut!* — Enchanté(e) !\n"
                    "- *Angenehm!* — Enchanté(e) ! (en présentant une personne)\n"
                    "- *Herzlich willkommen!* — Bienvenue !\n"
                    "- *Bis bald!* / *Bis später!* / *Bis morgen!* — À bientôt / à "
                    "tout à l'heure / à demain."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — les sons de la leçon",
            "points": [
                {
                    "son": "ei",
                    "explication": "Se prononce « aï », comme dans « ail ».",
                    "exemples": ["heißen → HAÏ-sseune", "ein → aïn", "mein → maïn"],
                },
                {
                    "son": "ie",
                    "explication": "Se prononce « ii », un i long. C'est l'inverse de ei.",
                    "exemples": ["wie → vii", "sie → zii", "Tschüss → tchüss"],
                },
                {
                    "son": "w",
                    "explication": "Se prononce comme un « v » français, jamais comme le w anglais.",
                    "exemples": ["wo → vo", "wir → vir", "Wie → vii"],
                },
                {
                    "son": "z",
                    "explication": "Se prononce « ts », comme dans « tsar ».",
                    "exemples": ["Zeit → tsaït", "zwei → tswaï", "Zürich → TSU-riche"],
                },
                {
                    "son": "r final (-er)",
                    "explication": "En fin de mot, -er devient un a léger, presque un « a » ouvert.",
                    "exemples": ["Lehrer → LÈ-rha", "woher → vo-HÈ-rha", "Vater → FA-ta"],
                },
                {
                    "son": "ch",
                    "explication": "Deux sons : après a, o, u c'est un raclement de gorge "
                                   "(comme la jota espagnole) ; ailleurs, un chuchotement proche du « ch » de « chien ».",
                    "exemples": ["Buch → BOU-kh (raclé)", "ich → IH-ch (doux)", "Nacht → nakht"],
                },
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire essentiel — salutations et présentations",
            "entrees": [
                {"de": "der Tag, -e", "fr": "le jour", "exemple": "Guten Tag!",
                 "exemple_fr": "Bonjour ! (formule de la journée)"},
                {"de": "der Morgen, -", "fr": "le matin", "exemple": "Guten Morgen!",
                 "exemple_fr": "Bonjour ! (le matin)"},
                {"de": "der Abend, -e", "fr": "le soir", "exemple": "Guten Abend!",
                 "exemple_fr": "Bonsoir !"},
                {"de": "die Nacht, -̈e", "fr": "la nuit", "exemple": "Gute Nacht!",
                 "exemple_fr": "Bonne nuit ! (avant de dormir)"},
                {"de": "auf Wiedersehen", "fr": "au revoir (formel)", "exemple": "Auf Wiedersehen, Frau Keller!",
                 "exemple_fr": "Au revoir, Madame Keller !"},
                {"de": "tschüss", "fr": "salut / à plus (familier)", "exemple": "Tschüss, bis morgen!",
                 "exemple_fr": "Salut, à demain !"},
                {"de": "der Name, -n", "fr": "le nom", "exemple": "Mein Name ist Ravaka.",
                 "exemple_fr": "Je m'appelle Ravaka. (litt. mon nom est)"},
                {"de": "der Vorname, -n", "fr": "le prénom", "exemple": "Mein Vorname ist Ravaka.",
                 "exemple_fr": "Mon prénom est Ravaka."},
                {"de": "der Nachname, -n", "fr": "le nom de famille", "exemple": "Mein Nachname ist Rakoto.",
                 "exemple_fr": "Mon nom de famille est Rakoto."},
                {"de": "heißen (heißt)", "fr": "s'appeler", "exemple": "Ich heiße Ravaka.",
                 "exemple_fr": "Je m'appelle Ravaka."},
                {"de": "sein (ist)", "fr": "être", "exemple": "Ich bin Studentin.",
                 "exemple_fr": "Je suis étudiante."},
                {"de": "kommen (kommt)", "fr": "venir, être originaire de", "exemple": "Ich komme aus Madagaskar.",
                 "exemple_fr": "Je viens de Madagascar."},
                {"de": "wohnen (wohnt)", "fr": "habiter", "exemple": "Ich wohne in Antananarivo.",
                 "exemple_fr": "J'habite à Antananarivo."},
                {"de": "sprechen (spricht)", "fr": "parler", "exemple": "Ich spreche Französisch.",
                 "exemple_fr": "Je parle français."},
                {"de": "das Land, -̈er", "fr": "le pays", "exemple": "Deutschland ist ein Land.",
                 "exemple_fr": "L'Allemagne est un pays."},
                {"de": "die Sprache, -n", "fr": "la langue", "exemple": "Deutsch ist eine Sprache.",
                 "exemple_fr": "L'allemand est une langue."},
                {"de": "der Freund, -e / die Freundin, -nen", "fr": "l'ami / l'amie",
                 "exemple": "Das ist mein Freund.", "exemple_fr": "C'est mon ami."},
                {"de": "der Lehrer, - / die Lehrerin, -nen", "fr": "le professeur / la professeure",
                 "exemple": "Er ist Lehrer.", "exemple_fr": "Il est professeur."},
                {"de": "der Student, -en / die Studentin, -nen", "fr": "l'étudiant / l'étudiante",
                 "exemple": "Sie ist Studentin.", "exemple_fr": "Elle est étudiante."},
                {"de": "die Frau, -en / der Herr, -en", "fr": "madame / monsieur",
                 "exemple": "Guten Tag, Frau Weber!", "exemple_fr": "Bonjour, Madame Weber !"},
                {"de": "Wie geht's?", "fr": "Comment ça va ? (familier)",
                 "exemple": "Hallo Ravaka! Wie geht's?", "exemple_fr": "Salut Ravaka ! Comment ça va ?"},
                {"de": "Wie geht es Ihnen?", "fr": "Comment allez-vous ? (vouvoiement)",
                 "exemple": "Guten Tag, Frau Hoffmann. Wie geht es Ihnen?",
                 "exemple_fr": "Bonjour, Madame Hoffmann. Comment allez-vous ?"},
                {"de": "Danke, gut.", "fr": "Merci, bien.",
                 "exemple": "Danke, gut. Und dir?", "exemple_fr": "Merci, bien. Et toi ?"},
                {"de": "Es geht.", "fr": "Ça va. (neutre, réservé)",
                 "exemple": "Nicht so gut, aber es geht.", "exemple_fr": "Pas très bien, mais ça va."},
                {"de": "Es geht so.", "fr": "Comme ci comme ça.",
                 "exemple": "Es geht so. Die Arbeit ist viel.", "exemple_fr": "Comme ci comme ça. Le travail est intense."},
                {"de": "Und dir? / Und Ihnen?", "fr": "Et toi ? / Et vous ?",
                 "exemple": "Mir geht es gut. Und dir?", "exemple_fr": "Je vais bien. Et toi ?"},
                {"de": "Freut mich!", "fr": "Enchanté(e) !",
                 "exemple": "Ich bin Lena. Freut mich!", "exemple_fr": "Je suis Lena. Enchantée !"},
                {"de": "Bis bald!", "fr": "À bientôt !",
                 "exemple": "Tschüss, bis bald!", "exemple_fr": "Salut, à bientôt !"},
            ],
        },
        "erreurs": [
            {"faux": "Ich heiße bin Ravaka.", "juste": "Ich heiße Ravaka. / Ich bin Ravaka.",
             "pourquoi": "On choisit un seul verbe : heißen donne le nom, sein dit ce que l'on est. Les mélanger ne produit rien d'allemand."},
            {"faux": "Ich bin kommen aus Madagaskar.", "juste": "Ich komme aus Madagaskar.",
             "pourquoi": "Un seul verbe conjugué par phrase simple. « Ich bin kommen » copie le « je suis venu » français, qui en allemand serait « Ich bin gekommen » (passé)."},
            {"faux": "Wie heißen du?", "juste": "Wie heißt du?",
             "pourquoi": "À la 2e personne du singulier, heißen perd son -en : heißt. « heißen du » mélange la forme du pluriel et le sujet singulier."},
            {"faux": "Du sprechst Deutsch.", "juste": "Du sprichst Deutsch.",
             "pourquoi": "sprechen change de voyelle à la 2e et 3e personne du singulier : e → i. sprechst n'existe pas."},
            {"faux": "Ich komme von Madagaskar.", "juste": "Ich komme aus Madagaskar.",
             "pourquoi": "On dit aus + pays (« aus Madagaskar », « aus Deutschland »). von sert pour une personne (« von meinem Bruder ») ou un lieu précis avec article."},
            {"faux": "Heute ich bin in Berlin.", "juste": "Heute bin ich in Berlin.",
             "pourquoi": "Le verbe reste en 2e position. Quand l'adverbe passe en tête, le sujet passe derrière le verbe : c'est l'inversion."},
            {"faux": "Woher du kommst?", "juste": "Woher kommst du?",
             "pourquoi": "Dans une question en W-, le verbe vient juste après le mot interrogatif, et le sujet après le verbe."},
        ],
        "dialogue": {
            "titre": "Erster Tag im Sprachkurs",
            "presentation": ("Premier jour de cours de langue, à Berlin. Ravaka arrive de "
                             "Madagascar. Lena, une participante, l'accueille. Tutoiement : "
                             "ils ont le même âge et suivent le même cours."),
            "lignes": [
                {"qui": "Lena", "de": "Hallo! Ich bin Lena. Und du?",
                 "fr": "Salut ! Moi, c'est Lena. Et toi ?"},
                {"qui": "Ravaka", "de": "Hallo Lena. Ich heiße Ravaka. Freut mich!",
                 "fr": "Salut Lena. Je m'appelle Ravaka. Enchantée !"},
                {"qui": "Lena", "de": "Freut mich auch. Woher kommst du?",
                 "fr": "Enchantée aussi. Tu viens d'où ?"},
                {"qui": "Ravaka", "de": "Ich komme aus Madagaskar, aus Antananarivo. Und du?",
                 "fr": "Je viens de Madagascar, d'Antananarivo. Et toi ?"},
                {"qui": "Lena", "de": "Ich bin aus Hamburg. Wohnst du auch in Berlin?",
                 "fr": "Je suis de Hambourg. Tu habites aussi à Berlin ?"},
                {"qui": "Ravaka", "de": "Ja, ich wohne in Neukölln. Und du?",
                 "fr": "Oui, j'habite à Neukölln. Et toi ?"},
                {"qui": "Lena", "de": "Ich wohne in Kreuzberg, das ist nicht weit.",
                 "fr": "J'habite à Kreuzberg, ce n'est pas loin."},
                {"qui": "Ravaka", "de": "Schön! Welche Sprachen sprichst du?",
                 "fr": "Bien ! Quelles langues parles-tu ?"},
                {"qui": "Lena", "de": "Deutsch, Englisch und ein bisschen Spanisch. Und du?",
                 "fr": "L'allemand, l'anglais et un peu d'espagnol. Et toi ?"},
                {"qui": "Ravaka", "de": "Französisch und Malagasy. Deutsch lerne ich jetzt.",
                 "fr": "Le français et le malgache. L'allemand, je l'apprends maintenant."},
            ],
            "explications": [
                {"expression": "Freut mich!", "sens": "Enchanté(e) !",
                 "note": "Formule fixe pour une première rencontre. On peut aussi dire "
                         "« Sehr angenehm » dans un registre plus formel."},
                {"expression": "Hallo", "sens": "Salut",
                 "note": "Universel et neutre entre jeunes ; à l'écrit aussi. "
                         "Ne s'emploie pas avec un supérieur ou dans un courrier officiel."},
                {"expression": "nicht weit", "sens": "pas loin",
                 "note": "Locution très utile quand on parle de son quartier."},
                {"expression": "ein bisschen", "sens": "un peu",
                 "note": "Toujours en deux mots. S'emploie pour un niveau de langue ou une quantité."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Erster Tag im Sprachkurs',
                "presentation": (
                    "Premier jour de cours de langue, à Berlin. Ravaka arrive de Madagascar. Lena, une participante, l'accueille. Tutoiement : ils ont le même âge et suivent le même cours."
                ),
                "lignes": [
                    {"qui": 'Lena', "de": 'Hallo! Ich bin Lena. Und du?', "fr": "Salut ! Moi, c'est Lena. Et toi ?"},
                    {"qui": 'Ravaka', "de": 'Hallo Lena. Ich heiße Ravaka. Freut mich!', "fr": "Salut Lena. Je m'appelle Ravaka. Enchantée !"},
                    {"qui": 'Lena', "de": 'Freut mich auch. Woher kommst du?', "fr": "Enchantée aussi. Tu viens d'où ?"},
                    {"qui": 'Ravaka', "de": 'Ich komme aus Madagaskar, aus Antananarivo. Und du?', "fr": "Je viens de Madagascar, d'Antananarivo. Et toi ?"},
                    {"qui": 'Lena', "de": 'Ich bin aus Hamburg. Wohnst du auch in Berlin?', "fr": 'Je suis de Hambourg. Tu habites aussi à Berlin ?'},
                    {"qui": 'Ravaka', "de": 'Ja, ich wohne in Neukölln. Und du?', "fr": "Oui, j'habite à Neukölln. Et toi ?"},
                    {"qui": 'Lena', "de": 'Ich wohne in Kreuzberg, das ist nicht weit.', "fr": "J'habite à Kreuzberg, ce n'est pas loin."},
                    {"qui": 'Ravaka', "de": 'Schön! Welche Sprachen sprichst du?', "fr": 'Bien ! Quelles langues parles-tu ?'},
                    {"qui": 'Lena', "de": 'Deutsch, Englisch und ein bisschen Spanisch. Und du?', "fr": "L'allemand, l'anglais et un peu d'espagnol. Et toi ?"},
                    {"qui": 'Ravaka', "de": 'Französisch und Malagasy. Deutsch lerne ich jetzt.', "fr": "Le français et le malgache. L'allemand, je l'apprends maintenant."},
                ],
                "explications": [
                    {"expression": 'Freut mich!', "sens": 'Enchanté(e) !', "note": 'Formule fixe pour une première rencontre. On peut aussi dire « Sehr angenehm » dans un registre plus formel.'},
                    {"expression": 'Hallo', "sens": 'Salut', "note": "Universel et neutre entre jeunes ; à l'écrit aussi. Ne s'emploie pas avec un supérieur ou dans un courrier officiel."},
                    {"expression": 'nicht weit', "sens": 'pas loin', "note": 'Locution très utile quand on parle de son quartier.'},
                    {"expression": 'ein bisschen', "sens": 'un peu', "note": "Toujours en deux mots. S'emploie pour un niveau de langue ou une quantité."},
                ],
            },
            {
                "titre": 'Anmeldung bei der Sprachschule',
                "presentation": (
                    "À l'accueil d'une école de langues, une nouvelle élève donne ses coordonnées. Vouvoiement : on ne connaît pas la personne derrière le comptoir."
                ),
                "lignes": [
                    {"qui": 'Die Sekretärin', "de": 'Guten Tag! Wie heißen Sie?', "fr": 'Bonjour ! Comment vous appelez-vous ?'},
                    {"qui": 'Ravaka', "de": 'Guten Tag. Ich heiße Ravaka Rakoto.', "fr": "Bonjour. Je m'appelle Ravaka Rakoto."},
                    {"qui": 'Die Sekretärin', "de": 'Und wie ist Ihr Vorname?', "fr": 'Et quel est votre prénom ?'},
                    {"qui": 'Ravaka', "de": 'Ravaka. R-A-V-A-K-A.', "fr": 'Ravaka. R-A-V-A-K-A.'},
                    {"qui": 'Die Sekretärin', "de": 'Danke. Woher kommen Sie?', "fr": "Merci. D'où venez-vous ?"},
                    {"qui": 'Ravaka', "de": 'Ich komme aus Madagaskar.', "fr": 'Je viens de Madagascar.'},
                    {"qui": 'Die Sekretärin', "de": 'Und wo wohnen Sie jetzt?', "fr": 'Et où habitez-vous maintenant ?'},
                    {"qui": 'Ravaka', "de": 'Ich wohne in Berlin, in Neukölln.', "fr": "J'habite à Berlin, à Neukölln."},
                    {"qui": 'Die Sekretärin', "de": 'Sehr gut. Willkommen im Kurs!', "fr": 'Très bien. Bienvenue au cours !'},
                ],
                "explications": [
                    {"expression": 'Wie heißen Sie?', "sens": 'Comment vous appelez-vous ?', "note": "Le vouvoiement est obligatoire ici : on ne tutoie pas un employé d'administration qu'on rencontre pour la première fois."},
                    {"expression": 'jetzt', "sens": 'maintenant', "note": 'Adverbe de temps : Ich wohne jetzt in Berlin.'},
                    {"expression": 'Willkommen im Kurs', "sens": 'Bienvenue au cours', "note": 'Willkommen + in + datif : im = in dem.'},
                ],
            },
        ],
        "resume": (
            "Pour saluer, on choisit le moment de la journée : Guten Morgen, Guten Tag, "
            "Guten Abend. Pour partir : Auf Wiedersehen ou Tschüss. Le choix entre du et "
            "Sie décide de toute la conversation : dans le doute, vouvoie. Les deux verbes "
            "à connaître par cœur sont **sein** (ich bin, du bist, er ist…) et **heißen** "
            "(ich heiße, du heißt, er heißt). La phrase déclarative place toujours le "
            "verbe en 2e position ; si autre chose commence la phrase, le sujet passe "
            "derrière le verbe."
        ),
        "essentiel": [
            "Guten Tag = bonjour toute la journée ; Guten Morgen le matin seulement.",
            "du = tutoiement (famille, amis, jeunes) · Sie = vouvoiement (toujours avec majuscule).",
            "ich bin · du bist · er ist · wir sind · ihr seid · sie/Sie sind",
            "ich heiße · du heißt · er heißt — le -ß devient -ss à la 2e et 3e personne.",
            "Le verbe conjugué occupe TOUJOURS la 2e position dans une phrase déclarative.",
            "Question en W- : mot interrogatif + verbe + sujet (Woher kommst du ?).",
            "aus + pays : aus Madagaskar, aus Deutschland. Jamais « von » pour un pays.",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c01-l02",
        "ordre": 2,
        "minutes": 25,
        "titre_de": "Woher kommst du? — Länder und Sprachen",
        "titre_fr": "D'où viens-tu ? — Pays et langues",
        "objectifs": [
            "Nommer les pays et les langues utiles au niveau A1.",
            "Dire de quel pays on vient et quelles langues on parle.",
            "Utiliser correctement aus + pays, in + ville.",
            "Comprendre et employer la question « Welche Sprache sprichst du? »",
        ],
        "intro": (
            "Quand on rencontre quelqu'un en Allemagne — dans un cours, un entretien, "
            "chez une famille d'accueil — les deux premières questions sont toujours "
            "les mêmes : d'où viens-tu, et quelles langues parles-tu ? Cette leçon "
            "donne les réponses prêtes, et la règle qui évite les fautes de préposition."
        ),
        "explication": [
            {
                "titre": "1. Les pays : avec ou sans article",
                "texte": (
                    "La plupart des pays s'emploient **sans article** : Deutschland, "
                    "Frankreich, Italien, Spanien, Madagaskar, Österreich, die "
                    "Schweiz (exception).\n\n"
                    "| Allemand | Français | Avec aus… |\n|---|---|---|\n"
                    "| Deutschland | l'Allemagne | aus Deutschland |\n"
                    "| Frankreich | la France | aus Frankreich |\n"
                    "| Italien | l'Italie | aus Italien |\n"
                    "| Spanien | l'Espagne | aus Spanien |\n"
                    "| Madagaskar | Madagascar | aus Madagaskar |\n"
                    "| Österreich | l'Autriche | aus Österreich |\n"
                    "| die Schweiz | la Suisse | aus der Schweiz |\n"
                    "| die Türkei | la Turquie | aus der Türkei |\n\n"
                    "Trois pays seulement prennent un article défini au niveau A1 : "
                    "**die Schweiz, die Türkei, die USA** (pluriel). Devant eux, aus "
                    "devient **aus der** (ou **aus den** pour les USA)."
                ),
            },
            {
                "titre": "2. aus, in, bei : la bonne préposition",
                "texte": (
                    "- **aus** + pays ou ville : d'où l'on vient. *Ich komme aus Kenia.*\n"
                    "- **in** + ville ou pays : où l'on habite. *Ich wohne in Berlin.*\n"
                    "- **bei** + personne ou entreprise : chez. *Ich wohne bei einer Familie.*\n\n"
                    "Ces trois prépositions sont suivies du **datif** — mais au niveau A1, "
                    "les noms de villes et de la plupart des pays ne changent pas : "
                    "*in Berlin, aus Berlin, in Deutschland*. Seuls les pays avec article "
                    "changent : *in der Schweiz, in der Türkei*."
                ),
            },
            {
                "titre": "3. Les langues : elles finissent toutes en -isch",
                "texte": (
                    "En allemand, les langues sont des **adjectifs**, pas des noms : "
                    "elles s'écrivent donc avec une majuscule mais sans article.\n\n"
                    "| Langue | Allemand |\n|---|---|\n"
                    "| l'allemand | **Deutsch** |\n"
                    "| le français | **Französisch** |\n"
                    "| l'anglais | **Englisch** |\n"
                    "| l'espagnol | **Spanisch** |\n"
                    "| l'italien | **Italienisch** |\n"
                    "| le malgache | **Malagasy** |\n"
                    "| le russe | **Russisch** |\n"
                    "| l'arabe | **Arabisch** |\n\n"
                    "On dit **Ich spreche Deutsch** — jamais *Ich spreche das Deutsch*. "
                    "Et pour le niveau : *Ich spreche ein bisschen Deutsch*."
                ),
            },
            {
                "titre": "4. Le verbe sprechen et les autres verbes en -en",
                "texte": (
                    "**sprechen** change de voyelle à la 2e et 3e personne du singulier : "
                    "e → i.\n\n"
                    "ich spreche · du **sprichst** · er/sie/es **spricht** · wir sprechen · "
                    "ihr sprecht · sie/Sie sprechen\n\n"
                    "Les autres verbes de la leçon sont réguliers : **lernen** (apprendre) : "
                    "lerne, lernst, lernt, lernen, lernt, lernen ; **verstehen** "
                    "(comprendre) — irrégulier à la 2e/3e personne : du verstehst, er versteht "
                    "(pas de changement de voyelle ici, mais le radical est long) ; "
                    "**studieren** (étudier à l'université) : studiere, studierst, studiert."
                ),
            },
            {
                "titre": "5. Welche Sprache sprichst du? — poser la question",
                "texte": (
                    "**Welche** s'accorde avec le nom qu'il accompagne. Il prend la "
                    "terminaison de l'article défini :\n\n"
                    "- **Welche** Sprache sprichst du? (die Sprache → welche)\n"
                    "- **Welcher** Kurs ist das? (der Kurs → welcher)\n"
                    "- **Welches** Buch liest du? (das Buch → welches)\n"
                    "- **Welche** Sprachen sprichst du? (pluriel → welche)\n\n"
                    "C'est la première fois que tu vois une terminaison varier selon le "
                    "genre — et ce n'est pas la dernière. Retiens le trio "
                    "**welcher / welche / welches**."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — pays et langues",
            "points": [
                {"son": "ü", "explication": "Son entre le u et le i : arrondis les lèvres "
                                            "comme pour « u » et dis « i ».",
                 "exemples": ["Türkei → TUR-kaï", "Zürich → TSU-riche", "fünf → fünf"]},
                {"son": "-isch (fin de langue)", "explication": "Se prononce « isch », "
                                                               "le ch devenant un chuintement doux.",
                 "exemples": ["Englisch → ÈNG-lich", "Spanisch → CHPA-nich", "Französisch → fran-TSÖ-zich"]},
                {"son": "ö", "explication": "Arrondis les lèvres comme pour « o » et "
                                            "prononce « e ».",
                 "exemples": ["Österreich → ÖS-te-riche", "schön → cheune"]},
                {"son": "ch après e/i", "explication": "Chuintement fin, proche du « ch » "
                                                       "de « chien ».",
                 "exemples": ["sprechen → CHPRÉ-chen", "ich → ih-ch", "nicht → nicht"]},
                {"son": "ch après a/o/u", "explication": "Raclement de gorge, comme la "
                                                         "jota espagnole.",
                 "exemples": ["Sprache → CHPRA-khe", "Buch → bou-kh", "auch → aou-kh"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — pays, langues, nationalités",
            "entrees": [
                {"de": "Deutschland", "fr": "l'Allemagne", "exemple": "Ich wohne in Deutschland.",
                 "exemple_fr": "J'habite en Allemagne."},
                {"de": "Österreich", "fr": "l'Autriche", "exemple": "Wien ist in Österreich.",
                 "exemple_fr": "Vienne est en Autriche."},
                {"de": "die Schweiz", "fr": "la Suisse", "exemple": "Sie kommt aus der Schweiz.",
                 "exemple_fr": "Elle vient de Suisse."},
                {"de": "Frankreich", "fr": "la France", "exemple": "Paris ist in Frankreich.",
                 "exemple_fr": "Paris est en France."},
                {"de": "Madagaskar", "fr": "Madagascar", "exemple": "Ich komme aus Madagaskar.",
                 "exemple_fr": "Je viens de Madagascar."},
                {"de": "Deutsch", "fr": "l'allemand (langue)", "exemple": "Ich spreche Deutsch.",
                 "exemple_fr": "Je parle allemand."},
                {"de": "Französisch", "fr": "le français", "exemple": "Sprichst du Französisch?",
                 "exemple_fr": "Parles-tu français ?"},
                {"de": "Englisch", "fr": "l'anglais", "exemple": "Ich spreche Englisch und Deutsch.",
                 "exemple_fr": "Je parle anglais et allemand."},
                {"de": "die Muttersprache, -n", "fr": "la langue maternelle",
                 "exemple": "Meine Muttersprache ist Malagasy.",
                 "exemple_fr": "Ma langue maternelle est le malgache."},
                {"de": "die Nationalität, -en", "fr": "la nationalité",
                 "exemple": "Meine Nationalität ist madagassisch.",
                 "exemple_fr": "Ma nationalité est malgache."},
                {"de": "lernen (lernt)", "fr": "apprendre", "exemple": "Ich lerne Deutsch.",
                 "exemple_fr": "J'apprends l'allemand."},
                {"de": "verstehen (versteht)", "fr": "comprendre",
                 "exemple": "Verstehst du mich?", "exemple_fr": "Me comprends-tu ?"},
                {"de": "ein bisschen", "fr": "un peu", "exemple": "Ich spreche ein bisschen Deutsch.",
                 "exemple_fr": "Je parle un peu allemand."},
                {"de": "fließend", "fr": "couramment", "exemple": "Sie spricht fließend Englisch.",
                 "exemple_fr": "Elle parle couramment anglais."},
                {"de": "auch", "fr": "aussi", "exemple": "Ich spreche auch Französisch.",
                 "exemple_fr": "Je parle aussi français."},
                {"de": 'der Nachname, -n', "fr": 'le nom de famille',
                 "exemple": 'Mein Nachname ist Rakoto.', "exemple_fr": 'Mon nom de famille est Rakoto.'},
                {"de": 'der Vorname, -n', "fr": 'le prénom',
                 "exemple": 'Mein Vorname ist Ravaka.', "exemple_fr": 'Mon prénom est Ravaka.'},
                {"de": 'woher', "fr": "d'où",
                 "exemple": 'Woher kommst du?', "exemple_fr": "D'où viens-tu ?"},
                {"de": 'das Land, -̈er', "fr": 'le pays',
                 "exemple": 'Deutschland ist ein Land.', "exemple_fr": "L'Allemagne est un pays."},
                {"de": 'die Sprache, -n', "fr": 'la langue',
                 "exemple": 'Wie viele Sprachen sprichst du?', "exemple_fr": 'Combien de langues parles-tu ?'},
                {"de": 'sprechen (spricht)', "fr": 'parler',
                 "exemple": 'Ich spreche Madagassisch.', "exemple_fr": 'Je parle malgache.'},
            ],
        },
        "erreurs": [
            {"faux": "Ich komme von Deutschland.", "juste": "Ich komme aus Deutschland.",
             "pourquoi": "On dit aus + pays. von s'emploie pour une personne ou un lieu précis : von meiner Familie."},
            {"faux": "Ich spreche das Deutsch.", "juste": "Ich spreche Deutsch.",
             "pourquoi": "Les noms de langues s'emploient sans article. « das Deutsch » n'existe pas dans ce sens."},
            {"faux": "Ich wohne in Berlin, aus Madagaskar.", "juste": "Ich wohne in Berlin, aber ich komme aus Madagaskar.",
             "pourquoi": "Deux idées, deux propositions. Il manque le lien, et le verbe de la première ne peut pas gouverner la seconde."},
            {"faux": "Sie kommt aus Schweiz.", "juste": "Sie kommt aus der Schweiz.",
             "pourquoi": "La Suisse, la Turquie et les USA prennent un article défini. aus + die devient aus der."},
        ],
        "dialogue": {
            "titre": "Im Deutschkurs — wer spricht was?",
            "presentation": ("Dans un cours d'allemand à Munich, la professeure fait le "
                             "tour de la classe. Chacun dit d'où il vient et ce qu'il parle."),
            "lignes": [
                {"qui": "Frau Weber", "de": "Guten Morgen! Woher kommen Sie, Herr Diallo?",
                 "fr": "Bonjour ! D'où venez-vous, Monsieur Diallo ?"},
                {"qui": "Herr Diallo", "de": "Ich komme aus dem Senegal, aus Dakar.",
                 "fr": "Je viens du Sénégal, de Dakar."},
                {"qui": "Frau Weber", "de": "Und welche Sprachen sprechen Sie?",
                 "fr": "Et quelles langues parlez-vous ?"},
                {"qui": "Herr Diallo", "de": "Meine Muttersprache ist Wolof. Ich spreche auch Französisch und Englisch.",
                 "fr": "Ma langue maternelle est le wolof. Je parle aussi français et anglais."},
                {"qui": "Frau Weber", "de": "Sehr gut. Und Sie, Ravaka?",
                 "fr": "Très bien. Et vous, Ravaka ?"},
                {"qui": "Ravaka", "de": "Ich komme aus Madagaskar. Ich spreche Malagasy und Französisch.",
                 "fr": "Je viens de Madagascar. Je parle malgache et français."},
                {"qui": "Frau Weber", "de": "Sprechen Sie ein bisschen Deutsch?",
                 "fr": "Parlez-vous un peu allemand ?"},
                {"qui": "Ravaka", "de": "Ein bisschen. Ich verstehe schon viel, aber ich spreche noch langsam.",
                 "fr": "Un peu. Je comprends déjà beaucoup, mais je parle encore lentement."},
                {"qui": "Frau Weber", "de": "Das ist normal am Anfang. Sehr gut!",
                 "fr": "C'est normal au début. Très bien !"},
            ],
            "explications": [
                {"expression": "Woher kommen Sie?", "sens": "D'où venez-vous ?",
                 "note": "Forme de vouvoiement. Entre jeunes : Woher kommst du ?"},
                {"expression": "Meine Muttersprache ist …", "sens": "Ma langue maternelle est …",
                 "note": "Formule prête à réutiliser pour se présenter à une famille d'accueil."},
                {"expression": "am Anfang", "sens": "au début",
                 "note": "am + Anfang, toujours au datif. Très fréquent à l'oral."},
                {"expression": "schon", "sens": "déjà",
                 "note": "Place en général au milieu de la phrase, avant l'adverbe de manière."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Im Deutschkurs — wer spricht was?',
                "presentation": (
                    "Dans un cours d'allemand à Munich, la professeure fait le tour de la classe. Chacun dit d'où il vient et ce qu'il parle."
                ),
                "lignes": [
                    {"qui": 'Frau Weber', "de": 'Guten Morgen! Woher kommen Sie, Herr Diallo?', "fr": "Bonjour ! D'où venez-vous, Monsieur Diallo ?"},
                    {"qui": 'Herr Diallo', "de": 'Ich komme aus dem Senegal, aus Dakar.', "fr": 'Je viens du Sénégal, de Dakar.'},
                    {"qui": 'Frau Weber', "de": 'Und welche Sprachen sprechen Sie?', "fr": 'Et quelles langues parlez-vous ?'},
                    {"qui": 'Herr Diallo', "de": 'Meine Muttersprache ist Wolof. Ich spreche auch Französisch und Englisch.', "fr": 'Ma langue maternelle est le wolof. Je parle aussi français et anglais.'},
                    {"qui": 'Frau Weber', "de": 'Sehr gut. Und Sie, Ravaka?', "fr": 'Très bien. Et vous, Ravaka ?'},
                    {"qui": 'Ravaka', "de": 'Ich komme aus Madagaskar. Ich spreche Malagasy und Französisch.', "fr": 'Je viens de Madagascar. Je parle malgache et français.'},
                    {"qui": 'Frau Weber', "de": 'Sprechen Sie ein bisschen Deutsch?', "fr": 'Parlez-vous un peu allemand ?'},
                    {"qui": 'Ravaka', "de": 'Ein bisschen. Ich verstehe schon viel, aber ich spreche noch langsam.', "fr": 'Un peu. Je comprends déjà beaucoup, mais je parle encore lentement.'},
                    {"qui": 'Frau Weber', "de": 'Das ist normal am Anfang. Sehr gut!', "fr": "C'est normal au début. Très bien !"},
                ],
                "explications": [
                    {"expression": 'Woher kommen Sie?', "sens": "D'où venez-vous ?", "note": 'Forme de vouvoiement. Entre jeunes : Woher kommst du ?'},
                    {"expression": 'Meine Muttersprache ist …', "sens": 'Ma langue maternelle est …', "note": "Formule prête à réutiliser pour se présenter à une famille d'accueil."},
                    {"expression": 'am Anfang', "sens": 'au début', "note": "am + Anfang, toujours au datif. Très fréquent à l'oral."},
                    {"expression": 'schon', "sens": 'déjà', "note": "Place en général au milieu de la phrase, avant l'adverbe de manière."},
                ],
            },
            {
                "titre": 'In der Wohngemeinschaft',
                "presentation": (
                    "Trois jeunes partagent un appartement à Leipzig. Le nouvel arrivant, Tovo, explique d'où il vient. Tutoiement : ils ont le même âge et vivent ensemble."
                ),
                "lignes": [
                    {"qui": 'Mia', "de": 'Hi Tovo! Du kommst nicht aus Deutschland, oder?', "fr": "Salut Tovo ! Tu ne viens pas d'Allemagne, c'est ça ?"},
                    {"qui": 'Tovo', "de": 'Nein, ich komme aus Madagaskar.', "fr": 'Non, je viens de Madagascar.'},
                    {"qui": 'Mia', "de": 'Und welche Sprachen sprichst du?', "fr": 'Et quelles langues parles-tu ?'},
                    {"qui": 'Tovo', "de": 'Malagasy, Französisch und jetzt auch Deutsch.', "fr": "Le malgache, le français et maintenant aussi l'allemand."},
                    {"qui": 'Jonas', "de": 'Ich spreche nur Deutsch und ein bisschen Englisch.', "fr": "Moi, je ne parle que l'allemand et un peu l'anglais."},
                    {"qui": 'Tovo', "de": 'Kein Problem. Ich lerne jeden Tag Deutsch.', "fr": "Pas de problème. J'apprends l'allemand chaque jour."},
                    {"qui": 'Mia', "de": 'Super! Und du verstehst uns schon?', "fr": 'Super ! Et tu nous comprends déjà ?'},
                    {"qui": 'Tovo', "de": 'Ein bisschen. Sprecht bitte langsam!', "fr": "Un peu. Parlez lentement, s'il vous plaît !"},
                    {"qui": 'Jonas', "de": 'Klar, kein Problem!', "fr": 'Bien sûr, pas de problème !'},
                ],
                "explications": [
                    {"expression": 'oder?', "sens": "n'est-ce pas ? (en fin de phrase)", "note": "Petite question de confirmation, très fréquente à l'oral. Ne se traduit pas mot à mot."},
                    {"expression": 'Kein Problem', "sens": 'Pas de problème', "note": 'kein au lieu de nicht : on nie un nom (ein Problem → kein Problem).'},
                    {"expression": 'jeden Tag', "sens": 'chaque jour', "note": "jeder prend la terminaison -en à l'accusatif (masc.) : jeden Tag."},
                ],
            },
        ],
        "resume": (
            "Les pays s'emploient presque toujours sans article avec aus : aus "
            "Deutschland, aus Madagaskar. Trois exceptions : die Schweiz, die Türkei, "
            "die USA, qui deviennent aus der Schweiz, aus der Türkei, aus den USA. Les "
            "langues s'écrivent avec une majuscule et sans article : Ich spreche Deutsch. "
            "sprechen change e → i à la 2e et 3e personne : du sprichst, er spricht. "
            "Welche suit le genre du nom : welcher Kurs, welche Sprache, welches Buch."
        ),
        "essentiel": [
            "aus + pays : aus Deutschland · aus Madagaskar · aus der Schweiz",
            "in + ville : in Berlin, in Antananarivo — invariable au niveau A1",
            "Les langues : sans article et avec majuscule (Deutsch, Französisch).",
            "du sprichst / er spricht — jamais sprechst ni sprecht au singulier.",
            "Welche Sprache sprichst du? · Welches Buch? · Welcher Kurs?",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c01-l03",
        "ordre": 3,
        "minutes": 28,
        "titre_de": "Null bis zwanzig — Zahlen, Telefon und E-Mail",
        "titre_fr": "De zéro à vingt — Nombres, téléphone et e-mail",
        "objectifs": [
            "Compter de 0 à 20 et reconnaître les nombres à l'oral.",
            "Épeler un nom propre avec l'alphabet allemand.",
            "Donner et comprendre un numéro de téléphone.",
            "Donner son adresse e-mail avec les mots justes.",
        ],
        "intro": (
            "On croit connaître les nombres, et c'est là qu'on se fait piéger : le "
            "numéro de téléphone dicté trop vite, l'adresse e-mail mal comprise, le "
            "prix de la consigne au supermarché. Cette leçon installe les nombres de "
            "0 à 20, l'alphabet et les formules exactes pour dicter — un savoir-faire "
            "concret, utilisé dès la première semaine en Allemagne."
        ),
        "explication": [
            {
                "titre": "1. Les nombres de 0 à 12 — à mémoriser par cœur",
                "texte": (
                    "| Nombre | Allemand | Prononciation |\n|---|---|---|\n"
                    "| 0 | null | noul |\n| 1 | eins | aïns |\n| 2 | zwei | tswaï |\n"
                    "| 3 | drei | draï |\n| 4 | vier | fir |\n| 5 | fünf | fünf |\n"
                    "| 6 | sechs | zeks |\n| 7 | sieben | ZI-ben |\n| 8 | acht | akht |\n"
                    "| 9 | neun | noïn |\n| 10 | zehn | tsé-n |\n| 11 | elf | elf |\n"
                    "| 12 | zwölf | tsvölf |\n\n"
                    "Ces douze nombres sont irréguliers : il faut les apprendre tels "
                    "quels. À partir de 13, une règle apparaît."
                ),
            },
            {
                "titre": "2. De 13 à 19 : nombre + zehn",
                "texte": (
                    "La règle est simple : on prend le nombre, on ajoute **-zehn** et "
                    "on accepte quelques contractions.\n\n"
                    "- 13 = **dreizehn** (drei + zehn)\n"
                    "- 14 = **vierzehn**\n"
                    "- 15 = **fünfzehn** (fünf + zehn)\n"
                    "- 16 = **sechzehn** — attention, **sechs** perd son -s !\n"
                    "- 17 = **siebzehn** — attention, **sieben** perd son -en !\n"
                    "- 18 = **achtzehn**\n"
                    "- 19 = **neunzehn**\n\n"
                    "Les deux irrégularités à retenir : **sechzehn** et **siebzehn**. "
                    "Ce sont les fautes classiques des débutants."
                ),
            },
            {
                "titre": "3. 20 et au-delà — l'inversion allemande",
                "texte": (
                    "20 = **zwanzig**. Et à partir de 21, l'allemand **inverse** : on "
                    "dit l'unité **avant** la dizaine, reliée par **und**.\n\n"
                    "- 21 = **einundzwanzig** (litt. « et-un-vingt »)\n"
                    "- 22 = **zweiundzwanzig**\n"
                    "- 25 = **fünfundzwanzig**\n"
                    "- 30 = **dreißig** (et non « dreizehnzig »)\n"
                    "- 40 = **vierzig** · 50 = **fünfzig** · 60 = **sechzig**\n"
                    "- 70 = **siebzig** · 80 = **achtzig** · 90 = **neunzig**\n"
                    "- 100 = **hundert** (ou einhundert)\n\n"
                    "Cette inversion surprend : « 21 » s'entend « un-et-vingt ». On "
                    "l'entend au téléphone, dans les prix, dans les années."
                ),
            },
            {
                "titre": "4. L'alphabet allemand : épeler un nom",
                "texte": (
                    "Il faut savoir épeler son nom, très souvent demandé au téléphone "
                    "ou à l'administration.\n\n"
                    "a be ce de e eff ge ha i jot ka el em en o pe qu er ess te u vau we "
                    "ix upsilon tsett.\n\n"
                    "Les lettres accentuées : **ä** (a-umlaut), **ö** (o-umlaut), **ü** "
                    "(u-umlaut), **ß** (eszett, « s dur »).\n\n"
                    "Pour épeler, on dit : **Ich buchstabiere: R-A-V-A-K-A.** En cas "
                    "d'ambiguïté, on utilise le tableau épellation : "
                    "*A wie Anton* (« A comme Anton »), *B wie Berta*, *M wie Martha*…"
                ),
            },
            {
                "titre": "5. Le numéro de téléphone",
                "texte": (
                    "On dit les chiffres **un par un**, groupés pour la respiration. "
                    "Le **0** initial se dit souvent « null ».\n\n"
                    "Exemple : 0176 45 67 89 12 se dit "
                    "*null eins sieben sechs — vier fünf — sechs sieben — acht neun — eins zwei*\n\n"
                    "Formules utiles :\n"
                    "- **Wie ist deine Telefonnummer?** (tutoiement)\n"
                    "- **Wie ist Ihre Telefonnummer?** (vouvoiement)\n"
                    "- **Meine Nummer ist …** — Ma numéro est …\n"
                    "- **Kannst du das wiederholen?** — Peux-tu répéter ?\n"
                    "- **Langsamer, bitte.** — Plus lentement, s'il vous plaît."
                ),
            },
            {
                "titre": "6. L'adresse e-mail",
                "texte": (
                    "Le symbole @ se dit **ät** (prononcé « ètte »), et le point se dit "
                    "**Punkt**. Le tiret se dit **Strich**.\n\n"
                    "Pour dire *ravaka.rakoto@gmail.com* :\n"
                    "*R-A-V-A-K-A Punkt R-A-K-O-T-O ät gmail Punkt com*\n\n"
                    "Formules utiles :\n"
                    "- **Wie ist deine E-Mail-Adresse?** — Quelle est ton adresse e-mail ?\n"
                    "- **Meine E-Mail-Adresse ist …** — Mon adresse e-mail est …\n"
                    "- **Schreib mir bitte eine E-Mail.** — Écris-moi un e-mail, s'il te plaît."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — nombres et lettres",
            "points": [
                {"son": "z", "explication": "Toujours « ts ». C'est la lettre piège des "
                                            "francophones.",
                 "exemples": ["zwei → tswaï", "zehn → tsé-n", "zwanzig → TSVAN-tsig"]},
                {"son": "ei", "explication": "« aï », jamais « éï ».",
                 "exemples": ["drei → draï", "eins → aïns", "sechsunddreißig → ZEKS-ount-draï-sig"]},
                {"son": "ie", "explication": "« ii » long — l'inverse de ei.",
                 "exemples": ["vier → fir", "sieben → ZI-ben", "siebzehn → ZIB-tsé-n"]},
                {"son": "ß", "explication": "Un « s » dur et long, comme dans « sur ». "
                                            "Jamais « bêta » comme en grec.",
                 "exemples": ["dreißig → DRAÏ-sig", "heißen → HAÏ-sseune", "groß → gross"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ». Difficile, "
                                            "et pourtant dans quatre nombres.",
                 "exemples": ["fünf → fünf", "fünfzehn → FÜNF-tsé-n", "zwölf → tsvölf"]},
                {"son": "v", "explication": "Se prononce « f » dans la plupart des mots "
                                            "allemands d'origine.",
                 "exemples": ["vier → fir", "viel → fil", "Volkswagen → FOLKS-va-guen"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — nombres, lettres, coordonnées",
            "entrees": [
                {"de": "die Zahl, -en", "fr": "le nombre, le chiffre",
                 "exemple": "Schreib die Zahl auf.", "exemple_fr": "Écris le nombre."},
                {"de": "die Telefonnummer, -n", "fr": "le numéro de téléphone",
                 "exemple": "Meine Telefonnummer ist null eins sieben sechs.",
                 "exemple_fr": "Mon numéro est 0176."},
                {"de": "die E-Mail-Adresse, -n", "fr": "l'adresse e-mail",
                 "exemple": "Wie ist deine E-Mail-Adresse?",
                 "exemple_fr": "Quelle est ton adresse e-mail ?"},
                {"de": "buchstabieren", "fr": "épeler",
                 "exemple": "Buchstabieren Sie bitte Ihren Namen.",
                 "exemple_fr": "Épelez votre nom s'il vous plaît."},
                {"de": "wiederholen", "fr": "répéter",
                 "exemple": "Können Sie das wiederholen?",
                 "exemple_fr": "Pouvez-vous répéter ?"},
                {"de": "langsam", "fr": "lent, lentement",
                 "exemple": "Sprechen Sie bitte langsam.",
                 "exemple_fr": "Parlez lentement s'il vous plaît."},
                {"de": "der Buchstabe, -n", "fr": "la lettre (de l'alphabet)",
                 "exemple": "Das ist der Buchstabe A.", "exemple_fr": "C'est la lettre A."},
                {"de": "die Postleitzahl, -en", "fr": "le code postal",
                 "exemple": "Die Postleitzahl von Berlin ist 10115.",
                 "exemple_fr": "Le code postal de Berlin est 10115."},
                {"de": "die Straße, -n", "fr": "la rue",
                 "exemple": "Ich wohne in der Hauptstraße.",
                 "exemple_fr": "J'habite dans la rue principale."},
                {"de": "die Hausnummer, -n", "fr": "le numéro de rue",
                 "exemple": "Meine Hausnummer ist zwölf.",
                 "exemple_fr": "Mon numéro de rue est douze."},
                {"de": "die Adresse, -n", "fr": "l'adresse",
                 "exemple": "Wie ist Ihre Adresse?",
                 "exemple_fr": "Quelle est votre adresse ?"},
                {"de": "das Handy, -s", "fr": "le téléphone portable",
                 "exemple": "Hast du ein Handy?", "exemple_fr": "As-tu un portable ?"},
                {"de": 'zählen (zählt)', "fr": 'compter',
                 "exemple": 'Ich zähle von eins bis zwanzig.', "exemple_fr": 'Je compte de un à vingt.'},
                {"de": 'die Nummer, -n', "fr": 'le numéro',
                 "exemple": 'Wie ist deine Nummer?', "exemple_fr": 'Quel est ton numéro ?'},
                {"de": 'schreiben (schreibt)', "fr": 'écrire',
                 "exemple": 'Ich schreibe die Nummer auf.', "exemple_fr": "J'écris le numéro."},
                {"de": 'das Telefon, -e', "fr": 'le téléphone',
                 "exemple": 'Das Telefon klingelt.', "exemple_fr": 'Le téléphone sonne.'},
                {"de": 'Wie bitte?', "fr": 'Comment ? / Pardon ?',
                 "exemple": 'Wie bitte? Können Sie das wiederholen?', "exemple_fr": 'Pardon ? Pouvez-vous répéter ?'},
                {"de": 'der Punkt, -e', "fr": 'le point',
                 "exemple": 'Rakoto Punkt Ravaka ät gmail.', "exemple_fr": 'Rakoto point Ravaka arobase gmail.'},
                {"de": 'die E-Mail, -s', "fr": "l'e-mail",
                 "exemple": 'Ich schreibe eine E-Mail.', "exemple_fr": "J'écris un e-mail."},
                {"de": 'bis zwanzig', "fr": "jusqu'à vingt",
                 "exemple": 'Ich zähle bis zwanzig.', "exemple_fr": "Je compte jusqu'à vingt."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe zwanzig eins Jahre.", "juste": "Ich bin einundzwanzig Jahre alt.",
             "pourquoi": "Pour l'âge, l'allemand emploie sein, pas haben, et l'ordre est inversé : ein-und-zwanzig (un-et-vingt)."},
            {"faux": "Ich bin fünfzehnzig Jahre alt.", "juste": "Ich bin fünfzehn Jahre alt.",
             "pourquoi": "fünfzehnzig n'existe pas. De 13 à 19, on ajoute -zehn sans -zig."},
            {"faux": "sechszehn / siebenzehn", "juste": "sechzehn / siebzehn",
             "pourquoi": "Deux contractions obligatoires : sechs perd son -s, sieben perd son -en."},
            {"faux": "Meine Nummer ist null-eins-sieben-sechs (d'un trait).", "juste": "null eins sieben sechs",
             "pourquoi": "On dit les chiffres séparément, sans tiret, avec une petite pause. Le tiret n'est pas prononcé."},
            {"faux": "E-Mail arobase gmail point com", "juste": "ät gmail Punkt com",
             "pourquoi": "En allemand : ät pour @, Punkt pour le point, Strich pour le tiret."},
        ],
        "dialogue": {
            "titre": "Im Büro der Sprachschule",
            "presentation": ("À l'accueil d'une école de langues, on demande ses "
                             "coordonnées à une nouvelle élève. Vouvoiement."),
            "lignes": [
                {"qui": "Die Sekretärin", "de": "Guten Tag! Wie heißen Sie?",
                 "fr": "Bonjour ! Comment vous appelez-vous ?"},
                {"qui": "Ravaka", "de": "Guten Tag. Ich heiße Ravaka Rakoto.",
                 "fr": "Bonjour. Je m'appelle Ravaka Rakoto."},
                {"qui": "Die Sekretärin", "de": "Buchstabieren Sie bitte Ihren Nachnamen.",
                 "fr": "Épelez votre nom de famille s'il vous plaît."},
                {"qui": "Ravaka", "de": "R-A-K-O-T-O. Rakoto.",
                 "fr": "R-A-K-O-T-O. Rakoto."},
                {"qui": "Die Sekretärin", "de": "Danke. Und Ihre Telefonnummer?",
                 "fr": "Merci. Et votre numéro de téléphone ?"},
                {"qui": "Ravaka", "de": "Null eins sieben sechs, vier fünf sechs sieben acht.",
                 "fr": "0176, 45678."},
                {"qui": "Die Sekretärin", "de": "Langsamer, bitte. Null eins sieben sechs…",
                 "fr": "Plus lentement, s'il vous plaît. 0176…"},
                {"qui": "Ravaka", "de": "… vier fünf — sechs sieben acht.",
                 "fr": "… 45 — 678."},
                {"qui": "Die Sekretärin", "de": "Perfekt. Und Ihre E-Mail-Adresse?",
                 "fr": "Parfait. Et votre adresse e-mail ?"},
                {"qui": "Ravaka", "de": "Rakoto Punkt Ravaka ät gmail Punkt com.",
                 "fr": "rakoto.ravaka@gmail.com."},
                {"qui": "Die Sekretärin", "de": "Danke schön. Willkommen in der Schule!",
                 "fr": "Merci beaucoup. Bienvenue à l'école !"},
            ],
            "explications": [
                {"expression": "Danke schön", "sens": "Merci beaucoup",
                 "note": "Plus chaleureux que « Danke ». À l'écrit formel : Vielen Dank."},
                {"expression": "Ihren Nachnamen", "sens": "votre nom de famille",
                 "note": "Ihr- est le possessif de vouvoiement ; il prend ici la terminaison -en (accusatif)."},
                {"expression": "Perfekt", "sens": "Parfait",
                 "note": "Très utilisé à l'oral pour valider une réponse ou une action."},
                {"expression": "Willkommen", "sens": "Bienvenue",
                 "note": "Suivi de in + datif : Willkommen in der Schule."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Im Büro der Sprachschule',
                "presentation": (
                    "À l'accueil d'une école de langues, on demande ses coordonnées à une nouvelle élève. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Die Sekretärin', "de": 'Guten Tag! Wie heißen Sie?', "fr": 'Bonjour ! Comment vous appelez-vous ?'},
                    {"qui": 'Ravaka', "de": 'Guten Tag. Ich heiße Ravaka Rakoto.', "fr": "Bonjour. Je m'appelle Ravaka Rakoto."},
                    {"qui": 'Die Sekretärin', "de": 'Buchstabieren Sie bitte Ihren Nachnamen.', "fr": "Épelez votre nom de famille s'il vous plaît."},
                    {"qui": 'Ravaka', "de": 'R-A-K-O-T-O. Rakoto.', "fr": 'R-A-K-O-T-O. Rakoto.'},
                    {"qui": 'Die Sekretärin', "de": 'Danke. Und Ihre Telefonnummer?', "fr": 'Merci. Et votre numéro de téléphone ?'},
                    {"qui": 'Ravaka', "de": 'Null eins sieben sechs, vier fünf sechs sieben acht.', "fr": '0176, 45678.'},
                    {"qui": 'Die Sekretärin', "de": 'Langsamer, bitte. Null eins sieben sechs…', "fr": "Plus lentement, s'il vous plaît. 0176…"},
                    {"qui": 'Ravaka', "de": '… vier fünf — sechs sieben acht.', "fr": '… 45 — 678.'},
                    {"qui": 'Die Sekretärin', "de": 'Perfekt. Und Ihre E-Mail-Adresse?', "fr": 'Parfait. Et votre adresse e-mail ?'},
                    {"qui": 'Ravaka', "de": 'Rakoto Punkt Ravaka ät gmail Punkt com.', "fr": 'rakoto.ravaka@gmail.com.'},
                    {"qui": 'Die Sekretärin', "de": 'Danke schön. Willkommen in der Schule!', "fr": "Merci beaucoup. Bienvenue à l'école !"},
                ],
                "explications": [
                    {"expression": 'Danke schön', "sens": 'Merci beaucoup', "note": "Plus chaleureux que « Danke ». À l'écrit formel : Vielen Dank."},
                    {"expression": 'Ihren Nachnamen', "sens": 'votre nom de famille', "note": 'Ihr- est le possessif de vouvoiement ; il prend ici la terminaison -en (accusatif).'},
                    {"expression": 'Perfekt', "sens": 'Parfait', "note": "Très utilisé à l'oral pour valider une réponse ou une action."},
                    {"expression": 'Willkommen', "sens": 'Bienvenue', "note": 'Suivi de in + datif : Willkommen in der Schule.'},
                ],
            },
            {
                "titre": 'Am Telefon — einen Termin machen',
                "presentation": (
                    'Au téléphone, pour prendre rendez-vous dans une école de langues. On ne se voit pas : il faut tout dicter, et demander de répéter sans gêne. Vouvoiement.'
                ),
                "lignes": [
                    {"qui": 'Die Schule', "de": 'Sprachschule Berlin, guten Tag!', "fr": 'École de langues de Berlin, bonjour !'},
                    {"qui": 'Ravaka', "de": 'Guten Tag. Ich möchte einen Termin machen.', "fr": 'Bonjour. Je voudrais prendre rendez-vous.'},
                    {"qui": 'Die Schule', "de": 'Gern. Wie ist Ihr Name?', "fr": 'Avec plaisir. Quel est votre nom ?'},
                    {"qui": 'Ravaka', "de": 'Ravaka Rakoto. R-A-K-O-T-O.', "fr": 'Ravaka Rakoto. R-A-K-O-T-O.'},
                    {"qui": 'Die Schule', "de": 'Danke. Und Ihre Telefonnummer, bitte?', "fr": "Merci. Et votre numéro de téléphone, s'il vous plaît ?"},
                    {"qui": 'Ravaka', "de": 'Null eins sieben sechs, vier fünf sechs sieben.', "fr": '0176, 4567.'},
                    {"qui": 'Die Schule', "de": 'Können Sie das bitte wiederholen?', "fr": "Pouvez-vous répéter, s'il vous plaît ?"},
                    {"qui": 'Ravaka', "de": 'Ja, natürlich: null eins sieben sechs, vier fünf sechs sieben.', "fr": 'Oui, bien sûr : 0176, 4567.'},
                    {"qui": 'Die Schule', "de": 'Danke schön. Der Termin ist am Montag um zehn Uhr.', "fr": 'Merci beaucoup. Le rendez-vous est lundi à dix heures.'},
                    {"qui": 'Ravaka', "de": 'Perfekt. Auf Wiederhören!', "fr": 'Parfait. Au revoir !'},
                ],
                "explications": [
                    {"expression": 'Auf Wiederhören!', "sens": 'Au revoir ! (au téléphone)', "note": "Au téléphone, on n'entend pas la personne : Wiederhören (réentendre) remplace Wiedersehen (revoir)."},
                    {"expression": 'Ich möchte …', "sens": 'Je voudrais …', "note": "Formule de politesse très courante. Toujours suivie d'un nom ou de « gern »."},
                    {"expression": 'um zehn Uhr', "sens": 'à dix heures', "note": 'um + heure, pour un moment précis. À ne pas confondre avec « in einer Stunde » (dans une heure).'},
                ],
            },
        ],
        "resume": (
            "Les nombres de 0 à 12 s'apprennent par cœur : null, eins, zwei, drei, vier, "
            "fünf, sechs, sieben, acht, neun, zehn, elf, zwölf. De 13 à 19, on ajoute "
            "-zehn, avec deux contractions à retenir : sechzehn et siebzehn. 20 = "
            "zwanzig ; au-delà, l'allemand inverse l'unité et la dizaine : einundzwanzig. "
            "Au téléphone, on dit les chiffres un par un. Pour l'e-mail : ät pour @, "
            "Punkt pour le point."
        ),
        "essentiel": [
            "null · eins · zwei · drei · vier · fünf · sechs · sieben · acht · neun · zehn · elf · zwölf",
            "dreizehn … neunzehn — mais sechzehn et siebzehn (contractions).",
            "20 = zwanzig · 21 = einundzwanzig (unité AVANT dizaine).",
            "30 = dreißig — jamais « dreizig ».",
            "@ = ät · . = Punkt · - = Strich",
            "Pour l'âge : Ich bin … Jahre alt (sein, jamais haben).",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c01", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : saluer et se présenter --------------------------------------
_ex("c01-l01-ex01", "c01-l01", "qcm", "decouverte",
    "Choisissez la bonne réponse.",
    [
        {"q": "Il est 8 h du matin, vous entrez dans un café. Vous dites :",
         "choix": ["Gute Nacht!", "Guten Morgen!", "Guten Abend!", "Auf Wiedersehen!"],
         "bonne": 1,
         "explication": "Le matin, c'est Guten Morgen. Gute Nacht sert uniquement avant de dormir."},
        {"q": "Vous partez d'un magasin, le commerçant vous dit :", 
         "choix": ["Auf Wiedersehen!", "Guten Tag!", "Gute Nacht!", "Freut mich!"],
         "bonne": 0,
         "explication": "Pour prendre congé : Auf Wiedersehen (formel) ou Tschüss (familier)."},
        {"q": "« Ich ___ Ravaka. » (je m'appelle Ravaka)",
         "choix": ["bin", "heiße", "ist", "heißt"],
         "bonne": 1,
         "explication": "heißen donne le nom : ich heiße. On n'emploie pas sein ici."},
        {"q": "« Wie ___ du? » (comment t'appelles-tu ?)",
         "choix": ["heiße", "heißt", "heißen", "bin"],
         "bonne": 1,
         "explication": "À la 2e personne du singulier, heißen donne heißt (ß → ss + t)."},
        {"q": "Un adulte inconnu vous aborde. Vous le vouvoierez avec :",
         "choix": ["du", "Sie", "ihr", "er"],
         "bonne": 1,
         "explication": "Sie (majuscule) est le vouvoiement, pour un adulte inconnu ou un supérieur."},
    ])

_ex("c01-l01-ex02", "c01-l01", "complete", "entrainement",
    "Complétez avec la forme correcte du verbe zwischen Klammern.",
    [
        {"q": "Ich ___ aus Madagaskar. (kommen)", "bonne": ["komme"],
         "explication": "1re personne du singulier : kommen → komme (on enlève -en)."},
        {"q": "Du ___ Ravaka? (heißen)", "bonne": ["heißt", "heisst"],
         "explication": "2e personne du singulier : heißen → heißt (ß devient ss, puis -t)."},
        {"q": "Er ___ Student. (sein)", "bonne": ["ist"],
         "explication": "sein à la 3e personne du singulier : ist."},
        {"q": "Sie ___ in Berlin. (wohnen)", "bonne": ["wohnt"],
         "explication": "wohnen à la 3e personne du singulier : wohnt."},
        {"q": "Du ___ Deutsch. (sprechen)", "bonne": ["sprichst"],
         "explication": "sprechen est irrégulier : e → i. Du sprichst."},
        {"q": "Wir ___ aus Antananarivo. (kommen)", "bonne": ["kommen"],
         "explication": "1re personne du pluriel : la terminaison est -en, le radical ne change pas."},
    ])

_ex("c01-l01-ex03", "c01-l01", "ordre", "entrainement",
    "Remettez les mots dans l'ordre pour former une phrase correcte.",
    [
        {"q": "Remettez dans l'ordre : ich / heiße / Ravaka",
         "bonne": ["Ich heiße Ravaka.", "Ich heiße Ravaka"],
         "explication": "Phrase déclarative : sujet + verbe en 2e position + complément."},
        {"q": "Remettez dans l'ordre : bin / aus / Madagaskar / ich",
         "bonne": ["Ich bin aus Madagaskar.", "Ich bin aus Madagaskar"],
         "explication": "Le verbe reste en 2e position ; le sujet passe devant puisqu'on commence par Ich."},
        {"q": "Remettez dans l'ordre : heute / bin / in Berlin / ich",
         "bonne": ["Heute bin ich in Berlin.", "Heute bin ich in Berlin"],
         "explication": "L'adverbe heute commence la phrase ; le verbe reste en position 2 et le sujet passe derrière."},
        {"q": "Remettez dans l'ordre : du / woher / kommst",
         "bonne": ["Woher kommst du?", "Woher kommst du"],
         "explication": "Question en W- : mot interrogatif + verbe + sujet."},
    ])

_ex("c01-l01-ex04", "c01-l01", "vrai_faux", "decouverte",
    "Vrai ou faux ?",
    [
        {"q": "« Guten Abend » s'emploie le matin.", "bonne": False,
         "explication": "Guten Abend est le soir. Le matin, c'est Guten Morgen."},
        {"q": "« Tschüss » est une façon familière de dire au revoir.", "bonne": True,
         "explication": "Oui, entre amis ou entre jeunes. Avec un supérieur : Auf Wiedersehen."},
        {"q": "« Du sprechst Deutsch » est correct.", "bonne": False,
         "explication": "sprechen change de voyelle : du sprichst. « sprechst » n'existe pas."},
        {"q": "Dans « Heute bin ich in Berlin », le verbe est en 2e position.", "bonne": True,
         "explication": "Exactement : heute (1), bin (2), ich (3). C'est l'inversion."},
        {"q": "« Ich komme von Madagaskar » est correct.", "bonne": False,
         "explication": "On dit aus + pays : aus Madagaskar."},
    ])

# --- Leçon 2 : pays et langues ---------------------------------------------
_ex("c01-l02-ex01", "c01-l02", "qcm", "decouverte",
    "Choisissez la préposition ou la forme correcte.",
    [
        {"q": "Ich komme ___ Deutschland.",
         "choix": ["in", "aus", "von", "bei"], "bonne": 1,
         "explication": "aus + pays pour dire l'origine : aus Deutschland."},
        {"q": "Sie wohnt ___ Berlin.",
         "choix": ["aus", "in", "bei", "von"], "bonne": 1,
         "explication": "in + ville pour le lieu d'habitation : in Berlin."},
        {"q": "Er kommt ___ der Schweiz.",
         "choix": ["in", "aus", "von", "zu"], "bonne": 1,
         "explication": "die Schweiz prend un article, donc aus + der = aus der Schweiz."},
        {"q": "Ich spreche ___ Französisch und Deutsch.",
         "choix": ["das", "der", "— (rien)", "die"], "bonne": 2,
         "explication": "Les noms de langues s'emploient sans article."},
        {"q": "___ Sprache sprichst du?",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 2,
         "explication": "Sprache est féminin (die Sprache) : welche Sprache."},
    ])

_ex("c01-l02-ex02", "c01-l02", "appariement", "entrainement",
    "Associez chaque pays à sa langue principale.",
    [
        {"q": "Deutschland", "bonne": ["Deutsch"], "explication": "En Allemagne, on parle allemand : Deutsch."},
        {"q": "Frankreich", "bonne": ["Französisch"], "explication": "En France : Französisch."},
        {"q": "Madagaskar", "bonne": ["Malagasy"], "explication": "À Madagascar, la langue maternelle est le malgache : Malagasy."},
        {"q": "Spanien", "bonne": ["Spanisch"], "explication": "En Espagne : Spanisch."},
        {"q": "Italien", "bonne": ["Italienisch"], "explication": "En Italie : Italienisch."},
    ])

_ex("c01-l02-ex03", "c01-l02", "traduction", "entrainement",
    "Traduisez en allemand.",
    [
        {"q": "Je viens de Madagascar.", "bonne": ["Ich komme aus Madagaskar.", "Ich komme aus Madagaskar"],
         "explication": "aus + pays, verbe kommen à la 1re personne : komme."},
        {"q": "Où habites-tu ?", "bonne": ["Wo wohnst du?", "Wo wohnst du"],
         "explication": "Wo (où, sans mouvement) + verbe + sujet."},
        {"q": "Je parle un peu allemand.", "bonne": ["Ich spreche ein bisschen Deutsch.", "Ich spreche ein bisschen Deutsch"],
         "explication": "ein bisschen en deux mots, et Deutsch sans article."},
        {"q": "Elle vient de Suisse.", "bonne": ["Sie kommt aus der Schweiz.", "Sie kommt aus der Schweiz"],
         "explication": "die Schweiz garde son article : aus der Schweiz."},
    ])

# --- Leçon 3 : nombres, téléphone, e-mail ----------------------------------
_ex("c01-l03-ex01", "c01-l03", "correction", "decouverte",
    "Écrivez le nombre en chiffres.",
    [
        {"q": "sieben", "bonne": ["7"], "explication": "sieben = 7."},
        {"q": "zwölf", "bonne": ["12"], "explication": "zwölf = 12."},
        {"q": "sechzehn", "bonne": ["16"], "explication": "sechzehn = 16 — sechs perd son -s."},
        {"q": "fünfzehn", "bonne": ["15"], "explication": "fünfzehn = 15."},
        {"q": "zwanzig", "bonne": ["20"], "explication": "zwanzig = 20."},
        {"q": "vierzig", "bonne": ["40"], "explication": "vierzig = 40."},
        {"q": "hundert", "bonne": ["100"], "explication": "hundert = 100."},
        {"q": "dreißig", "bonne": ["30"], "explication": "dreißig = 30, avec ß et non -zig."},
    ])

_ex("c01-l03-ex02", "c01-l03", "complete", "entrainement",
    "Écrivez le nombre en toutes lettres.",
    [
        {"q": "13 → ___", "bonne": ["dreizehn"], "explication": "13 = drei + zehn = dreizehn."},
        {"q": "17 → ___", "bonne": ["siebzehn"], "explication": "sieben perd son -en : siebzehn."},
        {"q": "21 → ___", "bonne": ["einundzwanzig"], "explication": "Unité puis dizaine : ein + und + zwanzig."},
        {"q": "30 → ___", "bonne": ["dreißig"], "explication": "30 est irrégulier : dreißig (avec ß)."},
        {"q": "19 → ___", "bonne": ["neunzehn"], "explication": "neun + zehn = neunzehn."},
    ])

_ex("c01-l03-ex03", "c01-l03", "qcm", "consolidation",
    "Dictée de coordonnées : choisissez ce qui correspond.",
    [
        {"q": "On vous dicte : « null eins sieben sechs, vier fünf ». Quel numéro ?",
         "choix": ["0176 54", "0146 45", "0176 45", "017 645"], "bonne": 2,
         "explication": "null=0, eins=1, sieben=7, sechs=6 → 0176 ; vier=4, fünf=5 → 45."},
        {"q": "On vous dicte : « Rakoto Strich Ravaka ät gmail Punkt com ». Qu'est-ce que c'est ?",
         "choix": ["Une adresse postale", "Une adresse e-mail", "Un numéro de téléphone", "Un code postal"],
         "bonne": 1,
         "explication": "ät = @, Punkt = point, Strich = tiret : c'est une adresse e-mail."},
        {"q": "Quel âge a une personne qui dit « Ich bin achtzehn Jahre alt » ?",
         "choix": ["8 ans", "18 ans", "80 ans", "28 ans"], "bonne": 1,
         "explication": "achtzehn = acht + zehn = 18."},
    ])

_ex("c01-l03-ex04", "c01-l03", "dictee", "consolidation",
    "Écoutez le texte et complétez. (Audio à venir : lisez le texte fourni.)",
    [
        {"q": "Texte : « Ich heiße Ravaka. Meine Telefonnummer ist null eins sieben sechs, "
              "acht vier, drei zwei. » Quel est le numéro ?",
         "bonne": ["01768432"], "explication": "0-1-7-6 / 8-4 / 3-2 → 01768432."},
        {"q": "Même texte : quel est le prénom ?", "bonne": ["Ravaka", "ravaka"],
         "explication": "La phrase « Ich heiße Ravaka » donne le prénom."},
    ])

# --- Leçon 1 bis : le Befinden --------------------------------------------
_ex("c01-l01-ex05", "c01-l01", "qcm", "decouverte",
    "Choisissez la bonne réponse à la question posée.",
    [
        {"q": "« Wie geht's? » — quelle réponse est correcte ?",
         "choix": ["Ich bin gut.", "Danke, gut. Und dir?", "Ich heiße gut.", "Ja, danke."],
         "bonne": 1,
         "explication": "On répond brièvement puis on renvoie la question : Danke, gut. Und dir?"},
        {"q": "Vouvoiement : comment demander « comment allez-vous ? »",
         "choix": ["Wie geht's dir?", "Wie geht es Ihnen?", "Wie geht es dich?", "Wie bist du?"],
         "bonne": 1,
         "explication": "Wie geht es Ihnen? — Ihnen est le datif de politesse."},
        {"q": "Quelle réponse signifie « comme ci comme ça » ?",
         "choix": ["Sehr gut.", "Es geht so.", "Nicht schlecht!", "Danke, gut."],
         "bonne": 1,
         "explication": "Es geht so. = comme ci comme ça."},
        {"q": "Quelle formule ne sert PAS à saluer ?",
         "choix": ["Guten Morgen!", "Guten Tag!", "Gute Nacht!", "Guten Abend!"],
         "bonne": 2,
         "explication": "Gute Nacht ne sert qu'au moment d'aller se coucher, jamais pour saluer."},
        {"q": "On vous présente quelqu'un. Que dites-vous ?",
         "choix": ["Freut mich!", "Gute Besserung!", "Viel Glück!", "Bis später!"], "bonne": 0,
         "explication": "Freut mich! = enchanté(e) !"},
    ])

_ex("c01-l01-ex06", "c01-l01", "complete", "entrainement",
    "Complétez le dialogue.",
    [
        {"q": "« Guten Tag! Wie geht es ___ ? » (vouvoiement)", "bonne": ["Ihnen"],
         "explication": "gefallen/gehen + datif : Wie geht es Ihnen?"},
        {"q": "« Danke, gut. Und ___ ? » (tutoiement)", "bonne": ["dir"],
         "explication": "Und dir? — datif de du."},
        {"q": "« Es geht __ , danke. » (comme ci comme ça)", "bonne": ["so"],
         "explication": "Es geht so. = comme ci comme ça."},
        {"q": "« ___ mich, ich bin Lena! » (enchanté(e))", "bonne": ["Freut"],
         "explication": "Freut mich! = enchanté(e) !"},
        {"q": "« Bis ___ , Jonas! » (à bientôt)", "bonne": ["bald"],
         "explication": "Bis bald! = à bientôt !"},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c01-exam", "c01-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 1 — toutes les leçons.",
    [
        {"q": "Vous rencontrez votre nouvelle voisine l'après-midi. Vous dites :",
         "choix": ["Gute Nacht!", "Guten Morgen!", "Guten Tag!", "Tschüss!"], "bonne": 2,
         "explication": "Guten Tag couvre la journée."},
        {"q": "« ___ heißt du? »",
         "choix": ["Wer", "Wie", "Wo", "Was"], "bonne": 1,
         "explication": "Wie heißt du ? — comment t'appelles-tu ?"},
        {"q": "« Ich ___ aus Madagaskar. »",
         "choix": ["bin", "komme", "kommt", "kommst"], "bonne": 1,
         "explication": "kommen à la 1re personne : komme."},
        {"q": "« Woher ___ du? »",
         "choix": ["kommst", "komme", "kommt", "bin"], "bonne": 0,
         "explication": "2e personne du singulier de kommen : kommst."},
        {"q": "Quel pays prend un article défini ?",
         "choix": ["Deutschland", "Frankreich", "die Schweiz", "Österreich"], "bonne": 2,
         "explication": "La Suisse, la Turquie et les USA prennent un article : die Schweiz."},
        {"q": "Comment dit-on « 16 » ?",
         "choix": ["sechszehn", "sechzehn", "sechzig", "siebzehn"], "bonne": 1,
         "explication": "sechzehn — le -s de sechs disparaît."},
        {"q": "Comment dit-on « 30 » ?",
         "choix": ["dreizig", "dreißig", "dreizehn", "dreiziger"], "bonne": 1,
         "explication": "dreißig, avec ß."},
        {"q": "« Du ___ Deutsch und Englisch. » (sprechen)",
         "choix": ["sprechst", "sprichst", "spricht", "sprechen"], "bonne": 1,
         "explication": "e → i : du sprichst."},
        {"q": "Remettez dans l'ordre : in Berlin / wohne / ich",
         "bonne": ["Ich wohne in Berlin.", "Ich wohne in Berlin"],
         "explication": "Sujet + verbe en position 2 + complément."},
        {"q": "Traduisez : « Je m'appelle Ravaka. »",
         "bonne": ["Ich heiße Ravaka.", "Ich heiße Ravaka"],
         "explication": "heißen à la 1re personne : heiße."},
        {"q": "Traduisez : « D'où viens-tu ? »",
         "bonne": ["Woher kommst du?", "Woher kommst du"],
         "explication": "Woher + verbe + sujet."},
        {"q": "Que dit-on pour prendre congé d'un professeur ?",
         "choix": ["Tschüss", "Auf Wiedersehen", "Gute Nacht", "Freut mich"], "bonne": 1,
         "explication": "Avec un professeur, on vouvoie et on emploie Auf Wiedersehen."},
    ])

MODULE = [{
    "cle": "c01",
    "numero": 1,
    "genre": "chapitre",
    "titre_de": "Guten Tag!",
    "titre_fr": "Bonjour !",
    "resume_fr": ("Saluer, se présenter, demander le nom, dire d'où l'on vient et ce "
                  "que l'on parle. Compter de 0 à 20, épeler, donner son téléphone et "
                  "son adresse e-mail."),
    "objectifs": [
        "Saluer et prendre congé selon le moment et le registre.",
        "Se présenter et présenter une autre personne.",
        "Demander comment va quelqu'un.",
        "Compter de 0 à 20 et donner un numéro de téléphone.",
        "Épeler un nom et donner une adresse e-mail.",
        "Parler des pays et des langues.",
    ],
    "grammaire": "Pronoms personnels\nsein, heißen, kommen, wohnen, sprechen\nQuestions en W-\nPhrase déclarative : verbe en position 2",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
