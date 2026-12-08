# -*- coding: utf-8 -*-
"""
Examen blanc — GOETHE-ZERTIFIKAT B1
====================================

Structure, durées, nombre d'items et barème **conformes au format officiel**
(Durchführungsbestimmungen B1, Goethe-Institut) :

* 4 modules indépendants, 100 points chacun, **60 points = réussi**.
* Pas de compensation : un très bon Lesen ne rattrape pas un Schreiben faible.
* LESEN  65 min · 5 parties · 30 items (chaque item = 1 point brut, × 3,33)
* HÖREN  env. 40 min · 4 parties · 30 items (idem)
* SCHREIBEN 60 min · 3 tâches : 40 + 40 + 20 points
* SPRECHEN env. 15 min en binôme · Teil 1 (28) + Teil 2 (40) + Teil 3 (16)
  + prononciation (16) = 100

Prédicats officiels : 90-100 sehr gut · 80-89 gut · 70-79 befriedigend ·
60-69 ausreichend · 0-59 nicht bestanden.

**Tous les textes, énoncés et questions ci-dessous sont originaux.** Aucun
énoncé officiel n'est reproduit : le format sert de cadre, le contenu est
écrit pour cette plateforme.
"""

#: Métadonnées du barème officiel, affichées telles quelles.
BAREME = {
    "seuil": 60,
    "points_max": 100,
    "predicats": [
        (90, "sehr gut", "très bien"),
        (80, "gut", "bien"),
        (70, "befriedigend", "satisfaisant"),
        (60, "ausreichend", "suffisant — réussi"),
        (0, "nicht bestanden", "non réussi"),
    ],
    "modules": [
        {"cle": "lesen", "nom": "LESEN", "duree": 65, "items": 30, "points": 100},
        {"cle": "hoeren", "nom": "HÖREN", "duree": 40, "items": 30, "points": 100},
        {"cle": "schreiben", "nom": "SCHREIBEN", "duree": 60, "items": 3, "points": 100},
        {"cle": "sprechen", "nom": "SPRECHEN", "duree": 15, "items": 3, "points": 100},
    ],
    "note": (
        "Chaque module se passe séparément : il faut 60 points sur 100 dans "
        "chacun. Un module réussi donne droit à son propre certificat."
    ),
}


