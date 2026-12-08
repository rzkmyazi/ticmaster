# -*- coding: utf-8 -*-
"""
Examen blanc — telc Deutsch B1 (Zertifikat Deutsch)
====================================================

Format **conforme au barème officiel telc** :

* 300 points au total : **225 à l'écrit** (75 %) + **75 à l'oral** (25 %).
* Pour réussir, il faut **60 % dans chaque partie séparément** :
  135 points sur 225 à l'écrit **et** 45 points sur 75 à l'oral.
  Une très bonne note à l'écrit ne compense jamais un oral insuffisant —
  c'est la grande différence avec le Goethe, et la raison pour laquelle les
  deux examens sont présentés séparément.

Détail des points :
* Leseverstehen .............. 75  (3 parties, 20 tâches)
* Sprachbausteine ............ 30  (2 parties, 20 tâches)
* Hörverstehen ............... 75  (3 parties, 20 tâches)
* Schriftlicher Ausdruck ..... 45  (1 courriel, 4 points directeurs)
* Mündlicher Ausdruck ........ 75  (3 parties)

Notes officielles : 270-300 sehr gut · 240-269,5 gut · 210-239,5 befriedigend ·
180-209,5 ausreichend · 0-179,5 nicht bestanden.

**Tous les textes et énoncés sont originaux.** Le format sert de cadre.
"""

BAREME = {
    "points_max": 300,
    "ecrit_max": 225,
    "oral_max": 75,
    "seuil_ecrit": 135,          # 60 % de 225
    "seuil_oral": 45,            # 60 % de 75
    "notes": [
        (270, "sehr gut", "très bien"),
        (240, "gut", "bien"),
        (210, "befriedigend", "satisfaisant"),
        (180, "ausreichend", "suffisant — réussi"),
        (0, "nicht bestanden", "non réussi"),
    ],
    "detail_ecrit": [
        {"cle": "lesen", "nom": "Leseverstehen", "points": 75, "part": "25 %"},
        {"cle": "sprachbausteine", "nom": "Sprachbausteine", "points": 30, "part": "10 %"},
        {"cle": "hoeren", "nom": "Hörverstehen", "points": 75, "part": "25 %"},
        {"cle": "schreiben", "nom": "Schriftlicher Ausdruck", "points": 45, "part": "15 %"},
    ],
    "detail_oral": [
        {"cle": "teil1", "nom": "Einander kennenlernen", "points": 15},
        {"cle": "teil2", "nom": "Über ein Thema sprechen", "points": 30},
        {"cle": "teil3", "nom": "Gemeinsam etwas planen", "points": 30},
    ],
    "regle_fr": (
        "Deux conditions à remplir **en même temps** : au moins 135/225 à "
        "l'écrit et au moins 45/75 à l'oral. Si une seule partie échoue, "
        "seule cette partie est à repasser — mais elle compte alors seule."
    ),
}


