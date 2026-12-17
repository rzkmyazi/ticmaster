# -*- coding: utf-8 -*-
"""Unité 8 — NEUE CHANCEN (Nouvelles opportunités).

Thème du manuel : nouvelles opportunités et formation continue.
Objectifs : parler de ses objectifs · s'informer sur les possibilités de
formation · s'inscrire à une formation · comprendre une annonce de cours ·
rédiger un message pour s'inscrire · expliquer ses motivations · parler de ses
projets d'apprentissage.

Grammaire du sommaire : Nebensätze mit damit · Verben mit Präpositionen, Teil 1
(sich informieren über, sich interessieren für, teilnehmen an …).

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u08"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Weiterbildung — Ziele und Kurse",
        titre_fr="Formation continue — objectifs et cours",
        objectifs=[
            "Parler de ses objectifs avec damit.",
            "Comprendre une annonce de cours.",
            "Dire pourquoi on veut se former.",
        ],
        intro=(
            "En Allemagne, la formation continue est très présente : **die "
            "Weiterbildung**, **der Kurs**, **das Berufsförderungsgesetz**. Pour "
            "dire « je veux me former **afin de** trouver un emploi », on "
            "emploie **damit** : **Ich mache einen Kurs, damit ich eine Arbeit "
            "finde.**"
        ),
        grammaire=[
            grammaire(
                titre="1. Le Nebensatz mit damit : le but",
                texte=(
                    "**damit** introduit une proposition de but. Le verbe conjugué "
                    "est **à la fin** : **Ich lerne Deutsch, damit ich in "
                    "Deutschland arbeiten kann.** (j'apprends l'allemand afin de "
                    "pouvoir travailler en Allemagne).\n\n"
                    "La proposition principale exprime l'action, la subordonnée "
                    "l'objectif. On ne peut pas inverser : *damit* ne s'emploie "
                    "pas en tête de phrase."
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["action", "Ich mache einen Kurs,"],
                        ["but", "damit ich eine Ausbildung beginnen kann."],
                        ["verbe", "à la fin de la subordonnée"],
                    ],
                },
                exemples=[
                    ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                     "J'apprends l'allemand afin de trouver un travail.",
                     "but + verbe à la fin"],
                    ["Ich mache einen Kurs, damit ich mich weiterbilde.",
                     "Je suis un cours afin de me former.", "weiterbilden"],
                    ["Wir üben, damit wir die Prüfung bestehen.",
                     "Nous nous entraînons afin de réussir l'examen.", "bestehen"],
                    ["Er liest viel, damit er informiert ist.",
                     "Il lit beaucoup afin d'être informé.", "informiert sein"],
                    ["Sie schreibt die Nachricht, damit sie sich anmelden kann.",
                     "Elle écrit le message afin de pouvoir s'inscrire.",
                     "sich anmelden"],
                ],
                erreurs=[
                    ["Ich lerne Deutsch, damit ich finde eine Arbeit.",
                     "Ich lerne Deutsch, damit ich eine Arbeit finde.",
                     "verbe à la fin après damit."],
                    ["Damit ich eine Arbeit finde, lerne ich Deutsch.",
                     "Ich lerne Deutsch, damit ich eine Arbeit finde.",
                     "damit ne s'emploie pas en tête de phrase (aufgrund de la place du verbe)."],
                ],
                comparaison=(
                    "En français, « pour que » introduit souvent un subjonctif. En "
                    "allemand, damit + indicatif, avec le verbe à la fin."
                ),
                conseil="Action + virgule + damit + sujet + … + verbe à la fin.",
            ),
            grammaire(
                titre="2. Comprendre une annonce de cours",
                texte=(
                    "Annonce : **Kursangebot** (offre de cours), **Anmeldung** "
                    "(inscription), **Teilnahmegebühr** (frais de participation), "
                    "**Zielgruppe** (public visé), **Voraussetzung** (condition "
                    "préalable), **Anmeldefrist** (date limite). Verbes : **sich "
                    "anmelden** (s'inscrire), **teilnehmen** (participer), "
                    "**absolvieren** (suivre avec succès)."
                ),
                tableau={
                    "entetes": ["Allemand", "Français"],
                    "lignes": [
                        ["das Kursangebot", "l'offre de cours"],
                        ["die Anmeldung", "l'inscription"],
                        ["die Teilnahmegebühr", "les frais de participation"],
                        ["die Zielgruppe", "le public visé"],
                        ["die Voraussetzung", "la condition préalable"],
                        ["die Anmeldefrist", "la date limite"],
                    ],
                },
                exemples=[
                    ["Das Kursangebot ist im Internet.",
                     "L'offre de cours est sur internet.", "Kursangebot"],
                    ["Die Anmeldung ist bis Freitag möglich.",
                     "L'inscription est possible jusqu'à vendredi.", "Anmeldung"],
                    ["Die Teilnahmegebühr beträgt 50 Euro.",
                     "Les frais de participation sont de 50 euros.", "betragen"],
                    ["Die Zielgruppe sind Erwachsene.",
                     "Le public visé est les adultes.", "Zielgruppe"],
                    ["Die Anmeldefrist ist am 30. Juni.",
                     "La date limite est le 30 juin.", "Anmeldefrist"],
                ],
                erreurs=[
                    ["Ich melde mich an für den Kurs.", "Ich melde mich für den Kurs an.",
                     "séparable : an à la fin."],
                ],
                conseil="Cinq mots-clés : Angebot, Anmeldung, Gebühr, Zielgruppe, Frist.",
            ),
        ],
        vocabulaire=[
            mot("die Weiterbildung (die Weiterbildungen)", "la formation continue",
                "Die Weiterbildung ist wichtig.", "La formation continue est importante."),
            mot("der Kurs (die Kurse)", "le cours", "Der Kurs ist neu.", "Le cours est nouveau."),
            mot("die Anmeldung (die Anmeldungen)", "l'inscription",
                "Die Anmeldung ist offen.", "L'inscription est ouverte."),
            mot("die Teilnahmegebühr (die Teilnahmegebühren)", "les frais de participation",
                "Die Gebühr ist 50 Euro.", "Les frais sont de 50 euros."),
            mot("die Zielgruppe (die Zielgruppen)", "le public visé",
                "Die Zielgruppe sind Erwachsene.", "Le public visé est les adultes."),
            mot("die Voraussetzung (die Voraussetzungen)", "la condition préalable",
                "Die Voraussetzung ist B1.", "La condition est le B1."),
            mot("das Angebot (die Angebote)", "l'offre", "Das Angebot ist groß.",
                "L'offre est grande."),
            mot("das Zertifikat (die Zertifikate)", "le certificat",
                "Das Zertifikat ist am Ende.", "Le certificat est à la fin."),
            mot("der Lehrplan (die Lehrpläne)", "le programme", "Der Lehrplan ist klar.",
                "Le programme est clair."),
            mot("die Stunde (die Stunden)", "l'heure de cours", "Die Stunde dauert 45 Minuten.",
                "L'heure dure 45 minutes."),
            mot("sich anmelden", "s'inscrire", "Ich melde mich an.", "Je m'inscris."),
            mot("teilnehmen an + Dativ", "participer à", "Ich nehme am Kurs teil.",
                "Je participe au cours."),
            mot("absolvieren", "suivre (avec succès)", "Er absolviert den Kurs.",
                "Il suit le cours."),
            mot("finanzieren", "financer", "Der Staat finanziert die Ausbildung.",
                "L'État finance la formation."),
            mot("informieren über + Akkusativ", "s'informer sur",
                "Ich informiere mich über den Kurs.", "Je m'informe sur le cours."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Kursangebot lesen",
                presentation="Amina lit une annonce de cours à Leila.",
                situation="Dans un centre de formation, un lundi.",
                lignes=[
                    ("Amina", "Hier ist ein Kursangebot: Deutsch B1, ab September, 20 Wochen.",
                     "Voici une offre de cours : allemand B1, à partir de septembre, 20 semaines."),
                    ("Leila", "Was kostet die Teilnahme?",
                     "Combien coûte la participation ?"),
                    ("Amina", "Die Teilnahmegebühr beträgt 120 Euro.",
                     "Les frais de participation sont de 120 euros."),
                    ("Leila", "Was ist die Voraussetzung?",
                     "Quelle est la condition préalable ?"),
                    ("Amina", "Man braucht das Zertifikat A2.",
                     "Il faut le certificat A2."),
                    ("Leila", "Ich interessiere mich für den Kurs, damit ich B1 lerne.",
                     "Le cours m'intéresse, afin que j'apprenne le B1."),
                ],
                explications=[
                    {"expression": "ab September", "sens": "à partir de septembre",
                     "note": "ab + point de départ."},
                    {"expression": "Man braucht …", "sens": "il faut…",
                     "note": "man = on."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Sich informieren",
                presentation="Jonas demande des informations sur une formation.",
                situation="Au téléphone avec un centre de formation.",
                lignes=[
                    ("Jonas", "Guten Tag, ich interessiere mich für Ihren Kurs. Können Sie mir sagen, wann er beginnt?",
                     "Bonjour, votre cours m'intéresse. Pouvez-vous me dire quand il commence ?"),
                    ("Frau Klein", "Guten Tag. Der Kurs beginnt am 1. Oktober.",
                     "Bonjour. Le cours commence le 1er octobre."),
                    ("Jonas", "Und was sind die Voraussetzungen?",
                     "Et quelles sont les conditions préalables ?"),
                    ("Frau Klein", "Sie brauchen das Zertifikat A2.",
                     "Vous avez besoin du certificat A2."),
                    ("Jonas", "Verstehe. Ich melde mich gern an.",
                     "Je comprends. Je m'inscris volontiers."),
                ],
                explications=[
                    {"expression": "ich interessiere mich für …",
                     "sens": "je m'intéresse à…",
                     "note": "sich interessieren für + accusatif."},
                    {"expression": "Sie brauchen …", "sens": "vous avez besoin de…",
                     "note": "brauchen + accusatif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
        ],
        erreurs=[
            ["Ich lerne Deutsch, damit ich finde eine Arbeit.",
             "Ich lerne Deutsch, damit ich eine Arbeit finde.", "verbe à la fin."],
            ["Ich melde mich an für den Kurs.", "Ich melde mich für den Kurs an.",
             "séparable."],
        ],
        resume=(
            "**damit** exprime le but, verbe à la fin. Annonce de cours : "
            "Kursangebot, Anmeldung, Teilnahmegebühr, Zielgruppe, Voraussetzung, "
            "Anmeldefrist. Verbes : sich anmelden, teilnehmen an (+datif), "
            "sich interessieren für (+accusatif)."
        ),
        essentiel=[
            "damit + verbe à la fin.",
            "Vocabulaire d'une annonce : Angebot, Anmeldung, Gebühr, Zielgruppe.",
            "sich interessieren für + accusatif ; teilnehmen an + datif.",
            "sich anmelden (séparable).",
        ],
        expressions=[
            "Ich lerne Deutsch, damit ich … — J'apprends l'allemand afin de …",
            "Ich interessiere mich für … — Je m'intéresse à …",
            "Ich nehme am Kurs teil. — Je participe au cours.",
            "Ich melde mich an. — Je m'inscris.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Sich für einen Kurs anmelden",
        titre_fr="S'inscrire à un cours",
        objectifs=[
            "Rédiger un message d'inscription.",
            "Employer les verbes à préposition (Teil 1).",
            "Expliquer ses motivations.",
        ],
        intro=(
            "S'inscrire, c'est écrire un message court et clair : qui l'on est, "
            "le cours choisi, ses motivations. Quelques verbes à préposition "
            "reviennent toujours : **sich informieren über**, **sich interessieren "
            "für**, **teilnehmen an**."
        ),
        grammaire=[
            grammaire(
                titre="1. Verbes à préposition, Teil 1",
                texte=(
                    "Certains verbes exigent une préposition fixe, puis un cas : "
                    "**sich informieren über** + **accusatif** (s'informer sur), "
                    "**sich interessieren für** + **accusatif** (s'intéresser à), "
                    "**teilnehmen an** + **datif** (participer à). L'emploi est "
                    "fixe : il faut l'apprendre avec le verbe.\n\n"
                    "Autres verbes utiles : **sprechen über** (+acc.), **denken "
                    "an** (+acc.), **warten auf** (+acc.)."
                ),
                tableau={
                    "entetes": ["Verbe", "Préposition", "Cas", "Exemple"],
                    "lignes": [
                        ["sich informieren", "über", "accusatif",
                         "Ich informiere mich über den Kurs."],
                        ["sich interessieren", "für", "accusativ",
                         "Ich interessiere mich für Deutsch."],
                        ["teilnehmen", "an", "datif",
                         "Ich nehme am Kurs teil."],
                        ["sprechen", "über", "accusativ",
                         "Wir sprechen über die Ausbildung."],
                        ["warten", "auf", "accusativ",
                         "Ich warte auf die Antwort."],
                    ],
                },
                exemples=[
                    ["Ich informiere mich über das Kursangebot.",
                     "Je m'informe sur l'offre de cours.", "über + accusatif"],
                    ["Er interessiert sich für Mathematik.",
                     "Il s'intéresse aux maths.", "für + accusatif"],
                    ["Sie nimmt an der Prüfung teil.",
                     "Elle participe à l'examen.", "an + datif"],
                    ["Wir sprechen über die Finanzierung.",
                     "Nous parlons du financement.", "über"],
                    ["Ich warte auf die Zusage.", "J'attends la réponse positive.",
                     "warten auf"],
                ],
                erreurs=[
                    ["Ich interessiere mich an Deutsch.", "Ich interessiere mich für Deutsch.",
                     "für, pas an."],
                    ["Ich nehme über den Kurs teil.", "Ich nehme an dem Kurs teil.",
                     "an + datif."],
                ],
                comparaison=(
                    "En français, « s'intéresser à » se construit avec « à ». "
                    "L'allemand utilise für (+accusatif). Il n'y a pas de "
                    "correspondance systématique : il faut apprendre la paire."
                ),
                conseil="Apprenez toujours le verbe avec sa préposition et son cas.",
            ),
            grammaire(
                titre="2. Expliquer ses motivations",
                texte=(
                    "Pour expliquer : **Mein Ziel ist, … zu …**, **Ich möchte …, "
                    "weil …**, **Ich habe mich für diesen Kurs entschieden, weil "
                    "…**, **Das Wichtigste ist, …**. Le verbe **sich entscheiden "
                    "für** (+accusatif) signifie « choisir »."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["objectif", "Mein Ziel ist, B1 zu machen."],
                        ["cause", "Ich mache den Kurs, weil …"],
                        ["choix", "Ich habe mich für den Kurs entschieden."],
                        ["important", "Das Wichtigste ist, regelmäßig zu üben."],
                    ],
                },
                exemples=[
                    ["Ich habe mich für diesen Kurs entschieden, weil er abends ist.",
                     "J'ai choisi ce cours parce qu'il est le soir.", "sich entscheiden für"],
                    ["Mein Ziel ist, in einem Betrieb zu arbeiten.",
                     "Mon objectif est de travailler dans une entreprise.", "objectif"],
                    ["Das Wichtigste ist, nicht aufzugeben.",
                     "Le plus important, c'est de ne pas abandonner.", "aufgeben"],
                    ["Ich möchte mich weiterbilden, weil ich mehr Chancen haben will.",
                     "Je veux me former parce que je veux avoir plus de chances.",
                     "weil + verbe à la fin"],
                    ["Ich bin sehr motiviert.", "Je suis très motivé.", "motiviert"],
                ],
                erreurs=[
                    ["Ich habe mich entschieden für den Kurs.", "Ich habe mich für den Kurs entschieden.",
                     "für + accusatif."],
                ],
                conseil="Motivation = objectif + cause : Mein Ziel ist…, weil…",
            ),
        ],
        vocabulaire=[
            mot("die Motivation (die Motivationen)", "la motivation",
                "Meine Motivation ist groß.", "Ma motivation est grande."),
            mot("die Chance (die Chancen)", "la chance, l'opportunité",
                "Ich habe eine Chance.", "J'ai une chance."),
            mot("das Ziel (die Ziele)", "l'objectif", "Mein Ziel ist klar.",
                "Mon objectif est clair."),
            mot("der Erfolg (die Erfolge)", "le succès", "Der Erfolg ist da.",
                "Le succès est là."),
            mot("die Ausbildung (die Ausbildungen)", "la formation",
                "Die Ausbildung dauert drei Jahre.", "La formation dure trois ans."),
            mot("der Abschluss (die Abschlüsse)", "le diplôme",
                "Der Abschluss ist am Ende.", "Le diplôme est à la fin."),
            mot("der Beruf (die Berufe)", "le métier", "Mein Beruf ist Koch.",
                "Mon métier est cuisinier."),
            mot("die Stelle (die Stellen)", "l'emploi", "Ich suche eine Stelle.",
                "Je cherche un emploi."),
            mot("der Verdienst (die Verdienste)", "le salaire",
                "Der Verdienst ist gut.", "Le salaire est bon."),
            mot("die Finanzierung (die Finanzierungen)", "le financement",
                "Die Finanzierung ist gesichert.", "Le financement est assuré."),
            mot("entscheiden", "décider", "Ich entscheide mich.", "Je décide."),
            mot("aufgeben", "abandonner", "Gib nicht auf!", "N'abandonne pas !"),
            mot("abschließen", "terminer", "Ich schließe die Ausbildung ab.",
                "Je termine la formation."),
            mot("erreichen", "atteindre", "Ich erreiche mein Ziel.", "J'atteins mon objectif."),
            mot("fördern", "favoriser, financer", "Der Staat fördert den Kurs.",
                "L'État finance le cours."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Anmeldung schreiben",
                presentation="Amina écrit un message pour s'inscrire à un cours.",
                situation="Un soir, à la maison.",
                lignes=[
                    ("Amina (Nachricht)", "Sehr geehrte Frau Klein, ich interessiere mich für den Deutschkurs B1 und möchte mich anmelden.",
                     "Chère Mme Klein, le cours d'allemand B1 m'intéresse et je voudrais m'inscrire."),
                    ("Frau Klein (Antwort)", "Sehr geehrte Frau Rasoanaivo, gerne. Bitte schreiben Sie mir, wann Sie können.",
                     "Chère Mme Rasoanaivo, avec plaisir. Écrivez-moi quand vous pouvez."),
                    ("Amina (Nachricht)", "Ich kann ab dem 1. Oktober. Ich habe mich für den Kurs entschieden, weil ich B1 machen will.",
                     "Je peux à partir du 1er octobre. J'ai choisi ce cours parce que je veux passer le B1."),
                    ("Frau Klein (Antwort)", "Gut. Die Anmeldefrist ist am 30. September. Vielen Dank!",
                     "Bien. La date limite est le 30 septembre. Merci !"),
                ],
                explications=[
                    {"expression": "Sehr geehrte Frau …", "sens": "chère madame…",
                     "note": "formule formelle."},
                    {"expression": "Ich habe mich für den Kurs entschieden",
                     "sens": "j'ai choisi le cours",
                     "note": "sich entscheiden für + accusatif."},
                ],
                prononciation=[
                    {"son": "ss", "explication": "« s ».", "exemples": ["muss", "Klasse", "essen"]},
                ],
            ),
            dialogue(
                titre="Motivation erklären",
                presentation="Jonas explique pourquoi il veut se former.",
                situation="Dans un entretien d'inscription.",
                lignes=[
                    ("Frau Klein", "Warum möchten Sie diesen Kurs machen?",
                     "Pourquoi voulez-vous suivre ce cours ?"),
                    ("Jonas", "Ich möchte mich weiterbilden, weil ich eine Stelle suche.",
                     "Je veux me former parce que je cherche un emploi."),
                    ("Frau Klein", "Was ist Ihr Ziel?",
                     "Quel est votre objectif ?"),
                    ("Jonas", "Mein Ziel ist, B1 zu machen und dann eine Ausbildung zu beginnen.",
                     "Mon objectif est d'atteindre le B1 et de commencer une formation."),
                    ("Frau Klein", "Das ist ein gutes Ziel. Die Finanzierung ist gesichert?",
                     "C'est un bon objectif. Le financement est assuré ?"),
                    ("Jonas", "Ja, der Staat fördert den Kurs.",
                     "Oui, l'État finance le cours."),
                ],
                explications=[
                    {"expression": "Warum möchten Sie … ?", "sens": "pourquoi voulez-vous… ?",
                     "note": "question formelle."},
                    {"expression": "Das ist ein gutes Ziel.", "sens": "c'est un bon objectif",
                     "note": "compliment."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mei"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
        ],
        erreurs=[
            ["Ich interessiere mich an Deutsch.", "Ich interessiere mich für Deutsch.",
             "für + accusatif."],
            ["Ich nehme über den Kurs teil.", "Ich nehme an dem Kurs teil.", "an + datif."],
        ],
        resume=(
            "Verbes à préposition : sich informieren über (+acc.), sich "
            "interessieren für (+acc.), teilnehmen an (+datif). Motivation : "
            "Mein Ziel ist…, weil…, Ich habe mich für… entschieden."
        ),
        essentiel=[
            "über + accusatif ; für + accusatif ; an + datif.",
            "sich anmelden, sich entscheiden für, teilnehmen an.",
            "Motivation : objectif + cause.",
            "Vocabulaire : die Chance, das Ziel, der Abschluss, die Finanzierung.",
        ],
        expressions=[
            "Ich interessiere mich für … — Je m'intéresse à …",
            "Ich nehme am Kurs teil. — Je participe au cours.",
            "Ich habe mich für den Kurs entschieden. — J'ai choisi le cours.",
            "Mein Ziel ist, B1 zu machen. — Mon objectif est d'atteindre le B1.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Finanzierung und Chancen",
        titre_fr="Financement et opportunités",
        objectifs=[
            "Comprendre les informations sur le financement.",
            "Parler de ses projets d'apprentissage.",
            "Employer les mots composés courants du domaine.",
        ],
        intro=(
            "En Allemagne, de nombreuses formations sont financées : **die "
            "Bildungspauschale**, **der Bildungsgutschein**, **die "
            "Aufstiegsfortbildung**. Comprendre ces offres et parler de son "
            "projet, c'est l'objet de cette leçon."
        ),
        grammaire=[
            grammaire(
                titre="1. Les mots composés du domaine de la formation",
                texte=(
                    "L'allemand compose beaucoup : **die Ausbildung** (formation), "
                    "**der Ausbildungsplatz** (place de formation), **das "
                    "Ausbildungsjahr** (année de formation), **die "
                    "Ausbildungsvergütung** (rémunération). Le genre et la "
                    "flexion suivent le **dernier** élément."
                ),
                tableau={
                    "entetes": ["Élément", "Sens"],
                    "lignes": [
                        ["die Ausbildung", "la formation"],
                        ["der Ausbildungsplatz", "la place de formation"],
                        ["das Ausbildungsjahr", "l'année de formation"],
                        ["die Ausbildungsvergütung", "la rémunération"],
                        ["der Bildungsgutschein", "le bon de formation"],
                    ],
                },
                exemples=[
                    ["Ich suche einen Ausbildungsplatz.",
                     "Je cherche une place de formation.", "Ausbildungsplatz"],
                    ["Das Ausbildungsjahr beginnt im August.",
                     "L'année de formation commence en août.", "Ausbildungsjahr"],
                    ["Die Ausbildungsvergütung ist 800 Euro.",
                     "La rémunération est de 800 euros.", "Vergütung"],
                    ["Der Staat gibt einen Bildungsgutschein.",
                     "L'État donne un bon de formation.", "Bildungsgutschein"],
                    ["Ich mache eine Aufstiegsfortbildung.",
                     "Je suis une formation d'avancement.", "Aufstiegsfortbildung"],
                ],
                erreurs=[
                    ["der Ausbildungplatz", "der Ausbildungsplatz",
                     "le pluriel/génitif : Ausbildungs-."],
                ],
                conseil="Le dernier élément donne le genre : die Ausbildung → der Ausbildungsplatz.",
            ),
            grammaire(
                titre="2. Parler de son projet",
                texte=(
                    "Pour décrire un projet : **Ich plane, … zu …**, **Ich habe "
                    "vor, … zu …**, **Ich werde … machen**, **Mein Plan ist, …**. "
                    "Pour les études : **das Studium**, **die Hochschule**, "
                    "**belegen** (suivre un cours), **studieren** (étudier)."
                ),
                tableau={
                    "entetes": ["Intention", "Formule"],
                    "lignes": [
                        ["planifier", "Ich plane, nächsten Monat zu beginnen."],
                        ["avoir l'intention", "Ich habe vor, B1 zu machen."],
                        ["futur", "Ich werde eine Ausbildung beginnen."],
                        ["étudier", "Ich studiere an der Hochschule."],
                    ],
                },
                exemples=[
                    ["Ich plane, im Herbst einen Kurs zu machen.",
                     "Je prévois de suivre un cours à l'automne.", "planen + zu"],
                    ["Ich habe vor, mich weiterzubilden.",
                     "J'ai l'intention de me former.", "haben vor + zu"],
                    ["Ich werde nächsten Monat eine Ausbildung beginnen.",
                     "Je commencerai une formation le mois prochain.", "futur"],
                    ["Sie studiert an der Hochschule.", "Elle étudie à la haute école.",
                     "studieren"],
                    ["Ich belege einen Kurs.", "Je suis un cours.", "belegen"],
                ],
                erreurs=[
                    ["Ich habe vor, ich mache einen Kurs.", "Ich habe vor, einen Kurs zu machen.",
                     "haben vor + zu + infinitif."],
                ],
                conseil="planen / haben vor + zu + infinitif à la fin.",
            ),
        ],
        vocabulaire=[
            mot("die Finanzierung (die Finanzierungen)", "le financement",
                "Die Finanzierung ist gesichert.", "Le financement est assuré."),
            mot("der Bildungsgutschein (die Bildungsgutscheine)", "le bon de formation",
                "Der Gutschein ist da.", "Le bon est arrivé."),
            mot("der Förderung (die Förderungen)", "l'aide, le financement",
                "Die Förderung ist möglich.", "L'aide est possible."),
            mot("der Ausbildungsplatz (die Ausbildungsplätze)", "la place de formation",
                "Ich suche einen Ausbildungsplatz.", "Je cherche une place de formation."),
            mot("die Hochschule (die Hochschulen)", "la haute école",
                "Die Hochschule ist groß.", "La haute école est grande."),
            mot("das Studium (die Studien)", "les études", "Das Studium ist schwer.",
                "Les études sont difficiles."),
            mot("der Plan (die Pläne)", "le projet, le plan", "Mein Plan ist klar.",
                "Mon projet est clair."),
            mot("die Möglichkeit (die Möglichkeiten)", "la possibilité",
                "Es gibt viele Möglichkeiten.", "Il y a beaucoup de possibilités."),
            mot("der Abschluss (die Abschlüsse)", "le diplôme", "Der Abschluss ist am Ende.",
                "Le diplôme est à la fin."),
            mot("planen", "planifier", "Ich plane einen Kurs.", "Je planifie un cours."),
            mot("studieren", "étudier", "Sie studiert Medizin.", "Elle étudie la médecine."),
            mot("belegen", "suivre (un cours)", "Ich belege einen Kurs.",
                "Je suis un cours."),
            mot("abschließen", "terminer", "Ich schließe die Ausbildung ab.",
                "Je termine la formation."),
            mot("erreichen", "atteindre", "Ich erreiche mein Ziel.", "J'atteins mon objectif."),
            mot("aufgeben", "abandonner", "Gib nicht auf!", "N'abandonne pas !"),
        ],
        dialogues=[
            dialogue(
                titre="Über Finanzierung sprechen",
                presentation="Jonas demande des informations sur le financement d'un cours.",
                situation="Dans un centre de formation.",
                lignes=[
                    ("Jonas", "Können Sie mir sagen, ob der Staat den Kurs fördert?",
                     "Pouvez-vous me dire si l'État finance le cours ?"),
                    ("Frau Klein", "Ja, es gibt einen Bildungsgutschein.",
                     "Oui, il y a un bon de formation."),
                    ("Jonas", "Was muss ich tun?",
                     "Que dois-je faire ?"),
                    ("Frau Klein", "Sie melden sich an, und wir prüfen die Finanzierung.",
                     "Vous vous inscrivez, et nous vérifions le financement."),
                    ("Jonas", "Ich habe vor, den Kurs ab September zu machen.",
                     "J'ai l'intention de suivre le cours à partir de septembre."),
                    ("Frau Klein", "Gut. Wir helfen Ihnen gern.", "Bien. Nous vous aidons volontiers."),
                ],
                explications=[
                    {"expression": "ob der Staat … fördert",
                     "sens": "si l'État finance",
                     "note": "ob + verbe à la fin."},
                    {"expression": "Wir helfen Ihnen gern.",
                     "sens": "nous vous aidons volontiers",
                     "note": "helfen + datif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["fördert", "schön", "können"]},
                ],
            ),
            dialogue(
                titre="Ein neuer Plan",
                presentation="Amina parle de son nouveau projet à Leila.",
                situation="Dans un café.",
                lignes=[
                    ("Leila", "Was hast du vor?", "Qu'as-tu l'intention de faire ?"),
                    ("Amina", "Ich plane, im Herbst eine Aufstiegsfortbildung zu machen.",
                     "Je prévois de faire une formation d'avancement à l'automne."),
                    ("Leila", "Das ist toll! Was ist dein Ziel?",
                     "C'est super ! Quel est ton objectif ?"),
                    ("Amina", "Ich will eine bessere Stelle finden.",
                     "Je veux trouver un meilleur poste."),
                    ("Leila", "Das schaffst du.", "Tu vas y arriver."),
                    ("Amina", "Danke! Ich gebe nicht auf.", "Merci ! Je n'abandonne pas."),
                ],
                explications=[
                    {"expression": "Was hast du vor?", "sens": "que comptes-tu faire ?",
                     "note": "haben vor + zu."},
                    {"expression": "Das schaffst du.", "sens": "tu vas y arriver",
                     "note": "schaffen = réussir."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
        ],
        erreurs=[
            ["Ich interessiere mich an Deutsch.", "Ich interessiere mich für Deutsch.",
             "für + accusatif."],
            ["Ich habe vor, ich mache einen Kurs.", "Ich habe vor, einen Kurs zu machen.",
             "haben vor + zu."],
        ],
        resume=(
            "Verbes à préposition : über/für + accusatif, an + datif. Mots "
            "composés : Ausbildungsplatz, Bildungsgutschein, Aufstiegsfortbildung. "
            "Projets : planen / haben vor + zu + infinitif."
        ),
        essentiel=[
            "über, für + accusatif ; an + datif.",
            "Mots composés : le dernier élément donne le genre.",
            "Projets : planen / haben vor + zu.",
            "Vocabulaire : Finanzierung, Bildungsgutschein, Ausbildungsplatz.",
        ],
        expressions=[
            "Ich plane, … zu … — Je prévois de …",
            "Ich habe vor, … zu … — J'ai l'intention de …",
            "Ich gebe nicht auf. — Je n'abandonne pas.",
            "Das schaffst du. — Tu vas y arriver.",
        ],
    ),
]

EXERCICES = [
    exercice("u08-l01-ex01", "u08", "u08-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Weiterbildung", "la formation continue"], ["der Kurs", "le cours"],
                 ["die Anmeldung", "l'inscription"], ["die Teilnahmegebühr", "les frais"],
                 ["die Zielgruppe", "le public visé"], ["die Voraussetzung", "la condition"],
                 ["das Angebot", "l'offre"], ["das Zertifikat", "le certificat"],
                 ["die Chance", "la chance"], ["das Ziel", "l'objectif"],
             ], "Vérifiez l'article.")]),
    exercice("u08-l01-ex02", "u08", "u08-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["s'inscrire", "sich anmelden"], ["participer à", "teilnehmen an"],
                 ["s'informer sur", "sich informieren über"],
                 ["s'intéresser à", "sich interessieren für"],
                 ["terminer", "abschließen"], ["abandonner", "aufgeben"],
                 ["la motivation", "die Motivation"], ["le financement", "die Finanzierung"],
                 ["le diplôme", "der Abschluss"], ["la possibilité", "die Möglichkeit"],
             ], "Pensez à l'article.")]),
    exercice("u08-l01-ex03", "u08", "u08-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist 50 Euro. (Teilnahmegebühr)",
                  ["Teilnahmegebühr", "Teilnahmegebühren", "Teilnahmegebühren"], 0,
                  "singulier : die Gebühr."),
              qcm("Die Zielgruppe ___ Erwachsene. (sein)",
                  ["ist", "sind", "seid"], 0, "Zielgruppe est singulier."),
              qcm("Ich habe das Zertifikat ___. (A2)",
                  ["A2", "A2", "A2"], 0, "nom propre."),
              qcm("Der Kurs beginnt ___ 1. Oktober. (am)",
                  ["am", "im", "um"], 0, "date : am."),
              qcm("Ich ___ mich für den Kurs. (interessieren)",
                  ["interessiere", "interessierst", "interessiert"], 0, "1re personne : interessiere.")]),
    exercice("u08-l01-ex04", "u08", "u08-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich für den Kurs. (interessieren)",
                         ["interessiere"], "1re personne."),
              completion("Ich ___ am Kurs ___. (teilnehmen)",
                         ["nehme", "teil"], "teilnehmen, séparable."),
              completion("Ich ___ mich ___. (anmelden)",
                         ["melde", "an"], "anmelden, séparable."),
              completion("Ich ___ den Kurs ___. (absolvieren)",
                         ["absolviere"], "absolvieren.")]),
    exercice("u08-l02-ex01", "u08", "u08-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich lerne Deutsch, ___ ich eine Arbeit finde. (damit)",
                  ["damit", "weil", "dass"], 0, "but : damit."),
              qcm("Ich interessiere mich ___ Deutsch. (für)",
                  ["für", "an", "über"], 0, "sich interessieren für + acc."),
              qcm("Ich nehme ___ Kurs teil. (an dem)",
                  ["am", "an", "für"], 0, "an + datif : am."),
              qcm("Ich informiere mich ___ den Kurs. (über)",
                  ["über", "für", "an"], 0, "über + acc."),
              qcm("Ich habe mich ___ den Kurs entschieden. (für)",
                  ["für", "an", "über"], 0, "sich entscheiden für.")]),
    exercice("u08-l02-ex02", "u08", "u08-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich lerne Deutsch, ___ ich eine Arbeit finde. (damit)",
                         ["damit"], "but."),
              completion("Die ___ ist bis Freitag möglich. (Anmeldung)",
                         ["Anmeldung"], "l'inscription."),
              completion("Die ___ beträgt 120 Euro. (Teilnahmegebühr)",
                         ["Teilnahmegebühr"], "les frais."),
              completion("Ich habe mich für den Kurs ___. (entscheiden)",
                         ["entschieden"], "choisir.")]),
    exercice("u08-l02-ex03", "u08", "u08-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / lerne / Deutsch / damit / ich / eine / Arbeit / finde",
                    ["Ich lerne Deutsch, damit ich eine Arbeit finde."], "damit."),
              ordre("ich / interessiere / mich / für / den / Kurs",
                    ["Ich interessiere mich für den Kurs."], "für."),
              ordre("ich / nehme / am / Kurs / teil",
                    ["Ich nehme am Kurs teil."], "teilnehmen."),
              ordre("ich / habe / mich / für / den / Kurs / entschieden",
                    ["Ich habe mich für den Kurs entschieden."], "entscheiden.")]),
    exercice("u08-l02-ex04", "u08", "u08-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich mache einen Kurs, damit ich eine Ausbildung beginnen kann.",
                         ["Je suis un cours afin de pouvoir commencer une formation."],
                         "damit."),
              traduction("Ich interessiere mich für den Kurs.",
                         ["Le cours m'intéresse."], "sich interessieren für."),
              traduction("Die Teilnahmegebühr beträgt 120 Euro.",
                         ["Les frais de participation sont de 120 euros."], "betragen.")]),
    exercice("u08-l02-ex05", "u08", "u08-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("J'apprends l'allemand afin de trouver un travail.",
                         ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                          "Ich lerne Deutsch, damit ich eine Arbeit finde"],
                         "damit."),
              traduction("Je m'inscris au cours.",
                         ["Ich melde mich für den Kurs an.",
                          "Ich melde mich für den Kurs an"], "sich anmelden."),
              traduction("Je participe au cours.",
                         ["Ich nehme am Kurs teil.", "Ich nehme am Kurs teil"],
                         "teilnehmen an.")]),
    exercice("u08-l02-ex06", "u08", "u08-l02", "comprehension-ecrite",
             "Lisez l'annonce et répondez.",
             [qcm("Texte : « Deutsch B1, ab September, 20 Wochen, Teilnahmegebühr 120 €, Voraussetzung: Zertifikat A2. Anmeldefrist: 30. September. » — Quelle est la condition ?",
                  ["Le certificat A2", "Le certificat B1", "Aucune condition"], 0,
                  "Voraussetzung."),
              qcm("Quand commence le cours ?",
                  ["En septembre", "En octobre", "En janvier"], 0, "ab September."),
              qcm("Quelle est la date limite d'inscription ?",
                  ["Le 30 septembre", "Le 1er octobre", "Le 20 septembre"], 0,
                  "Anmeldefrist.")]),
    exercice("u08-l02-ex07", "u08", "u08-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich mache einen Kurs. »",
                     ["Ich mache einen Kurs.", "Ich mache einen Kurs"],
                     "un cours."),
              dictee("Écoute : « Ich interessiere mich für Deutsch. »",
                     ["Ich interessiere mich für Deutsch.",
                      "Ich interessiere mich für Deutsch"], "für + acc."),
              dictee("Écoute : « Ich nehme am Kurs teil. »",
                     ["Ich nehme am Kurs teil.", "Ich nehme am Kurs teil"],
                     "an + datif.")]),
    exercice("u08-l03-ex01", "u08", "u08-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Ich lerne Deutsch, ___ ich eine Arbeit finde. (damit)",
                         ["damit"], "damit."),
              completion("Ich ___ mich für den Kurs. (interessieren)",
                         ["interessiere"], "für."),
              completion("Ich ___ am Kurs ___. (teilnehmen)",
                         ["nehme", "teil"], "teilnehmen."),
              completion("Die ___ ist bis Freitag. (Anmeldefrist)",
                         ["Anmeldefrist"], "date limite.")]),
    exercice("u08-l03-ex02", "u08", "u08-l03", "expression-ecrite",
             "Écrivez un message pour vous inscrire à un cours.",
             [production("Écrivez un message d'inscription : qui vous êtes, le cours, vos motivations.",
                         "Sehr geehrte/r …, ich interessiere mich für den Kurs … und möchte mich anmelden, damit ich … .",
                         ["ich interessiere mich für", "möchte mich anmelden", "damit"],
                         "Utilisez damit et sich anmelden.",
                         "Relisez.")]),
    exercice("u08-l03-ex03", "u08", "u08-l03", "expression-orale",
             "Préparez une présentation orale sur votre projet de formation.",
             [production("Présentez votre projet : objectif, cours, financement.",
                         "Mein Ziel ist, … . Ich mache einen Kurs, damit … . Die Finanzierung ist … .",
                         ["mein ziel ist", "damit", "finanzierung"],
                         "Utilisez damit.",
                         "Parlez lentement.")]),
    exercice("u08-l03-ex04", "u08", "u08-l03", "mise-en-situation",
             "Mise en situation : un conseiller vous informe.",
             [production("Demandez des informations sur un cours (date, prix, condition).",
                         "Können Sie mir sagen, wann der Kurs beginnt? Was kostet die Teilnahme? Was ist die Voraussetzung?",
                         ["können sie mir sagen", "teilnahme", "voraussetzung"],
                         "Utilisez les questions indirectes.",
                         "Jouez la scène.")]),
    exercice("u08-l03-ex05", "u08", "u08-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 8.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                   "Ich lerne Deutsch, damit ich finde eine Arbeit.",
                   "Ich lerne Deutsch, weil ich eine Arbeit finde."], 0, "damit + verbe à la fin."),
              qcm("« Ich interessiere mich ___ den Kurs. »",
                  ["für", "an", "über"], 0, "für + acc."),
              completion("Ich ___ mich für den Kurs ___. (anmelden)",
                         ["melde", "an"], "séparable."),
              traduction("Les frais sont de 120 euros.",
                         ["Die Teilnahmegebühr beträgt 120 Euro.",
                          "Die Teilnahmegebühr beträgt 120 Euro"], "betragen."),
              qcm("« Ich nehme am Kurs teil » — la préposition est :",
                  ["an + datif", "für + accusatif", "über + accusatif"], 0, "an + datif.")]),
]

MODULE = [module(
    cle=CLE, numero=8, genre="unite",
    titre_de="Neue Chancen", titre_fr="Nouvelles opportunités",
    resume_fr=(
        "Parler de ses objectifs, s'informer sur les formations, s'inscrire à "
        "un cours et expliquer ses motivations. Grammaire : Nebensätze mit "
        "damit, verbes à préposition (Teil 1)."
    ),
    objectifs=[
        "Parler de ses propres objectifs et de ses projets d'apprentissage.",
        "S'informer sur les possibilités de formation.",
        "S'inscrire à une formation et rédiger un message d'inscription.",
        "Comprendre une annonce de cours et expliquer ses motivations.",
    ],
    grammaire=("Nebensätze mit damit\nVerben mit Präpositionen, Teil 1"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="8",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 8 — Neue Chancen",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich mache einen Kurs. »",
                    ["Ich mache einen Kurs.", "Ich mache einen Kurs"], "cours."),
             dictee("Écoute : « Ich nehme am Kurs teil. »",
                    ["Ich nehme am Kurs teil.", "Ich nehme am Kurs teil"],
                    "an + datif."),
             qcm("Écoute : que signifie « damit » ?",
                 ["afin de", "parce que", "si"], 0, "damit."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Deutsch B1, ab September, 20 Wochen, Teilnahmegebühr 120 €, Voraussetzung: Zertifikat A2. » — Que faut-il avoir ?",
                 ["Le certificat A2", "Le certificat B1", "Rien"], 0, "Voraussetzung."),
             qcm("Que signifie « Anmeldung » ?",
                 ["inscription", "information", "fin"], 0, "inscription."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez un message pour vous inscrire et expliquer vos motivations.",
                       "Ich interessiere mich für den Kurs … und möchte mich anmelden, damit … .",
                       ["ich interessiere mich für", "möchte mich anmelden", "damit"],
                       "Utilisez damit.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez votre projet de formation.",
                       "Mein Ziel ist, … . Ich mache einen Kurs, damit … .",
                       ["mein ziel ist", "damit"],
                       "Utilisez damit.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
