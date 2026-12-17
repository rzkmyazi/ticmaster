# -*- coding: utf-8 -*-
"""Unité 13 — BANKEN UND VERSICHERUNGEN (Banques et assurances).

Thème du manuel : les banques, les assurances et les services.
Objectifs : faire des opérations bancaires · comprendre les informations sur
les comptes · demander des informations · conclure une assurance · comprendre
les conditions · rédiger une réclamation · comprendre un contrat · parler de
ses projets d'avenir.

Grammaire du sommaire : Verben mit Präpositionen, Teil 2 · worauf / wovon /
auf wen / von wem · Komposita + Station 4 (Kaufmännische Berufe, DTZ Sprechen).

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u13"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Bankgeschäfte",
        titre_fr="Opérations bancaires",
        objectifs=[
            "Comprendre les opérations bancaires de base.",
            "Demander des informations sur un compte.",
            "Employer les verbes à préposition (Teil 2).",
        ],
        intro=(
            "À la banque, on parle de **das Konto** (compte), **die Karte** "
            "(carte), **das Geld** (argent), **überweisen** (transférer), "
            "**abheben** (retirer), **einzahlen** (verser). Des verbes "
            "fréquents exigent une préposition fixe : **sich informieren "
            "über**, **sich beschweren über**, **diskutieren über**."
        ),
        grammaire=[
            grammaire(
                titre="1. Verbes à préposition, Teil 2",
                texte=(
                    "Deuxième série de verbes à préposition : **sich informieren "
                    "über** + accusatif (s'informer sur), **sich beschweren "
                    "über** + accusatif (se plaindre de), **diskutieren über** "
                    "+ accusatif (discuter de), **sprechen über** + accusatif "
                    "(parler de), **denken an** + accusatif (penser à).\n\n"
                    "Un verbe à préposition + datif : **zahlen mit** (payer "
                    "avec), **beginnen mit** (commencer par), **enden mit** "
                    "(finir par)."
                ),
                tableau={
                    "entetes": ["Verbe", "Préposition", "Cas", "Exemple"],
                    "lignes": [
                        ["sich informieren", "über", "accusatif",
                         "Ich informiere mich über die Kontoeröffnung."],
                        ["sich beschweren", "über", "accusativ",
                         "Ich beschwere mich über die Gebühr."],
                        ["diskutieren", "über", "accusativ",
                         "Wir diskutieren über die Bedingungen."],
                        ["denken", "an", "accusativ",
                         "Ich denke an mein Konto."],
                        ["zahlen", "mit", "dativ", "Ich zahle mit der Karte."],
                        ["beginnen", "mit", "dativ", "Wir beginnen mit einer Frage."],
                    ],
                },
                exemples=[
                    ["Ich informiere mich über die Kontoeröffnung.",
                     "Je m'informe sur l'ouverture de compte.", "über + acc."],
                    ["Ich beschwere mich über die Gebühr.",
                     "Je me plains des frais.", "sich beschweren über"],
                    ["Wir diskutieren über die Bedingungen.",
                     "Nous discutons des conditions.", "diskutieren über"],
                    ["Ich denke oft an mein Konto.", "Je pense souvent à mon compte.",
                     "denken an"],
                    ["Ich zahle mit der Karte.", "Je paie avec la carte.", "zahlen mit"],
                ],
                erreurs=[
                    ["Ich informiere mich für die Kontoeröffnung.",
                     "Ich informiere mich über die Kontoeröffnung.",
                     "über, pas für."],
                    ["Ich beschwere mich an die Gebühr.",
                     "Ich beschwere mich über die Gebühr.", "über + acc."],
                ],
                comparaison=(
                    "En français, « se plaindre de » et « discuter de » ont la "
                    "même préposition. L'allemand distingue über (accusatif)."
                ),
                conseil="Apprenez la paire verbe + préposition + cas.",
            ),
            grammaire(
                titre="2. Les opérations bancaires de base",
                texte=(
                    "Verbes : **überweisen** (transférer), **abheben** (retirer), "
                    "**einzahlen** (verser), **öffnen** (ouvrir), **schließen** "
                    "(fermer), **kündigen** (résilier). Noms : **das Konto**, "
                    "**die Kartensperrung**, **die Überweisung**, **der "
                    "Kontostand** (solde), **die Gebühr** (frais)."
                ),
                tableau={
                    "entetes": ["Opération", "Allemand"],
                    "lignes": [
                        ["transférer", "überweisen"],
                        ["retirer", "abheben"],
                        ["verser", "einzahlen"],
                        ["ouvrir", "öffnen"],
                        ["fermer", "schließen"],
                        ["résilier", "kündigen"],
                    ],
                },
                exemples=[
                    ["Ich überweise 100 Euro.", "Je transfère 100 euros.", "überweisen"],
                    ["Ich hebe Geld ab.", "Je retire de l'argent.", "abheben"],
                    ["Ich zahle 50 Euro ein.", "Je verse 50 euros.", "einzahlen"],
                    ["Ich öffne ein Konto.", "J'ouvre un compte.", "Konto"],
                    ["Der Kontostand ist niedrig.", "Le solde est bas.", "Kontostand"],
                ],
                erreurs=[
                    ["Ich überweise 100 Euro.", "Ich überweise 100 Euro.", "correct."],
                ],
                conseil="abheben / einzahlen / überweisen : les trois verbes clés.",
            ),
        ],
        vocabulaire=[
            mot("die Bank (die Banken)", "la banque", "Die Bank ist offen.",
                "La banque est ouverte."),
            mot("das Konto (die Konten)", "le compte", "Das Konto ist neu.",
                "Le compte est nouveau."),
            mot("die Karte (die Karten)", "la carte", "Die Karte ist da.",
                "La carte est là."),
            mot("das Geld (sans pluriel)", "l'argent", "Das Geld ist da.",
                "L'argent est là."),
            mot("die Überweisung (die Überweisungen)", "le transfert",
                "Die Überweisung ist da.", "Le transfert est là."),
            mot("die Gebühr (die Gebühren)", "les frais", "Die Gebühr ist hoch.",
                "Les frais sont élevés."),
            mot("der Kontostand (die Kontostände)", "le solde", "Der Kontostand ist niedrig.",
                "Le solde est bas."),
            mot("die Kartensperrung (die Kartensperrungen)", "le blocage de carte",
                "Die Kartensperrung ist da.", "Le blocage est là."),
            mot("das Bargeld (sans pluriel)", "les espèces", "Ich zahle mit Bargeld.",
                "Je paie en espèces."),
            mot("die EC-Karte (die EC-Karten)", "la carte bancaire",
                "Die EC-Karte ist neu.", "La carte est nouvelle."),
            mot("überweisen", "transférer", "Ich überweise Geld.", "Je transfère de l'argent."),
            mot("abheben", "retirer", "Ich hebe Geld ab.", "Je retire de l'argent."),
            mot("einzahlen", "verser", "Ich zahle ein.", "Je verse."),
            mot("öffnen", "ouvrir", "Ich öffne ein Konto.", "J'ouvre un compte."),
            mot("kündigen", "résilier", "Ich kündige den Vertrag.", "Je résilie le contrat."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Konto eröffnen",
                presentation="Amina ouvre un compte à la banque.",
                situation="À la banque, un mardi.",
                lignes=[
                    ("Amina", "Guten Tag, ich möchte gern ein Konto eröffnen.",
                     "Bonjour, je voudrais ouvrir un compte."),
                    ("Bankangestellter", "Gern. Haben Sie einen Ausweis?",
                     "Volontiers. Avez-vous une pièce d'identité ?"),
                    ("Amina", "Ja, hier bitte.", "Oui, voilà."),
                    ("Bankangestellter", "Und wo wohnen Sie?", "Et où habitez-vous ?"),
                    ("Amina", "In Berlin, in der Hauptstraße 5.",
                     "À Berlin, rue principale 5."),
                    ("Bankangestellter", "Gut. Das Konto ist in fünf Minuten fertig.",
                     "Bien. Le compte est prêt dans cinq minutes."),
                ],
                explications=[
                    {"expression": "Haben Sie einen Ausweis?",
                     "sens": "avez-vous une pièce d'identité ?",
                     "note": "formule formelle."},
                    {"expression": "hier bitte", "sens": "voilà",
                     "note": "formule de politesse."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Eine Überweisung machen",
                presentation="Jonas transfère de l'argent à un ami.",
                situation="Au guichet automatique, un soir.",
                lignes=[
                    ("Jonas", "Ich möchte 200 Euro überweisen.", "Je voudrais transférer 200 euros."),
                    ("Bankangestellter", "Auf welches Konto?", "Sur quel compte ?"),
                    ("Jonas", "Auf das Konto von Amina Rasoanaivo.",
                     "Sur le compte d'Amina Rasoanaivo."),
                    ("Bankangestellter", "Und was ist der Verwendungszweck?",
                     "Et quel est l'objet du transfert ?"),
                    ("Jonas", "Miete.", "Loyer."),
                    ("Bankangestellter", "Gut, die Überweisung ist erfasst.",
                     "Bien, le transfert est enregistré."),
                ],
                explications=[
                    {"expression": "der Verwendungszweck",
                     "sens": "l'objet du transfert",
                     "note": "mot de la banque."},
                    {"expression": "auf das Konto von …",
                     "sens": "sur le compte de…",
                     "note": "von + datif."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "z", "explication": "« ts ».", "exemples": ["zahlen", "Zeit", "zu"]},
        ],
        erreurs=[
            ["Ich informiere mich für die Kontoeröffnung.",
             "Ich informiere mich über die Kontoeröffnung.", "über + acc."],
            ["Ich zahle mit der Karte.", "Ich zahle mit der Karte.", "correct."],
        ],
        resume=(
            "Banque : Konto, Karte, Überweisung, Gebühr, Kontostand. Verbes : "
            "überweisen, abheben, einzahlen, öffnen, kündigen. Verbes à "
            "préposition : sich informieren über, sich beschweren über, zahlen mit."
        ),
        essentiel=[
            "über / an + accusatif ; mit + datif.",
            "sich informieren / sich beschweren über + acc.",
            "überweisen / abheben / einzahlen.",
            "Vocabulaire : Konto, Gebühr, Kontostand, EC-Karte.",
        ],
        expressions=[
            "Ich öffne ein Konto. — J'ouvre un compte.",
            "Ich überweise 200 Euro. — Je transfère 200 euros.",
            "Was ist der Verwendungszweck ? — Quel est l'objet ?",
            "Die Gebühr ist hoch. — Les frais sont élevés.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="worauf / wovon / auf wen / von wem",
        titre_fr="worauf / wovon / auf wen / von wem",
        objectifs=[
            "Former des questions avec worauf / wovon.",
            "Former des questions avec auf wen / von wem.",
            "Parler des conditions et des offres.",
        ],
        intro=(
            "**Wo + Präposition** forme des questions sur des choses : **worauf "
            "wartest du?** (qu'attends-tu ?), **wovon sprichst du?** (de quoi "
            "parles-tu ?). Avec une personne : **auf wen**, **von wem**. À "
            "l'écrit, on met un trait d'union : **Wo wartest du auf?**"
        ),
        grammaire=[
            grammaire(
                titre="1. worauf / wovon et les questions sur les choses",
                texte=(
                    "**wo(r) + préposition** interroge sur une chose : "
                    "**worauf** (sur quoi / qu'attends-tu), **wovon** (de quoi), "
                    "**wofür** (pour quoi), **wozu** (à quoi), **worüber** (sur "
                    "quoi / de quoi). Le **r** s'insère si la préposition "
                    "commence par une voyelle.\n\n"
                    "Réponse typique : **auf + accusatif** ou **von + datif**."
                ),
                tableau={
                    "entetes": ["Question", "Préposition", "Exemple"],
                    "lignes": [
                        ["sur quoi", "auf", "Worauf wartest du?"],
                        ["de quoi", "von", "Wovon sprichst du?"],
                        ["pour quoi", "für", "Wofür ist das?"],
                        ["à quoi", "zu", "Wozu brauchst du das?"],
                        ["sur/de quoi", "über", "Worüber sprecht ihr?"],
                    ],
                },
                exemples=[
                    ["Worauf wartest du?", "Qu'attends-tu ?", "auf + acc."],
                    ["Wovon sprichst du?", "De quoi parles-tu ?", "von + datif"],
                    ["Wofür ist das?", "À quoi ça sert ?", "für + acc."],
                    ["Wozu brauchst du die Karte?", "De quoi as-tu besoin de la carte ?",
                     "zu + datif"],
                    ["Worüber beschwerst du dich?", "De quoi te plains-tu ?",
                     "über + acc."],
                ],
                erreurs=[
                    ["Wo wartest du auf?", "Worauf wartest du?",
                     "à l'écrit : worauf (ou Wo wartest du auf? avec trait d'union)."],
                    ["Wovon sprichst du?", "Wovon sprichst du?", "correct."],
                ],
                comparaison=(
                    "En français, on garde la préposition en fin de phrase : « de "
                    "quoi parles-tu ? ». L'allemand laplace en tête : wovon."
                ),
                conseil="Préposition + wo(r) : worauf, wovon, wofür, wozu, worüber.",
            ),
            grammaire(
                titre="2. auf wen / von wem : les questions sur les personnes",
                texte=(
                    "Avec une personne, le pronom interrogatif est **wen** "
                    "(accusatif) ou **wem** (datif), précédé de la préposition : "
                    "**auf wen wartest du?** (qui attends-tu ?), **von wem "
                    "sprichst tu?** (de qui parles-tu ?), **mit wem gehst du?** "
                    "(avec qui vas-tu ?).\n\n"
                    "Cas : **wen** (accusatif), **wem** (datif), **wessen** "
                    "(génitif)."
                ),
                tableau={
                    "entetes": ["Question", "Préposition + cas", "Exemple"],
                    "lignes": [
                        ["qui (acc.)", "auf wen", "Auf wen wartest du?"],
                        ["de qui (dat.)", "von wem", "Von wem sprichst du?"],
                        ["avec qui (dat.)", "mit wem", "Mit wem gehst du?"],
                        ["pour qui (acc.)", "für wen", "Für wen ist das?"],
                    ],
                },
                exemples=[
                    ["Auf wen wartest du?", "Qui attends-tu ?", "auf wen"],
                    ["Von wem sprichst du?", "De qui parles-tu ?", "von wem"],
                    ["Mit wem gehst du ins Kino?", "Avec qui vas-tu au cinéma ?",
                     "mit wem"],
                    ["Für wen ist das Geschenk?", "Pour qui est le cadeau ?",
                     "für wen"],
                    ["An wen schreibst du?", "À qui écris-tu ?", "an wen"],
                ],
                erreurs=[
                    ["Auf wer wartest du?", "Auf wen wartest du?",
                     "accusatif : wen, pas wer."],
                    ["Mit wer gehst du?", "Mit wem gehst du?",
                     "datif : wem."],
                ],
                comparaison=(
                    "En français, « qui » ne change pas. L'allemand emploie wen "
                    "(accusatif) / wem (datif)."
                ),
                conseil="Préposition + wen/wem : auf wen, von wem, mit wem.",
            ),
        ],
        vocabulaire=[
            mot("die Versicherung (die Versicherungen)", "l'assurance",
                "Die Versicherung ist teuer.", "L'assurance est chère."),
            mot("der Vertrag (die Verträge)", "le contrat", "Der Vertrag ist neu.",
                "Le contrat est nouveau."),
            mot("die Bedingung (die Bedingungen)", "la condition",
                "Die Bedingungen sind gut.", "Les conditions sont bonnes."),
            mot("die Kündigung (die Kündigungen)", "la résiliation",
                "Die Kündigung ist da.", "La résiliation est là."),
            mot("die Rechnung (die Rechnungen)", "la facture", "Die Rechnung ist hoch.",
                "La facture est élevée."),
            mot("die Rate (die Raten)", "l'échéance", "Die Rate ist monatlich.",
                "L'échéance est mensuelle."),
            mot("der Rat (die Räte)", "le conseil", "Das ist ein guter Rat.",
                "C'est un bon conseil."),
            mot("der Schaden (die Schäden)", "le dégât", "Der Schaden ist groß.",
                "Le dégât est grand."),
            mot("die Leistung (die Leistungen)", "la prestation",
                "Die Leistung ist gut.", "La prestation est bonne."),
            mot("die Voraussetzung (die Voraussetzungen)", "la condition préalable",
                "Die Voraussetzung ist klar.", "La condition est claire."),
            mot("versichern", "assurer", "Ich versichere mein Auto.",
                "J'assure ma voiture."),
            mot("unterschreiben", "signer", "Ich unterschreibe den Vertrag.",
                "Je signe le contrat."),
            mot("kündigen", "résilier", "Ich kündige.", "Je résilie."),
            mot("zahlen", "payer", "Ich zahle die Rechnung.", "Je paie la facture."),
            mot("empfehlen", "recommander", "Ich empfehle die Versicherung.",
                "Je recommande l'assurance."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Versicherung abschließen",
                presentation="Jonas s'informe sur une assurance.",
                situation="Au téléphone, un mercredi.",
                lignes=[
                    ("Jonas", "Guten Tag, ich interessiere mich für eine Versicherung.",
                     "Bonjour, je m'intéresse à une assurance."),
                    ("Berater", "Wofür möchten Sie sich versichern?",
                     "Pour quoi voulez-vous vous assurer ?"),
                    ("Jonas", "Für meine Wohnung.", "Pour mon appartement."),
                    ("Berater", "Welche Leistungen brauchen Sie?",
                     "De quelles prestations avez-vous besoin ?"),
                    ("Jonas", "Ich brauche eine Haftpflicht und eine Hausrat.",
                     "J'ai besoin d'une responsabilité civile et d'un ménage."),
                    ("Berater", "Das ist möglich. Ich schicke Ihnen einen Vertrag.",
                     "C'est possible. Je vous envoie un contrat."),
                ],
                explications=[
                    {"expression": "Wofür möchten Sie … ?",
                     "sens": "pour quoi voulez-vous… ?",
                     "note": "wo + für."},
                    {"expression": "Ich schicke Ihnen …",
                     "sens": "je vous envoie…",
                     "note": "schicken + datif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
            dialogue(
                titre="Sich beschweren",
                presentation="Amina se plaint d'une facture à la banque.",
                situation="À la banque, un jeudi.",
                lignes=[
                    ("Amina", "Guten Tag, ich beschwere mich über diese Rechnung.",
                     "Bonjour, je me plains de cette facture."),
                    ("Bankangestellter", "Was ist das Problem?", "Quel est le problème ?"),
                    ("Amina", "Ich habe eine Gebühr bezahlt, die zu hoch ist.",
                     "J'ai payé des frais qui sont trop élevés."),
                    ("Bankangestellter", "Auf welchen Betrag bezieht sich das?",
                     "À quel montant cela se rapporte-t-il ?"),
                    ("Amina", "Auf 20 Euro.", "À 20 euros."),
                    ("Bankangestellter", "Ich prüfe das. Einen Moment bitte.",
                     "Je vérifie. Un instant, s'il vous plaît."),
                ],
                explications=[
                    {"expression": "Ich beschwere mich über …",
                     "sens": "je me plains de…",
                     "note": "sich beschweren über + acc."},
                    {"expression": "Auf welchen Betrag …",
                     "sens": "à quel montant…",
                     "note": "auf + acc."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
        ],
        erreurs=[
            ["Wo wartest du auf?", "Worauf wartest du?", "worauf."],
            ["Auf wer wartest du?", "Auf wen wartest du?", "accusatif : wen."],
        ],
        resume=(
            "Questions : worauf (sur quoi), wovon (de quoi), wofür (pour quoi). "
            "Personnes : auf wen, von wem, mit wem. Assurance : Versicherung, "
            "Vertrag, Bedingungen, Leistung."
        ),
        essentiel=[
            "worauf / wovon / wofür / wozu.",
            "auf wen (acc.) / von wem (dat.).",
            "sich beschweren über + accusatif.",
            "Vocabulaire : Versicherung, Vertrag, Rechnung, Leistung.",
        ],
        expressions=[
            "Worauf wartest du ? — Qu'attends-tu ?",
            "Wovon sprichst du ? — De quoi parles-tu ?",
            "Auf wen wartest du ? — Qui attends-tu ?",
            "Von wem sprichst du ? — De qui parles-tu ?",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Komposita — Bank und Versicherung",
        titre_fr="Les mots composés — banque et assurance",
        objectifs=[
            "Comprendre et former des mots composés.",
            "Parler de ses projets d'avenir.",
            "Comprendre un contrat simple.",
        ],
        intro=(
            "L'allemand compose beaucoup dans ce domaine : **die "
            "Kontoeröffnung** (ouverture de compte), **die "
            "Versicherungsgesellschaft** (compagnie d'assurance), **der "
            "Verwendungszweck** (objet du transfert). Le genre suit le "
            "**dernier** élément."
        ),
        grammaire=[
            grammaire(
                titre="1. Les mots composés du domaine",
                texte=(
                    "Deux noms se joignent, souvent avec un **-s-** de liaison : "
                    "**das Konto + die Eröffnung → die Kontoeröffnung**, **die "
                    "Versicherung + die Gesellschaft → die Versicherungsgesellschaft**, "
                    "**der Verwendungs- + der Zweck → der Verwendungszweck**. Le "
                    "genre et le pluriel suivent le dernier élément."
                ),
                tableau={
                    "entetes": ["Élément", "Sens"],
                    "lignes": [
                        ["die Kontoeröffnung", "l'ouverture de compte"],
                        ["die Versicherungsgesellschaft", "la compagnie d'assurance"],
                        ["der Verwendungszweck", "l'objet du transfert"],
                        ["die Kartensperrung", "le blocage de carte"],
                        ["die Kontoverbindung", "les coordonnées du compte"],
                        ["die Schadensmeldung", "la déclaration de dégât"],
                    ],
                },
                exemples=[
                    ["Die Kontoeröffnung ist schnell.", "L'ouverture de compte est rapide.",
                     "Kontoeröffnung"],
                    ["Die Versicherungsgesellschaft ist groß.",
                     "La compagnie d'assurance est grande.", "Versicherungsgesellschaft"],
                    ["Was ist der Verwendungszweck?", "Quel est l'objet du transfert ?",
                     "Verwendungszweck"],
                    ["Die Kartensperrung ist sofort möglich.",
                     "Le blocage de carte est possible immédiatement.", "Kartensperrung"],
                    ["Ich melde den Schaden an.", "Je déclare le dégât.", "Schaden"],
                ],
                erreurs=[
                    ["der Kontoeröffnung", "die Kontoeröffnung",
                     "le dernier élément donne le genre : die."],
                ],
                conseil="Le dernier élément donne le genre et le pluriel.",
            ),
            grammaire(
                titre="2. Comprendre un contrat simple",
                texte=(
                    "Contrat : **der Vertrag**, **die Laufzeit** (durée), **die "
                    "Kündigungsfrist** (délai de résiliation), **der Beitrag** "
                    "(cotisation), **der Leistungsumfang** (étendue des "
                    "prestations). Verbes : **abschließen** (conclure), **verlängern** "
                    "(prolonger), **vergleichen** (comparer)."
                ),
                tableau={
                    "entetes": ["Terme", "Allemand"],
                    "lignes": [
                        ["contrat", "der Vertrag"],
                        ["durée", "die Laufzeit"],
                        ["délai de résiliation", "die Kündigungsfrist"],
                        ["cotisation", "der Beitrag"],
                        ["prestations", "der Leistungsumfang"],
                    ],
                },
                exemples=[
                    ["Die Laufzeit ist ein Jahr.", "La durée est d'un an.", "Laufzeit"],
                    ["Die Kündigungsfrist beträgt drei Monate.",
                     "Le délai de résiliation est de trois mois.", "Kündigungsfrist"],
                    ["Der Beitrag ist monatlich.", "La cotisation est mensuelle.",
                     "Beitrag"],
                    ["Ich vergleiche zwei Verträge.", "Je compare deux contrats.",
                     "vergleichen"],
                    ["Ich verlängere den Vertrag.", "Je prolonge le contrat.",
                     "verlängern"],
                ],
                erreurs=[
                    ["Der Beitrag ist monatlich.", "Der Beitrag ist monatlich.", "correct."],
                ],
                conseil="Laufzeit, Kündigungsfrist, Beitrag : les trois termes clés.",
            ),
        ],
        vocabulaire=[
            mot("der Vertrag (die Verträge)", "le contrat", "Der Vertrag ist neu.",
                "Le contrat est nouveau."),
            mot("die Laufzeit (die Laufzeiten)", "la durée", "Die Laufzeit ist ein Jahr.",
                "La durée est un an."),
            mot("die Kündigungsfrist (die Kündigungsfristen)", "le délai de résiliation",
                "Die Frist ist drei Monate.", "Le délai est de trois mois."),
            mot("der Beitrag (die Beiträge)", "la cotisation", "Der Beitrag ist monatlich.",
                "La cotisation est mensuelle."),
            mot("die Leistung (die Leistungen)", "la prestation",
                "Die Leistung ist gut.", "La prestation est bonne."),
            mot("der Schaden (die Schäden)", "le dégât", "Der Schaden ist groß.",
                "Le dégât est grand."),
            mot("die Versicherungsgesellschaft (die Versicherungsgesellschaften)",
                "la compagnie d'assurance", "Die Gesellschaft ist groß.",
                "La compagnie est grande."),
            mot("die Kontoeröffnung (die Kontoeröffnungen)", "l'ouverture de compte",
                "Die Eröffnung ist schnell.", "L'ouverture est rapide."),
            mot("die Kartensperrung (die Kartensperrungen)", "le blocage de carte",
                "Die Sperrung ist da.", "Le blocage est là."),
            mot("die Schadensmeldung (die Schadensmeldungen)", "la déclaration de dégât",
                "Die Meldung ist da.", "La déclaration est là."),
            mot("abschließen", "conclure", "Ich schließe einen Vertrag ab.",
                "Je conclus un contrat."),
            mot("verlängern", "prolonger", "Ich verlängere.", "Je prolonge."),
            mot("vergleichen", "comparer", "Ich vergleiche.", "Je compare."),
            mot("unterschreiben", "signer", "Ich unterschreibe.", "Je signe."),
            mot("empfehlen", "recommander", "Ich empfehle.", "Je recommande."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Vertrag verstehen",
                presentation="Jonas lit son contrat d'assurance avec un ami.",
                situation="Chez Jonas, un soir.",
                lignes=[
                    ("Jonas", "Ich verstehe den Vertrag nicht ganz.",
                     "Je ne comprends pas tout à fait le contrat."),
                    ("Amina", "Was steht in der Laufzeit?", "Que dit la durée ?"),
                    ("Jonas", "Die Laufzeit ist ein Jahr.", "La durée est un an."),
                    ("Amina", "Und die Kündigungsfrist?", "Et le délai de résiliation ?"),
                    ("Jonas", "Drei Monate.", "Trois mois."),
                    ("Amina", "Das ist normal. Vergleiche den Beitrag!",
                     "C'est normal. Compare la cotisation !"),
                ],
                explications=[
                    {"expression": "Was steht in … ?", "sens": "que dit… ?",
                     "note": "stehen in + datif."},
                    {"expression": "Vergleiche den Beitrag!",
                     "sens": "compare la cotisation !",
                     "note": "impératif."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Einen Schaden melden",
                presentation="Amina déclare un dégât à son assurance.",
                situation="Au téléphone, un vendredi.",
                lignes=[
                    ("Amina", "Guten Tag, ich möchte einen Schaden melden.",
                     "Bonjour, je voudrais déclarer un dégât."),
                    ("Berater", "Was ist passiert?", "Que s'est-il passé ?"),
                    ("Amina", "Es gibt einen Wasserschaden in meiner Wohnung.",
                     "Il y a un dégât des eaux dans mon appartement."),
                    ("Berater", "Wann ist das passiert?", "Quand cela s'est-il passé ?"),
                    ("Amina", "Gestern.", "Hier."),
                    ("Berater", "Gut, ich leite die Schadensmeldung ein.",
                     "Bien, j'enregistre la déclaration."),
                ],
                explications=[
                    {"expression": "einen Schaden melden",
                     "sens": "déclarer un dégât",
                     "note": "verbe + accusatif."},
                    {"expression": "Es gibt …", "sens": "il y a…",
                     "note": "présentatif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["der Kontoeröffnung", "die Kontoeröffnung", "dernier élément."],
            ["Wo wartest du auf?", "Worauf wartest du?", "worauf."],
        ],
        resume=(
            "Mots composés : le dernier élément donne le genre (Kontoeröffnung, "
            "Versicherungsgesellschaft, Verwendungszweck). Contrat : Laufzeit, "
            "Kündigungsfrist, Beitrag, Leistung. Verbes : abschließen, verlängern, vergleichen."
        ),
        essentiel=[
            "Le dernier élément du mot composé donne le genre.",
            "Questions : worauf / wovon / auf wen / von wem.",
            "Contrat : Laufzeit, Kündigungsfrist, Beitrag.",
            "Verbes : abschließen, verlängern, kündigen.",
        ],
        expressions=[
            "Was ist der Verwendungszweck ? — Quel est l'objet ?",
            "Die Laufzeit ist ein Jahr. — La durée est un an.",
            "Ich beschwere mich über … — Je me plains de…",
            "Ich schließe einen Vertrag ab. — Je conclus un contrat.",
        ],
    ),
]

EXERCICES = [
    exercice("u13-l01-ex01", "u13", "u13-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Bank", "la banque"], ["das Konto", "le compte"],
                 ["die Karte", "la carte"], ["das Geld", "l'argent"],
                 ["die Überweisung", "le transfert"], ["die Gebühr", "les frais"],
                 ["der Kontostand", "le solde"], ["die Versicherung", "l'assurance"],
                 ["der Vertrag", "le contrat"], ["die Rechnung", "la facture"],
             ], "Vérifiez l'article.")]),
    exercice("u13-l01-ex02", "u13", "u13-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["transférer", "überweisen"], ["retirer", "abheben"],
                 ["verser", "einzahlen"], ["ouvrir", "öffnen"],
                 ["résilier", "kündigen"], ["assurer", "versichern"],
                 ["signer", "unterschreiben"], ["payer", "zahlen"],
                 ["recommander", "empfehlen"], ["la cotisation", "der Beitrag"],
             ], "Pensez à l'article.")]),
    exercice("u13-l01-ex03", "u13", "u13-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist offen. (Bank)",
                  ["Bank", "Banken", "Banks"], 0, "singulier : die."),
              qcm("Das ___ ist neu. (Konto)",
                  ["Konto", "Konten", "Kontos"], 0, "singulier : das."),
              qcm("Die ___ ist hoch. (Gebühr)",
                  ["Gebühr", "Gebühren", "Gebührs"], 0, "singulier : die."),
              qcm("Der ___ ist niedrig. (Kontostand)",
                  ["Kontostand", "Kontostände", "Kontostands"], 0, "singulier."),
              qcm("Der ___ ist teuer. (Vertrag)",
                  ["Vertrag", "Verträge", "Vertrags"], 0, "singulier.")]),
    exercice("u13-l01-ex04", "u13", "u13-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ 100 Euro. (überweisen)",
                         ["überweise"], "1re personne."),
              completion("Ich ___ Geld ___. (abheben)",
                         ["hebe", "ab"], "séparable."),
              completion("Ich ___ 50 Euro ___. (einzahlen)",
                         ["zahle", "ein"], "séparable."),
              completion("Ich ___ den Vertrag ___. (abschließen)",
                         ["schließe", "ab"], "séparable.")]),
    exercice("u13-l02-ex01", "u13", "u13-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich informiere mich ___ die Kontoeröffnung. (über)",
                  ["über", "für", "an"], 0, "über + acc."),
              qcm("Ich beschwere mich ___ die Gebühr. (über)",
                  ["über", "an", "für"], 0, "über + acc."),
              qcm("Ich zahle ___ der Karte. (mit)",
                  ["mit", "über", "für"], 0, "mit + datif."),
              qcm("___ wartest du? (worauf)",
                  ["Worauf", "Wovon", "Wofür"], 0, "auf + acc."),
              qcm("___ sprichst du? (wovon)",
                  ["Wovon", "Worauf", "Wofür"], 0, "von + datif.")]),
    exercice("u13-l02-ex02", "u13", "u13-l02", "completion",
             "Complétez avec la préposition ou le pronom.",
             [completion("Ich informiere mich ___ die Kontoeröffnung. (über)",
                         ["über"], "über + acc."),
              completion("Ich beschwere mich ___ die Gebühr. (über)",
                         ["über"], "über + acc."),
              completion("Ich zahle ___ der Karte. (mit)",
                         ["mit"], "mit + datif."),
              completion("___ wartest du? (worauf)",
                         ["Worauf"], "sur quoi.")]),
    exercice("u13-l02-ex03", "u13", "u13-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / informiere / mich / über / die / Kontoeröffnung",
                    ["Ich informiere mich über die Kontoeröffnung."], "über."),
              ordre("ich / überweise / 100 / Euro",
                    ["Ich überweise 100 Euro."], "transfert."),
              ordre("ich / hebe / Geld / ab",
                    ["Ich hebe Geld ab."], "retrait."),
              ordre("ich / zahle / 50 / Euro / ein",
                    ["Ich zahle 50 Euro ein."], "versement.")]),
    exercice("u13-l02-ex04", "u13", "u13-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich informiere mich über die Kontoeröffnung.",
                         ["Je m'informe sur l'ouverture de compte."], "über."),
              traduction("Ich überweise 100 Euro.",
                         ["Je transfère 100 euros."], "überweisen."),
              traduction("Der Kontostand ist niedrig.",
                         ["Le solde est bas."], "Kontostand.")]),
    exercice("u13-l02-ex05", "u13", "u13-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je transfère 100 euros.",
                         ["Ich überweise 100 Euro.", "Ich überweise 100 Euro"],
                         "überweisen."),
              traduction("Je retire de l'argent.",
                         ["Ich hebe Geld ab.", "Ich hebe Geld ab"], "abheben."),
              traduction("Qu'attends-tu ?",
                         ["Worauf wartest du?", "Worauf wartest du"], "worauf.")]),
    exercice("u13-l02-ex06", "u13", "u13-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Die Kontoeröffnung ist schnell. Der Verwendungszweck ist wichtig. » — Que faut-il indiquer ?",
                  ["L'objet du transfert", "Le solde", "La carte"], 0,
                  "Verwendungszweck."),
              qcm("Comment est l'ouverture de compte ?",
                  ["Rapide", "Lente", "Difficile"], 0, "schnell."),
              qcm("« Die Kontoeröffnung » — le genre est :",
                  ["féminin (dernier élément : Eröffnung)", "masculin", "neutre"], 0,
                  "die Eröffnung.")]),
    exercice("u13-l02-ex07", "u13", "u13-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich überweise 100 Euro. »",
                     ["Ich überweise 100 Euro.", "Ich überweise 100 Euro"], "transfert."),
              dictee("Écoute : « Worauf wartest du? »",
                     ["Worauf wartest du?", "Worauf wartest du"], "question."),
              dictee("Écoute : « Die Gebühr ist hoch. »",
                     ["Die Gebühr ist hoch.", "Die Gebühr ist hoch"], "frais.")]),
    exercice("u13-l03-ex01", "u13", "u13-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist der Verwendungszweck? (Was)",
                         ["Was"], "question."),
              completion("Ich überweise 200 Euro ___ dein Konto. (auf)",
                         ["auf"], "sur."),
              completion("Die ___ ist zu hoch. (Gebühr)",
                         ["Gebühr"], "frais."),
              completion("Ich ___ mich über die Bedingungen. (informieren)",
                         ["informiere"], "über.")]),
    exercice("u13-l03-ex02", "u13", "u13-l03", "expression-ecrite",
             "Écrivez un message à la banque pour une question.",
             [production("Écrivez un message à la banque : ouverture de compte, question sur les frais.",
                         "Guten Tag, ich interessiere mich für eine Kontoeröffnung. Wie hoch sind die Gebühren?",
                         ["ich interessiere mich für", "gebühren"],
                         "Utilisez sich informieren über.",
                         "Relisez.")]),
    exercice("u13-l03-ex03", "u13", "u13-l03", "expression-orale",
             "Préparez une présentation orale sur les assurances.",
             [production("Présentez deux assurances et leurs conditions.",
                         "Ich habe eine Versicherung. Die Laufzeit ist … . Der Beitrag ist … .",
                         ["ich habe eine versicherung", "laufzeit", "beitrag"],
                         "Utilisez les mots composés.",
                         "Parlez lentement.")]),
    exercice("u13-l03-ex04", "u13", "u13-l03", "mise-en-situation",
             "Mise en situation : vous êtes à la banque.",
             [production("Demandez des informations sur l'ouverture d'un compte.",
                         "Guten Tag, ich möchte ein Konto eröffnen. Was brauche ich?",
                         ["ich möchte ein konto eröffnen", "was brauche ich"],
                         "Utilisez worauf / wovon.",
                         "Jouez la scène.")]),
    exercice("u13-l03-ex05", "u13", "u13-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 13.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich informiere mich über die Kontoeröffnung.",
                   "Ich informiere mich für die Kontoeröffnung.",
                   "Ich informiere mich an die Kontoeröffnung."], 0, "über + acc."),
              qcm("« Worauf wartest du ? » signifie :",
                  ["qu'attends-tu ?", "de quoi parles-tu ?", "pour quoi ?"], 0, "worauf."),
              completion("Ich überweise 100 Euro ___ dein Konto. (auf)",
                         ["auf"], "sur."),
              traduction("Les frais sont élevés.",
                         ["Die Gebühr ist hoch.", "Die Gebühr ist hoch"], "Gebühr."),
              qcm("« die Kontoeröffnung » est féminin parce que :",
                  ["Eröffnung est féminin", "Konto est féminin", "le mot est composé"],
                  0, "dernier élément.")]),
]

MODULE = [module(
    cle=CLE, numero=13, genre="unite",
    titre_de="Banken und Versicherungen", titre_fr="Banques et assurances",
    resume_fr=(
        "Faire des opérations bancaires, comprendre les informations sur les "
        "comptes et conclure une assurance. Grammaire : Verben mit Präpositionen "
        "Teil 2, worauf/wovon/auf wen/von wem, Komposita."
    ),
    objectifs=[
        "Faire des opérations bancaires de base et demander des informations sur les comptes.",
        "Comprendre les informations sur les offres et les conditions.",
        "Conclure une assurance et comprendre un contrat simple.",
        "Employer les questions worauf/wovon/auf wen/von wem.",
    ],
    grammaire=("Verben mit Präpositionen, Teil 2\nworauf / wovon / auf wen / von wem\nKomposita"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="13",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 13 — Banken und Versicherungen",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich überweise 100 Euro. »",
                    ["Ich überweise 100 Euro.", "Ich überweise 100 Euro"],
                    "transfert."),
             dictee("Écoute : « Worauf wartest du? »",
                    ["Worauf wartest du?", "Worauf wartest du"], "question."),
             qcm("Écoute : que signifie « die Kontoeröffnung » ?",
                 ["l'ouverture de compte", "la fermeture du compte",
                  "le transfert"], 0, "Eröffnung."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Die Laufzeit ist ein Jahr. Die Kündigungsfrist beträgt drei Monate. » — Quelle est la durée ?",
                 ["Un an", "Un mois", "Trois ans"], 0, "Laufzeit."),
             qcm("Que signifie « Worauf wartest du ? » ?",
                 ["qu'attends-tu ?", "de quoi parles-tu ?", "pour qui ?"], 0, "worauf."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez un message à la banque pour une question sur les frais.",
                       "Guten Tag, ich interessiere mich für eine Kontoeröffnung. Wie hoch sind die Gebühren?",
                       ["ich interessiere mich für", "gebühren"],
                       "Utilisez worauf/wovon.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Présentez deux assurances et leurs conditions.",
                       "Ich habe eine Versicherung. Die Laufzeit ist … . Der Beitrag ist … .",
                       ["ich habe eine versicherung", "laufzeit", "beitrag"],
                       "Utilisez les mots composés.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
