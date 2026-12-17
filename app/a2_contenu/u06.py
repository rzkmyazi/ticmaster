# -*- coding: utf-8 -*-
"""Unité 6 — WOHNEN NACH WUNSCH (Le logement idéal).

Thème du manuel : le logement idéal.
Objectifs : parler de son logement · comprendre des annonces immobilières ·
chercher un appartement · parler d'un déménagement · décrire son voisinage ·
présenter son appartement · raconter une expérience liée au logement.

Grammaire du sommaire : das Verb lassen · reflexive Verben · die Verben
legen/liegen und stellen/stehen.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u06"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Wohnungsanzeigen verstehen",
        titre_fr="Comprendre une annonce immobilière",
        objectifs=[
            "Nommer les pièces, les meubles et les caractéristiques d'un logement.",
            "Distinguer legen/liegen et stellen/stehen.",
            "Lire une annonce simple.",
        ],
        intro=(
            "Chercher un appartement en Allemagne commence par les annonces : "
            "**2 Zi., EG, 65 m², 850 € kalt**. Il faut aussi savoir dire où sont "
            "les meubles : **Das Buch liegt auf dem Tisch**, **Ich lege das Buch "
            "auf den Tisch**. Deux paires de verbes, deux nuances : poser à "
            "l'horizontal / être à l'horizontal, poser à la verticale / être à la "
            "verticale."
        ),
        grammaire=[
            grammaire(
                titre="1. legen / liegen et stellen / stehen",
                texte=(
                    "**legen** = poser à l'horizontal ; **liegen** = être à "
                    "l'horizontal. **stellen** = poser à la verticale ; **stehen** "
                    "= être à la verticale.\n\n"
                    "**Ich lege das Buch auf den Tisch.** (je pose le livre sur "
                    "la table) — **Das Buch liegt auf dem Tisch.** (le livre est "
                    "sur la table)\n"
                    "**Ich stelle die Flasche in den Kühlschrank.** (je mets la "
                    "bouteille dans le frigo) — **Die Flasche steht im "
                    "Kühlschrank.** (la bouteille est dans le frigo)\n\n"
                    "legen/stellen exigent l'**accusatif** (wohin), liegen/stehen "
                    "le **datif** (wo)."
                ),
                tableau={
                    "entetes": ["Verbe", "Sens", "Cas", "Exemple"],
                    "lignes": [
                        ["legen", "poser (horizontal)", "accusatif",
                         "Ich lege die Zeitung auf den Tisch."],
                        ["liegen", "être (horizontal)", "datif",
                         "Die Zeitung liegt auf dem Tisch."],
                        ["stellen", "poser (vertical)", "accusatif",
                         "Ich stelle die Vase auf den Tisch."],
                        ["stehen", "être (vertical)", "datif",
                         "Die Vase steht auf dem Tisch."],
                    ],
                },
                exemples=[
                    ["Ich lege das Buch auf das Sofa.",
                     "Je pose le livre sur le canapé.", "legen + accusatif"],
                    ["Das Buch liegt auf dem Sofa.",
                     "Le livre est sur le canapé.", "liegen + datif"],
                    ["Ich stelle die Lampe neben das Sofa.",
                     "Je mets la lampe à côté du canapé.", "stellen + accusatif"],
                    ["Die Lampe steht neben dem Sofa.",
                     "La lampe est à côté du canapé.", "stehen + datif"],
                    ["Er legt die Schlüssel auf den Tisch.",
                     "Il pose les clés sur la table.", "legen, pluriel"],
                ],
                erreurs=[
                    ["Das Buch liegt auf den Tisch.",
                     "Das Buch liegt auf dem Tisch.",
                     "position → datif."],
                    ["Ich stelle das Buch auf dem Tisch.",
                     "Ich stelle das Buch auf den Tisch.",
                     "mouvement → accusatif."],
                    ["Ich lege die Vase auf dem Tisch.",
                     "Ich stelle die Vase auf den Tisch.",
                     "une vase est posée à la verticale : stellen."],
                ],
                comparaison=(
                    "En français, « poser » et « être » ne se distinguent pas "
                    "selon l'orientation. L'allemand le fait : c'est une "
                    "information très concrète."
                ),
                conseil="Posez la question : horizontal ou vertical ? mouvement ou position ?",
            ),
            grammaire(
                titre="2. Lire une annonce immobilière",
                texte=(
                    "Abréviations courantes : **Zi.** = Zimmer (pièces), **EG** = "
                    "Erdgeschoss (rez-de-chaussée), **OG** = Obergeschoss (étage), "
                    "**m²** = mètres carrés, **kalt** = charges non incluses, **warm** "
                    "= charges incluses, **NM** = Nebenkosten (charges). On dit "
                    "**die Miete** (le loyer), **die Kaution** (la caution), **der "
                    "Mietvertrag** (le bail)."
                ),
                tableau={
                    "entetes": ["Abréviation", "Sens"],
                    "lignes": [
                        ["2 Zi.", "2 pièces"],
                        ["EG", "rez-de-chaussesschussée"],
                        ["65 m²", "65 mètres carrés"],
                        ["850 € kalt", "loyer hors charges"],
                        ["120 € warm", "loyer charges comprises"],
                        ["NM", "charges"],
                    ],
                },
                exemples=[
                    ["Die Wohnung hat zwei Zimmer und eine Küche.",
                     "L'appartement a deux pièces et une cuisine.", "Zimmer"],
                    ["Die Miete ist 850 Euro kalt.",
                     "Le loyer est de 850 euros hors charges.", "kalt"],
                    ["Die Kaution beträgt drei Monatsmieten.",
                     "La caution est de trois mois de loyer.", "betragen"],
                    ["Das Apartment ist im EG.", "L'appartement est au rez-de-chaussée.",
                     "EG"],
                    ["Warm ist es 950 Euro.", "Charges comprises, c'est 950 euros.",
                     "warm"],
                ],
                erreurs=[
                    ["Die Miete ist 850 Euro kalt.", "Die Miete ist 850 Euro kalt.",
                     "correct ; kalt = charges non incluses."],
                ],
                conseil="Mémorisez les six abréviations : Zi., EG, OG, m², kalt, warm.",
            ),
        ],
        vocabulaire=[
            mot("die Wohnung (die Wohnungen)", "l'appartement",
                "Die Wohnung ist groß.", "L'appartement est grand."),
            mot("das Zimmer (die Zimmer)", "la pièce", "Wir haben drei Zimmer.",
                "Nous avons trois pièces."),
            mot("die Miete (die Mieten)", "le loyer", "Die Miete ist hoch.",
                "Le loyer est élevé."),
            mot("die Kaution (die Kauten / Kautionen)", "la caution",
                "Die Kaution ist drei Monatsmieten.", "La caution est trois mois de loyer."),
            mot("der Mietvertrag (die Mietverträge)", "le bail",
                "Der Mietvertrag ist lang.", "Le bail est long."),
            mot("die Küche (die Küchen)", "la cuisine", "Die Küche ist modern.",
                "La cuisine est moderne."),
            mot("das Bad (die Bäder)", "la salle de bain", "Das Bad ist klein.",
                "La salle de bain est petite."),
            mot("das Schlafzimmer (die Schlafzimmer)", "la chambre",
                "Das Schlafzimmer ist ruhig.", "La chambre est calme."),
            mot("das Wohnzimmer (die Wohnzimmer)", "le salon",
                "Das Wohnzimmer ist hell.", "Le salon est lumineux."),
            mot("der Balkon (die Balkone)", "le balcon", "Der Balkon ist groß.",
                "Le balcon est grand."),
            mot("der Keller (die Keller)", "la cave", "Der Keller ist kalt.",
                "La cave est froide."),
            mot("das Sofa (die Sofas)", "le canapé", "Das Sofa ist bequem.",
                "Le canapé est confortable."),
            mot("der Schrank (die Schränke)", "l'armoire", "Der Schrank ist groß.",
                "L'armoire est grande."),
            mot("die Lampe (die Lampen)", "la lampe", "Die Lampe ist hell.",
                "La lampe est lumineuse."),
            mot("legen", "poser (horizontal)", "Ich lege das Buch hin.",
                "Je pose le livre."),
            mot("liegen", "être (horizontal)", "Das Buch liegt da.", "Le livre est là."),
            mot("stellen", "poser (vertical)", "Ich stelle die Vase.",
                "Je pose le vase."),
            mot("stehen", "être (vertical)", "Die Vase steht dort.", "Le vase est là."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Wohnungsanzeige lesen",
                presentation="Amina lit une annonce à Leila.",
                situation="Chez Leila, un soir.",
                lignes=[
                    ("Amina", "Ich habe eine Anzeige gefunden: 2 Zi., EG, 65 m², 850 Euro kalt.",
                     "J'ai trouvé une annonce : 2 pièces, rez-de-chaussée, 65 m², 850 euros hors charges."),
                    ("Leila", "Ist die Wohnung groß genug?",
                     "L'appartement est-il assez grand ?"),
                    ("Amina", "65 m² sind okay. Sie hat ein Wohnzimmer, ein Schlafzimmer und eine Küche.",
                     "65 m², c'est correct. Il y a un salon, une chambre et une cuisine."),
                    ("Leila", "Und ein Bad?", "Et une salle de bain ?"),
                    ("Amina", "Ja, das Bad ist klein, aber modern.",
                     "Oui, la salle de bain est petite mais moderne."),
                    ("Leila", "Was kostet sie warm?", "Combien coûte-t-elle charges comprises ?"),
                    ("Amina", "950 Euro warm. Das ist ein bisschen teuer.",
                     "950 euros charges comprises. C'est un peu cher."),
                ],
                explications=[
                    {"expression": "2 Zi.", "sens": "deux pièces",
                     "note": "abréviation de Zimmer."},
                    {"expression": "warm", "sens": "charges comprises",
                     "note": "opposé de kalt."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "Tür"]},
                ],
            ),
            dialogue(
                titre="Die Wohnung besichtigen",
                presentation="Amina visite un appartement avec le propriétaire.",
                situation="Un samedi matin.",
                lignes=[
                    ("Herr Müller", "Das ist das Wohnzimmer. Es ist sehr hell.",
                     "Voici le salon. Il est très lumineux."),
                    ("Amina", "Das ist schön. Und wo ist die Küche?",
                     "C'est bien. Et où est la cuisine ?"),
                    ("Herr Müller", "Die Küche ist hier. Der Kühlschrank steht in der Ecke.",
                     "La cuisine est ici. Le frigo est dans le coin."),
                    ("Amina", "Verstehe. Und das Schlafzimmer?",
                     "Je comprends. Et la chambre ?"),
                    ("Herr Müller", "Das Schlafzimmer ist neben dem Bad. Der Schrank steht an der Wand.",
                     "La chambre est à côté de la salle de bain. L'armoire est contre le mur."),
                    ("Amina", "Danke. Ich denke noch nach und rufe Sie an.",
                     "Merci. Je réfléchis encore et je vous appelle."),
                ],
                explications=[
                    {"expression": "Ich denke noch nach", "sens": "je réfléchis encore",
                     "note": "nachdenken, séparable."},
                    {"expression": "an der Wand", "sens": "contre le mur",
                     "note": "position → datif."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": [" Küche", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« oy » arrondi.", "exemples": ["auch", "auf", "schauen"]},
        ],
        erreurs=[
            ["Das Buch liegt auf den Tisch.", "Das Buch liegt auf dem Tisch.",
             "position → datif."],
            ["Ich lege die Vase auf den Tisch.", "Ich stelle die Vase auf den Tisch.",
             "vertical → stellen."],
        ],
        resume=(
            "legen (poser horizontal, accusatif) / liegen (être horizontal, "
            "datif) ; stellen (poser vertical, accusatif) / stehen (être "
            "vertical, datif). Annonce : Zi., EG, m², kalt, warm, NM."
        ),
        essentiel=[
            "legen ↔ liegen ; stellen ↔ stehen.",
            "Annonces : Zi., EG, m², kalt, warm, NM.",
            "Vocabulaire : die Miete, die Kaution, der Mietvertrag, das Zimmer.",
            "Pièces : Küche, Bad, Schlafzimmer, Wohnzimmer.",
        ],
        expressions=[
            "Die Wohnung hat zwei Zimmer. — L'appartement a deux pièces.",
            "Was kostet sie warm ? — Combien charges comprises ?",
            "Das ist ein bisschen teuer. — C'est un peu cher.",
            "Ich denke noch nach. — Je réfléchis encore.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Eine Wohnung suchen — das Verb lassen",
        titre_fr="Chercher un appartement — le verbe lassen",
        objectifs=[
            "Employer lassen avec un infinitif.",
            "Parler de démarches (visite, contrat, caution).",
            "Raconter une expérience de recherche.",
        ],
        intro=(
            "Quand on cherche un appartement, on fait faire des choses : on "
            "**laisse** visiter, on **fait** réparer, on **laisse** signer le "
            "contrat. Le verbe **lassen** est partout : il signifie « laisser, "
            "faire » et se construit avec un infinitif à la fin."
        ),
        grammaire=[
            grammaire(
                titre="1. lassen + infinitif",
                texte=(
                    "**lassen** signifie « laisser » ou « faire faire » : **Ich "
                    "lasse meine Wohnung reparieren.** (je fais réparer mon "
                    "appartement). Construction : sujet + conjugaison de **lassen** "
                    "+ complément + **infinitif** à la fin.\n\n"
                    "Au présent : **ich lasse, du lässt, er lässt, wir lassen, "
                    "ihr lasst, sie lassen**. Prétérit : **ich ließ**. Participe : "
                    "**gelassen**.\n\n"
                    "Avec un objet personnel, on peut utiliser le datif : **Ich "
                    "lasse mir die Wohnung zeigen.** (je me fais montrer l'appartement)."
                ),
                tableau={
                    "entetes": ["Personne", "Présent", "Exemple"],
                    "lignes": [
                        ["ich", "lasse", "Ich lasse die Wohnung reinigen."],
                        ["du", "lässt", "Du lässt dir helfen."],
                        ["er", "lässt", "Er lässt den Schlüssel machen."],
                        ["wir", "lassen", "Wir lassen uns die Wohnung zeigen."],
                        ["ihr", "lasst", "Ihr lasst das reparieren."],
                        ["sie", "lassen", "Sie lassen den Vertrag prüfen."],
                    ],
                },
                exemples=[
                    ["Ich lasse mir die Wohnung zeigen.",
                     "Je me fais montrer l'appartement.", "lassen + datif + infinitif"],
                    ["Wir lassen den Mietvertrag prüfen.",
                     "Nous faisons vérifier le bail.", "prüfen lassen"],
                    ["Er lässt die Küche renovieren.",
                     "Il fait rénover la cuisine.", "renovieren"],
                    ["Ich lasse den Schlüssel machen.",
                     "Je fais faire la clé.", "machen lassen"],
                    ["Sie lässt sich die Kaution erstatten.",
                     "Elle se fait rembourser la caution.", "erstatten lassen"],
                ],
                erreurs=[
                    ["Ich lasse mir die Wohnung zeigen.", "Ich lasse mir die Wohnung zeigen.",
                     "correct ; datif : mir."],
                    ["Ich lasse die Wohnung zeige.", "Ich lasse die Wohnung zeigen.",
                     "infinitif, pas conjugaison."],
                    ["Ich lasse reparieren die Wohnung.", "Ich lasse die Wohnung reparieren.",
                     "l'infinitif est à la fin, le complément avant."],
                ],
                comparaison=(
                    "En français, « faire réparer » utilise un verbe causatif. En "
                    "allemand, lassen + infinitif remplit exactement ce rôle."
                ),
                conseil="lassen + [complément] + infinitif à la fin.",
            ),
            grammaire(
                titre="2. Les démarches : Visite, Vertrag, Kaution",
                texte=(
                    "Étapes : **die Besichtigung** (la visite), **der Besichtigungstermin** "
                    "(le rendez-vous de visite), **der Mietvertrag** (le bail), "
                    "**die Kaution** (la caution), **die Unterschrift** (la "
                    "signature), **die Wohnungsgeberbestätigung** (l'attestation "
                    "du bailleur). On dit **einen Termin vereinbaren** (fixer un "
                    "rendez-vous), **den Vertrag unterschreiben** (signer le "
                    "contrat), **die Kaution zahlen** (payer la caution)."
                ),
                tableau={
                    "entetes": ["Étape", "Allemand"],
                    "lignes": [
                        ["visite", "die Besichtigung"],
                        ["rendez-vous de visite", "der Besichtigungstermin"],
                        ["bail", "der Mietvertrag"],
                        ["caution", "die Kaution"],
                        ["signature", "die Unterschrift"],
                        ["fixer un rendez-vous", "einen Termin vereinbaren"],
                    ],
                },
                exemples=[
                    ["Ich habe morgen eine Besichtigung.",
                     "J'ai une visite demain.", "Besichtigung"],
                    ["Wir vereinbaren einen Termin für die Besichtigung.",
                     "Nous fixons un rendez-vous pour la visite.", "vereinbaren"],
                    ["Der Mietvertrag ist für zwei Jahre.",
                     "Le bail est pour deux ans.", "Mietvertrag"],
                    ["Ich zahle die Kaution auf das Konto.",
                     "Je paie la caution sur le compte.", "zahlen auf"],
                    ["Bitte unterschreiben Sie hier.", "Signez ici, s'il vous plaît.",
                     "unterschreiben"],
                ],
                erreurs=[
                    ["Ich unterschreibe den Vertrag.", "Ich unterschreibe den Vertrag.",
                     "correct ; unterschreiben + accusatif."],
                ],
                conseil="Trois verbes : vereinbaren, unterschreiben, zahlen.",
            ),
        ],
        vocabulaire=[
            mot("die Besichtigung (die Besichtigungen)", "la visite",
                "Die Besichtigung ist um zehn.", "La visite est à dix heures."),
            mot("der Besichtigungstermin (die Besichtigungstermine)", "le rendez-vous de visite",
                "Der Termin ist morgen.", "Le rendez-vous est demain."),
            mot("der Mietvertrag (die Mietverträge)", "le bail",
                "Der Mietvertrag ist unterschrieben.", "Le bail est signé."),
            mot("die Kaution (die Kautionen)", "la caution", "Die Kaution ist hoch.",
                "La caution est élevée."),
            mot("die Unterschrift (die Unterschriften)", "la signature",
                "Deine Unterschrift fehlt.", "Ta signature manque."),
            mot("die Nachbarschaft (die Nachbarschaften)", "le voisinage",
                "Die Nachbarschaft ist ruhig.", "Le voisinage est calme."),
            mot("der Nachbar / die Nachbarin", "le voisin / la voisine",
                "Mein Nachbar ist freundlich.", "Mon voisin est gentil."),
            mot("die Umzug (die Umzüge)", "le déménagement",
                "Der Umzug ist anstrengend.", "Le déménagement est fatigant."),
            mot("der Umzugskarton (die Umzugskartons)", "le carton de déménagement",
                "Die Kartons sind schwer.", "Les cartons sont lourds."),
            mot("die Wohnungsgeberbestätigung", "l'attestation du bailleur",
                "Ich brauche die Bestätigung.", "J'ai besoin de l'attestation."),
            mot("vereinbaren", "fixer (un rendez-vous)", "Wir vereinbaren einen Termin.",
                "Nous fixons un rendez-vous."),
            mot("unterschreiben", "signer", "Ich unterschreibe den Vertrag.",
                "Je signe le bail."),
            mot("renovieren", "rénover", "Wir lassen die Küche renovieren.",
                "Nous faisons rénover la cuisine."),
            mot("reparieren", "réparer", "Ich lasse das Bad reparieren.",
                "Je fais réparer la salle de bain."),
            mot("umziehen", "déménager", "Wir ziehen nächsten Monat um.",
                "Nous déménageons le mois prochain."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Besichtigungstermin vereinbaren",
                presentation="Amina téléphone pour une visite.",
                situation="Au téléphone, un mardi.",
                lignes=[
                    ("Amina", "Guten Tag, ich interessiere mich für Ihre Wohnung. Können wir einen Besichtigungstermin vereinbaren?",
                     "Bonjour, votre appartement m'intéresse. Peut-on fixer une visite ?"),
                    ("Herr Müller", "Guten Tag. Ja, wann passt es Ihnen?",
                     "Bonjour. Oui, quand vous convient-il ?"),
                    ("Amina", "Am Samstag um zehn? Ich lasse mir die Wohnung zeigen.",
                     "Samedi à dix heures ? Je me fais montrer l'appartement."),
                    ("Herr Müller", "Das passt. Bitte bringen Sie Ihre Unterlagen mit.",
                     "Ça convient. Apportez vos documents, s'il vous plaît."),
                    ("Amina", "Natürlich. Vielen Dank!", "Bien sûr. Merci beaucoup !"),
                ],
                explications=[
                    {"expression": "wann passt es Ihnen?",
                     "sens": "quand vous convient-il ?",
                     "note": "passen + datif."},
                    {"expression": "Ich lasse mir die Wohnung zeigen.",
                     "sens": "je me fais montrer l'appartement",
                     "note": "lassen + datif + infinitif."},
                ],
                prononciation=[
                    {"son": "ss / ß", "explication": "« ss » et « ß » se prononcent « s ».",
                     "exemples": ["passt", "muss", "Straße"]},
                ],
            ),
            dialogue(
                titre="Der Mietvertrag",
                presentation="Amina signe le bail avec le propriétaire.",
                situation="Dans l'agence, un vendredi.",
                lignes=[
                    ("Herr Müller", "Hier ist der Mietvertrag. Bitte lesen Sie ihn.",
                     "Voici le bail. Lisez-le, s'il vous plaît."),
                    ("Amina", "Die Miete ist 850 Euro kalt, und die Kaution sind drei Monatsmieten.",
                     "Le loyer est 850 euros hors charges, et la caution est trois mois de loyer."),
                    ("Herr Müller", "Richtig. Die Nebenkosten sind etwa 100 Euro.",
                     "Exact. Les charges sont environ 100 euros."),
                    ("Amina", "Gut. Ich lasse den Vertrag von meiner Schwester prüfen.",
                     "Bien. Je fais vérifier le contrat par ma sœur."),
                    ("Herr Müller", "Kein Problem. Unterschreiben Sie hier.",
                     "Pas de problème. Signez ici."),
                    ("Amina", "Danke. Wann ziehe ich ein?",
                     "Merci. Quand emménage-je ?"),
                    ("Herr Müller", "Am ersten des Monats.", "Le premier du mois."),
                ],
                explications=[
                    {"expression": "Die Nebenkosten", "sens": "les charges",
                     "note": "NM = Nebenkosten."},
                    {"expression": "Wann ziehe ich ein?", "sens": "quand emménage-je ?",
                     "note": "einziehen, séparable."},
                ],
                prononciation=[
                    {"son": "tz", "explication": "« ts ».", "exemples": ["Konzern", "setzen", "Platz"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "beide"]},
        ],
        erreurs=[
            ["Ich lasse die Wohnung zeige.", "Ich lasse die Wohnung zeigen.",
             "infinitif à la fin."],
            ["Ich lasse reparieren die Wohnung.", "Ich lasse die Wohnung reparieren.",
             "l'infinitif à la fin."],
        ],
        resume=(
            "**lassen** + complément + infinitif à la fin : faire faire. Démarches : "
            "die Besichtigung, der Besichtigungstermin, der Mietvertrag, die "
            "Kaution, unterschreiben, vereinbaren."
        ),
        essentiel=[
            "lassen + infinitif à la fin.",
            "Ich lasse mir die Wohnung zeigen.",
            "Démarches : Besichtigung, Mietvertrag, Kaution, Unterschrift.",
            "Verbes : vereinbaren, unterschreiben, renovieren, reparieren.",
        ],
        expressions=[
            "Ich lasse mir die Wohnung zeigen. — Je me fais montrer l'appartement.",
            "Können wir einen Termin vereinbaren ? — Peut-on fixer un rendez-vous ?",
            "Bitte unterschreiben Sie hier. — Signez ici, s'il vous plaît.",
            "Wann ziehe ich ein ? — Quand emménage-je ?",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Umzug und Nachbarn — reflexive Verben",
        titre_fr="Déménagement et voisins — verbes réflexifs",
        objectifs=[
            "Employer les verbes réflexifs au présent et au Perfekt.",
            "Parler de son voisinage.",
            "Raconter une expérience liée au logement.",
        ],
        intro=(
            "Après le déménagement, on s'installe : **ich richte mich ein**, **ich "
            "freue mich auf die Nachbarn**, **ich habe mich an alles gewöhnt**. Les "
            "verbes réflexifs sont fréquents dans ce chapitre, et leur pronom "
            "change selon la personne."
        ),
        grammaire=[
            grammaire(
                titre="1. Les verbes réflexifs",
                texte=(
                    "Un verbe réflexif porte un pronom qui renvoie au sujet : "
                    "**mich** (je me), **dich** (tu te), **sich** (il/elle se), "
                    "**uns** (nous nous), **euch** (vous vous), **sich** (ils se / "
                    "on se).\n\n"
                    "Présent : **Ich freue mich**, **du freust dich**, **er "
                    "freut sich**, **wir freuen uns**. Perfekt : **Ich habe mich "
                    "gefreut** (participe à la fin, le pronom avant l'auxiliaire).\n\n"
                    "Certains verbes exigent le datif : **Ich muss mir das "
                    "anziehen** (je dois m'habiller ? non : ich ziehe mich an)."
                ),
                tableau={
                    "entetes": ["Personne", "Pronom", "Exemple"],
                    "lignes": [
                        ["ich", "mich", "Ich freue mich auf den Umzug."],
                        ["du", "dich", "Freust du dich auf die Nachbarn?"],
                        ["er/sie/es", "sich", "Er wöhnt sich schnell ein."],
                        ["wir", "uns", "Wir freuen uns auf die neue Wohnung."],
                        ["ihr", "euch", "Freut ihr euch?"],
                        ["sie/Sie", "sich", "Sie haben sich gut eingelebt."],
                    ],
                },
                exemples=[
                    ["Ich freue mich auf die neue Wohnung.",
                     "Je me réjouis à l'idée du nouvel appartement.", "sich freuen auf"],
                    ["Er hat sich gut eingelebt.",
                     "Il s'est bien installé.", "sich einleben, Perfekt"],
                    ["Wir müssen uns an die Nachbarschaft gewöhnen.",
                     "Nous devons nous habituer au voisinage.", "sich gewöhnen an"],
                    ["Ich richte mich heute ein.",
                     "Je m'installe aujourd'hui.", "sich einrichten"],
                    ["Hast du dich an die neue Stadt gewöhnt?",
                     "T'es-tu habitué à la nouvelle ville ?", "gewöhnen + accusatif"],
                ],
                erreurs=[
                    ["Ich freue mich auf der Umzug.", "Ich freue mich auf den Umzug.",
                     "sich freuen auf + accusatif."],
                    ["Ich habe mich gefreut auf den Umzug.", "Ich habe mich auf den Umzug gefreut.",
                     "l'infinitif/participe reste à la fin, la préposition se place avant."],
                ],
                comparaison=(
                    "En français, « je me réjouis » est un verbe pronominal. "
                    "L'allemand fonctionne pareil, mais le pronom change selon la "
                    "personne (mich, dich, sich…), pas comme « me, te, se »."
                ),
                conseil="Repérez la préposition du verbe : sich freuen auf (+acc.), sich gewöhnen an (+acc.), sich kümmern um (+acc.).",
            ),
            grammaire(
                titre="2. Parler du voisinage et s'installer",
                texte=(
                    "Voisinage : **der Nachbar / die Nachbarin**, **die "
                    "Nachbarschaft**, **der Stadtteil** (le quartier), **die "
                    "Umgebung** (les environs). S'installer : **einziehen** "
                    "(emménager), **sich einrichten** (s'installer), **sich "
                    "einleben** (s'intégrer), **nachbarn** (voisiner)."
                ),
                tableau={
                    "entetes": ["Allemand", "Français"],
                    "lignes": [
                        ["der Nachbar", "le voisin"],
                        ["die Nachbarin", "la voisine"],
                        ["die Nachbarschaft", "le voisinage"],
                        ["der Stadtteil", "le quartier"],
                        ["die Umgebung", "les environs"],
                        ["einziehen", "emménager"],
                        ["sich einrichten", "s'installer"],
                    ],
                },
                exemples=[
                    ["Meine Nachbarn sind sehr freundlich.",
                     "Mes voisins sont très gentils.", "Nachbarn, pluriel"],
                    ["Die Umgebung ist ruhig.", "Les environs sont calmes.", "Umgebung"],
                    ["Wir ziehen nächste Woche ein.",
                     "Nous emménageons la semaine prochaine.", "einziehen"],
                    ["Sie hat sich gut eingelebt.",
                     "Elle s'est bien intégrée.", "sich einleben"],
                    ["Der Stadtteil hat viele Parks.",
                     "Le quartier a beaucoup de parcs.", "Stadtteil"],
                ],
                erreurs=[
                    ["Ich ziehe ein nächste Woche.", "Ich ziehe nächste Woche ein.",
                     "séparable : ein à la fin."],
                ],
                conseil="einzug = einziehen ; Auszug = umziehen/ausziehen.",
            ),
        ],
        vocabulaire=[
            mot("der Nachbar / die Nachbarin", "le voisin / la voisine",
                "Mein Nachbar hilft mir.", "Mon voisin m'aide."),
            mot("die Nachbarschaft (die Nachbarschaften)", "le voisinage",
                "Die Nachbarschaft ist ruhig.", "Le voisinage est calme."),
            mot("der Stadtteil (die Stadtteile)", "le quartier",
                "Der Stadtteil ist grün.", "Le quartier est vert."),
            mot("die Umgebung (die Umgebungen)", "les environs",
                "Die Umgebung ist schön.", "Les environs sont beaux."),
            mot("der Umzug (die Umzüge)", "le déménagement",
                "Der Umzug war anstrengend.", "Le déménagement était fatigant."),
            mot("der Umzugskarton (die Umzugskartons)", "le carton de déménagement",
                "Die Kartons sind schwer.", "Les cartons sont lourds."),
            mot("die Möbel (pluriel)", "les meubles", "Die Möbel sind neu.",
                "Les meubles sont neufs."),
            mot("der Teppich (die Teppiche)", "le tapis", "Der Teppich ist rot.",
                "Le tapis est rouge."),
            mot("die Garderobe (die Garderoben)", "le placard, l'entrée",
                "Die Garderobe ist klein.", "Le placard est petit."),
            mot("der Herd (die Herde)", "la cuisinière", "Der Herd ist neu.",
                "La cuisinière est neuve."),
            mot("einziehen", "emménager", "Wir ziehen morgen ein.",
                "Nous emménageons demain."),
            mot("sich einrichten", "s'installer", "Ich richte mich ein.",
                "Je m'installe."),
            mot("sich einleben", "s'intégrer", "Sie lebt sich gut ein.",
                "Elle s'intègre bien."),
            mot("sich freuen auf", "se réjouir de", "Ich freue mich auf den Umzug.",
                "Je me réjouis du déménagement."),
            mot("sich gewöhnen an", "s'habituer à", "Ich gewöhne mich an die Stadt.",
                "Je m'habitue à la ville."),
        ],
        dialogues=[
            dialogue(
                titre="Der erste Tag in der neuen Wohnung",
                presentation="Amina raconte son installation à Leila.",
                situation="Un dimanche soir, au téléphone.",
                lignes=[
                    ("Leila", "Wie geht es dir in der neuen Wohnung?",
                     "Comment vas-tu dans le nouvel appartement ?"),
                    ("Amina", "Gut! Ich habe mich schon gut eingelebt.",
                     "Bien ! Je me suis déjà bien installée."),
                    ("Leila", "Hast du dich an die Nachbarschaft gewöhnt?",
                     "T'es-tu habituée au voisinage ?"),
                    ("Amina", "Ja, meine Nachbarn sind sehr freundlich. Sie helfen mir oft.",
                     "Oui, mes voisins sont très gentils. Ils m'aident souvent."),
                    ("Leila", "Freust du dich auf das neue Zimmer?",
                     "Te réjouis-tu à l'idée de la nouvelle pièce ?"),
                    ("Amina", "Sehr! Ich richte mich morgen ein.",
                     "Beaucoup ! Je m'installe demain."),
                ],
                explications=[
                    {"expression": "sich einleben", "sens": "s'installer, s'intégrer",
                     "note": "verbe réflexif."},
                    {"expression": "sich gewöhnen an", "sens": "s'habituer à",
                     "note": "an + accusatif."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "mich", "durch"]},
                ],
            ),
            dialogue(
                titre="Die Nachbarn kennenlernen",
                presentation="Amina rencontre sa voisine lors du déménagement.",
                situation="Dans l'escalier, samedi matin.",
                lignes=[
                    ("Frau Schneider", "Guten Tag, Sie sind die neue Mieterin, nicht wahr?",
                     "Bonjour, vous êtes la nouvelle locataire, n'est-ce pas ?"),
                    ("Amina", "Ja, ich heiße Amina. Ich bin gestern eingezogen.",
                     "Oui, je m'appelle Amina. J'ai emménagé hier hier."),
                    ("Frau Schneider", "Herzlich willkommen! Wenn Sie etwas brauchen, fragen Sie mich.",
                     "Bienvenue ! Si vous avez besoin de quelque chose, demandez-moi."),
                    ("Amina", "Danke, das ist sehr nett. Ich freue mich auf die Nachbarschaft.",
                     "Merci, c'est très gentil. Je me réjouis de découvrir le voisinage."),
                    ("Frau Schneider", "Es ist hier ruhig. Sie werden sich gut einleben.",
                     "C'est calme ici. Vous vous installerez bien."),
                ],
                explications=[
                    {"expression": "Herzlich willkommen!", "sens": "bienvenue !",
                     "note": "formule d'accueil."},
                    {"expression": "Sie werden sich gut einleben.",
                     "sens": "vous vous installerez bien",
                     "note": "futur + réflexif."},
                ],
                prononciation=[
                    {"son": "w", "explication": "« v ».", "exemples": ["willkommen", "wird", "wohnen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "g", "explication": "« g » dur, sauf -ig final.",
             "exemples": ["gut", "Tag", "wenig"]},
        ],
        erreurs=[
            ["Ich freue mich auf der Umzug.", "Ich freue mich auf den Umzug.",
             "sich freuen auf + accusatif."],
            ["Ich ziehe ein nächste Woche.", "Ich ziehe nächste Woche ein.",
             "séparable : ein à la fin."],
        ],
        resume=(
            "Verbes réflexifs : mich, dich, sich, uns, euch, sich. S'installer : "
            "einziehen, sich einrichten, sich einleben. S'adapter : sich freuen "
            "auf (+acc.), sich gewöhnen an (+acc.). Voisinage : der Nachbar, die "
            "Nachbarschaft, der Stadtteil."
        ),
        essentiel=[
            "Pronoms réflexifs : mich / dich / sich / uns / euch / sich.",
            "Perfekt : ich habe mich gefreut.",
            "sich freuen auf + accusatif ; sich gewöhnen an + accusatif.",
            "Vocabulaire : Nachbar, Nachbarschaft, Umzug, Möbel.",
        ],
        expressions=[
            "Ich freue mich auf … — Je me réjouis de …",
            "Ich lebe mich gut ein. — Je m'intègre bien.",
            "Herzlich willkommen! — Bienvenue !",
            "Ich habe mich gut eingelebt. — Je me suis bien installé.",
        ],
    ),
]

EXERCICES = [
    exercice("u06-l01-ex01", "u06", "u06-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Wohnung", "l'appartement"], ["das Zimmer", "la pièce"],
                 ["die Miete", "le loyer"], ["die Kaution", "la caution"],
                 ["der Mietvertrag", "le bail"], ["die Küche", "la cuisine"],
                 ["das Bad", "la salle de bain"], ["das Schlafzimmer", "la chambre"],
                 ["das Wohnzimmer", "le salon"], ["der Balkon", "le balcon"],
             ], "Vérifiez l'article.")]),
    exercice("u06-l01-ex02", "u06", "u06-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["poser (horizontal)", "legen"], ["être (horizontal)", "liegen"],
                 ["poser (vertical)", "stellen"], ["être (vertical)", "stehen"],
                 ["la cave", "der Keller"], ["l'armoire", "der Schrank"],
                 ["le canapé", "das Sofa"], ["la lampe", "die Lampe"],
                 ["le voisin", "der Nachbar"], ["le quartier", "der Stadtteil"],
             ], "Pensez à l'article.")]),
    exercice("u06-l01-ex03", "u06", "u06-l01", "articles-pluriels",
             "Choisissez le verbe et le cas corrects.",
             [qcm("Ich ___ das Buch auf ___ Tisch. (legen, accusatif)",
                  ["lege … den", "lege … dem", "stelle … den"], 0,
                  "horizontal → legen + accusatif."),
              qcm("Das Buch ___ auf ___ Tisch. (liegen, datif)",
                  ["liegt … dem", "liegt … den", "legt … dem"], 0, "position → datif."),
              qcm("Ich ___ die Vase auf ___ Tisch. (stellen, accusatif)",
                  ["stelle … den", "lege … den", "stelle … dem"], 0, "vertical → stellen."),
              qcm("Die Vase ___ auf ___ Tisch. (stehen, datif)",
                  ["steht … dem", "steht … den", "stellt … dem"], 0, "position → datif."),
              qcm("Er ___ die Schlüssel auf ___ Tisch. (legen)",
                  ["legt … den", "legt … dem", "stellt … den"], 0, "clés horizontalement.")]),
    exercice("u06-l01-ex04", "u06", "u06-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ das Buch auf den Tisch. (legen)",
                         ["lege"], "lege."),
              completion("Das Buch ___ auf dem Tisch. (liegen)",
                         ["liegt"], "liegt."),
              completion("Ich ___ die Vase auf den Tisch. (stellen)",
                         ["stelle"], "stelle."),
              completion("Die Vase ___ im Kühlschrank. (stehen)",
                         ["steht"], "steht.")]),
    exercice("u06-l02-ex01", "u06", "u06-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich lasse mir die Wohnung ___. (zeigen)",
                  ["zeigen", "zeige"], 0, "lassen + infinitif à la fin."),
              qcm("Wir lassen den Vertrag ___. (prüfen)",
                  ["prüfen", "prüft"], 0, "infinitif."),
              qcm("Er lässt die Küche ___. (renovieren)",
                  ["renovieren", "renoviert"], 0, "infinitif."),
              qcm("Ich freue mich ___ den Umzug. (auf)",
                  ["auf", "an", "für"], 0, "sich freuen auf + accusatif."),
              qcm("Ich gewöhne mich ___ die Stadt. (an)",
                  ["an", "auf", "für"], 0, "sich gewöhnen an + accusatif.")]),
    exercice("u06-l02-ex02", "u06", "u06-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Die Miete ist 850 Euro ___. (kalt)",
                         ["kalt"], "hors charges."),
              completion("Die ___ ist drei Monatsmieten. (Kaution)",
                         ["Kaution"], "la caution."),
              completion("Wir ___ einen Besichtigungstermin. (vereinbaren)",
                         ["vereinbaren"], "fixer."),
              completion("Bitte ___ Sie hier. (unterschreiben)",
                         ["unterschreiben"], "signer.")]),
    exercice("u06-l02-ex03", "u06", "u06-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / lege / das Buch / auf / den / Tisch",
                    ["Ich lege das Buch auf den Tisch."], "legen + accusatif."),
              ordre("das Buch / liegt / auf / dem / Tisch",
                    ["Das Buch liegt auf dem Tisch."], "liegen + datif."),
              ordre("ich / lasse / mir / die Wohnung / zeigen",
                    ["Ich lasse mir die Wohnung zeigen."], "lassen + datif."),
              ordre("ich / freue / mich / auf / den / Umzug",
                    ["Ich freue mich auf den Umzug."], "sich freuen auf.")]),
    exercice("u06-l02-ex04", "u06", "u06-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Das Buch liegt auf dem Tisch.",
                         ["Le livre est sur la table."], "liegen + datif."),
              traduction("Ich stelle die Vase auf den Tisch.",
                         ["Je pose le vase sur la table."], "stellen + accusatif."),
              traduction("Ich lasse mir die Wohnung zeigen.",
                         ["Je me fais montrer l'appartement."], "lassen.")]),
    exercice("u06-l02-ex05", "u06", "u06-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je pose le livre sur la table.",
                         ["Ich lege das Buch auf den Tisch.",
                          "Ich lege das Buch auf den Tisch"], "legen + accusatif."),
              traduction("Le livre est sur la table.",
                         ["Das Buch liegt auf dem Tisch.",
                          "Das Buch liegt auf dem Tisch"], "liegen + datif."),
              traduction("Je me réjouis du déménagement.",
                         ["Ich freue mich auf den Umzug.",
                          "Ich freue mich auf den Umzug"], "sich freuen auf.")]),
    exercice("u06-l02-ex06", "u06", "u06-l02", "comprehension-ecrite",
             "Lisez l'annonce et répondez.",
             [qcm("Texte : « 2 Zi., EG, 65 m², 850 € kalt, warm 950 €. Die Wohnung hat ein Wohnzimmer, ein Schlafzimmer, eine Küche und ein Bad. » — Combien de pièces ?",
                  ["2", "3", "4"], 0, "2 Zi."),
              qcm("Quel est le loyer charges comprises ?",
                  ["950 €", "850 €", "100 €"], 0, "warm = 950."),
              qcm("Qu'est-ce qui n'est pas précisé ?",
                  ["La caution", "Les charges", "La cuisine"], 0, "la caution.")]),
    exercice("u06-l02-ex07", "u06", "u06-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Das Buch liegt auf dem Tisch. »",
                     ["Das Buch liegt auf dem Tisch.",
                      "Das Buch liegt auf dem Tisch"], "datif."),
              dictee("Écoute : « Ich lasse mir die Wohnung zeigen. »",
                     ["Ich lasse mir die Wohnung zeigen.",
                      "Ich lasse mir die Wohnung zeigen"], "lassen."),
              dictee("Écoute : « Ich freue mich auf den Umzug. »",
                     ["Ich freue mich auf den Umzug.",
                      "Ich freue mich auf den Umzug"], "sich freuen auf.")]),
    exercice("u06-l03-ex01", "u06", "u06-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Ich ___ mir die Wohnung ___. (zeigen lassen)",
                         ["lasse", "zeigen"], "lassen + infinitif."),
              completion("Die Miete ist 850 Euro ___. (kalt)",
                         ["kalt"], "kalt."),
              completion("Bitte ___ Sie hier. (unterschreiben)",
                         ["unterschreiben"], "signer."),
              completion("Ich ___ mich auf den Umzug. (freuen)",
                         ["freue"], "sich freuen.")]),
    exercice("u06-l03-ex02", "u06", "u06-l03", "expression-ecrite",
             "Décrivez votre logement idéal.",
             [production("Décrivez votre logement idéal : pièces, meubles, quartier.",
                         "Meine Traumwohnung hat … . Sie liegt in … . Es gibt … .",
                         ["traumwohnung", "es gibt", "sie liegt in"],
                         "Utilisez il y a et les prépositions.",
                         "Relisez les cas.")]),
    exercice("u06-l03-ex03", "u06", "u06-l03", "expression-orale",
             "Présentez votre appartement à un ami.",
             [production("Présentez votre appartement : pièces, meubles, voisinage.",
                         "Ich wohne in … . Es gibt … . Der Stadtteil ist … .",
                         ["ich wohne in", "es gibt", "der stadtteil"],
                         "Utilisez es gibt et les prépositions.",
                         "Parlez lentement.")]),
    exercice("u06-l03-ex04", "u06", "u06-l03", "mise-en-situation",
             "Mise en situation : vous cherchez un appartement.",
             [production("Téléphonez pour visiter un appartement et posez deux questions.",
                         "Guten Tag, ich interessiere mich für die Wohnung. Können Sie mir sagen, wie viele Zimmer … ? Wann ist die Besichtigung?",
                         ["ich interessiere mich", "können sie mir sagen", "besichtigung"],
                         "Utilisez la question indirecte.",
                         "Jouez la scène.")]),
    exercice("u06-l03-ex05", "u06", "u06-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 6.",
             [qcm("Choisissez la phrase correcte.",
                  ["Das Buch liegt auf dem Tisch.", "Das Buch liegt auf den Tisch.",
                   "Das Buch legt auf dem Tisch."], 0, "position → datif."),
              qcm("« Ich lasse mir die Wohnung zeigen » — la construction est :",
                  ["lassen + datif + infinitif", "lassen + infinitif + datif",
                   "datif + infinitif"], 0, "datif + infinitif à la fin."),
              completion("Ich freue mich ___ den Umzug. (auf)",
                         ["auf"], "sich freuen auf."),
              traduction("Je fais réparer la cuisine.",
                         ["Ich lasse die Küche reparieren.",
                          "Ich lasse die Küche reparieren"], "lassen + infinitif."),
              qcm("« Die Wohnung hat 2 Zi. » — Zi. signifie :",
                  ["pièces", "mètres", "étages"], 0, "Zimmer.")]),
]

MODULE = [module(
    cle=CLE, numero=6, genre="unite",
    titre_de="Wohnen nach Wunsch", titre_fr="Le logement idéal",
    resume_fr=(
        "Parler de son logement, comprendre des annonces, chercher un "
        "appartement, parler d'un déménagement et décrire son voisinage. "
        "Grammaire : lassen, verbes réflexifs, legen/liegen et stellen/stehen."
    ),
    objectifs=[
        "Parler de son logement et comprendre des annonces immobilières.",
        "Chercher un appartement et décrire son voisinage.",
        "Parler d'un déménagement et raconter une expérience liée au logement.",
        "Distinguer legen/liegen et stellen/stehen.",
    ],
    grammaire=("das Verb lassen\nreflexive Verben\nlegen/liegen und stellen/stehen"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="6",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 6 — Wohnen nach Wunsch",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Das Buch liegt auf dem Tisch. »",
                    ["Das Buch liegt auf dem Tisch.",
                     "Das Buch liegt auf dem Tisch"], "datif."),
             dictee("Écoute : « Ich lasse mir die Wohnung zeigen. »",
                    ["Ich lasse mir die Wohnung zeigen.",
                     "Ich lasse mir die Wohnung zeigen"], "lassen."),
             qcm("Écoute : que signifie « warm » ?",
                 ["charges comprises", "hors charges", "loyer"], 0, "warm."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « 2 Zi., EG, 65 m², 850 € kalt, warm 950 €. » — Quel est le loyer hors charges ?",
                 ["850 €", "950 €", "100 €"], 0, "kalt."),
             qcm("Que signifie « EG » ?",
                 ["rez-de-chaussée", "étage", "cave"], 0, "EG."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Décrivez votre logement et votre quartier.",
                       "Ich wohne in … . Es gibt … . Der Stadtteil ist … .",
                       ["ich wohne in", "es gibt", "der stadtteil"],
                       "Utilisez les prépositions à deux cas.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Parlez de votre déménagement ou d'une visite d'appartement.",
                       "Ich bin eingezogen. Ich habe mich … . Ich lasse mir … zeigen.",
                       ["ich bin eingezogen", "ich habe mich", "zeigen"],
                       "Utilisez les verbes réflexifs et lassen.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
