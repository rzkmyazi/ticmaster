# -*- coding: utf-8 -*-
"""Chapitre 3 — In Hamburg.

Se repérer dans une ville, demander son chemin, les transports, l'impératif,
les prépositions de lieu, es gibt et l'accusatif.

**Contenu original.** La progression suit celle du chapitre 3 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c03-l01",
        "ordre": 1,
        "minutes": 30,
        "titre_de": "Wo ist der Bahnhof? — Nach dem Weg fragen",
        "titre_fr": "Où est la gare ? — Demander son chemin",
        "objectifs": [
            "Demander et indiquer un chemin dans une ville.",
            "Utiliser les prépositions de lieu : in, an, bei, neben, zwischen, gegenüber.",
            "Comprendre les indications : links, rechts, geradeaus, die erste Straße.",
            "Employer l'impératif de politesse (Sie) pour indiquer le chemin.",
        ],
        "intro": (
            "Arriver dans une ville allemande sans savoir demander son chemin, c'est "
            "rester bloqué sur le quai. Cette leçon donne les phrases exactes pour "
            "demander — et, plus important encore, pour **comprendre la réponse**. "
            "Les Allemands indiquent volontiers leur chemin, mais ils le font vite : "
            "« geradeaus », « die zweite Straße links », « an der Ampel rechts ». "
            "Avec ces six formules, on ne se perd plus."
        ),
        "explication": [
            {
                "titre": "1. Demander son chemin — les trois formules",
                "texte": (
                    "- **Entschuldigung, wo ist der Bahnhof?** — Excusez-moi, où est la gare ?\n"
                    "- **Wie komme ich zum Bahnhof?** — Comment aller à la gare ?\n"
                    "- **Ist es weit?** — C'est loin ?\n\n"
                    "« Entschuldigung » est indispensable : on n'aborde pas un inconnu "
                    "en Allemagne sans s'excuser d'abord. On vouvoie toujours, même "
                    "avec quelqu'un de son âge dans la rue.\n\n"
                    "Pour vérifier qu'on a compris : **Noch einmal, bitte** (encore une "
                    "fois), **Langsamer, bitte** (plus lentement), **Wie bitte?** "
                    "(comment ?)."
                ),
            },
            {
                "titre": "2. Les mots de l'orientation",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **links** | à gauche |\n| **rechts** | à droite |\n"
                    "| **geradeaus** | tout droit |\n"
                    "| **die erste Straße links** | la première rue à gauche |\n"
                    "| **an der Ampel** | au feu |\n"
                    "| **an der Ecke** | au coin |\n"
                    "| **gegenüber** | en face |\n"
                    "| **neben** | à côté de |\n"
                    "| **zwischen** | entre |\n"
                    "| **hinter** | derrière |\n"
                    "| **vor** | devant |\n\n"
                    "Ordre de l'indication : on donne le repère d'abord, puis le geste : "
                    "*An der Ampel links* — au feu, à gauche."
                ),
            },
            {
                "titre": "3. Les prépositions de lieu : deux systèmes",
                "texte": (
                    "Certaines prépositions sont **mixtes** : elles prennent l'accusatif "
                    "s'il y a mouvement (wohin?) et le datif s'il y a un lieu (wo?).\n\n"
                    "**Mouvement (wohin?) → accusatif :**\n"
                    "- *Ich gehe **in die** Stadt.* (je vais en ville)\n"
                    "- *Ich fahre **an den** Bahnhof.* (je vais à la gare)\n\n"
                    "**Lieu (wo?) → datif :**\n"
                    "- *Ich bin **in der** Stadt.* (je suis en ville)\n"
                    "- *Ich bin **am** Bahnhof.* (je suis à la gare)\n\n"
                    "Les contractions à connaître : **in + dem = im**, **an + dem = am**, "
                    "**in + das = ins**, **an + das = ans**."
                ),
            },
            {
                "titre": "4. es gibt + accusatif — il y a",
                "texte": (
                    "La formule **es gibt** (il y a) est suivie de l'**accusatif** :\n\n"
                    "- *Es gibt **einen** Supermarkt hier.* (il y a un supermarché)\n"
                    "- *Es gibt **eine** Apotheke in der Nähe.* (il y a une pharmacie)\n"
                    "- *Es gibt **ein** Café an der Ecke.* (il y a un café)\n"
                    "- *Es gibt keine U-Bahn hier.* (il n'y a pas de métro)\n\n"
                    "C'est la différence avec le français : « il y a » entraîne un "
                    "accusatif, d'où **einen** au masculin. Les autres genres ne "
                    "changent pas."
                ),
            },
            {
                "titre": "5. L'impératif de politesse",
                "texte": (
                    "Pour indiquer un chemin, on emploie l'impératif avec **Sie** : le "
                    "verbe passe en tête et Sie vient juste après.\n\n"
                    "- **Gehen Sie** geradeaus. — Allez tout droit.\n"
                    "- **Nehmen Sie** die erste Straße links. — Prenez la première rue à gauche.\n"
                    "- **Fahren Sie** mit der U-Bahn bis Rathaus. — Prenez le métro jusqu'à Rathaus.\n\n"
                    "L'impératif de politesse se termine comme l'infinitif : gehen → "
                    "Gehen Sie. Pas de terminaison ajoutée, pas de e final.\n\n"
                    "Pour le tutoiement, l'impératif change : **Geh** geradeaus (sans -st), "
                    "**Nimm** die erste Straße (nehmen → nimm), **Fahr** mit (fahren → fahr)."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — les mots du chemin",
            "points": [
                {"son": "ch après a", "explication": "Raclement de gorge, comme la jota espagnole.",
                 "exemples": ["Bach → bakh", "Nacht → nakht", "Straße → CHTRA-sse"]},
                {"son": "z", "explication": "« ts ».",
                 "exemples": ["zwischen → TSVI-chen", "zurück → tsou-RÜK", "Zug → tsoug"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["fünf → fünf", "zurück → tsou-RÜK", "Tschüss → tchüss"]},
                {"son": "ie long", "explication": "Un « i » long.",
                 "exemples": ["die → dii", "vier → fir", "geradeaus → gué-RA-de-aouss"]},
                {"son": "au", "explication": "Se prononce « aou ».",
                 "exemples": ["geradeaus → gué-RA-de-aouss", "auch → aou-kh", "Straße → CHTRA-sse"]},
                {"son": "Lange und kurze Vokale", "explication": "Une voyelle suivie d'une seule consonne ou d'un h muet est longue ; suivie de deux consonnes, elle est courte.",
                 "exemples": ["Tag → taak (long)", "Stadt → chtat (court)", "fahren → FA-ren (long)"]},
                {"son": "h muet", "explication": "Le h après une voyelle ne se prononce pas : il allonge la voyelle.",
                 "exemples": ["fahren → FA-ren", "Uhr → ou-èr", "sehen → ZÉ-en"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — la ville et l'orientation",
            "entrees": [
                {"de": "der Bahnhof, -̈e", "fr": "la gare",
                 "exemple": "Der Bahnhof ist dort.", "exemple_fr": "La gare est là-bas."},
                {"de": "die Straße, -n", "fr": "la rue",
                 "exemple": "Die erste Straße links.", "exemple_fr": "La première rue à gauche."},
                {"de": "der Platz, -̈e", "fr": "la place",
                 "exemple": "Der Marktplatz ist zentral.", "exemple_fr": "La place du marché est centrale."},
                {"de": "die Ampel, -n", "fr": "le feu",
                 "exemple": "An der Ampel links.", "exemple_fr": "Au feu, à gauche."},
                {"de": "die Ecke, -n", "fr": "le coin",
                 "exemple": "An der Ecke ist ein Café.", "exemple_fr": "Au coin, il y a un café."},
                {"de": "links", "fr": "à gauche",
                 "exemple": "Gehen Sie links.", "exemple_fr": "Allez à gauche."},
                {"de": "rechts", "fr": "à droite",
                 "exemple": "Die Post ist rechts.", "exemple_fr": "La poste est à droite."},
                {"de": "geradeaus", "fr": "tout droit",
                 "exemple": "Immer geradeaus.", "exemple_fr": "Toujours tout droit."},
                {"de": "gegenüber", "fr": "en face",
                 "exemple": "Das Museum ist gegenüber.", "exemple_fr": "Le musée est en face."},
                {"de": "neben", "fr": "à côté de",
                 "exemple": "Neben der Bank ist ein Café.", "exemple_fr": "À côté de la banque, il y a un café."},
                {"de": "zwischen", "fr": "entre",
                 "exemple": "Zwischen Schule und Park.", "exemple_fr": "Entre l'école et le parc."},
                {"de": "die Apotheke, -n", "fr": "la pharmacie",
                 "exemple": "Wo ist die nächste Apotheke?", "exemple_fr": "Où est la pharmacie la plus proche ?"},
                {"de": "der Supermarkt, -̈e", "fr": "le supermarché",
                 "exemple": "Es gibt einen Supermarkt hier.", "exemple_fr": "Il y a un supermarché ici."},
                {"de": "die Post, -en", "fr": "la poste",
                 "exemple": "Die Post ist neben der Bank.", "exemple_fr": "La poste est à côté de la banque."},
                {"de": "die Bank, -en", "fr": "la banque",
                 "exemple": "Die Bank ist am Rathaus.", "exemple_fr": "La banque est à l'hôtel de ville."},
                {"de": "nah / in der Nähe", "fr": "proche / à proximité",
                 "exemple": "Ist es in der Nähe?", "exemple_fr": "Est-ce à proximité ?"},
                {"de": "weit", "fr": "loin",
                 "exemple": "Es ist nicht weit.", "exemple_fr": "Ce n'est pas loin."},
                {"de": "gehen (geht)", "fr": "aller (à pied), marcher",
                 "exemple": "Ich gehe zu Fuß.", "exemple_fr": "J'y vais à pied."},
                {"de": "nehmen (nimmt)", "fr": "prendre",
                 "exemple": "Nehmen Sie die erste Straße.", "exemple_fr": "Prenez la première rue."},
                {"de": "finden (findet)", "fr": "trouver",
                 "exemple": "Ich finde den Weg nicht.", "exemple_fr": "Je ne trouve pas le chemin."},
            ],
        },
        "erreurs": [
            {"faux": "Wo ist die Bahnhof?", "juste": "Wo ist der Bahnhof?",
             "pourquoi": "Bahnhof est masculin : der Bahnhof. L'article fait partie du mot."},
            {"faux": "Ich gehe zu der Bahnhof.", "juste": "Ich gehe zum Bahnhof.",
             "pourquoi": "zu + dem = zum. Devant un nom masculin, la contraction est obligatoire dans l'usage courant."},
            {"faux": "Es gibt ein Supermarkt hier.", "juste": "Es gibt einen Supermarkt hier.",
             "pourquoi": "es gibt entraîne l'accusatif : ein + masculin = einen."},
            {"faux": "Gehen Sie gerade zu.", "juste": "Gehen Sie geradeaus.",
             "pourquoi": "geradeaus est un seul mot et signifie « tout droit ». « gerade » seul signifie « justement » ou « droit (géométrique) »."},
            {"faux": "Die Straße ist an dem Ecke links.", "juste": "Die Straße ist an der Ecke links.",
             "pourquoi": "Ecke est féminin (die Ecke) et an + die au datif = an der."},
        ],
        "dialogue": {
            "titre": "Vor dem Bahnhof in Hamburg",
            "presentation": ("Une touriste malgache arrive à la gare centrale de Hambourg "
                             "et demande son chemin vers l'hôtel. Elle vouvoie la passante, "
                             "qu'elle ne connaît pas."),
            "lignes": [
                {"qui": "Ravaka", "de": "Entschuldigung, wo ist das Hotel Nordsee?",
                 "fr": "Excusez-moi, où est l'hôtel Nordsee ?"},
                {"qui": "Die Passantin", "de": "Das Hotel Nordsee? Gehen Sie geradeaus bis zur Ampel.",
                 "fr": "L'hôtel Nordsee ? Allez tout droit jusqu'au feu."},
                {"qui": "Ravaka", "de": "Bis zur Ampel, ja. Und dann?",
                 "fr": "Jusqu'au feu, oui. Et ensuite ?"},
                {"qui": "Die Passantin", "de": "Dann links in die Mönckebergstraße.",
                 "fr": "Ensuite à gauche dans la Mönckebergstraße."},
                {"qui": "Ravaka", "de": "Die erste Straße links?",
                 "fr": "La première rue à gauche ?"},
                {"qui": "Die Passantin", "de": "Ja, genau. Das Hotel ist rechts, gegenüber der Post.",
                 "fr": "Oui, exactement. L'hôtel est à droite, en face de la poste."},
                {"qui": "Ravaka", "de": "Und ist es weit?", "fr": "Et c'est loin ?"},
                {"qui": "Die Passantin", "de": "Nein, fünf Minuten zu Fuß.",
                 "fr": "Non, cinq minutes à pied."},
                {"qui": "Ravaka", "de": "Danke schön! Auf Wiedersehen!",
                 "fr": "Merci beaucoup ! Au revoir !"},
            ],
            "explications": [
                {"expression": "Entschuldigung", "sens": "Excusez-moi",
                 "note": "Indispensable pour aborder un inconnu en Allemagne. Se prononce "
                         "avec un e muet final presque absent."},
                {"expression": "bis zur Ampel", "sens": "jusqu'au feu",
                 "note": "bis + zu + datif : bis zum (masc.), bis zur (fém.)."},
                {"expression": "zu Fuß", "sens": "à pied",
                 "note": "Locution fixe : zu Fuß gehen = aller à pied."},
                {"expression": "genau", "sens": "exactement",
                 "note": "S'emploie pour confirmer une information, comme ici."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Vor dem Bahnhof in Hamburg',
                "presentation": (
                    "Une touriste malgache arrive à la gare centrale de Hambourg et demande son chemin vers l'hôtel. Elle vouvoie la passante, qu'elle ne connaît pas."
                ),
                "lignes": [
                    {"qui": 'Ravaka', "de": 'Entschuldigung, wo ist das Hotel Nordsee?', "fr": "Excusez-moi, où est l'hôtel Nordsee ?"},
                    {"qui": 'Die Passantin', "de": 'Das Hotel Nordsee? Gehen Sie geradeaus bis zur Ampel.', "fr": "L'hôtel Nordsee ? Allez tout droit jusqu'au feu."},
                    {"qui": 'Ravaka', "de": 'Bis zur Ampel, ja. Und dann?', "fr": "Jusqu'au feu, oui. Et ensuite ?"},
                    {"qui": 'Die Passantin', "de": 'Dann links in die Mönckebergstraße.', "fr": 'Ensuite à gauche dans la Mönckebergstraße.'},
                    {"qui": 'Ravaka', "de": 'Die erste Straße links?', "fr": 'La première rue à gauche ?'},
                    {"qui": 'Die Passantin', "de": 'Ja, genau. Das Hotel ist rechts, gegenüber der Post.', "fr": "Oui, exactement. L'hôtel est à droite, en face de la poste."},
                    {"qui": 'Ravaka', "de": 'Und ist es weit?', "fr": "Et c'est loin ?"},
                    {"qui": 'Die Passantin', "de": 'Nein, fünf Minuten zu Fuß.', "fr": 'Non, cinq minutes à pied.'},
                    {"qui": 'Ravaka', "de": 'Danke schön! Auf Wiedersehen!', "fr": 'Merci beaucoup ! Au revoir !'},
                ],
                "explications": [
                    {"expression": 'Entschuldigung', "sens": 'Excusez-moi', "note": 'Indispensable pour aborder un inconnu en Allemagne. Se prononce avec un e muet final presque absent.'},
                    {"expression": 'bis zur Ampel', "sens": "jusqu'au feu", "note": 'bis + zu + datif : bis zum (masc.), bis zur (fém.).'},
                    {"expression": 'zu Fuß', "sens": 'à pied', "note": 'Locution fixe : zu Fuß gehen = aller à pied.'},
                    {"expression": 'genau', "sens": 'exactement', "note": "S'emploie pour confirmer une information, comme ici."},
                ],
            },
            {
                "titre": 'Am Hansaplatz in Hamburg',
                "presentation": (
                    "Un étudiant cherche l'université. Deux jeunes de son âge lui répondent : tutoiement spontané."
                ),
                "lignes": [
                    {"qui": 'Tovo', "de": 'Hi, entschuldige! Weißt du, wo die Uni ist?', "fr": "Salut, excuse-moi ! Sais-tu où est l'université ?"},
                    {"qui": 'Jonas', "de": 'Klar. Geh die Hansastraße entlang, dann rechts.', "fr": 'Bien sûr. Longe la Hansastraße, puis à droite.'},
                    {"qui": 'Tovo', "de": 'Die Straße entlang und dann rechts?', "fr": 'Je longe la rue et ensuite à droite ?'},
                    {"qui": 'Jonas', "de": 'Genau. Dann siehst du schon die Bibliothek.', "fr": 'Exactement. Ensuite tu verras déjà la bibliothèque.'},
                    {"qui": 'Tovo', "de": 'Und die Uni ist daneben?', "fr": "Et l'université est à côté ?"},
                    {"qui": 'Mia', "de": 'Ja, die Uni ist zwischen der Bibliothek und dem Park.', "fr": "Oui, l'université est entre la bibliothèque et le parc."},
                    {"qui": 'Tovo', "de": 'Super. Gibt es auch ein Café in der Nähe?', "fr": 'Super. Y a-t-il aussi un café à proximité ?'},
                    {"qui": 'Mia', "de": 'Ja, gegenüber von der Bibliothek. Es ist günstig!', "fr": "Oui, en face de la bibliothèque. Ce n'est pas cher !"},
                ],
                "explications": [
                    {"expression": 'Weißt du?', "sens": 'Sais-tu ?', "note": "Question fermée avec wissen : weißt (irrégulier). Si l'on ne sait pas : Keine Ahnung / Ich weiß nicht."},
                    {"expression": 'die Straße entlang', "sens": 'le long de la rue', "note": "entlang suit le nom à l'accusatif. Très courant pour indiquer un chemin."},
                    {"expression": 'Keine Ahnung', "sens": 'Aucune idée', "note": 'Réponse familière et très fréquente entre jeunes.'},
                    {"expression": 'in der Nähe', "sens": 'à proximité', "note": 'Locution fixe, au datif : die Nähe → in der Nähe.'},
                ],
            },
        ],
        "resume": (
            "Pour demander son chemin : Entschuldigung, wo ist … ? ou Wie komme ich "
            "zum … ? Les mots de l'orientation : links, rechts, geradeaus, an der "
            "Ampel, an der Ecke, gegenüber. Les prépositions mixtes prennent "
            "l'accusatif pour un mouvement (in die Stadt) et le datif pour un lieu "
            "(in der Stadt). es gibt entraîne l'accusatif : Es gibt einen Supermarkt. "
            "L'impératif de politesse se forme avec l'infinitif + Sie : Gehen Sie "
            "geradeaus."
        ),
        "essentiel": [
            "Entschuldigung, wo ist … ? · Wie komme ich zum … ?",
            "links · rechts · geradeaus · an der Ampel · an der Ecke · gegenüber",
            "Mouvement → accusatif (in die Stadt) · Lieu → datif (in der Stadt)",
            "es gibt + accusatif : Es gibt einen Supermarkt.",
            "Impératif de politesse : Gehen Sie · Nehmen Sie · Fahren Sie.",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c03-l02",
        "ordre": 2,
        "minutes": 30,
        "titre_de": "Mit dem Bus oder mit dem Rad? — Verkehrsmittel",
        "titre_fr": "En bus ou à vélo ? — Les moyens de transport",
        "objectifs": [
            "Nommer les moyens de transport et les utiliser avec la bonne préposition.",
            "Acheter un billet et demander un horaire.",
            "Dire son itinéraire quotidien et sa durée.",
            "Comprendre les annonces simples d'une gare.",
        ],
        "intro": (
            "En Allemagne, se déplacer est un savoir-faire de survie : le ticket de "
            "bus s'achète à la machine, le train se prend avec un quai précis, et le "
            "vélo fait partie du paysage. Cette leçon donne les moyens de transport, "
            "la préposition qui va avec chacun (**mit dem**, **mit der**, **zu "
            "Fuß**), et les phrases pour acheter un billet."
        ),
        "explication": [
            {
                "titre": "1. Les moyens de transport et leur préposition",
                "texte": (
                    "La règle : **mit + datif** pour tout moyen de transport, sauf "
                    "« à pied » qui se dit **zu Fuß**.\n\n"
                    "| Moyen | Allemand | Préposition |\n|---|---|---|\n"
                    "| le bus | **der Bus** | mit dem Bus |\n"
                    "| le train | **der Zug** | mit dem Zug |\n"
                    "| le métro | **die U-Bahn** | mit der U-Bahn |\n"
                    "| le tramway | **die Straßenbahn** | mit der Straßenbahn |\n"
                    "| le vélo | **das Fahrrad** | mit dem Fahrrad |\n"
                    "| la voiture | **das Auto** | mit dem Auto |\n"
                    "| l'avion | **das Flugzeug** | mit dem Flugzeug |\n"
                    "| à pied | — | **zu Fuß** |\n\n"
                    "**mit** entraîne toujours le datif : der → dem, die → der, das → dem. "
                    "C'est l'une des rares prépositions dont le cas ne change jamais."
                ),
            },
            {
                "titre": "2. Acheter un billet",
                "texte": (
                    "Formules essentielles :\n\n"
                    "- **Eine Fahrkarte nach …, bitte.** — Un billet pour …, s'il vous plaît.\n"
                    "- **Einfach oder hin und zurück?** — Aller simple ou aller-retour ?\n"
                    "- **Einfach, bitte.** — Aller simple, s'il vous plaît.\n"
                    "- **Hin und zurück, bitte.** — Aller-retour, s'il vous plaît.\n"
                    "- **Was kostet das?** — Combien ça coûte ?\n"
                    "- **Wann fährt der nächste Zug?** — Quand part le prochain train ?\n"
                    "- **Von welchem Gleis?** — De quel quai ?\n\n"
                    "Le mot **Gleis** (quai de train) est indispensable dans une gare "
                    "allemande : toutes les annonces le répètent."
                ),
            },
            {
                "titre": "3. Dire sa durée et son itinéraire",
                "texte": (
                    "Pour dire combien de temps on met : **Ich brauche … Minuten** ou "
                    "**Es dauert … Minuten**.\n\n"
                    "- *Ich fahre zwanzig Minuten mit dem Bus.*\n"
                    "- *Ich brauche eine halbe Stunde.* — J'ai besoin d'une demi-heure.\n"
                    "- *Es dauert zehn Minuten.* — Cela prend dix minutes.\n\n"
                    "Expressions de fréquence : **jeden Tag** (chaque jour), "
                    "**morgens** (le matin), **abends** (le soir), **immer** "
                    "(toujours), **manchmal** (parfois), **nie** (jamais).\n\n"
                    "- *Ich fahre jeden Tag mit dem Rad zur Arbeit.* — Je vais chaque "
                    "jour au travail à vélo."
                ),
            },
            {
                "titre": "4. Comprendre les annonces d'une gare",
                "texte": (
                    "Les annonces allemandes suivent toujours le même ordre :\n\n"
                    "1. **Der Zug nach Berlin** (le train pour Berlin)\n"
                    "2. **fährt um 14:30 Uhr** (part à 14h30)\n"
                    "3. **von Gleis 5** (du quai 5)\n"
                    "4. **ein** (entre en gare) ou **ab** (part)\n\n"
                    "Exemple complet : *Der Zug nach Berlin fährt um 14:30 Uhr von "
                    "Gleis 5 ein.*\n\n"
                    "Deux mots à connaître absolument : **einsteigen** (monter) et "
                    "**aussteigen** (descendre). Et en cas de retard : "
                    "**Verspätung** (retard) — *Der Zug hat zehn Minuten Verspätung.*"
                ),
            },
            {
                "titre": "5. à / chez avec zu + datif",
                "texte": (
                    "Pour dire où l'on va (chez une personne, à un lieu précis) : "
                    "**zu + datif**.\n\n"
                    "- *Ich fahre **zur** Arbeit.* (die Arbeit → zur)\n"
                    "- *Ich gehe **zum** Arzt.* (der Arzt → zum)\n"
                    "- *Ich fahre **zu** meiner Familie.*\n"
                    "- ***Zum** Bahnhof*, ***zur** Post*, ***zum** Markt*\n\n"
                    "Contractions obligatoires dans l'usage : **zu + dem = zum**, "
                    "**zu + der = zur**.\n\n"
                    "Attention : on dit **nach** + ville ou pays (nach Berlin, nach "
                    "Deutschland), mais **zu** pour une personne ou un lieu précis."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — transports et horaires",
            "points": [
                {"son": "U-Bahn / Ü", "explication": "U se prononce « ou », ü se situe "
                                                     "entre « u » et « i ».",
                 "exemples": ["U-Bahn → OU-ban", "Zug → tsoug", "fünf → fünf"]},
                {"son": "ie", "explication": "« i » long.",
                 "exemples": ["die → dii", "fahren → FA-ren", "Gleis → glaïss"]},
                {"son": "ei", "explication": "« aï ».",
                 "exemples": ["Gleis → glaïss", "einfach → AÏN-fakh", "zwei → tswaï"]},
                {"son": "ä", "explication": "« è » ouvert.",
                 "exemples": ["Fähre → FÈ-re", "Straßenbahn → CHTRA-sseu-ban", "spät → chpète"]},
                {"son": "v", "explication": "« f ».",
                 "exemples": ["von → fon", "vier → fir", "voll → fol"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — transports",
            "entrees": [
                {"de": "der Bus, -se", "fr": "le bus",
                 "exemple": "Ich fahre mit dem Bus.", "exemple_fr": "Je prends le bus."},
                {"de": "der Zug, -̈e", "fr": "le train",
                 "exemple": "Der Zug fährt um acht Uhr.", "exemple_fr": "Le train part à huit heures."},
                {"de": "die U-Bahn, -en", "fr": "le métro",
                 "exemple": "Nehmen Sie die U-Bahn.", "exemple_fr": "Prenez le métro."},
                {"de": "die Straßenbahn, -en", "fr": "le tramway",
                 "exemple": "Die Straßenbahn kommt gleich.", "exemple_fr": "Le tramway arrive tout de suite."},
                {"de": "das Fahrrad, -̈er", "fr": "le vélo",
                 "exemple": "Ich fahre mit dem Fahrrad.", "exemple_fr": "Je prends le vélo."},
                {"de": "das Auto, -s", "fr": "la voiture",
                 "exemple": "Wir fahren mit dem Auto.", "exemple_fr": "Nous y allons en voiture."},
                {"de": "das Flugzeug, -e", "fr": "l'avion",
                 "exemple": "Ich fliege mit dem Flugzeug.", "exemple_fr": "Je voyage en avion."},
                {"de": "die Fahrkarte, -n", "fr": "le billet",
                 "exemple": "Eine Fahrkarte nach Berlin, bitte.", "exemple_fr": "Un billet pour Berlin, s'il vous plaît."},
                {"de": "das Gleis, -e", "fr": "le quai",
                 "exemple": "Der Zug fährt von Gleis 5.", "exemple_fr": "Le train part du quai 5."},
                {"de": "einsteigen (steigt ein)", "fr": "monter (dans un véhicule)",
                 "exemple": "Bitte einsteigen!", "exemple_fr": "Montez, s'il vous plaît !"},
                {"de": "aussteigen (steigt aus)", "fr": "descendre",
                 "exemple": "Wir steigen am Bahnhof aus.", "exemple_fr": "Nous descendons à la gare."},
                {"de": "fahren (fährt)", "fr": "aller (en véhicule), rouler",
                 "exemple": "Ich fahre zur Arbeit.", "exemple_fr": "Je vais au travail."},
                {"de": "fliegen (fliegt)", "fr": "voler, prendre l'avion",
                 "exemple": "Wir fliegen nach Berlin.", "exemple_fr": "Nous prenons l'avion pour Berlin."},
                {"de": "die Haltestelle, -n", "fr": "l'arrêt",
                 "exemple": "Die Haltestelle ist da vorne.", "exemple_fr": "L'arrêt est là-bas devant."},
                {"de": "die Verspätung, -en", "fr": "le retard",
                 "exemple": "Der Zug hat Verspätung.", "exemple_fr": "Le train a du retard."},
                {"de": "pünktlich", "fr": "à l'heure, ponctuel",
                 "exemple": "Der Zug ist pünktlich.", "exemple_fr": "Le train est à l'heure."},
                {"de": "umsteigen (steigt um)", "fr": "changer (de train, de bus)",
                 "exemple": "Sie müssen umsteigen.", "exemple_fr": "Vous devez changer."},
                {"de": "die Minute, -n", "fr": "la minute",
                 "exemple": "Zehn Minuten mit dem Rad.", "exemple_fr": "Dix minutes à vélo."},
                {"de": "die Stunde, -n", "fr": "l'heure (durée)",
                 "exemple": "Eine halbe Stunde.", "exemple_fr": "Une demi-heure."},
                {"de": "dauern (dauert)", "fr": "durer",
                 "exemple": "Es dauert eine Stunde.", "exemple_fr": "Cela prend une heure."},
            ],
        },
        "erreurs": [
            {"faux": "Ich fahre mit der Bus.", "juste": "Ich fahre mit dem Bus.",
             "pourquoi": "Bus est masculin (der Bus) : mit + datif → mit dem Bus."},
            {"faux": "Ich gehe mit Fuß.", "juste": "Ich gehe zu Fuß.",
             "pourquoi": "Pour la marche, la locution est fixe : zu Fuß, jamais « mit Fuß »."},
            {"faux": "Ich fahre nach der Arbeit.", "juste": "Ich fahre zur Arbeit.",
             "pourquoi": "nach s'emploie pour une ville ou un pays sans article ; pour un lieu précis, on dit zu + datif : zur Arbeit."},
            {"faux": "Der Zug hat zehn Minuten spät.", "juste": "Der Zug hat zehn Minuten Verspätung.",
             "pourquoi": "« En retard » se dit avec le nom Verspätung : dix minutes de retard."},
        ],
        "dialogue": {
            "titre": "Am Fahrkartenautomaten",
            "presentation": ("À la machine à billets d'une station de métro à Hambourg, "
                             "une voyageuse demande de l'aide. Vouvoiement."),
            "lignes": [
                {"qui": "Ravaka", "de": "Entschuldigung, können Sie mir helfen?",
                 "fr": "Excusez-moi, pouvez-vous m'aider ?"},
                {"qui": "Der Mann", "de": "Natürlich. Wohin möchten Sie fahren?",
                 "fr": "Bien sûr. Où souhaitez-vous aller ?"},
                {"qui": "Ravaka", "de": "Zum Hauptbahnhof. Was kostet die Fahrkarte?",
                 "fr": "À la gare centrale. Combien coûte le billet ?"},
                {"qui": "Der Mann", "de": "Drei Euro zwanzig. Einfach oder hin und zurück?",
                 "fr": "Trois euros vingt. Aller simple ou aller-retour ?"},
                {"qui": "Ravaka", "de": "Einfach, bitte. Von welchem Gleis fährt der Zug?",
                 "fr": "Aller simple, s'il vous plaît. De quel quai part le train ?"},
                {"qui": "Der Mann", "de": "Das ist die U-Bahn, nicht der Zug. Gleis zwei.",
                 "fr": "C'est le métro, pas le train. Quai deux."},
                {"qui": "Ravaka", "de": "Ah, danke. Und wie lange dauert die Fahrt?",
                 "fr": "Ah, merci. Et combien de temps dure le trajet ?"},
                {"qui": "Der Mann", "de": "Zehn Minuten. Der nächste Zug kommt in fünf Minuten.",
                 "fr": "Dix minutes. Le prochain train arrive dans cinq minutes."},
                {"qui": "Ravaka", "de": "Perfekt, vielen Dank!",
                 "fr": "Parfait, merci beaucoup !"},
            ],
            "explications": [
                {"expression": "Wohin möchten Sie fahren?", "sens": "Où souhaitez-vous aller ?",
                 "note": "wohin = vers où (mouvement). Pour un lieu où l'on est : wo."},
                {"expression": "hin und zurück", "sens": "aller-retour",
                 "note": "Locution figée, comme « einfach » pour l'aller simple."},
                {"expression": "die Fahrt", "sens": "le trajet",
                 "note": "Nom dérivé de fahren. « Gute Fahrt! » = bon voyage (en véhicule)."},
                {"expression": "in fünf Minuten", "sens": "dans cinq minutes",
                 "note": "in + datif marque un délai futur : in einer Stunde = dans une heure."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Am Fahrkartenautomaten',
                "presentation": (
                    "À la machine à billets d'une station de métro à Hambourg, une voyageuse demande de l'aide. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Ravaka', "de": 'Entschuldigung, können Sie mir helfen?', "fr": "Excusez-moi, pouvez-vous m'aider ?"},
                    {"qui": 'Der Mann', "de": 'Natürlich. Wohin möchten Sie fahren?', "fr": 'Bien sûr. Où souhaitez-vous aller ?'},
                    {"qui": 'Ravaka', "de": 'Zum Hauptbahnhof. Was kostet die Fahrkarte?', "fr": 'À la gare centrale. Combien coûte le billet ?'},
                    {"qui": 'Der Mann', "de": 'Drei Euro zwanzig. Einfach oder hin und zurück?', "fr": 'Trois euros vingt. Aller simple ou aller-retour ?'},
                    {"qui": 'Ravaka', "de": 'Einfach, bitte. Von welchem Gleis fährt der Zug?', "fr": "Aller simple, s'il vous plaît. De quel quai part le train ?"},
                    {"qui": 'Der Mann', "de": 'Das ist die U-Bahn, nicht der Zug. Gleis zwei.', "fr": "C'est le métro, pas le train. Quai deux."},
                    {"qui": 'Ravaka', "de": 'Ah, danke. Und wie lange dauert die Fahrt?', "fr": 'Ah, merci. Et combien de temps dure le trajet ?'},
                    {"qui": 'Der Mann', "de": 'Zehn Minuten. Der nächste Zug kommt in fünf Minuten.', "fr": 'Dix minutes. Le prochain train arrive dans cinq minutes.'},
                    {"qui": 'Ravaka', "de": 'Perfekt, vielen Dank!', "fr": 'Parfait, merci beaucoup !'},
                ],
                "explications": [
                    {"expression": 'Wohin möchten Sie fahren?', "sens": 'Où souhaitez-vous aller ?', "note": "wohin = vers où (mouvement). Pour un lieu où l'on est : wo."},
                    {"expression": 'hin und zurück', "sens": 'aller-retour', "note": "Locution figée, comme « einfach » pour l'aller simple."},
                    {"expression": 'die Fahrt', "sens": 'le trajet', "note": 'Nom dérivé de fahren. « Gute Fahrt! » = bon voyage (en véhicule).'},
                    {"expression": 'in fünf Minuten', "sens": 'dans cinq minutes', "note": 'in + datif marque un délai futur : in einer Stunde = dans une heure.'},
                ],
            },
            {
                "titre": 'Der tägliche Weg zur Arbeit',
                "presentation": (
                    "Deux collègues parlent de leur trajet quotidien, dans la cuisine de l'entreprise. Tutoiement."
                ),
                "lignes": [
                    {"qui": 'Tim', "de": 'Wie kommst du eigentlich zur Arbeit?', "fr": 'Comment viens-tu au travail, au fait ?'},
                    {"qui": 'Fara', "de": 'Mit der Straßenbahn. Und du?', "fr": 'En tramway. Et toi ?'},
                    {"qui": 'Tim', "de": 'Mit dem Fahrrad. Das dauert nur fünfzehn Minuten.', "fr": 'À vélo. Ça ne prend que quinze minutes.'},
                    {"qui": 'Fara', "de": 'Fünfzehn Minuten? Ich brauche eine halbe Stunde!', "fr": 'Quinze minutes ? Moi, il me faut une demi-heure !'},
                    {"qui": 'Tim', "de": 'Nimm doch die U-Bahn. Das ist schneller.', "fr": "Prends donc le métro. C'est plus rapide."},
                    {"qui": 'Fara', "de": 'Die U-Bahn ist immer voll am Morgen.', "fr": 'Le métro est toujours bondé le matin.'},
                    {"qui": 'Tim', "de": 'Dann fahr doch mit dem Rad!', "fr": 'Alors va à vélo !'},
                    {"qui": 'Fara', "de": 'Gute Idee. Ich probiere es morgen.', "fr": "Bonne idée. Je l'essaie demain."},
                ],
                "explications": [
                    {"expression": 'eigentlich', "sens": 'au fait, en réalité', "note": "Petit mot très fréquent à l'oral, sans traduction fixe. Adoucit la question."},
                    {"expression": 'nur', "sens": 'seulement', "note": "Se place avant le nombre ou l'expression qu'il limite."},
                    {"expression": 'doch', "sens": 'donc (pour insister)', "note": "Ici, doch n'est pas la réponse « si » : il renforce le conseil. Très fréquent à l'oral."},
                ],
            },
        ],
        "resume": (
            "Tout moyen de transport se dit avec **mit + datif** : mit dem Bus, mit "
            "der U-Bahn, mit dem Fahrrad. Seule exception : **zu Fuß**. Pour aller "
            "chez quelqu'un ou à un lieu précis, on emploie **zu + datif** : zum "
            "Bahnhof, zur Arbeit. Pour une ville ou un pays : nach Berlin. À la "
            "gare : Eine Fahrkarte nach … · Einfach oder hin und zurück? · Von "
            "welchem Gleis? Et les deux verbes du voyage : einsteigen (monter), "
            "aussteigen (descendre)."
        ),
        "essentiel": [
            "mit dem Bus · mit der U-Bahn · mit dem Fahrrad · zu Fuß",
            "zu + datif : zum Bahnhof, zur Arbeit — nach + ville : nach Berlin",
            "Eine Fahrkarte nach …, bitte. · Einfach oder hin und zurück?",
            "Von welchem Gleis? · Der Zug hat Verspätung.",
            "einsteigen (monter) / aussteigen (descendre) / umsteigen (changer)",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c03-l03",
        "ordre": 3,
        "minutes": 28,
        "titre_de": "Hamburg entdecken — Sehenswürdigkeiten und Aktivitäten",
        "titre_fr": "Découvrir Hambourg — Sites et activités",
        "objectifs": [
            "Présenter une ville et ses lieux importants.",
            "Proposer une activité et réagir à une proposition.",
            "Employer l'impératif du tutoiement.",
            "Utiliser möchten pour exprimer un souhait avec politesse.",
        ],
        "intro": (
            "Visiter une ville, c'est aussi en parler : proposer une sortie, accepter, "
            "refuser poliment, demander l'heure de fermeture. Cette leçon prend "
            "Hambourg comme décor — son port, ses lacs, son marché aux poissons — "
            "et donne les structures pour organiser une journée."
        ),
        "explication": [
            {
                "titre": "1. Les lieux d'une ville",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Hafen, -̈** | le port |\n"
                    "| **das Museum, Museen** | le musée |\n"
                    "| **die Kirche, -n** | l'église |\n"
                    "| **das Rathaus, -̈er** | l'hôtel de ville |\n"
                    "| **der Park, -s** | le parc |\n"
                    "| **der See, -n** | le lac |\n"
                    "| **die Altstadt** | la vieille ville |\n"
                    "| **der Turm, -̈e** | la tour |\n"
                    "| **das Schloss, -̈er** | le château |\n"
                    "| **der Markt, -̈e** | le marché |\n\n"
                    "Ces noms s'emploient avec les prépositions de lieu : **am Hafen** "
                    "(au port), **im Museum** (au musée), **in der Altstadt** (dans la "
                    "vieille ville)."
                ),
            },
            {
                "titre": "2. Proposer une activité",
                "texte": (
                    "Quatre formules, du plus direct au plus poli :\n\n"
                    "- **Wir können … gehen.** — On peut aller … : *Wir können ins "
                    "Museum gehen.*\n"
                    "- **Wollen wir …?** — On … ? : *Wollen wir schwimmen gehen?*\n"
                    "- **Hast du Lust, … zu …?** — Tu as envie de … ? : *Hast du Lust, "
                    "ins Kino zu gehen?*\n"
                    "- **Möchtest du …?** — Voudrais-tu … ? : *Möchtest du einen Kaffee "
                    "trinken?*\n\n"
                    "L'infinitif **gehen** se place à la fin : *Wir können ins Kino "
                    "gehen.* C'est la même règle qu'avec les verbes de modalité."
                ),
            },
            {
                "titre": "3. Réagir : accepter et refuser",
                "texte": (
                    "**Accepter :**\n"
                    "- **Ja, gern!** — Oui, volontiers !\n"
                    "- **Gute Idee!** — Bonne idée !\n"
                    "- **Das klingt gut.** — Ça a l'air bien.\n"
                    "- **Abgemacht!** — D'accord ! (familier)\n\n"
                    "**Refuser poliment :**\n"
                    "- **Leider kann ich nicht.** — Malheureusement, je ne peux pas.\n"
                    "- **Ich habe keine Zeit.** — Je n'ai pas le temps.\n"
                    "- **Das ist lieb, aber …** — C'est gentil, mais …\n\n"
                    "Le mot **leider** (malheureusement) est la politesse de base pour "
                    "refuser : il adoucit le refus sans le rendre ambigu."
                ),
            },
            {
                "titre": "4. L'impératif du tutoiement",
                "texte": (
                    "À l'impératif avec **du**, le verbe perd sa terminaison **-st** :\n\n"
                    "- gehen → **Geh!** (*Geh geradeaus!*)\n"
                    "- kommen → **Komm!** (*Komm her!*)\n"
                    "- machen → **Mach!** (*Mach das nicht!*)\n"
                    "- warten → **Warte!** (*Warte hier!*)\n\n"
                    "Les verbes irréguliers changent de voyelle et **n'ont pas de -e** :\n\n"
                    "- nehmen → **Nimm!** (*Nimm den Bus!*)\n"
                    "- essen → **Iss!** (*Iss etwas!*)\n"
                    "- lesen → **Lies!** (*Lies das Buch!*)\n"
                    "- fahren → **Fahr!** (*Fahr langsam!*)\n\n"
                    "Pour le pluriel familier (ihr) : **Geht**, **Kommt**, **Nehmt**. "
                    "Pour l'impératif de politesse : **Gehen Sie**."
                ),
            },
            {
                "titre": "5. möchten — le souhait poli",
                "texte": (
                    "**möchten** (souhaiter) est le verbe de la politesse : on l'emploie "
                    "pour commander ou proposer.\n\n"
                    "ich **möchte** · du **möchtest** · er/sie/es **möchte** · wir "
                    "**möchten** · ihr **möchtet** · sie/Sie **möchten**\n\n"
                    "Exemples :\n"
                    "- *Ich möchte einen Kaffee.* — Je voudrais un café.\n"
                    "- *Möchten Sie etwas trinken?* — Voulez-vous boire quelque chose ?\n"
                    "- *Wir möchten ins Museum gehen.* — Nous voudrions aller au musée.\n\n"
                    "möchten est suivi d'un **accusatif** s'il y a un nom : einen "
                    "Kaffee, eine Fahrkarte, ein Zimmer."
                ),
            },
            {
                "titre": "6. Die Monate und die Jahreszeiten",
                "texte": (
                    "Les douze mois sont tous **masculins** : *der Januar, der "
                    "Februar, der März, der April, der Mai, der Juni, der Juli, der "
                    "August, der September, der Oktober, der November, der Dezember*.\n\n"
                    "On les emploie avec **im** (in + dem) :\n"
                    "- *Im Januar ist es kalt.* — En janvier, il fait froid.\n"
                    "- *Im Juli fahren wir nach Hamburg.* — En juillet, nous allons à Hambourg.\n"
                    "- *Der Film kommt im Oktober.* — Le film sort en octobre.\n\n"
                    "**Les quatre saisons**\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Frühling** (ou *das Frühjahr*) | le printemps |\n"
                    "| **der Sommer** | l'été |\n"
                    "| **der Herbst** | l'automne |\n"
                    "| **der Winter** | l'hiver |\n\n"
                    "Même construction : *im Sommer*, *im Winter*.\n\n"
                    "**Attention, deux mots différents pour la même idée :**\n"
                    "- **der Monat** = le mois (du calendrier) : *Der Monat Mai hat 31 Tage.*\n"
                    "- **die Monate** (pl.) = les mois.\n"
                    "Et **die Jahreszeit, -en** = la saison : *der Sommer ist meine "
                    "Lieblingsjahreszeit* (ma saison préférée).\n\n"
                    "**Situer dans le temps** :\n"
                    "- *seit einem Monat* — depuis un mois\n"
                    "- *vor zwei Wochen* — il y a deux semaines\n"
                    "- *nächsten Sommer* — l'été prochain\n"
                    "- *letzten Winter* — l'hiver dernier\n\n"
                    "**Repères culturels** : en Allemagne, *der Karneval* (février), "
                    "les *Osterferien* (vacances de Pâques), *der Weihnachtsmarkt* "
                    "(marché de Noël, en décembre) et la *Silvester* (Saint-Sylvestre, "
                    "le 31 décembre)."
                ),
            },
            {
                "titre": "7. Adjektiv mit sein — décrire avec l'adjectif",
                "texte": (
                    "En allemand, l'adjectif qui suit **sein** ne prend **aucune "
                    "terminaison** : il reste à sa forme de dictionnaire.\n\n"
                    "- *Die Altstadt ist **schön**.* — La vieille ville est belle.\n"
                    "- *Der Hafen ist **groß**.* — Le port est grand.\n"
                    "- *Die Museen sind **interessant**.* — Les musées sont intéressants.\n"
                    "- *Das Ticket ist **teuer**.* — Le billet est cher.\n"
                    "- *Die Straßen sind **sauber**.* — Les rues sont propres.\n\n"
                    "**C'est une chance pour un débutant** : il n'y a qu'une forme à "
                    "apprendre par adjectif. Les terminaisons n'apparaissent que "
                    "lorsque l'adjectif est **devant** le nom : *die schön**e** "
                    "Altstadt* — point plus avancé, à voir au chapitre 11.\n\n"
                    "**Adjectifs utiles pour décrire une ville** :\n"
                    "| Allemand | Français | Contraste |\n|---|---|---|\n"
                    "| **groß** | grand | klein |\n"
                    "| **schön** | beau | hässlich |\n"
                    "| **alt** | vieux | neu |\n"
                    "| **teuer** | cher | billig / günstig |\n"
                    "| **voll** | plein | leer |\n"
                    "| **laut** | bruyant | leise |\n"
                    "| **sauber** | propre | schmutzig |\n"
                    "| **bekannt** | connu | unbekannt |\n\n"
                    "**Nuance culturelle** : **günstig** (avantageux) est plus élégant "
                    "que **billig** (bon marché), qui peut suggérer « de mauvaise "
                    "qualité ». Dans un commentaire, on écrit *günstig*.\n\n"
                    "**Superlatif simple** : *am schönsten* (le plus beau) — *Der "
                    "Hafen ist am schönsten am Abend.*"
                ),
            },

            {
                "titre": "8. Lange und kurze Vokale — voyelles longues et courtes",
                "texte": (
                    "La longueur d'une voyelle change le sens du mot : c'est la "
                    "difficulté principale de la prononciation allemande, bien plus "
                    "que les sons eux-mêmes.\n\n"
                    "**Une voyelle est longue** quand :\n"
                    "1. elle est **doublée** : *Saal, Meer, Boot*\n"
                    "2. elle est suivie d'un **h muet** : *fahren, Uhr, sehen*\n"
                    "3. elle est suivie d'**une seule consonne** : *Tag* (a long), "
                    "*gut* (u long), *rot* (o long)\n"
                    "4. elle est un **ie** : *Bier, vier, die*\n\n"
                    "**Une voyelle est courte** quand elle est suivie de **deux "
                    "consonnes ou plus** : *Stadt* (a bref), *schnell* (e bref), "
                    "*Museum* (u bref), *Hafen* (a long, une seule consonne).\n\n"
                    "**Paires à comparer** :\n"
                    "| Long | Court |\n|---|---|\n"
                    "| **Stadt** [a bref] — la ville | **Saal** [a long] — la salle |\n"
                    "| **Bett** [e bref] — le lit | **Beet** [e long] — le parterre |\n"
                    "| **offen** [o bref] — ouvert | **Ofen** [o long] — le four |\n\n"
                    "**Conséquence pratique** : un mauvais allongement ne rend pas le "
                    "mot incompréhensible, mais il signale immédiatement un accent. "
                    "En écoutant, repérez le **h muet** et les **doubles voyelles** — "
                    "ce sont les marques écrites les plus fiables de l'allongement."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — la ville",
            "points": [
                {"son": "H majuscule (Hafen)", "explication": "Le h initial est soufflé, "
                                                             "presque comme en anglais.",
                 "exemples": ["Hafen → HA-fen", "Hamburg → HAM-bourg", "Hotel → ho-TEL"]},
                {"son": "-er final", "explication": "Un « a » léger.",
                 "exemples": ["Museum → mou-ZÉ-oum", "Kirche → KIR-che", "Turm → tourm"]},
                {"son": "ch après i/e", "explication": "Chuintement fin.",
                 "exemples": ["Kirche → KIR-che", "ich → ih-ch", "besuchen → bé-ZOU-chen"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["Turm → tourm", "fünf → fünf", "möchten → MÖCH-ten"]},
                {"son": "ö", "explication": "Arrondir les lèvres sur un « e ».",
                 "exemples": ["möchten → MÖCH-ten", "schön → cheune", "Köln → keuln"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — tourisme et sorties",
            "entrees": [
                {"de": "besuchen (besucht)", "fr": "visiter (un lieu, une personne)",
                 "exemple": "Ich besuche das Museum.", "exemple_fr": "Je visite le musée."},
                {"de": "der Hafen, -̈", "fr": "le port",
                 "exemple": "Der Hafen ist berühmt.", "exemple_fr": "Le port est célèbre."},
                {"de": "das Museum, Museen", "fr": "le musée",
                 "exemple": "Das Museum ist heute geschlossen.", "exemple_fr": "Le musée est fermé aujourd'hui."},
                {"de": "die Kirche, -n", "fr": "l'église",
                 "exemple": "Die Kirche ist alt.", "exemple_fr": "L'église est ancienne."},
                {"de": "der See, -n", "fr": "le lac",
                 "exemple": "Wir schwimmen im See.", "exemple_fr": "Nous nageons dans le lac."},
                {"de": "der Park, -s", "fr": "le parc",
                 "exemple": "Im Park gibt es viele Bäume.", "exemple_fr": "Dans le parc, il y a beaucoup d'arbres."},
                {"de": "die Altstadt", "fr": "la vieille ville",
                 "exemple": "Die Altstadt ist schön.", "exemple_fr": "La vieille ville est belle."},
                {"de": "der Markt, -̈e", "fr": "le marché",
                 "exemple": "Am Sonntag ist Markt.", "exemple_fr": "Le dimanche, il y a le marché."},
                {"de": "berühmt", "fr": "célèbre",
                 "exemple": "Hamburg ist berühmt für den Hafen.", "exemple_fr": "Hambourg est célèbre pour son port."},
                {"de": "schön", "fr": "beau",
                 "exemple": "Die Stadt ist sehr schön.", "exemple_fr": "La ville est très belle."},
                {"de": "die Sehenswürdigkeit, -en", "fr": "le monument, le site touristique",
                 "exemple": "Welche Sehenswürdigkeiten gibt es hier?",
                 "exemple_fr": "Quels sites touristiques y a-t-il ici ?"},
                {"de": "geöffnet / geschlossen", "fr": "ouvert / fermé",
                 "exemple": "Das Museum ist bis 18 Uhr geöffnet.",
                 "exemple_fr": "Le musée est ouvert jusqu'à 18 h."},
                {"de": "die Eintrittskarte, -n", "fr": "le billet d'entrée",
                 "exemple": "Eine Eintrittskarte, bitte.", "exemple_fr": "Un billet d'entrée, s'il vous plaît."},
                {"de": "die Lust", "fr": "l'envie",
                 "exemple": "Hast du Lust?", "exemple_fr": "Tu as envie ?"},
                {"de": "leider", "fr": "malheureusement",
                 "exemple": "Leider habe ich keine Zeit.", "exemple_fr": "Malheureusement, je n'ai pas le temps."},
                {"de": "zusammen", "fr": "ensemble",
                 "exemple": "Wir gehen zusammen.", "exemple_fr": "Nous y allons ensemble."},
                {"de": "warten (wartet)", "fr": "attendre",
                 "exemple": "Warte hier!", "exemple_fr": "Attends ici !"},
                {"de": "treffen (trifft)", "fr": "rencontrer, retrouver",
                 "exemple": "Wir treffen uns um acht.", "exemple_fr": "On se retrouve à huit heures."},
                {"de": "der Vorschlag, -̈e", "fr": "la proposition",
                 "exemple": "Das ist ein guter Vorschlag.", "exemple_fr": "C'est une bonne proposition."},
                {"de": "die Idee, -n", "fr": "l'idée",
                 "exemple": "Gute Idee!", "exemple_fr": "Bonne idée !"},
                {"de": "der Januar", "fr": "janvier",
                 "exemple": "Im Januar ist es sehr kalt.", "exemple_fr": "En janvier, il fait très froid."},
                {"de": "der Februar", "fr": "février",
                 "exemple": "Im Februar gibt es Karneval.", "exemple_fr": "En février, il y a le carnaval."},
                {"de": "der März", "fr": "mars",
                 "exemple": "Der Frühling beginnt im März.", "exemple_fr": "Le printemps commence en mars."},
                {"de": "der April", "fr": "avril",
                 "exemple": "Im April regnet es oft.", "exemple_fr": "En avril, il pleut souvent."},
                {"de": "der Mai", "fr": "mai",
                 "exemple": "Im Mai fahren wir ans Meer.", "exemple_fr": "En mai, nous allons à la mer."},
                {"de": "der Juni", "fr": "juin",
                 "exemple": "Im Juni ist es hell bis 22 Uhr.", "exemple_fr": "En juin, il fait jour jusqu'à 22 h."},
                {"de": "der Juli", "fr": "juillet",
                 "exemple": "Der Juli ist der wärmste Monat.", "exemple_fr": "Juillet est le mois le plus chaud."},
                {"de": "der August", "fr": "août",
                 "exemple": "Im August haben wir Ferien.", "exemple_fr": "En août, nous sommes en vacances."},
                {"de": "der September", "fr": "septembre",
                 "exemple": "Im September ist es noch warm.", "exemple_fr": "En septembre, il fait encore chaud."},
                {"de": "der Oktober", "fr": "octobre",
                 "exemple": "Im Oktober sind die Blätter rot.", "exemple_fr": "En octobre, les feuilles sont rouges."},
                {"de": "der November", "fr": "novembre",
                 "exemple": "Der November ist grau und kalt.", "exemple_fr": "Novembre est gris et froid."},
                {"de": "der Dezember", "fr": "décembre",
                 "exemple": "Im Dezember gibt es Weihnachtsmärkte.", "exemple_fr": "En décembre, il y a des marchés de Noël."},
                {"de": "der Frühling", "fr": "le printemps",
                 "exemple": "Im Frühling blühen die Blumen.", "exemple_fr": "Au printemps, les fleurs fleurissent."},
                {"de": "der Sommer", "fr": "l'été",
                 "exemple": "Der Sommer ist meine Lieblingsjahreszeit.", "exemple_fr": "L'été est ma saison préférée."},
                {"de": "der Herbst", "fr": "l'automne",
                 "exemple": "Im Herbst regnet es viel.", "exemple_fr": "En automne, il pleut beaucoup."},
                {"de": "der Winter", "fr": "l'hiver",
                 "exemple": "Im Winter schneit es in Hamburg selten.", "exemple_fr": "En hiver, il neige rarement à Hambourg."},
                {"de": "der Monat, -e", "fr": "le mois",
                 "exemple": "Der Monat Mai hat 31 Tage.", "exemple_fr": "Le mois de mai a 31 jours."},
                {"de": "die Jahreszeit, -en", "fr": "la saison",
                 "exemple": "Es gibt vier Jahreszeiten.", "exemple_fr": "Il y a quatre saisons."},
                {"de": "im Januar", "fr": "en janvier",
                 "exemple": "Im Januar bin ich in Berlin.", "exemple_fr": "En janvier, je suis à Berlin."},
                {"de": "nächsten Sommer", "fr": "l'été prochain",
                 "exemple": "Nächsten Sommer machen wir Urlaub.", "exemple_fr": "L'été prochain, nous partons en vacances."},
                {"de": "groß", "fr": "grand",
                 "exemple": "Der Hafen ist groß.", "exemple_fr": "Le port est grand."},
                {"de": "klein", "fr": "petit",
                 "exemple": "Die Altstadt ist klein, aber schön.", "exemple_fr": "La vieille ville est petite mais belle."},
                {"de": "alt / neu", "fr": "vieux / neuf",
                 "exemple": "Die Kirche ist alt, das Museum ist neu.",
                 "exemple_fr": "L'église est vieille, le musée est neuf."},
                {"de": "teuer / günstig", "fr": "cher / avantageux",
                 "exemple": "Das Ticket ist teuer, aber das Museum ist günstig.",
                 "exemple_fr": "Le billet est cher, mais le musée est bon marché."},
                {"de": "laut / leise", "fr": "bruyant / silencieux",
                 "exemple": "Die Straße ist laut, der Park ist leise.",
                 "exemple_fr": "La rue est bruyante, le parc est calme."},
                {"de": "sauber / schmutzig", "fr": "propre / sale",
                 "exemple": "Der Bahnhof ist sauber.", "exemple_fr": "La gare est propre."},
                {"de": "bekannt", "fr": "connu",
                 "exemple": "Hamburg ist bekannt für den Hafen.", "exemple_fr": "Hambourg est connu pour son port."},
                {"de": "voll / leer", "fr": "plein / vide",
                 "exemple": "Am Abend ist der Platz voll.", "exemple_fr": "Le soir, la place est pleine."},
                {"de": "interessant", "fr": "intéressant",
                 "exemple": "Die Ausstellung ist interessant.", "exemple_fr": "L'exposition est intéressante."},
                {"de": "am schönsten", "fr": "le plus beau",
                 "exemple": "Der Hafen ist am Abend am schönsten.",
                 "exemple_fr": "Le port est le plus beau le soir."},
                {"de": "die Stadt, -̈e", "fr": "la ville",
                 "exemple": "Die Stadt ist groß.", "exemple_fr": "La ville est grande."},
                {"de": "der Platz, -̈e", "fr": "la place",
                 "exemple": "Der Platz ist am Sonntag voll.", "exemple_fr": "La place est pleine le dimanche."},
                {"de": "sauber", "fr": "propre",
                 "exemple": "Die Straßen sind sauber.", "exemple_fr": "Les rues sont propres."},
                {"de": "der Stadtteil, -e", "fr": "le quartier",
                 "exemple": "Die Altstadt ist ein Stadtteil.", "exemple_fr": "La vieille ville est un quartier."},
                {"de": "die Aussicht, -en", "fr": "la vue",
                 "exemple": "Die Aussicht ist wunderbar.", "exemple_fr": "La vue est magnifique."},
                {"de": "wunderbar", "fr": "magnifique",
                 "exemple": "Der Blick auf den Hafen ist wunderbar.",
                 "exemple_fr": "La vue sur le port est magnifique."},
                {"de": "hässlich", "fr": "laid",
                 "exemple": "Das Gebäude ist hässlich.", "exemple_fr": "Le bâtiment est laid."},
                {"de": "modern", "fr": "moderne",
                 "exemple": "Die Elbphilharmonie ist sehr modern.",
                 "exemple_fr": "La Philharmonie de l'Elbe est très moderne."},
                {"de": "ruhig", "fr": "calme",
                 "exemple": "Der Park ist ruhig.", "exemple_fr": "Le parc est calme."},
                {"de": "sehr / ziemlich / ein bisschen", "fr": "très / assez / un peu",
                 "exemple": "Das Museum ist ziemlich groß.", "exemple_fr": "Le musée est assez grand."},
            ],
        },
        "erreurs": [
            {"faux": "Wir können gehen ins Museum.", "juste": "Wir können ins Museum gehen.",
             "pourquoi": "Après un modal, l'infinitif va à la FIN : können … gehen."},
            {"faux": "Ich möchte einen Kaffee trinken gehen.", "juste": "Ich möchte einen Kaffee trinken.",
             "pourquoi": "On n'empile pas trois verbes. « trinken gehen » donnerait un autre sens : aller boire dehors."},
            {"faux": "Gehst du geradeaus!", "juste": "Geh geradeaus!",
             "pourquoi": "À l'impératif du tutoiement, le verbe perd sa terminaison -st : Geh!, pas Gehst!"},
            {"faux": "Nehm die Straße!", "juste": "Nimm die Straße!",
             "pourquoi": "nehmen change de voyelle à l'impératif : e → i, sans -e final. Nimm!"},
            {"faux": "Das Museum ist geöffnet bis 18 Uhr.", "juste": "Das Museum ist bis 18 Uhr geöffnet.",
             "pourquoi": "Le complément de temps se place avant l'adjectif, qui reste à la fin."},
            {"faux": "In Januar ist es kalt.", "juste": "Im Januar ist es kalt.",
             "pourquoi": "in + dem se contracte obligatoirement en im : im Januar, im Sommer, im Winter."},
            {"faux": "Der Sommer ist gut für Ferien (sans possessif).", "juste": "Im Sommer mache ich Ferien.",
             "pourquoi": "Pour situer une saison, on emploie im + saison. « Der Sommer ist gut » est une phrase incomplète."},
        ],
        "dialogue": {
            "titre": "Ein Tag in Hamburg",
            "presentation": ("Deux amies passent une journée à Hambourg et organisent "
                             "leur programme. Tutoiement."),
            "lignes": [
                {"qui": "Sahondra", "de": "Was möchtest du heute machen?",
                 "fr": "Qu'est-ce que tu voudrais faire aujourd'hui ?"},
                {"qui": "Nina", "de": "Ich möchte gern den Hafen sehen. Er ist berühmt.",
                 "fr": "Je voudrais bien voir le port. Il est célèbre."},
                {"qui": "Sahondra", "de": "Gute Idee! Wir können mit der Fähre fahren.",
                 "fr": "Bonne idée ! On peut prendre le ferry."},
                {"qui": "Nina", "de": "Super. Und danach? Hast du Lust, ins Museum zu gehen?",
                 "fr": "Super. Et ensuite ? Tu as envie d'aller au musée ?"},
                {"qui": "Sahondra", "de": "Leider ist das Museum heute geschlossen.",
                 "fr": "Malheureusement, le musée est fermé aujourd'hui."},
                {"qui": "Nina", "de": "Schade. Was können wir dann machen?",
                 "fr": "Dommage. Que pouvons-nous faire alors ?"},
                {"qui": "Sahondra", "de": "Wir können durch die Altstadt gehen. Sie ist sehr schön.",
                 "fr": "Nous pouvons traverser la vieille ville. Elle est très belle."},
                {"qui": "Nina", "de": "Abgemacht! Aber zuerst möchte ich einen Kaffee.",
                 "fr": "D'accord ! Mais d'abord, je voudrais un café."},
                {"qui": "Sahondra", "de": "Klar. Da vorne ist ein Café. Komm!",
                 "fr": "Bien sûr. Là-bas devant, il y a un café. Viens !"},
            ],
            "explications": [
                {"expression": "Hast du Lust, … zu …?", "sens": "Tu as envie de … ?",
                 "note": "Structure infinitive avec zu. Très fréquente pour proposer."},
                {"expression": "danach", "sens": "ensuite, après",
                 "note": "Adverbe de temps. « Vorher » = avant."},
                {"expression": "Abgemacht!", "sens": "D'accord ! / C'est conclu !",
                 "note": "Confirme un accord entre deux personnes. Familier."},
                {"expression": "Da vorne", "sens": "Là-bas devant",
                 "note": "da + vorne : très utilisé pour désigner du doigt. « Da hinten » "
                         "= là-bas derrière."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Ein Tag in Hamburg',
                "presentation": (
                    'Deux amies passent une journée à Hambourg et organisent leur programme. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Sahondra', "de": 'Was möchtest du heute machen?', "fr": "Qu'est-ce que tu voudrais faire aujourd'hui ?"},
                    {"qui": 'Nina', "de": 'Ich möchte gern den Hafen sehen. Er ist berühmt.', "fr": 'Je voudrais bien voir le port. Il est célèbre.'},
                    {"qui": 'Sahondra', "de": 'Gute Idee! Wir können mit der Fähre fahren.', "fr": 'Bonne idée ! On peut prendre le ferry.'},
                    {"qui": 'Nina', "de": 'Super. Und danach? Hast du Lust, ins Museum zu gehen?', "fr": "Super. Et ensuite ? Tu as envie d'aller au musée ?"},
                    {"qui": 'Sahondra', "de": 'Leider ist das Museum heute geschlossen.', "fr": "Malheureusement, le musée est fermé aujourd'hui."},
                    {"qui": 'Nina', "de": 'Schade. Was können wir dann machen?', "fr": 'Dommage. Que pouvons-nous faire alors ?'},
                    {"qui": 'Sahondra', "de": 'Wir können durch die Altstadt gehen. Sie ist sehr schön.', "fr": 'Nous pouvons traverser la vieille ville. Elle est très belle.'},
                    {"qui": 'Nina', "de": 'Abgemacht! Aber zuerst möchte ich einen Kaffee.', "fr": "D'accord ! Mais d'abord, je voudrais un café."},
                    {"qui": 'Sahondra', "de": 'Klar. Da vorne ist ein Café. Komm!', "fr": 'Bien sûr. Là-bas devant, il y a un café. Viens !'},
                ],
                "explications": [
                    {"expression": 'Hast du Lust, … zu …?', "sens": 'Tu as envie de … ?', "note": 'Structure infinitive avec zu. Très fréquente pour proposer.'},
                    {"expression": 'danach', "sens": 'ensuite, après', "note": 'Adverbe de temps. « Vorher » = avant.'},
                    {"expression": 'Abgemacht!', "sens": "D'accord ! / C'est conclu !", "note": 'Confirme un accord entre deux personnes. Familier.'},
                    {"expression": 'Da vorne', "sens": 'Là-bas devant', "note": 'da + vorne : très utilisé pour désigner du doigt. « Da hinten » = là-bas derrière.'},
                ],
            },
            {
                "titre": 'Im Touristenbüro',
                "presentation": (
                    "À l'office de tourisme, une visiteuse demande des informations pratiques. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Ravaka', "de": 'Guten Tag. Ich bin zwei Tage in Hamburg. Was kann ich machen?', "fr": 'Bonjour. Je suis à Hambourg pour deux jours. Que puis-je faire ?'},
                    {"qui": 'Die Angestellte', "de": 'Möchten Sie die Stadt sehen oder lieber an die Elbe fahren?', "fr": "Souhaitez-vous voir la ville ou plutôt aller sur l'Elbe ?"},
                    {"qui": 'Ravaka', "de": 'Beides, wenn es möglich ist.', "fr": "Les deux, si c'est possible."},
                    {"qui": 'Die Angestellte', "de": 'Dann machen Sie zuerst eine Hafenrundfahrt.', "fr": "Alors faites d'abord un tour du port."},
                    {"qui": 'Ravaka', "de": 'Wie lange dauert die Fahrt?', "fr": 'Combien de temps dure le trajet ?'},
                    {"qui": 'Die Angestellte', "de": 'Eine Stunde. Die Eintrittskarte kostet fünfzehn Euro.', "fr": "Une heure. Le billet d'entrée coûte quinze euros."},
                    {"qui": 'Ravaka', "de": 'Und wann fährt das nächste Schiff?', "fr": 'Et quand part le prochain bateau ?'},
                    {"qui": 'Die Angestellte', "de": 'Um elf Uhr. Seien Sie zehn Minuten früher da.', "fr": 'À onze heures. Soyez-y dix minutes plus tôt.'},
                    {"qui": 'Ravaka', "de": 'Vielen Dank. Sie waren sehr nett!', "fr": 'Merci beaucoup. Vous avez été très aimable !'},
                ],
                "explications": [
                    {"expression": 'Beides', "sens": 'Les deux', "note": 'beides = les deux choses ensemble. « Beide » = les deux (personnes ou objets).'},
                    {"expression": 'Wenn es möglich ist', "sens": "Si c'est possible", "note": "Proposition subordonnée : le verbe conjugué va à la FIN (ist). C'est déjà la place des subordonnées."},
                    {"expression": 'Seien Sie …', "sens": 'Soyez …', "note": 'Impératif de politesse de sein, irrégulier : Seien Sie.'},
                ],
            },
        ],
        "resume": (
            "Les lieux d'une ville : der Hafen, das Museum, die Kirche, der Park, "
            "der See, die Altstadt. Pour proposer : Wir können … gehen · Wollen "
            "wir …? · Hast du Lust, … zu …? Pour accepter : Ja, gern! · Gute Idee! "
            "· Abgemacht! Pour refuser : Leider … L'impératif du tutoiement perd son "
            "-st : Geh!, Komm!, et les irréguliers changent de voyelle : Nimm!, "
            "Iss!, Lies!. möchten est le verbe de la politesse : Ich möchte einen "
            "Kaffee."
        ),
        "essentiel": [
            "der Hafen · das Museum · die Kirche · der See · die Altstadt",
            "Wir können … gehen · Wollen wir …? · Hast du Lust, … zu …?",
            "Ja, gern! · Gute Idee! · Abgemacht! · Leider kann ich nicht.",
            "Impératif du tutoiement : Geh! Komm! Nimm! Iss! Lies! Fahr!",
            "möchten : ich möchte, du möchtest — + accusatif (einen Kaffee)",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c03", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : demander son chemin -----------------------------------------
_ex("c03-l01-ex01", "c03-l01", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« Wo ist ___ Bahnhof? »",
         "choix": ["die", "der", "das", "den"], "bonne": 1,
         "explication": "Bahnhof est masculin : der Bahnhof."},
        {"q": "« Es gibt ___ Supermarkt hier. »",
         "choix": ["ein", "eine", "einen", "einem"], "bonne": 2,
         "explication": "es gibt entraîne l'accusatif : ein + masculin = einen."},
        {"q": "« Ich gehe ___ Stadt. » (mouvement)",
         "choix": ["in der", "in die", "im", "in dem"], "bonne": 1,
         "explication": "Mouvement vers un lieu : accusatif → in die Stadt."},
        {"q": "« Das Hotel ist ___ der Post. » (en face de)",
         "choix": ["neben", "zwischen", "gegenüber", "hinter"], "bonne": 2,
         "explication": "gegenüber = en face de, suivi du datif."},
        {"q": "Impératif de politesse de gehen :",
         "choix": ["Geh!", "Gehen Sie!", "Gehst du!", "Geht!"], "bonne": 1,
         "explication": "Impératif de politesse : infinitif + Sie → Gehen Sie."},
    ])

_ex("c03-l01-ex02", "c03-l01", "complete", "entrainement",
    "Complétez avec la préposition correcte (an, in, neben, zwischen, gegenüber).",
    [
        {"q": "Die Apotheke ist ___ der Ecke. (au coin)", "bonne": ["an"],
         "explication": "an der Ecke = au coin. an + die → an der (datif)."},
        {"q": "Das Café ist ___ der Bank und der Post. (entre)", "bonne": ["zwischen"],
         "explication": "zwischen = entre, suivi du datif."},
        {"q": "Der Park ist ___ dem Museum. (à côté de)", "bonne": ["neben"],
         "explication": "neben = à côté de, suivi du datif."},
        {"q": "Die Kirche ist ___ dem Rathaus. (en face)", "bonne": ["gegenüber"],
         "explication": "gegenüber = en face de."},
        {"q": "Ich gehe ___ die Stadt. (mouvement)", "bonne": ["in"],
         "explication": "in + accusatif pour un mouvement : in die Stadt."},
    ])

_ex("c03-l01-ex03", "c03-l01", "ordre", "entrainement",
    "Remettez les mots dans l'ordre.",
    [
        {"q": "Sie / geradeaus / gehen",
         "bonne": ["Gehen Sie geradeaus.", "Gehen Sie geradeaus", "Gehen Sie geradeaus!"],
         "explication": "Impératif de politesse : verbe + Sie + complément."},
        {"q": "ist / wo / die Apotheke",
         "bonne": ["Wo ist die Apotheke?", "Wo ist die Apotheke"],
         "explication": "Question en W- : mot interrogatif + verbe + sujet."},
        {"q": "links / die erste Straße / nehmen Sie",
         "bonne": ["Nehmen Sie die erste Straße links.", "Nehmen Sie die erste Straße links"],
         "explication": "Impératif de politesse, puis complément d'objet."},
    ])

_ex("c03-l01-ex04", "c03-l01", "traduction", "entrainement",
    "Traduisez en allemand.",
    [
        {"q": "Excusez-moi, où est la gare ?",
         "bonne": ["Entschuldigung, wo ist der Bahnhof?", "Entschuldigung, wo ist der Bahnhof"],
         "explication": "Entschuldigung + wo ist + der Bahnhof."},
        {"q": "Allez tout droit, puis à droite.",
         "bonne": ["Gehen Sie geradeaus, dann rechts.", "Gehen Sie geradeaus, dann rechts"],
         "explication": "Impératif de politesse + compléments. dann = puis."},
        {"q": "C'est loin ?",
         "bonne": ["Ist es weit?", "Ist es weit"], "explication": "Question fermée : verbe en tête."},
        {"q": "Il y a une pharmacie à côté de la banque.",
         "bonne": ["Es gibt eine Apotheke neben der Bank.", "Es gibt eine Apotheke neben der Bank"],
         "explication": "es gibt + accusatif (eine Apotheke), neben + datif (der Bank)."},
    ])

# --- Leçon 2 : transports --------------------------------------------------
_ex("c03-l02-ex01", "c03-l02", "qcm", "decouverte",
    "Choisissez la préposition correcte.",
    [
        {"q": "« Ich fahre ___ Bus. »",
         "choix": ["mit der", "mit dem", "mit den", "zu"], "bonne": 1,
         "explication": "der Bus → datif après mit : mit dem Bus."},
        {"q": "« Ich fahre ___ U-Bahn. »",
         "choix": ["mit der", "mit dem", "mit den", "mit die"], "bonne": 0,
         "explication": "die U-Bahn → datif : mit der U-Bahn."},
        {"q": "« Ich gehe ___ Fuß. »",
         "choix": ["mit", "zu", "in", "an"], "bonne": 1,
         "explication": "Locution fixe : zu Fuß."},
        {"q": "« Ich fahre ___ Arbeit. »",
         "choix": ["nach", "zum", "zur", "in"], "bonne": 2,
         "explication": "die Arbeit → zu + der = zur Arbeit."},
        {"q": "« Der Zug fährt ___ Gleis 5. »",
         "choix": ["von", "aus", "ab", "zu"], "bonne": 0,
         "explication": "von Gleis 5 = du quai 5."},
    ])

_ex("c03-l02-ex02", "c03-l02", "appariement", "entrainement",
    "Associez chaque moyen de transport à sa préposition.",
    [
        {"q": "der Bus", "bonne": ["mit dem Bus"], "explication": "der Bus → datif : mit dem Bus."},
        {"q": "die Straßenbahn", "bonne": ["mit der Straßenbahn"],
         "explication": "die Straßenbahn → datif : mit der Straßenbahn."},
        {"q": "das Fahrrad", "bonne": ["mit dem Fahrrad"],
         "explication": "das Fahrrad → datif : mit dem Fahrrad."},
        {"q": "zu Fuß gehen", "bonne": ["à pied"], "explication": "zu Fuß = à pied."},
        {"q": "der Zug", "bonne": ["mit dem Zug"], "explication": "der Zug → datif : mit dem Zug."},
    ])

_ex("c03-l02-ex03", "c03-l02", "complete", "entrainement",
    "Complétez avec zum ou zur.",
    [
        {"q": "Ich fahre ___ Bahnhof.", "bonne": ["zum"],
         "explication": "der Bahnhof → zu + dem = zum."},
        {"q": "Ich gehe ___ Post.", "bonne": ["zur"],
         "explication": "die Post → zu + der = zur."},
        {"q": "Ich fahre ___ Arzt.", "bonne": ["zum"],
         "explication": "der Arzt → zu + dem = zum."},
        {"q": "Ich gehe ___ Apotheke.", "bonne": ["zur"],
         "explication": "die Apotheke → zu + der = zur."},
        {"q": "Wir gehen ___ Markt.", "bonne": ["zum"],
         "explication": "der Markt → zu + dem = zum."},
    ])

_ex("c03-l02-ex04", "c03-l02", "correction", "consolidation",
    "Corrigez chaque phrase.",
    [
        {"q": "Ich fahre mit der Bus.", "bonne": ["Ich fahre mit dem Bus.", "Ich fahre mit dem Bus"],
         "explication": "der Bus → datif : mit dem Bus."},
        {"q": "Ich gehe mit Fuß.", "bonne": ["Ich gehe zu Fuß.", "Ich gehe zu Fuß"],
         "explication": "Locution fixe : zu Fuß."},
        {"q": "Der Zug hat zehn Minuten spät.", "bonne": ["Der Zug hat zehn Minuten Verspätung.", "Der Zug hat zehn Minuten Verspätung"],
         "explication": "Le retard se dit avec le nom : Verspätung."},
        {"q": "Ich fahre nach der Arbeit.", "bonne": ["Ich fahre zur Arbeit.", "Ich fahre zur Arbeit"],
         "explication": "Pour un lieu précis : zu + datif → zur Arbeit."},
    ])

# --- Leçon 3 : découvrir la ville ------------------------------------------
_ex("c03-l03-ex01", "c03-l03", "qcm", "decouverte",
    "Choisissez la forme correcte.",
    [
        {"q": "« ___ du Lust, ins Kino zu gehen? »",
         "choix": ["Hast", "Habt", "Hat", "Habe"], "bonne": 0,
         "explication": "2e personne du singulier de haben : hast."},
        {"q": "« Wir können ins Museum ___ . »",
         "choix": ["gehen", "gehe", "geht", "gegangen"], "bonne": 0,
         "explication": "Après un modal, l'infinitif à la fin : können … gehen."},
        {"q": "Impératif du tutoiement de nehmen :",
         "choix": ["Nehm!", "Nimm!", "Nehmen Sie!", "Nehmt ihr!"], "bonne": 1,
         "explication": "nehmen change e → i à l'impératif : Nimm!"},
        {"q": "« Ich möchte ___ Kaffee. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 1,
         "explication": "der Kaffee, accusatif après möchten : einen Kaffee."},
        {"q": "Refuser poliment une invitation :",
         "choix": ["Nein!", "Leider kann ich nicht.", "Das ist falsch.", "Ich will nicht."],
         "bonne": 1,
         "explication": "Leider (malheureusement) adoucit le refus : c'est la formule polie."},
    ])

_ex("c03-l03-ex02", "c03-l03", "complete", "entrainement",
    "Complétez avec l'impératif du tutoiement.",
    [
        {"q": "___ geradeaus! (gehen)", "bonne": ["Geh", "geh"],
         "explication": "gehen → Geh! (sans -st)."},
        {"q": "___ den Bus! (nehmen)", "bonne": ["Nimm", "nimm"],
         "explication": "nehmen → Nimm! (e → i, sans -e)."},
        {"q": "___ hier! (warten)", "bonne": ["Warte", "warte"],
         "explication": "warten → Warte! (verbe régulier, -e conservé)."},
        {"q": "___ etwas! (essen)", "bonne": ["Iss", "iss"],
         "explication": "essen → Iss! (e → i)."},
        {"q": "___ langsam! (fahren)", "bonne": ["Fahr", "fahr"],
         "explication": "fahren → Fahr! (l'umlaut disparaît à l'impératif)."},
    ])

_ex("c03-l03-ex03", "c03-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Tu as envie d'aller au musée ?",
         "bonne": ["Hast du Lust, ins Museum zu gehen?", "Hast du Lust ins Museum zu gehen"],
         "explication": "Hast du Lust, ins Museum zu gehen? — zu + infinitif à la fin."},
        {"q": "Je voudrais un café.",
         "bonne": ["Ich möchte einen Kaffee.", "Ich möchte einen Kaffee"],
         "explication": "möchten + accusatif : einen Kaffee."},
        {"q": "Malheureusement, je ne peux pas.",
         "bonne": ["Leider kann ich nicht.", "Leider kann ich nicht"],
         "explication": "Leider en tête, puis verbe + sujet."},
        {"q": "Le musée est ouvert jusqu'à 18 heures.",
         "bonne": ["Das Museum ist bis 18 Uhr geöffnet.", "Das Museum ist bis 18 Uhr geöffnet"],
         "explication": "Complément de temps avant l'adjectif final : ist bis 18 Uhr geöffnet."},
    ])

# --- Leçon 3 bis : mois et saisons ----------------------------------------
_ex("c03-l03-ex04", "c03-l03", "qcm", "decouverte",
    "Choisissez la bonne réponse.",
    [
        {"q": "Quel mois vient après März ?",
         "choix": ["Mai", "April", "Juni", "Februar"], "bonne": 1,
         "explication": "L'ordre : März, April, Mai."},
        {"q": "Quelle est la saison de Noël ?",
         "choix": ["der Sommer", "der Herbst", "der Winter", "der Frühling"], "bonne": 2,
         "explication": "Noël tombe en décembre : donc en hiver, der Winter."},
        {"q": "« ___ Juli ist es warm. »",
         "choix": ["In", "Im", "Am", "Um"], "bonne": 1,
         "explication": "in + dem = im, obligatoire pour situer un mois."},
        {"q": "Combien de saisons compte l'année allemande ?",
         "choix": ["zwei", "drei", "vier", "fünf"], "bonne": 2,
         "explication": "Vier Jahreszeiten : Frühling, Sommer, Herbst, Winter."},
        {"q": "Quel est le genre de « Sommer » ?",
         "choix": ["der", "die", "das", "aucun article"], "bonne": 0,
         "explication": "der Sommer. Tous les mois et toutes les saisons sont masculins."},
    ])

_ex("c03-l03-ex05", "c03-l03", "traduction", "entrainement",
    "Traduisez en allemand.",
    [
        {"q": "En janvier, il fait froid.",
         "bonne": ["Im Januar ist es kalt.", "Im Januar ist es kalt"],
         "explication": "im + mois : im Januar. es ist kalt = il fait froid."},
        {"q": "En été, nous allons à Hambourg.",
         "bonne": ["Im Sommer fahren wir nach Hamburg.", "Im Sommer fahren wir nach Hamburg"],
         "explication": "im Sommer + verbe en position 2, puis le sujet."},
        {"q": "L'automne est ma saison préférée.",
         "bonne": ["Der Herbst ist meine Lieblingsjahreszeit.",
                   "Der Herbst ist meine Lieblingsjahreszeit"],
         "explication": "die Lieblingsjahreszeit = la saison préférée (mot composé)."},
        {"q": "En décembre, il y a des marchés de Noël.",
         "bonne": ["Im Dezember gibt es Weihnachtsmärkte.",
                   "Im Dezember gibt es Weihnachtsmärkte"],
         "explication": "es gibt + accusatif : Weihnachtsmärkte (pluriel)."},
    ])

# --- Leçon 3 bis : adjectif et voyelles ------------------------------------
_ex("c03-l03-ex06", "c03-l03", "qcm", "entrainement",
    "Choisissez l'adjectif qui correspond.",
    [
        {"q": "Contraire de « teuer » :",
         "choix": ["groß", "günstig", "alt", "laut"], "bonne": 1,
         "explication": "teuer (cher) ↔ günstig (avantageux). billig est plus familier."},
        {"q": "Contraire de « laut » :",
         "choix": ["leise", "voll", "sauber", "neu"], "bonne": 0,
         "explication": "laut (bruyant) ↔ leise (silencieux)."},
        {"q": "« Die Altstadt ___ schön. »",
         "choix": ["ist", "hat", "sind", "wird nicht"], "bonne": 0,
         "explication": "Adjectif après sein : Die Altstadt ist schön."},
        {"q": "« Die Museen ___ interessant. »",
         "choix": ["ist", "sind", "hat", "haben"], "bonne": 1,
         "explication": "Pluriel : die Museen sind. L'adjectif reste invariable."},
        {"q": "« Der Hafen ist ___. » (grand)",
         "choix": ["groß", "große", "großer", "großen"], "bonne": 0,
         "explication": "Après sein, aucune terminaison : groß."},
    ])

_ex("c03-l03-ex07", "c03-l03", "complete", "consolidation",
    "Complétez les phrases.",
    [
        {"q": "Die Altstadt ist ___ . (belle)", "bonne": ["schön"],
         "explication": "Après sein, l'adjectif reste invariable."},
        {"q": "Das Ticket ist zu ___ . (cher)", "bonne": ["teuer"],
         "explication": "zu teuer = trop cher."},
        {"q": "Der Bahnhof ist ___ , nicht schmutzig. (propre)", "bonne": ["sauber"],
         "explication": "sauber (propre) ↔ schmutzig (sale)."},
        {"q": "Die Straße ist ___ , ich kann nicht schlafen. (bruyante)", "bonne": ["laut"],
         "explication": "laut = bruyant."},
        {"q": "Hamburg ist ___ für seinen Hafen. (connu)", "bonne": ["bekannt"],
         "explication": "bekannt für = connu pour."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c03-exam", "c03-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 3 — toutes les leçons.",
    [
        {"q": "« Entschuldigung, ___ ist der Bahnhof? »",
         "choix": ["was", "wer", "wo", "wohin"], "bonne": 2,
         "explication": "Pour un lieu où l'on est : wo."},
        {"q": "« Es gibt ___ Apotheke in der Nähe. »",
         "choix": ["ein", "eine", "einen", "einem"], "bonne": 1,
         "explication": "es gibt + accusatif ; die Apotheke reste eine."},
        {"q": "« Ich gehe ___ Stadt. » (mouvement)",
         "choix": ["in der", "in die", "im", "in dem"], "bonne": 1,
         "explication": "Mouvement → accusatif : in die Stadt."},
        {"q": "Impératif de politesse de nehmen :",
         "choix": ["Nimm!", "Nehmen Sie!", "Nehmt!", "Nimm du!"], "bonne": 1,
         "explication": "Impératif de politesse : infinitif + Sie."},
        {"q": "« Ich fahre ___ Zug. »",
         "choix": ["mit der", "mit dem", "mit den", "zu"], "bonne": 1,
         "explication": "der Zug → mit dem Zug."},
        {"q": "« Ich gehe ___ Fuß. »",
         "choix": ["mit", "zu", "in", "auf"], "bonne": 1,
         "explication": "Locution fixe : zu Fuß."},
        {"q": "« Ich fahre ___ Arbeit. »",
         "choix": ["nach", "zum", "zur", "in der"], "bonne": 2,
         "explication": "die Arbeit → zur Arbeit."},
        {"q": "« Der Zug hat fünf Minuten ___ . »",
         "choix": ["spät", "Verspätung", "langsam", "retard"], "bonne": 1,
         "explication": "Le retard se dit Verspätung."},
        {"q": "Impératif du tutoiement de essen :",
         "choix": ["Ess!", "Iss!", "Esse!", "Esst!"], "bonne": 1,
         "explication": "essen → Iss! (e → i)."},
        {"q": "« Ich möchte ___ Kaffee. »",
         "choix": ["ein", "einen", "eine", "einem"], "bonne": 1,
         "explication": "Accusatif masculin après möchten : einen Kaffee."},
        {"q": "Traduisez : « Où est la gare ? »",
         "bonne": ["Wo ist der Bahnhof?", "Wo ist der Bahnhof"],
         "explication": "Wo + ist + der Bahnhof."},
        {"q": "Traduisez : « Je vais au travail en bus. »",
         "bonne": ["Ich fahre mit dem Bus zur Arbeit.", "Ich fahre mit dem Bus zur Arbeit"],
         "explication": "mit dem Bus + zur Arbeit."},
    ])

MODULE = [{
    "cle": "c03",
    "numero": 3,
    "genre": "chapitre",
    "titre_de": "In Hamburg",
    "titre_fr": "À Hambourg",
    "resume_fr": ("Se repérer dans une ville, demander et comprendre son chemin, "
                  "prendre les transports, acheter un billet. L'impératif, les "
                  "prépositions de lieu et es gibt."),
    "objectifs": [
        "Demander et indiquer un chemin.",
        "Nommer les lieux d'une ville.",
        "Utiliser les moyens de transport avec la bonne préposition.",
        "Acheter un billet et comprendre une annonce de gare.",
        "Proposer une activité et réagir à une proposition.",
    ],
    "grammaire": "Impératif (tutoiement et politesse)\nPrépositions de lieu mixtes (accusatif/datif)\nes gibt + accusatif\nzu + datif (zum, zur)\nmit + datif",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
