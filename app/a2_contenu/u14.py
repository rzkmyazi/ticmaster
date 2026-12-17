# -*- coding: utf-8 -*-
"""Unité 14 — FREUNDE UND BEKANNTE (Amis et connaissances).

Thème du manuel : les relations et la vie sociale.
Objectifs : parler de ses relations · faire connaissance · présenter ses amis ·
parler de ses loisirs · inviter et organiser une fête · rédiger une invitation ·
décrire des personnes · parler de ses projets.

Grammaire du sommaire : Verben mit Präpositionen, Teil 3 · darüber / darauf /
dafür.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u14"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Freunde und Bekannte",
        titre_fr="Amis et connaissances",
        objectifs=[
            "Parler de ses relations.",
            "Faire connaissance.",
            "Employer les verbes à préposition (Teil 3).",
        ],
        intro=(
            "Pour décrire ses relations : **mein bester Freund** (mon meilleur "
            "ami), **eine gute Bekannte** (une bonne connaissance), **der "
            "Nachbar, mit dem ich oft spreche**. Des verbes exigent une "
            "préposition : **sich freuen auf**, **sich freuen über**, **sich "
            "kümmern um**, **sich treffen mit**."
        ),
        grammaire=[
            grammaire(
                titre="1. Verbes à préposition, Teil 3",
                texte=(
                    "Troisième série : **sich freuen auf** + accusatif (se "
                    "réjouir de, futur), **sich freuen über** + accusatif (se "
                    "réjouir de, présent/passé), **sich kümmern um** + "
                    "accusatif (s'occuper de), **sich treffen mit** + datif "
                    "(se retrouver avec), **sich verabreden mit** + datif, "
                    "**sich unterhalten mit** + datif (discuter avec)."
                ),
                tableau={
                    "entetes": ["Verbe", "Préposition", "Cas", "Exemple"],
                    "lignes": [
                        ["sich freuen", "auf", "accusativ",
                         "Ich freue mich auf das Fest."],
                        ["sich freuen", "über", "accusativ",
                         "Ich freue mich über das Geschenk."],
                        ["sich kümmern", "um", "accusativ",
                         "Ich kümmere mich um meine Freundin."],
                        ["sich treffen", "mit", "dativ",
                         "Ich treffe mich mit Freunden."],
                        ["sich verabreden", "mit", "dativ",
                         "Ich verabrede mich mit Leila."],
                        ["sich unterhalten", "mit", "dativ",
                         "Ich unterhalte mich mit Jonas."],
                    ],
                },
                exemples=[
                    ["Ich freue mich auf das Fest.", "Je me réjouis de la fête.",
                     "freuen auf (futur)"],
                    ["Ich freue mich über das Geschenk.", "Je me réjouis du cadeau.",
                     "freuen über (présent)"],
                    ["Ich kümmere mich um meine Freundin.", "Je m'occupe de mon amie.",
                     "kümmern um"],
                    ["Ich treffe mich mit Freunden.", "Je me retrouve avec des amis.",
                     "treffen mit + datif"],
                    ["Ich unterhalte mich mit Jonas.", "Je discute avec Jonas.",
                     "unterhalten mit + datif"],
                ],
                erreurs=[
                    ["Ich freue mich auf das Fest.", "Ich freue mich auf das Fest.",
                     "correct : auf + acc."],
                    ["Ich treffe mich mit Freunde.", "Ich treffe mich mit Freunden.",
                     "mit + datif pluriel : Freunden."],
                ],
                comparaison=(
                    "En français, « se réjouir de » est le même pour le futur et "
                    "le passé. L'allemand distingue **auf** (futur) et **über** "
                    "(présent/passé)."
                ),
                conseil="auf = futur ; über = présent/passé ; um/mit + datif.",
            ),
            grammaire(
                titre="2. Faire connaissance et présenter",
                texte=(
                    "Rencontrer : **sich kennenlernen** (faire connaissance), "
                    "**sich vorstellen** (se présenter), **jemanden "
                    "vorstellen** (présenter qqn). Formules : **Freut mich!**, "
                    "**Das ist mein Freund Jonas.**, **Er kommt aus Madagaskar.**"
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["se présenter", "Ich heiße … / Ich bin …"],
                        ["faire connaissance", "Wir lernen uns kennen."],
                        ["présenter qqn", "Das ist mein Freund …"],
                        ["demander l'origine", "Woher kommst du?"],
                        ["saluer", "Freut mich! / Hallo!"],
                    ],
                },
                exemples=[
                    ["Ich heiße Amina.", "Je m'appelle Amina.", "se présenter"],
                    ["Das ist mein Freund Jonas.", "Voici mon ami Jonas.",
                     "présenter"],
                    ["Wir lernen uns gern kennen.", "Nous faisons volontiers connaissance.",
                     "kennenlernen"],
                    ["Woher kommst du?", "D'où viens-tu ?", "origine"],
                    ["Freut mich!", "Ravi !", "saluer"],
                ],
                erreurs=[
                    ["Ich heiße Amina.", "Ich heiße Amina.", "correct."],
                ],
                conseil="Freut mich! = ravi de faire connaissance.",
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
            mot("die Gemeinschaft (die Gemeinschaften)", "la communauté",
                "Die Gemeinschaft ist groß.", "La communauté est grande."),
            mot("sich freuen auf", "se réjouir de (futur)", "Ich freue mich auf das Fest.",
                "Je me réjouis de la fête."),
            mot("sich freuen über", "se réjouir de (présent)", "Ich freue mich über das Geschenk.",
                "Je me réjouis du cadeau."),
            mot("sich kümmern um", "s'occuper de", "Ich kümmere mich um dich.",
                "Je m'occupe de toi."),
            mot("sich treffen mit", "se retrouver avec", "Ich treffe mich mit Freunden.",
                "Je me retrouve avec des amis."),
            mot("sich unterhalten mit", "discuter avec", "Ich unterhalte mich mit Jonas.",
                "Je discute avec Jonas."),
        ],
        dialogues=[
            dialogue(
                titre="Sich kennenlernen",
                presentation="Amina rencontre une nouvelle voisine.",
                situation="Dans l'escalier, un samedi.",
                lignes=[
                    ("Amina", "Hallo, ich bin Amina. Ich wohne hier.",
                     "Salut, je suis Amina. J'habite ici."),
                    ("Neue Nachbarin", "Hallo Amina, ich bin Leila. Freut mich!",
                     "Salut Amina, je suis Leila. Ravi de faire connaissance !"),
                    ("Amina", "Freut mich auch. Woher kommst du?",
                     "Ravi aussi. D'où viens-tu ?"),
                    ("Neue Nachbarin", "Ich komme aus Antananarivo.",
                     "Je viens d'Antananarivo."),
                    ("Amina", "Ich kümmere mich gern um dich, wenn du Hilfe brauchst.",
                     "Je m'occupe volontiers de toi si tu as besoin d'aide."),
                    ("Neue Nachbarin", "Danke! Das ist sehr nett.", "Merci ! C'est très gentil."),
                ],
                explications=[
                    {"expression": "Freut mich!", "sens": "ravi !",
                     "note": "salutation."},
                    {"expression": "Ich kümmere mich um dich.",
                     "sens": "je m'occupe de toi",
                     "note": "sich kümmern um + acc."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Freunde beschreiben",
                presentation="Jonas parle de ses amis à Amina.",
                situation="Dans un café, un dimanche.",
                lignes=[
                    ("Amina", "Wer ist dein bester Freund?", "Qui est ton meilleur ami ?"),
                    ("Jonas", "Das ist Karim, mit dem ich zur Schule gegangen bin.",
                     "C'est Karim, avec qui je suis allé à l'école."),
                    ("Amina", "Und wie habt ihr euch kennengelernt?",
                     "Et comment vous êtes-vous rencontrés ?"),
                    ("Jonas", "Wir haben uns im Sport kennengelernt.",
                     "Nous nous sommes rencontrés au sport."),
                    ("Amina", "Und deine Freundin? Wer ist sie?",
                     "Et ton amie ? Qui est-elle ?"),
                    ("Jonas", "Das ist Sara, auf die ich mich sehr freue.",
                     "C'est Sara, que j'attends avec impatience."),
                ],
                explications=[
                    {"expression": "mit dem ich zur Schule gegangen bin",
                     "sens": "avec qui je suis allé à l'école",
                     "note": "relative avec préposition."},
                    {"expression": "auf die ich mich freue",
                     "sens": "que j'attends avec impatience",
                     "note": "sich freuen auf + acc."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
        ],
        erreurs=[
            ["Ich treffe mich mit Freunde.", "Ich treffe mich mit Freunden.",
             "datif pluriel : Freunden."],
            ["Ich freue mich auf das Fest.", "Ich freue mich auf das Fest.",
             "correct."],
        ],
        resume=(
            "Verbes à préposition : sich freuen auf (futur) / über (présent), "
            "sich kümmern um, sich treffen mit, sich unterhalten mit. "
            "Relations : Freund, Freundin, Bekannte, Nachbar, Kollege."
        ),
        essentiel=[
            "freuen auf (futur) / über (présent).",
            "kümmern um + acc. ; treffen/unterhalten mit + datif.",
            "sich kennenlernen / sich vorstellen.",
            "Vocabulaire : Freund, Freundin, Bekannte, Nachbar.",
        ],
        expressions=[
            "Freut mich! — Ravi !",
            "Woher kommst du ? — D'où viens-tu ?",
            "Ich kümmere mich um dich. — Je m'occupe de toi.",
            "Ich treffe mich mit Freunden. — Je me retrouve avec des amis.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="darüber / darauf / dafür",
        titre_fr="darüber / darauf / dafür",
        objectifs=[
            "Former des pronoms avec dar- + préposition.",
            "Parler de ses projets.",
            "Employer les pronoms composés dans un dialogue.",
        ],
        intro=(
            "Pour éviter de répéter « über das », « auf das », « für das », "
            "l'allemand emploie **darüber**, **darauf**, **dafür** : **Ich "
            "freue mich **darauf**** (je m'en réjouis). Avec une personne : "
            "**auf dich**, **für dich** (pas de dar-)."
        ),
        grammaire=[
            grammaire(
                titre="1. Les pronoms avec dar- + préposition",
                texte=(
                    "**dar-** remplace « da- » devant une préposition commençant "
                    "par une voyelle : **darauf** (auf das), **darüber** (über "
                    "das), **dafür** (für das), **daran** (an das), **damit** "
                    "(mit dem), **davon** (von dem). Avec une **personne**, on "
                    "emploie la préposition seule : **auf dich**, **für dich**, "
                    "**mit mir**.\n\n"
                    "**Ich freue mich darauf.** (Je m'en réjouis)."
                ),
                tableau={
                    "entetes": ["Préposition", "Chose (das)", "Personne"],
                    "lignes": [
                        ["auf", "darauf", "auf dich"],
                        ["über", "darüber", "über dich"],
                        ["für", "dafür", "für dich"],
                        ["an", "daran", "an dich"],
                        ["mit", "damit", "mit dir"],
                        ["von", "davon", "von dir"],
                    ],
                },
                exemples=[
                    ["Ich freue mich darauf.", "Je m'en réjouis.", "darauf = auf das"],
                    ["Ich spreche darüber.", "Je parle de ça.", "darüber = über das"],
                    ["Ich bin dafür.", "Je suis pour.", "dafür = für das"],
                    ["Ich denke daran.", "J'y pense.", "daran = an das"],
                    ["Ich zähle darauf.", "Je compte dessus.", "darauf"],
                ],
                erreurs=[
                    ["Ich freue mich auf das.", "Ich freue mich darauf.",
                     "avec une chose : darauf."],
                    ["Ich freue mich für dich.", "Ich freue mich für dich.",
                     "correct : avec une personne, pas de dar-."],
                ],
                comparaison=(
                    "En français, « je m'en réjouis » utilise « en ». L'allemand "
                    "compose da(r)- + préposition selon le cas."
                ),
                conseil="Chose → dar- + préposition ; personne → préposition + pronom personnel.",
            ),
            grammaire(
                titre="2. Parler de ses projets avec dar-",
                texte=(
                    "Pour raconter un projet : **Ich plane, … zu …**, **Ich "
                    "freue mich darauf**, **Ich denke oft daran**, **Wir "
                    "sprechen darüber**. Avec une personne : **Ich freue mich "
                    "auf dich**, **Ich warte auf dich**."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["se réjouir (chose)", "Ich freue mich darauf."],
                        ["penser à (chose)", "Ich denke daran."],
                        ["parler de (chose)", "Wir sprechen darüber."],
                        ["se réjouir (personne)", "Ich freue mich auf dich."],
                        ["attendre (personne)", "Ich warte auf dich."],
                    ],
                },
                exemples=[
                    ["Ich freue mich auf das Fest.", "Je me réjouis de la fête.", "futur"],
                    ["Ich freue mich darauf.", "Je m'en réjouis.", "darauf"],
                    ["Ich denke oft daran.", "J'y pense souvent.", "daran"],
                    ["Wir sprechen gern darüber.", "Nous parlons volontiers de ça.",
                     "darüber"],
                    ["Ich warte auf dich.", "Je t'attends.", "personne"],
                ],
                erreurs=[
                    ["Ich warte auf dich.", "Ich warte auf dich.", "correct."],
                ],
                conseil="Personne → préposition + pronom personnel (auf dich), jamais dar-.",
            ),
        ],
        vocabulaire=[
            mot("der Freund (die Freunde)", "l'ami", "Mein Freund ist nett.",
                "Mon ami est gentil."),
            mot("die Freundin (die Freundinnen)", "l'amie", "Meine Freundin ist da.",
                "Mon amie est là."),
            mot("das Gespräch (die Gespräche)", "la conversation", "Das Gespräch ist gut.",
                "La conversation est bonne."),
            mot("das Projekt (die Projekte)", "le projet", "Das Projekt ist klar.",
                "Le projet est clair."),
            mot("der Plan (die Pläne)", "le plan", "Mein Plan ist klar.",
                "Mon plan est clair."),
            mot("die Zukunft (sans pluriel)", "l'avenir", "Die Zukunft ist gut.",
                "L'avenir est bon."),
            mot("die Hoffnung (die Hoffnungen)", "l'espoir", "Die Hoffnung ist da.",
                "L'espoir est là."),
            mot("die Freude (die Freuden)", "la joie", "Die Freude ist groß.",
                "La joie est grande."),
            mot("die Überraschung (die Überraschungen)", "la surprise",
                "Die Überraschung ist groß.", "La surprise est grande."),
            mot("die Einladung (die Einladungen)", "l'invitation",
                "Die Einladung ist da.", "L'invitation est là."),
            mot("sich freuen auf", "se réjouir de", "Ich freue mich auf das Fest.",
                "Je me réjouis de la fête."),
            mot("sich freuen über", "se réjouir de", "Ich freue mich über das Geschenk.",
                "Je me réjouis du cadeau."),
            mot("denken an", "penser à", "Ich denke an dich.", "Je pense à toi."),
            mot("sprechen über", "parler de", "Wir sprechen über das Fest.",
                "Nous parlons de la fête."),
            mot("warten auf", "attendre", "Ich warte auf dich.", "Je t'attends."),
        ],
        dialogues=[
            dialogue(
                titre="Über Pläne sprechen",
                presentation="Deux amis parlent de leurs projets.",
                situation="Dans un parc, un samedi.",
                lignes=[
                    ("Amina", "Was hast du vor?", "Que comptes-tu faire ?"),
                    ("Leila", "Ich plane, im Herbst einen Kurs zu machen.",
                     "Je prévois de suivre un cours à l'automne."),
                    ("Amina", "Darauf freue ich mich!", "Je m'en réjouis !"),
                    ("Leila", "Und du? Worauf freust du dich?",
                     "Et toi ? Qu'attends-tu avec impatience ?"),
                    ("Amina", "Ich freue mich auf meine Familie.",
                     "J'attends ma famille avec impatience."),
                    ("Leila", "Das ist schön. Wir sprechen bald darüber.",
                     "C'est bien. Nous en parlerons bientôt."),
                ],
                explications=[
                    {"expression": "Darauf freue ich mich!",
                     "sens": "je m'en réjouis !",
                     "note": "darauf = auf das (chose)."},
                    {"expression": "Worauf freust du dich?",
                     "sens": "qu'attends-tu ?",
                     "note": "wo + auf."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
                ],
            ),
            dialogue(
                titre="Eine Überraschung",
                presentation="Jonas prépare une surprise pour Amina.",
                situation="Chez Amina, un vendredi.",
                lignes=[
                    ("Jonas", "Amina, ich habe eine Überraschung für dich.",
                     "Amina, j'ai une surprise pour toi."),
                    ("Amina", "Was ist das?", "Qu'est-ce que c'est ?"),
                    ("Jonas", "Das ist ein Geschenk, über das ich mich sehr freue.",
                     "C'est un cadeau dont je me réjouis beaucoup."),
                    ("Amina", "Danke! Darüber freue ich mich auch.",
                     "Merci ! Je m'en réjouis aussi."),
                    ("Jonas", "Wir feiern am Samstag. Bist du dabei?",
                     "Nous fêtons samedi. Tu es là ?"),
                    ("Amina", "Ja, ich freue mich darauf!", "Oui, je m'en réjouis !"),
                ],
                explications=[
                    {"expression": "eine Überraschung für dich",
                     "sens": "une surprise pour toi",
                     "note": "personne : für + pronom, pas de dar-."},
                    {"expression": "Darüber freue ich mich auch.",
                     "sens": "je m'en réjouis aussi",
                     "note": "darüber = über das."},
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
            ["Ich freue mich auf das.", "Ich freue mich darauf.", "chose : darauf."],
            ["Ich warte auf du.", "Ich warte auf dich.", "personne : dich."],
        ],
        resume=(
            "Pronoms dar- : darauf (sur/à ça), darüber (de ça), dafür (pour "
            "ça), daran, damit, davon. Personne : préposition + pronom personnel "
            "(auf dich, für dich). Verbes : freuen auf/über, denken an, sprechen über."
        ),
        essentiel=[
            "Chose → darauf / darüber / dafür.",
            "Personne → auf dich / für dich.",
            "sich freuen auf (futur) / über (présent).",
            "denken an / sprechen über / warten auf.",
        ],
        expressions=[
            "Ich freue mich darauf. — Je m'en réjouis.",
            "Ich denke daran. — J'y pense.",
            "Wir sprechen darüber. — Nous en parlons.",
            "Ich warte auf dich. — Je t'attends.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Einladungen und Feste",
        titre_fr="Invitations et fêtes",
        objectifs=[
            "Rédiger une invitation.",
            "Accepter et refuser poliment.",
            "Parler de ses loisirs et organiser une fête.",
        ],
        intro=(
            "Organiser une fête, c'est inviter, préparer et remercier. "
            "Formules : **Ich lade dich ein**, **Bring gern etwas mit**, **Leider "
            "kann ich nicht**, **Danke für die Einladung**. Pour parler des "
            "loisirs : **Ich lese gern**, **Ich treibe Sport**, **Ich höre Musik**."
        ),
        grammaire=[
            grammaire(
                titre="1. Accepter et refuser une invitation",
                texte=(
                    "Accepter : **Ja, gern!**, **Ja, ich komme gern.**, **Das "
                    "ist nett, danke!**. Refuser : **Leider kann ich nicht.**, "
                    "**Ich habe schon etwas vor.**, **Das passt leider nicht.**, "
                    "**Schade.** Répondre à un remerciement : **Gern geschehen.**, "
                    "**Kein Problem.**"
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["accepter", "Ja, gern!"],
                        ["accepter", "Ich komme gern."],
                        ["refuser", "Leider kann ich nicht."],
                        ["donner une raison", "Ich habe schon etwas vor."],
                        ["minimiser", "Schade."],
                        ["remercier", "Danke für die Einladung!"],
                    ],
                },
                exemples=[
                    ["Ja, gern! Um wie viel Uhr?", "Oui, volontiers ! À quelle heure ?",
                     "accepter"],
                    ["Leider kann ich nicht. Ich habe schon etwas vor.",
                     "Malheureusement non. J'ai déjà quelque chose de prévu.", "refuser"],
                    ["Das passt leider nicht.", "Malheureusement ça ne convient pas.",
                     "refuser"],
                    ["Danke für die Einladung!", "Merci pour l'invitation !",
                     "remercier"],
                    ["Gern geschehen.", "Je vous en prie.", "répondre"],
                ],
                erreurs=[
                    ["Leider kann ich nicht.", "Leider kann ich nicht.", "correct."],
                ],
                conseil="Accepter : Ja, gern! Refuser : Leider + raison.",
            ),
            grammaire(
                titre="2. Parler de ses loisirs",
                texte=(
                    "Loisirs : **lesen** (lire), **treiben Sport** (faire du "
                    "sport), **hören Musik** (écouter de la musique), **spielen** "
                    "(jouer), **kochen** (cuisiner), **reisen** (voyager), "
                    "**tanzen** (danser), **schwimmen** (nager), **photographieren** "
                    "(photographier)."
                ),
                tableau={
                    "entetes": ["Loisir", "Allemand"],
                    "lignes": [
                        ["lire", "lesen"],
                        ["faire du sport", "Sport treiben"],
                        ["écouter de la musique", "Musik hören"],
                        ["jouer", "spielen"],
                        ["cuisiner", "kochen"],
                        ["voyager", "reisen"],
                    ],
                },
                exemples=[
                    ["Ich lese gern.", "J'aime lire.", "lesen"],
                    ["Ich treibe oft Sport.", "Je fais souvent du sport.", "Sport treiben"],
                    ["Ich höre gern Musik.", "J'aime écouter de la musique.", "Musik hören"],
                    ["Ich koche gern.", "J'aime cuisiner.", "kochen"],
                    ["Ich reise gern.", "J'aime voyager.", "reisen"],
                ],
                erreurs=[
                    ["Ich treibe Sport.", "Ich treibe Sport.", "correct."],
                ],
                conseil="gern + infinitif = j'aime …",
            ),
        ],
        vocabulaire=[
            mot("die Einladung (die Einladungen)", "l'invitation",
                "Die Einladung ist da.", "L'invitation est là."),
            mot("das Fest (die Feste)", "la fête", "Das Fest ist schön.",
                "La fête est belle."),
            mot("die Party (die Partys)", "la soirée", "Die Party ist um acht.",
                "La soirée est à huit heures."),
            mot("das Geschenk (die Geschenke)", "le cadeau", "Das Geschenk ist schön.",
                "Le cadeau est beau."),
            mot("die Überraschung (die Überraschungen)", "la surprise",
                "Die Überraschung ist groß.", "La surprise est grande."),
            mot("das Hobby (die Hobbys)", "le hobby", "Mein Hobby ist lesen.",
                "Mon hobby est la lecture."),
            mot("der Freund (die Freunde)", "l'ami", "Mein Freund ist nett.",
                "Mon ami est gentil."),
            mot("die Freundin (die Freundinnen)", "l'amie", "Meine Freundin ist da.",
                "Mon amie est là."),
            mot("der Besuch (die Besuche)", "la visite", "Der Besuch ist da.",
                "La visite est là."),
            mot("die Feier (die Feiern)", "la célébration", "Die Feier ist schön.",
                "La célébration est belle."),
            mot("einladen", "inviter", "Ich lade dich ein.", "Je t'invite."),
            mot("feiern", "fêter", "Wir feiern morgen.", "Nous fêtons demain."),
            mot("lesen", "lire", "Ich lese gern.", "J'aime lire."),
            mot("kochen", "cuisiner", "Ich koche gern.", "J'aime cuisiner."),
            mot("reisen", "voyager", "Ich reise gern.", "J'aime voyager."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Party einladen",
                presentation="Amina invite Leila à sa fête.",
                situation="Au téléphone, un mercredi.",
                lignes=[
                    ("Amina", "Hallo Leila, ich lade dich zu meiner Party am Samstag ein.",
                     "Salut Leila, je t'invite à ma fête samedi."),
                    ("Leila", "Danke! Um wie viel Uhr?", "Merci ! À quelle heure ?"),
                    ("Amina", "Um 19 Uhr, bei mir zu Hause.",
                     "À 19 heures, chez moi."),
                    ("Leila", "Ich komme gern. Soll ich etwas mitbringen?",
                     "Je viens volontiers. Dois-je apporter quelque chose ?"),
                    ("Amina", "Bring gern etwas zu trinken mit.",
                     "Apporte volontiers quelque chose à boire."),
                    ("Leila", "Gut, bis dann!", "Bien, à alors !"),
                ],
                explications=[
                    {"expression": "Soll ich etwas mitbringen?",
                     "sens": "dois-je apporter quelque chose ?",
                     "note": "question de proposition."},
                    {"expression": "Bring gern … mit", "sens": "apporte volontiers…",
                     "note": "mitbringen, séparable."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Eine Absage",
                presentation="Jonas doit refuser une invitation.",
                situation="Par message, un jeudi.",
                lignes=[
                    ("Amina", "Jonas, kommst du am Samstag zu meiner Party?",
                     "Jonas, viens-tu samedi à ma fête ?"),
                    ("Jonas", "Danke für die Einladung! Leider kann ich nicht.",
                     "Merci pour l'invitation ! Malheureusement je ne peux pas."),
                    ("Amina", "Schade. Warum nicht?", "Dommage. Pourquoi pas ?"),
                    ("Jonas", "Ich habe schon etwas vor. Ich besuche meine Familie.",
                     "J'ai déjà quelque chose de prévu. Je rends visite à ma famille."),
                    ("Amina", "Verstehe. Dann nächstes Mal!", "Je comprends. Alors la prochaine fois !"),
                    ("Jonas", "Ja, gern. Viel Spaß!", "Oui, volontiers. Amuse-toi bien !"),
                ],
                explications=[
                    {"expression": "Danke für die Einladung!",
                     "sens": "merci pour l'invitation !",
                     "note": "remerciement."},
                    {"expression": "Viel Spaß!", "sens": "amuse-toi bien !",
                     "note": "formule."},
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
            ["Ich lade dich ein zu meiner Party.", "Ich lade dich zu meiner Party ein.",
             "séparable."],
            ["Ich freue mich auf das.", "Ich freue mich darauf.", "chose : darauf."],
        ],
        resume=(
            "Inviter : Ich lade dich ein. Accepter : Ja, gern! Refuser : Leider "
            "kann ich nicht. Loisirs : lesen, Sport treiben, Musik hören, "
            "kochen, reisen. Pronoms dar- : darauf, darüber, dafür."
        ),
        essentiel=[
            "einladen zu + datif (séparable).",
            "Accepter / refuser poliment.",
            "darauf / darüber / dafür (chose).",
            "Loisirs : gern + infinitif.",
        ],
        expressions=[
            "Ich lade dich ein. — Je t'invite.",
            "Ja, gern! — Oui, volontiers !",
            "Leider kann ich nicht. — Malheureusement non.",
            "Bring gern etwas mit. — Apporte volontiers quelque chose.",
        ],
    ),
]

EXERCICES = [
    exercice("u14-l01-ex01", "u14", "u14-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Freund", "l'ami"], ["die Freundin", "l'amie"],
                 ["der Bekannte", "la connaissance"], ["der Nachbar", "le voisin"],
                 ["das Vertrauen", "la confiance"], ["die Einladung", "l'invitation"],
                 ["das Fest", "la fête"], ["die Party", "la soirée"],
                 ["das Geschenk", "le cadeau"], ["die Überraschung", "la surprise"],
             ], "Vérifiez l'article.")]),
    exercice("u14-l01-ex02", "u14", "u14-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["inviter", "einladen"], ["fêter", "feiern"],
                 ["se réjouir de (futur)", "sich freuen auf"],
                 ["se réjouir de (présent)", "sich freuen über"],
                 ["s'occuper de", "sich kümmern um"],
                 ["se retrouver avec", "sich treffen mit"],
                 ["discuter avec", "sich unterhalten mit"],
                 ["lire", "lesen"], ["cuisiner", "kochen"], ["voyager", "reisen"],
             ], "Pensez à l'article.")]),
    exercice("u14-l01-ex03", "u14", "u14-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Mein ___ ist nett. (Freund)",
                  ["Freund", "Freunde", "Freunds"], 0, "singulier."),
              qcm("Meine ___ ist da. (Freundin)",
                  ["Freundin", "Freundinnen", "Freundins"], 0, "singulier."),
              qcm("Die ___ ist groß. (Überraschung)",
                  ["Überraschung", "Überraschungen", "Überraschungs"], 0, "singulier."),
              qcm("Der ___ ist nett. (Nachbar)",
                  ["Nachbar", "Nachbarn", "Nachbars"], 0, "singulier."),
              qcm("Das ___ ist schön. (Fest)",
                  ["Fest", "Feste", "Fests"], 0, "singulier.")]),
    exercice("u14-l01-ex04", "u14", "u14-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich auf das Fest. (freuen)",
                         ["freue"], "1re personne."),
              completion("Ich ___ mich um meine Freundin. (kümmern)",
                         ["kümmere"], "1re personne."),
              completion("Ich ___ mich mit Freunden. (treffen)",
                         ["treffe"], "1re personne."),
              completion("Ich ___ gern. (lesen)",
                         ["lese"], "1re personne.")]),
    exercice("u14-l02-ex01", "u14", "u14-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich freue mich ___ das Fest. (auf)",
                  ["auf", "über", "für"], 0, "futur : auf."),
              qcm("Ich freue mich ___ das Geschenk. (über)",
                  ["über", "auf", "für"], 0, "présent : über."),
              qcm("Ich kümmere mich ___ meine Freundin. (um)",
                  ["um", "für", "über"], 0, "kümmern um + acc."),
              qcm("Ich treffe mich ___ Freunden. (mit)",
                  ["mit", "für", "über"], 0, "mit + datif : Freunden."),
              qcm("Ich ___ ___ . (se réjouir de ça)",
                  ["freue mich darauf", "freue mich für das", "freue mich über das"],
                  0, "chose : darauf.")]),
    exercice("u14-l02-ex02", "u14", "u14-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich freue mich ___ das Fest. (auf)",
                         ["auf"], "futur."),
              completion("Ich freue mich ___ das Geschenk. (über)",
                         ["über"], "présent."),
              completion("Ich kümmere mich ___ meine Freundin. (um)",
                         ["um"], "um + acc."),
              completion("Ich treffe mich ___ Freunden. (mit)",
                         ["mit"], "datif.")]),
    exercice("u14-l02-ex03", "u14", "u14-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / freue / mich / auf / das / Fest",
                    ["Ich freue mich auf das Fest."], "freuen auf."),
              ordre("ich / kümmere / mich / um / meine / Freundin",
                    ["Ich kümmere mich um meine Freundin."], "kümmern um."),
              ordre("ich / treffe / mich / mit / Freunden",
                    ["Ich treffe mich mit Freunden."], "treffen mit."),
              ordre("ich / lese / gern",
                    ["Ich lese gern."], "loisir.")]),
    exercice("u14-l02-ex04", "u14", "u14-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich freue mich darauf.",
                         ["Je m'en réjouis."], "darauf."),
              traduction("Ich kümmere mich um meine Freundin.",
                         ["Je m'occupe de mon amie."], "kümmern um."),
              traduction("Wir sprechen darüber.",
                         ["Nous en parlons."], "darüber.")]),
    exercice("u14-l02-ex05", "u14", "u14-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je m'en réjouis.",
                         ["Ich freue mich darauf.", "Ich freue mich darauf"],
                         "darauf."),
              traduction("Je m'occupe de mon amie.",
                         ["Ich kümmere mich um meine Freundin.",
                          "Ich kümmere mich um meine Freundin"], "um."),
              traduction("Je t'attends.",
                         ["Ich warte auf dich.", "Ich warte auf dich"], "personne.")]),
    exercice("u14-l02-ex06", "u14", "u14-l02", "comprehension-ecrite",
             "Lisez le message et répondez.",
             [qcm("Texte : « Hallo, ich lade dich zu meiner Party am Samstag ein, um 19 Uhr. Bring gern etwas zu trinken mit! » — Quand est la fête ?",
                  ["Samedi à 19 h", "Vendredi à 18 h", "Dimanche à 20 h"], 0,
                  "Samstag, 19 Uhr."),
              qcm("Que faut-il apporter ?",
                  ["Quelque chose à boire", "Un gâteau", "Des fleurs"], 0,
                  "etwas zu trinken."),
              qcm("La formule « Bring gern … mit » est :",
                  ["une invitation", "un refus", "une question"], 0, "invitation.")]),
    exercice("u14-l02-ex07", "u14", "u14-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich lade dich ein. »",
                     ["Ich lade dich ein.", "Ich lade dich ein"], "invitation."),
              dictee("Écoute : « Ich freue mich darauf. »",
                     ["Ich freue mich darauf.", "Ich freue mich darauf"], "darauf."),
              dictee("Écoute : « Leider kann ich nicht. »",
                     ["Leider kann ich nicht.", "Leider kann ich nicht"], "refus.")]),
    exercice("u14-l03-ex01", "u14", "u14-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist dein bester Freund? (Wer)",
                         ["Wer"], "question."),
              completion("Ich freue mich ___ das Fest. (auf)",
                         ["auf"], "futur."),
              completion("Ich kümmere mich ___ meine Freundin. (um)",
                         ["um"], "um."),
              completion("Ich treffe mich ___ Freunden. (mit)",
                         ["mit"], "datif.")]),
    exercice("u14-l03-ex02", "u14", "u14-l03", "expression-ecrite",
             "Écrivez une invitation à une fête.",
             [production("Écrivez une invitation : date, heure, lieu, ce qu'on apporte.",
                         "Hallo …, ich lade dich zu meiner Party am … ein, um … Uhr. Bring gern … mit!",
                         ["ich lade dich ein", "bring gern"],
                         "Utilisez einladen zu.",
                         "Relisez.")]),
    exercice("u14-l03-ex03", "u14", "u14-l03", "expression-orale",
             "Préparez une présentation orale sur vos amis.",
             [production("Présentez deux amis, leurs qualités et vos projets.",
                         "Das ist …, mit dem ich … . Ich freue mich auf … .",
                         ["das ist", "mit dem ich", "ich freue mich auf"],
                         "Utilisez darauf/darüber.",
                         "Parlez lentement.")]),
    exercice("u14-l03-ex04", "u14", "u14-l03", "mise-en-situation",
             "Mise en situation : acceptez et refusez une invitation.",
             [production("Répondez à une invitation : acceptez, puis donnez des nouvelles.",
                         "Danke! Ich komme gern. Um wie viel Uhr? …",
                         ["ich komme gern", "um wie viel uhr"],
                         "Utilisez les formules de politesse.",
                         "Jouez la scène.")]),
    exercice("u14-l03-ex05", "u14", "u14-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 14.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich freue mich darauf.", "Ich freue mich auf das.",
                   "Ich freue mich für das."], 0, "chose : darauf."),
              qcm("« Ich treffe mich mit ___ . » (des amis)",
                  ["Freunden", "Freunde", "Freund"], 0, "datif pluriel."),
              completion("Ich kümmere mich ___ meine Freundin. (um)",
                         ["um"], "um + acc."),
              traduction("Je t'attends.",
                         ["Ich warte auf dich.", "Ich warte auf dich"], "personne."),
              qcm("« darüber » remplace :",
                  ["über das (chose)", "für das (personne)", "an dich"], 0, "dar- + préposition.")]),
]

MODULE = [module(
    cle=CLE, numero=14, genre="unite",
    titre_de="Freunde und Bekannte", titre_fr="Amis et connaissances",
    resume_fr=(
        "Parler de ses relations, faire connaissance, inviter et organiser "
        "une fête. Grammaire : Verben mit Präpositionen Teil 3, darüber / "
        "darauf / dafür."
    ),
    objectifs=[
        "Parler de ses relations et faire connaissance.",
        "Présenter ses amis et décrire des personnes.",
        "Inviter, accepter et refuser poliment.",
        "Employer darüber / darauf / dafür.",
    ],
    grammaire=("Verben mit Präpositionen, Teil 3\ndarüber / darauf / dafür"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="14",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 14 — Freunde und Bekannte",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich lade dich ein. »",
                    ["Ich lade dich ein.", "Ich lade dich ein"], "invitation."),
             dictee("Écoute : « Ich freue mich darauf. »",
                    ["Ich freue mich darauf.", "Ich freue mich darauf"], "darauf."),
             qcm("Écoute : que signifie « darauf » ?",
                 ["sur/à ça", "pour toi", "de toi"], 0, "dar- + préposition."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Hallo, ich lade dich zu meiner Party am Samstag ein, um 19 Uhr. » — Que signifie « einladen » ?",
                 ["inviter", "refuser", "attendre"], 0, "inviter."),
             qcm("Que signifie « Ich treffe mich mit Freunden » ?",
                 ["je me retrouve avec des amis", "je travaille avec des amis",
                  "je habite avec des amis"], 0, "treffen mit + datif."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez une invitation à une fête.",
                       "Hallo …, ich lade dich zu meiner Party am … ein, um … Uhr. Bring gern … mit!",
                       ["ich lade dich ein", "bring gern"],
                       "Utilisez darauf/darüber.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez deux amis et vos projets.",
                       "Das ist …, mit dem ich … . Ich freue mich auf … .",
                       ["das ist", "mit dem ich", "ich freue mich auf"],
                       "Utilisez darauf/darüber.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
