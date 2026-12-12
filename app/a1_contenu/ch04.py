# -*- coding: utf-8 -*-
"""Chapitre 4 — Guten Appetit!

Manger et boire, commander au restaurant, faire les courses, l'accusatif, le
pluriel des noms, les verbes mögen/essen/trinken, la négation.

**Contenu original.** La progression suit celle du chapitre 4 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c04-l01",
        "ordre": 1,
        "minutes": 30,
        "titre_de": "Was isst du gern? — Essen und Trinken",
        "titre_fr": "Qu'est-ce que tu aimes manger ? — Manger et boire",
        "objectifs": [
            "Nommer les aliments et les boissons du quotidien.",
            "Dire ce que l'on aime et ce que l'on n'aime pas manger.",
            "Employer l'accusatif après essen, trinken, mögen.",
            "Comprendre un menu simple et un petit-déjeuner allemand.",
        ],
        "intro": (
            "Manger est un sujet allemand par excellence : le petit-déjeuner "
            "copieux, le repas chaud de midi, le Brot du soir. Et c'est aussi le "
            "terrain de la première grande règle de cas : **l'accusatif**. Cette "
            "leçon donne les aliments, les boissons et la marque de l'accusatif — "
            "ce petit -en qui change **der** en **den** et **ein** en **einen**."
        ),
        "explication": [
            {
                "titre": "1. L'accusatif — la marque du complément d'objet",
                "texte": (
                    "Quand un nom est **complément d'objet direct** (COD), il passe à "
                    "l'accusatif. Seul le **masculin** change :\n\n"
                    "| Genre | Nominatif (sujet) | Accusatif (COD) |\n|---|---|---|\n"
                    "| masculin | **der / ein** Apfel | **den / einen** Apfel |\n"
                    "| féminin | die / eine Suppe | die / eine Suppe |\n"
                    "| neutre | das / ein Brot | das / ein Brot |\n"
                    "| pluriel | die / — Äpfel | die / — Äpfel |\n\n"
                    "Exemples :\n"
                    "- *Der Apfel ist rot.* (sujet, nominatif)\n"
                    "- *Ich esse **den** Apfel.* (COD, accusatif)\n"
                    "- *Ich esse **einen** Apfel.*\n\n"
                    "Les verbes qui entraînent l'accusatif sont nombreux : essen, "
                    "trinken, kaufen, nehmen, möchten, haben, sehen."
                ),
            },
            {
                "titre": "2. Les aliments de base",
                "texte": (
                    "| Allemand | Français | Genre |\n|---|---|---|\n"
                    "| **das Brot, -e** | le pain | neutre |\n"
                    "| **das Brötchen, -** | le petit pain | neutre |\n"
                    "| **die Butter** | le beurre | féminin |\n"
                    "| **der Käse, -** | le fromage | masculin |\n"
                    "| **die Wurst, -̈e** | la saucisse | féminin |\n"
                    "| **das Fleisch** | la viande | neutre |\n"
                    "| **der Fisch, -e** | le poisson | masculin |\n"
                    "| **das Ei, -er** | l'œuf | neutre |\n"
                    "| **der Apfel, -̈** | la pomme | masculin |\n"
                    "| **die Kartoffel, -n** | la pomme de terre | féminin |\n"
                    "| **das Gemüse** | les légumes | neutre |\n"
                    "| **der Reis** | le riz | masculin |\n\n"
                    "Attention aux pluriels irréguliers : **der Apfel → die Äpfel**, "
                    "**das Ei → die Eier**, **das Brot → die Brote**."
                ),
            },
            {
                "titre": "3. Les boissons et les repas",
                "texte": (
                    "**Boissons :** das Wasser (l'eau), der Kaffee (le café), der Tee "
                    "(le thé), die Milch (le lait), der Saft (le jus), das Bier (la "
                    "bière), der Wein (le vin).\n\n"
                    "**Les repas de la journée :**\n"
                    "- **das Frühstück** — le petit-déjeuner (7 h - 9 h)\n"
                    "- **das Mittagessen** — le déjeuner (12 h - 13 h)\n"
                    "- **das Abendessen** — le dîner (18 h - 20 h)\n\n"
                    "En Allemagne, le repas chaud se prend souvent à midi. Le soir, "
                    "on mange froid : **Abendbrot** — du pain, du fromage, de la "
                    "charcuterie. C'est une habitude qui surprend, et qui s'explique."
                ),
            },
            {
                "titre": "4. essen, trinken, mögen — trois verbes à connaître",
                "texte": (
                    "**essen** (manger) — irrégulier : ich esse, du **isst**, er "
                    "**isst**, wir essen, ihr esst, sie essen.\n"
                    "**trinken** (boire) — régulier : ich trinke, du trinkst, er trinkt.\n"
                    "**mögen** (aimer) — irrégulier : ich **mag**, du **magst**, er "
                    "**mag**, wir mögen, ihr mögt, sie mögen.\n\n"
                    "Pour nuancer : **gern** (volontiers), **nicht gern** (pas "
                    "volontiers), **sehr gern** (beaucoup).\n\n"
                    "- *Ich esse gern Fisch.* — J'aime le poisson.\n"
                    "- *Ich trinke nicht gern Kaffee.* — Je n'aime pas le café.\n"
                    "- *Ich mag keinen Kaffee.* — Je n'aime pas le café (le nom est nié)."
                ),
            },
            {
                "titre": "5. Le petit-déjeuner allemand",
                "texte": (
                    "Un petit-déjeuner allemand complet comprend :\n\n"
                    "- **Brötchen** (petits pains) ou **Brot**\n"
                    "- **Butter** et **Marmelade** (confiture)\n"
                    "- **Käse**, **Wurst**, parfois un **Ei**\n"
                    "- **Kaffee** ou **Tee**, parfois un **Saft**\n"
                    "- **Müsli** avec **Milch** ou **Joghurt**\n\n"
                    "Phrases utiles :\n"
                    "- *Ich möchte ein Brötchen mit Käse.* — Je voudrais un petit pain au fromage.\n"
                    "- *Guten Appetit!* — Bon appétit !\n"
                    "- *Das schmeckt gut!* — C'est bon ! (litt. ça a bon goût)"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — nourriture",
            "points": [
                {"son": "ei", "explication": "« aï ».",
                 "exemples": ["Fleisch → flaïch", "Wein → vaïn", "Ei → aï"]},
                {"son": "ie", "explication": "« i » long.",
                 "exemples": ["Bier → bir", "die → dii", "Müsli → MÜS-li"]},
                {"son": "ß", "explication": "« s » dur et long.",
                 "exemples": ["süß → züs", "Gemüse → gué-MÜ-ze", "heißen → HAÏ-sseune"]},
                {"son": "ä", "explication": "« è » ouvert.",
                 "exemples": ["Käse → KÈ-ze", "Äpfel → ÈP-fel", "Mädchen → MÈD-chen"]},
                {"son": "sch", "explication": "« ch » de « chat ».",
                 "exemples": ["Fisch → fich", "schmeckt → chmèkt", "Schokolade → cho-ko-LA-de"]},
                {"son": "sp au début", "explication": "« chp ».",
                 "exemples": ["Speisekarte → CHPAÏ-ze-kar-te", "spät → chpète", "Sport → CHPORT"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — aliments et boissons",
            "entrees": [
                {"de": "das Brot, -e", "fr": "le pain",
                 "exemple": "Ich esse Brot zum Frühstück.", "exemple_fr": "Je mange du pain au petit-déjeuner."},
                {"de": "das Brötchen, -", "fr": "le petit pain",
                 "exemple": "Ein Brötchen mit Käse, bitte.", "exemple_fr": "Un petit pain au fromage, s'il vous plaît."},
                {"de": "der Käse, -", "fr": "le fromage",
                 "exemple": "Ich mag Käse sehr.", "exemple_fr": "J'aime beaucoup le fromage."},
                {"de": "die Butter", "fr": "le beurre",
                 "exemple": "Die Butter ist im Kühlschrank.", "exemple_fr": "Le beurre est dans le frigo."},
                {"de": "das Fleisch", "fr": "la viande",
                 "exemple": "Ich esse kein Fleisch.", "exemple_fr": "Je ne mange pas de viande."},
                {"de": "der Fisch, -e", "fr": "le poisson",
                 "exemple": "Fisch schmeckt gut.", "exemple_fr": "Le poisson est bon."},
                {"de": "das Ei, -er", "fr": "l'œuf",
                 "exemple": "Ich möchte ein Ei.", "exemple_fr": "Je voudrais un œuf."},
                {"de": "der Apfel, -̈", "fr": "la pomme",
                 "exemple": "Ich esse einen Apfel.", "exemple_fr": "Je mange une pomme."},
                {"de": "die Kartoffel, -n", "fr": "la pomme de terre",
                 "exemple": "Kartoffeln sind billig.", "exemple_fr": "Les pommes de terre sont bon marché."},
                {"de": "das Gemüse", "fr": "les légumes",
                 "exemple": "Ich kaufe Gemüse auf dem Markt.", "exemple_fr": "J'achète des légumes au marché."},
                {"de": "der Reis", "fr": "le riz",
                 "exemple": "Reis mit Gemüse, bitte.", "exemple_fr": "Du riz aux légumes, s'il vous plaît."},
                {"de": "das Wasser", "fr": "l'eau",
                 "exemple": "Ein Glas Wasser, bitte.", "exemple_fr": "Un verre d'eau, s'il vous plaît."},
                {"de": "der Kaffee", "fr": "le café",
                 "exemple": "Ich trinke morgens Kaffee.", "exemple_fr": "Je bois du café le matin."},
                {"de": "der Tee", "fr": "le thé",
                 "exemple": "Möchtest du einen Tee?", "exemple_fr": "Voudrais-tu un thé ?"},
                {"de": "die Milch", "fr": "le lait",
                 "exemple": "Ich trinke Milch.", "exemple_fr": "Je bois du lait."},
                {"de": "der Saft, -̈e", "fr": "le jus",
                 "exemple": "Ein Glas Saft, bitte.", "exemple_fr": "Un verre de jus, s'il vous plaît."},
                {"de": "das Frühstück", "fr": "le petit-déjeuner",
                 "exemple": "Was isst du zum Frühstück?", "exemple_fr": "Que manges-tu au petit-déjeuner ?"},
                {"de": "das Mittagessen", "fr": "le déjeuner",
                 "exemple": "Zum Mittagessen esse ich warm.", "exemple_fr": "Au déjeuner, je mange chaud."},
                {"de": "das Abendessen", "fr": "le dîner",
                 "exemple": "Das Abendessen ist um sieben.", "exemple_fr": "Le dîner est à sept heures."},
                {"de": "essen (isst)", "fr": "manger",
                 "exemple": "Ich esse gern Fisch.", "exemple_fr": "J'aime le poisson."},
                {"de": "trinken (trinkt)", "fr": "boire",
                 "exemple": "Ich trinke viel Wasser.", "exemple_fr": "Je bois beaucoup d'eau."},
                {"de": "schmecken (schmeckt)", "fr": "avoir bon goût, plaire",
                 "exemple": "Das schmeckt sehr gut!", "exemple_fr": "C'est très bon !"},
            ],
        },
        "erreurs": [
            {"faux": "Ich esse ein Apfel.", "juste": "Ich esse einen Apfel.",
             "pourquoi": "Apfel est masculin et complément d'objet direct : l'accusatif exige einen."},
            {"faux": "Ich trinke gern Kaffee gern.", "juste": "Ich trinke gern Kaffee.",
             "pourquoi": "gern ne se répète pas dans la même phrase."},
            {"faux": "Ich mag nicht Kaffee.", "juste": "Ich mag keinen Kaffee.",
             "pourquoi": "Devant un nom, la négation est kein : keinen Kaffee (masculin accusatif)."},
            {"faux": "Ich esse gern die Fisch.", "juste": "Ich esse gern Fisch.",
             "pourquoi": "Quand on parle d'une catégorie en général, le nom s'emploie sans article. « die Fisch » est en plus faux au genre : der Fisch."},
        ],
        "dialogue": {
            "titre": "Zum Frühstück in der Pension",
            "presentation": ("Petit-déjeuner dans une pension à Hambourg. La propriétaire "
                             "propose à manger ; une voyageuse répond. Vouvoiement."),
            "lignes": [
                {"qui": "Frau Krüger", "de": "Guten Morgen! Möchten Sie frühstücken?",
                 "fr": "Bonjour ! Souhaitez-vous prendre le petit-déjeuner ?"},
                {"qui": "Ravaka", "de": "Ja, gern. Was gibt es zum Frühstück?",
                 "fr": "Oui, volontiers. Qu'y a-t-il au petit-déjeuner ?"},
                {"qui": "Frau Krüger", "de": "Brötchen, Brot, Käse, Wurst, Marmelade und Eier.",
                 "fr": "Des petits pains, du pain, du fromage, de la charcuterie, "
                       "de la confiture et des œufs."},
                {"qui": "Ravaka", "de": "Ich möchte ein Brötchen mit Käse, bitte.",
                 "fr": "Je voudrais un petit pain au fromage, s'il vous plaît."},
                {"qui": "Frau Krüger", "de": "Und was möchten Sie trinken?",
                 "fr": "Et que souhaitez-vous boire ?"},
                {"qui": "Ravaka", "de": "Einen Kaffee, bitte. Ich trinke jeden Morgen Kaffee.",
                 "fr": "Un café, s'il vous plaît. Je bois du café chaque matin."},
                {"qui": "Frau Krüger", "de": "Mit Milch und Zucker?",
                 "fr": "Avec du lait et du sucre ?"},
                {"qui": "Ravaka", "de": "Nur mit Milch, danke. Der Kaffee riecht sehr gut!",
                 "fr": "Seulement avec du lait, merci. Le café sent très bon !"},
                {"qui": "Frau Krüger", "de": "Guten Appetit!",
                 "fr": "Bon appétit !"},
            ],
            "explications": [
                {"expression": "Was gibt es …?", "sens": "Qu'y a-t-il … ?",
                 "note": "es gibt à la forme interrogative. Très utile pour demander le "
                         "menu ou le programme."},
                {"expression": "zum Frühstück", "sens": "au petit-déjeuner",
                 "note": "zu + dem = zum. « Zum Mittagessen », « zum Abendessen » : "
                         "même structure."},
                {"expression": "Guten Appetit!", "sens": "Bon appétit !",
                 "note": "Se dit avant le repas par tous les convives, y compris au "
                         "restaurant, à la personne qui apporte les plats."},
                {"expression": "Nur mit Milch", "sens": "Seulement avec du lait",
                 "note": "nur = seulement. Se place avant l'élément qu'il limite."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Zum Frühstück in der Pension',
                "presentation": (
                    'Petit-déjeuner dans une pension à Hambourg. La propriétaire propose à manger ; une voyageuse répond. Vouvoiement.'
                ),
                "lignes": [
                    {"qui": 'Frau Krüger', "de": 'Guten Morgen! Möchten Sie frühstücken?', "fr": 'Bonjour ! Souhaitez-vous prendre le petit-déjeuner ?'},
                    {"qui": 'Ravaka', "de": 'Ja, gern. Was gibt es zum Frühstück?', "fr": "Oui, volontiers. Qu'y a-t-il au petit-déjeuner ?"},
                    {"qui": 'Frau Krüger', "de": 'Brötchen, Brot, Käse, Wurst, Marmelade und Eier.', "fr": 'Des petits pains, du pain, du fromage, de la charcuterie, de la confiture et des œufs.'},
                    {"qui": 'Ravaka', "de": 'Ich möchte ein Brötchen mit Käse, bitte.', "fr": "Je voudrais un petit pain au fromage, s'il vous plaît."},
                    {"qui": 'Frau Krüger', "de": 'Und was möchten Sie trinken?', "fr": 'Et que souhaitez-vous boire ?'},
                    {"qui": 'Ravaka', "de": 'Einen Kaffee, bitte. Ich trinke jeden Morgen Kaffee.', "fr": "Un café, s'il vous plaît. Je bois du café chaque matin."},
                    {"qui": 'Frau Krüger', "de": 'Mit Milch und Zucker?', "fr": 'Avec du lait et du sucre ?'},
                    {"qui": 'Ravaka', "de": 'Nur mit Milch, danke. Der Kaffee riecht sehr gut!', "fr": 'Seulement avec du lait, merci. Le café sent très bon !'},
                    {"qui": 'Frau Krüger', "de": 'Guten Appetit!', "fr": 'Bon appétit !'},
                ],
                "explications": [
                    {"expression": 'Was gibt es …?', "sens": "Qu'y a-t-il … ?", "note": 'es gibt à la forme interrogative. Très utile pour demander le menu ou le programme.'},
                    {"expression": 'zum Frühstück', "sens": 'au petit-déjeuner', "note": 'zu + dem = zum. « Zum Mittagessen », « zum Abendessen » : même structure.'},
                    {"expression": 'Guten Appetit!', "sens": 'Bon appétit !', "note": 'Se dit avant le repas par tous les convives, y compris au restaurant, à la personne qui apporte les plats.'},
                    {"expression": 'Nur mit Milch', "sens": 'Seulement avec du lait', "note": "nur = seulement. Se place avant l'élément qu'il limite."},
                ],
            },
            {
                "titre": 'In der Mensa der Universität',
                "presentation": (
                    'À la cantine universitaire de Bonn, deux étudiants commentent le menu. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Jonas', "de": 'Was gibt es heute?', "fr": "Qu'est-ce qu'il y a aujourd'hui ?"},
                    {"qui": 'Tovo', "de": 'Fisch mit Kartoffeln oder Nudeln mit Gemüse.', "fr": 'Du poisson avec des pommes de terre, ou des pâtes aux légumes.'},
                    {"qui": 'Jonas', "de": 'Ich nehme den Fisch. Und du?', "fr": 'Je prends le poisson. Et toi ?'},
                    {"qui": 'Tovo', "de": 'Ich esse kein Fleisch und keinen Fisch. Ich nehme die Nudeln.', "fr": 'Je ne mange ni viande ni poisson. Je prends les pâtes.'},
                    {"qui": 'Jonas', "de": 'Bist du Vegetarier?', "fr": 'Tu es végétarien ?'},
                    {"qui": 'Tovo', "de": 'Ja, seit zwei Jahren. Das Essen hier ist übrigens ganz gut.', "fr": "Oui, depuis deux ans. La nourriture ici est d'ailleurs tout à fait bonne."},
                    {"qui": 'Jonas', "de": 'Magst du auch keinen Kaffee?', "fr": "Tu n'aimes pas le café non plus ?"},
                    {"qui": 'Tovo', "de": 'Doch, ich trinke sehr gern Kaffee. Nur keinen Zucker!', "fr": "Si, j'aime beaucoup le café. Mais pas de sucre !"},
                ],
                "explications": [
                    {"expression": 'seit zwei Jahren', "sens": 'depuis deux ans', "note": 'seit + datif, pour une durée qui continue. « Jahren » est le pluriel datif de Jahr.'},
                    {"expression": 'übrigens', "sens": "d'ailleurs, au fait", "note": "Petit mot de transition très fréquent à l'oral."},
                    {"expression": 'Doch', "sens": 'Si !', "note": "Ici, doch contredit une question négative : « Tu n'aimes pas le café ? » → « Si ! »"},
                ],
            },
        ],
        "resume": (
            "Le complément d'objet direct se met à l'accusatif : seul le masculin "
            "change (der → den, ein → einen). Les aliments s'apprennent avec leur "
            "article et leur pluriel : der Apfel → die Äpfel, das Ei → die Eier. "
            "essen est irrégulier (du isst, er isst), trinken est régulier, mögen "
            "donne mag. Pour nuancer le goût : gern, nicht gern, sehr gern. Pour "
            "nier un nom : kein, keine, keinen — jamais nicht."
        ),
        "essentiel": [
            "Accusatif : seul le masculin change — der Apfel → den Apfel / einen Apfel",
            "essen : du isst, er isst · trinken : régulier · mögen : ich mag",
            "Ich esse gern … · Ich trinke nicht gern … · Ich mag keinen …",
            "das Frühstück · das Mittagessen · das Abendessen",
            "Guten Appetit! · Das schmeckt gut!",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c04-l02",
        "ordre": 2,
        "minutes": 32,
        "titre_de": "Im Restaurant — bestellen und bezahlen",
        "titre_fr": "Au restaurant — commander et payer",
        "objectifs": [
            "Lire un menu allemand et comprendre les catégories.",
            "Commander un plat et une boisson.",
            "Demander l'addition, payer et laisser un pourboire.",
            "Employer l'accusatif avec les articles définis et indéfinis.",
        ],
        "intro": (
            "Au restaurant, trois moments comptent : commander, vérifier, payer. "
            "Chacun a ses formules — et l'une d'elles surprend les francophones : "
            "le pourboire ne se laisse pas sur la table, il se dit **au serveur** au "
            "moment de payer. Cette leçon donne les phrases exactes, du menu à "
            "l'addition."
        ),
        "explication": [
            {
                "titre": "1. Lire un menu allemand",
                "texte": (
                    "Les catégories d'une **Speisekarte** :\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Vorspeise** | l'entrée |\n"
                    "| **die Suppe** | la soupe |\n"
                    "| **das Hauptgericht** | le plat principal |\n"
                    "| **die Beilage** | l'accompagnement |\n"
                    "| **der Nachtisch / das Dessert** | le dessert |\n"
                    "| **das Getränk** | la boisson |\n\n"
                    "Sur un menu, on trouve aussi : **empfehlung des Hauses** "
                    "(spécialité de la maison), **vegetarisch** (végétarien), "
                    "**scharf** (épicé), **mit Salat** (avec salade).\n\n"
                    "En Allemagne, l'eau du robinet n'est pas servie d'office : on "
                    "commande **ein Wasser** et on paie la bouteille."
                ),
            },
            {
                "titre": "2. Commander — les formules",
                "texte": (
                    "- **Ich möchte …, bitte.** — Je voudrais …, s'il vous plaît.\n"
                    "- **Ich nehme …** — Je prends …\n"
                    "- **Für mich …, bitte.** — Pour moi …, s'il vous plaît.\n"
                    "- **Was empfehlen Sie?** — Que recommandez-vous ?\n"
                    "- **Was ist die Spezialität des Hauses?** — Quelle est la spécialité de la maison ?\n\n"
                    "Les plats commandés sont à l'**accusatif** :\n"
                    "- *Ich nehme **den** Fisch.* (der Fisch → den)\n"
                    "- *Ich nehme **die** Suppe.* (die reste die)\n"
                    "- *Ich nehme **das** Schnitzel.* (das reste das)\n"
                    "- *Ich nehme **einen** Salat.* (ein → einen)"
                ),
            },
            {
                "titre": "3. Payer et le pourboire",
                "texte": (
                    "Deux phrases pour demander l'addition :\n"
                    "- **Die Rechnung, bitte!** (standard)\n"
                    "- **Zahlen, bitte!** (plus direct, courant)\n\n"
                    "Le serveur demande : **Zusammen oder getrennt?** (ensemble ou "
                    "séparément ?)\n\n"
                    "**Le pourboire allemand** ne se laisse pas sur la table : on "
                    "l'annonce en payant, en arrondissant le montant. Si l'addition "
                    "est de 12,50 €, on dit :\n"
                    "- *Dreizehn, bitte.* — Treize, s'il vous plaît. (on arrondit)\n"
                    "- *Stimmt so.* — C'est bon comme ça. (gardez la monnaie)\n\n"
                    "Environ 5 à 10 % suffisent. Laisser des pièces sur la table "
                    "surprend : cela se pratique peu en Allemagne."
                ),
            },
            {
                "titre": "4. Les verbes de modalité au restaurant",
                "texte": (
                    "Trois verbes reviennent à chaque commande, et **chacun envoie "
                    "l'infinitif à la fin** :\n\n"
                    "- **möchten** : *Ich möchte einen Kaffee **bestellen**.*\n"
                    "- **wollen** : *Ich will die Rechnung **bezahlen**.*\n"
                    "- **können** : *Können Sie mir das **empfehlen**?*\n\n"
                    "Attention à la nuance : **wollen** est direct, presque brusque "
                    "avec un inconnu. Préférer **möchten**, plus poli.\n\n"
                    "- *Ich möchte zahlen.* (poli) · *Ich will zahlen.* (plus sec)"
                ),
            },
            {
                "titre": "5. Goûts et reproches",
                "texte": (
                    "Pour dire ce qu'on pense du plat :\n\n"
                    "- **Das schmeckt sehr gut!** — C'est très bon !\n"
                    "- **Das ist lecker!** — C'est délicieux ! (familier)\n"
                    "- **Es ist ein bisschen salzig.** — C'est un peu salé.\n"
                    "- **Könnten Sie mir noch etwas Wasser bringen?** — Pourriez-vous "
                    "m'apporter encore un peu d'eau ?\n\n"
                    "**Könnten** (pourrais) est le conditionnel de politesse : il rend "
                    "une demande presque toujours acceptable. C'est l'arme secrète de "
                    "l'étranger poliment exigeant."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — au restaurant",
            "points": [
                {"son": "r initial", "explication": "Un r raclé dans la gorge, jamais "
                                                    "roulé comme en espagnol.",
                 "exemples": ["Rechnung → RÈCH-noung", "Restaurant → rès-too-RANT", "rot → rot"]},
                {"son": "ch après e/i", "explication": "Chuintement fin.",
                 "exemples": ["Rechnung → RÈCH-noung", "ich → ih-ch", "Küche → KÜ-che"]},
                {"son": "-ung final", "explication": "Le -ung se prononce « oung », "
                                                     "comme « oung » de « young ».",
                 "exemples": ["Rechnung → RÈCH-noung", "Bestellung → bé-CHTÈ-loung", "Wohnung → VO-noung"]},
                {"son": "Schn-", "explication": "« chn ».",
                 "exemples": ["Schnitzel → CHNIT-zel", "Schnaps → chnaps", "schön → cheune"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["Küche → KÜ-che", "für → für", "möchten → MÖCH-ten"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — au restaurant",
            "entrees": [
                {"de": "das Restaurant, -s", "fr": "le restaurant",
                 "exemple": "Das Restaurant ist heute geöffnet.", "exemple_fr": "Le restaurant est ouvert aujourd'hui."},
                {"de": "die Speisekarte, -n", "fr": "le menu, la carte",
                 "exemple": "Die Speisekarte, bitte.", "exemple_fr": "La carte, s'il vous plaît."},
                {"de": "die Vorspeise, -n", "fr": "l'entrée",
                 "exemple": "Ich nehme eine Suppe als Vorspeise.", "exemple_fr": "Je prends une soupe en entrée."},
                {"de": "das Hauptgericht, -e", "fr": "le plat principal",
                 "exemple": "Was ist das Hauptgericht heute?", "exemple_fr": "Quel est le plat du jour ?"},
                {"de": "die Beilage, -n", "fr": "l'accompagnement",
                 "exemple": "Mit Salat als Beilage.", "exemple_fr": "Avec une salade en accompagnement."},
                {"de": "der Nachtisch, -e", "fr": "le dessert",
                 "exemple": "Möchten Sie einen Nachtisch?", "exemple_fr": "Souhaitez-vous un dessert ?"},
                {"de": "das Getränk, -e", "fr": "la boisson",
                 "exemple": "Welche Getränke haben Sie?", "exemple_fr": "Quelles boissons avez-vous ?"},
                {"de": "bestellen (bestellt)", "fr": "commander",
                 "exemple": "Ich möchte bestellen.", "exemple_fr": "Je voudrais commander."},
                {"de": "die Rechnung, -en", "fr": "l'addition",
                 "exemple": "Die Rechnung, bitte!", "exemple_fr": "L'addition, s'il vous plaît !"},
                {"de": "bezahlen (bezahlt)", "fr": "payer",
                 "exemple": "Ich möchte bezahlen.", "exemple_fr": "Je voudrais payer."},
                {"de": "zusammen / getrennt", "fr": "ensemble / séparément",
                 "exemple": "Zusammen oder getrennt?", "exemple_fr": "Ensemble ou séparément ?"},
                {"de": "das Trinkgeld, -er", "fr": "le pourboire",
                 "exemple": "Das Trinkgeld ist fünf Prozent.", "exemple_fr": "Le pourboire est de cinq pour cent."},
                {"de": "der Kellner, - / die Kellnerin, -nen", "fr": "le serveur / la serveuse",
                 "exemple": "Der Kellner kommt gleich.", "exemple_fr": "Le serveur arrive tout de suite."},
                {"de": "lecker", "fr": "délicieux",
                 "exemple": "Das Essen ist lecker!", "exemple_fr": "Le repas est délicieux !"},
                {"de": "salzig / süß / scharf", "fr": "salé / sucré / épicé",
                 "exemple": "Die Suppe ist ein bisschen salzig.", "exemple_fr": "La soupe est un peu salée."},
                {"de": "empfehlen (empfiehlt)", "fr": "recommander",
                 "exemple": "Was empfehlen Sie?", "exemple_fr": "Que recommandez-vous ?"},
                {"de": "die Rechnung stimmt", "fr": "l'addition est juste",
                 "exemple": "Stimmt so!", "exemple_fr": "C'est bon comme ça ! (gardez la monnaie)"},
                {"de": "der Tisch, -e", "fr": "la table",
                 "exemple": "Ein Tisch für zwei, bitte.", "exemple_fr": "Une table pour deux, s'il vous plaît."},
                {"de": "reservieren (reserviert)", "fr": "réserver",
                 "exemple": "Ich möchte einen Tisch reservieren.", "exemple_fr": "Je voudrais réserver une table."},
                {"de": 'der Ober, -', "fr": 'le serveur (vieilli)',
                 "exemple": "Herr Ober, die Rechnung, bitte!", "exemple_fr": "Garçon, l'addition s'il vous plaît !"},
            ],
        },
        "erreurs": [
            {"faux": "Ich nehme der Fisch.", "juste": "Ich nehme den Fisch.",
             "pourquoi": "Le plat commandé est un COD : l'accusatif masculin donne den Fisch."},
            {"faux": "Ich will zahlen, bitte.", "juste": "Ich möchte zahlen, bitte.",
             "pourquoi": "wollen est direct et peut paraître sec avec un inconnu. möchten est la forme polie."},
            {"faux": "Die Rechnung, s'il vous plaît.", "juste": "Die Rechnung, bitte!",
             "pourquoi": "bitte est le mot de politesse allemand, il ne se traduit pas mot à mot par « s'il vous plaît »."},
            {"faux": "Ich bezahle die Rechnung mit Trinkgeld.", "juste": "Ich gebe fünf Prozent Trinkgeld.",
             "pourquoi": "On ne « paie pas avec » le pourboire : on le donne (geben) au serveur, en arrondissant."},
        ],
        "dialogue": {
            "titre": "Im Restaurant „Zum Hafen“",
            "presentation": ("Deux clients dînent dans un restaurant de Hambourg. Ils "
                             "commandent, commentent le plat et paient. Vouvoiement."),
            "lignes": [
                {"qui": "Der Kellner", "de": "Guten Abend! Haben Sie reserviert?",
                 "fr": "Bonsoir ! Avez-vous réservé ?"},
                {"qui": "Sahondra", "de": "Ja, auf den Namen Rakoto, für zwei Personen.",
                 "fr": "Oui, au nom de Rakoto, pour deux personnes."},
                {"qui": "Der Kellner", "de": "Ah ja, Tisch sechs. Möchten Sie schon bestellen?",
                 "fr": "Ah oui, table six. Souhaitez-vous déjà commander ?"},
                {"qui": "Nina", "de": "Gern. Was empfehlen Sie heute?",
                 "fr": "Volontiers. Que recommandez-vous aujourd'hui ?"},
                {"qui": "Der Kellner", "de": "Der Fisch ist sehr gut. Er kommt mit Kartoffeln und Salat.",
                 "fr": "Le poisson est très bon. Il est servi avec des pommes de terre et de la salade."},
                {"qui": "Nina", "de": "Dann nehme ich den Fisch, bitte.",
                 "fr": "Alors je prends le poisson, s'il vous plaît."},
                {"qui": "Sahondra", "de": "Für mich die Suppe als Vorspeise und dann die Nudeln.",
                 "fr": "Pour moi, la soupe en entrée, puis les pâtes."},
                {"qui": "Der Kellner", "de": "Und zu trinken?",
                 "fr": "Et à boire ?"},
                {"qui": "Sahondra", "de": "Eine Flasche Wasser, bitte. Und später zwei Kaffees.",
                 "fr": "Une bouteille d'eau, s'il vous plaît. Et plus tard deux cafés."},
                {"qui": "Nina", "de": "Das Essen ist wirklich lecker!",
                 "fr": "Le repas est vraiment délicieux !"},
            ],
            "explications": [
                {"expression": "auf den Namen …", "sens": "au nom de …",
                 "note": "Formule de réservation : auf den Namen Rakoto."},
                {"expression": "für zwei Personen", "sens": "pour deux personnes",
                 "note": "für + accusatif. die Person → für zwei Personen."},
                {"expression": "als Vorspeise", "sens": "en entrée",
                 "note": "als + nominatif ici (attribut du rôle) : die Suppe als Vorspeise."},
                {"expression": "wirklich", "sens": "vraiment",
                 "note": "Adverbe de renforcement, très courant : wirklich lecker, "
                         "wirklich gut."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Im Restaurant „Zum Hafen“',
                "presentation": (
                    'Deux clients dînent dans un restaurant de Hambourg. Ils commandent, commentent le plat et paient. Vouvoiement.'
                ),
                "lignes": [
                    {"qui": 'Der Kellner', "de": 'Guten Abend! Haben Sie reserviert?', "fr": 'Bonsoir ! Avez-vous réservé ?'},
                    {"qui": 'Sahondra', "de": 'Ja, auf den Namen Rakoto, für zwei Personen.', "fr": 'Oui, au nom de Rakoto, pour deux personnes.'},
                    {"qui": 'Der Kellner', "de": 'Ah ja, Tisch sechs. Möchten Sie schon bestellen?', "fr": 'Ah oui, table six. Souhaitez-vous déjà commander ?'},
                    {"qui": 'Nina', "de": 'Gern. Was empfehlen Sie heute?', "fr": "Volontiers. Que recommandez-vous aujourd'hui ?"},
                    {"qui": 'Der Kellner', "de": 'Der Fisch ist sehr gut. Er kommt mit Kartoffeln und Salat.', "fr": 'Le poisson est très bon. Il est servi avec des pommes de terre et de la salade.'},
                    {"qui": 'Nina', "de": 'Dann nehme ich den Fisch, bitte.', "fr": "Alors je prends le poisson, s'il vous plaît."},
                    {"qui": 'Sahondra', "de": 'Für mich die Suppe als Vorspeise und dann die Nudeln.', "fr": 'Pour moi, la soupe en entrée, puis les pâtes.'},
                    {"qui": 'Der Kellner', "de": 'Und zu trinken?', "fr": 'Et à boire ?'},
                    {"qui": 'Sahondra', "de": 'Eine Flasche Wasser, bitte. Und später zwei Kaffees.', "fr": "Une bouteille d'eau, s'il vous plaît. Et plus tard deux cafés."},
                    {"qui": 'Nina', "de": 'Das Essen ist wirklich lecker!', "fr": 'Le repas est vraiment délicieux !'},
                ],
                "explications": [
                    {"expression": 'auf den Namen …', "sens": 'au nom de …', "note": 'Formule de réservation : auf den Namen Rakoto.'},
                    {"expression": 'für zwei Personen', "sens": 'pour deux personnes', "note": 'für + accusatif. die Person → für zwei Personen.'},
                    {"expression": 'als Vorspeise', "sens": 'en entrée', "note": 'als + nominatif ici (attribut du rôle) : die Suppe als Vorspeise.'},
                    {"expression": 'wirklich', "sens": 'vraiment', "note": 'Adverbe de renforcement, très courant : wirklich lecker, wirklich gut.'},
                ],
            },
            {
                "titre": 'Zahlen und Trinkgeld',
                "presentation": (
                    "Fin du repas, un client demande l'addition et laisse un pourboire. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Herr Diallo', "de": 'Entschuldigung, wir möchten zahlen.', "fr": 'Excusez-moi, nous voudrions payer.'},
                    {"qui": 'Der Kellner', "de": 'Zusammen oder getrennt?', "fr": 'Ensemble ou séparément ?'},
                    {"qui": 'Herr Diallo', "de": 'Zusammen, bitte. Das war sehr lecker.', "fr": "Ensemble, s'il vous plaît. C'était très bon."},
                    {"qui": 'Der Kellner', "de": 'Das freut mich. Zusammen sind es zweiundvierzig Euro fünfzig.', "fr": 'Ça me fait plaisir. Cela fait quarante-deux euros cinquante en tout.'},
                    {"qui": 'Herr Diallo', "de": 'Gut. Machen Sie fünfundvierzig daraus.', "fr": 'Bien. Faites quarante-cinq.'},
                    {"qui": 'Der Kellner', "de": 'Vielen Dank! Das ist sehr nett.', "fr": "Merci beaucoup ! C'est très aimable."},
                    {"qui": 'Herr Diallo', "de": 'Gern. Einen schönen Abend noch!', "fr": 'Avec plaisir. Bonne soirée !'},
                    {"qui": 'Der Kellner', "de": 'Danke, Ihnen auch. Auf Wiedersehen!', "fr": 'Merci, à vous aussi. Au revoir !'},
                ],
                "explications": [
                    {"expression": 'Machen Sie … daraus', "sens": 'Faites … (du total)', "note": "Formule très allemande pour arrondir l'addition et inclure le pourboire sans le nommer."},
                    {"expression": 'Das freut mich', "sens": 'Ça me fait plaisir', "note": "Réponse de quelqu'un qui reçoit un compliment."},
                    {"expression": 'Einen schönen Abend noch!', "sens": 'Bonne soirée !', "note": 'Le « noch » final ajoute « …et bonne continuation ».'},
                ],
            },
        ],
        "resume": (
            "À la carte : die Vorspeise, das Hauptgericht, die Beilage, der Nachtisch, "
            "das Getränk. Pour commander : Ich möchte … / Ich nehme … + accusatif "
            "(den Fisch, einen Salat). Pour payer : Die Rechnung, bitte! · Zahlen, "
            "bitte! · Zusammen oder getrennt? Le pourboire s'annonce au serveur en "
            "arrondissant : Machen Sie fünfundvierzig daraus, ou Stimmt so. Environ "
            "5 à 10 %. möchten est toujours plus poli que wollen."
        ),
        "essentiel": [
            "die Speisekarte · die Vorspeise · das Hauptgericht · der Nachtisch",
            "Ich nehme den Fisch (accusatif masculin) · einen Salat",
            "Die Rechnung, bitte! · Zahlen, bitte! · Zusammen oder getrennt?",
            "Pourboire : aufrunden — « Stimmt so » / « Machen Sie … daraus »",
            "möchten (poli) plutôt que wollen (direct)",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c04-l03",
        "ordre": 3,
        "minutes": 28,
        "titre_de": "Einkaufen — auf dem Markt und im Supermarkt",
        "titre_fr": "Faire les courses — au marché et au supermarché",
        "objectifs": [
            "Faire les courses : acheter, peser, choisir.",
            "Employer les quantités et les contenants.",
            "Utiliser le pluriel des noms et les articles indéfinis.",
            "Comprendre une promotion et une étiquette de prix.",
        ],
        "intro": (
            "Faire ses courses en Allemagne, c'est découvrir un autre rythme : les "
            "magasins ferment tôt le samedi, presque tout est fermé le dimanche, et "
            "l'on pèse soi-même ses légumes avant de passer à la caisse. Cette leçon "
            "donne les mots et les gestes de ce quotidien."
        ),
        "explication": [
            {
                "titre": "1. Les magasins et les horaires",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Supermarkt** | le supermarché |\n"
                    "| **der Markt** | le marché |\n"
                    "| **die Bäckerei** | la boulangerie |\n"
                    "| **die Metzgerei** | la boucherie |\n"
                    "| **die Apotheke** | la pharmacie |\n"
                    "| **der Kiosk** | le kiosque |\n\n"
                    "**Horaires :** en Allemagne, les magasins ferment généralement à "
                    "20 h en semaine, à 18 h-20 h le samedi, et sont **fermés le "
                    "dimanche** (sauf gares et stations-service).\n\n"
                    "Phrases :\n"
                    "- *Wann schließt der Supermarkt?* — Quand ferme le supermarché ?\n"
                    "- *Ist heute geöffnet?* — Est-ce ouvert aujourd'hui ?"
                ),
            },
            {
                "titre": "2. Les quantités et les contenants",
                "texte": (
                    "| Expression | Sens |\n|---|---|\n"
                    "| **ein Kilo** | un kilo |\n"
                    "| **ein halbes Kilo** | un demi-kilo |\n"
                    "| **ein Liter** | un litre |\n"
                    "| **eine Flasche** | une bouteille |\n"
                    "| **eine Packung** | un paquet |\n"
                    "| **eine Dose** | une boîte de conserve |\n"
                    "| **ein Glas** | un verre |\n"
                    "| **ein Stück** | un morceau |\n"
                    "| **ein Bund** | une botte (persil, radis) |\n\n"
                    "- *Ein halbes Kilo Tomaten, bitte.*\n"
                    "- *Zwei Flaschen Wasser, bitte.*\n"
                    "- *Eine Packung Kaffee, bitte.*"
                ),
            },
            {
                "titre": "3. Le pluriel des noms — cinq schémas",
                "texte": (
                    "Il n'y a pas de règle unique, mais cinq terminaisons couvrent "
                    "presque tout :\n\n"
                    "| Schéma | Singulier | Pluriel |\n|---|---|---|\n"
                    "| **-e** | der Tisch | die Tisch**e** |\n"
                    "| **-er / -̈er** | das Kind | die Kind**er** |\n"
                    "| **-n / -en** | die Frau | die Frau**en** |\n"
                    "| **-s** | das Auto | die Auto**s** |\n"
                    "| **- / -̈** (sans terminaison) | der Apfel | die **Ä**pfel |\n\n"
                    "Le pluriel est toujours **die** — quel que soit le genre au "
                    "singulier. C'est une bonne nouvelle : une seule forme à retenir.\n\n"
                    "Quelques irréguliers fréquents : das Ei → die **Eier**, das "
                    "Brot → die **Brote**, die Kartoffel → die **Kartoffeln**."
                ),
            },
            {
                "titre": "4. kein, keine, keinen au pluriel",
                "texte": (
                    "Au pluriel, la négation est **keine** :\n\n"
                    "- *Ich brauche **keine** Tomaten.* — Je n'ai pas besoin de tomates.\n"
                    "- *Wir haben **keine** Eier mehr.* — Nous n'avons plus d'œufs.\n\n"
                    "Rappel complet de kein :\n\n"
                    "| | Masculin | Féminin | Neutre | Pluriel |\n|---|---|---|---|---|\n"
                    "| Nominatif | kein | keine | kein | keine |\n"
                    "| Accusatif | **keinen** | keine | kein | keine |"
                ),
            },
            {
                "titre": "5. Les étiquettes et les promotions",
                "texte": (
                    "Vocabulaire des rayons et des prix :\n\n"
                    "- **das Angebot, -e** — la promotion : *Im Angebot: Äpfel, 1,99 €*\n"
                    "- **das Sonderangebot** — l'offre spéciale\n"
                    "- **der Preis, -e** — le prix\n"
                    "- **reduziert** — en réduction\n"
                    "- **haltbar bis** — à consommer jusqu'au\n"
                    "- **bio** — bio\n\n"
                    "À la caisse : *Haben Sie eine Kundenkarte?* (avez-vous une carte "
                    "de fidélité ?) · *Brauchen Sie eine Tüte?* (voulez-vous un sac ?)\n\n"
                    "Et la réponse polie quand on refuse : *Nein, danke.*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — courses",
            "points": [
                {"son": "ä", "explication": "« è » ouvert.",
                 "exemples": ["Bäckerei → BÈ-ke-raï", "Äpfel → ÈP-fel", "Käse → KÈ-ze"]},
                {"son": "-erei final", "explication": "Se prononce « e-raï ».",
                 "exemples": ["Bäckerei → BÈ-ke-raï", "Metzgerei → MÈTS-gue-raï", "Polizei → po-li-TSAÏ"]},
                {"son": "eu", "explication": "« oï ».",
                 "exemples": ["heute → HOÏ-te", "teuer → TOÏ-a", "neun → noïn"]},
                {"son": "z", "explication": "« ts ».",
                 "exemples": ["zwei → tswaï", "Preis → praïs", "Angebot → AN-gue-bot"]},
                {"son": "sch", "explication": "« ch » de « chat ».",
                 "exemples": ["Flasche → FLA-che", "schließen → CHLI-sseune", "Fisch → fich"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — courses et quantités",
            "entrees": [
                {"de": "einkaufen (kauft ein)", "fr": "faire les courses",
                 "exemple": "Ich kaufe jeden Samstag ein.", "exemple_fr": "Je fais les courses chaque samedi."},
                {"de": "kaufen (kauft)", "fr": "acheter",
                 "exemple": "Ich kaufe Äpfel.", "exemple_fr": "J'achète des pommes."},
                {"de": "die Bäckerei, -en", "fr": "la boulangerie",
                 "exemple": "Die Bäckerei öffnet um sieben.", "exemple_fr": "La boulangerie ouvre à sept heures."},
                {"de": "die Metzgerei, -en", "fr": "la boucherie",
                 "exemple": "Ich gehe zur Metzgerei.", "exemple_fr": "Je vais à la boucherie."},
                {"de": "die Tüte, -n", "fr": "le sac (en plastique/papier)",
                 "exemple": "Brauchen Sie eine Tüte?", "exemple_fr": "Voulez-vous un sac ?"},
                {"de": "die Kasse, -n", "fr": "la caisse",
                 "exemple": "Bitte zur Kasse gehen.", "exemple_fr": "Veuillez passer à la caisse."},
                {"de": "das Angebot, -e", "fr": "la promotion, l'offre",
                 "exemple": "Das ist im Angebot.", "exemple_fr": "C'est en promotion."},
                {"de": "der Preis, -e", "fr": "le prix",
                 "exemple": "Der Preis ist gut.", "exemple_fr": "Le prix est bon."},
                {"de": "reduziert", "fr": "en réduction",
                 "exemple": "Die Tomaten sind reduziert.", "exemple_fr": "Les tomates sont en réduction."},
                {"de": "das Kilo, -s", "fr": "le kilo",
                 "exemple": "Ein Kilo Kartoffeln, bitte.", "exemple_fr": "Un kilo de pommes de terre, s'il vous plaît."},
                {"de": "das halbe Kilo", "fr": "le demi-kilo",
                 "exemple": "Ein halbes Kilo Tomaten.", "exemple_fr": "Un demi-kilo de tomates."},
                {"de": "die Packung, -en", "fr": "le paquet",
                 "exemple": "Eine Packung Kaffee.", "exemple_fr": "Un paquet de café."},
                {"de": "die Dose, -n", "fr": "la boîte de conserve",
                 "exemple": "Zwei Dosen Tomaten.", "exemple_fr": "Deux boîtes de tomates."},
                {"de": "das Bund, -e", "fr": "la botte (herbes)",
                 "exemple": "Ein Bund Petersilie.", "exemple_fr": "Une botte de persil."},
                {"de": "öffnen (öffnet) / schließen (schließt)", "fr": "ouvrir / fermer",
                 "exemple": "Der Supermarkt schließt um acht.", "exemple_fr": "Le supermarché ferme à huit heures."},
                {"de": "brauchen (braucht)", "fr": "avoir besoin de",
                 "exemple": "Ich brauche Milch.", "exemple_fr": "J'ai besoin de lait."},
                {"de": "noch", "fr": "encore",
                 "exemple": "Noch etwas?", "exemple_fr": "Autre chose ?"},
                {"de": "genug", "fr": "assez",
                 "exemple": "Das ist genug.", "exemple_fr": "C'est assez."},
                {"de": "die Liste, -n", "fr": "la liste",
                 "exemple": "Ich schreibe eine Einkaufsliste.", "exemple_fr": "J'écris une liste de courses."},
                {"de": "dauern (dauert)", "fr": "durer",
                 "exemple": "Das dauert nicht lange.", "exemple_fr": "Ça ne dure pas longtemps."},
            ],
        },
        "erreurs": [
            {"faux": "Ich brauche kein Tomaten.", "juste": "Ich brauche keine Tomaten.",
             "pourquoi": "Au pluriel, kein prend la terminaison -e : keine Tomaten."},
            {"faux": "Ich kaufe ein Kilo Tomate.", "juste": "Ich kaufe ein Kilo Tomaten.",
             "pourquoi": "Après une quantité, on emploie le pluriel : ein Kilo Tomaten."},
            {"faux": "Der Supermarkt ist am Sonntag geöffnet.", "juste": "Der Supermarkt ist am Sonntag geschlossen.",
             "pourquoi": "En Allemagne, les magasins sont fermés le dimanche (sauf gares et stations-service)."},
            {"faux": "Die Äpfel sind gut, ich kaufe die.", "juste": "Die Äpfel sind gut, ich kaufe sie.",
             "pourquoi": "Le pronom complément remplace le nom : die Äpfel → sie. « die » seul ne peut pas être COD."},
        ],
        "dialogue": {
            "titre": "Auf dem Markt in Hamburg",
            "presentation": ("Une cliente fait ses courses sur un marché de quartier. "
                             "Vouvoiement avec la commerçante."),
            "lignes": [
                {"qui": "Die Verkäuferin", "de": "Guten Morgen! Was darf es sein?",
                 "fr": "Bonjour ! Qu'est-ce que je vous sers ?"},
                {"qui": "Ravaka", "de": "Guten Morgen. Ein halbes Kilo Tomaten, bitte.",
                 "fr": "Bonjour. Un demi-kilo de tomates, s'il vous plaît."},
                {"qui": "Die Verkäuferin", "de": "Gern. Noch etwas?",
                 "fr": "Avec plaisir. Autre chose ?"},
                {"qui": "Ravaka", "de": "Ja, ein Bund Petersilie und vier Äpfel.",
                 "fr": "Oui, une botte de persil et quatre pommes."},
                {"qui": "Die Verkäuferin", "de": "Die Äpfel sind heute im Angebot.",
                 "fr": "Les pommes sont en promotion aujourd'hui."},
                {"qui": "Ravaka", "de": "Sehr gut. Ich brauche auch noch Kartoffeln.",
                 "fr": "Très bien. J'ai aussi encore besoin de pommes de terre."},
                {"qui": "Die Verkäuferin", "de": "Kartoffeln haben wir leider nicht mehr.",
                 "fr": "Nous n'avons malheureusement plus de pommes de terre."},
                {"qui": "Ravaka", "de": "Kein Problem. Dann nur die Tomaten, die Äpfel und die Petersilie.",
                 "fr": "Pas de problème. Alors seulement les tomates, les pommes et le persil."},
                {"qui": "Die Verkäuferin", "de": "Das macht sechs Euro zwanzig.",
                 "fr": "Cela fait six euros vingt."},
            ],
            "explications": [
                {"expression": "im Angebot", "sens": "en promotion",
                 "note": "das Angebot → im Angebot (in + dem). Très fréquent sur les "
                         "affiches de supermarché."},
                {"expression": "nicht mehr", "sens": "plus (désormais)",
                 "note": "La négation de « encore » : Ich habe kein Brot mehr = je n'ai "
                         "plus de pain."},
                {"expression": "Noch etwas?", "sens": "Autre chose ?",
                 "note": "Question rituelle du commerçant. Réponse : Nein, danke."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Auf dem Markt in Hamburg',
                "presentation": (
                    'Une cliente fait ses courses sur un marché de quartier. Vouvoiement avec la commerçante.'
                ),
                "lignes": [
                    {"qui": 'Die Verkäuferin', "de": 'Guten Morgen! Was darf es sein?', "fr": "Bonjour ! Qu'est-ce que je vous sers ?"},
                    {"qui": 'Ravaka', "de": 'Guten Morgen. Ein halbes Kilo Tomaten, bitte.', "fr": "Bonjour. Un demi-kilo de tomates, s'il vous plaît."},
                    {"qui": 'Die Verkäuferin', "de": 'Gern. Noch etwas?', "fr": 'Avec plaisir. Autre chose ?'},
                    {"qui": 'Ravaka', "de": 'Ja, ein Bund Petersilie und vier Äpfel.', "fr": 'Oui, une botte de persil et quatre pommes.'},
                    {"qui": 'Die Verkäuferin', "de": 'Die Äpfel sind heute im Angebot.', "fr": "Les pommes sont en promotion aujourd'hui."},
                    {"qui": 'Ravaka', "de": 'Sehr gut. Ich brauche auch noch Kartoffeln.', "fr": "Très bien. J'ai aussi encore besoin de pommes de terre."},
                    {"qui": 'Die Verkäuferin', "de": 'Kartoffeln haben wir leider nicht mehr.', "fr": "Nous n'avons malheureusement plus de pommes de terre."},
                    {"qui": 'Ravaka', "de": 'Kein Problem. Dann nur die Tomaten, die Äpfel und die Petersilie.', "fr": 'Pas de problème. Alors seulement les tomates, les pommes et le persil.'},
                    {"qui": 'Die Verkäuferin', "de": 'Das macht sechs Euro zwanzig.', "fr": 'Cela fait six euros vingt.'},
                ],
                "explications": [
                    {"expression": 'im Angebot', "sens": 'en promotion', "note": 'das Angebot → im Angebot (in + dem). Très fréquent sur les affiches de supermarché.'},
                    {"expression": 'nicht mehr', "sens": 'plus (désormais)', "note": "La négation de « encore » : Ich habe kein Brot mehr = je n'ai plus de pain."},
                    {"expression": 'Noch etwas?', "sens": 'Autre chose ?', "note": 'Question rituelle du commerçant. Réponse : Nein, danke.'},
                ],
            },
            {
                "titre": 'Im Supermarkt an der Kasse',
                "presentation": (
                    "À la caisse d'un supermarché de Cologne, une cliente paie. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Die Kassiererin', "de": 'Guten Tag. Haben Sie eine Kundenkarte?', "fr": 'Bonjour. Avez-vous une carte de fidélité ?'},
                    {"qui": 'Fara', "de": 'Nein, leider nicht.', "fr": 'Non, malheureusement pas.'},
                    {"qui": 'Die Kassiererin', "de": 'Brauchen Sie eine Tüte?', "fr": 'Voulez-vous un sac ?'},
                    {"qui": 'Fara', "de": 'Nein, danke. Ich habe eine Tasche dabei.', "fr": "Non, merci. J'ai un sac avec moi."},
                    {"qui": 'Die Kassiererin', "de": 'Das macht vierzehn Euro achtzig.', "fr": 'Cela fait quatorze euros quatre-vingts.'},
                    {"qui": 'Fara', "de": 'Bitte schön. Stimmt so.', "fr": "Voilà. C'est bon comme ça (gardez la monnaie)."},
                    {"qui": 'Die Kassiererin', "de": 'Danke. Die Quittung?', "fr": 'Merci. Le ticket ?'},
                    {"qui": 'Fara', "de": 'Nein danke, ich brauche sie nicht. Schönen Tag!', "fr": "Non merci, je n'en ai pas besoin. Bonne journée !"},
                ],
                "explications": [
                    {"expression": 'Ich habe … dabei', "sens": "J'ai … sur moi", "note": 'dabei = avec soi. Formule courante pour refuser un sac ou un service.'},
                    {"expression": 'Bitte schön', "sens": 'Voilà / je vous en prie', "note": 'Se dit en tendant quelque chose, argent ou objet.'},
                    {"expression": 'Stimmt so', "sens": "C'est bon comme ça", "note": "Signifie : gardez la différence. S'emploie aussi au restaurant et dans un taxi."},
                ],
            },
        ],
        "resume": (
            "Les magasins : der Supermarkt, der Markt, die Bäckerei, die Metzgerei. "
            "En Allemagne, tout est fermé le dimanche. Les quantités : ein Kilo, ein "
            "halbes Kilo, ein Liter, eine Flasche, eine Packung, ein Bund. Le pluriel "
            "est toujours die, avec cinq terminaisons principales (-e, -er, -n, -s, "
            "sans terminaison avec umlaut). La négation au pluriel est keine : Ich "
            "brauche keine Tomaten."
        ),
        "essentiel": [
            "die Bäckerei · die Metzgerei · das Angebot · die Kasse",
            "En Allemagne : fermé le dimanche (sauf gare et station-service).",
            "ein Kilo Tomaten · ein halbes Kilo · eine Packung · ein Bund",
            "Pluriel : toujours die + -e, -er, -n, -s ou umlaut seul",
            "keine Tomaten · keine Eier ( pluriel ) · keinen Fisch ( masc. sing. )",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c04", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : manger et boire --------------------------------------------
_ex("c04-l01-ex01", "c04-l01", "qcm", "decouverte",
    "Choisissez la forme correcte à l'accusatif.",
    [
        {"q": "« Ich esse ___ Apfel. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 1,
         "explication": "der Apfel, COD → accusatif masculin : einen Apfel."},
        {"q": "« Ich esse ___ Fisch. »",
         "choix": ["der", "den", "dem", "des"], "bonne": 1,
         "explication": "Accusatif masculin de der : den Fisch."},
        {"q": "« Ich trinke ___ Wasser. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 0,
         "explication": "das Wasser est neutre : l'accusatif ne change pas, ein Wasser."},
        {"q": "« Ich esse gern ___ Suppe. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 2,
         "explication": "die Suppe est féminin : eine Suppe, inchangé à l'accusatif."},
        {"q": "« Ich mag ___ Kaffee. » (négation)",
         "choix": ["nicht", "kein", "keinen", "keine"], "bonne": 2,
         "explication": "der Kaffee, COD négatif → keinen Kaffee."},
    ])

_ex("c04-l01-ex02", "c04-l01", "complete", "entrainement",
    "Complétez avec la forme correcte du verbe.",
    [
        {"q": "Ich ___ gern Fisch. (essen)", "bonne": ["esse"],
         "explication": "essen à la 1re personne du singulier : esse."},
        {"q": "Du ___ viel Wasser. (trinken)", "bonne": ["trinkst"],
         "explication": "trinken est régulier : trinkst."},
        {"q": "Er ___ gern Käse. (essen)", "bonne": ["isst"],
         "explication": "essen est irrégulier : e → i, donc isst."},
        {"q": "Ich ___ Schokolade. (mögen)", "bonne": ["mag"],
         "explication": "mögen : ich mag, sans terminaison."},
        {"q": "Was ___ du zum Frühstück? (essen)", "bonne": ["isst"],
         "explication": "2e personne du singulier de essen : isst."},
    ])

_ex("c04-l01-ex03", "c04-l01", "appariement", "entrainement",
    "Associez chaque aliment à sa traduction.",
    [
        {"q": "das Brot", "bonne": ["le pain"], "explication": "das Brot = le pain (neutre)."},
        {"q": "der Käse", "bonne": ["le fromage"], "explication": "der Käse = le fromage."},
        {"q": "das Ei", "bonne": ["l'œuf"], "explication": "das Ei = l'œuf ; pluriel die Eier."},
        {"q": "der Apfel", "bonne": ["la pomme"], "explication": "der Apfel = la pomme ; pluriel die Äpfel."},
        {"q": "das Gemüse", "bonne": ["les légumes"], "explication": "das Gemüse = les légumes."},
    ])

_ex("c04-l01-ex04", "c04-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Je mange une pomme.",
         "bonne": ["Ich esse einen Apfel.", "Ich esse einen Apfel"],
         "explication": "essen à la 1re personne (esse) + accusatif masculin (einen Apfel)."},
        {"q": "Je ne bois pas de café.",
         "bonne": ["Ich trinke keinen Kaffee.", "Ich trinke keinen Kaffee"],
         "explication": "Négation du nom masculin à l'accusatif : keinen Kaffee."},
        {"q": "Qu'est-ce que tu manges au petit-déjeuner ?",
         "bonne": ["Was isst du zum Frühstück?", "Was isst du zum Frühstück"],
         "explication": "Question en W- : Was + isst + du + zum Frühstück."},
        {"q": "C'est très bon !",
         "bonne": ["Das schmeckt sehr gut!", "Das schmeckt sehr gut"],
         "explication": "schmecken = avoir bon goût : Das schmeckt sehr gut!"},
    ])

# --- Leçon 2 : au restaurant -----------------------------------------------
_ex("c04-l02-ex01", "c04-l02", "qcm", "decouverte",
    "Choisissez la bonne forme.",
    [
        {"q": "« Ich nehme ___ Fisch. »",
         "choix": ["der", "den", "dem", "des"], "bonne": 1,
         "explication": "Commander un plat = accusatif : den Fisch."},
        {"q": "« Die Rechnung, ___ ! »",
         "choix": ["danke", "bitte", "gern", "ja"], "bonne": 1,
         "explication": "bitte est le mot de politesse : Die Rechnung, bitte!"},
        {"q": "Pour demander l'addition poliment :",
         "choix": ["Ich will zahlen!", "Die Rechnung, bitte!", "Geld!", "Ich bezahle jetzt."],
         "bonne": 1,
         "explication": "La formule standard et polie est « Die Rechnung, bitte! »."},
        {"q": "« Zusammen oder ___ ? »",
         "choix": ["allein", "getrennt", "zusammen", "separat"], "bonne": 1,
         "explication": "La question rituelle est : Zusammen oder getrennt?"},
        {"q": "« Was ___ Sie? » (recommander)",
         "choix": ["empfehlen", "empfiehlt", "empfehle", "empfohlen"], "bonne": 0,
         "explication": "Avec Sie, le verbe prend la forme de l'infinitif : empfehlen."},
    ])

_ex("c04-l02-ex02", "c04-l02", "complete", "entrainement",
    "Complétez avec l'article correct (accusatif).",
    [
        {"q": "Ich nehme ___ Suppe. (die Suppe)", "bonne": ["die"],
         "explication": "Féminin : l'accusatif est identique au nominatif → die Suppe."},
        {"q": "Ich nehme ___ Salat. (ein Salat)", "bonne": ["einen"],
         "explication": "Masculin à l'accusatif : einen Salat."},
        {"q": "Für mich ___ Schnitzel, bitte. (das Schnitzel)", "bonne": ["das"],
         "explication": "Neutre : inchangé → das Schnitzel."},
        {"q": "Ich möchte ___ Kaffee. (ein Kaffee)", "bonne": ["einen"],
         "explication": "Masculin accusatif : einen Kaffee."},
        {"q": "Wir möchten ___ Rechnung. (die Rechnung)", "bonne": ["die"],
         "explication": "Féminin : die Rechnung, inchangé."},
    ])

_ex("c04-l02-ex03", "c04-l02", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "En Allemagne, le pourboire se laisse toujours sur la table.", "bonne": False,
         "explication": "On l'annonce au serveur en arrondissant : « Stimmt so » ou "
                        "« Machen Sie fünfundvierzig daraus »."},
        {"q": "« Zusammen oder getrennt? » demande si l'on paie ensemble ou séparément.",
         "bonne": True,
         "explication": "C'est la question rituelle à la fin du repas."},
        {"q": "« Ich möchte zahlen » est plus poli que « Ich will zahlen ».", "bonne": True,
         "explication": "möchten est la forme de politesse ; wollen est plus direct."},
        {"q": "Le pourboire habituel en Allemagne est de 5 à 10 %.", "bonne": True,
         "explication": "C'est la pratique courante, en arrondissant l'addition."},
    ])

_ex("c04-l02-ex04", "c04-l02", "ordre", "consolidation",
    "Remettez les mots dans l'ordre.",
    [
        {"q": "bitte / die Rechnung",
         "bonne": ["Die Rechnung, bitte!", "Die Rechnung, bitte"],
         "explication": "L'ordre fixe de la formule."},
        {"q": "möchte / ich / bezahlen",
         "bonne": ["Ich möchte bezahlen.", "Ich möchte bezahlen"],
         "explication": "Modal en 2e position, infinitif à la fin."},
        {"q": "empfehlen / was / Sie",
         "bonne": ["Was empfehlen Sie?", "Was empfehlen Sie"],
         "explication": "Question en W- : Was + verbe + sujet."},
    ])

# --- Leçon 3 : faire les courses -------------------------------------------
_ex("c04-l03-ex01", "c04-l03", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« Ich brauche ___ Tomaten. » (négation, pluriel)",
         "choix": ["kein", "keine", "keinen", "nicht"], "bonne": 1,
         "explication": "Au pluriel, kein prend -e : keine Tomaten."},
        {"q": "« Ein Kilo ___ , bitte. »",
         "choix": ["Tomate", "Tomaten", "Tomates", "die Tomaten"], "bonne": 1,
         "explication": "Après une quantité, on emploie le pluriel : ein Kilo Tomaten."},
        {"q": "En Allemagne, les magasins sont…",
         "choix": ["ouverts le dimanche", "fermés le dimanche", "ouverts 24 h/24",
                   "fermés le lundi"],
         "bonne": 1,
         "explication": "Le dimanche, tout est fermé, sauf les gares et les "
                        "stations-service."},
        {"q": "« Die Äpfel sind im ___ . » (en promotion)",
         "choix": ["Preis", "Angebot", "Kasse", "Tüte"], "bonne": 1,
         "explication": "im Angebot = en promotion."},
        {"q": "Quelle est la forme plurielle de « das Ei » ?",
         "choix": ["die Eis", "die Eier", "die Eien", "die Eiers"], "bonne": 1,
         "explication": "das Ei → die Eier (pluriel en -er)."},
    ])

_ex("c04-l03-ex02", "c04-l03", "complete", "entrainement",
    "Écrivez le pluriel avec son article.",
    [
        {"q": "der Apfel → ___", "bonne": ["die Äpfel", "die Aepfel"],
         "explication": "Pluriel avec umlaut, sans terminaison : die Äpfel."},
        {"q": "das Kind → ___", "bonne": ["die Kinder"],
         "explication": "Pluriel en -er : die Kinder."},
        {"q": "die Frau → ___", "bonne": ["die Frauen"],
         "explication": "Pluriel en -en : die Frauen."},
        {"q": "das Auto → ___", "bonne": ["die Autos"],
         "explication": "Pluriel en -s : die Autos."},
        {"q": "der Tisch → ___", "bonne": ["die Tische"],
         "explication": "Pluriel en -e : die Tische."},
    ])

_ex("c04-l03-ex03", "c04-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Je n'ai pas besoin de tomates.",
         "bonne": ["Ich brauche keine Tomaten.", "Ich brauche keine Tomaten"],
         "explication": "Pluriel nié : keine Tomaten."},
        {"q": "Un demi-kilo de pommes de terre, s'il vous plaît.",
         "bonne": ["Ein halbes Kilo Kartoffeln, bitte.", "Ein halbes Kilo Kartoffeln, bitte"],
         "explication": "ein halbes Kilo + pluriel : Kartoffeln."},
        {"q": "Le supermarché ferme à huit heures.",
         "bonne": ["Der Supermarkt schließt um acht Uhr.", "Der Supermarkt schließt um acht Uhr", "Der Supermarkt schliesst um acht Uhr"],
         "explication": "schließen : er schließt. um acht Uhr = à huit heures."},
        {"q": "Est-ce ouvert aujourd'hui ?",
         "bonne": ["Ist heute geöffnet?", "Ist heute geöffnet", "Ist heute geoeffnet?"],
         "explication": "Question fermée : Ist + heute + geöffnet?"},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c04-exam", "c04-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 4 — toutes les leçons.",
    [
        {"q": "« Ich esse ___ Apfel. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 1,
         "explication": "Accusatif masculin : einen Apfel."},
        {"q": "« Ich esse ___ Fisch. »",
         "choix": ["der", "den", "dem", "des"], "bonne": 1,
         "explication": "Accusatif masculin défini : den Fisch."},
        {"q": "« Du ___ gern Käse. » (essen)",
         "choix": ["esst", "isst", "esse", "essen"], "bonne": 1,
         "explication": "essen : e → i, du isst."},
        {"q": "« Ich trinke ___ Kaffee. » (négation)",
         "choix": ["nicht", "kein", "keinen", "keine"], "bonne": 2,
         "explication": "Masculin accusatif nié : keinen Kaffee."},
        {"q": "Quel est le plat principal en allemand ?",
         "choix": ["die Vorspeise", "das Hauptgericht", "der Nachtisch", "das Getränk"],
         "bonne": 1,
         "explication": "das Hauptgericht = le plat principal."},
        {"q": "« Die Rechnung, ___ ! »",
         "choix": ["danke", "bitte", "gern", "gut"], "bonne": 1,
         "explication": "La formule est « Die Rechnung, bitte! »."},
        {"q": "« Ich nehme ___ Salat. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 1,
         "explication": "Masculin accusatif : einen Salat."},
        {"q": "Comment laisse-t-on le pourboire en Allemagne ?",
         "choix": ["Sur la table", "En arrondissant au serveur", "Dans un tronc",
                   "Il est interdit"],
         "bonne": 1,
         "explication": "On l'annonce au serveur en arrondissant : « Stimmt so »."},
        {"q": "« Ich brauche ___ Eier. » (négation, pluriel)",
         "choix": ["kein", "keine", "keinen", "nicht"], "bonne": 1,
         "explication": "Les Eier est pluriel : keine Eier."},
        {"q": "Quel jour les magasins allemands sont-ils fermés ?",
         "choix": ["Le lundi", "Le samedi", "Le dimanche", "Le vendredi"],
         "bonne": 2,
         "explication": "Le dimanche, sauf gares et stations-service."},
        {"q": "Traduisez : « Je voudrais un café, s'il vous plaît. »",
         "bonne": ["Ich möchte einen Kaffee, bitte.", "Ich möchte einen Kaffee bitte"],
         "explication": "möchten + accusatif : einen Kaffee."},
        {"q": "Traduisez : « Qu'est-ce que tu manges au petit-déjeuner ? »",
         "bonne": ["Was isst du zum Frühstück?", "Was isst du zum Frühstück"],
         "explication": "Was + isst + du + zum Frühstück."},
    ])

MODULE = [{
    "cle": "c04",
    "numero": 4,
    "genre": "chapitre",
    "titre_de": "Guten Appetit!",
    "titre_fr": "Bon appétit !",
    "resume_fr": ("Parler de la nourriture, commander au restaurant, payer et donner "
                  "un pourboire, faire les courses. L'accusatif, le pluriel des noms "
                  "et la négation kein."),
    "objectifs": [
        "Nommer les aliments et les boissons.",
        "Employer l'accusatif (den, einen).",
        "Commander au restaurant et payer.",
        "Faire les courses et utiliser les quantités.",
        "Former le pluriel des noms.",
    ],
    "grammaire": "L'accusatif (den, einen)\nLe pluriel des noms\nLa négation kein / keine / keinen\nPremiere approche du genre des aliments\nmöchten vs wollen",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