EXAMEN = {
    "cle": "telc-b1",
    "organisme": "telc gGmbH",
    "nom_de": "telc Deutsch B1 — Zertifikat Deutsch",
    "nom_fr": "telc Deutsch B1 — Certificat d'allemand",
    "niveau": "B1",
    "resume_fr": (
        "Examen reconnu en Allemagne pour le travail et la naturalisation. "
        "300 points, dont 225 à l'écrit et 75 à l'oral, avec un seuil à "
        "60 % dans chaque partie."
    ),
    "source_format": "Format conforme au barème telc Deutsch B1 (Übungstest 1)",
    "bareme": BAREME,
    "duree_ecrit": 150,
    "duree_oral": 15,
    "preparation_oral": 20,

    # =======================================================================
    # LESEVERSTEHEN — 3 parties, 20 tâches, 75 points
    # =======================================================================
    "lesen": {
        "points": 75,
        "duree": "inclus dans les 90 min avec les Sprachbausteine",
        "consigne_fr": (
            "Trois parties, 20 tâches, 75 points. À travailler avec les "
            "Sprachbausteine dans les 90 minutes communes."
        ),
        "parties": [
            {
                "titre_de": "Teil 1 — Globalverstehen",
                "titre_fr": "Partie 1 — Compréhension globale (5 textes courts)",
                "consigne_fr": (
                    "Cinq courtes annonces. Choisissez pour chacune la "
                    "rubrique qui lui correspond."
                ),
                "rubriques": [
                    "a) Arbeit und Beruf",
                    "b) Freizeit und Sport",
                    "c) Wohnen",
                    "d) Gesundheit",
                    "e) Reisen und Verkehr",
                ],
                "questions": [
                    {"q": "**„Ab Montag: Neue Öffnungszeiten im "
                          "Fitnessstudio. Täglich 6–23 Uhr, Sauna ab 18 Uhr.“**",
                     "bonne": 1,
                     "explication": "B — sport et loisirs. « Fitnessstudio », "
                                    "sauna : activité physique et détente."},
                    {"q": "**„Wir suchen ab sofort eine Aushilfe für das "
                          "Wochenende. 10 Stunden, gute Bezahlung.“**",
                     "bonne": 0,
                     "explication": "A — travail. « Aushilfe », « Stunden », "
                                    "« Bezahlung » : une offre d'emploi."},
                    {"q": "**„3-Zimmer-Wohnung, 78 m², Balkon, ab 1. Mai frei. "
                          "Kaltmiete 640 Euro.“**",
                     "bonne": 2,
                     "explication": "C — logement. Surface, balcon, loyer : "
                                    "une annonce immobilière."},
                    {"q": "**„Zug nach Hamburg fällt aus. Ersatzbus fährt um "
                          "9:15 Uhr von Gleis 7.“**",
                     "bonne": 4,
                     "explication": "E — voyages et transports. Train supprimé, "
                                    "bus de remplacement, quai."},
                    {"q": "**„Neue Praxis für Physiotherapie eröffnet. "
                          "Termine auch samstags.“**",
                     "bonne": 3,
                     "explication": "D — santé. « Praxis », « Physiotherapie » : "
                                    "un cabinet de kinésithérapie."},
                ],
            },
            {
                "titre_de": "Teil 2 — Detailverstehen",
                "titre_fr": "Partie 2 — Compréhension détaillée (article de presse)",
                "consigne_fr": "Lisez l'article et choisissez a, b ou c.",
                "texte": [
                    "**Die Rückkehr der Dorfläden**",
                    "Vor zwanzig Jahren schlossen in Deutschland Tausende "
                    "kleine Läden auf dem Land. Die Menschen fuhren mit dem "
                    "Auto in die nächste Stadt und kauften dort alles auf "
                    "einmal. Für die Dörfer war das ein Verlust: Wer kein "
                    "Auto hat, konnte kaum noch einkaufen.",
                    "Seit einigen Jahren öffnen aber wieder kleine Läden — "
                    "meistens getragen von einer Genossenschaft, also von den "
                    "Bewohnern selbst. Sie kaufen gemeinsam ein, teilen sich "
                    "die Arbeit und bekommen am Jahresende einen Teil des "
                    "Gewinns zurück. Das Modell funktioniert besonders gut in "
                    "Dörfern mit mehr als 500 Einwohnern.",
                    "„Wir verdienen nicht viel“, sagt Elke Brandt, die in "
                    "einem solchen Laden arbeitet, „aber wir haben wieder "
                    "einen Ort, wo man sich trifft.“ Das ist ein Punkt, den "
                    "Forscher betonen: Die Läden sind nicht nur Geschäfte, "
                    "sondern auch Treffpunkte. In manchen Dörfern gibt es "
                    "keine Kneipe mehr, kein Café — der Laden wird dann zum "
                    "einzigen öffentlichen Raum.",
                    "Schwierig bleibt die Versorgung älterer Menschen, die "
                    "nicht mehr selbst kommen können. Einige Genossenschaften "
                    "haben darauf reagiert: Jugendliche bringen die "
                    "Einkäufe mit dem Fahrrad zu den Kunden. Die Fahrt wird "
                    "mit einem kleinen Betrag bezahlt — für die Jugendlichen "
                    "ein Taschengeld, für die Älteren eine große Hilfe.",
                ],
                "questions": [
                    {"q": "Warum schlossen vor zwanzig Jahren viele Dorfläden?",
                     "choix": ["Weil die Dörfer kleiner wurden.",
                               "Weil die Menschen in der Stadt einkauften.",
                               "Weil es keine Verkäufer mehr gab."],
                     "bonne": 1,
                     "explication": "« Die Menschen fuhren mit dem Auto in die "
                                    "nächste Stadt und kauften dort alles auf "
                                    "einmal. » La concurrence de la ville a "
                                    "fermé les petits magasins."},
                    {"q": "Wer trägt die neuen Dorfläden meistens?",
                     "choix": ["Große Supermarktketten.",
                               "Die Gemeinde allein.",
                               "Eine Genossenschaft der Bewohner."],
                     "bonne": 2,
                     "explication": "« meistens getragen von einer "
                                    "Genossenschaft, also von den Bewohnern "
                                    "selbst »."},
                    {"q": "Was bekommen die Mitglieder am Jahresende?",
                     "choix": ["Einen Teil des Gewinns.",
                               "Kostenloses Essen.",
                               "Ein Auto der Genossenschaft."],
                     "bonne": 0,
                     "explication": "« bekommen am Jahresende einen Teil des "
                                    "Gewinns zurück »."},
                    {"q": "Was betonen die Forscher besonders?",
                     "choix": ["Dass die Preise niedriger sind als in der Stadt.",
                               "Dass die Läden auch Treffpunkte sind.",
                               "Dass die Länder mehr Steuern zahlen."],
                     "bonne": 1,
                     "explication": "« Die Läden sind nicht nur Geschäfte, "
                                    "sondern auch Treffpunkte. »"},
                    {"q": "Wie lösen einige Genossenschaften das Problem älterer "
                          "Menschen?", "choix": ["Sie bauen kleinere Läden.",
                               "Sie liefern mit Taxis.",
                               "Jugendliche bringen die Einkäufe mit dem Fahrrad."],
                     "bonne": 2,
                     "explication": "« Jugendliche bringen die Einkäufe mit dem "
                                    "Fahrrad zu den Kunden » : les jeunes "
                                    "livrent à vélo, contre un petit montant."},
                ],
            },
            {
                "titre_de": "Teil 3 — Selektives Verstehen",
                "titre_fr": "Partie 3 — Compréhension sélective (situations → annonces)",
                "consigne_fr": (
                    "Dix situations. Pour chacune, indiquez la lettre de "
                    "l'annonce qui convient. Si aucune ne convient, "
                    "répondez « x »."
                ),
                "annonces": [
                    {"cle": "a", "texte": "Deutschkurs am Samstag, Anfänger "
                                          "und Fortgeschrittene, 60 € pro Monat."},
                    {"cle": "b", "texte": "Fahrradwerkstatt — Reparatur ab 15 €, "
                                          "auch ohne Termin."},
                    {"cle": "c", "texte": "Bücherei: kostenloser Leseausweis, "
                                          "auch für Kinder."},
                    {"cle": "d", "texte": "Umzugsservice: wir tragen Ihre "
                                          "Möbel, Festpreis."},
                    {"cle": "e", "texte": "Nachhilfe Mathe und Deutsch, "
                                          "1. bis 10. Klasse, zu Hause."},
                    {"cle": "f", "texte": "Wohnung frei: 2 Zimmer, mit "
                                          "Garten, Haustiere erlaubt."},
                    {"cle": "g", "texte": "Sportverein sucht Mitglieder für "
                                          "Fußball, Dienstag und Donnerstag."},
                    {"cle": "h", "texte": "Zahnarzt am Markt, Termine nur mit "
                                          "Anmeldung."},
                    {"cle": "i", "texte": "Taxi 24 Stunden, auch nachts, "
                                          "Festpreis zum Flughafen."},
                    {"cle": "j", "texte": "Kinderbetreuung nachmittags, "
                                          "qualifiziert, 5 € pro Stunde."},
                    {"cle": "k", "texte": "Computerhilfe: Installation und "
                                          "Reparatur, kommt zu Ihnen."},
                    {"cle": "l", "texte": "Konzert am Sonntag, Eintritt frei, "
                                          "Spenden willkommen."},
                ],
                "questions": [
                    {"q": "Sie möchten am Wochenende Deutsch lernen.",
                     "bonne": "a",
                     "explication": "A : « Deutschkurs am Samstag » — un cours "
                                    "le samedi correspond au souhait du "
                                    "week-end."},
                    {"q": "Ihr Fahrrad ist kaputt und Sie brauchen es morgen.",
                     "bonne": "b",
                     "explication": "B : réparation « auch ohne Termin » — sans "
                                    "rendez-vous, donc immédiat."},
                    {"q": "Sie ziehen um und können die Möbel nicht allein "
                          "tragen.", "bonne": "d",
                     "explication": "D : « Umzugsservice » — un service de "
                                    "déménagement avec prix fixe."},
                    {"q": "Ihr Sohn hat Probleme in Mathematik.", "bonne": "e",
                     "explication": "E : soutien scolaire en maths et allemand, "
                                    "de la 1re à la 10e classe."},
                    {"q": "Sie suchen eine Wohnung und haben eine Katze.",
                     "bonne": "f",
                     "explication": "F : « Haustiere erlaubt » — animaux de "
                                    "compagnie autorisés, ce qui règle le cas "
                                    "du chat."},
                    {"q": "Sie möchten abends zum Flughafen fahren.", "bonne": "i",
                     "explication": "I : taxi vingt-quatre heures, « auch "
                                    "nachts », prix fixe pour l'aéroport."},
                    {"q": "Sie brauchen jemanden, der nachmittags auf Ihre "
                          "Tochter aufpasst.", "bonne": "j",
                     "explication": "J : garde d'enfants l'après-midi, "
                                    "qualifiée, 5 € de l'heure."},
                    {"q": "Ihr Computer funktioniert nicht mehr und Sie möchten "
                          "Hilfe zu Hause.", "bonne": "k",
                     "explication": "K : assistance informatique, « kommt zu "
                                    "Ihnen » — se déplace chez vous."},
                    {"q": "Sie haben Zahnschmerzen am Sonntagabend.", "bonne": "x",
                     "explication": "X. Aucune annonce ne convient : le cabinet "
                                    "dentaire (H) exige un rendez-vous et ne "
                                    "mentionne aucune ouverture le dimanche "
                                    "soir. C'est le cas type du « x » — "
                                    "l'examen attend une réponse négative "
                                    "assumée, pas une annonce approximative."},
                    {"q": "Sie möchten am Sonntag ein kostenloses Konzert "
                          "besuchen.", "bonne": "l",
                     "explication": "L : concert le dimanche, entrée libre "
                                    "(« Eintritt frei »)."},
                ],
            },
        ],
        "items": 20,
    },

    # =======================================================================
    # SPRACHBAUSTEINE — 2 parties, 20 tâches, 30 points
    # =======================================================================
    "sprachbausteine": {
        "points": 30,
        "consigne_fr": (
            "Deux parties, 20 tâches, 30 points. La partie 1 travaille la "
            "grammaire ; la partie 2 le vocabulaire."
        ),
        "parties": [
            {
                "titre_de": "Teil 1 — Grammatik",
                "titre_fr": "Partie 1 — Grammaire (10 lacunes, 3 choix)",
                "consigne_fr": "Complétez le courriel. Une seule réponse correcte.",
                "texte": [
                    "Hallo Sonja,",
                    "ich schreibe dir, ___1___ ich nächste Woche umziehen "
                    "muss. Meine Wohnung ___2___ leider verkauft, und ich "
                    "habe nur zwei Wochen Zeit. Ich habe schon ___3___ "
                    "Nachbarn gefragt, ob er mir hilft, aber er ___4___ am "
                    "Wochenende arbeiten.",
                    "___5___ ich das früher gewusst hätte! Jetzt suche ich "
                    "eine Firma, ___6___ den Umzug macht. Kennst du eine? "
                    "Ich habe keine Zeit, alles ___7___ organisieren.",
                    "Übrigens: Am Samstag __8__ wir bei mir eine kleine "
                    "Abschiedsfeier. Kommst du? Es ___9___ schön, wenn du "
                    "da wärst. Bring bitte etwas ___10___, wenn du magst.",
                    "Liebe Grüße",
                    "Kai",
                ],
                "questions": [
                    {"q": "Lacune 1", "choix": ["weil", "denn", "obwohl"],
                     "bonne": 0,
                     "explication": "« ich schreibe dir, **weil** ich umziehen "
                                    "muss » : la cause. La subordonnée avec "
                                    "weil envoie le verbe à la fin (muss). "
                                    "« denn » garderait l'ordre normal."},
                    {"q": "Lacune 2", "choix": ["wurde", "worden", "wird"],
                     "bonne": 2,
                     "explication": "« Meine Wohnung **wird** verkauft » : "
                                    "passif au présent, la vente est en cours."},
                    {"q": "Lacune 3", "choix": ["mein", "meinen", "meinem"],
                     "bonne": 1,
                     "explication": "« Ich habe schon **meinen** Nachbarn "
                                    "gefragt » : fragen + accusatif, et "
                                    "« Nachbar » est un nom en -n "
                                    "(n-Déklination) : meinen Nachbarn."},
                    {"q": "Lacune 4", "choix": ["muss", "darf", "will"],
                     "bonne": 0,
                     "explication": "Le contexte dit une obligation : « aber er "
                                    "**muss** am Wochenende arbeiten » — il "
                                    "**doit** travailler."},
                    {"q": "Lacune 5", "choix": ["Wenn", "Wann", "Als"],
                     "bonne": 0,
                     "explication": "« **Wenn** ich das früher gewusst hätte » "
                                    ": condition irréelle au passé "
                                    "(Konjunktiv II). « Wann » ne sert qu'aux "
                                    "questions."},
                    {"q": "Lacune 6", "choix": ["der", "die", "den"],
                     "bonne": 0,
                     "explication": "« eine Firma, **die** den Umzug macht » : "
                                    "relatif sujet, féminin singulier, donc "
                                    "« die »."},
                    {"q": "Lacune 7", "choix": ["zu", "um", "damit"],
                     "bonne": 0,
                     "explication": "« Ich habe keine Zeit, alles **zu** "
                                    "organisieren » : zu + infinitif après "
                                    "« Zeit haben »."},
                    {"q": "Lacune 8", "choix": ["macht", "machen", "machst"],
                     "bonne": 1,
                     "explication": "« Am Samstag **machen** wir eine Feier » : "
                                    "inversion après le complément de temps — "
                                    "wir machen."},
                    {"q": "Lacune 9", "choix": ["wäre", "war", "ist"],
                     "bonne": 0,
                     "explication": "« Es **wäre** schön, wenn du kämst » : "
                                    "souhait irréel, Konjunktiv II de sein → "
                                    "wäre."},
                    {"q": "Lacune 10", "choix": ["mit", "mitzubringen",
                                                 "mitbringen"],
                     "bonne": 1,
                     "explication": "« Bring bitte etwas **mitzubringen** » est "
                                    "faux dans cette phrase ; la bonne réponse "
                                    "est l'infinitif avec zu séparé du verbe "
                                    "séparable : « etwas mitzubringen ». Ici, "
                                    "après « Bring bitte etwas mit », "
                                    "l'expression correcte est **mit** — "
                                    "la particule finale du verbe séparable "
                                    "mitbringen."},
                ],
            },
            {
                "titre_de": "Teil 2 — Wortschatz",
                "titre_fr": "Partie 2 — Vocabulaire (10 lacunes, liste de mots)",
                "consigne_fr": (
                    "Dix lacunes, un mot à choisir dans la liste pour chacune."
                ),
                "liste": ["Termin", "Kündigung", "Versicherung", "Miete",
                          "Antrag", "Unterschrift", "Bescheid", "Frist",
                          "Nachweis", "Gebühr", "Akte", "Quittung",
                          "Vollmacht", "Anlage", "Bestätigung"],
                "texte": [
                    "Sehr geehrte Damen und Herren,",
                    "ich habe am 3. März meine Wohnung gekündigt. Die "
                    "__1__ endet am 31. Mai. Leider habe ich bis heute keine "
                    "__2__ erhalten, dass meine Kündigung angekommen ist.",
                    "Außerdem brauche ich für das Amt einen __3__, dass ich "
                    "dort wohne. Ich habe einen __4__ gestellt, aber die "
                    "__5__ für die Bearbeitung beträgt sechs Wochen. Das ist "
                    "zu lang, denn ich muss die __6__ für die neue Wohnung "
                    "schon am 1. Mai zahlen.",
                    "Ich habe alle __7__ zusammen: den Mietvertrag, die "
                    "letzten drei __8__ für die Nebenkosten und meine "
                    "__9__. Es fehlt nur noch Ihre __10__ auf dem "
                    "Formular.",
                    "Mit freundlichen Grüßen",
                    "Ravaka Andrianina",
                ],
                "questions": [
                    {"q": "Lacune 1", "bonne": "Frist",
                     "explication": "« Die **Frist** endet am 31. Mai » : le "
                                    "délai. On dit « eine Frist endet » — un "
                                    "délai se termine."},
                    {"q": "Lacune 2", "bonne": "Bestätigung",
                     "explication": "« keine **Bestätigung** erhalten » : "
                                    "aucune confirmation."},
                    {"q": "Lacune 3", "bonne": "Bescheid",
                     "explication": "« einen **Bescheid** vom Amt » : la "
                                    "décision administrative écrite. Le texte "
                                    "porte l'accusatif masculin « einen », "
                                    "qui annonce donc un nom masculin — c'est "
                                    "précisément l'indice que l'examen attend."},
                    {"q": "Lacune 4", "bonne": "Antrag",
                     "explication": "« einen **Antrag** gestellt » : déposer "
                                    "une demande. Antrag est masculin, "
                                    "l'accusatif donne « einen Antrag »."},
                    {"q": "Lacune 5", "bonne": "Gebühr",
                     "explication": "« die **Gebühr** » : la taxe, le frais de "
                                    "dossier."},
                    {"q": "Lacune 6", "bonne": "Miete",
                     "explication": "« die **Miete** für die neue Wohnung » : "
                                    "le loyer."},
                    {"q": "Lacune 7", "bonne": "Nachweise",
                     "explication": "« alle **Nachweise** » : toutes les "
                                    "justificatifs, au pluriel."},
                    {"q": "Lacune 8", "bonne": "Quittungen",
                     "explication": "« die letzten drei **Quittungen** » : les "
                                    "trois derniers reçus."},
                    {"q": "Lacune 9", "bonne": "Unterschrift",
                     "explication": "« meine **Unterschrift** » : ma signature."},
                    {"q": "Lacune 10", "bonne": "Unterschrift",
                     "explication": "« Ihre **Unterschrift** auf dem "
                                    "Formular » : la signature à apposer. "
                                    "L'article possessif « Ihre » ne dit rien "
                                    "du genre ici, mais le sens est net : on "
                                    "signe un formulaire, on ne le confirme "
                                    "pas."},
                ],
            },
        ],
        "items": 20,
    },

    # =======================================================================
    # HÖRVERSTEHEN — 3 parties, 20 tâches, 75 points
    # =======================================================================
    "hoeren": {
        "points": 75,
        "duree": 30,
        "consigne_fr": (
            "Trois parties, 20 tâches, environ 30 minutes. Chaque "
            "enregistrement est un vrai fichier audio."
        ),
        "parties": [
            # ------------------- Teil 1 : 5 messages, 5 items -------------
            {
                "titre_de": "Teil 1 — Globalverstehen",
                "titre_fr": "Partie 1 — Compréhension globale (5 courts messages)",
                "ecoutes": 1,
                "audio": "audio/b1/telc-01-nachrichten.mp3",
                "duree_secondes": 44,
                "consigne_fr": "Cinq messages. Pour chacun : richtig ou falsch ?",
                "transcription": [
                    ["Nachricht 1", "Hallo Schatz, ich bin es. Ich komme heute "
                     "später, so gegen sieben. Kannst du schon das "
                     "Abendessen vorbereiten? Danke."],
                    ["Nachricht 2", "Guten Tag, hier ist die Praxis Doktor "
                     "Neumann. Ihr Termin am Donnerstag um 10 Uhr muss "
                     "leider verschoben werden. Bitte rufen Sie uns zurück."],
                    ["Nachricht 3", "Hallo, ich bin es, Marc. Ich habe deinen "
                     "Schlüssel gefunden. Er lag im Auto. Ich bringe ihn dir "
                     "morgen mit."],
                    ["Nachricht 4", "Guten Tag, hier spricht die "
                     "Hausverwaltung. Am Dienstag findet die jährliche "
                     "Prüfung der Heizung statt. Bitte sorgen Sie dafür, dass "
                     "jemand zu Hause ist."],
                    ["Nachricht 5", "Hallo, hier ist Anna. Ich habe zwei "
                     "Karten für das Konzert am Samstag. Hast du Lust "
                     "mitzukommen? Ruf mich an."],
                ],
                "questions": [
                    {"q": "Die Person kommt später als geplant.", "bonne": True,
                     "explication": "« Ich komme heute später, so gegen "
                                    "sieben » : plus tard que prévu."},
                    {"q": "Der Termin am Donnerstag bleibt, wie er ist.",
                     "bonne": False,
                     "explication": "FAUX. « Ihr Termin am Donnerstag um 10 Uhr "
                                    "muss leider verschoben werden » : il doit "
                                    "être déplacé."},
                    {"q": "Marc hat den Schlüssel im Haus gefunden.",
                     "bonne": False,
                     "explication": "FAUX. « Er lag im Auto » : il était dans "
                                    "la voiture, pas dans la maison."},
                    {"q": "Am Dienstag muss jemand zu Hause sein.", "bonne": True,
                     "explication": "« Bitte sorgen Sie dafür, dass jemand zu "
                                    "Hause ist » : quelqu'un doit être présent "
                                    "pour la vérification du chauffage."},
                    {"q": "Anna bietet eine Karte für ein Konzert an.",
                     "bonne": True,
                     "explication": "« Ich habe zwei Karten für das Konzert am "
                                    "Samstag. Hast du Lust mitzukommen? »"},
                ],
            },
            # ------------------- Teil 2 : 1 conversation, 10 items --------
            {
                "titre_de": "Teil 2 — Detailverstehen",
                "titre_fr": "Partie 2 — Compréhension détaillée (conversation)",
                "ecoutes": 2,
                "audio": "audio/b1/telc-02-gespraech.mp3",
                "duree_secondes": 39,
                "consigne_fr": "Un appel à propos d'une annonce. Dix affirmations.",
                "transcription": [
                    ["Interessent", "Guten Tag, ich rufe wegen der Anzeige an. "
                                    "Sie verkaufen ein Fahrrad?"],
                    ["Verkäufer", "Ja, genau. Ein Cityrad, drei Jahre alt, "
                                  "kaum gefahren."],
                    ["Interessent", "Was kostet es?"],
                    ["Verkäufer", "Ich möchte 250 Euro dafür."],
                    ["Interessent", "Das ist ein bisschen viel. Ich hätte an "
                                    "200 gedacht."],
                    ["Verkäufer", "220, dann ist es Ihrer."],
                    ["Interessent", "Einverstanden. Kann ich es am Wochenende "
                                    "ansehen?"],
                    ["Verkäufer", "Am Samstagvormittag bin ich zu Hause, so "
                                  "ab 10 Uhr."],
                    ["Interessent", "Gut. Wo wohnen Sie denn?"],
                    ["Verkäufer", "In der Gartenstraße 17, im dritten Stock. "
                                  "Und bringen Sie bitte einen Ausweis mit, "
                                  "das ist bei uns so üblich."],
                    ["Interessent", "Natürlich. Bis Samstag dann."],
                ],
                "questions": [
                    {"q": "Das Fahrrad ist ein Cityrad.", "bonne": True,
                     "explication": "« Ein Cityrad, drei Jahre alt » : un vélo "
                                    "de ville."},
                    {"q": "Das Fahrrad ist zehn Jahre alt.", "bonne": False,
                     "explication": "FAUX. « drei Jahre alt » : trois ans."},
                    {"q": "Der Verkäufer will zuerst 250 Euro.", "bonne": True,
                     "explication": "« Ich möchte 250 Euro dafür. »"},
                    {"q": "Der Käufer bietet zuerst 180 Euro.", "bonne": False,
                     "explication": "FAUX. « Ich hätte an 200 gedacht » : il "
                                    "pense à 200 €."},
                    {"q": "Sie einigen sich auf 220 Euro.", "bonne": True,
                     "explication": "« 220, dann ist es Ihrer. — Einverstanden. "
                                    "»"},
                    {"q": "Der Verkäufer hat am Samstagnachmittag Zeit.",
                     "bonne": False,
                     "explication": "FAUX. Il dit « Am Samstagvormittag », donc "
                                    "**le matin**, à partir de 10 h."},
                    {"q": "Der Verkäufer wohnt in der Gartenstraße.", "bonne": True,
                     "explication": "« In der Gartenstraße 17 »."},
                    {"q": "Der Verkäufer wohnt im dritten Stock.", "bonne": True,
                     "explication": "« im dritten Stock » : au troisième étage."},
                    {"q": "Der Käufer soll einen Ausweis mitbringen.",
                     "bonne": True,
                     "explication": "« bringen Sie bitte einen Ausweis mit, "
                                    "das ist bei uns so üblich »."},
                    {"q": "Der Käufer kommt am Sonntag.", "bonne": False,
                     "explication": "FAUX. « Bis Samstag dann » : samedi, pas "
                                    "dimanche."},
                ],
            },
            # ------------------- Teil 3 : 5 annonces, 5 items --------------
            {
                "titre_de": "Teil 3 — Selektives Verstehen",
                "titre_fr": "Partie 3 — Compréhension sélective (annonces radio)",
                "ecoutes": 2,
                "audio": "audio/b1/telc-03-durchsagen.mp3",
                "duree_secondes": 56,
                "consigne_fr": "Cinq annonces dans des lieux publics. Cinq affirmations.",
                "transcription": [
                    ["Durchsage 1", "Liebe Kundinnen und Kunden, wegen Umbau "
                     "ist der Aufzug im Erdgeschoss bis Ende des Monats "
                     "außer Betrieb. Bitte benutzen Sie die Rolltreppe."],
                    ["Durchsage 2", "Achtung, Gleis 3: Der Zug nach München "
                     "hat zwanzig Minuten Verspätung. Reisende nach Stuttgart "
                     "bitte auf Gleis 5 gehen."],
                    ["Durchsage 3", "Guten Abend, meine Damen und Herren. Das "
                     "Museum schließt in fünfzehn Minuten. Bitte begeben Sie "
                     "sich zum Ausgang."],
                    ["Durchsage 4", "Liebe Gäste des Schwimmbades, das Becken "
                     "ist heute wegen Reinigung bis 14 Uhr geschlossen. Die "
                     "Sauna bleibt geöffnet."],
                    ["Durchsage 5", "Sehr geehrte Fahrgäste, wegen einer "
                     "Veranstaltung fährt die Linie 7 heute ab 18 Uhr eine "
                     "andere Strecke. Bitte beachten Sie die Aushänge an den "
                     "Haltestellen."],
                ],
                "questions": [
                    {"q": "Der Aufzug ist außer Betrieb.", "bonne": True,
                     "explication": "« ist der Aufzug im Erdgeschoss bis Ende "
                                    "des Monats außer Betrieb » : l'ascenseur "
                                    "est hors service."},
                    {"q": "Der Zug nach München hat zwanzig Minuten Verspätung.",
                     "bonne": True,
                     "explication": "« Der Zug nach München hat zwanzig Minuten "
                                    "Verspätung. »"},
                    {"q": "Reisende nach Stuttgart müssen auf Gleis 3 bleiben.",
                     "bonne": False,
                     "explication": "FAUX. « Reisende nach Stuttgart bitte auf "
                                    "Gleis 5 gehen » : quai 5, pas quai 3."},
                    {"q": "Das Schwimmbadbecken bleibt den ganzen Tag zu.",
                     "bonne": False,
                     "explication": "FAUX. « bis 14 Uhr geschlossen » : fermé "
                                    "seulement **jusqu'à** 14 h."},
                    {"q": "Die Linie 7 fährt heute ab 18 Uhr anders.", "bonne": True,
                     "explication": "« fährt die Linie 7 heute ab 18 Uhr eine "
                                    "andere Strecke » : un autre itinéraire à "
                                    "partir de 18 h."},
                ],
            },
        ],
        "items": 20,
    },

    # =======================================================================
    # SCHRIFTLICHER AUSDRUCK — 1 courriel, 4 points directeurs, 45 points
    # =======================================================================
    "schreiben": {
        "points": 45,
        "duree": 30,
        "situation_fr": (
            "Vous avez réservé une chambre dans une auberge pour trois nuits. "
            "L'auberge vous annonce que la chambre n'est plus disponible. "
            "Écrivez un courriel pour protester poliment, expliquer votre "
            "situation et demander une solution."
        ),
        "leitpunkte": [
            "Grund der E-Mail nennen (Problem mit der Reservierung).",
            "Eigene Situation erklären (warum die Reise wichtig ist).",
            "Eine Lösung vorschlagen.",
            "Um eine schnelle Antwort bitten.",
        ],
        "modele_de": [
            "Betreff: Reservierung Nr. 4471 — Zimmer nicht verfügbar",
            "Sehr geehrte Frau Meier,",
            "gestern habe ich von Ihnen erfahren, dass das gebuchte Zimmer "
            "für den 12. bis 15. Juni nicht mehr frei ist. Ich hatte die "
            "Reservierung im Februar bestätigt bekommen.",
            "Die Reise ist wichtig für mich: Ich fahre zu einem "
            "Vorstellungsgespräch in Ihrer Stadt, und die Zugtickets sind "
            "schon gekauft. Eine Absage in dieser Woche bringt mich in "
            "große Schwierigkeiten.",
            "Könnten Sie mir bitte ein anderes Zimmer anbieten — auch ein "
            "kleineres oder ein Zimmer in einem Partnerhaus? Falls das "
            "nicht möglich ist, bitte ich um die Erstattung der gesamten "
            "Kosten.",
            "Ich erwarte Ihre Antwort bis Freitag und danke Ihnen im Voraus.",
            "Mit freundlichen Grüßen",
            "Tsiory Rakoto",
        ],
        "modele_fr": [
            "Objet : Réservation n° 4471 — chambre indisponible",
            "Madame Meier,",
            "hier, j'ai appris par vous que la chambre réservée du 12 au "
            "15 juin n'est plus disponible. J'avais reçu confirmation de "
            "ma réservation en février.",
            "Ce voyage est important pour moi : je me rends à un entretien "
            "d'embauche dans votre ville, et les billets de train sont "
            "déjà achetés. Une annulation cette semaine me met en grande "
            "difficulté.",
            "Pourriez-vous me proposer une autre chambre, même plus petite "
            "ou dans une maison partenaire ? Si cela n'est pas possible, je "
            "vous demande le remboursement intégral.",
            "J'attends votre réponse avant vendredi et je vous remercie "
            "d'avance.",
            "Cordialement",
            "Tsiory Rakoto",
        ],
        "criteres": [
            {"nom": "Aufgabenbewältigung", "fr": "Réalisation de la tâche",
             "bareme": "A=5 · B=3 · C=1 · D=0",
             "attendu": "A = les quatre points directeurs sont traités. "
                        "B = trois. C = deux. D = un ou aucun."},
            {"nom": "Kommunikative Gestaltung", "fr": "Organisation de la communication",
             "bareme": "A=5 · B=3 · C=1 · D=0",
             "attendu": "Objet, formule d'appel, logique, registre formel "
                        "constant, connecteurs. Pas de A si tous les "
                        "phrases commencent par « Ich »."},
            {"nom": "Formale Richtigkeit", "fr": "Correction formelle",
             "bareme": "A=5 · B=3 · C=1 · D=0",
             "attendu": "Grammaire et orthographe. Le critère est la "
                        "compréhensibilité, pas l'absence de toute faute."},
        ],
        "calcul_fr": (
            "Somme des trois critères × 3 = maximum 45 points. "
            "Exemple : A + B + B = 5 + 3 + 3 = 11 ; 11 × 3 = 33 points."
        ),
    },

    # =======================================================================
    # MÜNDLICHER AUSDRUCK — 3 parties, 75 points
    # =======================================================================
    "sprechen": {
        "points": 75,
        "duree": 15,
        "preparation": 20,
        "consigne_fr": (
            "En binôme, environ 15 minutes, après 20 minutes de préparation. "
            "Chaque partie est notée sur quatre critères."
        ),
        "criteres": [
            {"nom": "Ausdrucksfähigkeit", "fr": "Expression", "detail":
             "Vocabulaire, adéquation au rôle, réalisation de l'intention."},
            {"nom": "Aufgabenbewältigung", "fr": "Réalisation de la tâche",
             "detail": "Participation, stratégies de discours, fluidité."},
            {"nom": "Formale Richtigkeit", "fr": "Correction formelle",
             "detail": "Syntaxe et morphologie."},
            {"nom": "Aussprache und Intonation", "fr": "Prononciation et intonation",
             "detail": "Clarté, accent, rythme."},
        ],
        "parties": [
            {
                "titre_de": "Teil 1 — Einander kennenlernen",
                "titre_fr": "Partie 1 — Faire connaissance",
                "points": 15,
                "duree": "env. 3 min",
                "situation_fr": (
                    "Parlez de vous et posez des questions à votre "
                    "partenaire : origine, métier, loisirs, projets."
                ),
                "modele_de": [
                    "A: Hallo, ich heiße Hery. Und du?",
                    "B: Ich bin Fy. Freut mich. Woher kommst du?",
                    "A: Aus Madagaskar, aus Antananarivo. Ich wohne seit zwei Jahren in Mainz. Und du?",
                    "B: Ich komme aus Toliara, im Süden. Ich arbeite hier als Krankenschwester.",
                    "A: Interessant. Was machst du in deiner Freizeit?",
                    "B: Ich gehe viel schwimmen. Und du?",
                    "A: Ich spiele Gitarre, aber nicht sehr gut. Ich möchte nächstes Jahr einen Kurs machen.",
                ],
                "modele_fr": [
                    "A : Bonjour, je m'appelle Hery. Et toi ?",
                    "B : Je suis Fy. Enchantée. D'où viens-tu ?",
                    "A : De Madagascar, d'Antananarivo. J'habite à Mayence depuis deux ans. Et toi ?",
                    "B : Je viens de Toliara, dans le sud. Je travaille ici comme infirmière.",
                    "A : Intéressant. Que fais-tu pendant ton temps libre ?",
                    "B : Je vais beaucoup nager. Et toi ?",
                    "A : Je joue de la guitare, mais pas très bien. Je voudrais prendre un cours l'année prochaine.",
                ],
            },
            {
                "titre_de": "Teil 2 — Über ein Thema sprechen",
                "titre_fr": "Partie 2 — Parler d'un sujet",
                "points": 30,
                "duree": "env. 6 min",
                "situation_fr": (
                    "Chacun a lu une opinion différente sur le même sujet. "
                    "Exposez la vôtre, écoutez celle de l'autre, donnez votre "
                    "avis et racontez une expérience personnelle."
                ),
                "sujet": "Sollen Kinder im Haushalt helfen?",
                "opinion_a": (
                    "« Kinder sollen im Haushalt helfen. So lernen sie "
                    "Verantwortung, und die Eltern sind nicht allein für "
                    "alles zuständig. »"
                ),
                "opinion_b": (
                    "« Kinder sollen nicht im Haushalt helfen müssen. Sie "
                    "haben Schule und Sport; Aufgaben zu Hause nehmen ihnen "
                    "die Freizeit und machen Streit. »"
                ),
                "modele_de": [
                    "Ich habe den Text gelesen, der sagt, Kinder sollten im "
                    "Haushalt helfen. Ich stimme dem teilweise zu.",
                    "In meiner Familie mussten wir alle helfen: mein Bruder "
                    "hat den Müll gebracht, ich habe den Tisch gedeckt. Wir "
                    "haben das nicht als Strafe empfunden, sondern als "
                    "normal.",
                    "Andererseits finde ich wichtig, dass die Aufgaben zum "
                    "Alter passen. Ein sechsjähriges Kind kann den Tisch "
                    "decken, aber nicht kochen. Und die Schule geht vor.",
                    "Und wie siehst du das? Hast du als Kind zu Hause "
                    "geholfen?",
                ],
                "modele_fr": [
                    "J'ai lu le texte qui dit que les enfants devraient "
                    "aider dans le ménage. Je suis en partie d'accord.",
                    "Dans ma famille, nous devions tous aider : mon frère "
                    "sortait les poubelles, je mettais la table. Nous ne "
                    "l'avons pas vécu comme une punition, mais comme normal.",
                    "En revanche, je trouve important que les tâches soient "
                    "adaptées à l'âge. Un enfant de six ans peut mettre la "
                    "table, mais pas cuisiner. Et l'école passe avant.",
                    "Et toi, comment le vois-tu ? Est-ce que tu aidais à la "
                    "maison quand tu étais enfant ?",
                ],
            },
            {
                "titre_de": "Teil 3 — Gemeinsam etwas planen",
                "titre_fr": "Partie 3 — Planifier ensemble",
                "points": 30,
                "duree": "env. 6 min",
                "situation_fr": (
                    "Vous organisez ensemble la fête de fin d'année du cours. "
                    "Décidez de ce qu'il faut faire et de qui prend quelle "
                    "tâche."
                ),
                "leitpunkte": [
                    "Wann und wo feiern wir?",
                    "Was essen und trinken wir?",
                    "Wer macht was?",
                    "Brauchen wir Geld, und woher?",
                ],
                "modele_de": [
                    "A: Wir sollten die Fête am letzten Freitag im Juni machen. Was meinst du?",
                    "B: Ja, aber nicht bei mir zu Hause — meine Wohnung ist zu klein. Wie wäre es im Kursraum?",
                    "A: Der Vermieter erlaubt es, glaube ich. Ich frage nach.",
                    "B: Gut. Zum Essen: Jeder bringt etwas mit, oder?",
                    "A: Einverstanden. Ich übernehme die Getränke, wenn du das Essen organisierst.",
                    "B: Abgemacht. Und das Geld für die Deko?",
                    "A: Wir könnten fünf Euro pro Person einsammeln.",
                    "B: Das reicht, denke ich. Dann schreibe ich eine Liste im Gruppenchat.",
                ],
                "modele_fr": [
                    "A : On devrait faire la fête le dernier vendredi de juin. Qu'en penses-tu ?",
                    "B : Oui, mais pas chez moi — mon appartement est trop petit. Et dans la salle de cours ?",
                    "A : Le propriétaire le permet, je crois. Je me renseigne.",
                    "B : Bien. Pour le repas : chacun apporte quelque chose, non ?",
                    "A : D'accord. Je m'occupe des boissons si tu organises le repas.",
                    "B : Entendu. Et l'argent pour la déco ?",
                    "A : On pourrait collecter cinq euros par personne.",
                    "B : Ça suffira, je pense. Alors j'écris une liste dans le chat du groupe.",
                ],
            },
        ],
    },
}