EXAMEN = {
    "cle": "goethe-b1",
    "organisme": "Goethe-Institut",
    "nom_de": "Goethe-Zertifikat B1",
    "nom_fr": "Goethe-Zertifikat B1",
    "niveau": "B1",
    "resume_fr": (
        "Examen officiel du Goethe-Institut, niveau B1 du Cadre européen. "
        "Quatre modules indépendants : Lesen, Hören, Schreiben, Sprechen."
    ),
    "source_format": "Format conforme aux Durchführungsbestimmungen B1 (Goethe-Institut)",
    "bareme": BAREME,

    # =======================================================================
    # LESEN — 5 parties, 30 items
    # =======================================================================
    "lesen": {
        "duree": 65,
        "consigne_fr": (
            "Cinq parties, 30 questions, 65 minutes. Une seule réponse "
            "correcte par question. Ne perdez pas de temps sur un mot inconnu : "
            "l'examen demande de repérer l'information, pas de tout comprendre."
        ),
        "parties": [
            # ------------------- Teil 1 : 6 items, richtig/falsch --------
            {
                "titre_de": "Teil 1 — Korrespondenz lesen",
                "titre_fr": "Partie 1 — Lire une correspondance",
                "consigne_fr": "Lisez le courriel puis décidez : richtig ou falsch ?",
                "texte": [
                    "Hallo Frau Rakotondrabe,",
                    "vielen Dank für Ihre Anfrage zum Sprachkurs B1 am "
                    "Abend. Leider ist der Kurs am Dienstag schon voll; "
                    "es sind noch zwei Plätze am Donnerstag frei "
                    "(18:30 bis 20:00 Uhr).",
                    "Der Kurs kostet 240 Euro für zehn Wochen. Wenn Sie "
                    "sich bis Freitag anmelden, zahlen Sie 210 Euro. "
                    "Die Anmeldung ist nur mit einem Passfoto möglich.",
                    "Ein Einstufungstest ist nicht nötig, weil Sie schon "
                    "einen Kurs bei uns besucht haben. Bringen Sie aber "
                    "bitte Ihr Heft vom letzten Kurs mit.",
                    "Mit freundlichen Grüßen",
                    "Sabine Hoffmann, Sprachschule Lingua",
                ],
                "questions": [
                    {"q": "Der Kurs am Dienstag ist ausgebucht.", "bonne": True,
                     "explication": "« Leider ist der Kurs am Dienstag schon "
                                    "voll » : complet, donc les inscriptions "
                                    "sont fermées."},
                    {"q": "Es gibt keine freien Plätze mehr.", "bonne": False,
                     "explication": "FAUX. « es sind noch zwei Plätze am "
                                    "Donnerstag frei » : il reste deux places "
                                    "le jeudi."},
                    {"q": "Wer sich früh anmeldet, zahlt weniger.", "bonne": True,
                     "explication": "« Wenn Sie sich bis Freitag anmelden, "
                                    "zahlen Sie 210 Euro » au lieu de 240."},
                    {"q": "Man braucht kein Passfoto für die Anmeldung.",
                     "bonne": False,
                     "explication": "FAUX. « Die Anmeldung ist nur mit einem "
                                    "Passfoto möglich » : le photo est "
                                    "obligatoire."},
                    {"q": "Frau Rakotondrabe muss einen Einstufungstest machen.",
                     "bonne": False,
                     "explication": "FAUX. « Ein Einstufungstest ist nicht "
                                    "nötig, weil Sie schon einen Kurs bei uns "
                                    "besucht haben. »"},
                    {"q": "Frau Rakotondrabe soll ihr Heft mitbringen.",
                     "bonne": True,
                     "explication": "« Bringen Sie aber bitte Ihr Heft vom "
                                    "letzten Kurs mit. »"},
                ],
            },
            # ------------------- Teil 2 : 6 items, QCM 3 options ---------
            {
                "titre_de": "Teil 2 — Information und Argumentation verstehen",
                "titre_fr": "Partie 2 — Comprendre une information et une argumentation",
                "consigne_fr": "Lisez le texte de presse et choisissez la bonne réponse.",
                "texte": [
                    "**Fahrrad statt Auto: Immer mehr Städte bremsen den Autoverkehr**",
                    "In vielen europäischen Städten sinkt die Zahl der Autos "
                    "im Zentrum seit einigen Jahren. In Kopenhagen fahren "
                    "inzwischen mehr Menschen mit dem Rad als mit dem Auto "
                    "zur Arbeit. Die Stadt hat dafür breite Radwege gebaut "
                    "und Parkplätze in der Innenstadt abgeschafft.",
                    "Nicht alle finden das gut. Der Einzelhandel warnt: "
                    "„Ohne Parkplätze kommen die Kunden nicht mehr in die "
                    "Geschäfte.“ Studien aus mehreren Städten zeigen aber, "
                    "dass Radfahrer häufiger und in kleineren Beträgen "
                    "einkaufen — unterm Strich geben sie sogar mehr aus als "
                    "Autofahrer.",
                    "Ein anderes Argument betrifft die Gesundheit. Wer "
                    "täglich 15 Minuten mit dem Rad fährt, bewegt sich "
                    "mehr als die meisten Menschen in Bürojobs. Die "
                    "Krankenkassen in Deutschland unterstützen deshalb "
                    "Radprojekte finanziell.",
                    "Kritiker weisen jedoch darauf hin, dass ältere "
                    "Menschen und Familien auf dem Land weiterhin auf das "
                    "Auto angewiesen sind. Für sie brauche es andere "
                    "Lösungen — etwa Rufbusse oder günstigere Tickets "
                    "für den Nahverkehr.",
                ],
                "questions": [
                    {"q": "Was hat Kopenhagen getan, um den Radverkehr zu fördern?",
                     "choix": ["Sie hat die Autos ganz verboten.",
                               "Sie hat Radwege gebaut und Parkplätze entfernt.",
                               "Sie hat die Autos billiger gemacht."],
                     "bonne": 1,
                     "explication": "« Die Stadt hat dafür breite Radwege "
                                    "gebaut und Parkplätze in der Innenstadt "
                                    "abgeschafft. » Aucun interdiction totale "
                                    "n'est mentionnée."},
                    {"q": "Was befürchtet der Einzelhandel?",
                     "choix": ["Dass die Kunden nicht mehr kommen.",
                               "Dass die Mieten steigen.",
                               "Dass es zu viele Radfahrer gibt."],
                     "bonne": 0,
                     "explication": "« Ohne Parkplätze kommen die Kunden "
                                    "nicht mehr in die Geschäfte. »"},
                    {"q": "Was zeigen die Studien über Radfahrer?",
                     "choix": ["Sie kaufen seltener ein.",
                               "Sie geben insgesamt weniger Geld aus.",
                               "Sie kaufen häufiger ein und geben insgesamt "
                               "mehr aus."],
                     "bonne": 2,
                     "explication": "« Radfahrer kaufen häufiger und in "
                                    "kleineren Beträgen ein — unterm Strich "
                                    "geben sie sogar mehr aus. »"},
                    {"q": "Warum unterstützen die Krankenkassen Radprojekte?",
                     "choix": ["Weil Radfahrer weniger Unfälle haben.",
                               "Weil Radfahren gesünder ist als Büroarbeit.",
                               "Weil die Städte es verlangen."],
                     "bonne": 1,
                     "explication": "Le lien est la santé : 15 minutes de vélo "
                                    "par jour, c'est plus d'activité que la "
                                    "plupart des emplois de bureau."},
                    {"q": "Wer braucht laut Kritikern weiterhin das Auto?",
                     "choix": ["Junge Menschen in der Stadt.",
                               "Ältere Menschen und Familien auf dem Land.",
                               "Touristen."],
                     "bonne": 1,
                     "explication": "« ältere Menschen und Familien auf dem "
                                    "Land weiterhin auf das Auto angewiesen ». "
                                    "Cette phrase en allemand est la clé : "
                                    "« angewiesen sein auf » = dépendre de."},
                    {"q": "Welche Lösung schlagen die Kritiker vor?",
                     "choix": ["Mehr Parkplätze in der Stadt.",
                               "Rufbusse und günstigere Tickets für den Nahverkehr.",
                               "Ein Verbot von Fahrrädern im Zentrum."],
                     "bonne": 1,
                     "explication": "« etwa Rufbusse oder günstigere Tickets "
                                    "für den Nahverkehr »."},
                ],
            },
            # ------------------- Teil 3 : 7 items, ja/nein ---------------
            {
                "titre_de": "Teil 3 — Zur Orientierung lesen",
                "titre_fr": "Partie 3 — Lire pour s'orienter",
                "consigne_fr": (
                    "Lisez le règlement intérieur, puis répondez par ja (oui) "
                    "ou nein (non) : la personne peut-elle faire ce qui est "
                    "demandé ?"
                ),
                "texte": [
                    "**Hausordnung des Studierendenwohnheims „Am Park“**",
                    "1. Ruhezeiten: Von 22:00 bis 7:00 Uhr ist Ruhe. "
                    "Musik und Fernsehen bitte nur mit Kopfhörern.",
                    "2. Küche: Jede Wohngemeinschaft putzt die "
                    "Gemeinschaftsküche einmal pro Woche. Der Putzplan "
                    "hängt an der Küchentür.",
                    "3. Besuch: Gäste dürfen bis 23:00 Uhr bleiben. Wer "
                    "länger bleiben möchte, muss es beim Hausmeister "
                    "anmelden.",
                    "4. Fahrräder: Fahrräder gehören in den Fahrradkeller. "
                    "Im Treppenhaus ist das Abstellen verboten — auch "
                    "kurzzeitig, weil es ein Fluchtweg ist.",
                    "5. Wäsche: Die Waschmaschinen dürfen von 7:00 bis "
                    "21:00 Uhr benutzt werden. Nach 21:00 Uhr ist Waschen "
                    "nicht erlaubt.",
                    "6. Haustiere: Kleine Tiere in Käfigen sind erlaubt. "
                    "Hunde und Katzen sind nicht erlaubt.",
                    "7. Feste: Partys müssen eine Woche vorher angemeldet "
                    "werden. Sie müssen um 24:00 Uhr enden.",
                ],
                "questions": [
                    {"q": "Es ist 23:30 Uhr. Sara möchte mit Kopfhörern Musik hören.",
                     "bonne": True,
                     "explication": "JA. Le calme commence à 22 h, mais la "
                                    "musique au casque reste autorisée : "
                                    "« Musik und Fernsehen bitte nur mit "
                                    "Kopfhörern »."},
                    {"q": "Es ist 22:00 Uhr. Tom möchte ein Bad nehmen und dabei "
                          "laut singen.", "bonne": False,
                     "explication": "NEIN. À partir de 22 h, c'est le calme. "
                                    "Chanter fort contredit la règle 1."},
                    {"q": "Es ist 22:30 Uhr. Anna will Wäsche waschen.",
                     "bonne": False,
                     "explication": "NEIN. Les machines s'utilisent de 7 h à "
                                    "21 h seulement (règle 5)."},
                    {"q": "Marc hat einen kleinen Hamster im Käfig.",
                     "bonne": True,
                     "explication": "JA. « Kleine Tiere in Käfigen sind "
                                    "erlaubt » : les petits animaux en cage "
                                    "sont autorisés."},
                    {"q": "Lisa möchte einen Hund mitbringen.", "bonne": False,
                     "explication": "NEIN. « Hunde und Katzen sind nicht "
                                    "erlaubt » : chiens et chats interdits."},
                    {"q": "Ben möchte sein Fahrrad kurz im Treppenhaus abstellen.",
                     "bonne": False,
                     "explication": "NEIN. Interdit même pour un instant : "
                                    "« auch kurzzeitig, weil es ein Fluchtweg "
                                    "ist » — c'est une voie d'évacuation."},
                    {"q": "Eine Party soll um 23:00 Uhr enden.", "bonne": True,
                     "explication": "JA. Les fêtes doivent se terminer à "
                                    "minuit au plus tard ; 23 h convient donc."},
                ],
            },
            # ------------------- Teil 4 : 7 items, ja/nein (opinions) -----
            {
                "titre_de": "Teil 4 — Meinungen verstehen",
                "titre_fr": "Partie 4 — Comprendre des opinions",
                "consigne_fr": (
                    "Sept personnes s'expriment sur le télétravail. Pour "
                    "chacune, cette personne est-elle **pour** le télétravail "
                    "(ja) ou **contre** (nein) ?"
                ),
                "questions": [
                    {"q": "**Petra, 34, Buchhalterin:** « Ich arbeite seit zwei "
                          "Jahren von zu Hause. Ich spare jeden Tag eine Stunde "
                          "Fahrtzeit, und ich kann meine Arbeit besser "
                          "einteilen. Für mich gibt es keinen Grund, wieder "
                          "ins Büro zu fahren. »",
                     "bonne": True,
                     "explication": "JA. Petra dit qu'elle n'a aucune raison "
                                    "de retourner au bureau : elle est POUR."},
                    {"q": "**Jürgen, 51, Abteilungsleiter:** « Meine Leute "
                          "arbeiten zu Hause, und ich merke es an den "
                          "Ergebnissen: Absprachen dauern länger, Fehler fallen "
                          "später auf. Ich möchte mein Team wieder im Haus "
                          "haben. »",
                     "bonne": False,
                     "explication": "NEIN. Jürgen veut revoir son équipe au "
                                    "bureau : il est CONTRE."},
                    {"q": "**Amina, 28, Softwareentwicklerin:** « Zuhause habe "
                          "ich keine Störungen. Ich kann drei Stunden "
                          "konzentriert arbeiten, das war im Großraumbüro "
                          "unmöglich. »",
                     "bonne": True,
                     "explication": "JA. Amina y gagne en concentration : POUR."},
                    {"q": "**Robert, 45, Vater von drei Kindern:** « Bei uns "
                          "ist es zu Hause laut. Die Kleinen kommen um zwei aus "
                          "der Schule, und dann ist an Arbeit nicht zu denken. "
                          "Ich brauche mein Büro. »",
                     "bonne": False,
                     "explication": "NEIN. Robert a besoin de son bureau : "
                                    "CONTRE."},
                    {"q": "**Nadia, 39, Krankenschwester:** « Mein Beruf geht "
                          "nicht von zu Hause — man kann Patienten nicht per "
                          "Video pflegen. Aber ich verstehe die Kolleginnen im "
                          "Büro, die lieber zu Hause bleiben. »",
                     "bonne": True,
                     "explication": "JA, avec nuance. Nadia elle-même ne peut "
                                    "pas télétravailler, mais elle **comprend** "
                                    "celles qui préfèrent rester chez elles : "
                                    "elle ne s'y oppose pas. Attention : ce "
                                    "n'est pas un refus, c'est une "
                                    "compréhension."},
                    {"q": "**Klaus, 58, im Ruhestand:** « Junge Leute sollen "
                          "im Büro lernen, wie man zusammenarbeitet. Vor einem "
                          "Bildschirm lernt man das nicht. »",
                     "bonne": False,
                     "explication": "NEIN. Klaus pense qu'on apprend le métier "
                                    "au bureau, pas derrière un écran : CONTRE."},
                    {"q": "**Sophie, 24, Studentin mit Nebenjob:** « Ich "
                          "arbeite abends, wenn mein Kind schläft. Ohne "
                          "Homeoffice hätte ich diesen Job nicht bekommen. »",
                     "bonne": True,
                     "explication": "JA. Sans le télétravail, elle n'aurait "
                                    "pas eu ce travail : POUR."},
                ],
            },
            # ------------------- Teil 5 : 4 items, QCM sur un règlement --
            {
                "titre_de": "Teil 5 — Eine schriftliche Anweisung verstehen",
                "titre_fr": "Partie 5 — Comprendre une consigne écrite",
                "consigne_fr": "Lisez le mode d'emploi et répondez.",
                "texte": [
                    "**Bedienungsanleitung — Wasserkocher KW-200**",
                    "1. Vor dem ersten Gebrauch: Den Kocher dreimal mit "
                    "klarem Wasser bis zur Max-Marke füllen, aufkochen und "
                    "das Wasser weggießen.",
                    "2. Füllen Sie niemals mehr als bis zur Max-Marke. "
                    "Sonst kann kochendes Wasser austreten.",
                    "3. Der Kocher schaltet sich automatisch ab, wenn das "
                    "Wasser kocht. Ziehen Sie danach den Stecker aus der "
                    "Steckdose.",
                    "4. Reinigen Sie den Innenraum nur mit Wasser und einem "
                    "weichen Tuch. Verwenden Sie keine Scheuermittel — sie "
                    "beschädigen die Beschichtung.",
                    "5. Entkalken Sie den Kocher alle drei Monate mit "
                    "Essigessenz: 100 ml Essig, 200 ml Wasser, aufkochen, "
                    "30 Minuten stehen lassen, ausspülen.",
                    "6. Wenn das Gerät nicht mehr aufheizt, prüfen Sie zuerst, "
                    "ob der Stecker richtig steckt. Erst dann wenden Sie sich "
                    "an den Kundendienst.",
                ],
                "questions": [
                    {"q": "Was soll man vor dem ersten Gebrauch tun?",
                     "choix": ["Den Kocher mit Essig entkalken.",
                               "Dreimal Wasser aufkochen und weggießen.",
                               "Den Kocher eine Nacht stehen lassen."],
                     "bonne": 1,
                     "explication": "Point 1 : trois fois de l'eau claire "
                                    "jusqu'au repère maximum, faire bouillir, "
                                    "jeter."},
                    {"q": "Warum darf man die Max-Marke nicht überschreiten?",
                     "choix": ["Weil das Gerät sonst zu langsam kocht.",
                               "Weil kochendes Wasser austreten kann.",
                               "Weil der Strom dann mehr kostet."],
                     "bonne": 1,
                     "explication": "Point 2 : « Sonst kann kochendes Wasser "
                                    "austreten » — l'eau bouillante peut "
                                    "déborder."},
                    {"q": "Womit reinigt man den Innenraum?",
                     "choix": ["Mit Wasser und einem weichen Tuch.",
                               "Mit einem Scheuermittel.",
                               "Mit Essigessenz allein."],
                     "bonne": 0,
                     "explication": "Point 4 : uniquement de l'eau et un "
                                    "chiffon doux ; les abrasifs sont exclus "
                                    "car ils abîment le revêtement. L'essence "
                                    "de vinaigre sert au détartrage, pas au "
                                    "nettoyage courant."},
                    {"q": "Was macht man zuerst, wenn der Kocher nicht mehr aufheizt?",
                     "choix": ["Man ruft sofort den Kundendienst.",
                               "Man prüft, ob der Stecker richtig steckt.",
                               "Man kauft einen neuen Kocher."],
                     "bonne": 1,
                     "explication": "Point 6 : on vérifie d'abord la prise, "
                                    "puis seulement on contacte le service "
                                    "après-vente."},
                ],
            },
        ],
        #: 6 + 6 + 7 + 7 + 4 = 30 items officiels
        "items": 30,
    },

    # =======================================================================
    # HÖREN — 4 parties, 30 items
    # =======================================================================
    "hoeren": {
        "duree": 40,
        "consigne_fr": (
            "Quatre parties, 30 questions, environ 40 minutes. Chaque "
            "enregistrement est lu **deux fois** (Teile 1 et 4) ou **une "
            "fois** (Teile 2 et 3), comme à l'examen. Écoutez une première "
            "fois sans regarder les questions."
        ),
        "parties": [
            # ------------------- Teil 1 : 5 textes, 10 items, 2 écoutes ----
            {
                "titre_de": "Teil 1 — Ankündigungen und Durchsagen",
                "titre_fr": "Partie 1 — Annonces et messages (2 écoutes)",
                "ecoutes": 2,
                "audio": "audio/b1/goethe-01-ankuendigungen.mp3",
                "duree_secondes": 67,
                "consigne_fr": (
                    "Cinq courtes annonces. Deux affirmations par annonce : "
                    "richtig ou falsch ?"
                ),
                "transcription": [
                    ["Ankündigung 1", "Liebe Fahrgäste, wegen Bauarbeiten "
                     "fährt die Linie 4 ab morgen nicht bis zum Hauptbahnhof. "
                     "Bitte benutzen Sie die Buslinie 2 bis zur Haltestelle "
                     "Rathaus."],
                    ["Ankündigung 2", "Das Schwimmbad am Stadtpark bleibt am "
                     "Montag geschlossen. Der Grund ist die jährliche "
                     "Reinigung. Die Sauna ist an diesem Tag geöffnet."],
                    ["Ankündigung 3", "Achtung, eine Durchsage der Bibliothek. "
                     "Bücher, die nach dem 15. Mai zurückgegeben werden, "
                     "kosten keine Strafe. Die Bibliothek bleibt über die "
                     "Feiertage geschlossen."],
                    ["Ankündigung 4", "Guten Abend, hier ist das Kino "
                     "Lichtspielhaus. Das Konzert am Freitag beginnt nicht um "
                     "acht, sondern um neun Uhr. Karten gibt es noch an der "
                     "Abendkasse."],
                    ["Ankündigung 5", "Liebe Kundinnen und Kunden, der "
                     "Supermarkt schließt heute wegen einer Schulung bereits "
                     "um 18 Uhr. Bitte kommen Sie morgen wieder."],
                ],
                "questions": [
                    {"q": "Die Linie 4 fährt morgen bis zum Hauptbahnhof.",
                     "bonne": False,
                     "explication": "FAUX. « fährt die Linie 4 ab morgen "
                                    "**nicht** bis zum Hauptbahnhof » : la "
                                    "ligne 4 n'ira **pas** jusqu'à la gare "
                                    "centrale."},
                    {"q": "Man soll stattdessen den Bus nehmen.", "bonne": True,
                     "explication": "« Bitte benutzen Sie die Buslinie 2 » : "
                                    "empruntez le bus 2."},
                    {"q": "Das Schwimmbad ist am Montag wegen Reinigung zu.",
                     "bonne": True,
                     "explication": "« bleibt am Montag geschlossen. Der Grund "
                                    "ist die jährliche Reinigung. »"},
                    {"q": "Die Sauna ist am Montag auch geschlossen.",
                     "bonne": False,
                     "explication": "FAUX. « Die Sauna ist an diesem Tag "
                                    "geöffnet » : le sauna reste ouvert."},
                    {"q": "Für späte Bücher muss man eine Strafe zahlen.",
                     "bonne": False,
                     "explication": "FAUX. Les livres rendus après le 15 mai "
                                    "ne coûtent **aucune** amende : « kosten "
                                    "keine Strafe »."},
                    {"q": "Die Bibliothek ist an den Feiertagen zu.",
                     "bonne": True,
                     "explication": "« Die Bibliothek bleibt über die Feiertage "
                                    "geschlossen. »"},
                    {"q": "Das Konzert beginnt um 20 Uhr.", "bonne": False,
                     "explication": "FAUX. « nicht um acht, sondern um neun "
                                    "Uhr » : à neuf heures, pas à huit."},
                    {"q": "Man kann noch Karten kaufen.", "bonne": True,
                     "explication": "« Karten gibt es noch an der Abendkasse » "
                                    ": il reste des billets au guichet du soir."},
                    {"q": "Der Supermarkt schließt heute früher.", "bonne": True,
                     "explication": "« schließt heute wegen einer Schulung "
                                    "bereits um 18 Uhr » : fermeture à 18 h "
                                    "au lieu de l'heure habituelle."},
                    {"q": "Der Supermarkt ist morgen geschlossen.", "bonne": False,
                     "explication": "FAUX. « Bitte kommen Sie morgen wieder » : "
                                    "on invite à revenir demain, il sera donc "
                                    "ouvert."},
                ],
            },
            # ------------------- Teil 2 : 1 texte, 5 items, 1 écoute -------
            {
                "titre_de": "Teil 2 — Ein Gespräch verstehen",
                "titre_fr": "Partie 2 — Comprendre une conversation (1 écoute)",
                "ecoutes": 1,
                "audio": "audio/b1/goethe-02-gespraech.mp3",
                "duree_secondes": 54,
                "consigne_fr": "Un dialogue à l'accueil d'une école de langue. Cinq questions.",
                "transcription": [
                    ["Kundin", "Guten Tag, ich möchte mich für den "
                               "Deutschkurs B1 anmelden."],
                    ["Sekretärin", "Guten Tag. Haben Sie schon einen Kurs bei "
                                   "uns gemacht?"],
                    ["Kundin", "Ja, ich habe im Januar den A2-Kurs besucht. "
                               "Mein Name ist Andriamahefa."],
                    ["Sekretärin", "Moment, ja, ich sehe es. Der B1-Kurs am "
                                   "Abend beginnt am 4. September und dauert "
                                   "zwölf Wochen. Er kostet 320 Euro, und die "
                                   "Bücher kosten 25 Euro extra."],
                    ["Kundin", "Gibt es einen Test?"],
                    ["Sekretärin", "Nein, Sie haben ja schon A2 bei uns "
                                   "gemacht. Aber ich muss Ihnen sagen: Der "
                                   "Kurs ist dienstags und donnerstags, und "
                                   "die Anmeldung muss bis zum 20. August bei "
                                   "uns sein."],
                    ["Kundin", "Kann ich das Formular per E-Mail schicken?"],
                    ["Sekretärin", "Nein, das Formular müssen Sie persönlich "
                                   "abgeben, weil wir ein Foto brauchen. Aber "
                                   "Sie können online einen Termin buchen."],
                    ["Kundin", "Gut, dann mache ich das. Vielen Dank."],
                ],
                "questions": [
                    {"q": "Die Frau hat schon einen Kurs in der Schule besucht.",
                     "bonne": True,
                     "explication": "« ich habe im Januar den A2-Kurs besucht » : "
                                    "elle a déjà suivi le cours A2."},
                    {"q": "Der Kurs dauert zwölf Wochen.", "bonne": True,
                     "explication": "« beginnt am 4. September und dauert "
                                    "zwölf Wochen »."},
                    {"q": "Die Bücher sind im Preis enthalten.", "bonne": False,
                     "explication": "FAUX. « die Bücher kosten 25 Euro extra » : "
                                    "les livres coûtent 25 € **en plus**."},
                    {"q": "Die Frau muss einen Einstufungstest machen.",
                     "bonne": False,
                     "explication": "FAUX. « Gibt es einen Test? — Nein, Sie "
                                    "haben ja schon A2 bei uns gemacht. »"},
                    {"q": "Der Unterricht ist zweimal pro Woche.", "bonne": True,
                     "explication": "« Der Kurs ist dienstags und donnerstags » "
                                    ": mardi et jeudi, donc deux fois."},
                ],
            },
            # ------------------- Teil 3 : 1 émission, 7 items, 1 écoute ----
            {
                "titre_de": "Teil 3 — Eine Radiosendung verstehen",
                "titre_fr": "Partie 3 — Comprendre une émission (1 écoute)",
                "ecoutes": 1,
                "audio": "audio/b1/goethe-03-radiosendung.mp3",
                "duree_secondes": 53,
                "consigne_fr": "Une émission de radio matinale. Sept questions.",
                "transcription": [
                    ["Moderator", "Guten Morgen, liebe Hörerinnen und Hörer. "
                                  "Hier ist Radio Süd, das Morgenmagazin. "
                                  "Heute geht es um ein Thema, das viele "
                                  "Familien kennen: das tägliche Kochen."],
                    ["Moderator", "Eine neue Studie aus Hamburg zeigt, dass "
                                  "nur noch jede dritte Familie werktags "
                                  "selbst kocht. Die meisten kaufen unterwegs "
                                  "etwas oder bestellen Essen."],
                    ["Moderator", "Die Forscher sagen, der Grund ist nicht die "
                                  "Zeit allein. Viele Menschen wissen einfach "
                                  "nicht mehr, wie man einfach kocht."],
                    ["Moderator", "Deshalb bietet die Volkshochschule jetzt "
                                  "kurze Kurse an: drei Abende, jeweils zwei "
                                  "Stunden, und man lernt fünf Gerichte, die "
                                  "in zwanzig Minuten fertig sind. Die Kurse "
                                  "sind kostenlos, aber die Plätze sind "
                                  "begrenzt."],
                    ["Moderator", "Und noch eine Nachricht: Der Wochenmarkt am "
                                  "Samstag zieht um. Er ist ab nächster Woche "
                                  "nicht mehr auf dem Rathausplatz, sondern "
                                  "auf dem Parkplatz an der Schule."],
                ],
                "questions": [
                    {"q": "Jede Familie in Hamburg kocht jeden Tag selbst.",
                     "bonne": False,
                     "explication": "FAUX. « nur noch jede dritte Familie » : "
                                    "une famille sur trois seulement."},
                    {"q": "Die meisten Familien bestellen Essen oder kaufen "
                          "unterwegs etwas.", "bonne": True,
                     "explication": "« Die meisten kaufen unterwegs etwas oder "
                                    "bestellen Essen. »"},
                    {"q": "Der einzige Grund ist Zeitmangel.", "bonne": False,
                     "explication": "FAUX. « der Grund ist nicht die Zeit "
                                    "allein » — le texte ajoute le manque de "
                                    "savoir-faire : « wie man einfach kocht »."},
                    {"q": "Die Kurse der Volkshochschule dauern drei Abende.",
                     "bonne": True,
                     "explication": "« drei Abende, jeweils zwei Stunden »."},
                    {"q": "Man lernt Gerichte, die schnell fertig sind.",
                     "bonne": True,
                     "explication": "« fünf Gerichte, die in zwanzig Minuten "
                                    "fertig sind »."},
                    {"q": "Die Kurse sind teuer.", "bonne": False,
                     "explication": "FAUX. « Die Kurse sind kostenlos » : "
                                    "gratuits. Ce sont les **places** qui sont "
                                    "limitées, pas le prix."},
                    {"q": "Der Wochenmarkt ist ab nächster Woche an der Schule.",
                     "bonne": True,
                     "explication": "« auf dem Parkplatz an der Schule » : sur "
                                    "le parking de l'école, au lieu de la place "
                                    "de la mairie."},
                ],
            },
            # ------------------- Teil 4 : discussion, 8 items, 2 écoutes ---
            {
                "titre_de": "Teil 4 — Eine Diskussion verstehen",
                "titre_fr": "Partie 4 — Comprendre une discussion (2 écoutes)",
                "ecoutes": 2,
                "audio": "audio/b1/goethe-04-diskussion.mp3",
                "duree_secondes": 58,
                "consigne_fr": "Une table ronde sur les voyages. Huit questions.",
                "transcription": [
                    ["Moderator", "Und jetzt unsere Gesprächsrunde zum Thema "
                                  "Urlaub. Frau Kern, Sie sagen, wir fliegen "
                                  "zu viel."],
                    ["Frau Kern", "Ja. Ein Flug nach Thailand und zurück "
                                  "kostet so viel Energie wie ein ganzes Jahr "
                                  "Autofahren. Und die meisten Flüge sind "
                                  "nicht nötig. Man kann auch mit dem Zug nach "
                                  "Italien fahren."],
                    ["Moderator", "Herr Braun, Sie sehen das anders?"],
                    ["Herr Braun", "Nicht ganz anders, aber ich finde, man darf "
                                   "nicht alles verbieten. Viele Familien "
                                   "haben nur zwei Wochen Urlaub und können "
                                   "nicht drei Tage im Zug sitzen. Das ist ein "
                                   "Kostenproblem, nicht ein Problem der "
                                   "Moral."],
                    ["Herr Braun", "Der Zug ist oft teurer als der Flug."],
                    ["Frau Kern", "Das stimmt, und deshalb fordere ich "
                                  "billigere Bahntickets, nicht ein Verbot von "
                                  "Flügen. Wenn die Bahn billiger wäre, würden "
                                  "mehr Leute sie nehmen."],
                    ["Moderator", "Herr Braun, wären Sie bereit, langsamer zu "
                                  "reisen?"],
                    ["Herr Braun", "Ja, wenn es bezahlbar ist und wenn ich mit "
                                   "Kindern nicht umsteigen muss."],
                    ["Moderator", "Das ist ein gutes Schlusswort. Vielen Dank "
                                  "Ihnen beiden."],
                ],
                "questions": [
                    {"q": "Frau Kern findet, dass wir zu viel fliegen.",
                     "bonne": True,
                     "explication": "C'est la première phrase de l'animateur : "
                                    "« Sie sagen, wir fliegen zu viel », et "
                                    "elle répond « Ja »."},
                    {"q": "Ein Flug nach Thailand verbraucht weniger Energie "
                          "als ein Jahr Autofahren.", "bonne": False,
                     "explication": "FAUX. « so viel Energie wie ein ganzes "
                                    "Jahr Autofahren » — autant que : ni plus "
                                    "ni moins, mais certainement pas moins."},
                    {"q": "Frau Kern will alle Flüge verbieten.", "bonne": False,
                     "explication": "FAUX. Elle dit explicitement : « nicht ein "
                                    "Verbot von Flügen » — pas une interdiction "
                                    "des vols."},
                    {"q": "Herr Braun hat nur zwei Wochen Urlaub.",
                     "bonne": False,
                     "explication": "FAUX. Il parle de « viele Familien », de "
                                    "nombreuses familles — pas de lui."},
                    {"q": "Herr Braun findet, dass die Kosten das Problem sind.",
                     "bonne": True,
                     "explication": "« Das ist ein Kostenproblem, nicht ein "
                                    "Problem der Moral. »"},
                    {"q": "Der Zug ist immer billiger als das Flugzeug.",
                     "bonne": False,
                     "explication": "FAUX. Herr Braun dit l'inverse : « Der Zug "
                                    "ist oft teurer als der Flug »."},
                    {"q": "Frau Kern will billigere Bahntickets.", "bonne": True,
                     "explication": "« deshalb fordere ich billigere "
                                    "Bahntickets »."},
                    {"q": "Herr Braun wäre bereit, mit dem Zug zu reisen, wenn "
                          "es nicht zu teuer ist und er nicht umsteigen muss.",
                     "bonne": True,
                     "explication": "« Ja, wenn es bezahlbar ist und wenn ich "
                                    "mit Kindern nicht umsteigen muss. »"},
                ],
            },
        ],
        #: 10 + 5 + 7 + 8 = 30 items officiels
        "items": 30,
    },

    # =======================================================================
    # SCHREIBEN — 3 tâches, 40 + 40 + 20
    # =======================================================================
    "schreiben": {
        "duree": 60,
        "consigne_fr": (
            "Trois textes en 60 minutes. Le nombre de mots est une indication, "
            "pas une règle absolue — mais un texte deux fois trop court coûte "
            "des points, car il ne traite pas la consigne."
        ),
        "taches": [
            {
                "titre_de": "Aufgabe 1 — Informelle E-Mail",
                "titre_fr": "Tâche 1 — Courriel informel",
                "points": 40,
                "duree": 20,
                "longueur": "environ 80 mots",
                "situation_fr": (
                    "Vous avez déménagé pour un stage. Écrivez à votre amie "
                    "Lalao pour lui raconter, expliquer pourquoi vous êtes "
                    "parti, et l'inviter."
                ),
                "leitpunkte": [
                    "Beschreiben Sie Ihre neue Wohnung.",
                    "Begründen Sie, warum Sie umgezogen sind.",
                    "Machen Sie einen Vorschlag für einen Besuch.",
                ],
                "modele_de": [
                    "Liebe Lalao,",
                    "wie geht es dir? Ich schreibe dir aus Augsburg — endlich "
                    "habe ich eine eigene Wohnung! Sie ist klein, nur zwei "
                    "Zimmer, aber sie liegt im dritten Stock mit Blick auf "
                    "einen Park. Ich bin umgezogen, weil mein Praktikum im "
                    "Krankenhaus hier beginnt und ich jeden Morgen um sechs "
                    "anfangen muss. Von meiner alten Wohnung hätte ich zwei "
                    "Stunden gebraucht.",
                    "Kommst du mich im Juli besuchen? Dann zeige ich dir die "
                    "Stadt und wir kochen zusammen.",
                    "Viele Grüße",
                    "Tsiory",
                ],
                "modele_fr": [
                    "Chère Lalao,",
                    "comment vas-tu ? Je t'écris depuis Augsbourg — j'ai "
                    "enfin un appartement à moi ! Il est petit, seulement "
                    "deux pièces, mais il est au troisième étage avec vue "
                    "sur un parc. J'ai déménagé parce que mon stage à "
                    "l'hôpital commence ici et que je dois commencer à six "
                    "heures chaque matin. Depuis mon ancien appartement, "
                    "j'aurais eu besoin de deux heures.",
                    "Tu viens me voir en juillet ? Je te montrerai la ville "
                    "et nous cuisinerons ensemble.",
                    "Grosses bises",
                    "Tsiory",
                ],
                "criteres": [
                    {"nom": "Erfüllung", "fr": "Réalisation de la tâche", "points": 10,
                     "attendu": "Les trois points (logement, raison du "
                                "déménagement, proposition de visite) sont "
                                "traités. Un point manquant = 0 à ce critère "
                                "pour cette tâche."},
                    {"nom": "Kohärenz", "fr": "Cohérence", "points": 10,
                     "attendu": "Salutation, introduction, les trois points "
                                "dans l'ordre, formule finale. Des "
                                "connecteurs (weil, deshalb, dann)."},
                    {"nom": "Wortschatz", "fr": "Vocabulaire", "points": 10,
                     "attendu": "Vocabulaire du logement et du déménagement. "
                                "Pas de mot français."},
                    {"nom": "Strukturen", "fr": "Structures", "points": 10,
                     "attendu": "Verbe en position 2, subordonnées avec verbe "
                                "en fin, temps du passé corrects."},
                ],
            },
            {
                "titre_de": "Aufgabe 2 — Meinung im Gästebuch",
                "titre_fr": "Tâche 2 — Opinion dans un livre d'or",
                "points": 40,
                "duree": 25,
                "longueur": "environ 80 mots",
                "situation_fr": (
                    "Une émission de télévision a publié ce commentaire. "
                    "Écrivez votre réaction dans le livre d'or en ligne : "
                    "dites si vous êtes d'accord et pourquoi."
                ),
                "commentaire_sur_lequel_react": (
                    "« Handys sollten in der Schule verboten werden. Wer "
                    "ständig auf das Display schaut, lernt nichts. » — Marc R."
                ),
                "leitpunkte": [
                    "Sagen Sie Ihre Meinung zum Verbot.",
                    "Nennen Sie ein Argument dafür oder dagegen.",
                    "Berichten Sie von einer eigenen Erfahrung.",
                ],
                "modele_de": [
                    "Ich lese den Beitrag von Marc R. und sehe es anders. Ein "
                    "totales Verbot löst das Problem nicht, denn die Schüler "
                    "benutzen ihre Handys auch für den Unterricht — für "
                    "Wörterbücher zum Beispiel.",
                    "Meiner Meinung nach braucht es klare Regeln statt eines "
                    "Verbots: Handys aus in der ersten Stunde, erlaubt in der "
                    "Pause. An meiner Schule haben wir das so gemacht, und es "
                    "funktioniert.",
                ],
                "modele_fr": [
                    "Je lis le commentaire de Marc R. et je vois les choses "
                    "autrement. Une interdiction totale ne résout pas le "
                    "problème, car les élèves utilisent aussi leur téléphone "
                    "pour les cours — pour des dictionnaires, par exemple.",
                    "À mon avis, il faut des règles claires plutôt qu'une "
                    "interdiction : téléphones éteints en première heure, "
                    "autorisés à la récréation. Dans mon école, nous avons "
                    "fait ainsi, et ça fonctionne.",
                ],
                "criteres": [
                    {"nom": "Erfüllung", "fr": "Réalisation de la tâche", "points": 10,
                     "attendu": "Avis clair, un argument développé, une "
                                "expérience personnelle."},
                    {"nom": "Kohärenz", "fr": "Cohérence", "points": 10,
                     "attendu": "Un avis relié au commentaire de départ. "
                                "Connecteurs d'opinion : meiner Meinung nach, "
                                "einerseits/andererseits."},
                    {"nom": "Wortschatz", "fr": "Vocabulaire", "points": 10,
                     "attendu": "Vocabulaire de l'opinion et de l'école, "
                                "expressions comme « ich sehe es anders »."},
                    {"nom": "Strukturen", "fr": "Structures", "points": 10,
                     "attendu": "Structures de l'opinion : denn, deshalb, "
                                "wenn … dann, Konnektoren suivis de "
                                "l'inversion."},
                ],
            },
            {
                "titre_de": "Aufgabe 3 — Formelle E-Mail",
                "titre_fr": "Tâche 3 — Courriel formel",
                "points": 20,
                "duree": 15,
                "longueur": "environ 40 mots",
                "situation_fr": (
                    "Vous ne pouvez pas venir au cours de lundi. Écrivez un "
                    "courriel poli à la direction pour vous excuser et "
                    "demander les devoirs."
                ),
                "leitpunkte": [
                    "Sich entschuldigen.",
                    "Um die Hausaufgaben bitten.",
                ],
                "modele_de": [
                    "Sehr geehrte Frau Weber,",
                    "leider kann ich am Montag nicht zum Kurs kommen, weil "
                    "ich krank bin. Ich möchte mich dafür entschuldigen. "
                    "Könnten Sie mir bitte sagen, welche Hausaufgaben wir "
                    "bekommen?",
                    "Mit freundlichen Grüßen",
                    "Fy Razafy",
                ],
                "modele_fr": [
                    "Madame Weber,",
                    "malheureusement, je ne peux pas venir au cours lundi, "
                    "car je suis malade. Je voudrais m'en excuser. Pourriez-"
                    "vous me dire, s'il vous plaît, quels devoirs nous avons ?",
                    "Cordialement",
                    "Fy Razafy",
                ],
                "criteres": [
                    {"nom": "Erfüllung", "fr": "Réalisation de la tâche", "points": 5,
                     "attendu": "Excuse + demande de devoirs, les deux."},
                    {"nom": "Kohärenz", "fr": "Cohérence", "points": 5,
                     "attendu": "Formule d'appel formelle (Sehr geehrte …), "
                                "formule finale (Mit freundlichen Grüßen)."},
                    {"nom": "Wortschatz", "fr": "Vocabulaire", "points": 5,
                     "attendu": "Registre formel : Sie, könnten Sie bitte …"},
                    {"nom": "Strukturen", "fr": "Structures", "points": 5,
                     "attendu": "Konjunktiv II de politesse, subordonnée avec "
                                "weil."},
                ],
            },
        ],
        "bareme_taches": {"1": 40, "2": 40, "3": 20},
        "note_fr": (
            "40 + 40 + 20 = 100 points. Règle d'élimination du Goethe : si la "
            "réalisation de la tâche d'un texte vaut 0, ce texte vaut 0 point "
            "au total, quelle que soit la qualité de la langue."
        ),
    },

    # =======================================================================
    # SPRECHEN — 3 tâches + prononciation
    # =======================================================================
    "sprechen": {
        "duree": 15,
        "consigne_fr": (
            "En binôme, environ 15 minutes, avec 15 minutes de préparation. "
            "Vous êtes évalué sur trois tâches et sur la prononciation."
        ),
        "taches": [
            {
                "titre_de": "Teil 1 — Gemeinsam etwas planen",
                "titre_fr": "Partie 1 — Planifier ensemble",
                "points": 28,
                "duree": "env. 3 min",
                "situation_fr": (
                    "Vous organisez avec votre partenaire une fête d'adieu "
                    "pour une collègue. Mettez-vous d'accord sur quatre points."
                ),
                "leitpunkte": [
                    "Wann und wo?",
                    "Was essen und trinken wir?",
                    "Wer bringt was mit?",
                    "Was schenken wir ihr?",
                ],
                "modele_de": [
                    "A: Wir müssen eine Abschiedsfeier für Frau Keller planen. Wann passt es dir?",
                    "B: Am Freitag nach der Arbeit, oder? Vielleicht um sieben bei mir zu Hause.",
                    "A: Gute Idee. Aber sieben ist ein bisschen früh, ich komme erst um halb acht.",
                    "B: Kein Problem, dann fangen wir um halb acht an. Was essen wir?",
                    "A: Ich könnte einen Salat machen, wenn du die Getränke übernimmst.",
                    "B: Einverstanden. Und das Geschenk?",
                    "A: Wir könnten sammeln und ihr ein Buch über Berlin schenken — sie fährt doch im Herbst hin.",
                    "B: Perfekt. Dann frage ich die Kollegen nach Geld.",
                ],
                "modele_fr": [
                    "A : Nous devons organiser une fête d'adieu pour Mme Keller. Quand ça te va ?",
                    "B : Vendredi après le travail, non ? Peut-être à sept heures chez moi.",
                    "A : Bonne idée. Mais sept heures, c'est un peu tôt, je n'arrive qu'à sept heures et demie.",
                    "B : Pas de problème, alors on commence à sept heures et demie. On mange quoi ?",
                    "A : Je pourrais faire une salade si tu t'occupes des boissons.",
                    "B : D'accord. Et le cadeau ?",
                    "A : On pourrait faire une collecte et lui offrir un livre sur Berlin — elle y va à l'automne.",
                    "B : Parfait. Alors je demande de l'argent aux collègues.",
                ],
                "criteres": [
                    "Erfüllung : les quatre points traités, un accord obtenu.",
                    "Kohärenz : propositions, réactions, compromis.",
                    "Wortschatz : vocabulaire de l'organisation (übernehmen, "
                    "sich einigen, vorschlagen).",
                    "Aussprache : intonation des questions et des propositions.",
                ],
            },
            {
                "titre_de": "Teil 2 — Ein Thema präsentieren",
                "titre_fr": "Partie 2 — Présenter un sujet",
                "points": 40,
                "duree": "env. 4 min",
                "situation_fr": (
                    "Présentez un sujet en suivant cinq diapositives, puis "
                    "répondez aux questions. Sujet ici : « Leben in einer "
                    "großen Stadt »."
                ),
                "diapositives": [
                    "1. Thema vorstellen — « Ich möchte über … sprechen. »",
                    "2. Von eigenen Erfahrungen berichten",
                    "3. Situation in Ihrem Heimatland",
                    "4. Vorteile und Nachteile",
                    "5. Eigene Meinung und Abschluss",
                ],
                "modele_de": [
                    "Ich möchte über das Leben in einer großen Stadt sprechen. "
                    "Ich habe zwei Jahre in Antananarivo gelebt und wohne "
                    "jetzt in einer Kleinstadt in Deutschland.",
                    "In meinem Heimatland ziehen viele junge Leute in die "
                    "Hauptstadt, weil sie dort Arbeit suchen. Die Mieten sind "
                    "aber sehr hoch, und der Verkehr ist ein Problem.",
                    "Ein Vorteil ist, dass man alles findet: Arbeit, Schulen, "
                    "Krankenhäuser. Ein Nachteil ist der Lärm und die "
                    "Anonymität — man kennt seine Nachbarn nicht.",
                    "Meiner Meinung nach ist eine große Stadt gut für junge "
                    "Menschen am Anfang, aber später möchte ich lieber ruhiger "
                    "wohnen. Vielen Dank für Ihre Aufmerksamkeit.",
                ],
                "modele_fr": [
                    "Je voudrais parler de la vie dans une grande ville. J'ai "
                    "vécu deux ans à Antananarivo et j'habite maintenant dans "
                    "une petite ville en Allemagne.",
                    "Dans mon pays, beaucoup de jeunes vont dans la capitale "
                    "pour chercher du travail. Mais les loyers y sont très "
                    "élevés et la circulation pose problème.",
                    "Un avantage est qu'on trouve tout : travail, écoles, "
                    "hôpitaux. Un inconvénient est le bruit et l'anonymat — on "
                    "ne connaît pas ses voisins.",
                    "À mon avis, une grande ville convient aux jeunes au "
                    "début, mais plus tard je préférerais vivre plus "
                    "tranquillement. Merci de votre attention.",
                ],
                "criteres": [
                    "Erfüllung : les cinq diapositives traitées dans l'ordre.",
                    "Kohärenz : enchaînement logique, marqueurs de plan.",
                    "Wortschatz : vocabulaire du sujet, pas de répétition.",
                    "Aussprache : débit régulier, mots allemands prononcés "
                    "sans accent français.",
                ],
            },
            {
                "titre_de": "Teil 3 — Feedback und Fragen",
                "titre_fr": "Partie 3 — Réagir et poser des questions",
                "points": 16,
                "duree": "env. 2 min",
                "situation_fr": (
                    "Réagissez à la présentation de votre partenaire : "
                    "un compliment, une question, une remarque."
                ),
                "expressions": [
                    ["Das fand ich interessant, besonders der Punkt über …",
                     "J'ai trouvé cela intéressant, surtout le point sur …"],
                    ["Ich habe eine Frage: Wie ist das in …?", 
                     "J'ai une question : comment cela se passe-t-il à … ?"],
                    ["Das sehe ich ähnlich / anders.", "Je le vois de la même façon / autrement."],
                    ["Könntest du das bitte genauer erklären?",
                     "Pourrais-tu l'expliquer plus précisément ?"],
                ],
                "criteres": [
                    "Erfüllung : une réaction pertinente + une question.",
                    "Kohärenz : réaction reliée à ce que l'autre a dit.",
                    "Wortschatz : formules de feed-back.",
                    "Aussprache : clarté.",
                ],
            },
        ],
        "prononciation": {
            "points": 16,
            "attendu_fr": (
                "Seize points sont réservés à la prononciation et à "
                "l'intonation, évaluées sur l'ensemble de l'épreuve : "
                "articulation des voyelles longues et courtes, du ch "
                "et du r, intonation montante des questions."
            ),
        },
        "bareme_fr": "28 + 40 + 16 + 16 = 100 points.",
    },
}
