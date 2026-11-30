# -*- coding: utf-8 -*-
"""Programme A1 complet — partie 3 sur 7 (fin des thèmes A1.1, début de grammaire)."""

LECONS = [

    # =====================================================================
    # A1.1 — THÈME 9 : nourriture, boisson, au restaurant
    # =====================================================================
    {
        "cle": "a1-29", "niveau": "A1", "ordre": 29, "minutes": 22,
        "titre": "Nourriture, boisson et au restaurant",
        "objectif": ("Commander un repas, exprimer un goût et une interdiction "
                     "alimentaire, demander l'addition."),
        "explication": (
            "Au restaurant, trois formules suffisent : « Ich nehme… » (je "
            "prends), « Ich möchte… » (je voudrais) et « Die Rechnung, bitte ». "
            "Le vocabulaire tourne autour des repas de la journée et des plats "
            "de base."
        ),
        "cours": [
            {"titre": "1. Les repas et les aliments",
             "paragraphes": [
                 "Les trois repas : das Frühstück (petit-déjeuner), das "
                 "Mittagessen (déjeuner), das Abendessen (dîner). Le verbe "
                 "correspondant est « essen » (manger), irrégulier : ich esse, "
                 "du isst, er isst, wir essen. Boire = trinken : ich trinke.",
                 "Les aliments de base : das Brot (le pain), die Butter, der "
                 "Käse (le fromage), die Milch, das Ei (l'œuf), das Fleisch (la "
                 "viande), der Fisch, das Gemüse (les légumes), das Obst (les "
                 "fruits), der Reis (le riz), die Kartoffel (la pomme de terre), "
                 "die Nudeln (les pâtes).",
                 "Les boissons : das Wasser, der Saft (le jus), der Kaffee, der "
                 "Tee, die Limonade, das Bier. Attention : « das Bier » est "
                 "neutre, « der Wein » masculin.",
             ]},
            {"titre": "2. Au restaurant : la commande",
             "paragraphes": [
                 "On entre : « Guten Abend, einen Tisch für zwei, bitte. » Le "
                 "serveur apporte la carte (die Speisekarte). On commande : « "
                 "Ich nehme die Suppe und einen Salat » ou « Ich möchte ein "
                 "Schnitzel ».",
                 "La structure du menu : die Vorspeise (entrée), das "
                 "Hauptgericht (plat principal), der Nachtisch (dessert), die "
                 "Getränke (boissons). « Was empfehlen Sie? » (que "
                 "recommandez-vous ?) est une phrase très utile.",
                 "Pour une préférence ou une intolérance : « Ich esse kein "
                 "Fleisch » (je ne mange pas de viande), « Ich bin allergisch "
                 "gegen Nüsse » (je suis allergique aux noix), « Ohne Zucker, "
                 "bitte » (sans sucre, s'il vous plaît).",
             ]},
            {"titre": "3. Payer et partir",
             "paragraphes": [
                 "Pour attirer l'attention : « Entschuldigung! » ou, en "
                 "Autriche, « Zahlen, bitte! ». En Allemagne, on dit « Die "
                 "Rechnung, bitte » ou « Wir möchten zahlen ».",
                 "On demande souvent l'addition séparément : « Getrennt, "
                 "bitte » (séparément). Le pourboire se donne en arrondissant : "
                 "« Stimmt so » (gardez la monnaie).",
                 "À la fin : « Das war sehr lecker » (c'était très bon), « "
                 "Vielen Dank, auf Wiedersehen ». « Lecker » est l'adjectif clé "
                 "pour dire qu'un plat est savoureux.",
             ],
             "tableau": {
                 "entetes": ["Allemand", "Français"],
                 "lignes": [
                     ["die Speisekarte", "la carte, le menu"],
                     ["die Vorspeise", "l'entrée"],
                     ["das Hauptgericht", "le plat principal"],
                     ["der Nachtisch", "le dessert"],
                     ["die Rechnung", "l'addition"],
                     ["Getrennt, bitte.", "Séparément, s'il vous plaît."],
                     ["Stimmt so.", "Gardez la monnaie."],
                 ],
             }},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Ich nehme eine Suppe und ein Wasser, bitte.",
                  "Je prends une soupe et une eau, s'il vous plaît.", "commande simple"],
                 ["Was empfehlen Sie heute?",
                  "Que recommandez-vous aujourd'hui ?", "demander conseil"],
                 ["Ich esse kein Fleisch, ich bin Vegetarierin.",
                  "Je ne mange pas de viande, je suis végétarienne.", "kein + aliment"],
                 ["Das Essen ist sehr lecker.", "Le repas est très bon.", "compliment"],
                 ["Die Rechnung, bitte. Getrennt.",
                  "L'addition, s'il vous plaît. Séparément.", "fin de repas"],
                 ["Ich möchte einen Kaffee ohne Milch.",
                  "Je voudrais un café sans lait.", "préférence"],
                 ["Zum Frühstück esse ich Brot mit Butter.",
                  "Au petit-déjeuner, je mange du pain avec du beurre.", "zum Frühstück"],
                 ["Haben Sie ein vegetarisches Gericht?",
                  "Avez-vous un plat végétarien ?", "question au serveur"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« Ich nehme » (je prends) est plus courant que « Ich esse » quand on commande.",
                 "L'accusatif après « Ich möchte » : einen Kaffee, eine Suppe, ein Wasser.",
                 "« kein » devant un aliment : kein Fleisch, keine Milch, kein Brot.",
                 "« lecker » s'accorde en position attribut seulement : « Das Essen ist lecker », pas « leckeres ».",
                 "Ne confondez pas « das Mittagessen » (déjeuner) et « das Abendessen » (dîner).",
             ]},
        ],
        "vocabulaire": [
            ("das Essen", "le repas, la nourriture", "dass èssèn"),
            ("das Frühstück", "le petit-déjeuner", "dass fruchtuk"),
            ("das Mittagessen", "le déjeuner", "dass mitak-èssèn"),
            ("das Abendessen", "le dîner", "dass abènt-èssèn"),
            ("das Brot", "le pain", "dass brot"),
            ("der Käse", "le fromage", "dèr kèzè"),
            ("das Fleisch", "la viande", "dass flaïch"),
            ("das Gemüse", "les légumes", "dass guèmuzè"),
            ("das Obst", "les fruits", "dass opst"),
            ("der Kaffee", "le café", "dèr kafé"),
            ("die Speisekarte", "la carte", "di chpaïzèkartè"),
            ("die Rechnung", "l'addition", "di rèkhnoung"),
            ("lecker", "délicieux", "lèkèr"),
            ("die Allergie", "l'allergie", "di alèrgi"),
            ("vegetarisch", "végétarien", "végétarich"),
            ("Guten Appetit!", "Bon appétit !", "goutèn apétit"),
        ],
        "phrases": [
            ("Ich möchte eine Suppe, bitte.",
             "Je voudrais une soupe, s'il vous plaît.", "ikh meukhtè aïnè zoupè, bitè"),
            ("Was empfehlen Sie?", "Que recommandez-vous ?", "vass èmpfélèn zi"),
            ("Ich esse kein Fleisch.", "Je ne mange pas de viande.", "ikh èssè kaïn flaïch"),
            ("Die Rechnung, bitte.", "L'addition, s'il vous plaît.", "di rèkhnoung, bitè"),
            ("Das war sehr lecker.", "C'était très bon.", "dass var zér lèkèr"),
            ("Ich habe Hunger und Durst.",
             "J'ai faim et soif.", "ikh habè houngèr ount dourst"),
            ("Ein Glas Wasser, bitte.", "Un verre d'eau, s'il vous plaît.", "aïn glas vassèr, bitè"),
            ("Getrennt oder zusammen?",
             "Séparément ou ensemble ?", "guètrènt odèr tsouzamèn"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich ___ heute eine Suppe. » (je prends)",
             "reponses": ["nehme"], "explication": "nehmen : ich nehme."},
            {"type": "qcm", "question": "Que signifie « die Rechnung » ?",
             "choix": ["la carte", "l'addition", "le dessert"],
             "bonne": 1, "explication": "Rechnung = addition, facture."},
            {"type": "traduction", "question": "Traduis en allemand : « Je voudrais un café. »",
             "reponses": ["Ich möchte einen Kaffee", "Ich moechte einen Kaffee"],
             "explication": "möchte + accusatif : einen Kaffee."},
            {"type": "complete", "question": "Complète : « Ich esse ___ Fleisch. » (pas de)",
             "reponses": ["kein", "kein"], "explication": "kein Fleisch : négation d'un nom neutre."},
            {"type": "qcm", "question": "Quel mot signifie « délicieux » ?",
             "choix": ["lecker", "teuer", "kalt"],
             "bonne": 0, "explication": "lecker = savoureux, bon."},
            {"type": "traduction", "question": "Traduis en allemand : « L'addition, s'il vous plaît. »",
             "reponses": ["Die Rechnung, bitte", "Die Rechnung bitte"],
             "explication": "Formule de fin de repas."},
            {"type": "complete", "question": "Complète : « ___ Frühstück esse ich Brot. » (au petit-déjeuner)",
             "reponses": ["Zum", "zum"], "explication": "zum Frühstück = au petit-déjeuner."},
            {"type": "qcm", "question": "Comment dit-on « séparément » ?",
             "choix": ["zusammen", "getrennt", "offen"],
             "bonne": 1, "explication": "getrennt = séparément ; zusammen = ensemble."},
            {"type": "traduction", "question": "Traduis en allemand : « J'ai faim. »",
             "reponses": ["Ich habe Hunger"],
             "explication": "Hunger haben = avoir faim."},
            {"type": "complete", "question": "Complète : « Das Essen ___ sehr gut. » (il est)",
             "reponses": ["ist"], "explication": "sein : es ist."},
            {"type": "qcm", "question": "Quel plat est « die Vorspeise » ?",
             "choix": ["le dessert", "l'entrée", "le plat principal"],
             "bonne": 1, "explication": "vor = avant : l'entrée."},
            {"type": "traduction", "question": "Traduis en allemand : « Avez-vous un plat végétarien ? »",
             "reponses": ["Haben Sie ein vegetarisches Gericht"],
             "explication": "vegetarisches Gericht = plat végétarien."},
        ],
    },

    # =====================================================================
    # A1.1 — GRAMMAIRE 1 : pronoms personnels et verbes au présent
    # =====================================================================
    {
        "cle": "a1-30", "niveau": "A1", "ordre": 30, "minutes": 22,
        "titre": "Pronoms personnels et verbes au présent",
        "objectif": ("Conjuguer un verbe régulier au présent et connaître les "
                     "pronoms sujets, la place du verbe et la forme de politesse."),
        "explication": (
            "Le présent allemand se forme avec une terminaison par personne : "
            "-e, -st, -t, -en, -t, -en. Le verbe conjugué occupe toujours la "
            "deuxième position dans une phrase déclarative, et la première "
            "dans une question fermée."
        ),
        "cours": [
            {"titre": "1. Les pronoms sujets",
             "paragraphes": [
                 "Les pronoms sujets : ich (je), du (tu), er / sie / es (il / "
                 "elle / il neutre), wir (nous), ihr (vous, pluriel familier), "
                 "sie (ils / elles), Sie (vous de politesse, toujours avec une "
                 "majuscule).",
                 "La grande difficulté des francophones : « sie » (ils / elles) "
                 "et « Sie » (vouvoiement) ne se distinguent qu'à la majuscule "
                 "et au contexte. Le verbe, lui, est identique : sie sind / Sie "
                 "sind.",
                 "Pour un objet ou une chose, on emploie « es » : « Das Buch? Es "
                 "ist neu. » Le genre du pronom suit le genre du nom allemand, "
                 "pas le genre français : « die Sonne — sie », « der Mond — er ».",
             ]},
            {"titre": "2. La conjugaison régulière",
             "paragraphes": [
                 "Le schéma est stable : ich -e, du -st, er/sie/es -t, wir -en, "
                 "ihr -t, sie/Sie -en. Exemple avec « lernen » (apprendre) : ich "
                 "lerne, du lernst, er lernt, wir lernen, ihr lernt, sie lernen.",
                 "Si le radical se termine par -t ou -d, on ajoute un « e » à la "
                 "2e et 3e personne du singulier et au pluriel familier : "
                 "arbeiten → du arbeitest, er arbeitet, ihr arbeitet. Même "
                 "chose pour « finden » (trouver).",
                 "Si le radical se termine par -s, -ß ou -z, la terminaison -st "
                 "perd son s : heißen → du heißt ; reisen → du reist.",
             ],
             "tableau": {
                 "entetes": ["Personne", "lernen", "arbeiten", "sein"],
                 "lignes": [
                     ["ich", "lerne", "arbeite", "bin"],
                     ["du", "lernst", "arbeitest", "bist"],
                     ["er / sie / es", "lernt", "arbeitet", "ist"],
                     ["wir", "lernen", "arbeiten", "sind"],
                     ["ihr", "lernt", "arbeitet", "seid"],
                     ["sie / Sie", "lernen", "arbeiten", "sind"],
                 ],
             }},
            {"titre": "3. La place du verbe : la règle d'or",
             "paragraphes": [
                 "Dans une phrase déclarative, le verbe conjugué est en "
                 "deuxième position, même si le sujet vient après : « Ich gehe "
                 "heute ins Kino » devient « Heute gehe ich ins Kino ». Le "
                 "verbe ne bouge pas de la deuxième place.",
                 "Dans une question fermée (réponse oui/non), le verbe passe en "
                 "tête : « Gehst du ins Kino? ». Dans une question ouverte, "
                 "l'élément interrogatif est en tête et le verbe reste en "
                 "deuxième position : « Wann gehst du ins Kino? »",
                 "À l'infinitif, le verbe se place en fin de phrase : « Ich "
                 "möchte heute ins Kino gehen ». C'est la structure du "
                 "« groupe verbal à deux éléments » qu'il faut apprivoiser dès "
                 "le niveau A1.",
             ]},
            {"titre": "4. Le présent, trois emplois",
             "paragraphes": [
                 "Le présent allemand couvre trois temps français : le présent "
                 "(« Ich arbeite »), le futur proche (« Morgen arbeite ich » = "
                 "demain je travaille) et même le passé très récent dans la "
                 "conversation courante.",
                 "Pour insister sur le déroulement, on peut ajouter « gerade » "
                 "(en ce moment) ou « zurzeit » (actuellement). Pour la "
                 "répétition : « jeden Tag », « oft », « immer ».",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Ich wohne in Antananarivo und arbeite in einem Büro.",
                  "J'habite à Antananarivo et je travaille dans un bureau.", "deux verbes réguliers"],
                 ["Heute gehe ich nicht zur Schule.",
                  "Aujourd'hui, je ne vais pas à l'école.", "inversion après l'adverbe"],
                 ["Arbeitest du am Samstag?",
                  "Travailles-tu le samedi ?", "question fermée"],
                 ["Woher kommt sie? — Sie kommt aus Österreich.",
                  "D'où vient-elle ? — Elle vient d'Autriche.", "question ouverte"],
                 ["Wir lernen zusammen Deutsch.",
                  "Nous apprenons l'allemand ensemble.", "1re personne du pluriel"],
                 ["Ihr seid sehr freundlich.",
                  "Vous êtes très aimables.", "ihr + sein = seid"],
                 ["Morgen besuche ich meine Großmutter.",
                  "Demain, je rends visite à ma grand-mère.", "présent à valeur de futur"],
                 ["Er heißt Peter und ist Lehrer.",
                  "Il s'appelle Peter et il est professeur.", "heißen : du heißt, er heißt"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "Le verbe conjugué ne quitte jamais la deuxième position dans une déclarative.",
                 "« du » + verbe en -st : du lernst, du arbeitest.",
                 "« Sie » (vouvoiement) prend toujours une majuscule, même au milieu d'une phrase.",
                 "« sein » est irrégulier : ich bin, du bist, er ist, wir sind, ihr seid, sie sind.",
                 "Ne dites pas « Ich bin arbeiten » : pour le travail en cours, « Ich arbeite gerade ».",
             ]},
        ],
        "vocabulaire": [
            ("das Pronomen", "le pronom", "dass pronomèn"),
            ("die Person", "la personne", "di pèrzon"),
            ("konjugieren", "conjuguer", "kontsougirèn"),
            ("das Verb", "le verbe", "dass fèrb"),
            ("die Gegenwart", "le présent", "di guégènvart"),
            ("regelmäßig", "régulier", "réguèlmèssikh"),
            ("unregelmäßig", "irrégulier", "ounréguèlmèssikh"),
            ("das Subjekt", "le sujet", "dass zoubyèkt"),
            ("die Endung", "la terminaison", "di èndoung"),
            ("der Satz", "la phrase", "dèr zats"),
            ("allein", "seul", "alaïn"),
            ("zusammen", "ensemble", "tsouzamèn"),
            ("heute", "aujourd'hui", "hoïtè"),
            ("morgen", "demain", "morguèn"),
            ("immer", "toujours", "imèr"),
            ("Wer?", "Qui ?", "vèr"),
        ],
        "phrases": [
            ("Ich lerne jeden Tag ein bisschen Deutsch.",
             "J'apprends un peu d'allemand chaque jour.", "ikh lèrnè yédèn tak aïn bisskhèn doïtch"),
            ("Du sprichst sehr gut Englisch.",
             "Tu parles très bien anglais.", "dou chprikhst zér gout ènglich"),
            ("Er arbeitet in einem Krankenhaus.",
             "Il travaille dans un hôpital.", "èr arbaïtèt in aïnem krankènhaous"),
            ("Wir wohnen seit einem Jahr hier.",
             "Nous habitons ici depuis un an.", "vir vonèn zaït aïnem yar hir"),
            ("Ihr seid immer willkommen.",
             "Vous êtes toujours les bienvenus.", "ir zaït imèr vilkomèn"),
            ("Sie kommen morgen um zehn Uhr.",
             "Ils viennent demain à dix heures.", "zi komèn morguèn oum tséèn our"),
            ("Wann beginnt der Kurs?",
             "Quand commence le cours ?", "van bèguint dèr kours"),
            ("Kommst du mit?", "Tu viens avec nous ?", "komst dou mit"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Du ___ in Antananarivo. » (wohnen)",
             "reponses": ["wohnst"], "explication": "2e personne : wohnen → du wohnst."},
            {"type": "complete", "question": "Complète : « Er ___ in einem Büro. » (arbeiten)",
             "reponses": ["arbeitet"], "explication": "Radical en -t : on ajoute un e (arbeitet)."},
            {"type": "qcm", "question": "Quelle phrase respecte la place du verbe ?",
             "choix": ["Heute ich gehe ins Kino.", "Heute gehe ich ins Kino.", "Heute gehe ins Kino ich."],
             "bonne": 1, "explication": "Le verbe conjugué garde la 2e place : Heute gehe ich…"},
            {"type": "complete", "question": "Complète : « Wir ___ Studenten. » (sein)",
             "reponses": ["sind"], "explication": "sein : wir sind."},
            {"type": "traduction", "question": "Traduis en allemand : « Je travaille le samedi. »",
             "reponses": ["Ich arbeite am Samstag"],
             "explication": "am Samstag = le samedi."},
            {"type": "qcm", "question": "Quelle est la forme correcte pour « ihr » avec « sein » ?",
             "choix": ["ihr sind", "ihr seid", "ihr bist"],
             "bonne": 1, "explication": "sein : ihr seid."},
            {"type": "complete", "question": "Complète : « ___ du ins Kino? » (question fermée avec gehen)",
             "reponses": ["Gehst"], "explication": "Question fermée : verbe en tête, du gehst → Gehst du?"},
            {"type": "qcm", "question": "Comment dit-on « elle » (personne) ?",
             "choix": ["er", "sie", "es"],
             "bonne": 1, "explication": "sie = elle ; es pour une chose neutre."},
            {"type": "traduction", "question": "Traduis en allemand : « Nous apprenons l'allemand. »",
             "reponses": ["Wir lernen Deutsch"],
             "explication": "lernen : wir lernen."},
            {"type": "complete", "question": "Complète : « Wie ___ du? » (s'appeler)",
             "reponses": ["heißt", "heisst"], "explication": "heißen : du heißt (le -s du radical absorbe le -s de la terminaison)."},
            {"type": "qcm", "question": "Quel pronom est le vouvoiement de politesse ?",
             "choix": ["ihr", "sie", "Sie"],
             "bonne": 2, "explication": "Sie avec une majuscule = vous de politesse."},
            {"type": "traduction", "question": "Traduis en allemand : « Il est professeur. »",
             "reponses": ["Er ist Lehrer"],
             "explication": "Métier sans article."},
        ],
    },

    # =====================================================================
    # A1.1 — GRAMMAIRE 2 : le groupe nominal der / die / das
    # =====================================================================
    {
        "cle": "a1-31", "niveau": "A1", "ordre": 31, "minutes": 22,
        "titre": "Le groupe nominal : der, die, das",
        "objectif": ("Reconnaître le genre d'un nom, choisir le bon article et "
                     "mettre un nom au pluriel."),
        "explication": (
            "L'allemand a trois genres : masculin (der), féminin (die), neutre "
            "(das). Le genre ne suit pas le français : « das Mädchen » (la "
            "jeune fille) est neutre, « die Sonne » (le soleil) est féminin. "
            "C'est le premier chantier du débutant."
        ),
        "cours": [
            {"titre": "1. Trois genres, quatre articles",
             "paragraphes": [
                 "L'article défini : der (masculin), die (féminin), das "
                 "(neutre), die (pluriel). L'article indéfini : ein, eine, ein "
                 "(il n'y a pas d'indéfini au pluriel). « Ein Mann » (un "
                 "homme), « eine Frau » (une femme), « ein Kind » (un enfant).",
                 "Le genre est inscrit dans le mot : apprenez toujours le nom "
                 "avec son article. Dire « Tisch » sans savoir que c'est « der "
                 "Tisch » rend la phrase impossible à construire ensuite.",
                 "Bonne nouvelle : plusieurs terminaisons donnent le genre. "
                 "-ung, -heit, -keit, -schaft, -ion, -e (souvent) → féminin. "
                 "-er (souvent des métiers), -ling, -ismus → masculin. -chen, "
                 "-lein, -ment, -um → neutre.",
             ]},
            {"titre": "2. Les marqueurs qui aident",
             "paragraphes": [
                 "Les diminutifs en -chen et -lein sont toujours neutres : das "
                 "Mädchen, das Brötchen, das Fräulein. C'est pourquoi une jeune "
                 "fille est neutre en allemand.",
                 "Les noms de jours, de mois et de saisons sont masculins : der "
                 "Montag, der Januar, der Sommer. Les noms de pays sont neutres "
                 "quand ils en ont un : das Frankreich est poétique, mais "
                 "l'usage veut surtout pas d'article.",
                 "Les noms issus de verbes à l'infinitif sont neutres : das "
                 "Essen, das Lesen, das Schwimmen. Cette règle rend service à "
                 "l'oral.",
             ],
             "tableau": {
                 "entetes": ["Genre", "Article", "Exemples"],
                 "lignes": [
                     ["masculin", "der / ein", "der Tisch, der Lehrer"],
                     ["féminin", "die / eine", "die Tür, die Lehrerin"],
                     ["neutre", "das / ein", "das Fenster, das Kind"],
                     ["pluriel", "die", "die Tische, die Kinder"],
                 ],
             }},
            {"titre": "3. Le pluriel des noms",
             "paragraphes": [
                 "Cinq grandes façons de former le pluriel, à apprendre avec le "
                 "mot : -e (der Tisch → die Tische), -er (das Kind → die "
                 "Kinder), -en (die Frau → die Frauen), -nen (die Lehrerin → die "
                 "Lehrerinnen), et le pluriel sans terminaison (das Fenster → "
                 "die Fenster).",
                 "Quelques noms prennent un tréma : der Apfel → die Äpfel, das "
                 "Haus → die Häuser, der Mann → die Männer. D'autres sont "
                 "invariables en nombre : das Auto → die Autos (avec un s "
                 "final, comme en anglais).",
                 "Attention aux faux amis : « die Leute » (les gens) est un "
                 "pluriel qui n'a pas de singulier courant ; « die Eltern » (les "
                 "parents) est toujours au pluriel.",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Der Tisch ist groß.", "La table est grande.", "masculin"],
                 ["Die Tür ist offen.", "La porte est ouverte.", "féminin"],
                 ["Das Fenster ist kaputt.", "La fenêtre est cassée.", "neutre"],
                 ["Das Mädchen ist meine Schwester.",
                  "La jeune fille est ma sœur.", "-chen → neutre"],
                 ["Die Kinder spielen im Garten.",
                  "Les enfants jouent dans le jardin.", "pluriel"],
                 ["Ich habe ein Auto und eine Wohnung.",
                  "J'ai une voiture et un appartement.", "indéfini"],
                 ["Die Frauen arbeiten hier.",
                  "Les femmes travaillent ici.", "pluriel en -en"],
                 ["Der Sommer ist sehr warm.",
                  "L'été est très chaud.", "saison = masculin"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "Le genre allemand ne se devine pas depuis le français : das Messer (le couteau), die Butter (le beurre), der Löffel (la cuillère).",
                 "Apprenez toujours « die Lehrerin » au pluriel : die Lehrerinnen (double n).",
                 "« ein » au pluriel n'existe pas : on dit « Ich habe Kinder » ou « Ich habe zwei Kinder ».",
                 "Les noms en -in font leur pluriel en -innen.",
                 "Un nom composé prend le genre du dernier élément : die Küche + der Tisch = der Küchentisch.",
             ]},
        ],
        "vocabulaire": [
            ("der Artikel", "l'article", "dèr artikèl"),
            ("das Geschlecht", "le genre", "dass guèchlèkht"),
            ("der Tisch", "la table", "dèr tich"),
            ("der Stuhl", "la chaise", "dèr chtoul"),
            ("die Tür", "la porte", "di tur"),
            ("das Fenster", "la fenêtre", "dass fènstèr"),
            ("das Kind", "l'enfant", "dass kint"),
            ("das Mädchen", "la jeune fille", "dass mètkèn"),
            ("die Wohnung", "l'appartement", "di vonoung"),
            ("der Löffel", "la cuillère", "dèr leufèl"),
            ("das Messer", "le couteau", "dass mèssèr"),
            ("die Butter", "le beurre", "di boutèr"),
            ("der Sommer", "l'été", "dèr zomèr"),
            ("der Winter", "l'hiver", "dèr vintèr"),
            ("das Haus", "la maison", "dass haous"),
            ("der Küchentisch", "la table de cuisine", "dèr kukhèntich"),
        ],
        "phrases": [
            ("Der Tisch ist aus Holz.", "La table est en bois.", "dèr tich ist aous holts"),
            ("Ich habe eine kleine Wohnung.",
             "J'ai un petit appartement.", "ikh habè aïnè klaïnè vonoung"),
            ("Das Kind spielt im Garten.",
             "L'enfant joue dans le jardin.", "dass kint chpilt im gartèn"),
            ("Die Bücher liegen auf dem Tisch.",
             "Les livres sont sur la table.", "di bukhèr ligèn aouf dém tich"),
            ("Wo ist der Bahnhof?",
             "Où est la gare ?", "vo ist dèr banhof"),
            ("Das Mädchen heißt Anna.",
             "La jeune fille s'appelle Anna.", "dass mètkèn haïst Anna"),
            ("Meine Eltern wohnen in einem Haus.",
             "Mes parents habitent dans une maison.", "maïnè èltèrn vonèn in aïnem haous"),
            ("Der Sommer kommt bald.",
             "L'été arrive bientôt.", "dèr zomèr komt balt"),
        ],
        "exercices": [
            {"type": "qcm", "question": "Quel est l'article de « Mädchen » ?",
             "choix": ["der", "die", "das"],
             "bonne": 2, "explication": "Tous les diminutifs en -chen sont neutres."},
            {"type": "qcm", "question": "Quel article pour « Wohnung » ?",
             "choix": ["der", "die", "das"],
             "bonne": 1, "explication": "Les noms en -ung sont féminins."},
            {"type": "complete", "question": "Complète : « ___ Fenster ist offen. » (le)",
             "reponses": ["Das", "das"], "explication": "das Fenster : neutre."},
            {"type": "traduction", "question": "Traduis : « un homme »",
             "reponses": ["ein Mann"], "explication": "der Mann → ein Mann."},
            {"type": "complete", "question": "Mets au pluriel : « das Kind » → « die ___ »",
             "reponses": ["Kinder"], "explication": "Pluriel en -er : die Kinder."},
            {"type": "qcm", "question": "Quel nom est féminin ?",
             "choix": ["das Messer", "die Butter", "der Löffel"],
             "bonne": 1, "explication": "die Butter (le beurre) est féminin."},
            {"type": "traduction", "question": "Traduis en allemand : « la maison »",
             "reponses": ["das Haus"], "explication": "das Haus, pluriel die Häuser."},
            {"type": "complete", "question": "Complète : « Ich habe ___ Wohnung. » (une)",
             "reponses": ["eine"], "explication": "die Wohnung → eine Wohnung."},
            {"type": "qcm", "question": "Comment forme-t-on le pluriel de « die Lehrerin » ?",
             "choix": ["die Lehrerins", "die Lehrerinnen", "die Lehrerine"],
             "bonne": 1, "explication": "Les noms en -in font -innen."},
            {"type": "traduction", "question": "Traduis en allemand : « l'été »",
             "reponses": ["der Sommer"], "explication": "Les saisons sont masculines."},
            {"type": "complete", "question": "Complète : « ___ Mann ist mein Vater. » (le)",
             "reponses": ["Der", "der"], "explication": "der Mann : masculin."},
            {"type": "qcm", "question": "Quel est le genre d'un nom composé ?",
             "choix": ["celui du premier élément", "celui du dernier élément", "toujours neutre"],
             "bonne": 1, "explication": "Die Küche + der Tisch = der Küchentisch."},
        ],
    },

    # =====================================================================
    # A1.1 — GRAMMAIRE 3 : les verbes (irréguliers et séparables)
    # =====================================================================
    {
        "cle": "a1-32", "niveau": "A1", "ordre": 32, "minutes": 22,
        "titre": "Les verbes : irréguliers et séparables",
        "objectif": ("Conjuguer les verbes forts les plus fréquents et placer "
                     "correctement la particule des verbes séparables."),
        "explication": (
            "Certains verbes changent de voyelle à la 2e et 3e personne du "
            "singulier : fahren → du fährst, er fährt. D'autres se séparent : "
            "aufstehen → Ich stehe um sieben Uhr auf. Deux règles, beaucoup de "
            "verbes fréquents."
        ),
        "cours": [
            {"titre": "1. Les verbes forts : la voyelle change",
             "paragraphes": [
                 "Les verbes forts (unregelmäßige Verben) modifient leur "
                 "voyelle au présent, seulement aux 2e et 3e personnes du "
                 "singulier. « a » devient « ä » : fahren → du fährst, er "
                 "fährt ; schlafen → du schläfst, er schläft ; tragen → du "
                 "trägst.",
                 "« e » devient « i » ou « ie » : sprechen → du sprichst, er "
                 "spricht ; essen → du isst, er isst ; lesen → du liest, er "
                 "liest ; sehen → du siehst, er sieht ; nehmen → du nimmst, er "
                 "nimmt.",
                 "Le pluriel revient à la forme régulière : wir fahren, ihr "
                 "fahrt, sie fahren. C'est une simplification importante : le "
                 "changement ne touche que deux personnes.",
             ],
             "tableau": {
                 "entetes": ["Infinitif", "du", "er / sie", "wir"],
                 "lignes": [
                     ["fahren", "fährst", "fährt", "fahren"],
                     ["sprechen", "sprichst", "spricht", "sprechen"],
                     ["essen", "isst", "isst", "essen"],
                     ["sehen", "siehst", "sieht", "sehen"],
                     ["nehmen", "nimmst", "nimmt", "nehmen"],
                     ["schlafen", "schläfst", "schläft", "schlafen"],
                 ],
             }},
            {"titre": "2. Les verbes séparables",
             "paragraphes": [
                 "Un verbe séparable (trennbare Verben) est un verbe préfixé "
                 "dont la particule se détache et part en fin de phrase : "
                 "aufstehen → Ich stehe um sieben Uhr auf. « Auf » est à la "
                 "fin, le verbe conjugué en deuxième position.",
                 "Les particules séparables les plus courantes : auf-, an-, "
                 "aus-, ein-, mit-, nach-, vor-, weg-, zurück-, zusammen-. "
                 "Exemples : aufmachen (ouvrir), anrufen (appeler), einkaufen "
                 "(faire les courses), mitkommen (venir avec), zurückkommen "
                 "(revenir).",
                 "Attention à l'infinitif et au participe : quand un verbe "
                 "séparable est précédé d'un autre verbe, il reste entier en "
                 "fin de phrase : « Ich möchte heute aufstehen » (sans "
                 "détachement).",
             ]},
            {"titre": "3. Reconnaître un verbe inséparable",
             "paragraphes": [
                 "D'autres préfixes ne se séparent jamais : be-, ge-, er-, ver-, "
                 "zer-, ent-, emp-. Exemples : besuchen (visiter), verstehen "
                 "(comprendre), bekommen (recevoir), erzählen (raconter).",
                 "Le moyen sûr de retenir : un verbe inséparable est soudé, "
                 "quelle que soit la phrase. « Ich verstehe die Frage » — "
                 "jamais « Ich stehe die Frage ver ».",
                 "Certains verbes changent de sens avec le préfixe : stehen "
                 "(être debout) / verstehen (comprendre) / aufstehen (se "
                 "lever) / anstehen (faire la queue).",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Ich stehe jeden Tag um sechs Uhr auf.",
                  "Je me lève tous les jours à six heures.", "aufstehen : auf en fin de phrase"],
                 ["Er ruft seine Mutter jeden Abend an.",
                  "Il appelle sa mère chaque soir.", "anrufen : an en fin de phrase"],
                 ["Wir kaufen im Supermarkt ein.",
                  "Nous faisons les courses au supermarché.", "einkaufen"],
                 ["Sie spricht sehr gut Deutsch.",
                  "Elle parle très bien allemand.", "sprechen : er/sie spricht"],
                 ["Ich lese am Abend ein Buch.",
                  "Le soir, je lis un livre.", "lesen : du liest"],
                 ["Kommst du mit?", "Tu viens avec nous ?", "mitkommen en question"],
                 ["Wir verstehen die Frage nicht.",
                  "Nous ne comprenons pas la question.", "verstehen : inséparable"],
                 ["Der Zug fährt um acht Uhr ab.",
                  "Le train part à huit heures.", "abfahren : ab en fin"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "Le verbe séparable garde sa particule en fin de phrase, même dans une question : « Stehst du früh auf? »",
                 "Les préfixes be-, ge-, er-, ver-, zer-, ent- ne se séparent jamais.",
                 "Attention à « du isst » (essen) : le radical est irrégulier, pas la terminaison.",
                 "Avec un modal, l'infinitif reste entier : « Ich muss aufstehen ».",
                 "Ne confondez pas « anrufen » (téléphoner) et « antworten » (répondre).",
             ]},
        ],
        "vocabulaire": [
            ("aufstehen", "se lever", "aoufchtéèn"),
            ("aufmachen", "ouvrir", "aoufmakhèn"),
            ("anrufen", "appeler (au téléphone)", "anroufèn"),
            ("einkaufen", "faire les courses", "aïnkaoufèn"),
            ("mitkommen", "venir avec", "mitkomèn"),
            ("abfahren", "partir (véhicule)", "apfarèn"),
            ("verstehen", "comprendre", "fèrshtéèn"),
            ("besuchen", "rendre visite", "bèzoukhèn"),
            ("erzählen", "raconter", "èrtsèlèn"),
            ("bekommen", "recevoir", "bèkomèn"),
            ("schlafen", "dormir", "chlaftène"),
            ("tragen", "porter", "traguèn"),
            ("die Frage", "la question", "di fraguè"),
            ("die Antwort", "la réponse", "di antvort"),
            ("trennbar", "séparable", "trènnbar"),
            ("Stehst du früh auf?", "Te lèves-tu tôt ?", "chtést dou fru aouf"),
        ],
        "phrases": [
            ("Ich stehe um sieben Uhr auf.",
             "Je me lève à sept heures.", "ikh chtéè oum zibèn our aouf"),
            ("Rufst du deine Eltern oft an?",
             "Appelles-tu souvent tes parents ?", "roufst dou daïnè èltèrn oft an"),
            ("Sie fährt mit dem Bus zur Arbeit.",
             "Elle va au travail en bus.", "zi fèrt mit dém bous tsour arbaït"),
            ("Wir essen um zwölf Uhr zu Mittag.",
             "Nous déjeunons à midi.", "vir èssèn oum tseulf our tsou mitak"),
            ("Er sieht fern und hört Musik.",
             "Il regarde la télévision et écoute de la musique.", "èr zitt fèrn ount heurt mouzik"),
            ("Komm doch mit!", "Viens donc avec nous !", "kom dokh mit"),
            ("Ich verstehe dich nicht.",
             "Je ne te comprends pas.", "ikh fèrshtéè dikh nikht"),
            ("Der Unterricht fängt um neun Uhr an.",
             "Le cours commence à neuf heures.", "dèr ountèrrikht fèngt oum noïn our an"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Du ___ jeden Tag früh auf. » (se lever)",
             "reponses": ["stehst"], "explication": "aufstehen : du stehst … auf."},
            {"type": "complete", "question": "Complète : « Er ___ jeden Abend seine Mutter an. » (appeler)",
             "reponses": ["ruft"], "explication": "anrufen : er ruft … an."},
            {"type": "qcm", "question": "Quelle phrase place correctement la particule de « aufstehen » ?",
             "choix": ["Ich aufstehe um sieben Uhr.", "Ich stehe um sieben Uhr auf.", "Ich stehe auf um sieben Uhr."],
             "bonne": 1, "explication": "La particule « auf » va en fin de phrase."},
            {"type": "complete", "question": "Complète : « Er ___ sehr gut Deutsch. » (sprechen)",
             "reponses": ["spricht"], "explication": "sprechen : er spricht (e → i)."},
            {"type": "qcm", "question": "Quel préfixe ne se sépare jamais ?",
             "choix": ["auf-", "mit-", "ver-"],
             "bonne": 2, "explication": "ver- est inséparable : verstehen, verkaufen…"},
            {"type": "traduction", "question": "Traduis en allemand : « Je me lève à six heures. »",
             "reponses": ["Ich stehe um sechs Uhr auf"],
             "explication": "aufstehen, particule en fin de phrase."},
            {"type": "complete", "question": "Complète : « Du ___ ein Buch. » (lesen)",
             "reponses": ["liest"], "explication": "lesen : du liest."},
            {"type": "qcm", "question": "Comment dit-on « il mange » ?",
             "choix": ["er esst", "er isst", "er esse"],
             "bonne": 1, "explication": "essen : er isst."},
            {"type": "traduction", "question": "Traduis en allemand : « Il part à huit heures. » (train)",
             "reponses": ["Er fährt um acht Uhr ab", "Der Zug fährt um acht Uhr ab"],
             "explication": "abfahren : ab en fin de phrase."},
            {"type": "complete", "question": "Complète : « Wir ___ im Supermarkt ein. » (faire les courses)",
             "reponses": ["kaufen"], "explication": "einkaufen : wir kaufen … ein."},
            {"type": "qcm", "question": "Quel verbe est inséparable ?",
             "choix": ["besuchen", "aufstehen", "einkaufen"],
             "bonne": 0, "explication": "be- est inséparable."},
            {"type": "traduction", "question": "Traduis en allemand : « Tu viens avec nous ? »",
             "reponses": ["Kommst du mit"],
             "explication": "mitkommen : Kommst du mit?"},
        ],
    },
]
