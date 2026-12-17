# -*- coding: utf-8 -*-
"""Unité 7 — FESTE FEIERN (Fêtes et célébrations).

Thème du manuel : fêtes, célébrations et cadeaux.
Objectifs : parler des fêtes · parler des cadeaux · comprendre les invitations ·
répondre à une invitation · féliciter · faire et recevoir des compliments ·
décrire des vêtements · organiser une petite fête.

Grammaire du sommaire : das Datum · Adjektivdeklination nach dem unbestimmten
Artikel · Verben mit Dativ und Akkusativ.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u07"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Feste und Einladungen",
        titre_fr="Fêtes et invitations",
        objectifs=[
            "Dire et comprendre une date.",
            "Lire et écrire une invitation.",
            "Répondre à une invitation.",
        ],
        intro=(
            "En Allemagne, on invite souvent une semaine à l'avance et on "
            "répond vite. La date s'écrit et se dit d'une façon précise : **am "
            "12. Mai**, **am Samstag**, **um 18 Uhr**. Cette leçon donne le "
            "vocabulaire des fêtes et les formules d'invitation."
        ),
        grammaire=[
            grammaire(
                titre="1. Das Datum : dire la date",
                texte=(
                    "La date s'écrit avec un point : **12. Mai 2026**. À l'oral, "
                    "on dit **am zwölften Mai** ou **am zwölften Fünfzehnten** "
                    "(fam.). Les prépositions : **am** (an dem) pour les jours et "
                    "dates, **um** pour l'heure, **im** pour le mois et l'année.\n\n"
                    "**am Montag**, **am 1. Mai**, **um 18 Uhr**, **im Mai**, "
                    "**im Jahr 2026**. Pour demander : **Wann ist die Party?** / "
                    "**Wann feierst du?**"
                ),
                tableau={
                    "entetes": ["Élément", "Préposition", "Exemple"],
                    "lignes": [
                        ["jour", "am", "am Montag"],
                        ["date", "am", "am 12. Mai"],
                        ["heure", "um", "um 18 Uhr"],
                        ["mois", "im", "im Mai"],
                        ["année", "im", "im Jahr 2026"],
                    ],
                },
                exemples=[
                    ["Die Party ist am Samstag, dem 12. Mai, um 19 Uhr.",
                     "La fête est samedi 12 mai à 19 heures.", "date complète"],
                    ["Wann ist dein Geburtstag?", "Quand est ton anniversaire ?",
                     "question de date"],
                    ["Ich feiere am ersten Mai.", "Je fête le 1er mai.", "am + date"],
                    ["Wir treffen uns um 18 Uhr.", "On se retrouve à 18 heures.", "um + heure"],
                    ["Im Juni habe ich Urlaub.", "En juin, j'ai des vacances.", "im + mois"],
                ],
                erreurs=[
                    ["Die Party ist in 12. Mai.", "Die Party ist am 12. Mai.",
                     "date : am."],
                    ["Wir feiern um Mai.", "Wir feiern im Mai.", "mois : im."],
                ],
                comparaison=(
                    "En français, « le 12 mai » n'a pas de préposition. L'allemand "
                    "dit « am 12. Mai » (an dem)."
                ),
                conseil="Jour/date → am ; heure → um ; mois/année → im.",
            ),
            grammaire(
                titre="2. Les fêtes et les invitations",
                texte=(
                    "Fêtes : **der Geburtstag** (anniversaire), **die Hochzeit** "
                    "(mariage), **das Fest** (fête), **die Party**, **Silvester** "
                    "(réveillon du Nouvel An), **Karneval**, **Weihnachten**, **Ostern**. "
                    "Inviter : **Ich lade dich ein.** Répondre oui : **Ja, gern!** "
                    "Répondre non : **Leider kann ich nicht.**"
                ),
                tableau={
                    "entetes": ["Fête", "Allemand"],
                    "lignes": [
                        ["anniversaire", "der Geburtstag"],
                        ["mariage", "die Hochzeit"],
                        ["fête", "das Fest"],
                        ["soirée", "die Party"],
                        ["Nouvel An", "Silvester"],
                        ["Noël", "Weihnachten"],
                        ["Pâques", "Ostern"],
                    ],
                },
                exemples=[
                    ["Ich lade dich zu meinem Geburtstag ein.",
                     "Je t'invite à mon anniversaire.", "einladen zu"],
                    ["Ja, gern! Um wie viel Uhr?",
                     "Oui, volontiers ! À quelle heure ?", "acceptation"],
                    ["Leider kann ich nicht. Ich habe schon etwas vor.",
                     "Malheureusement je ne peux pas. J'ai déjà quelque chose de prévu.",
                     "refus poli"],
                    ["Wir feiern Silvester bei Freunden.",
                     "Nous fêtons le Nouvel An chez des amis.", "Silvester"],
                    ["Zu Weihnachten gibt es ein großes Essen.",
                     "À Noël, il y a un grand repas.", "Weihnachten"],
                ],
                erreurs=[
                    ["Ich lade dich ein zu meinem Geburtstag.",
                     "Ich lade dich zu meinem Geburtstag ein.",
                     "einladen est séparable : ein à la fin."],
                ],
                conseil="Einladen zu + datif ; sep. einladen.",
            ),
        ],
        vocabulaire=[
            mot("das Fest (die Feste)", "la fête", "Das Fest ist schön.",
                "La fête est belle."),
            mot("der Geburtstag (die Geburtstage)", "l'anniversaire",
                "Ich habe Geburtstag.", "C'est mon anniversaire."),
            mot("die Hochzeit (die Hochzeiten)", "le mariage", "Die Hochzeit ist im Sommer.",
                "Le mariage est en été."),
            mot("die Einladung (die Einladungen)", "l'invitation",
                "Die Einladung ist da.", "L'invitation est arrivée."),
            mot("die Party (die Partys)", "la soirée", "Die Party ist um acht.",
                "La soirée est à huit heures."),
            mot("das Geschenk (die Geschenke)", "le cadeau", "Das Geschenk ist klein.",
                "Le cadeau est petit."),
            mot("die Kerze (die Kerzen)", "la bougie", "Die Kerzen brennen.",
                "Les bougies brûlent."),
            mot("der Kuchen (die Kuchen)", "le gâteau", "Der Kuchen ist süß.",
                "Le gâteau est sucré."),
            mot("die Blume (die Blumen)", "la fleur", "Die Blumen sind rot.",
                "Les fleurs sont rouges."),
            mot("die Karte (die Karten)", "la carte", "Ich schicke eine Karte.",
                "J'envoie une carte."),
            mot("einladen", "inviter", "Ich lade dich ein.", "Je t'invite."),
            mot("feiern", "fêter", "Wir feiern morgen.", "Nous fêtons demain."),
            mot("gratulieren", "féliciter", "Ich gratuliere dir.", "Je te félicite."),
            mot("schenken", "offrir", "Ich schenke dir ein Buch.", "Je t'offre un livre."),
            mot("sich freuen auf", "se réjouir de", "Ich freue mich auf das Fest.",
                "Je me réjouis de la fête."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Einladung",
                presentation="Amina invite sa voisine à sa fête d'anniversaire.",
                situation="Dans l'escalier, un mercredi.",
                lignes=[
                    ("Amina", "Frau Schneider, ich lade Sie zu meinem Geburtstag ein.",
                     "Mme Schneider, je vous invite à mon anniversaire."),
                    ("Frau Schneider", "Wie nett! Wann ist das?",
                     "Comme c'est gentil ! Quand est-ce ?"),
                    ("Amina", "Am Samstag, dem 12. Mai, um 19 Uhr, bei mir zu Hause.",
                     "Samedi 12 mai à 19 heures, chez moi."),
                    ("Frau Schneider", "Ja, gern! Ich komme gern.",
                     "Oui, volontiers ! Je viens volontiers."),
                    ("Amina", "Sie können ab 18 Uhr kommen.",
                     "Vous pouvez venir à partir de 18 heures."),
                    ("Frau Schneider", "Danke für die Einladung. Bis dann!",
                     "Merci pour l'invitation. À alors !"),
                ],
                explications=[
                    {"expression": "Wie nett!", "sens": "comme c'est gentil !",
                     "note": "réponse à une invitation."},
                    {"expression": "Sie können ab 18 Uhr kommen.",
                     "sens": "vous pouvez venir à partir de 18 h",
                     "note": "ab + heure."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "durch", "auch"]},
                ],
            ),
            dialogue(
                titre="Eine Absage und eine Zusage",
                presentation="Jonas écrit à un ami pour une fête.",
                situation="Par message, le jeudi.",
                lignes=[
                    ("Jonas (Nachricht)", "Hallo Sam, ich lade dich zu meiner Party am 20. Juni ein, um 20 Uhr.",
                     "Salut Sam, je t'invite à ma soirée le 20 juin, à 20 heures."),
                    ("Sam (Nachricht)", "Danke! Um wie viel Uhr genau?",
                     "Merci ! À quelle heure exactement ?"),
                    ("Jonas (Nachricht)", "Um 20 Uhr. Bring gern etwas zu trinken mit.",
                     "À 20 heures. Apporte volontiers quelque chose à boire."),
                    ("Sam (Nachricht)", "Leider kann ich nicht. Ich habe schon etwas vor.",
                     "Malheureusement je ne peux pas. J'ai déjà quelque chose de prévu."),
                    ("Jonas (Nachricht)", "Schade. Nächstes Mal!",
                     "Dommage. La prochaine fois !"),
                ],
                explications=[
                    {"expression": "Bring gern … mit", "sens": "apporte volontiers…",
                     "note": "mitbringen, séparable."},
                    {"expression": "Schade.", "sens": "dommage",
                     "note": "réponse à un refus."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "z", "explication": "« ts ».", "exemples": ["zu", "zwar", "Zusage"]},
        ],
        erreurs=[
            ["Die Party ist in 12. Mai.", "Die Party ist am 12. Mai.", "am + date."],
            ["Ich lade dich ein zu meinem Geburtstag.", "Ich lade dich zu meinem Geburtstag ein.",
             "séparable."],
        ],
        resume=(
            "Dates : am (jour/date), um (heure), im (mois/année). Inviter : "
            "einladen zu, répondre : Ja, gern! / Leider nicht. Fêtes : "
            "Geburtstag, Hochzeit, Fest, Party, Silvester."
        ),
        essentiel=[
            "am / um / im pour les dates.",
            "einladen zu + datif (séparable).",
            "Répondre : Ja, gern! / Leider nicht.",
            "Vocabulaire : Geburtstag, Hochzeit, Geschenk, Kerze, Kuchen.",
        ],
        expressions=[
            "Wann ist dein Geburtstag ? — Quand est ton anniversaire ?",
            "Ich lade dich ein. — Je t'invite.",
            "Ja, gern! — Oui, volontiers !",
            "Leider kann ich nicht. — Malheureusement non.",
            "Ich freue mich auf das Fest. — Je me réjouis de la fête.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Geschenke und Komplimente",
        titre_fr="Cadeaux et compliments",
        objectifs=[
            "Décliner l'adjectif après un article indéfini.",
            "Faire et recevoir un compliment.",
            "Parler des vêtements.",
        ],
        intro=(
            "Offrir un cadeau, dire « ta robe est jolie » : deux situations où "
            "l'adjectif change de terminaison selon l'article. Avec **ein** "
            "(indéfini), l'adjectif reprend la marque du genre : **ein schönes "
            "Kleid**, **eine schöne Bluse**."
        ),
        grammaire=[
            grammaire(
                titre="1. L'adjectif après un article indéfini",
                texte=(
                    "Après **ein** (nominatif), l'adjectif porte la terminaison "
                    "forte : **ein schönes Kleid** (neutre), **eine schöne Bluse** "
                    "(féminin), **ein neuer Pullover** (masculin). À l'accusatif : "
                    "**ein schönes Kleid**, **eine schöne Bluse**, **einen neuen "
                    "Pullover**. Au datif : **einem schönen Kleid**, **einer "
                    "schönen Bluse**.\n\n"
                    "Comparaison : après **der/die/das** (article défini), "
                    "l'adjectif est faible : **das schöne Kleid**, **die schöne "
                    "Bluse**."
                ),
                tableau={
                    "entetes": ["Cas", "masc. (ein)", "fém. (ein)", "neutre (ein)"],
                    "lignes": [
                        ["Nominatif", "ein neuer", "eine schöne", "ein schönes"],
                        ["Accusatif", "einen neuen", "eine schöne", "ein schönes"],
                        ["Datif", "einem neuen", "einer schönen", "einem schönen"],
                    ],
                },
                exemples=[
                    ["Das ist ein schönes Kleid.", "C'est une jolie robe.",
                     "neutre nominatif : schönes"],
                    ["Ich kaufe eine schöne Bluse.", "J'achète une jolie blouse.",
                     "féminin accusatif : schöne"],
                    ["Er trägt einen neuen Pullover.", "Il porte un nouveau pull.",
                     "masculin accusatif : neuen"],
                    ["Mit einem schönen Kleid siehst du gut aus.",
                     "Avec une jolie robe, tu es très bien.", "datif neutre"],
                    ["Das ist ein gutes Geschenk.", "C'est un bon cadeau.",
                     "neutre nominatif : gutes"],
                ],
                erreurs=[
                    ["ein schöne Bluse", "eine schöne Bluse",
                     "Bluse est féminin : eine + schöne."],
                    ["einen neuen Pullover", "einen neuen Pullover",
                     "correct ; masculin accusatif : neuen."],
                ],
                comparaison=(
                    "En français, l'adjectif ne change pas : « un nouveau pull ». "
                    "En allemand, la terminaison signale le genre, le nombre et le "
                    "cas : c'est un repère précieux."
                ),
                conseil="Après ein : l'adjectif prend la terminaison de l'article défini.",
            ),
            grammaire(
                titre="2. Faire et recevoir des compliments",
                texte=(
                    "Complimenter : **Das Kleid ist schön!**, **Das gefällt mir "
                    "sehr.**, **Du siehst toll aus!** Recevoir : **Danke!**, "
                    "**Das ist nett von dir.**, **Danke, das ist lieb.** Réagir "
                    "humblement : **Ach, nichts besonderes.**"
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["complimenter", "Das Kleid ist schön!"],
                        ["complimenter (fort)", "Du siehst toll aus!"],
                        ["remercier", "Danke! / Das ist nett von dir."],
                        ["minimiser", "Ach, nichts besonderes."],
                        ["complimenter un repas", "Es schmeckt hervorragend!"],
                    ],
                },
                exemples=[
                    ["Dein Pullover ist sehr schön.", "Ton pull est très beau.", "compliment"],
                    ["Danke! Das ist nett von dir.", "Merci ! C'est gentil de ta part.",
                     "remerciement"],
                    ["Du siehst heute toll aus!", "Tu es très bien aujourd'hui !",
                     "compliment"],
                    ["Ach, nichts besonderes.", "Oh, rien de spécial.", "modestie"],
                    ["Es schmeckt hervorragend!", "C'est excellent !", "compliment repas"],
                ],
                erreurs=[
                    ["Das Kleid ist schön.", "Das Kleid ist schön.", "correct."],
                ],
                conseil="Un compliment simple : Das ist schön! / Du siehst toll aus!",
            ),
        ],
        vocabulaire=[
            mot("das Geschenk (die Geschenke)", "le cadeau", "Das Geschenk ist schön.",
                "Le cadeau est beau."),
            mot("das Kleid (die Kleider)", "la robe", "Das Kleid ist blau.",
                "La robe est bleue."),
            mot("der Pullover (die Pullover)", "le pull", "Der Pullover ist warm.",
                "Le pull est chaud."),
            mot("die Bluse (die Blusen)", "la blouse", "Die Bluse ist weiß.",
                "La blouse est blanche."),
            mot("die Hose (die Hosen)", "le pantalon", "Die Hose ist schwarz.",
                "Le pantalon est noir."),
            mot("der Schuh (die Schuhe)", "la chaussure", "Die Schuhe sind neu.",
                "Les chaussures sont neuves."),
            mot("die Jacke (die Jacken)", "la veste", "Die Jacke ist dick.",
                "La veste est épaisse."),
            mot("der Hut (die Hüte)", "le chapeau", "Der Hut ist groß.", "Le chapeau est grand."),
            mot("der Schmuck (sans pluriel)", "les bijoux", "Der Schmuck ist teuer.",
                "Les bijoux sont chers."),
            mot("der Duft (die Düfte)", "le parfum", "Der Duft ist gut.", "Le parfum est bon."),
            mot("schön", "beau", "Das Kleid ist schön.", "La robe est belle."),
            mot("toll", "super", "Du siehst toll aus.", "Tu es super."),
            mot("tragen", "porter", "Ich trage ein Kleid.", "Je porte une robe."),
            mot("gefallen", "plaire", "Das gefällt mir.", "Ça me plaît."),
            mot("gratulieren", "féliciter", "Ich gratuliere dir.", "Je te félicite."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Kompliment",
                presentation="Deux amies se complimentent avant une fête.",
                situation="Chez Amina, un samedi après-midi.",
                lignes=[
                    ("Leila", "Dein Kleid ist sehr schön! Wo hast du es gekauft?",
                     "Ta robe est très belle ! Où l'as-tu achetée ?"),
                    ("Amina", "Danke! Ich habe es im Laden in der Stadt gekauft.",
                     "Merci ! Je l'ai achetée dans un magasin en ville."),
                    ("Leila", "Es steht dir wirklich gut.", "Elle te va vraiment bien."),
                    ("Amina", "Das ist nett von dir. Deine Bluse ist auch toll.",
                     "C'est gentil de ta part. Ta blouse est super aussi."),
                    ("Leila", "Ach, nichts besonderes.", "Oh, rien de spécial."),
                    ("Amina", "Komm, wir trinken noch einen Kaffee.", "Viens, on boit encore un café."),
                ],
                explications=[
                    {"expression": "Wo hast du es gekauft?",
                     "sens": "où l'as-tu achetée ?",
                     "note": "accord du participe avec l'objet direct antéposé."},
                    {"expression": "Es steht dir gut.", "sens": "elle te va bien",
                     "note": "stehen + datif."},
                ],
                prononciation=[
                    {"son": "st", "explication": "« sht ».", "exemples": ["stehen", "Stadt", "ist"]},
                ],
            ),
            dialogue(
                titre="Ein Geschenk",
                presentation="Amina offre un cadeau à sa voisine.",
                situation="À la porte de Frau Schneider.",
                lignes=[
                    ("Amina", "Frau Schneider, ich habe Ihnen ein kleines Geschenk mitgebracht.",
                     "Mme Schneider, je vous ai apporté un petit cadeau."),
                    ("Frau Schneider", "Ach, wie nett! Darf ich es öffnen?",
                     "Oh, comme c'est gentil ! Je peux l'ouvrir ?"),
                    ("Amina", "Ja, bitte.", "Oui, je t'en prie."),
                    ("Frau Schneider", "Das ist ein schöner Schal. Vielen Dank!",
                     "C'est une belle écharpe. Merci beaucoup !"),
                    ("Amina", "Es freut mich, dass er Ihnen gefällt.",
                     "Je suis contente qu'elle vous plaise."),
                    ("Frau Schneider", "Komm doch rein, ich mache Kaffee.",
                     "Entre donc, je fais du café."),
                ],
                explications=[
                    {"expression": "mitgebracht", "sens": "apporté",
                     "note": "mitbringen, séparable, Perfekt."},
                    {"expression": "Es freut mich, dass …", "sens": "je suis contente que…",
                     "note": "dass + verbe à la fin."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "möchte", "Tür"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["schön", "für", "über"]},
        ],
        erreurs=[
            ["ein schöne Bluse", "eine schöne Bluse", "féminin : eine."],
            ["Das Kleid ist schön.", "Das Kleid ist schön.", "correct."],
        ],
        resume=(
            "Adjectif après ein : ein schönes Kleid, eine schöne Bluse, einen "
            "neuen Pullover. Compliments : Das ist schön! / Du siehst toll aus! "
            "Recevoir : Danke! / Das ist nett von dir. Vêtements : das Kleid, "
            "der Pullover, die Bluse, die Hose."
        ),
        essentiel=[
            "ein schönes / eine schöne / einen neuen.",
            "Complimenter : Das ist schön! / Du siehst toll aus!",
            "Remercier : Danke! / Das ist nett von dir.",
            "Vocabulaire : Kleid, Pullover, Bluse, Hose, Schuh.",
        ],
        expressions=[
            "Dein Kleid ist schön. — Ta robe est belle.",
            "Du siehst toll aus! — Tu es super !",
            "Danke, das ist nett von dir. — Merci, c'est gentil.",
            "Es gefällt mir. — Ça me plaît.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Kleidung und Feste — Verben mit Dativ und Akkusativ",
        titre_fr="Vêtements et fêtes — verbes à datif et accusatif",
        objectifs=[
            "Employer les verbes à double complément (datif + accusatif).",
            "Décrire des vêtements.",
            "Organiser une petite fête.",
        ],
        intro=(
            "Certains verbes ont deux compléments : une chose (accusatif) et une "
            "personne (datif). **Ich gebe dir das Buch**, **Ich schenke ihm "
            "einen Schal**. C'est la structure la plus courante de l'allemand."
        ),
        grammaire=[
            grammaire(
                titre="1. Verbes avec datif et accusatif",
                texte=(
                    "La structure : sujet + verbe + **personne au datif** + "
                    "**chose à l'accusatif**. : **Ich gebe dir das Buch.** (je te "
                    "donne le livre). **Ich schenke meiner Mutter Blumen.**\n\n"
                    "Verbes fréquents : **geben** (donner), **schenken** "
                    "(offrir), **zeigen** (montrer), **bringen** (apporter), "
                    "**erklären** (expliquer), **sagen** (dire), **schreiben** "
                    "(écrire), **kaufen** (acheter pour)."
                ),
                tableau={
                    "entetes": ["Verbe", "Datif", "Accusatif", "Exemple"],
                    "lignes": [
                        ["geben", "dir", "das Buch", "Ich gebe dir das Buch."],
                        ["schenken", "ihm", "einen Schal", "Ich schenke ihm einen Schal."],
                        ["zeigen", "mir", "den Weg", "Zeig mir den Weg!"],
                        ["bringen", "ihr", "einen Kuchen", "Ich bringe ihr einen Kuchen."],
                        ["kaufen", "dir", "ein Kleid", "Ich kaufe dir ein Kleid."],
                    ],
                },
                exemples=[
                    ["Ich gebe dir das Geschenk.", "Je te donne le cadeau.",
                     "datif + accusatif"],
                    ["Er schenkt seiner Frau Blumen.", "Il offre des fleurs à sa femme.",
                     "datif + accusatif"],
                    ["Kannst du mir den Weg zeigen?",
                     "Peux-tu me montrer le chemin ?", "zeigen"],
                    ["Ich bringe dir einen Kaffee.", "Je t'apporte un café.", "bringen"],
                    ["Sie kauft ihrem Sohn ein Fahrrad.", "Elle achète un vélo à son fils.",
                     "kaufen + datif"],
                ],
                erreurs=[
                    ["Ich gebe das Buch dir.", "Ich gebe dir das Buch.",
                     "le datif précède l'accusatif (personne avant chose)."],
                    ["Ich schenke ein Schal ihm.", "Ich schenke ihm einen Schal.",
                     "datif d'abord."],
                ],
                comparaison=(
                    "En français, « je donne le livre à toi » place la chose avant "
                    "la personne. L'allemand fait pareil, mais la marque du cas "
                    "évite l'ambiguïté."
                ),
                conseil="Personne (datif) avant chose (accusatif) : ich gebe dir das.",
            ),
            grammaire(
                titre="2. Organiser une petite fête",
                texte=(
                    "Pour organiser : **Wir laden Freunde ein**, **Wir kaufen "
                    "Essen und Getränke**, **Wir dekorieren das Zimmer**, **Wir "
                    "machen Musik**. Pour décrire une tenue : **tragen** (porter), "
                    "**anziehen** (enfiler), **aussehen** (avoir l'air)."
                ),
                tableau={
                    "entetes": ["Étape", "Formule"],
                    "lignes": [
                        ["inviter", "Wir laden Freunde ein."],
                        ["acheter", "Wir kaufen Essen und Getränke."],
                        ["décorer", "Wir dekorieren das Zimmer."],
                        ["mettre de la musique", "Wir machen Musik."],
                        ["s'habiller", "Ich ziehe mich schön an."],
                    ],
                },
                exemples=[
                    ["Wir laden zehn Freunde ein.", "Nous invitons dix amis.", "einladen"],
                    ["Kaufst du Getränke?", "Achètes-tu des boissons ?", "kaufen"],
                    ["Ich dekoriere das Wohnzimmer mit Kerzen.",
                     "Je décore le salon avec des bougies.", "dekorieren"],
                    ["Zieh dich schön an!", "Habille-toi bien !", "sich anziehen"],
                    ["Wir machen gute Musik.", "Nous mettons de la bonne musique.",
                     "Musik machen"],
                ],
                erreurs=[
                    ["Ich ziehe an mich.", "Ich ziehe mich an.",
                     "séparable : anziehen."],
                ],
                conseil="Quatre verbes : einladen, kaufen, dekorieren, Musik machen.",
            ),
        ],
        vocabulaire=[
            mot("die Kleidung (sans pluriel)", "les vêtements", "Die Kleidung ist neu.",
                "Les vêtements sont neufs."),
            mot("der Schal (die Schals)", "l'écharpe", "Der Schal ist warm.",
                "L'écharpe est chaude."),
            mot("der Hut (die Hüte)", "le chapeau", "Der Hut ist schön.", "Le chapeau est beau."),
            mot("der Ring (die Ringe)", "la bague", "Der Ring ist klein.", "La bague est petite."),
            mot("der Gürtel (die Gürtel)", "la ceinture", "Der Gürtel ist eng.",
                "La ceinture est serrée."),
            mot("die Socke (die Socken)", "la chaussette", "Die Socke ist warm.",
                "La chaussette est chaude."),
            mot("das T-Shirt (die T-Shirts)", "le t-shirt", "Das T-Shirt ist bequem.",
                "Le t-shirt est confortable."),
            mot("der Rock (die Röcke)", "la jupe", "Der Rock ist kurz.", "La jupe est courte."),
            mot("das Hemd (die Hemden)", "la chemise", "Das Hemd ist weiß.",
                "La chemise est blanche."),
            mot("die Krawatte (die Krawatten)", "la cravate", "Die Krawatte ist rot.",
                "La cravate est rouge."),
            mot("anziehen", "enfiler, s'habiller", "Ich ziehe mich an.",
                "Je m'habille."),
            mot("tragen", "porter", "Sie trägt ein Kleid.", "Elle porte une robe."),
            mot("aussehen", "avoir l'air", "Du siehst gut aus.", "Tu as bonne mine."),
            mot("dekorieren", "décorer", "Wir dekorieren das Zimmer.",
                "Nous décorons la pièce."),
            mot("die Getränke (pluriel)", "les boissons", "Die Getränke sind da.",
                "Les boissons sont là."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Party organisieren",
                presentation="Deux amis organisent une fête.",
                situation="Chez Amina, un mercredi.",
                lignes=[
                    ("Amina", "Wir laden zehn Freunde ein. Was kaufst du?",
                     "Nous invitons dix amis. Qu'est-ce que tu achètes ?"),
                    ("Jonas", "Ich kaufe Getränke und Chips.", "J'achète des boissons et des chips."),
                    ("Amina", "Ich dekoriere das Wohnzimmer mit Kerzen.",
                     "Je décore le salon avec des bougies."),
                    ("Jonas", "Ich bringe meine guten Lautsprecher mit.",
                     "J'apporte mes bons haut-parleurs."),
                    ("Amina", "Super! Ich ziehe mich schön an.",
                     "Super ! Je m'habille bien."),
                    ("Jonas", "Ich gebe dir später einen Kuchen.",
                     "Je te donnerai un gâteau plus tard."),
                ],
                explications=[
                    {"expression": "Ich bringe … mit", "sens": "j'apporte…",
                     "note": "mitbringen, séparable."},
                    {"expression": "Ich gebe dir später …", "sens": "je te donne plus tard…",
                     "note": "datif + accusatif."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Kleidung beschreiben",
                presentation="Deux amies parlent de leurs tenues.",
                situation="Avant la fête.",
                lignes=[
                    ("Leila", "Was trägst du heute?", "Que portes-tu aujourd'hui ?"),
                    ("Amina", "Ich trage ein neues Kleid und einen Schal.",
                     "Je porte une nouvelle robe et une écharpe."),
                    ("Leila", "Das Kleid steht dir sehr gut.",
                     "La robe te va très bien."),
                    ("Amina", "Danke. Und du? Was trägst du?",
                     "Merci. Et toi ? Que portes-tu ?"),
                    ("Leila", "Ich trage eine Hose und ein Hemd.", "Je porte un pantalon et une chemise."),
                    ("Amina", "Das sieht sehr elegant aus.", "C'est très élégant."),
                ],
                explications=[
                    {"expression": "Was trägst du?", "sens": "que portes-tu ?",
                     "note": "tragen, présent."},
                    {"expression": "Das steht dir gut.", "sens": "ça te va bien",
                     "note": "stehen + datif."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["sie", "viel", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "sch", "explication": "« ch » doux.", "exemples": ["Schal", "schön", "schauen"]},
        ],
        erreurs=[
            ["Ich gebe das Buch dir.", "Ich gebe dir das Buch.", "datif avant accusatif."],
            ["Ich ziehe an mich.", "Ich ziehe mich an.", "séparable."],
        ],
        resume=(
            "Verbes à double complément : datif (personne) + accusatif (chose) : "
            "ich gebe dir das Buch, ich schenke ihm einen Schal. Organiser : "
            "einladen, kaufen, dekorieren, Musik machen. Vêtements : das Kleid, "
            "der Schal, der Hut, die Hose."
        ),
        essentiel=[
            "Datif + accusatif : ich gebe dir das.",
            "geben, schenken, zeigen, bringen, kaufen.",
            "Organiser : einladen, dekorieren, Musik machen.",
            "Vêtements : Kleid, Schal, Hut, Hose, Hemd.",
        ],
        expressions=[
            "Ich gebe dir das. — Je te donne ça.",
            "Ich schenke ihm einen Schal. — Je lui offre une écharpe.",
            "Wir laden Freunde ein. — Nous invitons des amis.",
            "Zieh dich schön an! — Habille-toi bien !",
        ],
    ),
]

EXERCICES = [
    exercice("u07-l01-ex01", "u07", "u07-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["das Fest", "la fête"], ["der Geburtstag", "l'anniversaire"],
                 ["die Hochzeit", "le mariage"], ["die Einladung", "l'invitation"],
                 ["die Party", "la soirée"], ["das Geschenk", "le cadeau"],
                 ["die Kerze", "la bougie"], ["der Kuchen", "le gâteau"],
                 ["die Blume", "la fleur"], ["die Karte", "la carte"],
             ], "Vérifiez l'article.")]),
    exercice("u07-l01-ex02", "u07", "u07-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["inviter", "einladen"], ["fêter", "feiern"],
                 ["féliciter", "gratulieren"], ["offrir", "schenken"],
                 ["se réjouir", "sich freuen"], ["la robe", "das Kleid"],
                 ["le pull", "der Pullover"], ["la blouse", "die Bluse"],
                 ["le pantalon", "die Hose"], ["la chaussure", "der Schuh"],
             ], "Pensez à l'article.")]),
    exercice("u07-l01-ex03", "u07", "u07-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die Party ist ___ 12. Mai. (am)",
                  ["am", "im", "um"], 0, "date : am."),
              qcm("Wir feiern ___ 18 Uhr. (um)",
                  ["um", "am", "im"], 0, "heure : um."),
              qcm("___ Juni habe ich Urlaub. (im)",
                  ["Im", "Am", "Um"], 0, "mois : im."),
              qcm("Das ist ___ schönes Kleid. (ein)",
                  ["ein", "eine", "einen"], 0, "neutre nominatif : ein."),
              qcm("Ich kaufe ___ schöne Bluse. (eine)",
                  ["eine", "ein", "einen"], 0, "féminin accusatif : eine.")]),
    exercice("u07-l01-ex04", "u07", "u07-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ dich ein. (einladen)",
                         ["lade"], "lade … ein."),
              completion("Wir ___ morgen. (feiern)",
                         ["feiern"], "feiern."),
              completion("Ich ___ dir. (gratululieren)",
                         ["gratuliere"], "gratuliere."),
              completion("Ich ___ dir ein Buch. (schenken)",
                         ["schenke"], "schenke.")]),
    exercice("u07-l02-ex01", "u07", "u07-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich gebe ___ das Buch. (du)",
                  ["dir", "dich", "du"], 0, "datif : dir."),
              qcm("Ich schenke ___ einen Schal. (er)",
                  ["ihm", "ihn", "er"], 0, "datif : ihm."),
              qcm("Er zeigt ___ den Weg. (ich)",
                  ["mir", "mich", "ich"], 0, "datif : mir."),
              qcm("Das Kleid steht ___ gut. (du)",
                  ["dir", "dich", "du"], 0, "stehen + datif : dir."),
              qcm("Ich bringe ___ einen Kuchen. (ihr)",
                  ["euch", "euch", "ihr"], 0, "datif : euch.")]),
    exercice("u07-l02-ex02", "u07", "u07-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Die Party ist am 12. Mai, ___ 19 Uhr. (um)",
                         ["um"], "heure : um."),
              completion("Ich lade dich ___ meinem Geburtstag ein. (zu)",
                         ["zu"], "zu + datif."),
              completion("Das ist ___ schönes Kleid. (ein)",
                         ["ein"], "neutre."),
              completion("Ich gratuliere ___ . (du)",
                         ["dir"], "gratulieren + datif.")]),
    exercice("u07-l02-ex03", "u07", "u07-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / lade / dich / zu / meinem / Geburtstag / ein",
                    ["Ich lade dich zu meinem Geburtstag ein."], "séparable."),
              ordre("ich / gebe / dir / das / Buch",
                    ["Ich gebe dir das Buch."], "datif + accusatif."),
              ordre("das / Fest / ist / am / 12. / Mai",
                    ["Das Fest ist am 12. Mai."], "date."),
              ordre("wir / feiern / um / 18 / Uhr",
                    ["Wir feiern um 18 Uhr."], "heure.")]),
    exercice("u07-l02-ex04", "u07", "u07-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Die Party ist am Samstag, dem 12. Mai.",
                         ["La fête est samedi 12 mai."], "date."),
              traduction("Ich gebe dir das Geschenk.",
                         ["Je te donne le cadeau."], "datif + accusatif."),
              traduction("Das Kleid steht dir gut.",
                         ["La robe te va bien."], "stehen + datif.")]),
    exercice("u07-l02-ex05", "u07", "u07-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je t'invite à mon anniversaire.",
                         ["Ich lade dich zu meinem Geburtstag ein.",
                          "Ich lade dich zu meinem Geburtstag ein"], "einladen zu."),
              traduction("Je te donne le cadeau.",
                         ["Ich gebe dir das Geschenk.",
                          "Ich gebe dir das Geschenk"], "datif + accusatif."),
              traduction("La fête est à 19 heures.",
                         ["Das Fest ist um 19 Uhr.",
                          "Das Fest ist um 19 Uhr"], "um + heure.")]),
    exercice("u07-l02-ex06", "u07", "u07-l02", "comprehension-ecrite",
             "Lisez l'invitation et répondez.",
             [qcm("Texte : « Hi! Ich lade dich zu meiner Party am 20. Juni ein. Beginn: 20 Uhr. Bring gern etwas zu trinken mit! Bis bald, Sam » — Quand est la fête ?",
                  ["Le 20 juin", "Le 12 mai", "Le 1er mai"], 0, "20. Juni."),
              qcm("À quelle heure ?", ["20 h", "19 h", "18 h"], 0, "20 Uhr."),
              qcm("Que doit-on apporter ?",
                  ["Quelque chose à boire", "Un gâteau", "Des fleurs"], 0,
                  "etwas zu trinken.")]),
    exercice("u07-l02-ex07", "u07", "u07-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Das Fest ist am 12. Mai. »",
                     ["Das Fest ist am 12. Mai.", "Das Fest ist am 12. Mai"],
                     "date."),
              dictee("Écoute : « Ich gebe dir das Geschenk. »",
                     ["Ich gebe dir das Geschenk.", "Ich gebe dir das Geschenk"],
                     "datif + accusatif."),
              dictee("Écoute : « Das Kleid steht dir gut. »",
                     ["Das Kleid steht dir gut.", "Das Kleid steht dir gut"],
                     "stehen + datif.")]),
    exercice("u07-l03-ex01", "u07", "u07-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist dein Geburtstag? (Wann)",
                         ["Wann"], "question de date."),
              completion("Am 12. Mai, ___ 19 Uhr. (um)",
                         ["um"], "heure."),
              completion("Ja, ___! (gern)",
                         ["gern"], "acceptation."),
              completion("Das ist ___ schönes Kleid. (ein)",
                         ["ein"], "neutre.")]),
    exercice("u07-l03-ex02", "u07", "u07-l03", "expression-ecrite",
             "Écrivez une invitation à une fête.",
             [production("Écrivez une invitation : date, heure, lieu, ce qu'on apporte.",
                         "Hi! Ich lade dich zu meiner Party am … ein. Beginn: … Uhr. Bring gern … mit! Bis bald, …",
                         ["ich lade dich ein", "am", "uhr", "bring gern"],
                         "Utilisez am/um et einladen.",
                         "Relisez : séparable ein.")]),
    exercice("u07-l03-ex03", "u07", "u07-l03", "expression-orale",
             "Préparez une présentation orale sur votre fête préférée.",
             [production("Présentez votre fête préférée et dites comment vous la fêtez.",
                         "Mein Lieblingsfest ist … . Wir feiern … . Wir essen … .",
                         ["mein lieblingsfest", "wir feiern", "wir essen"],
                         "Utilisez le vocabulaire des fêtes.",
                         "Parlez lentement.")]),
    exercice("u07-l03-ex04", "u07", "u07-l03", "mise-en-situation",
             "Mise en situation : félicitez un ami et offrez un cadeau.",
             [production("Félicitez un ami pour son anniversaire et offrez-lui un cadeau.",
                         "Herzlichen Glückwunsch! Ich schenke dir … . Das gefällt dir bestimmt.",
                         ["herzlichen glückwunsch", "ich schenke dir", "gefällt"],
                         "Utilisez datif + accusatif.",
                         "Jouez la scène.")]),
    exercice("u07-l03-ex05", "u07", "u07-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 7.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich gebe dir das Buch.", "Ich gebe das Buch dir.",
                   "Ich gebe dich das Buch."], 0, "datif + accusatif."),
              qcm("« Das Fest ist am 12. Mai » — la préposition est :",
                  ["am", "im", "um"], 0, "date : am."),
              completion("Das ist ___ schönes Kleid. (ein)",
                         ["ein"], "neutre."),
              traduction("La robe te va bien.",
                         ["Das Kleid steht dir gut.",
                          "Das Kleid steht dir gut"], "stehen + datif."),
              qcm("« Ich lade dich ein » — la forme est :",
                  ["séparable", "inséparable", "réflexive"], 0, "einladen.")]),
]

MODULE = [module(
    cle=CLE, numero=7, genre="unite",
    titre_de="Feste feiern", titre_fr="Célébrer des fêtes",
    resume_fr=(
        "Parler des fêtes et des cadeaux, comprendre et répondre aux "
        "invitations, féliciter et décrire des vêtements. Grammaire : la date, "
        "l'adjectif après un article indéfini, les verbes à datif et accusatif."
    ),
    objectifs=[
        "Parler des fêtes et des cadeaux.",
        "Comprendre une invitation et y répondre.",
        "Féliciter et faire des compliments.",
        "Décrire des vêtements et organiser une petite fête.",
    ],
    grammaire=("das Datum\nAdjektivdeklination nach dem unbestimmten Artikel\nVerben mit Dativ und Akkusativ"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="7",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 7 — Feste feiern",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Das Fest ist am 12. Mai. »",
                    ["Das Fest ist am 12. Mai.", "Das Fest ist am 12. Mai"],
                    "date."),
             dictee("Écoute : « Ich gebe dir das Geschenk. »",
                    ["Ich gebe dir das Geschenk.", "Ich gebe dir das Geschenk"],
                    "datif + accusatif."),
             qcm("Écoute : que signifie « Herzlichen Glückwunsch! » ?",
                 ["félicitations", "merci", "bonjour"], 0, "félicitations."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich lade dich zu meiner Party am 20. Juni ein. Beginn: 20 Uhr. » — Que doit-on lire ?",
                 ["Une invitation", "Une facture", "Un devoir"], 0, "invitation."),
             qcm("Quelle préposition pour la date ?",
                 ["am", "im", "um"], 0, "am."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez une invitation et remerciez pour un cadeau.",
                       "Hi! Ich lade dich ein. … Vielen Dank für das Geschenk!",
                       ["ich lade dich ein", "vielen dank", "geschenk"],
                       "Utilisez einladen et datif + accusatif.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Décrivez votre tenue et faites un compliment à un ami.",
                       "Ich trage … . Dein Kleid ist schön!",
                       ["ich trage", "dein kleid ist schön"],
                       "Utilisez tragen et le datif.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
