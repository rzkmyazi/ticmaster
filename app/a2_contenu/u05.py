# -*- coding: utf-8 -*-
"""Unité 5 — AM ARBEITSPLATZ (Au travail).

Thème du manuel : au travail.
Objectifs : parler des professions · avoir une conversation au travail · faire
des demandes polies · écrire une communication professionnelle · expliquer le
fonctionnement d'un appareil · comprendre des consignes · demander de l'aide à
un collègue.

Grammaire du sommaire : indirekte Fragen · das Verb wissen ·
Personalpronomen im Dativ · Demonstrativartikel dies-.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u05"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Berufe und Gespräche am Arbeitsplatz",
        titre_fr="Métiers et conversations au travail",
        objectifs=[
            "Nommer des professions et décrire un poste.",
            "Employer les pronoms personnels au datif (mir, dir, ihm…).",
            "Comprendre une conversation simple au travail.",
        ],
        intro=(
            "Au travail, on parle de son poste, de ses collègues, de ses "
            "tâches. Très vite, on doit dire à qui l'on parle, à qui l'on donne "
            "quelque chose : **mir, dir, ihm, uns, euch, ihnen**. Ce sont les "
            "pronoms au datif, et ils reviennent dans chaque conversation "
            "professionnelle."
        ),
        grammaire=[
            grammaire(
                titre="1. Les pronoms personnels au datif",
                texte=(
                    "Le datif répond à la question **wem ?** (à qui ?). Les "
                    "pronoms : **mir** (à moi), **dir** (à toi), **ihm** (à lui), "
                    "**ihr** (à elle), **ihm** (à lui/elle chose), **uns** (à "
                    "nous), **euch** (à vous), **ihnen/Ihnen** (à eux / à vous, "
                    "poli).\n\n"
                    "Ils s'emploient quand le verbe demande le datif : **helfen** "
                    "(aider), **geben** (donner), **zeigen** (montrer), **sagen** "
                    "(dire), **schreiben** (écrire), **erklären** (expliquer), "
                    "**antworten** (répondre)."
                ),
                tableau={
                    "entetes": ["Personne", "Datif", "Exemple"],
                    "lignes": [
                        ["ich", "mir", "Er hilft mir."],
                        ["du", "dir", "Ich gebe dir das."],
                        ["er", "ihm", "Sie zeigt ihm den Weg."],
                        ["sie", "ihr", "Er schreibt ihr eine E-Mail."],
                        ["wir", "uns", "Können Sie uns helfen?"],
                        ["ihr", "euch", "Ich erkläre euch das."],
                        ["sie (pluriel)", "ihnen", "Wir danken ihnen."],
                        ["Sie (poli)", "Ihnen", "Ich schreibe Ihnen."],
                    ],
                },
                exemples=[
                    ["Kannst du mir helfen?",
                     "Peux-tu m'aider ?", "helfen + datif"],
                    ["Ich zeige Ihnen den Weg.",
                     "Je vous montre le chemin.", "zeigen + datif"],
                    ["Er gibt ihr das Dokument.",
                     "Il lui donne le document.", "geben + datif"],
                    ["Können Sie uns das erklären?",
                     "Pouvez-vous nous expliquer ça ?", "erklären + datif"],
                    ["Ich antworte ihm morgen.",
                     "Je lui réponds demain.", "antworten + datif"],
                ],
                erreurs=[
                    ["Ich helfe er.", "Ich helfe ihm.",
                     "helfen demande le datif : ihm."],
                    ["Ich gebe sie das.", "Ich gebe ihr das.",
                     "geben + datif : ihr."],
                    ["Ich schreibe du.", "Ich schreibe dir.",
                     "schreiben + datif : dir."],
                ],
                comparaison=(
                    "En français, les pronoms indirects sont « me, te, lui, nous, "
                    "vous, leur ». L'allemand distingue le datif et l'accusatif "
                    "même pour les pronoms : mir (datif) / mich (accusatif)."
                ),
                conseil="Posez la question wem ? : si la réponse est mir/dir/ihm…, le verbe demande le datif.",
            ),
            grammaire(
                titre="2. Parler des professions et du poste",
                texte=(
                    "Pour décrire un poste : **Ich arbeite als …** (je travaille "
                    "comme …), **Ich bin … von Beruf** (je suis … de profession), "
                    "**Ich arbeite bei …** (je travaille chez …), **Ich bin "
                    "zuständig für …** (je suis responsable de …)."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["donner son métier", "Ich bin Bäcker von Beruf."],
                        ["dire son rôle", "Ich arbeite als Verkäuferin."],
                        ["donner l'employeur", "Ich arbeite bei Siemens."],
                        ["dire sa tâche", "Ich bin zuständig für die Lager."],
                        ["demander le métier", "Was sind Sie von Beruf?"],
                    ],
                },
                exemples=[
                    ["Ich bin Krankenpfleger von Beruf.",
                     "Je suis infirmier de profession.", "von Beruf"],
                    ["Ich arbeite als Koch in einem Restaurant.",
                     "Je travaille comme cuisinier dans un restaurant.", "als"],
                    ["Ich bin zuständig für die Bestellungen.",
                     "Je suis responsable des commandes.", "zuständig für"],
                    ["Was sind Sie von Beruf?", "Quelle est votre profession ?",
                     "question polie"],
                    ["Ich arbeite bei einer Firma in Berlin.",
                     "Je travaille dans une entreprise à Berlin.", "bei + datif"],
                ],
                erreurs=[
                    ["Ich arbeite als ein Koch.", "Ich arbeite als Koch.",
                     "als + métier, sans article."],
                ],
                conseil="Trois phrases suffisent : von Beruf, als, bei.",
            ),
        ],
        vocabulaire=[
            mot("der Beruf (die Berufe)", "le métier", "Was ist dein Beruf?",
                "Quel est ton métier ?"),
            mot("der Arbeitsplatz (die Arbeitsplätze)", "le poste de travail",
                "Mein Arbeitsplatz ist klein.", "Mon poste est petit."),
            mot("die Kollegen / der Kollege", "les collègues", "Meine Kollegen sind nett.",
                "Mes collègues sont gentils."),
            mot("der Chef / die Chefin", "le chef / la cheffe", "Der Chef ist streng.",
                "Le chef est sévère."),
            mot("die Firma (die Firmen)", "l'entreprise", "Die Firma ist groß.",
                "L'entreprise est grande."),
            mot("das Büro (die Büros)", "le bureau", "Das Büro ist offen.", "Le bureau est ouvert."),
            mot("die Besprechung (die Besprechungen)", "la réunion",
                "Die Besprechung ist um zehn.", "La réunion est à dix heures."),
            mot("die Aufgabe (die Aufgaben)", "la tâche", "Die Aufgabe ist klar.",
                "La tâche est claire."),
            mot("der Termin (die Termine)", "le rendez-vous", "Ich habe einen Termin.",
                "J'ai un rendez-vous."),
            mot("die Mitteilung (die Mitteilungen)", "le message, la communication",
                "Die Mitteilung ist kurz.", "Le message est court."),
            mot("helfen", "aider", "Können Sie mir helfen?", "Pouvez-vous m'aider ?"),
            mot("zeigen", "montrer", "Ich zeige Ihnen den Weg.", "Je vous montre le chemin."),
            mot("erklären", "expliquer", "Erklären Sie mir das.", "Expliquez-moi ça."),
            mot("antworten", "répondre", "Ich antworte ihm.", "Je lui réponds."),
            mot("zuständig sein für", "être responsable de",
                "Ich bin zuständig für die Lager.", "Je suis responsable des stocks."),
        ],
        dialogues=[
            dialogue(
                titre="Im Büro — eine Bitte",
                presentation="Un nouvel employé demande de l'aide à sa collègue.",
                situation="Un bureau ouvert, lundi matin.",
                lignes=[
                    ("Lena", "Hallo, ich bin Lena. Ich arbeite als Verkäuferin.",
                     "Bonjour, je suis Lena. Je travaille comme vendeuse."),
                    ("Marco", "Hallo, ich bin Marco. Ich bin zuständig für die Lager.",
                     "Bonjour, je suis Marco. Je suis responsable des stocks."),
                    ("Lena", "Kannst du mir zeigen, wo das Lager ist?",
                     "Peux-tu me montrer où est le stock ?"),
                    ("Marco", "Natürlich. Ich zeige dir den Weg.",
                     "Bien sûr. Je te montre le chemin."),
                    ("Lena", "Danke! Und wer ist der Chef?",
                     "Merci ! Et qui est le chef ?"),
                    ("Marco", "Das ist Frau Schneider. Ich gebe ihr die Mitteilung.",
                     "C'est Mme Schneider. Je lui donne le message."),
                ],
                explications=[
                    {"expression": "zuständig für", "sens": "responsable de",
                     "note": "zuständig sein für + accusatif."},
                    {"expression": "Ich zeige dir den Weg.",
                     "sens": "je te montre le chemin",
                     "note": "zeigen + datif + accusatif."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux après i, e.",
                     "exemples": ["ich", "Chef", "Mitteilung"]},
                ],
            ),
            dialogue(
                titre="Eine Gespräch am Arbeitsplatz",
                presentation="Marco présente son travail à un collègue.",
                situation="Pendant la pause.",
                lignes=[
                    ("Jonas", "Was machst du genau?", "Que fais-tu exactement ?"),
                    ("Marco", "Ich arbeite bei einer Firma und bin zuständig für die Bestellungen.",
                     "Je travaille dans une entreprise et je suis responsable des commandes."),
                    ("Jonas", "Können Sie mir das erklären?",
                     "Pouvez-vous me l'expliquer ?"),
                    ("Marco", "Klar. Ich gebe den Lieferanten die Bestellung.",
                     "Bien sûr. Je donne la commande aux fournisseurs."),
                    ("Jonas", "Und wer hilft Ihnen?",
                     "Et qui vous aide ?"),
                    ("Marco", "Meine Kollegen helfen mir. Wir arbeiten zusammen.",
                     "Mes collègues m'aident. Nous travaillons ensemble."),
                ],
                explications=[
                    {"expression": "Was machst du genau?",
                     "sens": "que fais-tu exactement ?",
                     "note": "genau pour préciser."},
                    {"expression": "Klar.", "sens": "bien sûr",
                     "note": "acceptation orale."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts ».", "exemples": ["zuständig", "Bestellung", "zeigen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "sch", "explication": "« ch » doux.", "exemples": ["Chef", "Schicht", "schreiben"]},
        ],
        erreurs=[
            ["Ich helfe er.", "Ich helfe ihm.", "datif : ihm."],
            ["Ich gebe sie das.", "Ich gebe ihr das.", "datif : ihr."],
        ],
        resume=(
            "Pronoms au datif : mir, dir, ihm, ihr, uns, euch, ihnen/Ihnen. "
            "Verbes à datif : helfen, geben, zeigen, erklären, antworten. "
            "Parler du métier : von Beruf, als, bei, zuständig für."
        ),
        essentiel=[
            "Datif : mir, dir, ihm, ihr, uns, euch, ihnen.",
            "helfen, geben, zeigen, erklären, antworten + datif.",
            "von Beruf / als / bei / zuständig für.",
            "Vocabulaire : der Beruf, der Arbeitsplatz, die Kollegen.",
        ],
        expressions=[
            "Kannst du mir helfen ? — Peux-tu m'aider ?",
            "Ich zeige Ihnen den Weg. — Je vous montre le chemin.",
            "Ich bin zuständig für … — Je suis responsable de …",
            "Was sind Sie von Beruf ? — Quelle est votre profession ?",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Höfliche Bitten — indirekte Fragen",
        titre_fr="Demandes polies — questions indirectes",
        objectifs=[
            "Poser une question indirecte (wo, ob, wie).",
            "Formuler une demande polie.",
            "Écrire une communication professionnelle courte.",
        ],
        intro=(
            "Au bureau, on ne demande pas sèchement : on dit « Pourriez-vous me "
            "dire où est la salle ? » au lieu de « Où est la salle ? ». La "
            "question indirecte en est l'outil, et la formule de politesse la "
            "rend naturelle."
        ),
        grammaire=[
            grammaire(
                titre="1. Les questions indirectes",
                texte=(
                    "La question indirecte suit une phrase principale et "
                    "s'introduit par **ob** (si) ou un mot interrogatif (**wo, "
                    "wie, wann, warum**). Le verbe conjugué est **à la fin** : "
                    "**Können Sie mir sagen, wo der Chef ist ?** (pourriez-vous "
                    "me dire où est le chef ?).\n\n"
                    "La principale est souvent polie : **Können Sie … ?**, **"
                    "Könnten Sie … ?**, **Würden Sie … ?**, **Ich möchte gern "
                    "wissen, …**"
                ),
                tableau={
                    "entetes": ["Type", "Exemple"],
                    "lignes": [
                        ["ob (si)", "Ich weiß nicht, ob er heute kommt."],
                        ["wo (où)", "Können Sie mir sagen, wo das Büro ist?"],
                        ["wie (comment)", "Ich frage mich, wie das Gerät funktioniert."],
                        ["wann (quand)", "Sagen Sie mir, wann die Besprechung beginnt."],
                        ["warum (pourquoi)", "Ich weiß nicht, warum er fehlt."],
                    ],
                },
                exemples=[
                    ["Können Sie mir sagen, wo die Toilette ist?",
                     "Pouvez-vous me dire où sont les toilettes ?", "wo + verbe à la fin"],
                    ["Ich weiß nicht, ob er heute arbeitet.",
                     "Je ne sais pas s'il travaille aujourd'hui.", "ob + verbe à la fin"],
                    ["Wissen Sie, wann die Besprechung beginnt?",
                     "Savez-vous quand commence la réunion ?", "wann"],
                    ["Könnten Sie mir erklären, wie das funktioniert?",
                     "Pourriez-vous m'expliquer comment ça marche ?", "wie"],
                    ["Ich möchte gern wissen, warum das so ist.",
                     "Je voudrais savoir pourquoi c'est ainsi.", "warum"],
                ],
                erreurs=[
                    ["Können Sie mir sagen, wo ist das Büro?",
                     "Können Sie mir sagen, wo das Büro ist?",
                     "question indirecte : verbe à la fin."],
                    ["Ich weiß nicht, ob er kommt heute.",
                     "Ich weiß nicht, ob er heute kommt.",
                     "ob + verbe à la fin."],
                ],
                comparaison=(
                    "En français, « pourriez-vous me dire où est le bureau ? » "
                    "garde l'inversion. L'allemand place le verbe à la fin de la "
                    "subordonnée."
                ),
                conseil="Question indirecte = mot interrogatif + sujet + verbe à la fin.",
            ),
            grammaire(
                titre="2. Les demandes polies",
                texte=(
                    "Trois niveaux : **Kannst du … ?** (entre collègues proches), "
                    "**Können Sie … ?** (poli), **Könnten Sie … ?** (très poli). "
                    "Pour adoucir : **bitte** (s'il vous plaît), **vielleicht** "
                    "(peut-être), **würde gern** (je voudrais). Pour remercier : "
                    "**Vielen Dank!**, **Das ist sehr nett von Ihnen.**"
                ),
                tableau={
                    "entetes": ["Niveau", "Formule"],
                    "lignes": [
                        ["proche", "Kannst du mir helfen?"],
                        ["poli", "Können Sie mir helfen?"],
                        ["très poli", "Könnten Sie mir bitte helfen?"],
                        ["vouloir", "Ich möchte gern wissen, wo …"],
                        ["remercier", "Vielen Dank! / Das ist sehr nett von Ihnen."],
                    ],
                },
                exemples=[
                    ["Könnten Sie mir bitte das Dokument geben?",
                     "Pourriez-vous me donner le document, s'il vous plaît ?",
                     "très poli"],
                    ["Kannst du mir helfen? Ich suche den Chef.",
                     "Peux-tu m'aider ? Je cherche le chef.", "proche"],
                    ["Ich möchte gern wissen, wann die Besprechung ist.",
                     "Je voudrais savoir quand est la réunion.", "möchte gern"],
                    ["Das ist sehr nett von Ihnen.", "C'est très gentil de votre part.",
                     "remerciement"],
                    ["Vielleicht können Sie mir das erklären.",
                     "Peut-être pouvez-vous me l'expliquer.", "adoucissement"],
                ],
                erreurs=[
                    ["Könnten Sie mir helfen, bitte?",
                     "Könnten Sie mir bitte helfen?",
                     "bitte se place avant l'infinitif, pas à la fin."],
                ],
                conseil="Können Sie ? + bitte + infinitif : la formule la plus utile.",
            ),
        ],
        vocabulaire=[
            mot("die Bitte (die Bitten)", "la demande", "Ich habe eine Bitte.",
                "J'ai une demande."),
            mot("die Frage (die Fragen)", "la question", "Ich habe eine Frage.",
                "J'ai une question."),
            mot("die Antwort (die Antworten)", "la réponse", "Die Antwort ist klar.",
                "La réponse est claire."),
            mot("das Dokument (die Dokumente)", "le document", "Das Dokument ist wichtig.",
                "Le document est important."),
            mot("die E-Mail (die E-Mails)", "l'e-mail", "Ich schreibe eine E-Mail.",
                "J'écris un e-mail."),
            mot("der Link (die Links)", "le lien", "Der Link ist hier.", "Le lien est ici."),
            mot("der Termin (die Termine)", "le rendez-vous", "Der Termin ist um zehn.",
                "Le rendez-vous est à dix."),
            mot("die Information (die Informationen)", "l'information",
                "Die Information ist kurz.", "L'information est courte."),
            mot("die Anweisung (die Anweisungen)", "la consigne",
                "Die Anweisung ist klar.", "La consigne est claire."),
            mot("bitten", "demander", "Ich bitte um Hilfe.", "Je demande de l'aide."),
            mot("erklären", "expliquer", "Erklären Sie mir das.", "Expliquez-moi ça."),
            mot("sagen", "dire", "Sagen Sie mir die Wahrheit.", "Dites-moi la vérité."),
            mot("wissen", "savoir", "Ich weiß es nicht.", "Je ne sais pas."),
            mot("fragen", "demander", "Ich frage den Chef.", "Je demande au chef."),
            mot("danken", "remercier", "Ich danke Ihnen.", "Je vous remercie."),
        ],
        dialogues=[
            dialogue(
                titre="Eine höfliche Bitte",
                presentation="Marco demande de l'aide à sa cheffe.",
                situation="Dans le bureau de Mme Schneider.",
                lignes=[
                    ("Marco", "Guten Morgen, Frau Schneider. Ich habe eine Bitte.",
                     "Bonjour, Mme Schneider. J'ai une demande."),
                    ("Frau Schneider", "Ja, bitte?", "Oui, je vous écoute ?"),
                    ("Marco", "Könnten Sie mir bitte zeigen, wie das neue Programm funktioniert?",
                     "Pourriez-vous me montrer comment fonctionne le nouveau programme ?"),
                    ("Frau Schneider", "Natürlich. Ich erkläre Ihnen das Schritt für Schritt.",
                     "Bien sûr. Je vous explique étape par étape."),
                    ("Marco", "Vielen Dank! Das ist sehr nett von Ihnen.",
                     "Merci beaucoup ! C'est très gentil de votre part."),
                    ("Frau Schneider", "Gern geschehen.", "Avec plaisir."),
                ],
                explications=[
                    {"expression": "Ich habe eine Bitte.",
                     "sens": "j'ai une demande",
                     "note": "pour introduire une demande."},
                    {"expression": "Schritt für Schritt",
                     "sens": "étape par étape",
                     "note": "pour expliquer calmement."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["Sie", "bitte", "viel"]},
                ],
            ),
            dialogue(
                titre="Eine E-Mail an einen Kollegen",
                presentation="Marco écrit à son collègue pour un rendez-vous.",
                situation="Au bureau, l'après-midi.",
                lignes=[
                    ("Marco (E-Mail)", "Lieber Jonas, können Sie mir bitte sagen, wann die Besprechung beginnt? Ich weiß nicht, wo der Raum ist. Könnten Sie mir das bitte erklären? Vielen Dank! Viele Grüße, Marco",
                     "Cher Jonas, pouvez-vous me dire quand commence la réunion ? Je ne sais pas où est la salle. Pourriez-vous me l'expliquer ? Merci ! Amitiés, Marco"),
                    ("Jonas (Antwort)", "Lieber Marco, die Besprechung beginnt um zehn. Der Raum ist im ersten Stock. Ich zeige dir den Weg. Viele Grüße, Jonas",
                     "Cher Marco, la réunion commence à dix heures. La salle est au premier étage. Je te montre le chemin. Amitiés, Jonas"),
                ],
                explications=[
                    {"expression": "Lieber Jonas,", "sens": "cher Jonas,",
                     "note": "formule d'appel dans un e-mail."},
                    {"expression": "Können Sie mir bitte sagen … ?",
                     "sens": "pouvez-vous me dire … ?",
                     "note": "question indirecte polie."},
                ],
                prononciation=[
                    {"son": "ß", "explication": "« s » long.", "exemples": ["Straße", "groß", "weiß"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ö", "explication": "eu fermé.", "exemples": ["könnten", "Bitte", "höflich"]},
        ],
        erreurs=[
            ["Können Sie mir sagen, wo ist das Büro?", "Können Sie mir sagen, wo das Büro ist?",
             "question indirecte : verbe à la fin."],
            ["Ich weiß nicht, ob er kommt heute.", "Ich weiß nicht, ob er heute kommt.",
             "ob + verbe à la fin."],
        ],
        resume=(
            "Question indirecte : mot interrogatif/ob + sujet + verbe à la fin. "
            "Demandes polies : Kannst du…, Können Sie…, Könnten Sie bitte…. "
            "Écrire un e-mail : Lieber/Liebe…, Vielen Dank, Viele Grüße."
        ),
        essentiel=[
            "ob / wo / wie / wann + verbe à la fin.",
            "Können Sie mir bitte … ?",
            "E-Mail : Lieber …, Vielen Dank, Viele Grüße.",
            "Vocabulaire : die Bitte, die Frage, die Anweisung.",
        ],
        expressions=[
            "Ich habe eine Bitte. — J'ai une demande.",
            "Können Sie mir bitte sagen, wo … ? — Pouvez-vous me dire où … ?",
            "Das ist sehr nett von Ihnen. — C'est très gentil de votre part.",
            "Gern geschehen. — Avec plaisir.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Ein Gerät erklären — wissen und dies-",
        titre_fr="Expliquer un appareil — wissen et dies-",
        objectifs=[
            "Employer le verbe wissen correctement.",
            "Employer le démonstratif dieser/diese/dieses.",
            "Expliquer le fonctionnement d'un appareil simplement.",
            "Comprendre des consignes professionnelles.",
        ],
        intro=(
            "Expliquer un appareil, c'est dire ce que l'on sait (**wissen**) et "
            "montrer **ceci** (**dieser Knopf, diese Taste, dieses Display**). Le "
            "verbe wissen est irrégulier au présent, et le démonstratif dies- "
            "décline comme der."
        ),
        grammaire=[
            grammaire(
                titre="1. Le verbe wissen",
                texte=(
                    "**wissen** (savoir) est irrégulier : **ich weiß, du weißt, er "
                    "weiß, wir wissen, ihr wisst, sie wissen**. Prétérit : **ich "
                    "wusste**. Attention à la prononciation de « weiß » (comme « "
                    "vace », pas « wiss »).\n\n"
                    "On emploie **wissen** pour un savoir acquis : **Ich weiß, "
                    "wie das funktioniert.** On emploie **kennen** pour une "
                    "connaissance de personne ou de lieu : **Ich kenne den Chef.**"
                ),
                tableau={
                    "entetes": ["Personne", "Présent", "Präteritum", "Exemple"],
                    "lignes": [
                        ["ich", "weiß", "wusste", "Ich weiß es."],
                        ["du", "weißt", "wusstest", "Weißt du das?"],
                        ["er/sie/es", "weiß", "wusste", "Er weiß den Weg."],
                        ["wir", "wissen", "wussten", "Wir wissen es nicht."],
                        ["ihr", "wisst", "wusstet", "Wisst ihr das?"],
                        ["sie", "wissen", "wussten", "Sie wissen es."],
                    ],
                },
                exemples=[
                    ["Ich weiß, wie das Gerät funktioniert.",
                     "Je sais comment l'appareil fonctionne.", "wissen + subordonnée"],
                    ["Weißt du, wo der Chef ist?",
                     "Sais-tu où est le chef ?", "question indirecte"],
                    ["Ich wusste nicht, dass er kommt.",
                     "Je ne savais pas qu'il vient.", "wusste"],
                    ["Ich kenne den Kollegen, aber ich weiß nicht, wie er heißt.",
                     "Je connais le collègue, mais je ne sais pas comment il s'appelle.",
                     "kennen vs wissen"],
                    ["Wir wissen die Antwort.", "Nous connaissons la réponse.",
                     "wissen + accusatif"],
                ],
                erreurs=[
                    ["Ich weiß wie das funktioniert.", "Ich weiß, wie das funktioniert.",
                     "une subordonnée en wie s'introduit par une virgule, sans ob."],
                    ["Ich kenne, wie das funktioniert.", "Ich weiß, wie das funktioniert.",
                     "pour un fonctionnement : wissen, pas kennen."],
                ],
                comparaison=(
                    "Le français a un seul verbe « savoir ». L'allemand distingue "
                    "wissen (un savoir) et kennen (une connaissance). C'est le "
                    "piège le plus fréquent."
                ),
                conseil="wissen = savoir quelque chose ; kennen = connaître quelqu'un/quelque chose.",
            ),
            grammaire(
                titre="2. Le démonstratif dieser / diese / dieses",
                texte=(
                    "**dieser** (ce…-ci) montre quelque chose de proche. Il se "
                    "décline comme l'article **der** : **dieser Knopf** (masc. "
                    "nom.), **diese Taste** (fém. nom.), **dieses Display** "
                    "(neutre nom.), **diesen Knopf** (masc. acc.), **diesem Knopf** "
                    "(masc. dat.)."
                ),
                tableau={
                    "entetes": ["Cas", "masc.", "fém.", "neutre"],
                    "lignes": [
                        ["Nominatif", "dieser", "diese", "dieses"],
                        ["Accusatif", "diesen", "diese", "dieses"],
                        ["Datif", "diesem", "dieser", "diesem"],
                    ],
                },
                exemples=[
                    ["Dieser Knopf ist rot.", "Ce bouton est rouge.", "nom. masc."],
                    ["Drücken Sie diese Taste.", "Appuyez sur cette touche.", "acc. fém."],
                    ["Dieses Display zeigt die Zeit.", "Cet écran montre l'heure.",
                     "nom. neutre"],
                    ["Mit diesem Knopf können Sie das ändern.",
                     "Avec ce bouton, vous pouvez changer ça.", "dat. masc."],
                    ["Diese Anweisung ist wichtig.", "Cette consigne est importante.",
                     "nom. fém."],
                ],
                erreurs=[
                    ["Drücken Sie diesen Taste.", "Drücken Sie diese Taste.",
                     "Taste est féminin : diese."],
                    ["Dieses Knopf", "Dieser Knopf", "Knopf est masculin : dieser."],
                ],
                conseil="dies- se décline comme der : cette, diese, dieses ; diesen, diese, dieses ; diesem, dieser, diesem.",
            ),
        ],
        vocabulaire=[
            mot("das Gerät (die Geräte)", "l'appareil", "Das Gerät ist neu.",
                "L'appareil est neuf."),
            mot("der Knopf (die Knöpfe)", "le bouton", "Der Knopf ist rot.",
                "Le bouton est rouge."),
            mot("die Taste (die Tasten)", "la touche", "Drücken Sie die Taste.",
                "Appuyez sur la touche."),
            mot("das Display (die Displays)", "l'écran", "Das Display ist hell.",
                "L'écran est lumineux."),
            mot("die Anleitung (die Anleitungen)", "le mode d'emploi",
                "Die Anleitung ist kurz.", "Le mode d'emploi est court."),
            mot("die Steckdose (die Steckdosen)", "la prise", "Die Steckdose ist frei.",
                "La prise est libre."),
            mot("das Kabel (die Kabel)", "le câble", "Das Kabel ist lang.",
                "Le câble est long."),
            mot("die Batterie (die Batterien)", "la batterie", "Die Batterie ist leer.",
                "La batterie est vide."),
            mot("die Anweisung (die Anweisungen)", "la consigne",
                "Die Anweisung ist klar.", "La consigne est claire."),
            mot("drücken", "appuyer", "Drücken Sie den Knopf.", "Appuyez sur le bouton."),
            mot("einschalten", "allumer", "Schalten Sie das Gerät ein.",
                "Allumez l'appareil."),
            mot("ausschalten", "éteindre", "Schalten Sie es aus.", "Éteignez-le."),
            mot("funktionieren", "fonctionner", "Das funktioniert nicht.",
                "Ça ne marche pas."),
            mot("erklären", "expliquer", "Ich erkläre Ihnen das.",
                "Je vous explique ça."),
            mot("wissen", "savoir", "Ich weiß es nicht.", "Je ne sais pas."),
        ],
        dialogues=[
            dialogue(
                titre="Ein neues Gerät erklären",
                presentation="Lena montre à Marco comment fonctionne la nouvelle machine.",
                situation="Dans l'atelier, lundi matin.",
                lignes=[
                    ("Lena", "Ich erkläre dir das neue Gerät. Weißt du, wie man es einschaltet?",
                     "Je t'explique le nouvel appareil. Sais-tu comment l'allumer ?"),
                    ("Marco", "Nein, ich weiß es nicht. Zeig mir bitte den Knopf.",
                     "Non, je ne sais pas. Montre-moi le bouton, s'il te plaît."),
                    ("Lena", "Dieser Knopf hier. Du drückst ihn, und das Display leuchtet.",
                     "Ce bouton-là. Tu appuies dessus, et l'écran s'allume."),
                    ("Marco", "Verstehe. Und was macht diese Taste?",
                     "Je comprends. Et que fait cette touche ?"),
                    ("Lena", "Mit dieser Taste können Sie das Programm ändern.",
                     "Avec cette touche, vous pouvez changer le programme."),
                    ("Marco", "Danke! Jetzt weiß ich, wie es funktioniert.",
                     "Merci ! Maintenant je sais comment ça marche."),
                ],
                explications=[
                    {"expression": "Zeig mir bitte den Knopf.",
                     "sens": "montre-moi le bouton",
                     "note": "zeigen + datif + accusatif."},
                    {"expression": "Mit dieser Taste", "sens": "avec cette touche",
                     "note": "datif : dieser Taste."},
                ],
                prononciation=[
                    {"son": "kn", "explication": "« kn » se prononce bien, le k s'entend.",
                     "exemples": ["Knopf", "kennen", "Knie"]},
                ],
            ),
            dialogue(
                titre="Eine Anweisung verstehen",
                presentation="Marco lit une consigne à voix haute et demande confirmation.",
                situation="À l'atelier, un après-midi.",
                lignes=[
                    ("Marco", "Die Anweisung sagt: « Schalten Sie das Gerät aus, bevor Sie das Kabel ziehen. »",
                     "La consigne dit : « Éteignez l'appareil avant de tirer le câble. »"),
                    ("Lena", "Weißt du, warum das so ist?",
                     "Sais-tu pourquoi c'est ainsi ?"),
                    ("Marco", "Ich glaube, das ist sicherer. Diese Anweisung ist wichtig.",
                     "Je crois que c'est plus sûr. Cette consigne est importante."),
                    ("Lena", "Richtig. Wir sollten immer die Anleitung lesen.",
                     "Exact. Nous devrions toujours lire le mode d'emploi."),
                    ("Marco", "Ich wusste nicht, dass das so wichtig ist.",
                     "Je ne savais pas que c'était si important."),
                ],
                explications=[
                    {"expression": "bevor Sie … ziehen", "sens": "avant de tirer",
                     "note": "bevor + verbe à la fin."},
                    {"expression": "Das ist sicherer.", "sens": "c'est plus sûr",
                     "note": "comparatif : sicherer."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "seit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ei", "explication": "« aille ».", "exemples": ["einschalten", "Zeit", "Beispiel"]},
        ],
        erreurs=[
            ["Ich kenne, wie das funktioniert.", "Ich weiß, wie das funktioniert.",
             "wissen, pas kennen."],
            ["Drücken Sie diesen Taste.", "Drücken Sie diese Taste.", "Taste est féminin."],
        ],
        resume=(
            "**wissen** (je sais) vs **kennen** (je connais). Le démonstratif "
            "dies- se décline comme der : dieser/diese/dieses. Expliquer un "
            "appareil : der Knopf, die Taste, das Display, einschalten, "
            "ausschalten, funktionieren."
        ),
        essentiel=[
            "wissen : ich weiß, du weißt, er weiß, wir wissen.",
            "kennen = connaître ; wissen = savoir.",
            "dieser / diese / dieses ; diesen / diese / dieses.",
            "Vocabulaire : das Gerät, der Knopf, die Taste, das Display.",
        ],
        expressions=[
            "Ich weiß, wie das funktioniert. — Je sais comment ça marche.",
            "Drücken Sie diesen Knopf. — Appuyez sur ce bouton.",
            "Diese Anweisung ist wichtig. — Cette consigne est importante.",
            "Das ist sicherer. — C'est plus sûr.",
        ],
    ),
]

EXERCICES = [
    exercice("u05-l01-ex01", "u05", "u05-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Beruf", "le métier"], ["der Arbeitsplatz", "le poste de travail"],
                 ["die Kollegen", "les collègues"], ["der Chef", "le chef"],
                 ["die Firma", "l'entreprise"], ["das Büro", "le bureau"],
                 ["die Besprechung", "la réunion"], ["die Aufgabe", "la tâche"],
                 ["der Termin", "le rendez-vous"], ["die Mitteilung", "le message"],
             ], "Vérifiez l'article.")]),
    exercice("u05-l01-ex02", "u05", "u05-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["aider", "helfen"], ["montrer", "zeigen"], ["expliquer", "erklären"],
                 ["répondre", "antworten"], ["demander", "fragen"],
                 ["remercier", "danken"], ["le document", "das Dokument"],
                 ["le lien", "der Link"], ["la consigne", "die Anweisung"],
                 ["l'information", "die Information"],
             ], "Pensez à l'article.")]),
    exercice("u05-l01-ex03", "u05", "u05-l01", "articles-pluriels",
             "Choisissez le pronom datif correct.",
             [qcm("Können Sie ___ helfen? (ich)",
                  ["mir", "mich", "ich"], 0, "helfen + datif : mir."),
              qcm("Ich gebe ___ das Dokument. (er)",
                  ["ihm", "ihn", "er"], 0, "geben + datif : ihm."),
              qcm("Ich zeige ___ den Weg. (ihr)",
                  ["euch", "euch", "ihr"], 0, "zeigen + datif : euch."),
              qcm("Wir danken ___. (sie, pluriel)",
                  ["ihnen", "ihr", "sie"], 0, "datif pluriel : ihnen."),
              qcm("Ich schreibe ___ eine E-Mail. (Sie, poli)",
                  ["Ihnen", "Sie", "Ihr"], 0, "poli : Ihnen.")]),
    exercice("u05-l01-ex04", "u05", "u05-l01", "conjugaison",
             "Mettez wissen au présent ou au prétérit.",
             [completion("Ich ___ es nicht. (wissen)",
                         ["weiß"], "ich weiß."),
              completion("___ du das? (wissen)",
                         ["Weißt"], "du weißt."),
              completion("Er ___ den Chef. (kennen)",
                         ["kennt"], "kennen, présent."),
              completion("Ich ___ es nicht. (wissen, prétérit)",
                         ["wusste"], "wusste."),
              completion("Wir ___ es. (wissen)",
                         ["wissen"], "wir wissen.")]),
    exercice("u05-l02-ex01", "u05", "u05-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Können Sie mir sagen, wo ___? (das Büro ist)",
                  ["das Büro ist", "ist das Büro", "das Büro"], 0,
                  "question indirecte : verbe à la fin."),
              qcm("Ich weiß nicht, ob er ___ kommt. (heute)",
                  ["heute", "kommt heute", "heute kommt"], 2,
                  "ob + verbe à la fin."),
              qcm("___ du, wie das funktioniert? (wissen)",
                  ["Weißt", "Kennst", "Weiß"], 0, "savoir un fonctionnement : wissen."),
              qcm("Ich kenne den Chef, aber ich ___ nicht, wie er heißt. (wissen)",
                  ["weiß", "kenne", "kann"], 0, "wissen."),
              qcm("Diese Anweisung ist ___. (wichtig)",
                  ["wichtig", "wichtiger", "am wichtigsten"], 0, "adjectif attribut.")]),
    exercice("u05-l02-ex02", "u05", "u05-l02", "completion",
             "Complétez avec dies- ou le datif.",
             [completion("___ Knopf ist rot. (dieser)",
                         ["Dieser"], "nom. masc."),
              completion("Drücken Sie ___ Taste. (diese)",
                         ["diese"], "acc. fém."),
              completion("Mit ___ Knopf können Sie das ändern. (diesem)",
                         ["diesem"], "dat. masc."),
              completion("Ich helfe ___ gerne. (du)",
                         ["dir"], "datif : dir.")]),
    exercice("u05-l02-ex03", "u05", "u05-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / helfe / ihm", ["Ich helfe ihm."], "datif."),
              ordre("können / Sie / mir / sagen / wo / das Büro / ist",
                    ["Können Sie mir sagen, wo das Büro ist?"],
                    "question indirecte."),
              ordre("ich / weiß / nicht / ob / er / heute / kommt",
                    ["Ich weiß nicht, ob er heute kommt."], "ob + verbe à la fin."),
              ordre("dieser / Knopf / ist / rot",
                    ["Dieser Knopf ist rot."], "démonstratif.")]),
    exercice("u05-l02-ex04", "u05", "u05-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Kannst du mir helfen?",
                         ["Peux-tu m'aider ?"], "helfen + datif."),
              traduction("Ich zeige Ihnen den Weg.",
                         ["Je vous montre le chemin."], "zeigen + datif."),
              traduction("Ich weiß, wie das Gerät funktioniert.",
                         ["Je sais comment fonctionne l'appareil."], "wissen.")]),
    exercice("u05-l02-ex05", "u05", "u05-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je peux vous aider ?",
                         ["Kann ich Ihnen helfen?", "Kann ich Ihnen helfen"],
                         "helfen + datif."),
              traduction("Pouvez-vous me dire où est la salle ?",
                         ["Können Sie mir sagen, wo der Saal ist?",
                          "Können Sie mir sagen, wo der Saal ist"],
                         "question indirecte."),
              traduction("Je sais comment ça marche.",
                         ["Ich weiß, wie das funktioniert.",
                          "Ich weiß, wie das funktioniert"], "wissen.")]),
    exercice("u05-l02-ex06", "u05", "u05-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich arbeite als Verkäuferin. Ich bin zuständig für die Lager. Meine Kollegen helfen mir. » — Que fait la personne ?",
                  ["Vendeuse", "Cuisinière", "Infirmière"], 0, "Verkäuferin."),
              qcm("De quoi est-elle responsable ?",
                  ["Des stocks", "Des commandes", "Des clients"], 0, "die Lager."),
              qcm("Qui l'aide ?",
                  ["Ses collègues", "Son chef", "Sa famille"], 0, "Kollegen.")]),
    exercice("u05-l02-ex07", "u05", "u05-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Kannst du mir helfen? »",
                     ["Kannst du mir helfen?", "Kannst du mir helfen"], "datif."),
              dictee("Écoute : « Ich weiß, wie das funktioniert. »",
                     ["Ich weiß, wie das funktioniert.",
                      "Ich weiß, wie das funktioniert"], "wissen."),
              dictee("Écoute : « Drücken Sie diesen Knopf. »",
                     ["Drücken Sie diesen Knopf.", "Drücken Sie diesen Knopf"],
                     "diesen, acc. masc.")]),
    exercice("u05-l03-ex01", "u05", "u05-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Können Sie ___ bitte helfen? (mir)",
                         ["mir"], "datif."),
              completion("Ich weiß nicht, wo ___ ist. (das Büro)",
                         ["das Büro"], "question indirecte."),
              completion("___ Knopf ist rot. (dieser)",
                         ["Dieser"], "démonstratif."),
              completion("Ich ___ es nicht. (wissen)",
                         ["weiß"], "wissen.")]),
    exercice("u05-l03-ex02", "u05", "u05-l03", "expression-ecrite",
             "Écrivez un e-mail professionnel pour demander un rendez-vous.",
             [production("Écrivez un e-mail à un collègue pour demander un rendez-vous.",
                         "Lieber …, können Sie mir bitte sagen, wann … ? Ich möchte gern … . Vielen Dank! Viele Grüße, …",
                         ["können sie mir bitte sagen", "wann", "vielen dank", "viele grüße"],
                         "Utilisez la question indirecte.",
                         "Relisez : verbe à la fin.")]),
    exercice("u05-l03-ex03", "u05", "u05-l03", "expression-orale",
             "Préparez une présentation orale de votre poste.",
             [production("Présentez votre poste : métier, employeur, tâches.",
                         "Ich arbeite als … . Ich arbeite bei … . Ich bin zuständig für … .",
                         ["ich arbeite als", "ich arbeite bei", "zuständig für"],
                         "Utilisez von Beruf / als / bei.",
                         "Parlez lentement.")]),
    exercice("u05-l03-ex04", "u05", "u05-l03", "mise-en-situation",
             "Mise en situation : expliquer un appareil à un collègue.",
             [production("Expliquez à un collègue comment allumer un appareil (3 étapes).",
                         "Zuerst … . Dann … . Diesen Knopf drücken. Das Display leuchtet.",
                         ["zuerst", "dann", "diesen knopf", "display"],
                         "Utilisez dies- et l'impératif.",
                         "Jouez la scène.")]),
    exercice("u05-l03-ex05", "u05", "u05-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 5.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich helfe ihm.", "Ich helfe er.", "Ich helfe ihn."], 0, "datif : ihm."),
              qcm("« Können Sie mir sagen, wo das Büro ist ? » — la question est :",
                  ["indirecte", "directe", "négative"], 0, "indirecte."),
              completion("Ich weiß, wie das ___ funktioniert. (Gerät)",
                         ["Gerät"], "das Gerät."),
              traduction("Je connais le chef.",
                         ["Ich kenne den Chef.", "Ich kenne den Chef"], "kennen."),
              qcm("« Dieser Knopf » est :",
                  ["masculin nominatif", "féminin accusatif", "neutre datif"], 0,
                  "dieser = masc. nom.")]),
]

MODULE = [module(
    cle=CLE, numero=5, genre="unite",
    titre_de="Am Arbeitsplatz", titre_fr="Au travail",
    resume_fr=(
        "Parler des professions, avoir une conversation au travail, faire des "
        "demandes polies et expliquer un appareil. Grammaire : questions "
        "indirectes, le verbe wissen, pronoms au datif, démonstratif dies-."
    ),
    objectifs=[
        "Parler des professions et décrire un poste.",
        "Avoir une conversation au travail.",
        "Faire des demandes polies et écrire une communication professionnelle.",
        "Expliquer le fonctionnement d'un appareil et comprendre des consignes.",
        "Demander de l'aide à un collègue.",
    ],
    grammaire=("indirekte Fragen\ndas Verb wissen\nPersonalpronomen im Dativ\nDemonstrativartikel dies-"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="5",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 5 — Am Arbeitsplatz",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Kannst du mir helfen? »",
                    ["Kannst du mir helfen?", "Kannst du mir helfen"], "datif."),
             dictee("Écoute : « Ich weiß, wie das funktioniert. »",
                    ["Ich weiß, wie das funktioniert.",
                     "Ich weiß, wie das funktioniert"], "wissen."),
             qcm("Écoute : que signifie « diese Taste » ?",
                 ["cette touche", "ce bouton", "cet écran"], 0, "diese Taste."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich arbeite als Verkäuferin und bin zuständig für die Lager. » — Quel est son métier ?",
                 ["Vendeuse", "Cuisinière", "Secrétaire"], 0, "Verkäuferin."),
             qcm("Que signifie « zuständig für » ?",
                 ["responsable de", "à côté de", "avant"], 0, "responsable de."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez un e-mail pour demander un rendez-vous et donner vos disponibilités.",
                       "Lieber …, können Sie mir bitte sagen, wann … ? Vielen Dank! Viele Grüße, …",
                       ["können sie mir bitte sagen", "wann", "vielen dank"],
                       "Utilisez la question indirecte.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Décrivez votre poste et demandez de l'aide poliment.",
                       "Ich arbeite als … . Können Sie mir bitte helfen?",
                       ["ich arbeite als", "können sie mir bitte helfen"],
                       "Utilisez le datif.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
