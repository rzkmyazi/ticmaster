# -*- coding: utf-8 -*-
"""Unité 3 — WOCHENENDE (Le week-end).

Thème du manuel : le week-end et les activités.
Objectifs : parler du week-end · dire où l'on souhaite aller · expliquer
comment se déplacer · écrire un message court · répondre à un message ·
réserver dans un restaurant · commander un repas · parler de ses activités.

Grammaire du sommaire : Wechselpräpositionen mit Dativ und Akkusativ ·
ja, nein und doch.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u03"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Wochenendpläne — wohin?",
        titre_fr="Projets du week-end — où aller ?",
        objectifs=[
            "Employer les prépositions à deux cas avec le datif et l'accusatif.",
            "Dire où l'on va et où l'on est.",
            "Comprendre une indication de lieu simple.",
        ],
        intro=(
            "Le week-end, on bouge : au parc, à la gare, sur le lac, dans le "
            "centre. En allemand, huit prépositions changent de cas selon que "
            "l'on répond à « wo ? » (où ? — datif) ou « wohin ? » (où aller ? — "
            "accusatif). C'est la règle la plus importante du A2, et elle est "
            "très régulière."
        ),
        grammaire=[
            grammaire(
                titre="1. Wechselpräpositionen : datif ou accusatif ?",
                texte=(
                    "Les prépositions **in, an, auf, unter, vor, hinter, neben, "
                    "zwischen** exigent l'**accusatif** quand on exprime un "
                    "mouvement vers un lieu (**wohin ?**), et le **datif** quand "
                    "on localise (**wo ?**).\n\n"
                    "**Wohin legst du das Buch?** — Auf den Tisch. (mouvement → "
                    "accusatif)\n**Wo liegt das Buch?** — Auf dem Tisch. (position "
                    "→ datif)\n\n"
                    "La question à poser est donc décisive : **wohin** → "
                    "accusatif ; **wo** → datif."
                ),
                tableau={
                    "entetes": ["Préposition", "wohin ? (accusatif)", "wo ? (datif)"],
                    "lignes": [
                        ["in", "in den Park", "in dem Park / im Park"],
                        ["an", "an den See", "an dem See / am See"],
                        ["auf", "auf den Tisch", "auf dem Tisch"],
                        ["unter", "unter den Baum", "unter dem Baum"],
                        ["vor", "vor das Haus", "vor dem Haus"],
                        ["hinter", "hinter das Haus", "hinter dem Haus"],
                        ["neben", "neben den Bahnhof", "neben dem Bahnhof"],
                        ["zwischen", "zwischen die Bäume", "zwischen den Bäumen"],
                    ],
                },
                exemples=[
                    ["Ich gehe am Wochenende in die Stadt.",
                     "Je vais en ville le week-end.", "mouvement → accusatif"],
                    ["Ich bin in der Stadt.", "Je suis en ville.", "position → datif"],
                    ["Wir fahren an den See.", "Nous allons au lac.", "mouvement"],
                    ["Wir sind am See.", "Nous sommes au lac.", "position"],
                    ["Leg das Buch auf den Tisch.",
                     "Pose le livre sur la table.", "wohin → accusatif"],
                ],
                erreurs=[
                    ["Ich gehe in dem Park.",
                     "Ich gehe in den Park.",
                     "mouvement vers un lieu : accusatif."],
                    ["Wo ist er? Er ist auf den Tisch.",
                     "Er ist auf dem Tisch.",
                     "position : datif."],
                    ["Wir fahren an der See.",
                     "Wir fahren an den See.",
                     "mouvement : accusatif."],
                ],
                comparaison=(
                    "Le français distingue « à » et « dans », mais pas le cas. "
                    "L'allemand marque le mouvement ou la position directement sur "
                    "l'article : c'est une information supplémentaire, très utile."
                ),
                conseil="Posez toujours la question : wohin (mouvement) ou wo (position) ?",
            ),
            grammaire(
                titre="2. Parler du week-end et des sorties",
                texte=(
                    "Les activités du week-end se construisent avec **gehen** "
                    "(aller à pied), **fahren** (aller en véhicule), **machen** "
                    "(faire) : **Wir gehen schwimmen**, **Ich fahre in die "
                    "Berge**, **Wir machen einen Ausflug**. Pour proposer : "
                    "**Lass uns …**, **Wie wäre es mit … ?**"
                ),
                tableau={
                    "entetes": ["Activité", "Allemand"],
                    "lignes": [
                        ["aller nager", "schwimmen gehen"],
                        ["faire une excursion", "einen Ausflug machen"],
                        ["faire du vélo", "Rad fahren"],
                        ["se promener", "einen Spaziergang machen"],
                        ["rendre visite à des amis", "Freunde besuchen"],
                        ["faire les magasins", "einkaufen gehen"],
                    ],
                },
                exemples=[
                    ["Am Samstag gehen wir schwimmen.",
                     "Samedi, nous allons nager.", "gehen + infinitif"],
                    ["Ich mache einen Spaziergang im Park.",
                     "Je fais une promenade dans le parc.", "einen Spaziergang machen"],
                    ["Wie wäre es mit einem Ausflug an den See?",
                     "Et si on faisait une excursion au lac ?", "proposition"],
                    ["Wir fahren am Sonntag in die Berge.",
                     "Dimanche, nous allons à la montagne.", "fahren + accusatif"],
                    ["Er besucht seine Freunde in Köln.",
                     "Il rend visite à ses amis à Cologne.", "besuchen + accusatif"],
                ],
                erreurs=[
                    ["Wir gehen schwimmen in der See.",
                     "Wir gehen schwimmen in die See / an den See.",
                     "mouvement vers un lieu : accusatif."],
                ],
                conseil="Apprenez les paires : gehen schwimmen, Rad fahren, einkaufen gehen.",
            ),
        ],
        vocabulaire=[
            mot("das Wochenende (die Wochenenden)", "le week-end",
                "Am Wochenende schlafe ich lang.", "Le week-end, je dors tard."),
            mot("der Ausflug (die Ausflüge)", "l'excursion",
                "Wir machen einen Ausflug.", "Nous faisons une excursion."),
            mot("der Spaziergang (die Spaziergänge)", "la promenade",
                "Der Spaziergang war schön.", "La promenade était belle."),
            mot("der Park (die Parks)", "le parc", "Wir gehen in den Park.",
                "Nous allons au parc."),
            mot("der See (die Seen)", "le lac", "Der See ist kalt.", "Le lac est froid."),
            mot("das Gebirge (die Gebirge)", "la montagne",
                "Wir fahren ins Gebirge.", "Nous allons à la montagne."),
            mot("die Stadt (die Städte)", "la ville", "Die Stadt ist groß.",
                "La ville est grande."),
            mot("der Bahnhof (die Bahnhöfe)", "la gare", "Der Bahnhof ist nah.",
                "La gare est proche."),
            mot("der Zoo (die Zoos)", "le zoo", "Wir gehen in den Zoo.",
                "Nous allons au zoo."),
            mot("das Museum (die Museen)", "le musée", "Das Museum ist neu.",
                "Le musée est nouveau."),
            mot("schwimmen", "nager", "Ich schwimme gern.", "J'aime nager."),
            mot("Rad fahren", "faire du vélo", "Am Sonntag fahre ich Rad.",
                "Dimanche, je fais du vélo."),
            mot("spazieren", "se promener", "Wir spazieren durch die Stadt.",
                "Nous nous promenons en ville."),
            mot("einkaufen gehen", "aller faire les courses",
                "Ich gehe einkaufen.", "Je vais faire les courses."),
            mot("besuchen", "rendre visite à", "Wir besuchen Freunde.",
                "Nous rendons visite à des amis."),
        ],
        dialogues=[
            dialogue(
                titre="Wochenendpläne",
                presentation="Deux amis organisent leur week-end.",
                situation="Un café, jeudi soir.",
                lignes=[
                    ("Jonas", "Was machst du am Wochenende?",
                     "Que fais-tu ce week-end ?"),
                    ("Amina", "Am Samstag gehen wir schwimmen. Und du?",
                     "Samedi, nous allons nager. Et toi ?"),
                    ("Jonas", "Ich mache einen Ausflug an den See.",
                     "Je fais une excursion au lac."),
                    ("Amina", "Wie fährst du dahin? Mit dem Zug?",
                     "Comment y vas-tu ? En train ?"),
                    ("Jonas", "Nein, wir fahren mit dem Fahrrad. Es ist nicht weit.",
                     "Non, nous y allons à vélo. Ce n'est pas loin."),
                    ("Amina", "Ich komme gern mit, wenn ihr noch Platz habt.",
                     "Je viens volontiers avec vous si vous avez de la place."),
                    ("Jonas", "Natürlich! Wir treffen uns am Bahnhof um neun.",
                     "Bien sûr ! On se retrouve à la gare à neuf heures."),
                ],
                explications=[
                    {"expression": "dahin", "sens": "là-bas, y",
                     "note": "adverbe de lieu : wohin."},
                    {"expression": "Natürlich!", "sens": "bien sûr !",
                     "note": "acceptation enthousiaste."},
                ],
                prononciation=[
                    {"son": "ig", "explication": "souvent « ich » devant une consonne.",
                     "exemples": ["wenig", "richtig", "Natürlich"]},
                ],
            ),
            dialogue(
                titre="Am Sonntag in der Stadt",
                presentation="Amina décrit sa journée à sa colocataire.",
                situation="Le dimanche soir, à la maison.",
                lignes=[
                    ("Leila", "Wie war dein Tag in der Stadt?",
                     "Comment s'est passée ta journée en ville ?"),
                    ("Amina", "Schön. Zuerst bin ich in die Stadt gefahren.",
                     "Bien. D'abord je suis allée en ville."),
                    ("Leila", "Wo warst du? Im Museum?",
                     "Où étais-tu ? Au musée ?"),
                    ("Amina", "Nein, ich war im Park und dann in einem Café.",
                     "Non, j'étais au parc puis dans un café."),
                    ("Leila", "Hast du etwas gekauft?",
                     "As-tu acheté quelque chose ?"),
                    ("Amina", "Ja, ich habe ein Buch gekauft. Es lag auf einem Tisch im Café.",
                     "Oui, j'ai acheté un livre. Il était sur une table du café."),
                ],
                explications=[
                    {"expression": "Wie war … ?", "sens": "comment s'est passé … ?",
                     "note": "demander un bilan."},
                    {"expression": "Es lag auf einem Tisch.",
                     "sens": "il était sur une table",
                     "note": "liegen au Präteritum : lag, position → datif."},
                ],
                prononciation=[
                    {"son": "au", "explication": "« oy » arrondi.", "exemples": ["auch", "auf", "schauen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "w", "explication": "se prononce « v ».", "exemples": ["wo", "wir", "Wochenende"]},
        ],
        erreurs=[
            ["Ich gehe in den See.", "Ich gehe in den See schwimmen / an den See.",
             "pour le mouvement vers le lac : an den See ou in die See (mer)."],
        ],
        resume=(
            "Les prépositions à deux cas : accusatif pour wohin (mouvement), "
            "datif pour wo (position). Activités du week-end : schwimmen gehen, "
            "Rad fahren, einen Ausflug machen, einen Spaziergang machen, "
            "einkaufen gehen, besuchen."
        ),
        essentiel=[
            "wohin → accusatif ; wo → datif.",
            "in, an, auf, unter, vor, hinter, neben, zwischen.",
            "Activités : schwimmen gehen, Rad fahren, einkaufen gehen.",
            "Proposer : Lass uns …, Wie wäre es mit … ?",
        ],
        expressions=[
            "Was machst du am Wochenende ? — Que fais-tu ce week-end ?",
            "Lass uns schwimmen gehen. — Allons nager.",
            "Wie wäre es mit einem Ausflug ? — Et si on faisait une excursion ?",
            "Natürlich! — Bien sûr !",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Im Restaurant — bestellen und bezahlen",
        titre_fr="Au restaurant — commander et payer",
        objectifs=[
            "Réserver une table et commander un repas.",
            "Nommer les plats et les boissons.",
            "Demander l'addition et payer.",
        ],
        intro=(
            "Au restaurant, on passe par quatre étapes : saluer, commander, "
            "manger, payer. Chaque étape a ses formules. Le vouvoiement est la "
            "norme avec le personnel ; entre amis, on tutoie."
        ),
        grammaire=[
            grammaire(
                titre="1. Commander et demander",
                texte=(
                    "Pour commander, on emploie souvent le conditionnel de "
                    "politesse : **Ich hätte gern …** (je voudrais), **Ich möchte "
                    "…** (je voudrais), **Könnte ich … haben ?** (pourrais-je "
                    "avoir). Pour demander un conseil : **Was empfehlen Sie?** "
                    "(que recommandez-vous ?).\n\n"
                    "Pour l'addition : **Die Rechnung, bitte.** / **Zahlen, "
                    "bitte.** Pour payer ensemble : **Wir zahlen getrennt.** (nous "
                    "payons séparément) ou **Ich bezahle.**"
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["commander", "Ich hätte gern ein Schnitzel."],
                        ["demander conseil", "Was empfehlen Sie?"],
                        ["demander l'addition", "Die Rechnung, bitte."],
                        ["payer", "Ich bezahle. / Wir zahlen getrennt."],
                        ["réserver", "Ich möchte einen Tisch reservieren."],
                    ],
                },
                exemples=[
                    ["Ich hätte gern ein Schnitzel mit Pommes.",
                     "Je voudrais un escalope avec des frites.", "hätte gern"],
                    ["Was empfehlen Sie? Das Schnitzel oder der Fisch?",
                     "Que recommandez-vous ? L'escalope ou le poisson ?", "conseil"],
                    ["Könnte ich noch ein Glas Wasser haben?",
                     "Pourrais-je encore avoir un verre d'eau ?", "conditionnel de politesse"],
                    ["Die Rechnung, bitte. Zahlen Sie zusammen oder getrennt?",
                     "L'addition, s'il vous plaît. Vous payez ensemble ou séparément ?",
                     "question du personnel"],
                    ["Wir möchten einen Tisch für zwei reservieren.",
                     "Nous voudrions réserver une table pour deux.", "reservieren"],
                ],
                erreurs=[
                    ["Ich will ein Schnitzel.",
                     "Ich hätte gern ein Schnitzel.",
                     "au restaurant, le conditionnel de politesse est attendu."],
                    ["Gib mir die Rechnung!",
                     "Die Rechnung, bitte.",
                     "l'impératif sec est impoli ; ajoutez bitte."],
                ],
                conseil="Trois formules suffisent : Ich hätte gern …, Was empfehlen Sie?, Die Rechnung, bitte.",
            ),
            grammaire(
                titre="2. Les plats, les boissons et les goûts",
                texte=(
                    "Pour décrire un plat : **scharf** (épicé), **süß** (sucré), "
                    "**salzig** (salé), **lecker** (délicieux), **frisch** (frais), "
                    "**vegetarisch** (végétarien), **vegan**. Pour dire que l'on a "
                    "aimé : **Es hat gut geschmeckt.** (c'était bon), **Ich mag "
                    "** (j'aime)."
                ),
                tableau={
                    "entetes": ["Allemand", "Français"],
                    "lignes": [
                        ["das Schnitzel", "l'escalope"],
                        ["der Fisch", "le poisson"],
                        ["die Pommes", "les frites"],
                        ["der Salat", "la salade"],
                        ["die Suppe", "la soupe"],
                        ["das Wasser", "l'eau"],
                        ["der Kaffee", "le café"],
                        ["das Bier", "la bière"],
                    ],
                },
                exemples=[
                    ["Das Schnitzel ist sehr lecker.", "L'escalope est très bonne.", "lecker"],
                    ["Ich mag keinen Fisch.", "Je n'aime pas le poisson.", "aimer en négation"],
                    ["Ist das Essen scharf?", "Le plat est-il épicé ?", "scharf"],
                    ["Wir möchten vegetarisch essen.", "Nous voulons manger végétarien.", "vegetarisch"],
                    ["Es hat sehr gut geschmeckt, danke.", "C'était très bon, merci.", "schmecken"],
                ],
                erreurs=[
                    ["Es schmeckt gut.", "Es hat gut geschmeckt.",
                     "au passé, on dit hat geschmeckt."],
                ],
                conseil="Apprenez les paires : das Schnitzel/die Pommes, der Fisch/die Suppe.",
            ),
        ],
        vocabulaire=[
            mot("das Restaurant (die Restaurants)", "le restaurant",
                "Das Restaurant ist klein.", "Le restaurant est petit."),
            mot("der Teller (die Teller)", "l'assiette", "Der Teller ist heiß.",
                "L'assiette est chaude."),
            mot("das Glas (die Gläser)", "le verre", "Ein Glas Wasser, bitte.",
                "Un verre d'eau, s'il vous plaît."),
            mot("die Rechnung (die Rechnungen)", "l'addition", "Die Rechnung, bitte.",
                "L'addition, s'il vous plaît."),
            mot("die Speisekarte (die Speisekarten)", "la carte",
                "Die Speisekarte, bitte.", "La carte, s'il vous plaît."),
            mot("der Kellner / die Kellnerin", "le serveur / la serveuse",
                "Der Kellner ist freundlich.", "Le serveur est aimable."),
            mot("die Vorspeise (die Vorspeisen)", "l'entrée", "Zuerst die Vorspeise.",
                "D'abord l'entrée."),
            mot("das Hauptgericht (die Hauptgerichte)", "le plat principal",
                "Das Hauptgericht ist groß.", "Le plat principal est grand."),
            mot("der Nachtisch (die Nachtische)", "le dessert", "Der Nachtisch ist süß.",
                "Le dessert est sucré."),
            mot("das Brot (die Brote)", "le pain", "Das Brot ist frisch.", "Le pain est frais."),
            mot("bestellen", "commander", "Ich bestelle ein Schnitzel.",
                "Je commande une escalope."),
            mot("reservieren", "réserver", "Wir reservieren einen Tisch.",
                "Nous réservons une table."),
            mot("zahlen", "payer", "Ich zahle mit Karte.", "Je paie par carte."),
            mot("schmecken", "avoir bon goût", "Es schmeckt gut.", "C'est bon."),
            mot("empfehlen", "recommander", "Was empfehlen Sie?",
                "Que recommandez-vous ?"),
        ],
        dialogues=[
            dialogue(
                titre="Im Restaurant",
                presentation="Amina et Jonas dînent au restaurant.",
                situation="Un restaurant du quartier, samedi soir.",
                lignes=[
                    ("Kellnerin", "Guten Abend! Haben Sie reserviert?",
                     "Bonsoir ! Avez-vous réservé ?"),
                    ("Jonas", "Ja, wir haben einen Tisch für zwei reserviert, Name Schmidt.",
                     "Oui, nous avons réservé une table pour deux, nom Schmidt."),
                    ("Kellnerin", "Hier bitte. Die Speisekarte.", "Par ici. La carte."),
                    ("Amina", "Danke. Was empfehlen Sie?",
                     "Merci. Que recommandez-vous ?"),
                    ("Kellnerin", "Das Schnitzel mit Pommes ist sehr beliebt.",
                     "L'escalope avec frites est très appréciée."),
                    ("Jonas", "Dann hätte ich gern ein Schnitzel.",
                     "Alors je voudrais une escalope."),
                    ("Amina", "Und ich nehme den Fisch mit Salat.",
                     "Et moi je prends le poisson avec salade."),
                    ("Kellnerin", "Zu trinken?", "Comme boisson ?"),
                    ("Amina", "Ein Glas Wasser und ein Kaffee nachher, bitte.",
                     "Un verre d'eau et un café après, s'il vous plaît."),
                    ("Kellnerin", "Sehr gut.", "Très bien."),
                ],
                explications=[
                    {"expression": "Name Schmidt", "sens": "au nom de Schmidt",
                     "note": "pour donner le nom de la réservation."},
                    {"expression": "Zu trinken?", "sens": "comme boisson ?",
                     "note": "forme elliptique du personnel."},
                ],
                prononciation=[
                    {"son": "pf", "explication": "« pf » se prononce d'un coup.",
                     "exemples": ["Pommes", "Pferd", "pfeifen"]},
                ],
            ),
            dialogue(
                titre="Zahlen bitte",
                presentation="Fin de repas, on demande l'addition.",
                situation="Le même restaurant, une heure plus tard.",
                lignes=[
                    ("Amina", "Es hat sehr gut geschmeckt, danke.",
                     "C'était très bon, merci."),
                    ("Jonas", "Die Rechnung, bitte.", "L'addition, s'il vous plaît."),
                    ("Kellnerin", "Zusammen oder getrennt?",
                     "Ensemble ou séparément ?"),
                    ("Jonas", "Getrennt, bitte.", "Séparément, s'il vous plaît."),
                    ("Kellnerin", "Das macht 14,50 und 18,00 Euro.",
                     "Ça fait 14,50 et 18,00 euros."),
                    ("Amina", "Ich zahle mit Karte.", "Je paie par carte."),
                    ("Kellnerin", "Natürlich. Vielen Dank!", "Bien sûr. Merci beaucoup !"),
                ],
                explications=[
                    {"expression": "Zusammen oder getrennt?",
                     "sens": "ensemble ou séparément ?",
                     "note": "question standard du personnel."},
                    {"expression": "Das macht …", "sens": "ça fait …",
                     "note": "pour annoncer le total."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts ».", "exemples": ["zusammen", "zahlen", "das"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ch", "explication": "doux après i, e, ä, ö, ü.",
             "exemples": ["milch", "durch", "Rechnung"]},
        ],
        erreurs=[
            ["Ich will zahlen.", "Die Rechnung, bitte.", "évitez le direct ; demandez poliment."],
        ],
        resume=(
            "Commander : Ich hätte gern …, Was empfehlen Sie?, Die Rechnung, "
            "bitte. Vocabulaire : das Schnitzel, die Pommes, der Fisch, die "
            "Suppe, das Glas, die Rechnung. Payer : zusammen oder getrennt."
        ),
        essentiel=[
            "Ich hätte gern … / Ich möchte …",
            "Was empfehlen Sie?",
            "Die Rechnung, bitte. / Zusammen oder getrennt?",
            "Vocabulaire : Schnitzel, Pommes, Fisch, Suppe, Glas, Rechnung.",
        ],
        expressions=[
            "Ich hätte gern … — Je voudrais …",
            "Was empfehlen Sie ? — Que recommandez-vous ?",
            "Die Rechnung, bitte. — L'addition, s'il vous plaît.",
            "Zusammen oder getrennt ? — Ensemble ou séparément ?",
            "Es hat gut geschmeckt. — C'était bon.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Kurznachrichten — ja, nein, doch",
        titre_fr="Messages courts — ja, nein, doch",
        objectifs=[
            "Répondre par ja, nein, doch à une question négative.",
            "Écrire un message court.",
            "Parler de ses déplacements.",
        ],
        intro=(
            "Un message court doit être clair : lieu, heure, proposition. Et "
            "quand on répond à une question négative, l'allemand a un mot très "
            "précis : **doch**, qui signifie « si » (contredire une négation)."
        ),
        grammaire=[
            grammaire(
                titre="1. ja, nein, doch : répondre à une question négative",
                texte=(
                    "À une question négative, **doch** contredit la négation : "
                    "**Kommst du nicht mit? — Doch, ich komme.** (si, je viens). "
                    "**Nein** confirme la négation : **Nein, ich komme nicht.**\n\n"
                    "**Ja** répond à une question affirmative : **Kommst du mit? "
                    "— Ja, ich komme.**"
                ),
                tableau={
                    "entetes": ["Question", "Réponse", "Sens"],
                    "lignes": [
                        ["Kommst du mit?", "Ja, ich komme.", "oui"],
                        ["Kommst du mit?", "Nein, ich komme nicht.", "non"],
                        ["Kommst du nicht mit?", "Doch, ich komme.", "si"],
                        ["Kommst du nicht mit?", "Nein, ich komme nicht.", "non"],
                    ],
                },
                exemples=[
                    ["Hast du keine Zeit? — Doch, ich habe Zeit.",
                     "Tu n'as pas le temps ? — Si, j'ai le temps.", "doch contredit"],
                    ["Kommst du nicht mit? — Doch, ich komme gern.",
                     "Tu ne viens pas ? — Si, je viens volontiers.", "doch"],
                    ["Ist das nicht teuer? — Doch, es ist teuer.",
                     "Ce n'est pas cher ? — Si, c'est cher.", "attention au sens"],
                    ["Magst du keinen Kaffee? — Nein, ich mag keinen Kaffee.",
                     "Tu n'aimes pas le café ? — Non, je n'aime pas le café.", "nein"],
                    ["Fährst du nicht nach Hause? — Doch, ich fahre nach Hause.",
                     "Tu ne rentres pas ? — Si, je rentre.", "doch"],
                ],
                erreurs=[
                    ["Kommst du nicht mit? — Ja, ich komme.",
                     "Kommst du nicht mit? — Doch, ich komme.",
                     "à une question négative, on répond doch, pas ja."],
                ],
                comparaison=(
                    "Le français a « si » pour contredire une négation ; l'allemand "
                    "a **doch**. C'est exactement le même usage."
                ),
                conseil="Question négative + réponse positive → doch. Question négative + réponse négative → nein.",
            ),
            grammaire(
                titre="2. Écrire un message court",
                texte=(
                    "Un message A2 est simple : salutation, information, "
                    "proposition, signature. On utilise le présent et le Perfekt. "
                    "Formules : **Liebe/r …**, **Hallo …**, **Bis bald**, **Viele "
                    "Grüße**, **LG** (liebe Grüße). Pour proposer : **Treffen wir "
                    "uns um … ?**, **Ich schlage vor, … zu …**"
                ),
                tableau={
                    "entetes": ["Fonction", "Formule"],
                    "lignes": [
                        ["saluer", "Hallo Lena, / Liebe Lena,"],
                        ["proposer", "Treffen wir uns um 15 Uhr am Bahnhof?"],
                        ["confirmer", "Ja, das passt mir gut."],
                        ["refuser poliment", "Leider nicht, ich habe Zeit? nein: ich habe keine Zeit."],
                        ["clore", "Bis bald, Viele Grüße, LG"],
                    ],
                },
                exemples=[
                    ["Hallo Marco, ich komme um 15 Uhr. Treffen wir uns am Bahnhof?",
                     "Salut Marco, j'arrive à 15 h. On se retrouve à la gare ?",
                     "message court"],
                    ["Liebe Frau Schneider, vielen Dank für Ihre Hilfe.",
                     "Chère Mme Schneider, merci beaucoup pour votre aide.",
                     "message formel"],
                    ["Bis bald, LG", "À bientôt, gros bisous (informel)",
                     "signature courante"],
                    ["Ja, das passt mir gut.", "Oui, ça me convient.", "confirmation"],
                    ["Leider nicht, ich habe keine Zeit.", "Malheureusement non, je n'ai pas le temps.",
                     "refus poli"],
                ],
                erreurs=[
                    ["Ja, das passt mir schlecht.", "Ja, das passt mir gut.",
                     "pour accepter, on dit gut."],
                ],
                conseil="Un message = 3 lignes : salutation, information, proposition.",
            ),
        ],
        vocabulaire=[
            mot("die Nachricht (die Nachrichten)", "le message, la nouvelle",
                "Ich schreibe eine Nachricht.", "J'écris un message."),
            mot("der Termin (die Termine)", "le rendez-vous",
                "Ich habe einen Termin.", "J'ai un rendez-vous."),
            mot("die Uhrzeit (die Uhrzeiten)", "l'heure", "Um welche Uhrzeit?",
                "À quelle heure ?"),
            mot("der Bahnsteig (die Bahnsteige)", "le quai", "Der Bahnsteig ist voll.",
                "Le quai est plein."),
            mot("die Fahrkarte (die Fahrkarten)", "le billet", "Ich kaufe eine Fahrkarte.",
                "J'achète un billet."),
            mot("der Zug (die Züge)", "le train", "Der Zug kommt um zehn.", "Le train arrive à dix heures."),
            mot("das Fahrrad (die Fahrräder)", "le vélo", "Mein Fahrrad ist neu.",
                "Mon vélo est neuf."),
            mot("der Bus (die Busse)", "le bus", "Der Bus ist pünktlich.", "Le bus est à l'heure."),
            mot("zu Fuß", "à pied", "Ich gehe zu Fuß.", "Je vais à pied."),
            mot("passen", "convenir", "Das passt mir gut.", "Ça me convient bien."),
            mot("bestätigen", "confirmer", "Ich bestätige den Termin.", "Je confirme le rendez-vous."),
            mot("absagen", "annuler", "Ich sage den Termin ab.", "J'annule le rendez-vous."),
            mot("treffen", "rencontrer", "Wir treffen uns um zehn.", "On se retrouve à dix heures."),
            mot("verschieben", "reporter", "Können wir den Termin verschieben?",
                "Peut-on reporter le rendez-vous ?"),
        ],
        dialogues=[
            dialogue(
                titre="Eine kurze Nachricht",
                presentation="Amina écrit à Leila pour proposer un rendez-vous.",
                situation="Sur le téléphone, le jeudi soir.",
                lignes=[
                    ("Amina (Nachricht)", "Hallo Leila, ich habe am Samstag einen Ausflug an den See gemacht. Kommst du mit?",
                     "Salut Leila, j'ai fait une excursion au lac samedi. Tu viens ?"),
                    ("Leila (Nachricht)", "Kommst du nicht lieber am Sonntag? Samstag habe ich keine Zeit.",
                     "Tu ne préfères pas dimanche ? Samedi je n'ai pas le temps."),
                    ("Amina (Nachricht)", "Doch, ich komme gern am Samstag. Treffen wir uns um neun am Bahnhof?",
                     "Si, je viens volontiers samedi. On se retrouve à neuf heures à la gare ?"),
                    ("Leila (Nachricht)", "Ja, das passt mir gut. Bis Samstag!",
                     "Oui, ça me convient. À samedi !"),
                ],
                explications=[
                    {"expression": "Kommst du nicht lieber … ?",
                     "sens": "tu ne préfères pas … ?",
                     "note": "proposition alternative."},
                    {"expression": "Doch, ich komme gern",
                     "sens": "si, je viens volontiers",
                     "note": "doch contredit la négation implicite."},
                ],
                prononciation=[
                    {"son": "st", "explication": "« sht » au début d'un mot.",
                     "exemples": ["Samstag", "Stadt", "stehen"]},
                ],
            ),
            dialogue(
                titre="Am Bahnsteig",
                presentation="Jonas attend le train et téléphone à un ami.",
                situation="Le samedi matin, à la gare.",
                lignes=[
                    ("Jonas", "Hallo Marco, ich bin am Bahnsteig. Der Zug kommt um neun.",
                     "Salut Marco, je suis sur le quai. Le train arrive à neuf heures."),
                    ("Marco", "Kommst du nicht später? Ich habe noch Zeit.",
                     "Tu ne viens pas plus tard ? J'ai encore le temps."),
                    ("Jonas", "Doch, ich komme um neun. Wo bist du?",
                     "Si, je viens à neuf heures. Où es-tu ?"),
                    ("Marco", "Ich bin zu Hause. Ich fahre mit dem Bus.",
                     "Je suis à la maison. Je prends le bus."),
                    ("Jonas", "Okay. Treffen wir uns am Bahnhof.",
                     "Ok. On se retrouve à la gare."),
                ],
                explications=[
                    {"expression": "am Bahnsteig", "sens": "sur le quai",
                     "note": "position → datif : am = an dem."},
                    {"expression": "zu Hause", "sens": "à la maison",
                     "note": "position, sans article."},
                ],
                prononciation=[
                    {"son": "ng", "explication": "« ng » long, sans « g » dur.",
                     "exemples": ["ding", "lang", "Samstag"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "pf", "explication": "« pf » d'un coup.", "exemples": ["Pommes", "Paket", "pflücken"]},
        ],
        erreurs=[
            ["Kommst du nicht? — Ja.",             "Kommst du nicht? — Doch.", "à une question négative, on répond doch."],
        ],
        resume=(
            "Répondre : ja (question positive), nein (négation), doch (contredit "
            "une négation). Message court : salutation, information, proposition, "
            "signature. Déplacements : der Bahnsteig, die Fahrkarte, der Zug, "
            "das Fahrrad, zu Fuß."
        ),
        essentiel=[
            "ja / nein / doch.",
            "Message : Hallo …, Treffen wir uns um … ?, Bis bald.",
            "Vocabulaire : Bahnsteig, Fahrkarte, Zug, Fahrrad, zu Fuß.",
            "passen, bestätigen, absagen, verschieben.",
        ],
        expressions=[
            "Kommst du mit ? — Tu viens ?",
            "Doch, ich komme. — Si, je viens.",
            "Treffen wir uns um … ? — On se retrouve à … ?",
            "Das passt mir gut. — Ça me convient.",
            "Bis bald! — À bientôt !",
        ],
    ),
]

EXERCICES = [
    exercice("u03-l01-ex01", "u03", "u03-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["das Wochenende", "le week-end"], ["der Ausflug", "l'excursion"],
                 ["der Spaziergang", "la promenade"], ["der Park", "le parc"],
                 ["der See", "le lac"], ["das Gebirge", "la montagne"],
                 ["der Bahnhof", "la gare"], ["der Zoo", "le zoo"],
                 ["das Museum", "le musée"], ["die Stadt", "la ville"],
             ], "Vérifiez l'article.")]),
    exercice("u03-l01-ex02", "u03", "u03-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["nager", "schwimmen"], ["faire du vélo", "Rad fahren"],
                 ["se promener", "spazieren"], ["faire les courses", "einkaufen gehen"],
                 ["rendre visite", "besuchen"], ["la gare", "der Bahnhof"],
                 ["le billet", "die Fahrkarte"], ["le train", "der Zug"],
                 ["le vélo", "das Fahrrad"], ["à pied", "zu Fuß"],
             ], "Pensez à l'article.")]),
    exercice("u03-l01-ex03", "u03", "u03-l01", "articles-pluriels",
             "Choisissez la forme correcte (wohin ou wo ?).",
             [qcm("Ich gehe ___ Park. (in)",
                  ["in den", "in dem", "im"], 0, "mouvement → accusatif : in den."),
              qcm("Ich bin ___ Park. (in)",
                  ["in dem", "in den", "ins"], 0, "position → datif : in dem / im."),
              qcm("Wir fahren ___ See. (an)",
                  ["an den", "an dem", "am"], 0, "mouvement → an den."),
              qcm("Das Buch liegt ___ Tisch. (auf)",
                  ["auf dem", "auf den", "aufs"], 0, "position → auf dem."),
              qcm("Leg das Buch ___ Tisch! (auf)",
                  ["auf den", "auf dem", "aufs"], 0, "wohin → auf den.")]),
    exercice("u03-l01-ex04", "u03", "u03-l01", "conjugaison",
             "Mettez le verbe au Perfekt.",
             [completion("Wir ___ an den See ___. (fahren)",
                         ["sind … gefahren", "sind gefahren"], "fahren → sein."),
              completion("Wir ___ schwimmen ___. (gehen)",
                         ["sind … gegangen", "sind gegangen"], "gehen → sein."),
              completion("Ich ___ Rad ___. (fahren)",
                         ["bin … gefahren", "bin gefahren"], "Rad fahren → sein."),
              completion("Ich ___ einen Ausflug ___. (machen)",
                         ["habe … gemacht", "habe gemacht"], "machen → haben.")]),
    exercice("u03-l02-ex01", "u03", "u03-l02", "grammaire",
             "Choisissez la forme correcte.",
             [qcm("Wohin gehst du? — ___ Park. (in)",
                  ["In den", "Im", "In dem"], 0, "wohin → accusatif."),
              qcm("Wo bist du? — ___ Park. (in)",
                  ["Im", "In den", "Ins"], 0, "wo → datif."),
              qcm("Wir fahren ___ See. (an)",
                  ["an den", "am", "an dem"], 0, "mouvement → an den."),
              qcm("Kommst du nicht? — ___, ich komme. (doch)",
                  ["Doch", "Ja", "Nein"], 0, "question négative → doch."),
              qcm("Kommst du nicht? — ___, ich komme nicht. (nein)",
                  ["Nein", "Doch", "Ja"], 0, "négation confirmée → nein.")]),
    exercice("u03-l02-ex02", "u03", "u03-l02", "completion",
             "Complétez avec la préposition et l'article.",
             [completion("Ich gehe ___ ___ Park. (in)",
                         ["in den"], "wohin → in den."),
              completion("Ich bin ___ ___ Park. (in)",
                         ["im"], "wo → im = in dem."),
              completion("Wir fahren ___ ___ See. (an)",
                         ["an den"], "wohin → an den."),
              completion("Das Buch liegt ___ ___ Tisch. (auf)",
                         ["auf dem"], "position → auf dem.")]),
    exercice("u03-l02-ex03", "u03", "u03-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / gehe / in / den / Park",
                    ["Ich gehe in den Park."], "wohin → in den."),
              ordre("ich / bin / im / Park",
                    ["Ich bin im Park."], "wo → im."),
              ordre("wir / fahren / an / den / See",
                    ["Wir fahren an den See."], "wohin → an den."),
              ordre("das Buch / liegt / auf / dem / Tisch",
                    ["Das Buch liegt auf dem Tisch."], "position → auf dem.")]),
    exercice("u03-l02-ex04", "u03", "u03-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich gehe am Wochenende in die Stadt.",
                         ["Je vais en ville le week-end."], "wohin → in die."),
              traduction("Wir fahren an den See.",
                         ["Nous allons au lac."], "an den See."),
              traduction("Das Buch liegt auf dem Tisch.",
                         ["Le livre est sur la table."], "position → auf dem.")]),
    exercice("u03-l02-ex05", "u03", "u03-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Nous allons au parc.",
                         ["Wir gehen in den Park.", "Wir gehen in den Park"],
                         "wohin → in den."),
              traduction("Je suis au parc.",
                         ["Ich bin im Park.", "Ich bin im Park"], "wo → im."),
              traduction("Je mets le livre sur la table.",
                         ["Ich lege das Buch auf den Tisch.",
                          "Ich lege das Buch auf den Tisch"], "wohin → auf den.")]),
    exercice("u03-l02-ex06", "u03", "u03-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Am Samstag fahren wir an den See. Wir schwimmen und machen einen Spaziergang. » — Où vont-ils ?",
                  ["Au lac", "À la montagne", "En ville"], 0, "« an den See »."),
              qcm("Que font-ils ?",
                  ["Nager et se promener", "Acheter", "Travailler"], 0,
                  "« schwimmen und einen Spaziergang machen »."),
              qcm("Quel temps indique le mouvement ?",
                  ["L'accusatif", "Le datif", "Le nominatif"], 0, "wohin → accusatif.")]),
    exercice("u03-l02-ex07", "u03", "u03-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich gehe in den Park. »",
                     ["Ich gehe in den Park.", "Ich gehe in den Park"], "wohin → in den."),
              dictee("Écoute : « Ich bin im Park. »",
                     ["Ich bin im Park.", "Ich bin im Park"], "wo → im."),
              dictee("Écoute : « Wir fahren an den See. »",
                     ["Wir fahren an den See.", "Wir fahren an den See"], "an den See.")]),
    exercice("u03-l03-ex01", "u03", "u03-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Am Samstag ___ wir schwimmen. (gehen)",
                         ["gehen"], "gehen + infinitif."),
              completion("Wir ___ mit dem Fahrrad. (fahren)",
                         ["fahren"], "fahren, présent."),
              completion("___ treffen uns am Bahnhof. (Wir)",
                         ["Wir"], "sujet."),
              completion("___ du mit? (Kommen)",
                         ["Kommst"], "kommen, question.")]),
    exercice("u03-l03-ex02", "u03", "u03-l03", "expression-ecrite",
             "Écrivez un message court pour proposer une sortie.",
             [production("Écrivez un message à un ami : proposez une sortie au parc dimanche.",
                         "Hallo …, lass uns am Sonntag in den Park gehen! Treffen wir uns um … ? Bis bald, …",
                         ["hallo", "lass uns", "in den park", "treffen wir uns", "bis bald"],
                         "Utilisez wohin (in den Park) et une proposition.",
                         "Relisez : accusatif pour le mouvement.")]),
    exercice("u03-l03-ex03", "u03", "u03-l03", "expression-orale",
             "Préparez une annonce orale de vos projets de week-end.",
             [production("Annoncez vos projets de week-end avec au moins deux activités.",
                         "Am Wochenende gehe ich … . Ich fahre … . Ich mache … .",
                         ["am wochenende", "gehe ich", "fahre ich", "mache ich"],
                         "Utilisez le présent et le Perfekt.",
                         "Parlez lentement.")]),
    exercice("u03-l03-ex04", "u03", "u03-l03", "mise-en-situation",
             "Mise en situation : au restaurant.",
             [production("Commandez un repas au restaurant (entrée, plat, boisson).",
                         "Guten Abend! Ich hätte gern … . Was empfehlen Sie? Zu trinken … . Die Rechnung, bitte.",
                         ["ich hätte gern", "was empfehlen sie", "zu trinken", "die rechnung"],
                         "Utilisez le conditionnel de politesse.",
                         "Jouez la scène avec un partenaire.")]),
    exercice("u03-l03-ex05", "u03", "u03-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 3.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich gehe in den Park.", "Ich gehe im Park.", "Ich gehe in dem Park."], 0,
                  "wohin → accusatif."),
              qcm("« Kommst du nicht? — ___, ich komme. »",
                  ["Doch", "Ja", "Nein"], 0, "question négative → doch."),
              completion("Die Rechnung, ___! (bitte)",
                         ["bitte"], "formule de politesse."),
              traduction("Nous allons au lac.",
                         ["Wir fahren an den See.", "Wir fahren an den See"], "an den See."),
              qcm("« Ich hätte gern … » est :",
                  ["une demande polie", "un ordre", "une question"], 0, "conditionnel de politesse.")]),
]

MODULE = [module(
    cle=CLE, numero=3, genre="unite",
    titre_de="Wochenende", titre_fr="Le week-end",
    resume_fr=(
        "Parler du week-end, dire où l'on va, réserver et commander au "
        "restaurant, écrire un message court. Grammaire : Wechselpräpositionen "
        "avec datif et accusatif, ja, nein, doch."
    ),
    objectifs=[
        "Parler du week-end et de ses activités.",
        "Dire où l'on souhaite aller avec les prépositions à deux cas.",
        "Expliquer comment se déplacer.",
        "Écrire et répondre à un message court.",
        "Réserver et commander au restaurant.",
    ],
    grammaire=("Wechselpräpositionen mit Dativ und Akkusativ\nja, nein und doch"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="3",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 3 — Wochenende",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich gehe in den Park. »",
                    ["Ich gehe in den Park.", "Ich gehe in den Park"], "wohin → in den."),
             dictee("Écoute : « Wir fahren an den See. »",
                    ["Wir fahren an den See.", "Wir fahren an den See"], "an den See."),
             qcm("Écoute : que signifie « doch » ?",
                 ["si (contredit une négation)", "non", "oui"], 0, "doch."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich hätte gern ein Schnitzel mit Pommes. Was empfehlen Sie? Die Rechnung, bitte. » — Où est la personne ?",
                 ["Au restaurant", "Au musée", "À la gare"], 0, "restaurant."),
             qcm("Que signifie « Getrennt, bitte » ?",
                 ["payer séparément", "payer ensemble", "réserver"], 0, "getrennt."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez un message pour proposer une sortie et donnez un rendez-vous.",
                       "Hallo …, lass uns … . Treffen wir uns um … ? Bis bald, …",
                       ["hallo", "lass uns", "treffen wir uns", "bis bald"],
                       "Utilisez wohin et une proposition.",
                       "Relisez l'accusatif."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Décrivez vos projets de week-end et justifiez.",
                       "Am Wochenende gehe ich … . Ich fahre …, weil … .",
                       ["am wochenende", "gehe ich", "weil"],
                       "Utilisez weil.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
