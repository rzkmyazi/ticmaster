# -*- coding: utf-8 -*-
"""Stations de révision du parcours A2.1 — st1 à st4.

Quatre haltes, comme dans le manuel de référence :

* **st1** — après les unités 1 à 4 (histoire, médias, week-end, école) ;
* **st2** — après les unités 5 à 7 (travail, logement, fêtes) ;
* **st3** — après les unités 8 à 11 (formation, santé, emploi, déplacements) ;
* **st4** — après les unités 12 à 14 (rencontres, banques, amis).

Une station n'apprend rien de neuf : elle **rebrasse** les points de grammaire
et le vocabulaire des unités précédentes, dans des situations nouvelles, pour
consolider avant d'avancer. Le bilan global A2.1 clôt le parcours.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

# ===========================================================================
# STATION 1 — après les unités 1 à 4
# ===========================================================================
ST1_LEÇONS = [
    lecon(
        cle="st1-l01", ordre=1, minutes=30,
        titre_de="Rückblick 1 — Perfekt und Nebensätze",
        titre_fr="Révision 1 — Le Perfekt et les subordonnées",
        objectifs=[
            "Réviser le Perfekt avec sein et haben.",
            "Employer les subordonnées weil et dass.",
            "Raconter une expérience.",
        ],
        intro=(
            "Cette station reprend les unités 1 et 2 sans rien ajouter. Le "
            "Perfekt raconte ce qui est passé : **Ich bin nach Berlin gegangen**, "
            "**Ich habe einen Film gesehen**. Les subordonnées **weil** et "
            "**dass** relient deux idées et placent le verbe à la fin."
        ),
        grammaire=[
            grammaire(
                titre="1. Le Perfekt — bilan",
                texte=(
                    "Le Perfekt se forme avec **haben** ou **sein** + participe "
                    "passé. **haben** : la plupart des verbes (**Ich habe "
                    "gespielt**). **sein** : les verbes de mouvement et de "
                    "changement (**Ich bin gegangen**, **Ich bin gekommen**, "
                    "**Ich bin geblieben**). Le participe est souvent **ge-…-t** "
                    "(gespielt), parfois irrégulier (gegangen, gesehen, gelesen)."
                ),
                tableau={
                    "entetes": ["Verbe", "Auxiliaire", "Exemple"],
                    "lignes": [
                        ["gehen", "sein", "Ich bin gegangen."],
                        ["kommen", "sein", "Ich bin gekommen."],
                        ["spielen", "haben", "Ich habe gespielt."],
                        ["sehen", "haben", "Ich habe gesehen."],
                        ["lesen", "haben", "Ich habe gelesen."],
                        ["bleiben", "sein", "Ich bin geblieben."],
                    ],
                },
                exemples=[
                    ["Ich bin letzte Woche nach Berlin gegangen.",
                     "Je suis allé à Berlin la semaine dernière.", "mouvement : sein"],
                    ["Ich habe einen Film gesehen.", "J'ai vu un film.", "haben"],
                    ["Er ist um acht Uhr gekommen.", "Il est venu à huit heures.",
                     "venir : sein"],
                    ["Wir haben viel gelernt.", "Nous avons beaucoup appris.",
                     "haben + participe"],
                    ["Sie ist geblieben.", "Elle est restée.", "rester : sein"],
                ],
                erreurs=[
                    ["Ich habe gegangen.", "Ich bin gegangen.",
                     "mouvement : sein, pas haben."],
                    ["Ich bin gesehen.", "Ich habe gesehen.", "voir : haben."],
                ],
                comparaison=(
                    "Le Perfekt allemand correspond au passé composé français, "
                    "mais l'auxiliaire dépend du verbe, pas du sens."
                ),
                conseil="Mouvement/changement → sein ; le reste → haben.",
            ),
            grammaire(
                titre="2. Les subordonnées weil et dass",
                texte=(
                    "**weil** exprime la cause : **Ich lerne Deutsch, weil ich in "
                    "Deutschland arbeiten will.** **dass** introduit une "
                    "proposition complétive : **Ich weiß, dass du lernst.** Dans "
                    "les deux cas, le verbe conjugué est **à la fin**."
                ),
                tableau={
                    "entetes": ["Conjonction", "Sens", "Exemple"],
                    "lignes": [
                        ["weil", "parce que", "…, weil ich lerne."],
                        ["dass", "que", "…, dass du lernst."],
                        ["verbe", "à la fin", "…, weil ich Deutsch lerne."],
                    ],
                },
                exemples=[
                    ["Ich lerne Deutsch, weil ich eine Arbeit finde.",
                     "J'apprends l'allemand parce que je trouve un travail.", "weil"],
                    ["Ich weiß, dass du viel lernst.", "Je sais que tu apprends beaucoup.",
                     "dass"],
                    ["Er kommt nicht, weil er krank ist.",
                     "Il ne vient pas parce qu'il est malade.", "weil + verbe à la fin"],
                    ["Sie sagt, dass sie morgen kommt.",
                     "Elle dit qu'elle vient demain.", "dass"],
                    ["Wir bleiben, weil das Fest schön ist.",
                     "Nous restons parce que la fête est belle.", "weil"],
                ],
                erreurs=[
                    ["Ich lerne Deutsch, weil ich finde eine Arbeit.",
                     "Ich lerne Deutsch, weil ich eine Arbeit finde.",
                     "verbe à la fin après weil."],
                    ["Ich weiß, dass du lernst.",
                     "Ich weiß, dass du lernst.", "correct."],
                ],
                comparaison=(
                    "En français, « parce que » et « que » gardent l'ordre "
                    "sujet-verbe. L'allemand place le verbe à la fin de la "
                    "subordonnée."
                ),
                conseil="weil = cause ; dass = que ; verbe à la fin.",
            ),
        ],
        vocabulaire=[
            mot("die Erfahrung (die Erfahrungen)", "l'expérience",
                "Ich habe eine Erfahrung gemacht.", "J'ai fait une expérience."),
            mot("die Geschichte (die Geschichten)", "l'histoire",
                "Die Geschichte ist lang.", "L'histoire est longue."),
            mot("das Erlebnis (die Erlebnisse)", "l'événement vécu",
                "Das Erlebnis war schön.", "L'événement était beau."),
            mot("der Film (die Filme)", "le film", "Der Film ist gut.",
                "Le film est bon."),
            mot("die Sendung (die Sendungen)", "l'émission", "Die Sendung ist neu.",
                "L'émission est nouvelle."),
            mot("die Zeitung (die Zeitungen)", "le journal", "Die Zeitung ist da.",
                "Le journal est là."),
            mot("das Handy (die Handys)", "le téléphone portable",
                "Das Handy klingelt.", "Le téléphone sonne."),
            mot("das Internet (sans pluriel)", "internet", "Ich nutze das Internet.",
                "J'utilise internet."),
            mot("die App (die Apps)", "l'application", "Die App ist praktisch.",
                "L'application est pratique."),
            mot("die Nachricht (die Nachrichten)", "le message", "Die Nachricht ist da.",
                "Le message est là."),
            mot("erzählen", "raconter", "Ich erzähle eine Geschichte.",
                "Je raconte une histoire."),
            mot("passieren", "se passer", "Was ist passiert?", "Que s'est-il passé ?"),
            mot("verstehen", "comprendre", "Ich verstehe dich.", "Je te comprends."),
            mot("nutzen", "utiliser", "Ich nutze das Internet.", "J'utilise internet."),
            mot("lernen", "apprendre", "Ich lerne Deutsch.", "J'apprends l'allemand."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Erfahrung erzählen",
                presentation="Amina raconte un voyage à Leila.",
                situation="Dans un café, un samedi.",
                lignes=[
                    ("Leila", "Was hast du letzte Woche gemacht?",
                     "Qu'as-tu fait la semaine dernière ?"),
                    ("Amina", "Ich bin nach Hamburg gegangen.",
                     "Je suis allée à Hambourg."),
                    ("Leila", "Warum?", "Pourquoi ?"),
                    ("Amina", "Weil ich eine Freundin besucht habe.",
                     "Parce que j'ai rendu visite à une amie."),
                    ("Leila", "Das ist schön. Was habt ihr gemacht?",
                     "C'est bien. Qu'avez-vous fait ?"),
                    ("Amina", "Wir haben viel geredet und einen Film gesehen.",
                     "Nous avons beaucoup parlé et regardé un film."),
                ],
                explications=[
                    {"expression": "Was hast du … gemacht?",
                     "sens": "qu'as-tu fait… ?",
                     "note": "Perfekt avec haben."},
                    {"expression": "Weil ich … besucht habe",
                     "sens": "parce que j'ai rendu visite…",
                     "note": "weil + verbe à la fin."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Über ein Video sprechen",
                presentation="Jonas et Amina parlent d'une vidéo en ligne.",
                situation="Au téléphone, un soir.",
                lignes=[
                    ("Jonas", "Hast du das neue Video gesehen?", "As-tu vu la nouvelle vidéo ?"),
                    ("Amina", "Ja, ich habe es gestern gesehen.", "Oui, je l'ai vue hier."),
                    ("Jonas", "Ich weiß, dass es sehr populär ist.",
                     "Je sais qu'elle est très populaire."),
                    ("Amina", "Weil sie lustig ist.", "Parce qu'elle est drôle."),
                    ("Jonas", "Ich habe sie zwei Mal gesehen.",
                     "Je l'ai vue deux fois."),
                    ("Amina", "Dann verstehst du alles.", "Alors tu comprends tout."),
                ],
                explications=[
                    {"expression": "Ich weiß, dass …", "sens": "je sais que…",
                     "note": "dass + verbe à la fin."},
                    {"expression": "Weil sie lustig ist.",
                     "sens": "parce qu'elle est drôle",
                     "note": "weil + verbe à la fin."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "g", "explication": "« gu » dur.", "exemples": ["ganz", "geben", "gut"]},
        ],
        erreurs=[
            ["Ich habe gegangen.", "Ich bin gegangen.", "mouvement : sein."],
            ["Ich lerne Deutsch, weil ich finde eine Arbeit.",
             "Ich lerne Deutsch, weil ich eine Arbeit finde.", "verbe à la fin."],
        ],
        resume=(
            "Perfekt : haben (la plupart) / sein (mouvement, changement). "
            "Subordonnées weil (cause) et dass (que) : verbe à la fin."
        ),
        essentiel=[
            "sein : gehen, kommen, bleiben ; haben : les autres.",
            "weil = parce que ; dass = que.",
            "Verbe à la fin de la subordonnée.",
            "Vocabulaire : Geschichte, Erlebnis, Film, Zeitung, Handy.",
        ],
        expressions=[
            "Ich bin nach Berlin gegangen. — Je suis allé à Berlin.",
            "Ich habe einen Film gesehen. — J'ai vu un film.",
            "Weil ich … — Parce que je…",
            "Ich weiß, dass … — Je sais que…",
        ],
    ),
    lecon(
        cle="st1-l02", ordre=2, minutes=30,
        titre_de="Rückblick 2 — Wochenende und Wechselpräpositionen",
        titre_fr="Révision 2 — Le week-end et les Wechselpräpositionen",
        objectifs=[
            "Distinguer datif et accusatif avec les Wechselpräpositionen.",
            "Répondre avec ja, nein, doch.",
            "Décrire un week-end.",
        ],
        intro=(
            "L'unité 3 a introduit les **Wechselpräpositionen** (wechseln = "
            "changer) : **in, an, auf, unter, über, vor, hinter, neben, zwischen**. "
            "Question de lieu (**wo ?**) → datif ; direction (**wohin ?**) → "
            "accusatif."
        ),
        grammaire=[
            grammaire(
                titre="1. Les Wechselpräpositionen : datif ou accusatif ?",
                texte=(
                    "**Wo ?** (lieu, datif) : **Das Buch liegt auf dem Tisch.** "
                    "**Wohin ?** (direction, accusatif) : **Ich lege das Buch "
                    "auf den Tisch.** Les prépositions : in, an, auf, unter, "
                    "über, vor, hinter, neben, zwischen."
                ),
                tableau={
                    "entetes": ["Préposition", "Wo ? (datif)", "Wohin ? (accusatif)"],
                    "lignes": [
                        ["in", "in dem Haus", "in das Haus"],
                        ["an", "an dem Fenster", "an das Fenster"],
                        ["auf", "auf dem Tisch", "auf den Tisch"],
                        ["unter", "unter dem Tisch", "unter den Tisch"],
                        ["zwischen", "zwischen den Stühlen", "zwischen die Stühle"],
                    ],
                },
                exemples=[
                    ["Das Buch liegt auf dem Tisch.", "Le livre est sur la table.",
                     "wo : datif"],
                    ["Ich lege das Buch auf den Tisch.",
                     "Je pose le livre sur la table.", "wohin : accusatif"],
                    ["Wir sitzen in dem Wohnzimmer.", "Nous sommes assis dans le salon.",
                     "wo : datif"],
                    ["Sie geht in die Küche.", "Elle va à la cuisine.", "wohin : accusatif"],
                    ["Der Hund liegt unter dem Tisch.", "Le chien est sous la table.",
                     "wo : datif"],
                ],
                erreurs=[
                    ["Ich lege das Buch auf dem Tisch.",
                     "Ich lege das Buch auf den Tisch.", "direction : accusatif."],
                    ["Das Buch liegt auf den Tisch.",
                     "Das Buch liegt auf dem Tisch.", "lieu : datif."],
                ],
                comparaison=(
                    "En français, « sur » est le même pour le lieu et le "
                    "mouvement. L'allemand change le cas : datif (lieu) / "
                    "accusatif (direction)."
                ),
                conseil="Wo ? → datif. Wohin ? → accusatif.",
            ),
            grammaire(
                titre="2. ja, nein, doch — répondre à une question",
                texte=(
                    "Réponses : **ja** (oui), **nein** (non), **doch** (si, pour "
                    "contredire une négation). **Kommst du mit?** → **Ja.** / "
                    "**Nein.** / **Doch** (si, je viens, quand on pensait que non).\n\n"
                    "Dans une subordonnée : **…, ja/nein** ne s'emploie pas ; on "
                    "utilise **ob** ou une tournure complète."
                ),
                tableau={
                    "entetes": ["Question", "Réponse"],
                    "lignes": [
                        ["Kommst du mit?", "Ja. / Nein. / Doch."],
                        ["Hast du Zeit?", "Ja, ich habe Zeit."],
                        ["Kommst du nicht?", "Doch, ich komme."],
                        ["Magst du Kaffee?", "Nein, ich mag Tee."],
                    ],
                },
                exemples=[
                    ["Kommst du mit? — Ja.", "Viens-tu ? — Oui.", "ja"],
                    ["Kommst du mit? — Nein.", "Viens-tu ? — Non.", "nein"],
                    ["Kommst du nicht? — Doch, ich komme.",
                     "Tu ne viens pas ? — Si, je viens.", "doch"],
                    ["Hast du Zeit? — Ja, ich habe Zeit.",
                     "As-tu le temps ? — Oui, j'ai le temps.", "ja"],
                    ["Magst du Kaffee? — Nein, ich mag Tee.",
                     "Aimes-tu le café ? — Non, j'aime le thé.", "nein"],
                ],
                erreurs=[
                    ["Kommst du nicht? — Ja.", "Kommst du nicht? — Doch.",
                     "question négative : doch."],
                ],
                comparaison=(
                    "En français, « si » répond à une question négative. "
                    "L'allemand emploie **doch**."
                ),
                conseil="Question négative → doch (pas ja).",
            ),
        ],
        vocabulaire=[
            mot("das Wochenende (die Wochenenden)", "le week-end",
                "Am Wochenende habe ich Zeit.", "Le week-end j'ai le temps."),
            mot("der Samstag (die Samstage)", "samedi", "Am Samstag gehe ich aus.",
                "Samedi je sors."),
            mot("der Sonntag (die Sonntage)", "dimanche", "Am Sonntag ruhe ich mich aus.",
                "Dimanche je me repose."),
            mot("der Ausflug (die Ausflüge)", "la sortie", "Der Ausflug ist schön.",
                "La sortie est belle."),
            mot("die Party (die Partys)", "la soirée", "Die Party ist um acht.",
                "La soirée est à huit heures."),
            mot("das Konzert (die Konzerte)", "le concert", "Das Konzert ist gut.",
                "Le concert est bon."),
            mot("der Film (die Filme)", "le film", "Der Film ist lang.",
                "Le film est long."),
            mot("der Spaziergang (die Spaziergänge)", "la promenade",
                "Der Spaziergang ist schön.", "La promenade est belle."),
            mot("der Tisch (die Tische)", "la table", "Das Buch liegt auf dem Tisch.",
                "Le livre est sur la table."),
            mot("der Stuhl (die Stühle)", "la chaise", "Die Katze sitzt auf dem Stuhl.",
                "Le chat est assis sur la chaise."),
            mot("liegen", "être (posé)", "Das Buch liegt.", "Le livre est posé."),
            mot("legen", "poser", "Ich lege das Buch.", "Je pose le livre."),
            mot("stellen", "poser (debout)", "Ich stelle die Flasche.",
                "Je pose la bouteille."),
            mot("sitzen", "être assis", "Ich sitze.", "Je suis assis."),
            mot("hängen", "être accroché", "Das Bild hängt.", "Le tableau est accroché."),
        ],
        dialogues=[
            dialogue(
                titre="Ein Wochenende beschreiben",
                presentation="Amina raconte son week-end à Jonas.",
                situation="Le lundi matin.",
                lignes=[
                    ("Jonas", "Was hast du am Wochenende gemacht?",
                     "Qu'as-tu fait le week-end ?"),
                    ("Amina", "Am Samstag bin ich in die Stadt gegangen.",
                     "Samedi je suis allée en ville."),
                    ("Jonas", "Und was hast du gemacht?", "Et qu'as-tu fait ?"),
                    ("Amina", "Ich habe ein Konzert gesehen.",
                     "J'ai vu un concert."),
                    ("Jonas", "Warst du mit Freunden da?",
                     "Étais-tu avec des amis ?"),
                    ("Amina", "Ja, meine Freundin war da.",
                     "Oui, mon amie était là."),
                ],
                explications=[
                    {"expression": "in die Stadt gegangen",
                     "sens": "allée en ville",
                     "note": "wohin : accusatif."},
                    {"expression": "Warst du … da?", "sens": "étais-tu là ?",
                     "note": "question."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mein"]},
                ],
            ),
            dialogue(
                titre="Fragen mit doch",
                presentation="Deux amis se posent des questions.",
                situation="Dans la cuisine, un soir.",
                lignes=[
                    ("Leila", "Kommst du morgen nicht mit?",
                     "Tu ne viens pas demain ?"),
                    ("Amina", "Doch, ich komme.", "Si, je viens."),
                    ("Leila", "Magst du keinen Kaffee?", "Tu n'aimes pas le café ?"),
                    ("Amina", "Nein, ich mag Tee.", "Non, j'aime le thé."),
                    ("Leila", "Hast du keine Zeit?", "Tu n'as pas le temps ?"),
                    ("Amina", "Doch, ich habe Zeit.", "Si, j'ai le temps."),
                ],
                explications=[
                    {"expression": "Doch, ich komme.", "sens": "si, je viens",
                     "note": "réponse à une négation."},
                    {"expression": "Magst du keinen Kaffee?",
                     "sens": "tu n'aimes pas le café ?",
                     "note": "question négative."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "st", "explication": "« sht ».", "exemples": ["Stadt", "stehen", "ist"]},
        ],
        erreurs=[
            ["Ich lege das Buch auf dem Tisch.",
             "Ich lege das Buch auf den Tisch.", "direction : accusatif."],
            ["Kommst du nicht? — Ja.", "Kommst du nicht? — Doch.", "doch."],
        ],
        resume=(
            "Wechselpräpositionen : wo ? → datif, wohin ? → accusatif. Réponses : "
            "ja / nein / doch (doch après une question négative). Verbes de "
            "position : liegen, legen, stellen, stehen."
        ),
        essentiel=[
            "Wo ? datif ; wohin ? accusatif.",
            "ja / nein / doch.",
            "legen / liegen / stellen / stehen.",
            "Vocabulaire : Wochenende, Samstag, Ausflug, Konzert.",
        ],
        expressions=[
            "Das Buch liegt auf dem Tisch. — Le livre est sur la table.",
            "Ich lege das Buch auf den Tisch. — Je pose le livre sur la table.",
            "Kommst du nicht? — Doch. — Tu ne viens pas ? — Si.",
            "Am Wochenende habe ich Zeit. — Le week-end j'ai le temps.",
        ],
    ),
    lecon(
        cle="st1-l03", ordre=3, minutes=30,
        titre_de="Rückblick 3 — Schule, wenn und Modalverben",
        titre_fr="Révision 3 — L'école, wenn et les modaux",
        objectifs=[
            "Employer les subordonnées avec wenn.",
            "Réviser les modaux au Präteritum.",
            "Parler de l'école et des matières.",
        ],
        intro=(
            "L'unité 4 a introduit **wenn** (quand/si) et le Präteritum des "
            "modaux : **ich konnte**, **ich musste**, **ich wollte**. Ces formes "
            "reviennent dans toutes les conversations."
        ),
        grammaire=[
            grammaire(
                titre="1. Les subordonnées avec wenn",
                texte=(
                    "**wenn** introduit une condition ou une répétition : "
                    "**Wenn ich Zeit habe, lerne ich Deutsch.** (Quand j'ai le "
                    "temps, j'apprends l'allemand). Le verbe conjugué est **à la "
                    "fin**. **wenn** (quand/si) ≠ **als** (une fois, passé)."
                ),
                tableau={
                    "entetes": ["Conjonction", "Sens", "Exemple"],
                    "lignes": [
                        ["wenn", "quand / si", "Wenn ich Zeit habe, …"],
                        ["als", "une fois (passé)", "Als ich jung war, …"],
                        ["verbe", "à la fin", "…, wenn ich Deutsch lerne."],
                    ],
                },
                exemples=[
                    ["Wenn ich Zeit habe, lerne ich Deutsch.",
                     "Quand j'ai le temps, j'apprends l'allemand.", "wenn"],
                    ["Wenn es regnet, bleibe ich zu Hause.",
                     "S'il pleut, je reste à la maison.", "wenn + verbe à la fin"],
                    ["Als ich jung war, wohnte ich in Antananarivo.",
                     "Quand j'étais jeune, j'habitais à Antananarivo.", "als"],
                    ["Wenn du kommst, freue ich mich.",
                     "Si tu viens, je me réjouis.", "wenn"],
                    ["Wenn er krank ist, geht er nicht zur Schule.",
                     "S'il est malade, il ne va pas à l'école.", "wenn"],
                ],
                erreurs=[
                    ["Wenn ich Zeit habe, ich lerne Deutsch.",
                     "Wenn ich Zeit habe, lerne ich Deutsch.",
                     "verbe à la fin après wenn."],
                ],
                comparaison=(
                    "En français, « si » et « quand » gardent l'ordre normal. "
                    "L'allemand place le verbe en fin de subordonnée."
                ),
                conseil="wenn + verbe à la fin ; als = une fois dans le passé.",
            ),
            grammaire(
                titre="2. Les modaux au Präteritum",
                texte=(
                    "Préterrit des modaux : **können → konnte**, **müssen → "
                    "musste**, **wollen → wollte**, **dürfen → durfte**, "
                    "**sollen → sollte**, **mögen → mochte**. On l'utilise pour "
                    "le passé : **Ich konnte nicht kommen.**"
                ),
                tableau={
                    "entetes": ["Infinitif", "Präteritum", "Exemple"],
                    "lignes": [
                        ["können", "konnte", "Ich konnte kommen."],
                        ["müssen", "musste", "Ich musste lernen."],
                        ["wollen", "wollte", "Ich wollte schlafen."],
                        ["dürfen", "durfte", "Ich durfte bleiben."],
                        ["sollen", "sollte", "Ich sollte helfen."],
                    ],
                },
                exemples=[
                    ["Ich konnte gestern nicht kommen.",
                     "Je n'ai pas pu venir hier.", "konnte"],
                    ["Ich musste viel lernen.", "J'ai dû beaucoup apprendre.", "musste"],
                    ["Ich wollte dich besuchen.", "Je voulais te rendre visite.",
                     "wollte"],
                    ["Ich durfte bleiben.", "J'ai pu rester.", "durfte"],
                    ["Ich sollte dir helfen.", "Je devais t'aider.", "sollte"],
                ],
                erreurs=[
                    ["Ich kann nicht kommen.", "Ich konnte nicht kommen.",
                     "passé : konnte."],
                ],
                comparaison=(
                    "Le Präteritum des modaux est très fréquent à l'oral, même "
                    "si le Perfekt est plus courant pour les autres verbes."
                ),
                conseil="können→konnte, müssen→musste, wollen→wollte.",
            ),
        ],
        vocabulaire=[
            mot("die Schule (die Schulen)", "l'école", "Die Schule ist groß.",
                "L'école est grande."),
            mot("der Schüler (die Schüler)", "l'élève", "Der Schüler lernt.",
                "L'élève apprend."),
            mot("die Lehrerin (die Lehrerinnen)", "la professeure",
                "Die Lehrerin erklärt.", "La professeure explique."),
            mot("das Fach (die Fächer)", "la matière", "Mein Fach ist Deutsch.",
                "Ma matière est l'allemand."),
            mot("die Prüfung (die Prüfungen)", "l'examen", "Die Prüfung ist morgen.",
                "L'examen est demain."),
            mot("die Note (die Noten)", "la note", "Die Note ist gut.",
                "La note est bonne."),
            mot("das Zeugnis (die Zeugnisse)", "le bulletin", "Das Zeugnis ist gut.",
                "Le bulletin est bon."),
            mot("die Pause (die Pausen)", "la pause", "In der Pause trinke ich Kaffee.",
                "À la pause je bois un café."),
            mot("die Hausaufgabe (die Hausaufgaben)", "les devoirs",
                "Ich mache die Hausaufgaben.", "Je fais les devoirs."),
            mot("die Stunde (die Stunden)", "l'heure de cours",
                "Die Stunde ist um acht.", "Le cours est à huit heures."),
            mot("lernen", "apprendre", "Ich lerne Deutsch.", "J'apprends l'allemand."),
            mot("erklären", "expliquer", "Die Lehrerin erklärt.", "La professeure explique."),
            mot("prüfen", "contrôler, examiner", "Die Lehrerin prüft.",
                "La professeure contrôle."),
            mot("bestehen", "réussir (un examen)", "Ich bestehe die Prüfung.",
                "Je réussis l'examen."),
            mot("wiederholen", "répéter", "Ich wiederhole.", "Je répète."),
        ],
        dialogues=[
            dialogue(
                titre="In der Schule",
                presentation="Amina et Jonas parlent de l'école.",
                situation="À la pause.",
                lignes=[
                    ("Jonas", "Hast du morgen eine Prüfung?",
                     "As-tu un examen demain ?"),
                    ("Amina", "Ja, in Deutsch.", "Oui, en allemand."),
                    ("Jonas", "Wenn du Zeit hast, können wir zusammen lernen.",
                     "Si tu as le temps, nous pouvons apprendre ensemble."),
                    ("Amina", "Gute Idee. Ich konnte gestern nicht lernen.",
                     "Bonne idée. Je n'ai pas pu apprendre hier."),
                    ("Jonas", "Warum nicht?", "Pourquoi pas ?"),
                    ("Amina", "Weil ich krank war.", "Parce que j'étais malade."),
                ],
                explications=[
                    {"expression": "Wenn du Zeit hast, …",
                     "sens": "si tu as le temps…",
                     "note": "wenn + verbe à la fin."},
                    {"expression": "konnte … nicht lernen",
                     "sens": "n'ai pas pu apprendre",
                     "note": "Präteritum du modal."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
                ],
            ),
            dialogue(
                titre="Als ich jung war",
                presentation="Deux amis comparent leurs souvenirs d'école.",
                situation="Dans un café.",
                lignes=[
                    ("Leila", "Als ich jung war, musste ich viel lernen.",
                     "Quand j'étais jeune, je devais beaucoup apprendre."),
                    ("Amina", "Ich wollte Lehrerin werden.", "Je voulais devenir professeure."),
                    ("Leila", "Ich konnte nicht gut Deutsch.", "Je ne savais pas bien l'allemand."),
                    ("Amina", "Ich durfte oft zur Bibliothek.",
                     "J'avais souvent le droit d'aller à la bibliothèque."),
                    ("Leila", "Und ich sollte immer pünktlich sein.",
                     "Et moi je devais toujours être ponctuelle."),
                    ("Amina", "Gute Erinnerungen!", "Bons souvenirs !"),
                ],
                explications=[
                    {"expression": "Als ich jung war",
                     "sens": "quand j'étais jeune",
                     "note": "als = une fois."},
                    {"expression": "Ich wollte … werden",
                     "sens": "je voulais devenir",
                     "note": "wollen au Präteritum."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "eu", "explication": "« eul ».", "exemples": ["heute", "neu", "Deutschland"]},
        ],
        erreurs=[
            ["Wenn ich Zeit habe, ich lerne Deutsch.",
             "Wenn ich Zeit habe, lerne ich Deutsch.", "verbe à la fin."],
            ["Ich kann nicht kommen.", "Ich konnte nicht kommen.", "Präteritum."],
        ],
        resume=(
            "wenn (quand/si) + verbe à la fin ; als = une fois. Modaux au "
            "Präteritum : konnte, musste, wollte, durfte, sollte."
        ),
        essentiel=[
            "wenn + verbe à la fin.",
            "konnte / musste / wollte / durfte / sollte.",
            "Vocabulaire : Schule, Prüfung, Note, Zeugnis, Hausaufgabe.",
            "bestehen = réussir un examen.",
        ],
        expressions=[
            "Wenn ich Zeit habe, … — Quand j'ai le temps,…",
            "Ich konnte nicht kommen. — Je n'ai pas pu venir.",
            "Ich musste lernen. — J'ai dû apprendre.",
            "Ich wollte Lehrerin werden. — Je voulais devenir professeure.",
        ],
    ),
]

ST1_EXERCICES = [
    exercice("st1-l01-ex01", "st1", "st1-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Erfahrung", "l'expérience"], ["die Geschichte", "l'histoire"],
                 ["das Erlebnis", "l'événement vécu"], ["der Film", "le film"],
                 ["die Sendung", "l'émission"], ["die Zeitung", "le journal"],
                 ["das Handy", "le téléphone"], ["das Internet", "internet"],
                 ["die App", "l'application"], ["die Nachricht", "le message"],
             ], "Vérifiez l'article.")]),
    exercice("st1-l01-ex02", "st1", "st1-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["raconter", "erzählen"], ["se passer", "passieren"],
                 ["comprendre", "verstehen"], ["utiliser", "nutzen"],
                 ["apprendre", "lernen"], ["le week-end", "das Wochenende"],
                 ["samedi", "der Samstag"], ["dimanche", "der Sonntag"],
                 ["la sortie", "der Ausflug"], ["le concert", "das Konzert"],
             ], "Pensez à l'article.")]),
    exercice("st1-l01-ex03", "st1", "st1-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist lang. (Geschichte)",
                  ["Geschichte", "Geschichten", "Geschichtes"], 0, "singulier."),
              qcm("Das ___ ist schön. (Erlebnis)",
                  ["Erlebnis", "Erlebnisse", "Erlebnises"], 0, "singulier."),
              qcm("Der ___ ist gut. (Film)",
                  ["Film", "Filme", "Films"], 0, "singulier."),
              qcm("Die ___ ist neu. (Sendung)",
                  ["Sendung", "Sendungen", "Sendungs"], 0, "singulier."),
              qcm("Das ___ klingelt. (Handy)",
                  ["Handy", "Handys", "Handyes"], 0, "singulier.")]),
    exercice("st1-l01-ex04", "st1", "st1-l01", "conjugaison",
             "Conjuguez au Perfekt.",
             [completion("Ich ___ nach Berlin ___ . (gehen)",
                         ["bin", "gegangen"], "mouvement : sein."),
              completion("Ich ___ einen Film ___ . (sehen)",
                         ["habe", "gesehen"], "haben."),
              completion("Wir ___ viel ___ . (lernen)",
                         ["haben", "gelernt"], "haben."),
              completion("Sie ___ geblieben. (sein)",
                         ["ist"], "rester : sein.")]),
    exercice("st1-l02-ex01", "st1", "st1-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich lerne Deutsch, ___ ich eine Arbeit finde. (weil)",
                  ["weil", "dass", "wenn"], 0, "cause : weil."),
              qcm("Ich weiß, ___ du lernst. (dass)",
                  ["dass", "weil", "wenn"], 0, "complétive : dass."),
              qcm("___ ich Zeit habe, lerne ich. (wenn)",
                  ["Wenn", "Weil", "Dass"], 0, "condition : wenn."),
              qcm("Das Buch liegt ___ dem Tisch. (auf)",
                  ["auf", "über", "unter"], 0, "position : auf."),
              qcm("Ich lege das Buch ___ den Tisch. (auf)",
                  ["auf", "über", "unter"], 0, "direction : auf + acc.")]),
    exercice("st1-l02-ex02", "st1", "st1-l02", "completion",
             "Complétez avec la forme correcte.",
             [completion("Ich ___ nach Hamburg ___ . (gehen)",
                         ["bin", "gegangen"], "Perfekt."),
              completion("Ich ___ einen Film ___ . (sehen)",
                         ["habe", "gesehen"], "Perfekt."),
              completion("Ich lerne Deutsch, ___ ich arbeiten will. (weil)",
                         ["weil"], "cause."),
              completion("___ ich Zeit habe, ruhe ich mich aus. (wenn)",
                         ["Wenn"], "condition.")]),
    exercice("st1-l02-ex03", "st1", "st1-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / bin / nach / Berlin / gegangen",
                    ["Ich bin nach Berlin gegangen."], "Perfekt."),
              ordre("ich / habe / einen / Film / gesehen",
                    ["Ich habe einen Film gesehen."], "Perfekt."),
              ordre("ich / lerne / Deutsch / weil / ich / arbeiten / will",
                    ["Ich lerne Deutsch, weil ich arbeiten will."], "weil."),
              ordre("wenn / ich / Zeit / habe / lerne / ich",
                    ["Wenn ich Zeit habe, lerne ich."], "wenn.")]),
    exercice("st1-l02-ex04", "st1", "st1-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich bin letzte Woche nach Hamburg gegangen.",
                         ["Je suis allé à Hambourg la semaine dernière."], "Perfekt."),
              traduction("Ich lerne Deutsch, weil ich arbeiten will.",
                         ["J'apprends l'allemand parce que je veux travailler."], "weil."),
              traduction("Ich weiß, dass du lernst.",
                         ["Je sais que tu apprends."], "dass.")]),
    exercice("st1-l02-ex05", "st1", "st1-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je suis allé à Berlin.",
                         ["Ich bin nach Berlin gegangen.", "Ich bin nach Berlin gegangen"],
                         "Perfekt."),
              traduction("J'ai vu un film.",
                         ["Ich habe einen Film gesehen.",
                          "Ich habe einen Film gesehen"], "Perfekt."),
              traduction("Quand j'ai le temps, j'apprends.",
                         ["Wenn ich Zeit habe, lerne ich.",
                          "Wenn ich Zeit habe, lerne ich"], "wenn.")]),
    exercice("st1-l02-ex06", "st1", "st1-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich bin letzte Woche nach Hamburg gegangen, weil ich eine Freundin besucht habe. » — Pourquoi est-il allé à Hambourg ?",
                  ["Pour voir une amie", "Pour le travail", "Pour l'école"], 0,
                  "Freundin besucht."),
              qcm("Quand ?", ["La semaine dernière", "Demain", "Hier"], 0,
                  "letzte Woche."),
              qcm("« weil » exprime :",
                  ["la cause", "le but", "la condition"], 0, "cause.")]),
    exercice("st1-l02-ex07", "st1", "st1-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich bin nach Berlin gegangen. »",
                     ["Ich bin nach Berlin gegangen.", "Ich bin nach Berlin gegangen"],
                     "Perfekt."),
              dictee("Écoute : « Ich habe einen Film gesehen. »",
                     ["Ich habe einen Film gesehen.",
                      "Ich habe einen Film gesehen"], "Perfekt."),
              dictee("Écoute : « Wenn ich Zeit habe, lerne ich. »",
                     ["Wenn ich Zeit habe, lerne ich.",
                      "Wenn ich Zeit habe, lerne ich"], "wenn.")]),
    exercice("st1-l03-ex01", "st1", "st1-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Was hast du ___ Wochenende ___ ? (machen)",
                         ["am", "Wochenende", "gemacht"], "question."),
              completion("Ich ___ nach Hamburg ___ . (gehen)",
                         ["bin", "gegangen"], "Perfekt."),
              completion("Weil ich eine Freundin ___ . (besuchen)",
                         ["besucht", "habe"], "raison."),
              completion("___ du Zeit hast, können wir lernen. (wenn)",
                         ["Wenn"], "condition.")]),
    exercice("st1-l03-ex02", "st1", "st1-l03", "expression-ecrite",
             "Racontez une expérience au Perfekt.",
             [production("Racontez votre dernière sortie : où, pourquoi, avec qui.",
                         "Ich bin nach … gegangen, weil … . Ich habe … gesehen.",
                         ["ich bin nach", "gegangen", "weil"],
                         "Utilisez le Perfekt et weil.",
                         "Relisez.")]),
    exercice("st1-l03-ex03", "st1", "st1-l03", "expression-orale",
             "Préparez une présentation orale sur une expérience.",
             [production("Racontez une expérience : où, quand, avec qui.",
                         "Ich bin … gegangen. Ich habe … gesehen. Es war … .",
                         ["ich bin", "gegangen", "ich habe"],
                         "Utilisez le Perfekt.",
                         "Parlez lentement.")]),
    exercice("st1-l03-ex04", "st1", "st1-l03", "mise-en-situation",
             "Mise en situation : racontez votre week-end à un ami.",
             [production("Racontez votre week-end : samedi, dimanche, activités.",
                         "Am Samstag bin ich … . Am Sonntag habe ich … .",
                         ["am samstag", "am sonntag"],
                         "Utilisez le Perfekt.",
                         "Jouez la scène.")]),
    exercice("st1-l03-ex05", "st1", "st1-l03", "mini-evaluation",
             "Mini-évaluation de la station 1.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich bin nach Berlin gegangen.", "Ich habe nach Berlin gegangen.",
                   "Ich bin nach Berlin gehen."], 0, "mouvement : sein."),
              qcm("« Ich lerne Deutsch, ___ ich arbeiten will. »",
                  ["weil", "dass", "wenn"], 0, "cause."),
              completion("___ ich Zeit habe, lerne ich. (wenn)",
                         ["Wenn"], "condition."),
              traduction("Je sais que tu apprends.",
                         ["Ich weiß, dass du lernst.", "Ich weiß, dass du lernst"],
                         "dass."),
              qcm("« Das Buch liegt ___ dem Tisch. »",
                  ["auf", "über", "unter"], 0, "position.")]),
]

ST2_LEÇONS = [
    lecon(
        cle="st2-l01", ordre=1, minutes=30,
        titre_de="Rückblick 1 — Arbeitsplatz und indirekte Fragen",
        titre_fr="Révision 1 — Le travail et les questions indirectes",
        objectifs=[
            "Réviser les questions indirectes.",
            "Employer wissen et dies-.",
            "Parler du monde du travail.",
        ],
        intro=(
            "L'unité 5 a introduit les **indirekte Fragen** (questions "
            "indirectes) : **Können Sie mir sagen, wo der Chef ist ?** Le verbe "
            "est à la fin. **wissen** (savoir) et **dies-** (ce…-ci) complètent "
            "la leçon."
        ),
        grammaire=[
            grammaire(
                titre="1. Les questions indirectes — bilan",
                texte=(
                    "Question directe : **Wo ist der Chef ?** Question indirecte "
                    ": **…, wo der Chef ist.** Le verbe conjugué passe à la "
                    "fin. Avec un modal : **…, ob er kommen kann.**"
                ),
                tableau={
                    "entetes": ["Type", "Exemple"],
                    "lignes": [
                        ["directe", "Wo ist der Chef?"],
                        ["indirecte", "…, wo der Chef ist."],
                        ["avec ob", "…, ob er kommen kann."],
                        ["verbe", "à la fin"],
                    ],
                },
                exemples=[
                    ["Können Sie mir sagen, wo der Chef ist?",
                     "Pouvez-vous me dire où est le chef ?", "indirecte"],
                    ["Ich weiß nicht, ob er kommt.", "Je ne sais pas s'il vient.",
                     "ob + verbe à la fin"],
                    ["Ich frage mich, was er sagt.",
                     "Je me demande ce qu'il dit.", "indirecte"],
                    ["Er möchte wissen, wann die Sitzung beginnt.",
                     "Il veut savoir quand la réunion commence.", "indirecte"],
                    ["Sagen Sie mir, wie spät es ist.",
                     "Dites-moi quelle heure il est.", "indirecte"],
                ],
                erreurs=[
                    ["Können Sie mir sagen, wo ist der Chef?",
                     "Können Sie mir sagen, wo der Chef ist?",
                     "verbe à la fin dans l'indirecte."],
                ],
                comparaison=(
                    "En français, « où est le chef ? » garde l'ordre dans la "
                    "subordonnée. L'allemand place le verbe à la fin."
                ),
                conseil="Indirecte : mot interrogatif + sujet + … + verbe à la fin.",
            ),
            grammaire(
                titre="2. wissen et dies-",
                texte=(
                    "**wissen** (savoir) : **Ich weiß es nicht.** **kennen** "
                    "(connaître) : **Ich kenne ihn.** **dies-** (ce…-ci) "
                    "s'accorde : **dieser Mann** (masc.), **diese Frau** "
                    "(fém.), **dieses Kind** (neutre), **diese Leute** (pluriel)."
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["wissen", "Ich weiß es."],
                        ["kennen", "Ich kenne ihn."],
                        ["dieser (m.)", "dieser Mann"],
                        ["diese (f.)", "diese Frau"],
                        ["dieses (n.)", "dieses Kind"],
                    ],
                },
                exemples=[
                    ["Ich weiß es nicht.", "Je ne sais pas.", "wissen"],
                    ["Ich kenne diesen Mann.", "Je connais cet homme.", "kennen + dies-"],
                    ["Diese Frau arbeitet hier.", "Cette femme travaille ici.", "diese"],
                    ["Dieses Kind lernt Deutsch.", "Cet enfant apprend l'allemand.",
                     "dieses"],
                    ["Diese Leute sind nett.", "Ces gens sont gentils.", "diese (pluriel)"],
                ],
                erreurs=[
                    ["Ich weiß ihn.", "Ich kenne ihn.", "connaître : kennen."],
                    ["diese Mann", "dieser Mann", "masculin : dieser."],
                ],
                comparaison=(
                    "En français, « savoir » et « connaître » sont deux verbes. "
                    "L'allemand les distingue aussi : wissen / kennen."
                ),
                conseil="wissen = savoir ; kennen = connaître ; dies- s'accorde.",
            ),
        ],
        vocabulaire=[
            mot("der Arbeitsplatz (die Arbeitsplätze)", "le poste de travail",
                "Der Arbeitsplatz ist hier.", "Le poste est ici."),
            mot("der Chef (die Chefs)", "le chef", "Der Chef ist da.",
                "Le chef est là."),
            mot("die Kollegin (die Kolleginnen)", "la collègue",
                "Meine Kollegin hilft.", "Ma collègue aide."),
            mot("die Sitzung (die Sitzungen)", "la réunion", "Die Sitzung ist um zehn.",
                "La réunion est à dix heures."),
            mot("die Aufgabe (die Aufgaben)", "la tâche", "Die Aufgabe ist klar.",
                "La tâche est claire."),
            mot("das Büro (die Büros)", "le bureau", "Das Büro ist groß.",
                "Le bureau est grand."),
            mot("die Pause (die Pausen)", "la pause", "In der Pause trinke ich Kaffee.",
                "À la pause je bois un café."),
            mot("der Termin (die Termine)", "le rendez-vous", "Der Termin ist um elf.",
                "Le rendez-vous est à onze heures."),
            mot("die E-Mail (die E-Mails)", "le courriel", "Die E-Mail ist da.",
                "Le courriel est là."),
            mot("das Telefon (die Telefone)", "le téléphone", "Das Telefon klingelt.",
                "Le téléphone sonne."),
            mot("fragen", "demander", "Ich frage den Chef.", "Je demande au chef."),
            mot("wissen", "savoir", "Ich weiß es.", "Je sais."),
            mot("kennen", "connaître", "Ich kenne ihn.", "Je le connais."),
            mot("erklären", "expliquer", "Die Kollegin erklärt.", "La collègue explique."),
            mot("besprechen", "discuter", "Wir besprechen den Plan.",
                "Nous discutons du plan."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Frage stellen",
                presentation="Une nouvelle employée demande des informations.",
                situation="Au bureau, un lundi matin.",
                lignes=[
                    ("Neue Kollegin", "Entschuldigung, können Sie mir sagen, wo der Chef ist?",
                     "Excusez-moi, pouvez-vous me dire où est le chef ?"),
                    ("Amina", "Ja, er ist im Büro.", "Oui, il est au bureau."),
                    ("Neue Kollegin", "Und weißt du, wann die Sitzung beginnt?",
                     "Et sais-tu quand la réunion commence ?"),
                    ("Amina", "Ich weiß es nicht.", "Je ne sais pas."),
                    ("Neue Kollegin", "Ich frage mich, ob er heute kommt.",
                     "Je me demande s'il vient aujourd'hui."),
                    ("Amina", "Ja, er kommt.", "Oui, il vient."),
                ],
                explications=[
                    {"expression": "Können Sie mir sagen, wo … ?",
                     "sens": "pouvez-vous me dire où… ?",
                     "note": "indirekte Frage."},
                    {"expression": "Ich weiß es nicht.", "sens": "je ne sais pas",
                     "note": "wissen."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Diese Kollegin",
                presentation="Jonas parle d'une nouvelle collègue.",
                situation="Pendant la pause.",
                lignes=[
                    ("Amina", "Wer ist diese Frau?", "Qui est cette femme ?"),
                    ("Jonas", "Das ist meine neue Kollegin.", "C'est ma nouvelle collègue."),
                    ("Amina", "Kennst du sie?", "La connais-tu ?"),
                    ("Jonas", "Ja, ich kenne sie gut.", "Oui, je la connais bien."),
                    ("Amina", "Und was macht sie?",
                     "Et que fait-elle ?"),
                    ("Jonas", "Sie erklärt den Plan.", "Elle explique le plan."),
                ],
                explications=[
                    {"expression": "diese Frau", "sens": "cette femme",
                     "note": "dies- + fém."},
                    {"expression": "Kennst du sie?", "sens": "la connais-tu ?",
                     "note": "kennen."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "pf", "explication": "« pf ».", "exemples": ["Pfeffer", "Apfel", "Kopf"]},
        ],
        erreurs=[
            ["Können Sie mir sagen, wo ist der Chef?",
             "Können Sie mir sagen, wo der Chef ist?", "verbe à la fin."],
            ["Ich weiß ihn.", "Ich kenne ihn.", "kennen."],
        ],
        resume=(
            "Questions indirectes : verbe à la fin. wissen = savoir, kennen = "
            "connaître. dies- s'accorde (dieser/diese/dieses/diese)."
        ),
        essentiel=[
            "Indirekte Fragen + verbe à la fin.",
            "wissen / kennen.",
            "dieser, diese, dieses, diese.",
            "Vocabulaire : Arbeitsplatz, Chef, Kollegin, Sitzung, Aufgabe.",
        ],
        expressions=[
            "Können Sie mir sagen, wo … ? — Pouvez-vous me dire où… ?",
            "Ich weiß es nicht. — Je ne sais pas.",
            "Kennst du sie ? — La connais-tu ?",
            "Wer ist diese Frau ? — Qui est cette femme ?",
        ],
    ),
    lecon(
        cle="st2-l02", ordre=2, minutes=30,
        titre_de="Rückblick 2 — Wohnen, lassen und Reflexivverben",
        titre_fr="Révision 2 — Le logement, lassen et les verbes réflexifs",
        objectifs=[
            "Réviser le verbe lassen.",
            "Réviser les verbes réflexifs.",
            "Réviser legen/liegen/stellen/stehen.",
        ],
        intro=(
            "L'unité 6 a introduit **lassen** (laisser, faire faire) et les "
            "**Reflexivverben** (verbes pronominaux) : **Ich freue mich**, "
            "**Ich bemühe mich**, **Wir treffen uns**. Avec **legen/liegen/"
            "stellen/stehen**, la position est précise."
        ),
        grammaire=[
            grammaire(
                titre="1. lassen — laisser, faire faire",
                texte=(
                    "**lassen** + infinitif à la fin : **Ich lasse mein Auto "
                    "reparieren.** (Je fais réparer ma voiture). Sujet + lassen + "
                    "COD + infinitif. Avec un infinitif sans « zu »."
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["sujet", "Ich"],
                        ["lassen", "lasse"],
                        ["COD", "mein Auto"],
                        ["infinitif", "reparieren"],
                    ],
                },
                exemples=[
                    ["Ich lasse mein Auto reparieren.", "Je fais réparer ma voiture.",
                     "lassen + infinitif"],
                    ["Wir lassen die Wohnung streichen.",
                     "Nous faisons peindre l'appartement.", "lassen"],
                    ["Er lässt sich die Haare schneiden.",
                     "Il se fait couper les cheveux.", "sich lassen"],
                    ["Ich lasse das Fenster reparieren.",
                     "Je fais réparer la fenêtre.", "lassen"],
                    ["Sie lässt den Vertrag prüfen.", "Elle fait vérifier le contrat.",
                     "lassen"],
                ],
                erreurs=[
                    ["Ich lasse reparieren mein Auto.",
                     "Ich lasse mein Auto reparieren.", "ordre : COD avant infinitif."],
                ],
                comparaison=(
                    "En français, « faire réparer » est une construction "
                    "causative. L'allemand emploie lassen + infinitif."
                ),
                conseil="sujet + lassen + COD + infinitif (sans zu).",
            ),
            grammaire(
                titre="2. Les verbes réflexifs et les verbes de position",
                texte=(
                    "Verbes réflexifs : **sich freuen auf/über**, **sich "
                    "bemühen um**, **sich beeilen**, **sich anstrengen**, **sich "
                    "ausruhen**, **sich treffen**, **sich kümmern um**. Verbes de "
                    "position : **legen** (poser), **liegen** (être posé), "
                    "**stellen** (poser debout), **stehen** (être debout)."
                ),
                tableau={
                    "entetes": ["Verbe", "Exemple"],
                    "lignes": [
                        ["sich freuen auf", "Ich freue mich auf das Fest."],
                        ["sich bemühen um", "Ich bemühe mich um die Stelle."],
                        ["sich beeilen", "Ich beeile mich."],
                        ["legen", "Ich lege das Buch auf den Tisch."],
                        ["liegen", "Das Buch liegt auf dem Tisch."],
                        ["stellen", "Ich stelle die Flasche auf den Tisch."],
                    ],
                },
                exemples=[
                    ["Ich freue mich auf das Wochenende.",
                     "Je me réjouis du week-end.", "sich freuen auf"],
                    ["Ich bemühe mich um die Stelle.",
                     "Je me bats pour le poste.", "sich bemühen um"],
                    ["Ich beeile mich.", "Je me dépêche.", "sich beeilen"],
                    ["Ich lege das Buch auf den Tisch.",
                     "Je pose le livre sur la table.", "legen + acc."],
                    ["Das Buch liegt auf dem Tisch.", "Le livre est sur la table.",
                     "liegen + datif"],
                ],
                erreurs=[
                    ["Ich freue mich.", "Ich freue mich.", "correct."],
                    ["Ich lege das Buch auf dem Tisch.",
                     "Ich lege das Buch auf den Tisch.", "legen + accusatif."],
                ],
                comparaison=(
                    "En français, « se réjouir » est pronominal. L'allemand "
                    "emploie sich + verbe, souvent avec une préposition."
                ),
                conseil="Réflexif : sich + verbe. Position : legen/liegen, stellen/stehen.",
            ),
        ],
        vocabulaire=[
            mot("die Wohnung (die Wohnungen)", "l'appartement",
                "Die Wohnung ist groß.", "L'appartement est grand."),
            mot("der Umzug (die Umzüge)", "le déménagement", "Der Umzug ist anstrengend.",
                "Le déménagement est fatigant."),
            mot("der Nachbar (die Nachbarn)", "le voisin", "Mein Nachbar hilft.",
                "Mon voisin aide."),
            mot("das Möbel (die Möbel)", "le meuble", "Das Möbel ist neu.",
                "Le meuble est nouveau."),
            mot("der Tisch (die Tische)", "la table", "Der Tisch ist groß.",
                "La table est grande."),
            mot("die Lampe (die Lampen)", "la lampe", "Die Lampe ist an.",
                "La lampe est allumée."),
            mot("die Wand (die Wände)", "le mur", "Das Bild hängt an der Wand.",
                "Le tableau est au mur."),
            mot("der Boden (die Böden)", "le sol", "Der Teppich liegt auf dem Boden.",
                "Le tapis est sur le sol."),
            mot("die Miete (die Mieten)", "le loyer", "Die Miete ist hoch.",
                "Le loyer est élevé."),
            mot("die Kaution (die Kautionen)", "la caution", "Die Kaution ist da.",
                "La caution est là."),
            mot("umziehen", "déménager", "Ich ziehe um.", "Je déménage."),
            mot("reparieren", "réparer", "Ich repariere das Fenster.",
                "Je répare la fenêtre."),
            mot("streichen", "peindre", "Ich streiche die Wand.",
                "Je peins le mur."),
            mot("aufräumen", "ranger", "Ich räume auf.", "Je range."),
            mot("anstrengend", "fatigant", "Der Umzug ist anstrengend.",
                "Le déménagement est fatigant."),
        ],
        dialogues=[
            dialogue(
                titre="Einen Umzug planen",
                presentation="Amina parle de son déménagement à Jonas.",
                situation="Au téléphone, un soir.",
                lignes=[
                    ("Jonas", "Wann ziehst du um?", "Quand déménages-tu ?"),
                    ("Amina", "Nächste Woche.", "La semaine prochaine."),
                    ("Jonas", "Lässt du die Wohnung streichen?",
                     "Fais-tu peindre l'appartement ?"),
                    ("Amina", "Ja, ich lasse die Wände streichen.",
                     "Oui, je fais peindre les murs."),
                    ("Jonas", "Und die Möbel?", "Et les meubles ?"),
                    ("Amina", "Ich räume auf und ich stelle alles ordentlich.",
                     "Je range et je pose tout en ordre."),
                ],
                explications=[
                    {"expression": "Lässt du … streichen?",
                     "sens": "fais-tu peindre ?",
                     "note": "lassen + infinitif."},
                    {"expression": "Ich stelle alles ordentlich",
                     "sens": "je pose tout en ordre",
                     "note": "stellen + accusatif."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
                ],
            ),
            dialogue(
                titre="Sich bemühen",
                presentation="Deux amis parlent de leurs efforts.",
                situation="Dans un café.",
                lignes=[
                    ("Leila", "Ich bemühe mich um eine bessere Stelle.",
                     "Je me bats pour un meilleur poste."),
                    ("Amina", "Das ist gut. Ich anstreng mich auch.",
                     "C'est bien. Je me fatigue aussi."),
                    ("Leila", "Ich freue mich auf das Gespräch.",
                     "Je me réjouis de l'entretien."),
                    ("Amina", "Ich beeile mich jeden Morgen.",
                     "Je me dépêche chaque matin."),
                    ("Leila", "Und am Abend ruhe ich mich aus.",
                     "Et le soir je me repose."),
                    ("Amina", "Das ist wichtig.", "C'est important."),
                ],
                explications=[
                    {"expression": "Ich bemühe mich um …",
                     "sens": "je me bats pour…",
                     "note": "sich bemühen um + acc."},
                    {"expression": "Ich ruhe mich aus.",
                     "sens": "je me repose",
                     "note": "sich ausruhen, séparable."},
                ],
                prononciation=[
                    {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
        ],
        erreurs=[
            ["Ich lasse reparieren mein Auto.",
             "Ich lasse mein Auto reparieren.", "ordre."],
            ["Ich lege das Buch auf dem Tisch.",
             "Ich lege das Buch auf den Tisch.", "legen + acc."],
        ],
        resume=(
            "lassen + COD + infinitif. Verbes réflexifs : sich freuen, sich "
            "bemühen um, sich beeilen, sich ausruhen. Position : legen/liegen, "
            "stellen/stehen."
        ),
        essentiel=[
            "lassen + infinitif à la fin.",
            "sich freuen auf / über.",
            "sich bemühen um + acc.",
            "legen (acc.) / liegen (datif) ; stellen (acc.) / stehen (datif).",
        ],
        expressions=[
            "Ich lasse mein Auto reparieren. — Je fais réparer ma voiture.",
            "Ich freue mich auf das Fest. — Je me réjouis de la fête.",
            "Ich bemühe mich um die Stelle. — Je me bats pour le poste.",
            "Das Buch liegt auf dem Tisch. — Le livre est sur la table.",
        ],
    ),
    lecon(
        cle="st2-l03", ordre=3, minutes=30,
        titre_de="Rückblick 3 — Feste, Datum und Adjektive",
        titre_fr="Révision 3 — Fêtes, dates et adjectifs",
        objectifs=[
            "Réviser la date et les fêtes.",
            "Réviser l'adjectif après un article indéfini.",
            "Réviser les verbes à datif et accusatif.",
        ],
        intro=(
            "L'unité 7 a introduit la date (**am 12. Mai**), l'adjectif après "
            "**ein** (**ein schönes Kleid**) et les verbes à double complément "
            "(**ich gebe dir das Buch**)."
        ),
        grammaire=[
            grammaire(
                titre="1. La date et l'adjectif après ein",
                texte=(
                    "Date : **am** (jour/date), **um** (heure), **im** (mois/"
                    "année). Adjectif après **ein** : **ein schönes Kleid** "
                    "(neutre), **eine schöne Bluse** (féminin), **einen neuen "
                    "Pullover** (masculin accusatif)."
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["date", "am 12. Mai"],
                        ["heure", "um 18 Uhr"],
                        ["mois", "im Mai"],
                        ["ein + neutre", "ein schönes Kleid"],
                        ["ein + fém.", "eine schöne Bluse"],
                        ["ein + masc. acc.", "einen neuen Pullover"],
                    ],
                },
                exemples=[
                    ["Das Fest ist am Samstag, dem 12. Mai.",
                     "La fête est samedi 12 mai.", "date"],
                    ["Wir feiern um 19 Uhr.", "Nous fêtons à 19 heures.", "heure"],
                    ["Das ist ein schönes Kleid.", "C'est une jolie robe.",
                     "neutre nominatif"],
                    ["Ich kaufe eine schöne Bluse.", "J'achète une jolie blouse.",
                     "féminin acc."],
                    ["Er trägt einen neuen Pullover.", "Il porte un nouveau pull.",
                     "masculin acc."],
                ],
                erreurs=[
                    ["Die Party ist in 12. Mai.", "Die Party ist am 12. Mai.",
                     "date : am."],
                    ["ein schöne Bluse", "eine schöne Bluse", "féminin : eine."],
                ],
                comparaison=(
                    "En français, l'adjectif ne change pas : « une jolie robe ». "
                    "L'allemand marque le cas sur l'adjectif."
                ),
                conseil="am / um / im pour les dates ; ein + adjectif fort.",
            ),
            grammaire(
                titre="2. Les verbes à datif et accusatif",
                texte=(
                    "Structure : sujet + verbe + **personne au datif** + **chose "
                    "à l'accusatif** : **Ich gebe dir das Buch.** Verbes "
                    "fréquents : geben, schenken, zeigen, bringen, erklären, "
                    "sagen, kaufen, schreiben."
                ),
                tableau={
                    "entetes": ["Verbe", "Datif", "Accusatif"],
                    "lignes": [
                        ["geben", "dir", "das Buch"],
                        ["schenken", "ihm", "einen Schal"],
                        ["zeigen", "mir", "den Weg"],
                        ["bringen", "ihr", "einen Kuchen"],
                        ["kaufen", "dir", "ein Kleid"],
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
                     "datif avant accusatif."],
                ],
                comparaison=(
                    "En français, « je donne le livre à toi ». L'allemand place "
                    "la personne (datif) avant la chose (accusatif)."
                ),
                conseil="Personne (datif) avant chose (accusatif).",
            ),
        ],
        vocabulaire=[
            mot("das Fest (die Feste)", "la fête", "Das Fest ist schön.",
                "La fête est belle."),
            mot("der Geburtstag (die Geburtstage)", "l'anniversaire",
                "Ich habe Geburtstag.", "C'est mon anniversaire."),
            mot("die Einladung (die Einladungen)", "l'invitation",
                "Die Einladung ist da.", "L'invitation est là."),
            mot("das Geschenk (die Geschenke)", "le cadeau", "Das Geschenk ist schön.",
                "Le cadeau est beau."),
            mot("die Kerze (die Kerzen)", "la bougie", "Die Kerzen brennen.",
                "Les bougies brûlent."),
            mot("der Kuchen (die Kuchen)", "le gâteau", "Der Kuchen ist süß.",
                "Le gâteau est sucré."),
            mot("das Kleid (die Kleider)", "la robe", "Das Kleid ist blau.",
                "La robe est bleue."),
            mot("der Pullover (die Pullover)", "le pull", "Der Pullover ist warm.",
                "Le pull est chaud."),
            mot("die Bluse (die Blusen)", "la blouse", "Die Bluse ist weiß.",
                "La blouse est blanche."),
            mot("die Hose (die Hosen)", "le pantalon", "Die Hose ist schwarz.",
                "Le pantalon est noir."),
            mot("feiern", "fêter", "Wir feiern morgen.", "Nous fêtons demain."),
            mot("gratulieren", "féliciter", "Ich gratuliere dir.", "Je te félicite."),
            mot("schenken", "offrir", "Ich schenke dir ein Buch.", "Je t'offre un livre."),
            mot("tragen", "porter", "Sie trägt ein Kleid.", "Elle porte une robe."),
            mot("einladen", "inviter", "Ich lade dich ein.", "Je t'invite."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Einladung",
                presentation="Amina invite sa voisine à sa fête.",
                situation="Dans l'escalier.",
                lignes=[
                    ("Amina", "Frau Schneider, ich lade Sie zu meinem Geburtstag ein.",
                     "Mme Schneider, je vous invite à mon anniversaire."),
                    ("Frau Schneider", "Wie nett! Wann ist das?",
                     "Comme c'est gentil ! Quand est-ce ?"),
                    ("Amina", "Am Samstag, dem 12. Mai, um 19 Uhr.",
                     "Samedi 12 mai à 19 heures."),
                    ("Frau Schneider", "Ja, gern!", "Oui, volontiers !"),
                    ("Amina", "Sie können ab 18 Uhr kommen.",
                     "Vous pouvez venir à partir de 18 heures."),
                    ("Frau Schneider", "Danke für die Einladung!", "Merci pour l'invitation !"),
                ],
                explications=[
                    {"expression": "Wie nett!", "sens": "comme c'est gentil !",
                     "note": "réponse à une invitation."},
                    {"expression": "ab 18 Uhr", "sens": "à partir de 18 h",
                     "note": "ab + heure."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts ».", "exemples": ["zu", "Zeit", "zwar"]},
                ],
            ),
            dialogue(
                titre="Ein Kompliment",
                presentation="Deux amies se complimentent.",
                situation="Chez Amina.",
                lignes=[
                    ("Leila", "Dein Kleid ist sehr schön!", "Ta robe est très belle !"),
                    ("Amina", "Danke! Ich habe es im Laden gekauft.",
                     "Merci ! Je l'ai achetée au magasin."),
                    ("Leila", "Es steht dir wirklich gut.", "Elle te va vraiment bien."),
                    ("Amina", "Das ist nett von dir. Deine Bluse ist auch toll.",
                     "C'est gentil de ta part. Ta blouse est super aussi."),
                    ("Leila", "Ach, nichts besonderes.", "Oh, rien de spécial."),
                    ("Amina", "Ich schenke dir etwas.", "Je t'offre quelque chose."),
                ],
                explications=[
                    {"expression": "Es steht dir gut.", "sens": "elle te va bien",
                     "note": "stehen + datif."},
                    {"expression": "Ich schenke dir etwas.",
                     "sens": "je t'offre quelque chose",
                     "note": "datif + accusatif."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["schön", "für", "über"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "sch", "explication": "« ch » doux.", "exemples": ["schön", "Schal", "schauen"]},
        ],
        erreurs=[
            ["Die Party ist in 12. Mai.", "Die Party ist am 12. Mai.", "am + date."],
            ["Ich gebe das Buch dir.", "Ich gebe dir das Buch.", "datif d'abord."],
        ],
        resume=(
            "Dates : am / um / im. Adjectif après ein : ein schönes / eine "
            "schöne / einen neuen. Verbes à datif + accusatif : ich gebe dir das."
        ),
        essentiel=[
            "am (date), um (heure), im (mois/année).",
            "ein schönes / eine schöne / einen neuen.",
            "Datif + accusatif : ich gebe dir das.",
            "Vocabulaire : Fest, Geburtstag, Geschenk, Kleid, Pullover.",
        ],
        expressions=[
            "Wann ist das ? — Quand est-ce ?",
            "Ja, gern! — Oui, volontiers !",
            "Dein Kleid ist schön. — Ta robe est belle.",
            "Ich schenke dir etwas. — Je t'offre quelque chose.",
        ],
    ),
]

ST2_EXERCICES = [
    exercice("st2-l01-ex05", "st2", "st2-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Arbeitsplatz", "le poste de travail"], ["der Chef", "le chef"],
                 ["die Kollegin", "la collègue"], ["die Sitzung", "la réunion"],
                 ["die Aufgabe", "la tâche"], ["das Büro", "le bureau"],
                 ["der Termin", "le rendez-vous"], ["die E-Mail", "le courriel"],
                 ["die Wohnung", "l'appartement"], ["der Umzug", "le déménagement"],
             ], "Vérifiez l'article.")]),
    exercice("st2-l01-ex06", "st2", "st2-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["demander", "fragen"], ["savoir", "wissen"],
                 ["connaître", "kennen"], ["expliquer", "erklären"],
                 ["discuter", "besprechen"], ["déménager", "umziehen"],
                 ["réparer", "reparieren"], ["peindre", "streichen"],
                 ["ranger", "aufräumen"], ["fatigant", "anstrengend"],
             ], "Pensez à l'article.")]),
    exercice("st2-l01-ex07", "st2", "st2-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist um zehn. (Sitzung)",
                  ["Sitzung", "Sitzungen", "Sitzungs"], 0, "singulier."),
              qcm("Der ___ ist hier. (Arbeitsplatz)",
                  ["Arbeitsplatz", "Arbeitsplätze", "Arbeitsplatzes"], 0, "singulier."),
              qcm("Die ___ ist klar. (Aufgabe)",
                  ["Aufgabe", "Aufgaben", "Aufgabens"], 0, "singulier."),
              qcm("Das ___ ist neu. (Büro)",
                  ["Büro", "Büros", "Büroes"], 0, "singulier."),
              qcm("Der ___ ist anstrengend. (Umzug)",
                  ["Umzug", "Umzüge", "Umzugs"], 0, "singulier.")]),
    exercice("st2-l01-ex08", "st2", "st2-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ den Chef. (fragen)",
                         ["frage"], "1re personne."),
              completion("Ich ___ es nicht. (wissen)",
                         ["weiß"], "wissen."),
              completion("Ich ___ ihn. (kennen)",
                         ["kenne"], "kennen."),
              completion("Ich ___ die Wand ___. (streichen)",
                         ["streiche"], "peindre.")]),
    exercice("st2-l02-ex08", "st2", "st2-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Können Sie mir sagen, wo der Chef ___ ? (sein)",
                  ["ist", "sei", "war"], 0, "indirecte : ist."),
              qcm("Ich weiß nicht, ___ er kommt. (ob)",
                  ["ob", "dass", "weil"], 0, "ob."),
              qcm("Ich lasse mein Auto ___ . (reparieren)",
                  ["reparieren", "zu reparieren", "repariere"], 0, "lassen + infinitif."),
              qcm("Ich freue mich ___ das Fest. (auf)",
                  ["auf", "über", "für"], 0, "futur : auf."),
              qcm("Ich bemühe mich ___ die Stelle. (um)",
                  ["um", "für", "über"], 0, "sich bemühen um.")]),
    exercice("st2-l02-ex09", "st2", "st2-l02", "completion",
             "Complétez avec la forme correcte.",
             [completion("Können Sie mir sagen, wo der Chef ___ ? (sein)",
                         ["ist"], "indirecte."),
              completion("Ich weiß nicht, ___ er kommt. (ob)",
                         ["ob"], "ob."),
              completion("Ich lasse mein Auto ___ . (reparieren)",
                         ["reparieren"], "lassen."),
              completion("Ich freue mich ___ das Fest. (auf)",
                         ["auf"], "futur.")]),
    exercice("st2-l02-ex10", "st2", "st2-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("können / sie / mir / sagen / wo / der / Chef / ist",
                    ["Können Sie mir sagen, wo der Chef ist?"], "indirecte."),
              ordre("ich / lasse / mein / Auto / reparieren",
                    ["Ich lasse mein Auto reparieren."], "lassen."),
              ordre("ich / freue / mich / auf / das / Fest",
                    ["Ich freue mich auf das Fest."], "réflexif."),
              ordre("ich / bemühe / mich / um / die / Stelle",
                    ["Ich bemühe mich um die Stelle."], "bemühen um.")]),
    exercice("st2-l02-ex11", "st2", "st2-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich lasse mein Auto reparieren.",
                         ["Je fais réparer ma voiture."], "lassen."),
              traduction("Ich freue mich auf das Fest.",
                         ["Je me réjouis de la fête."], "sich freuen auf."),
              traduction("Das Buch liegt auf dem Tisch.",
                         ["Le livre est sur la table."], "liegen.")]),
    exercice("st2-l02-ex12", "st2", "st2-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Pouvez-vous me dire où est le chef ?",
                         ["Können Sie mir sagen, wo der Chef ist?",
                          "Können Sie mir sagen, wo der Chef ist"], "indirecte."),
              traduction("Je fais réparer ma voiture.",
                         ["Ich lasse mein Auto reparieren.",
                          "Ich lasse mein Auto reparieren"], "lassen."),
              traduction("Je me réjouis de la fête.",
                         ["Ich freue mich auf das Fest.",
                          "Ich freue mich auf das Fest"], "auf.")]),
    exercice("st2-l02-ex13", "st2", "st2-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich lasse mein Auto reparieren. Ich freue mich auf das Wochenende. » — Que fait-il faire ?",
                  ["Réparer sa voiture", "Acheter une voiture", "Vendre sa voiture"], 0,
                  "reparieren lassen."),
              qcm("Quand se réjouit-il ?",
                  ["Du week-end", "Du lundi", "Du travail"], 0, "Wochenende."),
              qcm("« Ich freue mich auf » exprime :",
                  ["le futur", "le passé", "la condition"], 0, "futur.")]),
    exercice("st2-l02-ex14", "st2", "st2-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich lasse mein Auto reparieren. »",
                     ["Ich lasse mein Auto reparieren.",
                      "Ich lasse mein Auto reparieren"], "lassen."),
              dictee("Écoute : « Ich freue mich auf das Fest. »",
                     ["Ich freue mich auf das Fest.",
                      "Ich freue mich auf das Fest"], "auf."),
              dictee("Écoute : « Das Buch liegt auf dem Tisch. »",
                     ["Das Buch liegt auf dem Tisch.",
                      "Das Buch liegt auf dem Tisch"], "liegen.")]),
    exercice("st2-l03-ex06", "st2", "st2-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Können Sie mir sagen, wo der Chef ___ ? (sein)",
                         ["ist"], "indirecte."),
              completion("Ich weiß nicht, ___ er kommt. (ob)",
                         ["ob"], "ob."),
              completion("Ich lasse die Wand ___ . (streichen)",
                         ["streichen"], "lassen."),
              completion("Ich freue mich ___ das Fest. (auf)",
                         ["auf"], "futur.")]),
    exercice("st2-l03-ex07", "st2", "st2-l03", "expression-ecrite",
             "Écrivez un message pour demander des informations au travail.",
             [production("Écrivez un message : demander où est le chef, quand est la réunion.",
                         "Guten Tag, können Sie mir sagen, wo der Chef ist? Und wann beginnt die Sitzung?",
                         ["können sie mir sagen", "wann beginnt"],
                         "Utilisez les questions indirectes.",
                         "Relisez.")]),
    exercice("st2-l03-ex08", "st2", "st2-l03", "expression-orale",
             "Préparez une présentation orale sur votre logement.",
             [production("Décrivez votre appartement et votre quartier.",
                         "Ich wohne in einer Wohnung. Sie ist … . Mein Nachbar ist … .",
                         ["ich wohne in einer wohnung", "mein nachbar"],
                         "Utilisez legen/liegen/stehen/stellen.",
                         "Parlez lentement.")]),
    exercice("st2-l03-ex09", "st2", "st2-l03", "mise-en-situation",
             "Mise en situation : demandez des informations à un collègue.",
             [production("Demandez où est le chef et quand commence la réunion.",
                         "Entschuldigung, können Sie mir sagen, wo der Chef ist? Wann beginnt die Sitzung?",
                         ["können sie mir sagen", "wann beginnt"],
                         "Utilisez l'indirecte.",
                         "Jouez la scène.")]),
    exercice("st2-l03-ex10", "st2", "st2-l03", "mini-evaluation",
             "Mini-évaluation de la station 2.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich lasse mein Auto reparieren.", "Ich lasse reparieren mein Auto.",
                   "Ich lasse mein Auto zu reparieren."], 0, "lassen + infinitif."),
              qcm("« Ich freue mich ___ das Fest. »",
                  ["auf", "über", "für"], 0, "futur : auf."),
              completion("Können Sie mir sagen, wo der Chef ___ ? (sein)",
                         ["ist"], "indirecte."),
              traduction("Je fais peindre les murs.",
                         ["Ich lasse die Wände streichen.",
                          "Ich lasse die Wände streichen"], "lassen."),
              qcm("« Das Buch ___ auf dem Tisch. »",
                  ["liegt", "legt", "steht"], 0, "position : liegen.")]),
]

ST3_LEÇONS = [
    lecon(
        cle="st3-l01", ordre=1, minutes=30,
        titre_de="Rückblick 1 — Chancen und Gesundheit",
        titre_fr="Révision 1 — Opportunités et santé",
        objectifs=[
            "Réviser damit (but).",
            "Réviser sollte + infinitif.",
            "Parler de la formation et de la santé.",
        ],
        intro=(
            "Les unités 8 et 9 ont introduit **damit** (afin de, verbe à la "
            "fin) et **sollte** (conseil atténué). Les deux structures "
            "reviennent dans toutes les situations de la vie quotidienne."
        ),
        grammaire=[
            grammaire(
                titre="1. damit — le but, bilan",
                texte=(
                    "**damit** introduit une proposition de but, verbe à la fin : "
                    "**Ich mache einen Kurs, damit ich eine Arbeit finde.** "
                    "Comparer : **um … zu + infinitif** (pour) avec le même "
                    "sens quand le sujet est identique."
                ),
                tableau={
                    "entetes": ["Structure", "Exemple"],
                    "lignes": [
                        ["damit + sujet + verbe", "…, damit ich eine Arbeit finde."],
                        ["um … zu + infinitif", "…, um eine Arbeit zu finden."],
                        ["verbe", "à la fin (damit) / zu + infinitif (um)"],
                    ],
                },
                exemples=[
                    ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                     "J'apprends l'allemand afin de trouver un travail.", "damit"],
                    ["Ich mache einen Kurs, damit ich mich weiterbilde.",
                     "Je suis un cours afin de me former.", "damit"],
                    ["Wir üben, damit wir die Prüfung bestehen.",
                     "Nous nous entraînons afin de réussir l'examen.", "damit"],
                    ["Ich lerne, um zu verstehen.", "J'apprends pour comprendre.",
                     "um … zu"],
                    ["Sie schreibt die Nachricht, damit sie sich anmelden kann.",
                     "Elle écrit le message afin de pouvoir s'inscrire.", "damit"],
                ],
                erreurs=[
                    ["Ich lerne Deutsch, damit ich finde eine Arbeit.",
                     "Ich lerne Deutsch, damit ich eine Arbeit finde.",
                     "verbe à la fin après damit."],
                ],
                comparaison=(
                    "En français, « pour que » + subjonctif. L'allemand : damit + "
                    "indicatif, verbe à la fin."
                ),
                conseil="damit + sujet + … + verbe à la fin.",
            ),
            grammaire(
                titre="2. sollte + Infinitiv — le conseil, bilan",
                texte=(
                    "**sollte** (prétérit de sollen) donne un conseil atténué : "
                    "**Sie sollten mehr Wasser trinken.** Formes : ich sollte, "
                    "du solltest, er/sie/es sollte, wir sollten, ihr solltet, "
                    "sie/Sie sollten. L'infinitif est à la fin."
                ),
                tableau={
                    "entetes": ["Sujet", "Forme", "Exemple"],
                    "lignes": [
                        ["ich", "sollte", "Ich sollte mehr schlafen."],
                        ["du", "solltest", "Du solltest zum Arzt gehen."],
                        ["wir", "sollten", "Wir sollten Sport machen."],
                        ["Sie", "sollten", "Sie sollten viel trinken."],
                    ],
                },
                exemples=[
                    ["Sie sollten mehr Wasser trinken.", "Vous devriez boire plus d'eau.",
                     "conseil"],
                    ["Du solltest dich ausruhen.", "Tu devrais te reposer.", "conseil"],
                    ["Wir sollten öfter Sport machen.",
                     "Nous devrions faire du sport plus souvent.", "conseil"],
                    ["Er sollte nicht rauchen.", "Il ne devrait pas fumer.", "conseil"],
                    ["Ihr solltet vorsichtig sein.", "Vous devriez être prudents.",
                     "conseil"],
                ],
                erreurs=[
                    ["Du solltest du mehr schlafen.",
                     "Du solltest mehr schlafen.", "pas de répétition."],
                ],
                comparaison=(
                    "En français, « vous devriez » est le conditionnel de devoir. "
                    "L'allemand utilise sollte + infinitif."
                ),
                conseil="sollte + infinitif à la fin = conseil atténué.",
            ),
        ],
        vocabulaire=[
            mot("die Weiterbildung (die Weiterbildungen)", "la formation continue",
                "Die Weiterbildung ist wichtig.", "La formation continue est importante."),
            mot("der Kurs (die Kurse)", "le cours", "Der Kurs ist neu.",
                "Le cours est nouveau."),
            mot("die Chance (die Chancen)", "la chance", "Ich habe eine Chance.",
                "J'ai une chance."),
            mot("das Ziel (die Ziele)", "l'objectif", "Mein Ziel ist klar.",
                "Mon objectif est clair."),
            mot("der Arzt (die Ärzte)", "le médecin", "Der Arzt ist da.",
                "Le médecin est là."),
            mot("die Apotheke (die Apotheken)", "la pharmacie",
                "Die Apotheke ist offen.", "La pharmacie est ouverte."),
            mot("das Rezept (die Rezepte)", "l'ordonnance", "Das Rezept ist da.",
                "L'ordonnance est là."),
            mot("das Fieber (sans pluriel)", "la fièvre", "Ich habe Fieber.",
                "J'ai de la fièvre."),
            mot("die Halsschmerzen (pluriel)", "les maux de gorge",
                "Ich habe Halsschmerzen.", "J'ai mal à la gorge."),
            mot("die Tablette (die Tabletten)", "le comprimé",
                "Die Tablette ist klein.", "Le comprimé est petit."),
            mot("sich anmelden", "s'inscrire", "Ich melde mich an.", "Je m'inscris."),
            mot("teilnehmen an + Dativ", "participer à", "Ich nehme am Kurs teil.",
                "Je participe au cours."),
            mot("husten", "tousser", "Ich huste.", "Je tousse."),
            mot("sich ausruhen", "se reposer", "Ich ruhe mich aus.", "Je me repose."),
            mot("finanzieren", "financer", "Der Staat finanziert den Kurs.",
                "L'État finance le cours."),
        ],
        dialogues=[
            dialogue(
                titre="Über einen Kurs sprechen",
                presentation="Amina parle de son cours à Leila.",
                situation="Au téléphone, un soir.",
                lignes=[
                    ("Leila", "Was machst du?", "Que fais-tu ?"),
                    ("Amina", "Ich mache einen Kurs, damit ich eine Arbeit finde.",
                     "Je suis un cours afin de trouver un travail."),
                    ("Leila", "Das ist gut. Wann ist der Kurs?",
                     "C'est bien. Quand est le cours ?"),
                    ("Amina", "Jeden Dienstag.", "Chaque mardi."),
                    ("Leila", "Du solltest dich auch ausruhen.",
                     "Tu devrais aussi te reposer."),
                    ("Amina", "Ja, ich ruhe mich am Wochenende aus.",
                     "Oui, je me repose le week-end."),
                ],
                explications=[
                    {"expression": "damit ich eine Arbeit finde",
                     "sens": "afin de trouver un travail",
                     "note": "damit + verbe à la fin."},
                    {"expression": "Du solltest …", "sens": "tu devrais…",
                     "note": "conseil."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
            dialogue(
                titre="Beim Arzt",
                presentation="Jonas va chez le médecin.",
                situation="Au cabinet.",
                lignes=[
                    ("Arzt", "Was fehlt Ihnen?", "Qu'est-ce qui ne va pas ?"),
                    ("Jonas", "Ich habe Fieber und Husten.",
                     "J'ai de la fièvre et je tousse."),
                    ("Arzt", "Seit wann?", "Depuis quand ?"),
                    ("Jonas", "Seit zwei Tagen.", "Depuis deux jours."),
                    ("Arzt", "Sie sollten sich ausruhen und viel trinken.",
                     "Vous devriez vous reposer et beaucoup boire."),
                    ("Jonas", "Danke. Brauche ich ein Rezept?",
                     "Merci. Il me faut une ordonnance ?"),
                ],
                explications=[
                    {"expression": "Was fehlt Ihnen?", "sens": "qu'est-ce qui ne va pas ?",
                     "note": "fehlen + datif."},
                    {"expression": "Sie sollten …", "sens": "vous devriez…",
                     "note": "conseil atténué."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
        ],
        erreurs=[
            ["Ich lerne Deutsch, damit ich finde eine Arbeit.",
             "Ich lerne Deutsch, damit ich eine Arbeit finde.", "verbe à la fin."],
            ["Du solltest du mehr schlafen.", "Du solltest mehr schlafen.",
             "pas de répétition."],
        ],
        resume=(
            "damit + verbe à la fin (but). sollte + infinitif (conseil). "
            "Formation : Kurs, Weiterbildung, Chance, Ziel. Santé : Arzt, "
            "Apotheke, Rezept, Fieber, Halsschmerzen."
        ),
        essentiel=[
            "damit + verbe à la fin.",
            "sollte + infinitif.",
            "sich anmelden / teilnehmen an.",
            "Was fehlt Ihnen? / Sie sollten …",
        ],
        expressions=[
            "Ich mache einen Kurs, damit … — Je suis un cours afin de…",
            "Sie sollten sich ausruhen. — Vous devriez vous reposer.",
            "Ich habe Fieber. — J'ai de la fièvre.",
            "Was fehlt Ihnen ? — Qu'est-ce qui ne va pas ?",
        ],
    ),
    lecon(
        cle="st3-l02", ordre=2, minutes=30,
        titre_de="Rückblick 2 — Arbeitssuche, würde gern et ob",
        titre_fr="Révision 2 — Recherche d'emploi, würde gern et ob",
        objectifs=[
            "Réviser würde gern(e).",
            "Réviser les questions indirectes avec ob.",
            "Parler de la candidature.",
        ],
        intro=(
            "L'unité 10 a introduit **würde gern(e)** (souhait atténué) et les "
            "questions indirectes avec **ob** : **Ich weiß nicht, ob ich die "
            "Stelle bekomme.**"
        ),
        grammaire=[
            grammaire(
                titre="1. würde gern(e) — le souhait, bilan",
                texte=(
                    "**würde** + **gern/gerne** + infinitif : **Ich würde gern "
                    "bewerben.** Formes : ich würde, du würdest, er/sie/es "
                    "würde, wir würden, ihr würdet, sie/Sie würden."
                ),
                tableau={
                    "entetes": ["Sujet", "Forme", "Exemple"],
                    "lignes": [
                        ["ich", "würde", "Ich würde gern bewerben."],
                        ["du", "würdest", "Du würdest gern arbeiten."],
                        ["er/sie/es", "würde", "Er würde gern lernen."],
                        ["Sie", "würden", "Sie würden gern arbeiten."],
                    ],
                },
                exemples=[
                    ["Ich würde gern bei Ihnen arbeiten.",
                     "Je voudrais travailler chez vous.", "souhait"],
                    ["Du würdest gern einen Kurs machen.",
                     "Tu voudrais suivre un cours.", "souhait"],
                    ["Wir würden gern mehr Informationen haben.",
                     "Nous voudrions avoir plus d'informations.", "souhait"],
                    ["Er würde gern eine Ausbildung beginnen.",
                     "Il voudrait commencer une formation.", "souhait"],
                    ["Sie würden gern mit uns reden.", "Vous voudriez nous parler.",
                     "souhait"],
                ],
                erreurs=[
                    ["Ich würde gern ich arbeite.",
                     "Ich würde gern arbeiten.", "un seul verbe."],
                ],
                comparaison=(
                    "En français, « je voudrais » = conditionnel de vouloir. "
                    "L'allemand : würde + infinitif + gern."
                ),
                conseil="würde gern(e) + infinitif à la fin.",
            ),
            grammaire(
                titre="2. Les questions indirectes avec ob, bilan",
                texte=(
                    "**ob** + verbe à la fin : **Ich weiß nicht, ob ich die "
                    "Stelle bekomme.** **Können Sie mir sagen, ob die Stelle "
                    "noch frei ist?** Comparer : directe **Ist die Stelle "
                    "frei?** → indirecte **…, ob die Stelle frei ist.**"
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["directe", "Ist die Stelle frei?"],
                        ["indirecte", "…, ob die Stelle frei ist."],
                        ["verbe", "à la fin"],
                    ],
                },
                exemples=[
                    ["Ich weiß nicht, ob ich die Stelle bekomme.",
                     "Je ne sais pas si j'obtiens le poste.", "ob"],
                    ["Können Sie mir sagen, ob die Stelle noch frei ist?",
                     "Pouvez-vous me dire si le poste est encore libre ?", "ob"],
                    ["Ich frage mich, ob Erfahrung nötig ist.",
                     "Je me demande si l'expérience est nécessaire.", "ob"],
                    ["Er möchte wissen, ob Sie morgen kommen können.",
                     "Il veut savoir si vous pouvez venir demain.", "ob"],
                    ["Sagen Sie mir, ob das Gehalt stimmt.",
                     "Dites-moi si le salaire convient.", "ob"],
                ],
                erreurs=[
                    ["Ich weiß nicht, ob ich bekomme die Stelle.",
                     "Ich weiß nicht, ob ich die Stelle bekomme.",
                     "verbe à la fin après ob."],
                ],
                comparaison=(
                    "En français, « si » garde l'ordre normal. L'allemand place "
                    "le verbe à la fin de la subordonnée."
                ),
                conseil="ob + sujet + … + verbe à la fin.",
            ),
        ],
        vocabulaire=[
            mot("die Stelle (die Stellen)", "le poste", "Die Stelle ist frei.",
                "Le poste est libre."),
            mot("die Stellenanzeige (die Stellenanzeigen)", "l'annonce",
                "Die Anzeige ist neu.", "L'annonce est nouvelle."),
            mot("die Bewerbung (die Bewerbungen)", "la candidature",
                "Die Bewerbung ist fertig.", "La candidature est prête."),
            mot("der Lebenslauf (die Lebensläufe)", "le CV", "Der Lebenslauf ist kurz.",
                "Le CV est court."),
            mot("das Anschreiben (die Anschreiben)", "la lettre",
                "Das Anschreiben ist gut.", "La lettre est bonne."),
            mot("das Vorstellungsgespräch (die Vorstellungsgespräche)", "l'entretien",
                "Das Gespräch ist morgen.", "L'entretien est demain."),
            mot("die Erfahrung (die Erfahrungen)", "l'expérience",
                "Ich habe Erfahrung.", "J'ai de l'expérience."),
            mot("die Stärke (die Stärken)", "le point fort", "Meine Stärke ist Deutsch.",
                "Mon point fort est l'allemand."),
            mot("die Qualifikation (die Qualifikationen)", "la qualification",
                "Die Qualifikation ist gut.", "La qualification est bonne."),
            mot("der Verdienst (die Verdienste)", "le salaire", "Der Verdienst ist gut.",
                "Le salaire est bon."),
            mot("sich bewerben um + Akkusativ", "postuler", "Ich bewerbe mich um die Stelle.",
                "Je postule au poste."),
            mot("zusagen", "accepter", "Ich sage zu.", "J'accepte."),
            mot("absagen", "refuser", "Ich sage ab.", "Je refuse."),
            mot("stellen", "poser", "Der Chef stellt Fragen.",
                "Le chef pose des questions."),
            mot("passen zu", "convenir à", "Das passt zu mir.", "Ça me convient."),
        ],
        dialogues=[
            dialogue(
                titre="Über eine Stelle sprechen",
                presentation="Amina parle d'une annonce à Jonas.",
                situation="Au téléphone.",
                lignes=[
                    ("Jonas", "Was hast du vor?", "Que comptes-tu faire ?"),
                    ("Amina", "Ich würde gern bei dieser Firma arbeiten.",
                     "Je voudrais travailler dans cette entreprise."),
                    ("Jonas", "Was sind die Anforderungen?",
                     "Quelles sont les exigences ?"),
                    ("Amina", "Deutsch und Erfahrung.", "L'allemand et de l'expérience."),
                    ("Jonas", "Ich weiß nicht, ob die Stelle noch frei ist.",
                     "Je ne sais pas si le poste est encore libre."),
                    ("Amina", "Dann bewirb dich!", "Alors postule !"),
                ],
                explications=[
                    {"expression": "Ich würde gern … arbeiten",
                     "sens": "je voudrais travailler",
                     "note": "würde gern + infinitif."},
                    {"expression": "ob die Stelle noch frei ist",
                     "sens": "si le poste est encore libre",
                     "note": "ob + verbe à la fin."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["würde", "für", "müssen"]},
                ],
            ),
            dialogue(
                titre="Ein Vorstellungsgespräch",
                presentation="Jonas se présente à un entretien.",
                situation="Dans une entreprise.",
                lignes=[
                    ("Arbeitgeber", "Was sind Ihre Stärken?",
                     "Quels sont vos points forts ?"),
                    ("Jonas", "Ich bin fleißig und zuverlässig.",
                     "Je suis appliqué et fiable."),
                    ("Arbeitgeber", "Warum möchten Sie diese Stelle?",
                     "Pourquoi voulez-vous ce poste ?"),
                    ("Jonas", "Ich würde gern in einem Team arbeiten.",
                     "Je voudrais travailler en équipe."),
                    ("Arbeitgeber", "Möchten Sie wissen, ob die Stelle Teilzeit ist?",
                     "Voulez-vous savoir si le poste est à temps partiel ?"),
                    ("Jonas", "Ja, gern. Und ich würde gern wissen, wann ich anfangen kann.",
                     "Oui, volontiers. Et je voudrais savoir quand je peux commencer."),
                ],
                explications=[
                    {"expression": "Was sind Ihre Stärken?",
                     "sens": "quels sont vos points forts ?",
                     "note": "question formelle."},
                    {"expression": "ob die Stelle Teilzeit ist",
                     "sens": "si le poste est à temps partiel",
                     "note": "ob + verbe à la fin."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["Ich würde gern ich arbeite.", "Ich würde gern arbeiten.", "un seul verbe."],
            ["Ich weiß nicht, ob ich bekomme die Stelle.",
             "Ich weiß nicht, ob ich die Stelle bekomme.", "verbe à la fin."],
        ],
        resume=(
            "würde gern(e) + infinitif (souhait). Questions indirectes avec ob "
            "+ verbe à la fin. Candidature : Stelle, Bewerbung, Lebenslauf, "
            "Anschreiben, Vorstellungsgespräch."
        ),
        essentiel=[
            "würde gern + infinitif.",
            "ob + verbe à la fin.",
            "sich bewerben um + accusatif.",
            "Was sind Ihre Stärken?",
        ],
        expressions=[
            "Ich würde gern bewerben. — Je voudrais postuler.",
            "Ich weiß nicht, ob … — Je ne sais pas si…",
            "Was sind Ihre Stärken ? — Quels sont vos points forts ?",
            "Ich bewerbe mich um die Stelle. — Je postule au poste.",
        ],
    ),
    lecon(
        cle="st3-l03", ordre=3, minutes=30,
        titre_de="Rückblick 3 — Von Ort zu Ort, Relativsätze",
        titre_fr="Révision 3 — De lieu en lieu, les relatives",
        objectifs=[
            "Réviser les relatives au nominatif.",
            "Réviser les relatives à l'accusatif.",
            "Décrire un voyage et demander son chemin.",
        ],
        intro=(
            "L'unité 11 a introduit les **Relativsätze** : au nominatif "
            "**der/die/das/die**, à l'accusatif **den/die/das/die**. Le verbe "
            "est à la fin de la relative."
        ),
        grammaire=[
            grammaire(
                titre="1. Les relatives au nominatif, bilan",
                texte=(
                    "Le pronom reprend l'antécédent et s'accorde avec lui. Au "
                    "nominatif : **der** (masc.), **die** (fém.), **das** "
                    "(neutre), **die** (pluriel). Le verbe est à la fin : **Das "
                    "ist der Mann, der in Berlin wohnt.**"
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
                     "nominatif : der."],
                ],
                comparaison=(
                    "En français, « qui » est invariable. L'allemand accorde le "
                    "pronom et place le verbe à la fin."
                ),
                conseil="Sujet de la relative → der/die/das/die.",
            ),
            grammaire(
                titre="2. Les relatives à l'accusatif, bilan",
                texte=(
                    "Objet direct → accusatif : **den** (masc.), **die** (fém.), "
                    "**das** (neutre), **die** (pluriel) : **Das ist der Mann, "
                    "den ich kenne.** Astuce : si un autre sujet suit le "
                    "pronom, c'est un objet."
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
                     "Der Mann, den ich kenne, wohnt hier.", "accusatif : den."],
                ],
                comparaison=(
                    "En français, « que » est invariable. L'allemand distingue "
                    "der (sujet) et den (objet) au masculin."
                ),
                conseil="Objet → den/die/das/die.",
            ),
        ],
        vocabulaire=[
            mot("die Stadt (die Städte)", "la ville", "Die Stadt ist groß.",
                "La ville est grande."),
            mot("der Ort (die Orte)", "l'endroit", "Der Ort ist schön.",
                "L'endroit est beau."),
            mot("der Bahnhof (die Bahnhöfe)", "la gare", "Der Bahnhof ist groß.",
                "La gare est grande."),
            mot("der Zug (die Züge)", "le train", "Der Zug ist pünktlich.",
                "Le train est ponctuel."),
            mot("die Haltestelle (die Haltestellen)", "l'arrêt",
                "Die Haltestelle ist da.", "L'arrêt est là."),
            mot("die Fahrkarte (die Fahrkarten)", "le ticket",
                "Die Fahrkarte ist teuer.", "Le ticket est cher."),
            mot("der Weg (die Wege)", "le chemin", "Der Weg ist kurz.",
                "Le chemin est court."),
            mot("die Fahrt (die Fahrten)", "le trajet", "Die Fahrt ist lang.",
                "Le trajet est long."),
            mot("das Gepäck (sans pluriel)", "les bagages", "Das Gepäck ist schwer.",
                "Les bagages sont lourds."),
            mot("der Koffer (die Koffer)", "la valise", "Der Koffer ist groß.",
                "La valise est grande."),
            mot("abfahren", "partir", "Der Zug fährt ab.", "Le train part."),
            mot("ankommen", "arriver", "Der Zug kommt an.", "Le train arrive."),
            mot("umsteigen", "changer", "Wir steigen um.", "Nous changeons."),
            mot("wohnen", "habiter", "Ich wohne in Berlin.", "J'habite à Berlin."),
            mot("reisen", "voyager", "Ich reise gern.", "J'aime voyager."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Stadt beschreiben",
                presentation="Jonas décrit sa ville à Amina.",
                situation="Dans un café.",
                lignes=[
                    ("Amina", "Wie ist die Stadt, in der du wohnst?",
                     "Comment est la ville où tu habites ?"),
                    ("Jonas", "Es ist eine Stadt, die sehr schön ist.",
                     "C'est une ville qui est très belle."),
                    ("Amina", "Was gibt es dort?", "Qu'y a-t-il là-bas ?"),
                    ("Jonas", "Es gibt einen Fluss, der durch die Stadt fließt.",
                     "Il y a une rivière qui traverse la ville."),
                    ("Amina", "Und wie ist die Gegend?", "Et comment est le quartier ?"),
                    ("Jonas", "Ich wohne in einer Gegend, die ruhig ist.",
                     "J'habite dans un quartier qui est calme."),
                ],
                explications=[
                    {"expression": "die Stadt, in der du wohnst",
                     "sens": "la ville où tu habites",
                     "note": "relative avec préposition."},
                    {"expression": "der durch die Stadt fließt",
                     "sens": "qui traverse la ville",
                     "note": "relative nominatif."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "Zeit", "mein"]},
                ],
            ),
            dialogue(
                titre="Den Weg fragen",
                presentation="Un touriste demande son chemin.",
                situation="Dans la rue.",
                lignes=[
                    ("Tourist", "Entschuldigung, ich suche den Bahnhof.",
                     "Excusez-moi, je cherche la gare."),
                    ("Amina", "Gehen Sie geradeaus und dann links.",
                     "Allez tout droit, puis à gauche."),
                    ("Tourist", "Ist es weit?", "C'est loin ?"),
                    ("Amina", "Nein. Der Bahnhof, den Sie suchen, ist da vorne.",
                     "Non. La gare que vous cherchez est là devant."),
                    ("Tourist", "Danke schön!", "Merci beaucoup !"),
                    ("Amina", "Gern geschehen.", "Je vous en prie."),
                ],
                explications=[
                    {"expression": "den Sie suchen", "sens": "que vous cherchez",
                     "note": "relative accusatif."},
                    {"expression": "Gern geschehen.", "sens": "je vous en prie",
                     "note": "réponse à merci."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
        ],
        erreurs=[
            ["Das ist der Mann, den in Berlin wohnt.",
             "Das ist der Mann, der in Berlin wohnt.", "nominatif."],
            ["Der Mann, der ich kenne, wohnt hier.",
             "Der Mann, den ich kenne, wohnt hier.", "accusatif."],
        ],
        resume=(
            "Relatives : sujet der/die/das ; objet den/die/das. Voyage : Stadt, "
            "Ort, Bahnhof, Zug, Fahrkarte. Verbes : abfahren, ankommen, umsteigen."
        ),
        essentiel=[
            "Sujet → der/die/das ; objet → den/die/das.",
            "Le verbe est à la fin de la relative.",
            "Vocabulaire : Stadt, Bahnhof, Zug, Fahrkarte.",
            "abfahren / ankommen / umsteigen.",
        ],
        expressions=[
            "Das ist der Mann, der … — C'est l'homme qui…",
            "Der Mann, den ich kenne, … — L'homme que je connais…",
            "Gehen Sie geradeaus. — Allez tout droit.",
            "Der Zug fährt ab. — Le train part.",
        ],
    ),
]

ST3_EXERCICES = [
    exercice("st3-l01-ex09", "st3", "st3-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Weiterbildung", "la formation continue"], ["der Kurs", "le cours"],
                 ["die Chance", "la chance"], ["das Ziel", "l'objectif"],
                 ["der Arzt", "le médecin"], ["die Apotheke", "la pharmacie"],
                 ["das Rezept", "l'ordonnance"], ["das Fieber", "la fièvre"],
                 ["die Halsschmerzen", "les maux de gorge"], ["die Tablette", "le comprimé"],
             ], "Vérifiez l'article.")]),
    exercice("st3-l01-ex10", "st3", "st3-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["s'inscrire", "sich anmelden"], ["participer à", "teilnehmen an"],
                 ["tousser", "husten"], ["se reposer", "sich ausruhen"],
                 ["financer", "finanzieren"], ["postuler", "sich bewerben"],
                 ["accepter", "zusagen"], ["refuser", "absagen"],
                 ["le CV", "der Lebenslauf"], ["la lettre", "das Anschreiben"],
             ], "Pensez à l'article.")]),
    exercice("st3-l01-ex11", "st3", "st3-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist offen. (Apotheke)",
                  ["Apotheke", "Apotheken", "Apothekes"], 0, "singulier."),
              qcm("Das ___ ist da. (Rezept)",
                  ["Rezept", "Rezepte", "Rezepts"], 0, "singulier."),
              qcm("Die ___ ist klein. (Tablette)",
                  ["Tablette", "Tabletten", "Tablettes"], 0, "singulier."),
              qcm("Der ___ ist kurz. (Lebenslauf)",
                  ["Lebenslauf", "Lebensläufe", "Lebenslaufs"], 0, "singulier."),
              qcm("Das ___ ist gut. (Anschreiben)",
                  ["Anschreiben", "Anschreibens", "Anschreibene"], 0, "singulier.")]),
    exercice("st3-l01-ex12", "st3", "st3-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich an. (anmelden)",
                         ["melde"], "1re personne."),
              completion("Ich ___ am Kurs ___. (teilnehmen)",
                         ["nehme", "teil"], "teilnehmen."),
              completion("Ich ___ gern. (reisen)",
                         ["reise"], "1re personne."),
              completion("Ich ___ den Zug ___. (abnehmen)",
                         ["nehme", "ab"], "séparable.")]),
    exercice("st3-l02-ex15", "st3", "st3-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich lerne Deutsch, ___ ich eine Arbeit finde. (damit)",
                  ["damit", "weil", "dass"], 0, "but : damit."),
              qcm("Du ___ dich ausruhen. (solltest)",
                  ["solltest", "sollte", "sollen"], 0, "du : solltest."),
              qcm("Ich weiß nicht, ___ ich die Stelle bekomme. (ob)",
                  ["ob", "dass", "weil"], 0, "ob."),
              qcm("Der Mann, ___ ich kenne, wohnt hier. (den)",
                  ["den", "der", "dem"], 0, "accusatif."),
              qcm("Das ist der Mann, ___ in Berlin wohnt. (der)",
                  ["der", "den", "dem"], 0, "nominatif.")]),
    exercice("st3-l02-ex16", "st3", "st3-l02", "completion",
             "Complétez avec la forme correcte.",
             [completion("Ich lerne Deutsch, ___ ich eine Arbeit finde. (damit)",
                         ["damit"], "but."),
              completion("Du ___ dich ausruhen. (solltest)",
                         ["solltest"], "conseil."),
              completion("Ich weiß nicht, ___ ich die Stelle bekomme. (ob)",
                         ["ob"], "ob."),
              completion("Der Mann, ___ ich kenne, wohnt hier. (den)",
                         ["den"], "accusatif.")]),
    exercice("st3-l02-ex17", "st3", "st3-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / lerne / Deutsch / damit / ich / eine / Arbeit / finde",
                    ["Ich lerne Deutsch, damit ich eine Arbeit finde."], "damit."),
              ordre("du / solltest / dich / ausruhen",
                    ["Du solltest dich ausruhen."], "sollte."),
              ordre("ich / weiß / nicht / ob / ich / die / Stelle / bekomme",
                    ["Ich weiß nicht, ob ich die Stelle bekomme."], "ob."),
              ordre("der / Mann / den / ich / kenne / wohnt / hier",
                    ["Der Mann, den ich kenne, wohnt hier."], "relative.")]),
    exercice("st3-l02-ex18", "st3", "st3-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich lerne Deutsch, damit ich eine Arbeit finde.",
                         ["J'apprends l'allemand afin de trouver un travail."], "damit."),
              traduction("Du solltest dich ausruhen.",
                         ["Tu devrais te reposer."], "sollte."),
              traduction("Ich weiß nicht, ob ich die Stelle bekomme.",
                         ["Je ne sais pas si j'obtiens le poste."], "ob.")]),
    exercice("st3-l02-ex19", "st3", "st3-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("J'apprends l'allemand afin de trouver un travail.",
                         ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                          "Ich lerne Deutsch, damit ich eine Arbeit finde"], "damit."),
              traduction("Tu devrais te reposer.",
                         ["Du solltest dich ausruhen.", "Du solltest dich ausruhen"],
                         "sollte."),
              traduction("Je ne sais pas si j'obtiens le poste.",
                         ["Ich weiß nicht, ob ich die Stelle bekomme.",
                          "Ich weiß nicht, ob ich die Stelle bekomme"], "ob.")]),
    exercice("st3-l02-ex20", "st3", "st3-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich lerne Deutsch, damit ich eine Arbeit finde. Ich mache einen Kurs, damit ich mich weiterbilde. » — Quel est son objectif ?",
                  ["Trouver un travail", "Voyager", "Acheter une voiture"], 0,
                  "eine Arbeit."),
              qcm("Que fait-il ?",
                  ["Il suit un cours", "Il travaille", "Il voyage"], 0, "Kurs."),
              qcm("« damit » exprime :",
                  ["le but", "la cause", "la condition"], 0, "but.")]),
    exercice("st3-l02-ex21", "st3", "st3-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich lerne Deutsch, damit ich eine Arbeit finde. »",
                     ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                      "Ich lerne Deutsch, damit ich eine Arbeit finde"], "damit."),
              dictee("Écoute : « Du solltest dich ausruhen. »",
                     ["Du solltest dich ausruhen.", "Du solltest dich ausruhen"],
                     "sollte."),
              dictee("Écoute : « Der Mann, den ich kenne, wohnt hier. »",
                     ["Der Mann, den ich kenne, wohnt hier.",
                      "Der Mann, den ich kenne, wohnt hier"], "relative.")]),
    exercice("st3-l03-ex11", "st3", "st3-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Was ___ du? (machen)",
                         ["machst"], "question."),
              completion("Ich mache einen Kurs, ___ ich eine Arbeit finde. (damit)",
                         ["damit"], "but."),
              completion("Du ___ dich ausruhen. (solltest)",
                         ["solltest"], "conseil."),
              completion("Ich ___ einen Arzttermin. (machen)",
                         ["mache"], "rendez-vous.")]),
    exercice("st3-l03-ex12", "st3", "st3-l03", "expression-ecrite",
             "Écrivez un message pour décrire votre projet de formation.",
             [production("Décrivez votre projet : cours, objectif, santé.",
                         "Ich mache einen Kurs, damit ich … . Ich sollte … .",
                         ["ich mache einen kurs", "damit", "sollte"],
                         "Utilisez damit et sollte.",
                         "Relisez.")]),
    exercice("st3-l03-ex13", "st3", "st3-l03", "expression-orale",
             "Préparez une présentation orale sur votre santé.",
             [production("Décrivez vos habitudes de santé.",
                         "Ich trinke … . Ich mache … . Ich sollte … .",
                         ["ich trinke", "ich mache", "ich sollte"],
                         "Utilisez sollte.",
                         "Parlez lentement.")]),
    exercice("st3-l03-ex14", "st3", "st3-l03", "mise-en-situation",
             "Mise en situation : vous êtes chez le médecin.",
             [production("Décrivez vos symptômes et demandez un conseil.",
                         "Ich habe … . Was soll ich tun?",
                         ["ich habe", "was soll ich tun"],
                         "Utilisez sollte.",
                         "Jouez la scène.")]),
    exercice("st3-l03-ex15", "st3", "st3-l03", "mini-evaluation",
             "Mini-évaluation de la station 3.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                   "Ich lerne Deutsch, damit ich finde eine Arbeit.",
                   "Ich lerne Deutsch, weil ich eine Arbeit finde."], 0, "damit + verbe à la fin."),
              qcm("« Du ___ dich ausruhen. »",
                  ["solltest", "sollte", "sollen"], 0, "du : solltest."),
              completion("Ich weiß nicht, ___ ich die Stelle bekomme. (ob)",
                         ["ob"], "ob."),
              traduction("L'homme que je connais habite ici.",
                         ["Der Mann, den ich kenne, wohnt hier.",
                          "Der Mann, den ich kenne, wohnt hier"], "accusatif."),
              qcm("« ob » introduit :",
                  ["une question indirecte oui/non", "une cause", "un but"], 0, "ob.")]),
]

ST4_LEÇONS = [
    lecon(
        cle="st4-l01", ordre=1, minutes=30,
        titre_de="Rückblick 1 — Treffpunkte et Relativsätze",
        titre_fr="Révision 1 — Lieux de rencontre et relatives",
        objectifs=[
            "Réviser les relatives avec préposition.",
            "Réviser les relatives au datif.",
            "Décrire des lieux de rencontre.",
        ],
        intro=(
            "L'unité 12 a introduit les relatives avec préposition (**mit "
            "dem**, **für die**, **in der**) et les relatives au datif "
            "(**dem**, **der**, **denen**)."
        ),
        grammaire=[
            grammaire(
                titre="1. Les relatives avec préposition, bilan",
                texte=(
                    "Nom + préposition + pronom relatif. La préposition impose "
                    "le cas : **mit** + datif → **mit dem**, **für** + "
                    "accusatif → **für den**, **in** + datif → **in der**."
                ),
                tableau={
                    "entetes": ["Préposition", "Cas", "Relatif", "Exemple"],
                    "lignes": [
                        ["mit", "datif", "dem", "der Freund, mit dem ich wohne"],
                        ["für", "accusatif", "die", "die Frau, für die ich arbeite"],
                        ["über", "accusatif", "das", "das Buch, über das ich lese"],
                        ["in", "datif", "der", "die Stadt, in der ich wohne"],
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
                ],
                comparaison=(
                    "En français, « avec qui ». L'allemand : préposition + pronom "
                    "au cas."
                ),
                conseil="Préposition + pronom au cas.",
            ),
            grammaire(
                titre="2. Les relatives au datif, bilan",
                texte=(
                    "Le datif dépend du verbe de la relative : **helfen**, "
                    "**danken**, **folgen**, **vertrauen** + datif. Formes : "
                    "**dem** (masc./neutre), **der** (fém.), **denen** (pluriel)."
                ),
                tableau={
                    "entetes": ["Genre", "Datif", "Exemple"],
                    "lignes": [
                        ["masculin", "dem", "der Mann, dem ich helfe"],
                        ["féminin", "der", "die Frau, der ich danke"],
                        ["pluriel", "denen", "die Freunde, denen ich danke"],
                    ],
                },
                exemples=[
                    ["Das ist der Mann, dem ich helfe.",
                     "C'est l'homme que j'aide.", "helfen + datif"],
                    ["Das ist die Frau, der ich danke.",
                     "C'est la femme que je remercie.", "danken + datif"],
                    ["Das sind die Freunde, denen ich danke.",
                     "Ce sont les amis que je remercie.", "pluriel"],
                    ["Das ist das Kind, dem ich helfe.",
                     "C'est l'enfant que j'aide.", "neutre : dem"],
                    ["Ich vertraue der Frau, mit der er spricht.",
                     "Je fais confiance à la femme avec qui il parle.",
                     "mit + datif : der"],
                ],
                erreurs=[
                    ["der Mann, der ich helfe", "der Mann, dem ich helfe",
                     "helfen + datif : dem."],
                ],
                comparaison=(
                    "En français, « que » est invariable. L'allemand marque le "
                    "datif : dem/der/denen."
                ),
                conseil="Regardez le verbe : hilft/dankt → datif.",
            ),
        ],
        vocabulaire=[
            mot("das Café (die Cafés)", "le café", "Das Café ist klein.",
                "Le café est petit."),
            mot("das Restaurant (die Restaurants)", "le restaurant",
                "Das Restaurant ist offen.", "Le restaurant est ouvert."),
            mot("der Park (die Parks)", "le parc", "Der Park ist grün.",
                "Le parc est vert."),
            mot("der Platz (die Plätze)", "la place", "Der Platz ist groß.",
                "La place est grande."),
            mot("das Zentrum (die Zentren)", "le centre", "Das Zentrum ist schön.",
                "Le centre est beau."),
            mot("die Bibliothek (die Bibliotheken)", "la bibliothèque",
                "Die Bibliothek ist groß.", "La bibliothèque est grande."),
            mot("der Freund (die Freunde)", "l'ami", "Mein Freund ist nett.",
                "Mon ami est gentil."),
            mot("die Freundin (die Freundinnen)", "l'amie", "Meine Freundin ist da.",
                "Mon amie est là."),
            mot("der Bekannte (die Bekannten)", "la connaissance",
                "Er ist ein Bekannter.", "C'est une connaissance."),
            mot("der Nachbar (die Nachbarn)", "le voisin", "Mein Nachbar hilft.",
                "Mon voisin aide."),
            mot("sich treffen", "se retrouver", "Wir treffen uns.", "On se retrouve."),
            mot("sich verabreden", "se donner rendez-vous", "Ich verabrede mich.",
                "Je donne rendez-vous."),
            mot("sich kennenlernen", "faire connaissance", "Wir lernen uns kennen.",
                "Nous faisons connaissance."),
            mot("helfen", "aider", "Ich helfe dir.", "Je t'aide."),
            mot("danken", "remercier", "Ich danke dir.", "Je te remercie."),
        ],
        dialogues=[
            dialogue(
                titre="Sich verabreden",
                presentation="Deux amis organisent une rencontre.",
                situation="Par message.",
                lignes=[
                    ("Amina", "Hallo Leila, hast du am Samstag Zeit?",
                     "Salut Leila, as-tu le temps samedi ?"),
                    ("Leila", "Ja, warum?", "Oui, pourquoi ?"),
                    ("Amina", "Ich möchte mich mit dir im Café treffen.",
                     "Je voudrais te retrouver au café."),
                    ("Leila", "Gute Idee. Um wie viel Uhr?", "Bonne idée. À quelle heure ?"),
                    ("Amina", "Um 15 Uhr.", "À 15 heures."),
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
                presentation="Jonas parle de ses amis.",
                situation="Dans un parc.",
                lignes=[
                    ("Amina", "Wer ist der Mann, mit dem du da gesprochen hast?",
                     "Qui est l'homme avec qui tu parlais ?"),
                    ("Jonas", "Das ist ein Freund, den ich seit der Schule kenne.",
                     "C'est un ami que je connais depuis l'école."),
                    ("Amina", "Und die Frau, für die er arbeitet?",
                     "Et la femme pour qui il travaille ?"),
                    ("Jonas", "Sie hat ein Café, in dem wir oft sitzen.",
                     "Elle a un café où nous sommes souvent assis."),
                    ("Amina", "Ich kenne sie nicht.", "Je ne la connais pas."),
                    ("Jonas", "Dann lade ich dich ein.", "Alors je t'invite."),
                ],
                explications=[
                    {"expression": "mit dem du gesprochen hast",
                     "sens": "avec qui tu as parlé",
                     "note": "relative avec préposition."},
                    {"expression": "in dem wir oft sitzen",
                     "sens": "où nous sommes souvent assis",
                     "note": "in + datif."},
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
            ["der Mann, der ich helfe", "der Mann, dem ich helfe", "datif."],
        ],
        resume=(
            "Relative avec préposition : mit dem, für die, in der. Relative au "
            "datif : dem, der, denen. Rencontrer : sich treffen, sich verabreden, "
            "sich kennenlernen."
        ),
        essentiel=[
            "Préposition + pronom au cas.",
            "helfen/danken/vertrauen + datif → dem/der/denen.",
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
        cle="st4-l02", ordre=2, minutes=30,
        titre_de="Rückblick 2 — Banken, worauf / wovon, Komposita",
        titre_fr="Révision 2 — Banques, worauf / wovon, mots composés",
        objectifs=[
            "Réviser worauf / wovon / wofür.",
            "Réviser les questions sur les personnes (auf wen, von wem).",
            "Comprendre les mots composés de la banque et de l'assurance.",
        ],
        intro=(
            "L'unité 13 a introduit **worauf** (sur quoi), **wovon** (de quoi), "
            "**wofür** (pour quoi) et les questions sur les personnes : **auf "
            "wen**, **von wem**. Les mots composés : **die Kontoeröffnung**, "
            "**der Verwendungszweck**."
        ),
        grammaire=[
            grammaire(
                titre="1. worauf / wovon / wofür — bilan",
                texte=(
                    "**wo(r) + préposition** interroge sur une chose : "
                    "**worauf** (sur quoi), **wovon** (de quoi), **wofür** (pour "
                    "quoi), **wozu** (à quoi), **worüber** (sur/de quoi)."
                ),
                tableau={
                    "entetes": ["Question", "Préposition", "Exemple"],
                    "lignes": [
                        ["sur quoi", "auf", "Worauf wartest du?"],
                        ["de quoi", "von", "Wovon sprichst du?"],
                        ["pour quoi", "für", "Wofür ist das?"],
                        ["à quoi", "zu", "Wozu brauchst du das?"],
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
                     "worauf."],
                ],
                comparaison=(
                    "En français, la préposition reste en fin de phrase : « de "
                    "quoi parles-tu ? ». L'allemand la place en tête : wovon."
                ),
                conseil="wo(r) + préposition : worauf, wovon, wofür, wozu.",
            ),
            grammaire(
                titre="2. Les questions sur les personnes et les mots composés",
                texte=(
                    "Personnes : **auf wen** (qui attends-tu), **von wem** (de qui "
                    "parles-tu), **mit wem** (avec qui). Mots composés : le "
                    "dernier élément donne le genre : **die Kontoeröffnung**, "
                    "**der Verwendungszweck**, **die Versicherungsgesellschaft**."
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["qui (acc.)", "auf wen"],
                        ["de qui (dat.)", "von wem"],
                        ["avec qui (dat.)", "mit wem"],
                        ["ouverture de compte", "die Kontoeröffnung"],
                        ["objet du transfert", "der Verwendungszweck"],
                    ],
                },
                exemples=[
                    ["Auf wen wartest du?", "Qui attends-tu ?", "auf wen"],
                    ["Von wem sprichst du?", "De qui parles-tu ?", "von wem"],
                    ["Mit wem gehst du ins Kino?", "Avec qui vas-tu au cinéma ?",
                     "mit wem"],
                    ["Die Kontoeröffnung ist schnell.",
                     "L'ouverture de compte est rapide.", "Kontoeröffnung"],
                    ["Was ist der Verwendungszweck?", "Quel est l'objet du transfert ?",
                     "Verwendungszweck"],
                ],
                erreurs=[
                    ["Auf wer wartest du?", "Auf wen wartest du?",
                     "accusatif : wen."],
                    ["der Kontoeröffnung", "die Kontoeröffnung", "dernier élément."],
                ],
                comparaison=(
                    "En français, « qui » est invariable. L'allemand : wen "
                    "(accusatif) / wem (datif)."
                ),
                conseil="Personne : préposition + wen/wem. Mot composé : le dernier élément donne le genre.",
            ),
        ],
        vocabulaire=[
            mot("die Bank (die Banken)", "la banque", "Die Bank ist offen.",
                "La banque est ouverte."),
            mot("das Konto (die Konten)", "le compte", "Das Konto ist neu.",
                "Le compte est nouveau."),
            mot("die Karte (die Karten)", "la carte", "Die Karte ist da.",
                "La carte est là."),
            mot("die Überweisung (die Überweisungen)", "le transfert",
                "Die Überweisung ist da.", "Le transfert est là."),
            mot("die Gebühr (die Gebühren)", "les frais", "Die Gebühr ist hoch.",
                "Les frais sont élevés."),
            mot("der Kontostand (die Kontostände)", "le solde",
                "Der Kontostand ist niedrig.", "Le solde est bas."),
            mot("die Versicherung (die Versicherungen)", "l'assurance",
                "Die Versicherung ist teuer.", "L'assurance est chère."),
            mot("der Vertrag (die Verträge)", "le contrat", "Der Vertrag ist neu.",
                "Le contrat est nouveau."),
            mot("die Rechnung (die Rechnungen)", "la facture", "Die Rechnung ist hoch.",
                "La facture est élevée."),
            mot("der Beitrag (die Beiträge)", "la cotisation", "Der Beitrag ist monatlich.",
                "La cotisation est mensuelle."),
            mot("überweisen", "transférer", "Ich überweise Geld.", "Je transfère."),
            mot("abheben", "retirer", "Ich hebe Geld ab.", "Je retire."),
            mot("einzahlen", "verser", "Ich zahle ein.", "Je verse."),
            mot("kündigen", "résilier", "Ich kündige.", "Je résilie."),
            mot("versichern", "assurer", "Ich versichere mein Auto.", "J'assure ma voiture."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Überweisung",
                presentation="Jonas transfère de l'argent.",
                situation="À la banque.",
                lignes=[
                    ("Jonas", "Ich möchte 200 Euro überweisen.",
                     "Je voudrais transférer 200 euros."),
                    ("Bankangestellter", "Auf welches Konto?", "Sur quel compte ?"),
                    ("Jonas", "Auf das Konto von Amina.", "Sur le compte d'Amina."),
                    ("Bankangestellter", "Was ist der Verwendungszweck?",
                     "Quel est l'objet du transfert ?"),
                    ("Jonas", "Miete.", "Loyer."),
                    ("Bankangestellter", "Gut, die Überweisung ist erfasst.",
                     "Bien, le transfert est enregistré."),
                ],
                explications=[
                    {"expression": "der Verwendungszweck",
                     "sens": "l'objet du transfert",
                     "note": "mot composé."},
                    {"expression": "auf das Konto von …",
                     "sens": "sur le compte de…",
                     "note": "von + datif."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts ».", "exemples": ["zahlen", "Zeit", "zu"]},
                ],
            ),
            dialogue(
                titre="Sich beschweren",
                presentation="Amina se plaint d'une facture.",
                situation="À la banque.",
                lignes=[
                    ("Amina", "Ich beschwere mich über diese Rechnung.",
                     "Je me plains de cette facture."),
                    ("Bankangestellter", "Was ist das Problem?", "Quel est le problème ?"),
                    ("Amina", "Die Gebühr ist zu hoch.", "Les frais sont trop élevés."),
                    ("Bankangestellter", "Auf welchen Betrag bezieht sich das?",
                     "À quel montant cela se rapporte-t-il ?"),
                    ("Amina", "Auf 20 Euro.", "À 20 euros."),
                    ("Bankangestellter", "Ich prüfe das.", "Je vérifie."),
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
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["können", "schön", "hören"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "Tier", "mir"]},
        ],
        erreurs=[
            ["Wo wartest du auf?", "Worauf wartest du?", "worauf."],
            ["der Kontoeröffnung", "die Kontoeröffnung", "dernier élément."],
        ],
        resume=(
            "Questions : worauf, wovon, wofür ; personnes : auf wen, von wem, "
            "mit wem. Mots composés : le dernier élément donne le genre. "
            "Banque : Konto, Überweisung, Gebühr, Kontostand."
        ),
        essentiel=[
            "worauf / wovon / wofür.",
            "auf wen / von wem / mit wem.",
            "Le dernier élément du mot composé donne le genre.",
            "überweisen / abheben / einzahlen.",
        ],
        expressions=[
            "Worauf wartest du ? — Qu'attends-tu ?",
            "Wovon sprichst du ? — De quoi parles-tu ?",
            "Auf wen wartest du ? — Qui attends-tu ?",
            "Die Kontoeröffnung ist schnell. — L'ouverture de compte est rapide.",
        ],
    ),
    lecon(
        cle="st4-l03", ordre=3, minutes=30,
        titre_de="Rückblick 3 — Freunde und darüber / darauf / dafür",
        titre_fr="Révision 3 — Amis et darüber / darauf / dafür",
        objectifs=[
            "Réviser les verbes à préposition (Teil 3).",
            "Réviser darüber / darauf / dafür.",
            "Inviter et organiser une fête.",
        ],
        intro=(
            "L'unité 14 a introduit **sich freuen auf/über**, **sich kümmern "
            "um**, **sich treffen mit** et les pronoms **darauf**, **darüber**, "
            "**dafür**. Avec une personne : **auf dich**, **für dich**."
        ),
        grammaire=[
            grammaire(
                titre="1. Les verbes à préposition, Teil 3, bilan",
                texte=(
                    "**sich freuen auf** + accusatif (futur), **sich freuen "
                    "über** + accusatif (présent), **sich kümmern um** + "
                    "accusatif, **sich treffen mit** + datif, **sich unterhalten "
                    "mit** + datif."
                ),
                tableau={
                    "entetes": ["Verbe", "Préposition", "Cas"],
                    "lignes": [
                        ["sich freuen", "auf", "accusatif"],
                        ["sich freuen", "über", "accusatif"],
                        ["sich kümmern", "um", "accusatif"],
                        ["sich treffen", "mit", "datif"],
                        ["sich unterhalten", "mit", "datif"],
                    ],
                },
                exemples=[
                    ["Ich freue mich auf das Fest.", "Je me réjouis de la fête.",
                     "futur : auf"],
                    ["Ich freue mich über das Geschenk.", "Je me réjouis du cadeau.",
                     "présent : über"],
                    ["Ich kümmere mich um meine Freundin.",
                     "Je m'occupe de mon amie.", "kümmern um"],
                    ["Ich treffe mich mit Freunden.",
                     "Je me retrouve avec des amis.", "treffen mit + datif"],
                    ["Ich unterhalte mich mit Jonas.", "Je discute avec Jonas.",
                     "unterhalten mit + datif"],
                ],
                erreurs=[
                    ["Ich treffe mich mit Freunde.",
                     "Ich treffe mich mit Freunden.", "datif pluriel : Freunden."],
                ],
                comparaison=(
                    "En français, « se réjouir de » est unique. L'allemand "
                    "distingue auf (futur) et über (présent)."
                ),
                conseil="auf = futur ; über = présent ; um/mit + datif.",
            ),
            grammaire(
                titre="2. darüber / darauf / dafür, bilan",
                texte=(
                    "**dar-** + préposition pour une chose : **darauf** (auf "
                    "das), **darüber** (über das), **dafür** (für das). Avec une "
                    "personne : **auf dich**, **für dich**, **mit dir**."
                ),
                tableau={
                    "entetes": ["Préposition", "Chose", "Personne"],
                    "lignes": [
                        ["auf", "darauf", "auf dich"],
                        ["über", "darüber", "über dich"],
                        ["für", "dafür", "für dich"],
                        ["mit", "damit", "mit dir"],
                    ],
                },
                exemples=[
                    ["Ich freue mich darauf.", "Je m'en réjouis.", "darauf"],
                    ["Ich spreche darüber.", "Je parle de ça.", "darüber"],
                    ["Ich bin dafür.", "Je suis pour.", "dafür"],
                    ["Ich denke daran.", "J'y pense.", "daran"],
                    ["Ich warte auf dich.", "Je t'attends.", "personne"],
                ],
                erreurs=[
                    ["Ich freue mich auf das.", "Ich freue mich darauf.",
                     "chose : darauf."],
                    ["Ich warte auf du.", "Ich warte auf dich.", "personne : dich."],
                ],
                comparaison=(
                    "En français, « je m'en réjouis ». L'allemand compose da(r)- "
                    "+ préposition pour les choses, et garde la préposition pour "
                    "les personnes."
                ),
                conseil="Chose → dar- ; personne → préposition + pronom personnel.",
            ),
        ],
        vocabulaire=[
            mot("der Freund (die Freunde)", "l'ami", "Mein Freund ist nett.",
                "Mon ami est gentil."),
            mot("die Freundin (die Freundinnen)", "l'amie", "Meine Freundin ist da.",
                "Mon amie est là."),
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
            mot("die Beziehung (die Beziehungen)", "la relation",
                "Die Beziehung ist gut.", "La relation est bonne."),
            mot("das Vertrauen (sans pluriel)", "la confiance", "Das Vertrauen ist da.",
                "La confiance est là."),
            mot("sich freuen auf", "se réjouir de (futur)", "Ich freue mich auf das Fest.",
                "Je me réjouis de la fête."),
            mot("sich freuen über", "se réjouir de (présent)", "Ich freue mich über das Geschenk.",
                "Je me réjouis du cadeau."),
            mot("sich kümmern um", "s'occuper de", "Ich kümmere mich um dich.",
                "Je m'occupe de toi."),
            mot("sich treffen mit", "se retrouver avec", "Ich treffe mich mit Freunden.",
                "Je me retrouve avec des amis."),
            mot("einladen", "inviter", "Ich lade dich ein.", "Je t'invite."),
        ],
        dialogues=[
            dialogue(
                titre="Über Pläne sprechen",
                presentation="Deux amis parlent de leurs projets.",
                situation="Dans un parc.",
                lignes=[
                    ("Amina", "Was hast du vor?", "Que comptes-tu faire ?"),
                    ("Leila", "Ich plane, im Herbst einen Kurs zu machen.",
                     "Je prévois de suivre un cours à l'automne."),
                    ("Amina", "Darauf freue ich mich!", "Je m'en réjouis !"),
                    ("Leila", "Und du?", "Et toi ?"),
                    ("Amina", "Ich freue mich auf meine Familie.",
                     "J'attends ma famille avec impatience."),
                    ("Leila", "Das ist schön.", "C'est bien."),
                ],
                explications=[
                    {"expression": "Darauf freue ich mich!",
                     "sens": "je m'en réjouis !",
                     "note": "darauf = auf das."},
                    {"expression": "Ich freue mich auf meine Familie.",
                     "sens": "j'attends ma famille",
                     "note": "personne : auf + pronom."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
                ],
            ),
            dialogue(
                titre="Eine Party einladen",
                presentation="Amina invite Leila.",
                situation="Au téléphone.",
                lignes=[
                    ("Amina", "Hallo Leila, ich lade dich zu meiner Party am Samstag ein.",
                     "Salut Leila, je t'invite à ma fête samedi."),
                    ("Leila", "Danke! Um wie viel Uhr?", "Merci ! À quelle heure ?"),
                    ("Amina", "Um 19 Uhr.", "À 19 heures."),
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
                     "note": "mitbringen."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
        ],
        erreurs=[
            ["Ich treffe mich mit Freunde.", "Ich treffe mich mit Freunden.",
             "datif pluriel."],
            ["Ich freue mich auf das.", "Ich freue mich darauf.", "chose : darauf."],
        ],
        resume=(
            "Verbes : freuen auf/über, kümmern um, treffen/unterhalten mit. "
            "Pronoms dar- : darauf, darüber, dafür (choses) ; auf dich, für dich "
            "(personnes). Inviter : einladen zu."
        ),
        essentiel=[
            "freuen auf (futur) / über (présent).",
            "kümmern um + acc. ; treffen/unterhalten mit + datif.",
            "Chose → dar- ; personne → préposition + pronom.",
            "einladen zu + datif.",
        ],
        expressions=[
            "Ich freue mich darauf. — Je m'en réjouis.",
            "Ich kümmere mich um dich. — Je m'occupe de toi.",
            "Ich treffe mich mit Freunden. — Je me retrouve avec des amis.",
            "Ich lade dich ein. — Je t'invite.",
        ],
    ),
]

ST4_EXERCICES = [
    exercice("st4-l01-ex13", "st4", "st4-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["das Café", "le café"], ["das Restaurant", "le restaurant"],
                 ["der Park", "le parc"], ["der Platz", "la place"],
                 ["das Zentrum", "le centre"], ["die Bibliothek", "la bibliothèque"],
                 ["der Freund", "l'ami"], ["die Freundin", "l'amie"],
                 ["der Bekannte", "la connaissance"], ["der Nachbar", "le voisin"],
             ], "Vérifiez l'article.")]),
    exercice("st4-l01-ex14", "st4", "st4-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["se retrouver", "sich treffen"], ["se donner rendez-vous", "sich verabreden"],
                 ["faire connaissance", "sich kennenlernen"], ["aider", "helfen"],
                 ["remercier", "danken"], ["la banque", "die Bank"],
                 ["le compte", "das Konto"], ["le transfert", "die Überweisung"],
                 ["les frais", "die Gebühr"], ["l'assurance", "die Versicherung"],
             ], "Pensez à l'article.")]),
    exercice("st4-l01-ex15", "st4", "st4-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Das ___ ist klein. (Café)",
                  ["Café", "Cafés", "Cafés"], 0, "singulier."),
              qcm("Der ___ ist grün. (Park)",
                  ["Park", "Parks", "Parkes"], 0, "singulier."),
              qcm("Die ___ ist groß. (Bibliothek)",
                  ["Bibliothek", "Bibliotheken", "Bibliotheks"], 0, "singulier."),
              qcm("Der ___ ist nett. (Freund)",
                  ["Freund", "Freunde", "Freunds"], 0, "singulier."),
              qcm("Die ___ ist teuer. (Versicherung)",
                  ["Versicherung", "Versicherungen", "Versicherungs"], 0, "singulier.")]),
    exercice("st4-l01-ex16", "st4", "st4-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ mich mit Freunden. (treffen)",
                         ["treffe"], "1re personne."),
              completion("Ich ___ mich mit dir. (verabreden)",
                         ["verabrede"], "1re personne."),
              completion("Ich ___ dir. (helfen)",
                         ["helfe"], "helfen."),
              completion("Ich ___ dir. (danken)",
                         ["danke"], "danken.")]),
    exercice("st4-l02-ex22", "st4", "st4-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("der Freund, ___ ich wohne. (mit)",
                  ["mit dem", "mit den", "mit der"], 0, "mit + datif."),
              qcm("die Frau, ___ ich arbeite. (für)",
                  ["für die", "für der", "für den"], 0, "für + acc."),
              qcm("der Mann, ___ ich helfe. (datif)",
                  ["dem", "der", "den"], 0, "helfen + datif."),
              qcm("die Freunde, ___ ich danke. (pluriel)",
                  ["denen", "dem", "die"], 0, "pluriel."),
              qcm("___ wartest du? (worauf)",
                  ["Worauf", "Wovon", "Wofür"], 0, "worauf.")]),
    exercice("st4-l02-ex23", "st4", "st4-l02", "completion",
             "Complétez avec la préposition + le pronom.",
             [completion("der Freund, ___ ich wohne. (mit)",
                         ["mit dem"], "datif."),
              completion("die Frau, ___ ich arbeite. (für)",
                         ["für die"], "accusatif."),
              completion("der Mann, ___ ich helfe. (datif)",
                         ["dem"], "datif."),
              completion("___ sprichst du? (wovon)",
                         ["Wovon"], "de quoi.")]),
    exercice("st4-l02-ex24", "st4", "st4-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("der / Freund / mit / dem / ich / wohne / ist / nett",
                    ["Der Freund, mit dem ich wohne, ist nett."], "relative."),
              ordre("die / Frau / für / die / ich / arbeite / ist / nett",
                    ["Die Frau, für die ich arbeite, ist nett."], "relative."),
              ordre("der / Mann / dem / ich / helfe / ist / nett",
                    ["Der Mann, dem ich helfe, ist nett."], "datif."),
              ordre("wir / treffen / uns / im / Café",
                    ["Wir treffen uns im Café."], "rencontre.")]),
    exercice("st4-l02-ex25", "st4", "st4-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Das ist der Freund, mit dem ich wohne.",
                         ["C'est l'ami avec qui j'habite."], "mit + datif."),
              traduction("Der Mann, dem ich helfe, ist nett.",
                         ["L'homme que j'aide est gentil."], "datif."),
              traduction("Ich überweise 200 Euro.",
                         ["Je transfère 200 euros."], "überweisen.")]),
    exercice("st4-l02-ex26", "st4", "st4-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("C'est l'ami avec qui j'habite.",
                         ["Das ist der Freund, mit dem ich wohne.",
                          "Das ist der Freund, mit dem ich wohne"], "mit + datif."),
              traduction("L'homme que j'aide est gentil.",
                         ["Der Mann, dem ich helfe, ist nett.",
                          "Der Mann, dem ich helfe, ist nett"], "datif."),
              traduction("Je transfère 200 euros.",
                         ["Ich überweise 200 Euro.", "Ich überweise 200 Euro"],
                         "überweisen.")]),
    exercice("st4-l02-ex27", "st4", "st4-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich wohne in einem Stadtteil, der sehr lebhaft ist. Der Laden, in dem ich einkaufe, ist klein. » — Comment est le quartier ?",
                  ["Très animé", "Calme", "Vieux"], 0, "lebhaft."),
              qcm("« in dem ich einkaufe » — la préposition est :",
                  ["in + datif", "in + accusatif", "für + accusatif"], 0, "in + datif."),
              qcm("« Worauf wartest du ? » signifie :",
                  ["qu'attends-tu ?", "de quoi parles-tu ?", "pour qui ?"], 0, "worauf.")]),
    exercice("st4-l02-ex28", "st4", "st4-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Wir treffen uns im Café. »",
                     ["Wir treffen uns im Café.", "Wir treffen uns im Café"],
                     "rencontre."),
              dictee("Écoute : « Worauf wartest du? »",
                     ["Worauf wartest du?", "Worauf wartest du"], "question."),
              dictee("Écoute : « Der Freund, mit dem ich wohne, ist nett. »",
                     ["Der Freund, mit dem ich wohne, ist nett.",
                      "Der Freund, mit dem ich wohne, ist nett"], "relative.")]),
    exercice("st4-l03-ex16", "st4", "st4-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ist der Freund, mit dem du wohnst? (Wer)",
                         ["Wer"], "question."),
              completion("Das ist der Freund, ___ ich kenne. (den)",
                         ["den"], "accusatif."),
              completion("Die Frau, ___ ich danke, ist nett. (der)",
                         ["der"], "datif."),
              completion("Wir treffen uns ___ Café. (im)",
                         ["im"], "rencontre.")]),
    exercice("st4-l03-ex17", "st4", "st4-l03", "expression-ecrite",
             "Décrivez votre quartier avec deux relatives.",
             [production("Décrivez votre quartier : un lieu, un commerce, une rue.",
                         "Ich wohne in einem Stadtteil, der … . Der Laden, in dem ich einkaufe, ist … .",
                         ["ich wohne in einem stadtteil", "der laden"],
                         "Utilisez in dem / in der.",
                         "Relisez.")]),
    exercice("st4-l03-ex18", "st4", "st4-l03", "expression-orale",
             "Préparez une présentation orale sur vos amis.",
             [production("Présentez deux amis et dites où vous vous retrouvez.",
                         "Das ist …, mit dem ich … . Wir treffen uns … .",
                         ["das ist", "wir treffen uns"],
                         "Utilisez mit dem / mit der.",
                         "Parlez lentement.")]),
    exercice("st4-l03-ex19", "st4", "st4-l03", "mise-en-situation",
             "Mise en situation : invitez un ami à une sortie.",
             [production("Invitez un ami au café et donnez un rendez-vous.",
                         "Hast du Lust, mitzukommen? Wir treffen uns im Café … .",
                         ["hast du lust", "wir treffen uns"],
                         "Utilisez sich verabreden.",
                         "Jouez la scène.")]),
    exercice("st4-l03-ex20", "st4", "st4-l03", "mini-evaluation",
             "Mini-évaluation de la station 4.",
             [qcm("Choisissez la phrase correcte.",
                  ["Der Freund, mit dem ich wohne, ist nett.",
                   "Der Freund, mit den ich wohne, ist nett.",
                   "Der Freund, mit der ich wohne, ist nett."], 0, "mit + datif."),
              qcm("« Die Frau, ___ ich danke, ist nett. »",
                  ["der", "die", "den"], 0, "datif."),
              completion("Der Laden, ___ ich einkaufe, ist klein. (in dem)",
                         ["in dem"], "in + datif."),
              traduction("Les amis que je remercie sont là.",
                         ["Die Freunde, denen ich danke, sind da.",
                          "Die Freunde, denen ich danke, sind da"], "pluriel."),
              qcm("« worauf » signifie :",
                  ["sur quoi", "de quoi", "pour quoi"], 0, "worauf.")]),
]

# ===========================================================================
# Évaluations des stations et bilan global
# ===========================================================================
def _parties_station(cle, themes, questions_par_competence):
    """Construit les quatre parties d'une évaluation de station."""
    return [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": questions_par_competence["HOREN"]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": questions_par_competence["LESEN"]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": questions_par_competence["SCHREIBEN"]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": questions_par_competence["SPRECHEN"]},
    ]


