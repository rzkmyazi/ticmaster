# -*- coding: utf-8 -*-
"""Unité 11 — VON ORT ZU ORT (De lieu en lieu).

Thème du manuel : les déplacements et les lieux de vie.
Objectifs : comprendre un itinéraire · demander son chemin · comprendre les
informations de transport · réserver une chambre · rédiger un message de
réservation · dire ce que l'on voit · comparer des villes · parler de son
environnement.

Grammaire du sommaire : Relativsätze im Nominativ und Akkusativ.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u11"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Relativsätze im Nominativ",
        titre_fr="Les relatives au nominatif",
        objectifs=[
            "Reconnaître une relative au nominatif.",
            "Décrire un lieu, une ville.",
            "Relier deux idées avec der/die/das.",
        ],
        intro=(
            "Une **Relativsatz** (proposition relative) décrit un nom : **der "
            "Mann, der in Berlin wohnt** (l'homme qui habite à Berlin). Au "
            "nominatif, le pronom est **der** (masculin), **die** (féminin), "
            "**das** (neutre), **die** (pluriel). Le verbe est **à la fin**."
        ),
        grammaire=[
            grammaire(
                titre="1. La relative au nominatif",
                texte=(
                    "Le pronom relatif reprend le nom (l'antécédent) et s'accorde "
                    "en genre et en nombre avec lui, mais son **cas** dépend de "
                    "sa fonction dans la relative. Au nominatif (sujet de la "
                    "relative) : **der/die/das/die**.\n\n"
                    "**Das ist der Mann, der in Berlin wohnt.** (C'est l'homme qui "
                    "habite à Berlin)."
                ),
                tableau={
                    "entetes": ["Genre", "Nominatif", "Exemple"],
                    "lignes": [
                        ["masculin", "der", "der Mann, der wohnt"],
                        ["féminin", "die", "die Frau, die arbeitet"],
                        ["neutre", "das", "das Haus, das teuer ist"],
                        ["pluriel", "die", "die Leute, die lachen"],
                    ],
                },
                exemples=[
                    ["Das ist der Mann, der in Berlin wohnt.",
                     "C'est l'homme qui habite à Berlin.", "masculin"],
                    ["Das ist die Frau, die hier arbeitet.",
                     "C'est la femme qui travaille ici.", "féminin"],
                    ["Das ist das Haus, das sehr alt ist.",
                     "C'est la maison qui est très vieille.", "neutre"],
                    ["Das sind die Leute, die mir helfen.",
                     "Ce sont les gens qui m'aident.", "pluriel"],
                    ["Ich kenne den Ort, der schön ist.",
                     "Je connais l'endroit qui est beau.", "relatif"],
                ],
                erreurs=[
                    ["Das ist der Mann, den in Berlin wohnt.",
                     "Das ist der Mann, der in Berlin wohnt.",
                     "nominatif : der, pas den."],
                    ["Das ist die Frau, der hier arbeitet.",
                     "Das ist die Frau, die hier arbeitet.", "féminin : die."],
                ],
                comparaison=(
                    "En français, « qui » ne change pas. L'allemand accorde le "
                    "pronom avec l'antécédent et place le verbe à la fin."
                ),
                conseil="Antécédent → der/die/das/die ; verbe à la fin.",
            ),
            grammaire(
                titre="2. Décrire une ville, un lieu",
                texte=(
                    "Pour décrire : **die Stadt** (ville), **der Ort** (endroit), "
                    "**die Gegend** (quartier), **der Platz** (place), **die "
                    "Straße** (rue), **der Park**, **die Brücke**, **der Fluss**. "
                    "Adjectifs : **schön**, **alt**, **neu**, **groß**, **klein**, "
                    "**leise**, **laut**."
                ),
                tableau={
                    "entetes": ["Élément", "Allemand"],
                    "lignes": [
                        ["ville", "die Stadt"],
                        ["endroit", "der Ort"],
                        ["quartier", "die Gegend"],
                        ["place", "der Platz"],
                        ["rue", "die Straße"],
                        ["pont", "die Brücke"],
                    ],
                },
                exemples=[
                    ["Die Stadt ist sehr schön.", "La ville est très belle.", "ville"],
                    ["Der Ort ist ruhig.", "L'endroit est calme.", "endroit"],
                    ["Die Gegend ist grün.", "Le quartier est vert.", "quartier"],
                    ["Der Platz ist groß.", "La place est grande.", "place"],
                    ["Die Straße ist lang.", "La rue est longue.", "rue"],
                ],
                erreurs=[
                    ["Die Stadt ist schön.", "Die Stadt ist schön.", "correct."],
                ],
                conseil="Schön/alt/neu + nom au génitif ou attribut.",
            ),
        ],
        vocabulaire=[
            mot("die Stadt (die Städte)", "la ville", "Die Stadt ist groß.",
                "La ville est grande."),
            mot("der Ort (die Orte)", "l'endroit", "Der Ort ist schön.",
                "L'endroit est beau."),
            mot("die Gegend (die Gegenden)", "le quartier", "Die Gegend ist ruhig.",
                "Le quartier est calme."),
            mot("der Platz (die Plätze)", "la place", "Der Platz ist groß.",
                "La place est grande."),
            mot("die Straße (die Straßen)", "la rue", "Die Straße ist lang.",
                "La rue est longue."),
            mot("der Park (die Parks)", "le parc", "Der Park ist grün.",
                "Le parc est vert."),
            mot("die Brücke (die Brücken)", "le pont", "Die Brücke ist alt.",
                "Le pont est vieux."),
            mot("der Fluss (die Flüsse)", "la rivière", "Der Fluss ist breit.",
                "La rivière est large."),
            mot("das Viertel (die Viertel)", "le quartier", "Das Viertel ist alt.",
                "Le quartier est vieux."),
            mot("die Richtung (die Richtungen)", "la direction", "Die Richtung ist klar.",
                "La direction est claire."),
            mot("der Weg (die Wege)", "le chemin", "Der Weg ist kurz.", "Le chemin est court."),
            mot("wohnen", "habiter", "Ich wohne in Berlin.", "J'habite à Berlin."),
            mot("besichtigen", "visiter", "Wir besichtigen die Stadt.",
                "Nous visitons la ville."),
            mot("ruhig", "calme", "Der Ort ist ruhig.", "L'endroit est calme."),
            mot("laut", "bruyant", "Die Straße ist laut.", "La rue est bruyante."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Stadt beschreiben",
                presentation="Jonas décrit sa ville à Amina.",
                situation="Dans un café, un dimanche.",
                lignes=[
                    ("Amina", "Wie ist die Stadt, in der du wohnst?",
                     "Comment est la ville où tu habites ?"),
                    ("Jonas", "Es ist eine Stadt, die sehr schön ist.",
                     "C'est une ville qui est très belle."),
                    ("Amina", "Was gibt es dort?", "Qu'y a-t-il là-bas ?"),
                    ("Jonas", "Es gibt einen Fluss, der durch die Stadt fließt.",
                     "Il y a une rivière qui traverse la ville."),
                    ("Amina", "Und wie ist die Gegend?", "Et comment est le quartier ?"),
                    ("Jonas", "Ich wohne in einer Gegend, die ruhig und grün ist.",
                     "J'habite dans un quartier qui est calme et vert."),
                ],
                explications=[
                    {"expression": "die Stadt, in der du wohnst",
                     "sens": "la ville où tu habites",
                     "note": "relative avec préposition (in der)."},
                    {"expression": "der durch die Stadt fließt",
                     "sens": "qui traverse la ville",
                     "note": "relative nominatif."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Den Weg beschreiben",
                presentation="Un touriste demande son chemin.",
                situation="Dans la rue, un samedi.",
                lignes=[
                    ("Tourist", "Entschuldigung, ich suche den Bahnhof.",
                     "Excusez-moi, je cherche la gare."),
                    ("Amina", "Gehen Sie geradeaus und dann links.",
                     "Allez tout droit, puis à gauche."),
                    ("Tourist", "Ist es weit?", "C'est loin ?"),
                    ("Amina", "Nein, es ist nicht weit. Der Bahnhof, den Sie suchen, ist da vorne.",
                     "Non, ce n'est pas loin. La gare que vous cherchez est là devant."),
                    ("Tourist", "Danke schön!", "Merci beaucoup !"),
                    ("Amina", "Gern geschehen.", "Je vous en prie."),
                ],
                explications=[
                    {"expression": "Gehen Sie geradeaus", "sens": "allez tout droit",
                     "note": "impératif formel."},
                    {"expression": "den Sie suchen", "sens": "que vous cherchez",
                     "note": "relative accusatif."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mein"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
        ],
        erreurs=[
            ["Das ist der Mann, den in Berlin wohnt.",
             "Das ist der Mann, der in Berlin wohnt.", "nominatif."],
            ["die Frau, der hier arbeitet", "die Frau, die hier arbeitet", "féminin."],
        ],
        resume=(
            "Relative au nominatif : der/die/das/die + verbe à la fin. Décrire "
            "une ville : die Stadt, der Ort, die Gegend, der Platz, die Straße."
        ),
        essentiel=[
            "der/die/das/die + verbe à la fin.",
            "L'antécédent donne le genre et le nombre.",
            "Vocabulaire : Stadt, Ort, Gegend, Platz, Straße.",
            "Décrire : schön, alt, ruhig, laut.",
        ],
        expressions=[
            "Das ist der Mann, der … — C'est l'homme qui…",
            "Die Stadt, in der ich wohne, ist schön. — La ville où j'habite est belle.",
            "Gehen Sie geradeaus. — Allez tout droit.",
            "Gern geschehen. — Je vous en prie.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Relativsätze im Akkusativ",
        titre_fr="Les relatives à l'accusatif",
        objectifs=[
            "Employer les pronoms relatifs à l'accusatif.",
            "Comprendre des informations de transport.",
            "Réserver une chambre.",
        ],
        intro=(
            "Quand le relatif est objet direct, il prend la forme accusatif : "
            "**den** (masculin), **die** (féminin), **das** (neutre), **die** "
            "(pluriel) : **Der Mann, **den** ich kenne, wohnt in Berlin.**"
        ),
        grammaire=[
            grammaire(
                titre="1. La relative à l'accusatif",
                texte=(
                    "Le cas du pronom dépend de sa fonction dans la relative. "
                    "Objet direct → accusatif : **den** (masc.), **die** (fém.), "
                    "**das** (neutre), **die** (pluriel).\n\n"
                    "**Das ist der Mann, den ich kenne.** (C'est l'homme que je "
                    "connais). **Die Frau, die ich suche, arbeitet hier.**"
                ),
                tableau={
                    "entetes": ["Genre", "Nominatif", "Accusatif"],
                    "lignes": [
                        ["masculin", "der", "den"],
                        ["féminin", "die", "die"],
                        ["neutre", "das", "das"],
                        ["pluriel", "die", "die"],
                    ],
                },
                exemples=[
                    ["Das ist der Mann, den ich kenne.",
                     "C'est l'homme que je connais.", "masc. acc. : den"],
                    ["Das ist die Frau, die ich suche.",
                     "C'est la femme que je cherche.", "fém. acc. : die"],
                    ["Das ist das Haus, das wir kaufen wollen.",
                     "C'est la maison que nous voulons acheter.", "neutre : das"],
                    ["Das sind die Leute, die wir besuchen.",
                     "Ce sont les gens que nous rendons visite.", "pluriel : die"],
                    ["Der Ort, den ich mag, ist ruhig.",
                     "L'endroit que j'aime est calme.", "den"],
                ],
                erreurs=[
                    ["Der Mann, der ich kenne, wohnt hier.",
                     "Der Mann, den ich kenne, wohnt hier.",
                     "accusatif : den."],
                    ["Die Frau, der ich suche, arbeitet hier.",
                     "Die Frau, die ich suche, arbeitet hier.", "féminin : die."],
                ],
                comparaison=(
                    "En français, « que » ne change pas. L'allemand distingue "
                    "der (sujet) / den (objet direct) au masculin."
                ),
                conseil="Si le relatif est suivi d'un autre sujet (ich, wir), c'est un objet → accusatif.",
            ),
            grammaire(
                titre="2. Comprendre les informations de transport",
                texte=(
                    "Transport : **der Bahnhof** (gare), **die Haltestelle** "
                    "(arrêt), **die U-Bahn** (métro), **der Bus**, **die Straßenbahn** "
                    "(tram), **der Zug** (train), **die Fahrkarte** (ticket), "
                    "**umsteigen** (changer), **abfahren** (partir), **ankommen** "
                    "(arriver)."
                ),
                tableau={
                    "entetes": ["Élément", "Allemand"],
                    "lignes": [
                        ["gare", "der Bahnhof"],
                        ["arrêt", "die Haltestelle"],
                        ["métro", "die U-Bahn"],
                        ["train", "der Zug"],
                        ["ticket", "die Fahrkarte"],
                        ["changer", "umsteigen"],
                    ],
                },
                exemples=[
                    ["Der Zug fährt um acht Uhr ab.", "Le train part à huit heures.",
                     "abfahren"],
                    ["Der Zug kommt um zehn Uhr an.", "Le train arrive à dix heures.",
                     "ankommen"],
                    ["An der Haltestelle steigen wir um.",
                     "À l'arrêt, nous changeons.", "umsteigen"],
                    ["Ich brauche eine Fahrkarte.", "J'ai besoin d'un ticket.",
                     "Fahrkarte"],
                    ["Die U-Bahn ist schnell.", "Le métro est rapide.", "U-Bahn"],
                ],
                erreurs=[
                    ["Wir steigen an der Haltestelle um.",
                     "Wir steigen an der Haltestelle um.", "correct."],
                ],
                conseil="abfahren / ankommen / umsteigen : les trois verbes du trajet.",
            ),
        ],
        vocabulaire=[
            mot("der Bahnhof (die Bahnhöfe)", "la gare", "Der Bahnhof ist groß.",
                "La gare est grande."),
            mot("die Haltestelle (die Haltestellen)", "l'arrêt", "Die Haltestelle ist da.",
                "L'arrêt est là."),
            mot("die U-Bahn (die U-Bahnen)", "le métro", "Die U-Bahn ist schnell.",
                "Le métro est rapide."),
            mot("der Bus (die Busse)", "le bus", "Der Bus ist voll.", "Le bus est plein."),
            mot("die Straßenbahn (die Straßenbahnen)", "le tram", "Die Bahn ist gelb.",
                "Le tram est jaune."),
            mot("der Zug (die Züge)", "le train", "Der Zug ist pünktlich.",
                "Le train est ponctuel."),
            mot("die Fahrkarte (die Fahrkarten)", "le ticket", "Die Fahrkarte ist teuer.",
                "Le ticket est cher."),
            mot("der Fahrplan (die Fahrpläne)", "l'horaire", "Der Fahrplan ist neu.",
                "L'horaire est nouveau."),
            mot("das Zimmer (die Zimmer)", "la chambre", "Das Zimmer ist frei.",
                "La chambre est libre."),
            mot("die Reservierung (die Reservierungen)", "la réservation",
                "Die Reservierung ist da.", "La réservation est là."),
            mot("abfahren", "partir", "Der Zug fährt ab.", "Le train part."),
            mot("ankommen", "arriver", "Der Zug kommt an.", "Le train arrive."),
            mot("umsteigen", "changer", "Wir steigen um.", "Nous changeons."),
            mot("buchen", "réserver", "Ich buche ein Zimmer.", "Je réserve une chambre."),
            mot("pünktlich", "ponctuel", "Der Zug ist pünktlich.", "Le train est ponctuel."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Fahrkarte kaufen",
                presentation="Amina achète un ticket à la gare.",
                situation="Au guichet, un mardi matin.",
                lignes=[
                    ("Amina", "Guten Tag, ich möchte eine Fahrkarte nach Berlin.",
                     "Bonjour, je voudrais un ticket pour Berlin."),
                    ("Verkäufer", "Eine Fahrkarte, bitte. Hin und zurück?",
                     "Un ticket, s'il vous plaît. Aller-retour ?"),
                    ("Amina", "Ja, hin und zurück.", "Oui, aller-retour."),
                    ("Verkäufer", "Der Zug fährt um zehn Uhr ab.",
                     "Le train part à dix heures."),
                    ("Amina", "Danke. Und wann kommt er an?",
                     "Merci. Et quand arrive-t-il ?"),
                    ("Verkäufer", "Um zwanzig Uhr.", "À vingt heures."),
                ],
                explications=[
                    {"expression": "hin und zurück", "sens": "aller-retour",
                     "note": "formule."},
                    {"expression": "Der Zug fährt ab", "sens": "le train part",
                     "note": "abfahren, séparable."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
            dialogue(
                titre="Ein Zimmer reservieren",
                presentation="Jonas réserve une chambre d'hôtel.",
                situation="Au téléphone, un jeudi.",
                lignes=[
                    ("Jonas", "Guten Tag, ich möchte gern ein Zimmer reservieren.",
                     "Bonjour, je voudrais réserver une chambre."),
                    ("Rezeption", "Für wie viele Nächte?", "Pour combien de nuits ?"),
                    ("Jonas", "Für zwei Nächte.", "Pour deux nuits."),
                    ("Rezeption", "Wir haben ein Zimmer, das ruhig ist.",
                     "Nous avons une chambre qui est calme."),
                    ("Jonas", "Super. Was kostet es pro Nacht?",
                     "Super. Combien coûte-t-elle par nuit ?"),
                    ("Rezeption", "Achtzig Euro.", "Quatre-vingts euros."),
                ],
                explications=[
                    {"expression": "das Zimmer, das ruhig ist",
                     "sens": "la chambre qui est calme",
                     "note": "relative nominatif."},
                    {"expression": "pro Nacht", "sens": "par nuit", "note": "prix."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
        ],
        erreurs=[
            ["Der Mann, der ich kenne, wohnt hier.",
             "Der Mann, den ich kenne, wohnt hier.", "accusatif."],
            ["die Frau, der ich suche", "die Frau, die ich suche", "féminin."],
        ],
        resume=(
            "Relative à l'accusatif : den/die/das/die. Transport : Bahnhof, "
            "Haltestelle, U-Bahn, Zug, Fahrkarte. Verbes : abfahren, ankommen, "
            "umsteigen. Réserver : ein Zimmer buchen."
        ),
        essentiel=[
            "den (masc. acc.), die, das, die.",
            "Si le relatif est objet → accusatif.",
            "abfahren / ankommen / umsteigen.",
            "Vocabulaire : Bahnhof, Haltestelle, Fahrkarte, Zimmer.",
        ],
        expressions=[
            "Der Mann, den ich kenne, … — L'homme que je connais…",
            "Die Frau, die ich suche, … — La femme que je cherche…",
            "Der Zug fährt ab. — Le train part.",
            "Ich buche ein Zimmer. — Je réserve une chambre.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Von Ort zu Ort — Reisen und planen",
        titre_fr="De lieu en lieu — voyager et planifier",
        objectifs=[
            "Parler de ses déplacements.",
            "Planifier un trajet.",
            "Relier des informations avec des relatives.",
        ],
        intro=(
            "Pour raconter un voyage, on relie des lieux et des actions : **Die "
            "Stadt, in der ich bin, ist klein**, **Der Zug, den ich nehme, ist "
            "pünktlich**. C'est la relative qui permet de tout relier."
        ),
        grammaire=[
            grammaire(
                titre="1. Relier avec der/die/das",
                texte=(
                    "Le pronom reprend l'antécédent. Attention : si la relative "
                    "commence par une préposition, la préposition décide du cas "
                    "(relative avec préposition, unité 12). Ici, sans "
                    "préposition : nominatif **der/die/das/die** ou accusatif "
                    "**den/die/das/die**."
                ),
                tableau={
                    "entetes": ["Fonction", "masc.", "fém.", "neutre", "pluriel"],
                    "lignes": [
                        ["sujet", "der", "die", "das", "die"],
                        ["objet direct", "den", "die", "das", "die"],
                    ],
                },
                exemples=[
                    ["Der Ort, der ich besuche, ist schön.",
                     "L'endroit que je visite est beau.", "objet : den"],
                    ["Die Stadt, die ich kenne, ist groß.",
                     "La ville que je connais est grande.", "objet : die"],
                    ["Das Haus, das wir sehen, ist alt.",
                     "La maison que nous voyons est vieille.", "objet : das"],
                    ["Die Leute, die ich treffe, sind nett.",
                     "Les gens que je rencontre sont gentils.", "objet : die"],
                    ["Das ist der Weg, den wir nehmen.",
                     "C'est le chemin que nous prenons.", "den"],
                ],
                erreurs=[
                    ["Der Ort, der ich besuche, ist schön.",
                     "Der Ort, den ich besuche, ist schön.", "accusatif : den."],
                ],
                conseil="Sujet → der/die/das ; objet → den/die/das.",
            ),
            grammaire(
                titre="2. Planifier un trajet",
                texte=(
                    "Pour planifier : **Wir fahren nach Berlin**, **Wir nehmen den "
                    "Zug**, **Wir steigen in Leipzig um**, **Wir brauchen zwei "
                    "Stunden**. Prépositions de lieu : **nach** (destination), "
                    "**in** (+datif), **an** (+datif), **zu** (+datif)."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["destination", "Wir fahren nach Berlin."],
                        ["moyen", "Wir nehmen den Zug."],
                        ["changement", "Wir steigen in Leipzig um."],
                        ["durée", "Wir brauchen zwei Stunden."],
                    ],
                },
                exemples=[
                    ["Wir fahren nach München.", "Nous allons à Munich.", "nach"],
                    ["Wir nehmen den Bus.", "Nous prenons le bus.", "nehmen"],
                    ["Wir steigen in Leipzig um.", "Nous changeons à Leipzig.", "umsteigen"],
                    ["Der Weg dauert zwei Stunden.", "Le trajet dure deux heures.",
                     "dauern"],
                    ["Wir sind pünktlich.", "Nous sommes à l'heure.", "pünktlich"],
                ],
                erreurs=[
                    ["Wir fahren in Berlin.", "Wir fahren nach Berlin.",
                     "destination : nach + nom de ville."],
                ],
                conseil="nach + ville (pas d'article) ; in + article : in der Stadt.",
            ),
        ],
        vocabulaire=[
            mot("der Weg (die Wege)", "le chemin", "Der Weg ist lang.", "Le chemin est long."),
            mot("die Fahrt (die Fahrten)", "le trajet", "Die Fahrt ist lang.",
                "Le trajet est long."),
            mot("der Reisende (die Reisenden)", "le voyageur", "Die Reisenden sind müde.",
                "Les voyageurs sont fatigués."),
            mot("das Gepäck (sans pluriel)", "les bagages", "Das Gepäck ist schwer.",
                "Les bagages sont lourds."),
            mot("der Koffer (die Koffer)", "la valise", "Der Koffer ist groß.",
                "La valise est grande."),
            mot("die Fahrkarte (die Fahrkarten)", "le ticket", "Die Fahrkarte ist teuer.",
                "Le ticket est cher."),
            mot("der Bahnsteig (die Bahnsteige)", "le quai", "Der Bahnsteig ist lang.",
                "Le quai est long."),
            mot("der Anschluss (die Anschlüsse)", "la correspondance",
                "Der Anschluss ist kurz.", "La correspondance est courte."),
            mot("die Verspätung (die Verspätungen)", "le retard", "Der Zug hat Verspätung.",
                "Le train a du retard."),
            mot("das Abteil (die Abteile)", "le compartiment", "Das Abteil ist voll.",
                "Le compartiment est plein."),
            mot("reisen", "voyager", "Ich reise gern.", "J'aime voyager."),
            mot("packen", "faire les bagages", "Ich packe den Koffer.", "Je fais la valise."),
            mot("vorbereiten", "préparer", "Ich bereite den Trip vor.", "Je prépare le voyage."),
            mot("planen", "planifier", "Wir planen die Fahrt.", "Nous planifions le trajet."),
            mot("ankommen", "arriver", "Wir kommen an.", "Nous arrivons."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Trip planen",
                presentation="Deux amis planifient un voyage.",
                situation="Chez Amina, un samedi.",
                lignes=[
                    ("Jonas", "Ich möchte nach Berlin fahren. Was meinst du?",
                     "Je veux aller à Berlin. Qu'en penses-tu ?"),
                    ("Amina", "Gute Idee. Wir nehmen den Zug.",
                     "Bonne idée. Nous prenons le train."),
                    ("Jonas", "Der Zug, den wir nehmen, fährt um acht Uhr ab.",
                     "Le train que nous prenons part à huit heures."),
                    ("Amina", "Dann steigen wir nicht um?", "Alors nous ne changeons pas ?"),
                    ("Jonas", "Doch, in Leipzig.", "Si, à Leipzig."),
                    ("Amina", "Das ist ein Weg, der sehr lang ist.",
                     "C'est un trajet qui est très long."),
                ],
                explications=[
                    {"expression": "Was meinst du?", "sens": "qu'en penses-tu ?",
                     "note": "meinen."},
                    {"expression": "Das ist ein Weg, der sehr lang ist.",
                     "sens": "c'est un trajet qui est très long",
                     "note": "relative nominatif."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Am Bahnhof",
                presentation="Un voyageur demande un quai.",
                situation="Dans une gare, un vendredi soir.",
                lignes=[
                    ("Reisender", "Entschuldigung, welcher Bahnsteig ist für den Zug nach Hamburg?",
                     "Excusez-moi, quel quai pour le train pour Hambourg ?"),
                    ("Amina", "Der Zug nach Hamburg fährt vom Bahnsteig drei.",
                     "Le train pour Hambourg part du quai trois."),
                    ("Reisender", "Der Zug, den ich nehme, hat Verspätung.",
                     "Le train que je prends a du retard."),
                    ("Amina", "Ja, zehn Minuten.", "Oui, dix minutes."),
                    ("Reisender", "Danke schön.", "Merci beaucoup."),
                    ("Amina", "Gern geschehen.", "Je vous en prie."),
                ],
                explications=[
                    {"expression": "vom Bahnsteig drei", "sens": "du quai trois",
                     "note": "von + dem = vom."},
                    {"expression": "hat Verspätung", "sens": "a du retard",
                     "note": "formule."},
                ],
                prononciation=[
                    {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
        ],
        erreurs=[
            ["Der Ort, der ich besuche, ist schön.",
             "Der Ort, den ich besuche, ist schön.", "accusatif."],
            ["Wir fahren in Berlin.", "Wir fahren nach Berlin.", "destination."],
        ],
        resume=(
            "Relatives : sujet der/die/das ; objet den/die/das. Voyager : "
            "Bahnhof, Haltestelle, Zug, Fahrkarte, Verspätung. Planifier : nach, "
            "umsteigen, dauern."
        ),
        essentiel=[
            "Sujet → der/die/das ; objet → den/die/das.",
            "abfahren / ankommen / umsteigen.",
            "Vocabulaire : Bahnhof, Zug, Gepäck, Koffer, Verspätung.",
            "Destination : nach + ville.",
        ],
        expressions=[
            "Der Zug, den ich nehme, … — Le train que je prends…",
            "Wir fahren nach Berlin. — Nous allons à Berlin.",
            "Der Zug hat Verspätung. — Le train a du retard.",
            "Gern geschehen. — Je vous en prie.",
        ],
    ),
]

EXERCICES = [
    exercice("u11-l01-ex01", "u11", "u11-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Stadt", "la ville"], ["der Ort", "l'endroit"],
                 ["die Gegend", "le quartier"], ["der Platz", "la place"],
                 ["die Straße", "la rue"], ["der Park", "le parc"],
                 ["die Brücke", "le pont"], ["der Fluss", "la rivière"],
                 ["der Bahnhof", "la gare"], ["der Zug", "le train"],
             ], "Vérifiez l'article.")]),
    exercice("u11-l01-ex02", "u11", "u11-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["partir", "abfahren"], ["arriver", "ankommen"],
                 ["changer", "umsteigen"], ["réserver", "buchen"],
                 ["voyager", "reisen"], ["le ticket", "die Fahrkarte"],
                 ["l'arrêt", "die Haltestelle"], ["le quai", "der Bahnsteig"],
                 ["les bagages", "das Gepäck"], ["le retard", "die Verspätung"],
             ], "Pensez à l'article.")]),
    exercice("u11-l01-ex03", "u11", "u11-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist groß. (Stadt)",
                  ["Stadt", "Städte", "Stadts"], 0, "singulier : die."),
              qcm("Der ___ ist schön. (Ort)",
                  ["Ort", "Orte", "Orts"], 0, "singulier : der."),
              qcm("Die ___ ist lang. (Straße)",
                  ["Straße", "Straßen", "Straßes"], 0, "singulier : die."),
              qcm("Der ___ ist pünktlich. (Zug)",
                  ["Zug", "Züge", "Zugs"], 0, "singulier : der."),
              qcm("Das ___ ist schwer. (Gepäck)",
                  ["Gepäck", "Gepäcke", "Gepäcks"], 0, "invariable.")]),
    exercice("u11-l01-ex04", "u11", "u11-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ in Berlin. (wohnen)",
                         ["wohne"], "1re personne."),
              completion("Ich ___ die Stadt ___. (besichtigen)",
                         ["besichtige"], "visiter."),
              completion("Der Zug ___ um acht ___. (abfahren)",
                         ["fährt", "ab"], "séparable."),
              completion("Wir ___ um. (umsteigen)",
                         ["steigen"], "changer.")]),
    exercice("u11-l02-ex01", "u11", "u11-l02", "grammaire",
             "Choisissez le bon pronom relatif.",
             [qcm("Der Mann, ___ in Berlin wohnt, ist mein Freund. (der)",
                  ["der", "den", "dem"], 0, "nominatif : der."),
              qcm("Die Frau, ___ ich suche, arbeitet hier. (die)",
                  ["die", "der", "den"], 0, "féminin : die."),
              qcm("Das Haus, ___ wir kaufen, ist alt. (das)",
                  ["das", "den", "der"], 0, "neutre : das."),
              qcm("Der Mann, ___ ich kenne, wohnt hier. (den)",
                  ["den", "der", "dem"], 0, "accusatif : den."),
              qcm("Die Leute, ___ ich treffe, sind nett. (die)",
                  ["die", "der", "den"], 0, "pluriel : die.")]),
    exercice("u11-l02-ex02", "u11", "u11-l02", "completion",
             "Complétez avec le pronom relatif.",
             [completion("Der Mann, ___ ich kenne, wohnt hier. (den)",
                         ["den"], "accusatif."),
              completion("Die Frau, ___ arbeitet, ist nett. (die)",
                         ["die"], "nominatif."),
              completion("Das Haus, ___ alt ist, ist hier. (das)",
                         ["das"], "neutre."),
              completion("Der Ort, ___ schön ist, ist da. (der)",
                         ["der"], "nominatif.")]),
    exercice("u11-l02-ex03", "u11", "u11-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("der / Mann / der / in / Berlin / wohnt / ist / mein / Freund",
                    ["Der Mann, der in Berlin wohnt, ist mein Freund."], "relative."),
              ordre("die / Frau / die / ich / suche / arbeitet / hier",
                    ["Die Frau, die ich suche, arbeitet hier."], "relative."),
              ordre("das / Haus / das / wir / kaufen / ist / alt",
                    ["Das Haus, das wir kaufen, ist alt."], "relative."),
              ordre("wir / nehmen / den / Zug",
                    ["Wir nehmen den Zug."], "transport.")]),
    exercice("u11-l02-ex04", "u11", "u11-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Das ist der Mann, der in Berlin wohnt.",
                         ["C'est l'homme qui habite à Berlin."], "relative."),
              traduction("Der Zug, den ich nehme, ist pünktlich.",
                         ["Le train que je prends est ponctuel."], "relative."),
              traduction("Wir fahren nach München.",
                         ["Nous allons à Munich."], "destination.")]),
    exercice("u11-l02-ex05", "u11", "u11-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("C'est l'homme que je connais.",
                         ["Das ist der Mann, den ich kenne.",
                          "Das ist der Mann, den ich kenne"], "accusatif."),
              traduction("La ville où j'habite est belle.",
                         ["Die Stadt, in der ich wohne, ist schön.",
                          "Die Stadt, in der ich wohne, ist schön"], "relative."),
              traduction("Le train part à huit heures.",
                         ["Der Zug fährt um acht Uhr ab.",
                          "Der Zug fährt um acht Uhr ab."], "abfahren.")]),
    exercice("u11-l02-ex06", "u11", "u11-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Berlin ist eine Stadt, die sehr schön ist. Es gibt einen Fluss, der durch die Stadt fließt. » — Que fait la rivière ?",
                  ["Elle traverse la ville", "Elle est calme", "Elle est petite"], 0,
                  "fließt durch."),
              qcm("Comment est la ville ?",
                  ["Très belle", "Petite", "Bruyante"], 0, "sehr schön."),
              qcm("« eine Stadt, die sehr schön ist » — le pronom est :",
                  ["die (nominatif)", "der (accusatif)", "den"], 0, "die.")]),
    exercice("u11-l02-ex07", "u11", "u11-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Der Zug fährt um acht Uhr ab. »",
                     ["Der Zug fährt um acht Uhr ab."],
                     "départ."),
              dictee("Écoute : « Wir fahren nach Berlin. »",
                     ["Wir fahren nach Berlin.", "Wir fahren nach Berlin"],
                     "destination."),
              dictee("Écoute : « Der Mann, den ich kenne, wohnt hier. »",
                     ["Der Mann, den ich kenne, wohnt hier.",
                      "Der Mann, den ich kenne, wohnt hier"], "relative.")]),
    exercice("u11-l03-ex01", "u11", "u11-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist die Stadt, in der du wohnst? (Wie)",
                         ["Wie"], "question."),
              completion("Es ist eine Stadt, ___ sehr schön ist. (die)",
                         ["die"], "relative."),
              completion("Der Zug, ___ wir nehmen, ist pünktlich. (den)",
                         ["den"], "accusatif."),
              completion("Wir fahren ___ München. (nach)",
                         ["nach"], "destination.")]),
    exercice("u11-l03-ex02", "u11", "u11-l03", "expression-ecrite",
             "Décrivez votre ville avec deux relatives.",
             [production("Décrivez votre ville : un lieu, une rue, un parc.",
                         "Die Stadt, in der ich wohne, ist … . Der Park, der … , ist … .",
                         ["die stadt", "der park", "der"],
                         "Utilisez der/die/das.",
                         "Relisez.")]),
    exercice("u11-l03-ex03", "u11", "u11-l03", "expression-orale",
             "Préparez une présentation orale sur un voyage.",
             [production("Racontez un voyage : destination, moyen, durée.",
                         "Wir fahren nach … . Wir nehmen … . Der Zug, den wir nehmen, … .",
                         ["wir fahren nach", "wir nehmen"],
                         "Utilisez des relatives.",
                         "Parlez lentement.")]),
    exercice("u11-l03-ex04", "u11", "u11-l03", "mise-en-situation",
             "Mise en situation : demandez votre chemin.",
             [production("Demandez votre chemin à un inconnu et remerciez.",
                         "Entschuldigung, ich suche … . Gehen Sie geradeaus? Danke schön!",
                         ["entschuldigung", "ich suche", "danke schön"],
                         "Utilisez l'impératif formel.",
                         "Jouez la scène.")]),
    exercice("u11-l03-ex05", "u11", "u11-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 11.",
             [qcm("Choisissez la phrase correcte.",
                  ["Der Mann, den ich kenne, wohnt hier.",
                   "Der Mann, der ich kenne, wohnt hier.",
                   "Der Mann, dem ich kenne, wohnt hier."], 0, "accusatif."),
              qcm("« Die Frau, ___ arbeitet, ist nett. »",
                  ["die", "der", "den"], 0, "nominatif."),
              completion("Der Zug, ___ wir nehmen, ist pünktlich. (den)",
                         ["den"], "accusatif."),
              traduction("Nous allons à Berlin.",
                         ["Wir fahren nach Berlin.", "Wir fahren nach Berlin"],
                         "destination."),
              qcm("« der » dans « der Mann, der wohnt » est :",
                  ["nominatif sujet", "accusatif objet", "datif"], 0, "sujet.")]),
]

MODULE = [module(
    cle=CLE, numero=11, genre="unite",
    titre_de="Von Ort zu Ort", titre_fr="De lieu en lieu",
    resume_fr=(
        "Comprendre un itinéraire, demander son chemin, réserver une chambre "
        "et relier des informations. Grammaire : Relativsätze im Nominativ und "
        "Akkusativ."
    ),
    objectifs=[
        "Comprendre un itinéraire et demander son chemin.",
        "Comprendre les informations de transport.",
        "Réserver une chambre et rédiger un message de réservation.",
        "Relier des informations avec der/die/das.",
    ],
    grammaire=("Relativsätze im Nominativ und Akkusativ"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="11",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 11 — Von Ort zu Ort",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Der Zug fährt um acht Uhr ab. »",
                    ["Der Zug fährt um acht Uhr ab."],
                    "départ."),
             dictee("Écoute : « Wir fahren nach Berlin. »",
                    ["Wir fahren nach Berlin.", "Wir fahren nach Berlin"],
                    "destination."),
             qcm("Écoute : que signifie « der Mann, den ich kenne » ?",
                 ["l'homme que je connais", "l'homme qui me connaît",
                  "l'homme dont je connais"], 0, "accusatif."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Berlin ist eine Stadt, die sehr schön ist. » — Quel est le pronom relatif ?",
                 ["die", "der", "den"], 0, "die."),
             qcm("Que signifie « Wir fahren nach München » ?",
                 ["Nous allons à Munich", "Nous venons de Munich",
                  "Nous habitons Munich"], 0, "nach."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Décrivez votre ville avec deux relatives.",
                       "Die Stadt, in der ich wohne, ist … . Der Park, der … , ist … .",
                       ["die stadt", "der park", "der"],
                       "Utilisez der/die/das.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Racontez un voyage.",
                       "Wir fahren nach … . Wir nehmen … . Der Zug, den wir nehmen, … .",
                       ["wir fahren nach", "wir nehmen"],
                       "Utilisez des relatives.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
