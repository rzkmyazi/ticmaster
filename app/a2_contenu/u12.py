# -*- coding: utf-8 -*-
"""Unité 12 — TREFFPUNKTE (Lieux de rencontre).

Thème du manuel : les lieux de rencontre et la vie sociale.
Objectifs : parler de ses relations · décrire un lieu de rencontre · inviter
quelqu'un · organiser une rencontre · accepter ou refuser · parler de ses
loisirs · rédiger une invitation · décrire des personnes.

Grammaire du sommaire : Relativsätze mit Präpositionen · Relativsätze im
Dativ.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u12"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Relativsätze mit Präpositionen",
        titre_fr="Les relatives avec préposition",
        objectifs=[
            "Employer les relatives avec préposition.",
            "Décrire des lieux de rencontre.",
            "Parler de ses relations.",
        ],
        intro=(
            "Quand la relative contient une préposition, le pronom relatif est "
            "précédé de la préposition : **der Mann, **mit dem** ich arbeite** "
            "(l'homme avec qui je travaille). La préposition décide du cas : "
            "**mit** → datif, **für** → accusatif."
        ),
        grammaire=[
            grammaire(
                titre="1. La relative avec préposition",
                texte=(
                    "La construction : **nom + préposition + pronom relatif**. "
                    "La préposition impose le cas : **mit** + datif → **mit "
                    "dem**, **für** + accusatif → **für den**, **über** + "
                    "accusatif → **über die**, **an** + datif → **an der**.\n\n"
                    "**Das ist der Freund, mit dem ich wohne.** (C'est l'ami avec "
                    "qui j'habite)."
                ),
                tableau={
                    "entetes": ["Préposition", "Cas", "Relatif", "Exemple"],
                    "lignes": [
                        ["mit", "datif", "dem", "der Freund, mit dem ich wohne"],
                        ["für", "accusatif", "den", "die Frau, für die ich arbeite"],
                        ["über", "accusatif", "die", "das Buch, über das ich lese"],
                        ["an", "datif", "der", "die Stadt, an der ich bin"],
                        ["zu", "datif", "der", "der Laden, zu dem ich gehe"],
                    ],
                },
                exemples=[
                    ["Das ist der Freund, mit dem ich wohne.",
                     "C'est l'ami avec qui j'habite.", "mit + datif"],
                    ["Das ist die Frau, für die ich arbeite.",
                     "C'est la femme pour qui je travaille.", "für + acc."],
                    ["Das ist das Buch, über das ich lese.",
                     "C'est le livre dont je lis.", "über + acc."],
                    ["Das ist die Stadt, in der ich wohne.",
                     "C'est la ville où j'habite.", "in + datif"],
                    ["Das ist der Laden, zu dem ich gehe.",
                     "C'est le magasin où je vais.", "zu + datif"],
                ],
                erreurs=[
                    ["der Freund, mit den ich wohne",
                     "der Freund, mit dem ich wohne.", "datif : dem."],
                    ["die Frau, für dem ich arbeite",
                     "die Frau, für die ich arbeite.", "für + acc. : die."],
                ],
                comparaison=(
                    "En français, on dit « avec qui ». L'allemand répète la "
                    "préposition et accorde le pronom au cas."
                ),
                conseil="Préposition + pronom au cas exigé par la préposition.",
            ),
            grammaire(
                titre="2. Décrire des lieux de rencontre",
                texte=(
                    "Lieux : **das Café**, **das Restaurant**, **die Kneipe**, "
                    "**der Park**, **der Platz**, **das Zentrum**, **die "
                    "Bibliothek**, **das Schwimmbad**, **der Bahnhof**. Verbes : "
                    "**sich treffen** (se retrouver), **sich verabreden** (se "
                    "donner rendez-vous), **einladen** (inviter)."
                ),
                tableau={
                    "entetes": ["Lieu", "Allemand"],
                    "lignes": [
                        ["café", "das Café"],
                        ["restaurant", "das Restaurant"],
                        ["parc", "der Park"],
                        ["place", "der Platz"],
                        ["centre", "das Zentrum"],
                        ["bibliothèque", "die Bibliothek"],
                    ],
                },
                exemples=[
                    ["Wir treffen uns im Café.", "On se retrouve au café.", "sich treffen"],
                    ["Ich verabrede mich mit Freunden.",
                     "Je donne rendez-vous à des amis.", "sich verabreden"],
                    ["Wir sitzen im Park.", "Nous sommes assis au parc.", "Parc"],
                    ["Das Zentrum ist schön.", "Le centre est beau.", "Zentrum"],
                    ["Ich gehe in die Bibliothek.", "Je vais à la bibliothèque.",
                     "Bibliothek"],
                ],
                erreurs=[
                    ["Ich verabrede mich mit Freunden.", "Ich verabrede mich mit Freunden.",
                     "correct."],
                ],
                conseil="sich treffen / sich verabreden : les deux verbes de la rencontre.",
            ),
        ],
        vocabulaire=[
            mot("das Café (die Cafés)", "le café", "Das Café ist klein.",
                "Le café est petit."),
            mot("das Restaurant (die Restaurants)", "le restaurant",
                "Das Restaurant ist offen.", "Le restaurant est ouvert."),
            mot("die Kneipe (die Kneipen)", "le bar", "Die Kneipe ist laut.",
                "Le bar est bruyant."),
            mot("der Park (die Parks)", "le parc", "Der Park ist grün.",
                "Le parc est vert."),
            mot("der Platz (die Plätze)", "la place", "Der Platz ist groß.",
                "La place est grande."),
            mot("das Zentrum (die Zentren)", "le centre", "Das Zentrum ist schön.",
                "Le centre est beau."),
            mot("die Bibliothek (die Bibliotheken)", "la bibliothèque",
                "Die Bibliothek ist groß.", "La bibliothèque est grande."),
            mot("das Schwimmbad (die Schwimmbäder)", "la piscine",
                "Das Schwimmbad ist warm.", "La piscine est chaude."),
            mot("der Bahnhof (die Bahnhöfe)", "la gare", "Der Bahnhof ist groß.",
                "La gare est grande."),
            mot("die Begegnung (die Begegnungen)", "la rencontre",
                "Die Begegnung ist schön.", "La rencontre est belle."),
            mot("sich treffen", "se retrouver", "Wir treffen uns.", "On se retrouve."),
            mot("sich verabreden", "se donner rendez-vous", "Ich verabrede mich.",
                "Je donne rendez-vous."),
            mot("einladen", "inviter", "Ich lade dich ein.", "Je t'invite."),
            mot("besuchen", "rendre visite à", "Ich besuche Freunde.",
                "Je rends visite à des amis."),
            mot("spazieren", "se promener", "Wir spazieren.", "Nous nous promenons."),
        ],
        dialogues=[
            dialogue(
                titre="Sich verabreden",
                presentation="Deux amis organisent une rencontre.",
                situation="Par message, un mercredi.",
                lignes=[
                    ("Amina", "Hallo Leila, hast du am Samstag Zeit?",
                     "Salut Leila, as-tu le temps samedi ?"),
                    ("Leila", "Ja, warum?", "Oui, pourquoi ?"),
                    ("Amina", "Ich möchte mich mit dir im Café treffen.",
                     "Je voudrais te retrouver au café."),
                    ("Leila", "Gute Idee. Um wie viel Uhr?", "Bonne idée. À quelle heure ?"),
                    ("Amina", "Um 15 Uhr, im Café in der Hauptstraße.",
                     "À 15 heures, au café de la rue principale."),
                    ("Leila", "Super. Bis dann!", "Super. À alors !"),
                ],
                explications=[
                    {"expression": "hast du Zeit?", "sens": "as-tu le temps ?",
                     "note": "question."},
                    {"expression": "Bis dann!", "sens": "à alors !",
                     "note": "salutation."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mein"]},
                ],
            ),
            dialogue(
                titre="Über Freunde sprechen",
                presentation="Jonas parle de ses amis à Amina.",
                situation="Dans un parc, un dimanche.",
                lignes=[
                    ("Amina", "Wer ist der Mann, mit dem du da gesprochen hast?",
                     "Qui est l'homme avec qui tu parlais ?"),
                    ("Jonas", "Das ist ein Freund, den ich seit der Schule kenne.",
                     "C'est un ami que je connais depuis l'école."),
                    ("Amina", "Und die Frau, für die er arbeitet?",
                     "Et la femme pour qui il travaille ?"),
                    ("Jonas", "Sie hat ein Café, in dem wir oft sitzen.",
                     "Elle a un café où nous sommes souvent assis."),
                    ("Amina", "Das ist schön. Ich kenne sie nicht.",
                     "C'est bien. Je ne la connais pas."),
                    ("Jonas", "Dann lade ich dich ein, sie kennenzulernen.",
                     "Alors je t'invite à la connaître."),
                ],
                explications=[
                    {"expression": "mit dem du gesprochen hast",
                     "sens": "avec qui tu as parlé",
                     "note": "relative avec préposition."},
                    {"expression": "sie kennenzulernen",
                     "sens": "la connaître", "note": "zu + infinitif."},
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
            ["der Freund, mit den ich wohne",
             "der Freund, mit dem ich wohne.", "datif."],
            ["die Frau, für dem ich arbeite",
             "die Frau, für die ich arbeite.", "accusatif."],
        ],
        resume=(
            "Relative avec préposition : mit dem, für die, über die, in der. "
            "Lieux : Café, Restaurant, Park, Platz, Zentrum, Bibliothek. "
            "Rencontrer : sich treffen, sich verabreden."
        ),
        essentiel=[
            "Préposition + pronom relatif au cas.",
            "mit + datif ; für/über + accusatif.",
            "Vocabulaire : Café, Restaurant, Park, Bibliothek.",
            "sich treffen / sich verabreden.",
        ],
        expressions=[
            "der Freund, mit dem ich wohne — l'ami avec qui j'habite",
            "die Frau, für die ich arbeite — la femme pour qui je travaille",
            "Wir treffen uns im Café. — On se retrouve au café.",
            "Ich verabrede mich mit dir. — Je te donne rendez-vous.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Relativsätze im Dativ",
        titre_fr="Les relatives au datif",
        objectifs=[
            "Reconnaître la relative au datif.",
            "Parler de ses relations.",
            "Employer les pronoms relatifs au datif.",
        ],
        intro=(
            "Quand le relatif est complément d'un verbe qui exige le datif "
            "(helfen, danken, folgen, antworten), il prend le datif : **dem** "
            "(masc./neutre), **der** (féminin), **denen** (pluriel)."
        ),
        grammaire=[
            grammaire(
                titre="1. La relative au datif",
                texte=(
                    "Le datif dépend du verbe de la relative : **helfen** + "
                    "datif → **der Mann, **dem** ich helfe** ; **danken** + "
                    "datif → **die Frau, **der** ich danke** ; **folgen** + "
                    "datif → **denen** (pluriel).\n\n"
                    "**Das ist der Mann, dem ich helfe.** (C'est l'homme que "
                    "j'aide). **Das sind die Freunde, denen ich danke.**"
                ),
                tableau={
                    "entetes": ["Genre", "Datif", "Exemple"],
                    "lignes": [
                        ["masculin", "dem", "der Mann, dem ich helfe"],
                        ["neutre", "dem", "das Kind, dem ich helfe"],
                        ["féminin", "der", "die Frau, der ich danke"],
                        ["pluriel", "denen", "die Freunde, denen ich danke"],
                    ],
                },
                exemples=[
                    ["Das ist der Mann, dem ich helfe.",
                     "C'est l'homme que j'aide.", "masc. datif : dem"],
                    ["Das ist die Frau, der ich danke.",
                     "C'est la femme que je remercie.", "fém. datif : der"],
                    ["Das sind die Freunde, denen ich danke.",
                     "Ce sont les amis que je remercie.", "pluriel : denen"],
                    ["Das ist das Kind, dem ich helfe.",
                     "C'est l'enfant que j'aide.", "neutre : dem"],
                    ["Ich kenne den Mann, mit dem sie spricht.",
                     "Je connais l'homme avec qui elle parle.", "mit + datif"],
                ],
                erreurs=[
                    ["der Mann, der ich helfe", "der Mann, dem ich helfe",
                     "helfen + datif : dem."],
                    ["die Frau, die ich danke", "die Frau, der ich danke",
                     "danken + datif : der."],
                ],
                comparaison=(
                    "En français, « que » ne change pas. L'allemand marque le "
                    "datif : dem/der/denen."
                ),
                conseil="Regardez le verbe de la relative : hilft/dankt → datif.",
            ),
            grammaire(
                titre="2. Parler de ses relations",
                texte=(
                    "Relations : **der Freund** (ami), **die Freundin** (amie), "
                    "**der Bekannte** (connaissance), **die Bekannte**, **der "
                    "Nachbar** (voisin), **die Kollegin** (collègue), **der "
                    "Partner** (partenaire). Verbes : **kennen** (connaître), "
                    "**sich kennenlernen** (faire connaissance), **vertrauen** "
                    "(faire confiance), **helfen** (aider)."
                ),
                tableau={
                    "entetes": ["Relation", "Allemand"],
                    "lignes": [
                        ["ami", "der Freund"],
                        ["amie", "die Freundin"],
                        ["connaissance", "der/die Bekannte"],
                        ["voisin", "der Nachbar"],
                        ["collègue", "der Kollege / die Kollegin"],
                    ],
                },
                exemples=[
                    ["Das ist mein bester Freund.", "C'est mon meilleur ami.", "Freund"],
                    ["Ich kenne die Frau seit langem.", "Je connais la femme depuis longtemps.",
                     "kennen"],
                    ["Wir haben uns gestern kennengelernt.",
                     "Nous avons fait connaissance hier.", "kennenlernen"],
                    ["Er hilft seinem Nachbarn.", "Il aide son voisin.", "helfen + datif"],
                    ["Sie vertraut ihrer Freundin.", "Elle fait confiance à son amie.",
                     "vertrauen + datif"],
                ],
                erreurs=[
                    ["Er hilft sein Nachbar.", "Er hilft seinem Nachbarn.",
                     "helfen + datif."],
                ],
                conseil="helfen/danken/vertrauen + datif → relatif dem/der/denen.",
            ),
        ],
        vocabulaire=[
            mot("der Freund (die Freunde)", "l'ami", "Mein Freund ist nett.",
                "Mon ami est gentil."),
            mot("die Freundin (die Freundinnen)", "l'amie", "Meine Freundin ist da.",
                "Mon amie est là."),
            mot("der Bekannte (die Bekannten)", "la connaissance",
                "Er ist ein Bekannter.", "C'est une connaissance."),
            mot("die Bekannte (die Bekannten)", "la connaissance",
                "Sie ist eine Bekannte.", "C'est une connaissance."),
            mot("der Nachbar (die Nachbarn)", "le voisin", "Mein Nachbar hilft.",
                "Mon voisin aide."),
            mot("die Kollegin (die Kolleginnen)", "la collègue",
                "Meine Kollegin ist neu.", "Ma collègue est nouvelle."),
            mot("der Partner (die Partner)", "le partenaire", "Mein Partner ist da.",
                "Mon partenaire est là."),
            mot("die Beziehung (die Beziehungen)", "la relation",
                "Die Beziehung ist gut.", "La relation est bonne."),
            mot("das Vertrauen (sans pluriel)", "la confiance", "Das Vertrauen ist da.",
                "La confiance est là."),
            mot("die Zusammenkunft (die Zusammenkünfte)", "la réunion",
                "Die Zusammenkunft ist um zehn.", "La réunion est à dix heures."),
            mot("kennen", "connaître", "Ich kenne ihn.", "Je le connais."),
            mot("sich kennenlernen", "faire connaissance", "Wir lernen uns kennen.",
                "Nous faisons connaissance."),
            mot("helfen", "aider", "Ich helfe dir.", "Je t'aide."),
            mot("danken", "remercier", "Ich danke dir.", "Je te remercie."),
            mot("vertrauen", "faire confiance", "Ich vertraue dir.", "Je te fais confiance."),
        ],
        dialogues=[
            dialogue(
                titre="Sich kennenlernen",
                presentation="Amina fait la connaissance d'une nouvelle collègue.",
                situation="Au travail, un lundi.",
                lignes=[
                    ("Amina", "Hallo, ich bin Amina. Und Sie?", "Salut, je suis Amina. Et vous ?"),
                    ("Neue Kollegin", "Ich bin Leila. Freut mich!",
                     "Je suis Leila. Ravi de faire connaissance !"),
                    ("Amina", "Freut mich auch. Woher kommen Sie?",
                     "Ravi aussi. D'où venez-vous ?"),
                    ("Neue Kollegin", "Ich komme aus Antananarivo.",
                     "Je viens d'Antananarivo."),
                    ("Amina", "Willkommen! Wenn Sie Hilfe brauchen, helfe ich gern.",
                     "Bienvenue ! Si vous avez besoin d'aide, j'aide volontiers."),
                    ("Neue Kollegin", "Danke! Das ist nett.", "Merci ! C'est gentil."),
                ],
                explications=[
                    {"expression": "Freut mich!", "sens": "ravi !",
                     "note": "formule de rencontre."},
                    {"expression": "Woher kommen Sie?", "sens": "d'où venez-vous ?",
                     "note": "origine."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
            dialogue(
                titre="Freunde vorstellen",
                presentation="Jonas présente sa copine à Amina.",
                situation="Dans un café, un vendredi soir.",
                lignes=[
                    ("Jonas", "Amina, das ist Sara, die du noch nicht kennst.",
                     "Amina, voici Sara, que tu ne connais pas encore."),
                    ("Amina", "Hallo Sara, freut mich!", "Salut Sara, ravi !"),
                    ("Sara", "Freut mich. Jonas hat oft von dir gesprochen.",
                     "Ravi. Jonas a souvent parlé de toi."),
                    ("Amina", "Das ist schön. Und woher kommt ihr zusammen?",
                     "C'est bien. Et comment vous vous êtes rencontrés ?"),
                    ("Sara", "Wir arbeiten zusammen. Jonas ist der Kollege, mit dem ich arbeite.",
                     "Nous travaillons ensemble. Jonas est le collègue avec qui je travaille."),
                    ("Jonas", "Und Sara ist die Freundin, der ich vertraue.",
                     "Et Sara est l'amie à qui je fais confiance."),
                ],
                explications=[
                    {"expression": "oft von dir gesprochen",
                     "sens": "souvent parlé de toi",
                     "note": "sprechen von + datif."},
                    {"expression": "der ich vertraue",
                     "sens": "à qui je fais confiance",
                     "note": "vertrauen + datif : der."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["der Mann, der ich helfe", "der Mann, dem ich helfe", "datif."],
            ["die Frau, die ich danke", "die Frau, der ich danke", "datif."],
        ],
        resume=(
            "Relative au datif : dem (masc./neutre), der (fém.), denen (pluriel). "
            "Verbes + datif : helfen, danken, vertrauen. Relations : Freund, "
            "Freundin, Bekannte, Nachbar, Kollege."
        ),
        essentiel=[
            "dem/der/denen selon le verbe de la relative.",
            "helfen, danken, vertrauen + datif.",
            "Vocabulaire : Freund, Freundin, Bekannte, Nachbar.",
            "sich kennenlernen.",
        ],
        expressions=[
            "der Mann, dem ich helfe — l'homme que j'aide",
            "die Frau, der ich danke — la femme que je remercie",
            "Freut mich! — Ravi !",
            "Ich vertraue dir. — Je te fais confiance.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Treffpunkte — Läden und Stadtteile",
        titre_fr="Lieux de rencontre — commerces et quartiers",
        objectifs=[
            "Décrire un quartier et ses commerces.",
            "Inviter et organiser une sortie.",
            "Employer les relatives avec préposition.",
        ],
        intro=(
            "Un quartier vit grâce à ses commerces et ses lieux de rencontre : "
            "**der Laden, in dem ich einkaufen gehe**, **das Café, mit dem ich "
            "treffe**. Cette leçon décrit le quartier et ses habitudes."
        ),
        grammaire=[
            grammaire(
                titre="1. Relatives avec préposition : récapitulatif",
                texte=(
                    "Récapitulatif : la préposition décide du cas du pronom. "
                    "**in** + datif → **in dem / in der**, **mit** + datif → "
                    "**mit dem / mit der**, **für** + accusatif → **für den / "
                    "für die**, **über** + accusatif → **über das / über die**, "
                    "**zu** + datif → **zu dem / zu der**."
                ),
                tableau={
                    "entetes": ["Préposition", "masc.", "fém.", "neutre"],
                    "lignes": [
                        ["in + datif", "in dem", "in der", "in dem"],
                        ["mit + datif", "mit dem", "mit der", "mit dem"],
                        ["für + acc.", "für den", "für die", "für das"],
                        ["über + acc.", "über den", "über die", "über das"],
                    ],
                },
                exemples=[
                    ["der Laden, in dem ich einkaufe", "le magasin où j'achète",
                     "in + datif"],
                    ["das Café, mit dem ich treffe", "le café où je retrouve",
                     "mit + datif"],
                    ["die Straße, für die ich gehe", "la rue pour laquelle je vais",
                     "für + acc."],
                    ["das Buch, über das ich lese", "le livre dont je lis",
                     "über + acc."],
                    ["der Platz, auf den ich warte", "la place où j'attends",
                     "auf + acc."],
                ],
                erreurs=[
                    ["der Laden, in den ich einkaufe",
                     "der Laden, in dem ich einkaufe.", "in + datif : dem."],
                ],
                conseil="La préposition commande le cas : in/mit/zu + datif ; für/über/auf + accusatif.",
            ),
            grammaire(
                titre="2. Décrire un quartier et ses commerces",
                texte=(
                    "Commerces : **der Laden** (magasin), **die Bäckerei** "
                    "(boulangerie), **die Metzgerei** (boucherie), **das "
                    "Geschäft** (commerce), **die Apotheke**, **die Post**, "
                    "**der Markt**. Quartier : **der Stadtteil** (quartier), "
                    "**die Ecke** (coin), **die Kreuzung** (carrefour)."
                ),
                tableau={
                    "entetes": ["Élément", "Allemand"],
                    "lignes": [
                        ["magasin", "der Laden"],
                        ["boulangerie", "die Bäckerei"],
                        ["boucherie", "die Metzgerei"],
                        ["commerce", "das Geschäft"],
                        ["quartier", "der Stadtteil"],
                    ],
                },
                exemples=[
                    ["Ich gehe in der Bäckerei ein.", "Je fais un achat à la boulangerie.",
                     "Bäckerei"],
                    ["Der Laden, in dem ich einkaufe, ist klein.",
                     "Le magasin où j'achète est petit.", "Laden"],
                    ["Die Metzgerei ist um die Ecke.", "La boucherie est au coin.",
                     "Ecke"],
                    ["Am Markt gibt es Obst.", "Au marché, il y a des fruits.", "Markt"],
                    ["Der Stadtteil ist alt und schön.", "Le quartier est vieux et beau.",
                     "Stadtteil"],
                ],
                erreurs=[
                    ["Ich gehe in der Bäckerei ein.", "Ich gehe in der Bäckerei ein.",
                     "correct : einkaufen, séparable."],
                ],
                conseil="einkaufen gehe … ein : séparable, dans + datif pour un lieu.",
            ),
        ],
        vocabulaire=[
            mot("der Laden (die Läden)", "le magasin", "Der Laden ist klein.",
                "Le magasin est petit."),
            mot("die Bäckerei (die Bäckereien)", "la boulangerie",
                "Die Bäckerei ist offen.", "La boulangerie est ouverte."),
            mot("die Metzgerei (die Metzgereien)", "la boucherie",
                "Die Metzgerei ist neu.", "La boucherie est nouvelle."),
            mot("das Geschäft (die Geschäfte)", "le commerce", "Das Geschäft ist groß.",
                "Le commerce est grand."),
            mot("der Markt (die Märkte)", "le marché", "Der Markt ist da.",
                "Le marché est là."),
            mot("der Stadtteil (die Stadtteile)", "le quartier",
                "Der Stadtteil ist alt.", "Le quartier est vieux."),
            mot("die Ecke (die Ecken)", "le coin", "Die Bäckerei ist um die Ecke.",
                "La boulangerie est au coin."),
            mot("die Kreuzung (die Kreuzungen)", "le carrefour",
                "Die Kreuzung ist groß.", "Le carrefour est grand."),
            mot("die Post (die Posten)", "la poste", "Die Post ist da.",
                "La poste est là."),
            mot("das Obst (sans pluriel)", "les fruits", "Das Obst ist frisch.",
                "Les fruits sont frais."),
            mot("einkaufen", "faire des achats", "Ich kaufe ein.", "Je fais des achats."),
            mot("wohnen", "habiter", "Ich wohne hier.", "J'habite ici."),
            mot("treffen", "rencontrer", "Ich treffe Freunde.", "Je rencontre des amis."),
            mot("warten auf + Akkusatif", "attendre", "Ich warte auf den Bus.",
                "J'attends le bus."),
            mot("spazieren", "se promener", "Wir spazieren.", "Nous nous promenons."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Stadtteil beschreiben",
                presentation="Leila décrit son quartier à Amina.",
                situation="En marchant, un samedi.",
                lignes=[
                    ("Leila", "Ich wohne in einem Stadtteil, der sehr lebhaft ist.",
                     "J'habite dans un quartier qui est très animé."),
                    ("Amina", "Was gibt es dort?", "Qu'y a-t-il là-bas ?"),
                    ("Leila", "Es gibt einen Markt, auf den ich jeden Samstag gehe.",
                     "Il y a un marché où je vais chaque samedi."),
                    ("Amina", "Und die Bäckerei, in der du einkaufst?",
                     "Et la boulangerie où tu fais tes achats ?"),
                    ("Leila", "Die ist um die Ecke. Der Laden, in dem ich einkaufe, ist klein.",
                     "Elle est au coin. Le magasin où j'achète est petit."),
                    ("Amina", "Das klingt schön.", "Ça a l'air beau."),
                ],
                explications=[
                    {"expression": "auf den ich gehe",
                     "sens": "où je vais",
                     "note": "auf + accusatif : den."},
                    {"expression": "in der du einkaufst",
                     "sens": "où tu fais tes achats",
                     "note": "in + datif : der."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Eine Ausgehverabredung",
                presentation="Deux amis organisent une sortie au centre.",
                situation="Par téléphone, un jeudi.",
                lignes=[
                    ("Jonas", "Hast du Lust, mitzukommen?",
                     "As-tu envie de venir avec moi ?"),
                    ("Amina", "Ja, gern. Wohin gehst du?",
                     "Oui, volontiers. Où vas-tu ?"),
                    ("Jonas", "In das Café, in dem wir letzte Woche waren.",
                     "Au café où nous étions la semaine dernière."),
                    ("Amina", "Ach, das Café, das am Platz ist?", "Ah, ce café qui est sur la place ?"),
                    ("Jonas", "Ja, genau. Um 18 Uhr?", "Oui, exactement. À 18 heures ?"),
                    ("Amina", "Super. Bis dann!", "Super. À alors !"),
                ],
                explications=[
                    {"expression": "Hast du Lust, mitzukommen?",
                     "sens": "as-tu envie de venir ?",
                     "note": "Lust haben + zu."},
                    {"expression": "am Platz", "sens": "sur la place",
                     "note": "an + dem = am."},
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
            ["der Laden, in den ich einkaufe", "der Laden, in dem ich einkaufe",
             "in + datif."],
            ["die Bäckerei, in dem ich einkaufe", "die Bäckerei, in der ich einkaufe",
             "féminin : der."],
        ],
        resume=(
            "Relatives avec préposition : in/mit/zu + datif, für/über/auf + "
            "accusatif. Quartier : Laden, Bäckerei, Metzgerei, Markt, Stadtteil. "
            "Rencontrer : sich treffen, warten auf."
        ),
        essentiel=[
            "La préposition commande le cas.",
            "in + datif ; für/über + accusatif.",
            "Vocabulaire : Laden, Bäckerei, Markt, Stadtteil.",
            "sich treffen / warten auf.",
        ],
        expressions=[
            "der Laden, in dem ich einkaufe — le magasin où j'achète",
            "die Bäckerei, in der ich einkaufe — la boulangerie où j'achète",
            "Ich warte auf den Bus. — J'attends le bus.",
            "Hast du Lust, mitzukommen? — As-tu envie de venir ?",
        ],
    ),
]

EXERCICES = [
    exercice("u12-l01-ex01", "u12", "u12-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["das Café", "le café"], ["das Restaurant", "le restaurant"],
                 ["der Park", "le parc"], ["der Platz", "la place"],
                 ["das Zentrum", "le centre"], ["die Bibliothek", "la bibliothèque"],
                 ["der Bahnhof", "la gare"], ["der Freund", "l'ami"],
                 ["die Freundin", "l'amie"], ["der Nachbar", "le voisin"],
             ], "Vérifiez l'article.")]),
    exercice("u12-l01-ex02", "u12", "u12-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["se retrouver", "sich treffen"], ["se donner rendez-vous", "sich verabreden"],
                 ["inviter", "einladen"], ["connaître", "kennen"],
                 ["faire connaissance", "sich kennenlernen"], ["aider", "helfen"],
                 ["remercier", "danken"], ["faire confiance", "vertrauen"],
                 ["la boulangerie", "die Bäckerei"], ["le quartier", "der Stadtteil"],
             ], "Pensez à l'article.")]),
    exercice("u12-l01-ex03", "u12", "u12-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Das ___ ist klein. (Café)",
                  ["Café", "Cafés", "Cafés"], 0, "singulier : das."),
              qcm("Der ___ ist grün. (Park)",
                  ["Park", "Parks", "Parkes"], 0, "singulier : der."),
              qcm("Die ___ ist groß. (Bibliothek)",
                  ["Bibliothek", "Bibliotheken", "Bibliotheks"], 0, "singulier."),
              qcm("Der ___ ist nett. (Freund)",
                  ["Freund", "Freunde", "Freunds"], 0, "singulier."),
              qcm("Meine ___ ist da. (Freundin)",
                  ["Freundin", "Freundinnen", "Freundins"], 0, "singulier.")]),
    exercice("u12-l01-ex04", "u12", "u12-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich mit Freunden. (treffen)",
                         ["treffe"], "sich treffen."),
              completion("Ich ___ mich mit dir. (verabreden)",
                         ["verabrede"], "sich verabreden."),
              completion("Ich ___ dir. (helfen)",
                         ["helfe"], "helfen + datif."),
              completion("Ich ___ dir. (danken)",
                         ["danke"], "danken + datif.")]),
    exercice("u12-l02-ex01", "u12", "u12-l02", "grammaire",
             "Choisissez le bon pronom relatif.",
             [qcm("der Freund, ___ ich wohne. (mit)",
                  ["mit dem", "mit den", "mit der"], 0, "mit + datif : dem."),
              qcm("die Frau, ___ ich arbeite. (für)",
                  ["für die", "für der", "für den"], 0, "für + acc. : die."),
              qcm("das Buch, ___ ich lese. (über)",
                  ["über das", "über dem", "über der"], 0, "über + acc. : das."),
              qcm("der Mann, ___ ich helfe. (datif)",
                  ["dem", "der", "den"], 0, "helfen + datif : dem."),
              qcm("die Freunde, ___ ich danke. (pluriel)",
                  ["denen", "dem", "die"], 0, "pluriel : denen.")]),
    exercice("u12-l02-ex02", "u12", "u12-l02", "completion",
             "Complétez avec la préposition + le pronom.",
             [completion("der Freund, ___ ich wohne. (mit)",
                         ["mit dem"], "datif."),
              completion("die Frau, ___ ich arbeite. (für)",
                         ["für die"], "accusatif."),
              completion("das Buch, ___ ich lese. (über)",
                         ["über das"], "accusatif."),
              completion("der Mann, ___ ich helfe. (datif)",
                         ["dem"], "datif.")]),
    exercice("u12-l02-ex03", "u12", "u12-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("der / Freund / mit / dem / ich / wohne / ist / nett",
                    ["Der Freund, mit dem ich wohne, ist nett."], "relative."),
              ordre("die / Frau / für / die / ich / arbeite / ist / nett",
                    ["Die Frau, für die ich arbeite, ist nett."], "relative."),
              ordre("das / Buch / über / das / ich / lese / ist / gut",
                    ["Das Buch, über das ich lese, ist gut."], "relative."),
              ordre("wir / treffen / uns / im / Café",
                    ["Wir treffen uns im Café."], "rencontre.")]),
    exercice("u12-l02-ex04", "u12", "u12-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Das ist der Freund, mit dem ich wohne.",
                         ["C'est l'ami avec qui j'habite."], "mit + datif."),
              traduction("Die Frau, für die ich arbeite, ist nett.",
                         ["La femme pour qui je travaille est gentille."], "für."),
              traduction("Das Buch, über das ich lese, ist gut.",
                         ["Le livre dont je lis est bon."], "über.")]),
    exercice("u12-l02-ex05", "u12", "u12-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("C'est l'ami avec qui j'habite.",
                         ["Das ist der Freund, mit dem ich wohne.",
                          "Das ist der Freund, mit dem ich wohne"], "mit + datif."),
              traduction("La femme que je remercie est gentille.",
                         ["Die Frau, der ich danke, ist nett.",
                          "Die Frau, der ich danke, ist nett"], "datif : der."),
              traduction("Les amis que je remercie sont là.",
                         ["Die Freunde, denen ich danke, sind da.",
                          "Die Freunde, denen ich danke, sind da"], "pluriel.")]),
    exercice("u12-l02-ex06", "u12", "u12-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich wohne in einem Stadtteil, der sehr lebhaft ist. Der Laden, in dem ich einkaufe, ist klein. » — Comment est le quartier ?",
                  ["Très animé", "Calme", "Vieux"], 0, "lebhaft."),
              qcm("Quel est le magasin ?",
                  ["Petit", "Grand", "Vieux"], 0, "klein."),
              qcm("« in dem ich einkaufe » — la préposition est :",
                  ["in + datif", "in + accusatif", "für + accusatif"], 0, "in + datif.")]),
    exercice("u12-l02-ex07", "u12", "u12-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Wir treffen uns im Café. »",
                     ["Wir treffen uns im Café.", "Wir treffen uns im Café"],
                     "rencontre."),
              dictee("Écoute : « Ich verabrede mich mit dir. »",
                     ["Ich verabrede mich mit dir.", "Ich verabrede mich mit dir"],
                     "rendez-vous."),
              dictee("Écoute : « Der Freund, mit dem ich wohne, ist nett. »",
                     ["Der Freund, mit dem ich wohne, ist nett.",
                      "Der Freund, mit dem ich wohne, ist nett"], "relative.")]),
    exercice("u12-l03-ex01", "u12", "u12-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist der Freund, mit dem du wohnst? (Wer)",
                         ["Wer"], "question."),
              completion("Das ist der Freund, ___ ich seit der Schule kenne. (den)",
                         ["den"], "accusatif."),
              completion("Die Frau, ___ ich danke, ist nett. (der)",
                         ["der"], "datif."),
              completion("Wir treffen uns ___ Café. (im)",
                         ["im"], "rencontre.")]),
    exercice("u12-l03-ex02", "u12", "u12-l03", "expression-ecrite",
             "Décrivez votre quartier avec deux relatives.",
             [production("Décrivez votre quartier : un lieu, un commerce, une rue.",
                         "Ich wohne in einem Stadtteil, der … . Der Laden, in dem ich einkaufe, ist … .",
                         ["ich wohne in einem stadtteil", "der laden"],
                         "Utilisez in dem / in der.",
                         "Relisez.")]),
    exercice("u12-l03-ex03", "u12", "u12-l03", "expression-orale",
             "Préparez une présentation orale sur vos amis.",
             [production("Présentez deux amis et dites où vous vous retrouvez.",
                         "Das ist …, mit dem ich … . Wir treffen uns … .",
                         ["das ist", "wir treffen uns"],
                         "Utilisez mit dem / mit der.",
                         "Parlez lentement.")]),
    exercice("u12-l03-ex04", "u12", "u12-l03", "mise-en-situation",
             "Mise en situation : invitez un ami à une sortie.",
             [production("Invitez un ami au café et donnez un rendez-vous.",
                         "Hast du Lust, mitzukommen? Wir treffen uns im Café … .",
                         ["hast du lust", "wir treffen uns"],
                         "Utilisez sich verabreden.",
                         "Jouez la scène.")]),
    exercice("u12-l03-ex05", "u12", "u12-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 12.",
             [qcm("Choisissez la phrase correcte.",
                  ["Der Freund, mit dem ich wohne, ist nett.",
                   "Der Freund, mit den ich wohne, ist nett.",
                   "Der Freund, mit der ich wohne, ist nett."], 0, "mit + datif."),
              qcm("« Die Frau, ___ ich danke, ist nett. »",
                  ["der", "die", "den"], 0, "danken + datif : der."),
              completion("Der Laden, ___ ich einkaufe, ist klein. (in dem)",
                         ["in dem"], "in + datif."),
              traduction("Les amis que je remercie sont là.",
                         ["Die Freunde, denen ich danke, sind da.",
                          "Die Freunde, denen ich danke, sind da"], "pluriel."),
              qcm("« mit » dans « mit dem ich wohne » exige :",
                  ["le datif", "l'accusatif", "le nominatif"], 0, "datif.")]),
]

MODULE = [module(
    cle=CLE, numero=12, genre="unite",
    titre_de="Treffpunkte", titre_fr="Lieux de rencontre",
    resume_fr=(
        "Parler de ses relations, décrire un lieu de rencontre, inviter "
        "quelqu'un et organiser une sortie. Grammaire : Relativsätze mit "
        "Präpositionen, Relativsätze im Dativ."
    ),
    objectifs=[
        "Parler de ses relations.",
        "Décrire un lieu de rencontre et un quartier.",
        "Inviter quelqu'un et organiser une rencontre.",
        "Employer les relatives avec préposition et au datif.",
    ],
    grammaire=("Relativsätze mit Präpositionen\nRelativsätze im Dativ"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="12",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 12 — Treffpunkte",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Wir treffen uns im Café. »",
                    ["Wir treffen uns im Café.", "Wir treffen uns im Café"],
                    "rencontre."),
             dictee("Écoute : « Der Freund, mit dem ich wohne, ist nett. »",
                    ["Der Freund, mit dem ich wohne, ist nett.",
                     "Der Freund, mit dem ich wohne, ist nett"], "relative."),
             qcm("Écoute : que signifie « mit dem » ?",
                 ["avec qui (datif)", "pour qui", "dont"], 0, "mit + datif."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich wohne in einem Stadtteil, der sehr lebhaft ist. Der Laden, in dem ich einkaufe, ist klein. » — Quel est le pronom dans « in dem » ?",
                 ["datif", "accusatif", "nominatif"], 0, "in + datif."),
             qcm("Que signifie « Die Frau, der ich danke » ?",
                 ["la femme que je remercie", "la femme qui me remercie",
                  "la femme pour qui je travaille"], 0, "datif."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Décrivez votre quartier avec deux relatives.",
                       "Ich wohne in einem Stadtteil, der … . Der Laden, in dem ich einkaufe, ist … .",
                       ["ich wohne in einem stadtteil", "der laden"],
                       "Utilisez in dem / in der.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez deux amis et dites où vous vous retrouvez.",
                       "Das ist …, mit dem ich … . Wir treffen uns … .",
                       ["das ist", "wir treffen uns"],
                       "Utilisez mit dem / mit der.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