EVALUATIONS = [
    {
        "cle": "st1-eval", "module_cle": "st1", "genre": "station",
        "titre": "Évaluation station 1 — unités 1 à 4",
        "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
        "parties": _parties_station("st1", "1 à 4", {
            "HOREN": [
                dictee("Écoute : « Ich bin nach Berlin gegangen. »",
                       ["Ich bin nach Berlin gegangen.", "Ich bin nach Berlin gegangen"],
                       "Perfekt."),
                dictee("Écoute : « Wenn ich Zeit habe, lerne ich. »",
                       ["Wenn ich Zeit habe, lerne ich.",
                        "Wenn ich Zeit habe, lerne ich"], "wenn."),
                qcm("Écoute : que signifie « weil » ?",
                    ["parce que", "afin de", "si"], 0, "weil."),
            ],
            "LESEN": [
                qcm("Texte : « Ich lerne Deutsch, weil ich eine Arbeit finde. » — Quelle est la cause ?",
                    ["Trouver un travail", "Un cours", "Un voyage"], 0, "weil."),
                qcm("Que signifie « Das Buch liegt auf dem Tisch » ?",
                    ["Le livre est sur la table", "Le livre est sous la table",
                     "Je pose le livre"], 0, "liegen + datif."),
            ],
            "SCHREIBEN": [
                production("Racontez une expérience et décrivez un lieu.",
                           "Ich bin nach … gegangen, weil … . Das Buch liegt … .",
                           ["ich bin nach", "gegangen", "weil"],
                           "Utilisez le Perfekt et weil.",
                           "Relisez."),
            ],
            "SPRECHEN": [
                production("Présentez votre week-end.",
                           "Am Samstag bin ich … . Am Sonntag habe ich … .",
                           ["am samstag", "am sonntag"],
                           "Utilisez le Perfekt.",
                           "Enregistrez-vous si possible."),
            ],
        }),
    },
    {
        "cle": "st2-eval", "module_cle": "st2", "genre": "station",
        "titre": "Évaluation station 2 — unités 5 à 7",
        "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
        "parties": _parties_station("st2", "5 à 7", {
            "HOREN": [
                dictee("Écoute : « Ich lasse mein Auto reparieren. »",
                       ["Ich lasse mein Auto reparieren.",
                        "Ich lasse mein Auto reparieren"], "lassen."),
                dictee("Écoute : « Ich freue mich auf das Fest. »",
                       ["Ich freue mich auf das Fest.",
                        "Ich freue mich auf das Fest"], "auf."),
                qcm("Écoute : que signifie « lassen » ici ?",
                    ["faire faire", "laisser tomber", "fermer"], 0, "faire faire."),
            ],
            "LESEN": [
                qcm("Texte : « Ich lasse die Wohnung streichen. » — Que fait-il faire ?",
                    ["Peindre l'appartement", "Vendre l'appartement",
                     "Nettoyer l'appartement"], 0, "streichen lassen."),
                qcm("Que signifie « Das Fest ist am 12. Mai » ?",
                    ["La fête est le 12 mai", "La fête est en mai",
                     "La fête dure 12 jours"], 0, "am 12. Mai."),
            ],
            "SCHREIBEN": [
                production("Décrivez votre logement et vos projets.",
                           "Ich wohne in einer Wohnung. Ich lasse … . Ich freue mich auf … .",
                           ["ich wohne", "ich lasse", "ich freue mich auf"],
                           "Utilisez lassen et sich freuen.",
                           "Relisez."),
            ],
            "SPRECHEN": [
                production("Décrivez une fête et invitez quelqu'un.",
                           "Das Fest ist am … . Ich lade dich ein.",
                           ["das fest ist am", "ich lade dich ein"],
                           "Utilisez am + date et einladen.",
                           "Enregistrez-vous si possible."),
            ],
        }),
    },
    {
        "cle": "st3-eval", "module_cle": "st3", "genre": "station",
        "titre": "Évaluation station 3 — unités 8 à 11",
        "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
        "parties": _parties_station("st3", "8 à 11", {
            "HOREN": [
                dictee("Écoute : « Ich lerne Deutsch, damit ich eine Arbeit finde. »",
                       ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                        "Ich lerne Deutsch, damit ich eine Arbeit finde"], "damit."),
                dictee("Écoute : « Ich weiß nicht, ob ich die Stelle bekomme. »",
                       ["Ich weiß nicht, ob ich die Stelle bekomme.",
                        "Ich weiß nicht, ob ich die Stelle bekomme"], "ob."),
                qcm("Écoute : que signifie « sollte » ?",
                    ["devrait", "doit", "veut"], 0, "conseil."),
            ],
            "LESEN": [
                qcm("Texte : « Ich mache einen Kurs, damit ich mich weiterbilde. » — Quel est le but ?",
                    ["Se former", "Travailler", "Voyager"], 0, "weiterbilden."),
                qcm("Que signifie « Der Mann, den ich kenne, wohnt hier » ?",
                    ["L'homme que je connais habite ici",
                     "L'homme qui me connaît habite ici",
                     "L'homme dont je connais habite ici"], 0, "accusatif."),
            ],
            "SCHREIBEN": [
                production("Décrivez votre projet de formation et un conseil de santé.",
                           "Ich mache einen Kurs, damit … . Du solltest … .",
                           ["ich mache einen kurs", "damit", "solltest"],
                           "Utilisez damit et sollte.",
                           "Relisez."),
            ],
            "SPRECHEN": [
                production("Parlez d'un voyage et décrivez une ville.",
                           "Ich bin nach … gefahren. Die Stadt, in der ich bin, ist … .",
                           ["ich bin nach", "die stadt"],
                           "Utilisez des relatives.",
                           "Enregistrez-vous si possible."),
            ],
        }),
    },
    {
        "cle": "st4-eval", "module_cle": "st4", "genre": "station",
        "titre": "Évaluation station 4 — unités 12 à 14",
        "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
        "parties": _parties_station("st4", "12 à 14", {
            "HOREN": [
                dictee("Écoute : « Der Freund, mit dem ich wohne, ist nett. »",
                       ["Der Freund, mit dem ich wohne, ist nett.",
                        "Der Freund, mit dem ich wohne, ist nett"], "relative."),
                dictee("Écoute : « Ich freue mich darauf. »",
                       ["Ich freue mich darauf.", "Ich freue mich darauf"], "darauf."),
                qcm("Écoute : que signifie « worauf » ?",
                    ["sur quoi", "de quoi", "pour quoi"], 0, "worauf."),
            ],
            "LESEN": [
                qcm("Texte : « Ich wohne in einem Stadtteil, der sehr lebhaft ist. » — Quel est le pronom relatif ?",
                    ["der", "die", "den"], 0, "der."),
                qcm("Que signifie « Ich freue mich darauf » ?",
                    ["Je m'en réjouis", "Je me réjouis de toi",
                     "Je me réjouis pour ça"], 0, "darauf."),
            ],
            "SCHREIBEN": [
                production("Décrivez votre quartier et invitez un ami.",
                           "Ich wohne in einem Stadtteil, der … . Ich lade dich ein.",
                           ["ich wohne in einem stadtteil", "ich lade dich ein"],
                           "Utilisez der/die/das et dar-.",
                           "Relisez."),
            ],
            "SPRECHEN": [
                production("Présentez vos amis et vos projets.",
                           "Das ist …, mit dem ich … . Ich freue mich auf … .",
                           ["das ist", "mit dem ich", "ich freue mich auf"],
                           "Utilisez darauf/darüber.",
                           "Enregistrez-vous si possible."),
            ],
        }),
    },
    {
        "cle": "global-a2-1", "module_cle": "global", "genre": "global",
        "titre": "Bilan général A2.1 — les 14 unités",
        "consigne": "Quatre compétences, sur l'ensemble du programme A2.1. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif. Une attestation interne TIC MASTER est remise après ce bilan ; ce n'est pas un diplôme officiel.",
        "parties": _parties_station("global", "1 à 14", {
            "HOREN": [
                dictee("Écoute : « Ich bin nach Berlin gegangen. »",
                       ["Ich bin nach Berlin gegangen.", "Ich bin nach Berlin gegangen"],
                       "Perfekt."),
                dictee("Écoute : « Ich lerne Deutsch, damit ich eine Arbeit finde. »",
                       ["Ich lerne Deutsch, damit ich eine Arbeit finde.",
                        "Ich lerne Deutsch, damit ich eine Arbeit finde"], "damit."),
                dictee("Écoute : « Der Freund, mit dem ich wohne, ist nett. »",
                       ["Der Freund, mit dem ich wohne, ist nett.",
                        "Der Freund, mit dem ich wohne, ist nett"], "relative."),
                qcm("Écoute : que signifie « ob » ?",
                    ["si", "que", "pourquoi"], 0, "ob."),
            ],
            "LESEN": [
                qcm("Texte : « Ich mache einen Kurs, damit ich eine Arbeit finde. » — Quel est le but ?",
                    ["Trouver un travail", "Voyager", "Acheter une voiture"], 0, "damit."),
                qcm("Texte : « Die Kontoeröffnung ist schnell. » — Quel est le genre de Kontoeröffnung ?",
                    ["féminin", "masculin", "neutre"], 0, "die Eröffnung."),
                qcm("Texte : « Sie sollten sich ausruhen. » — Que signifie « sollte » ?",
                    ["devrait", "doit", "veut"], 0, "conseil."),
                qcm("Texte : « Worauf wartest du? » — Que signifie « worauf » ?",
                    ["sur quoi", "de quoi", "pour quoi"], 0, "worauf."),
            ],
            "SCHREIBEN": [
                production("Écrivez un texte sur votre parcours A2.1 : une expérience, un projet, un conseil.",
                           "Ich bin … gegangen, weil … . Ich mache einen Kurs, damit … . Du solltest … .",
                           ["ich bin", "weil", "damit", "solltest"],
                           "Utilisez le Perfekt, weil, damit, sollte.",
                           "Relisez."),
            ],
            "SPRECHEN": [
                production("Présentez votre parcours et vos projets.",
                           "Ich bin … . Ich freue mich auf … . Ich würde gern … .",
                           ["ich bin", "ich freue mich auf", "ich würde gern"],
                           "Utilisez darauf/darüber et würde gern.",
                           "Enregistrez-vous si possible."),
            ],
        }),
    },
]

MODULE = [
    module(
        cle="st1", numero=101, genre="station",
        titre_de="Station 1 — Meine Geschichte, Medien, Wochenende, Schule",
        titre_fr="Station 1 — Mon histoire, médias, week-end, école",
        resume_fr=(
            "Première halte après les unités 1 à 4 : Perfekt, Nebensätze mit "
            "weil/dass/wenn, Wechselpräpositionen, ja/nein/doch, Modalverben "
            "im Präteritum. On rebrasse sans rien ajouter de neuf."
        ),
        objectifs=[
            "Réviser le Perfekt et les subordonnées weil/dass/wenn.",
            "Réviser les Wechselpräpositionen et ja/nein/doch.",
            "Réviser les modaux au Präteritum.",
        ],
        grammaire=("Perfekt\nNebensätze weil/dass/wenn\nWechselpräpositionen\nja/nein/doch\nModalverben Präteritum"),
        lecons=ST1_LEÇONS, exercices=ST1_EXERCICES, couvre="1,2,3,4",
    ),
    module(
        cle="st2", numero=102, genre="station",
        titre_de="Station 2 — Arbeitsplatz, Wohnen, Feste",
        titre_fr="Station 2 — Travail, logement, fêtes",
        resume_fr=(
            "Deuxième halte après les unités 5 à 7 : indirekte Fragen, wissen/"
            "dies-, lassen, Reflexivverben, legen/liegen/stellen/stehen, Datum, "
            "Adjektivdeklination nach ein, Verben mit Dativ und Akkusativ."
        ),
        objectifs=[
            "Réviser les questions indirectes et wissen/dies-.",
            "Réviser lassen, les verbes réflexifs et les verbes de position.",
            "Réviser la date, l'adjectif après ein et les verbes à datif + accusatif.",
        ],
        grammaire=("Indirekte Fragen\nwissen / dies-\nlassen\nReflexivverben\nlegen/liegen/stellen/stehen\nDatum\nAdjektivdeklination nach ein\nVerben mit Dativ und Akkusativ"),
        lecons=ST2_LEÇONS, exercices=ST2_EXERCICES, couvre="5,6,7",
    ),
    module(
        cle="st3", numero=103, genre="station",
        titre_de="Station 3 — Chancen, Gesundheit, Arbeitssuche, Reisen",
        titre_fr="Station 3 — Opportunités, santé, emploi, déplacements",
        resume_fr=(
            "Troisième halte après les unités 8 à 11 : damit, sollte, würde "
            "gern(e), indirekte Fragen mit ob, Relativsätze im Nominativ und "
            "Akkusativ."
        ),
        objectifs=[
            "Réviser damit et sollte.",
            "Réviser würde gern(e) et les questions indirectes avec ob.",
            "Réviser les relatives au nominatif et à l'accusatif.",
        ],
        grammaire=("Nebensätze mit damit\nsollte + Infinitiv\nwürde gern(e)\nindirekte Fragen mit ob\nRelativsätze Nominativ und Akkusativ"),
        lecons=ST3_LEÇONS, exercices=ST3_EXERCICES, couvre="8,9,10,11",
    ),
    module(
        cle="st4", numero=104, genre="station",
        titre_de="Station 4 — Treffpunkte, Banken, Freunde",
        titre_fr="Station 4 — Lieux de rencontre, banques, amis",
        resume_fr=(
            "Quatrième halte après les unités 12 à 14 : Relativsätze mit "
            "Präpositionen und Dativ, worauf/wovon/auf wen/von wem, Komposita, "
            "Verben mit Präpositionen Teil 3, darüber/darauf/dafür."
        ),
        objectifs=[
            "Réviser les relatives avec préposition et au datif.",
            "Réviser worauf/wovon/auf wen/von wem et les mots composés.",
            "Réviser les verbes à préposition Teil 3 et dar-.",
        ],
        grammaire=("Relativsätze mit Präpositionen\nRelativsätze im Dativ\nworauf/wovon/auf wen/von wem\nKomposita\nVerben mit Präpositionen Teil 3\ndarüber/darauf/dafür"),
        lecons=ST4_LEÇONS, exercices=ST4_EXERCICES, couvre="12,13,14",
    ),
]
