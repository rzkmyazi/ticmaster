# -*- coding: utf-8 -*-
"""
Module 1 — Les quatre compétences
==================================

PARTIE 9 du cahier des charges : Lesen, Hören, Schreiben, Sprechen.

Le Hören de ce fichier pointe vers de **vrais fichiers audio** (`.mp3`) déposés
dans `app/static/audio/b1/`. Le texte de la bande-son est conservé à part, sous
la clé `transcription`, et n'est **jamais** affiché avant l'exercice : c'est un
contrôle après écoute, pas un substitut à l'écoute. Aucun texte n'est présenté
comme un audio (Partie 9).

Le Sprechen propose des **modèles traduits** — l'apprenant lit, répète, imite —
et non une correction automatique que nous ne pouvons pas garantir.
"""

COMPETENCES = {
    "m01": {

        # ===================================================================
        # LESEN — lire
        # ===================================================================
        "lesen": [{
            "cle": "m01-lesen-01",
            "titre_de": "Ein neues Leben in Leipzig",
            "titre_fr": "Une nouvelle vie à Leipzig",
            "niveau": "B1",
            "minutes": 12,
            "consigne_fr": (
                "Lisez le texte, puis répondez aux questions. Ne cherchez pas "
                "chaque mot inconnu : l'examen B1 demande de comprendre "
                "l'essentiel et de repérer les informations demandées."
            ),
            "texte": [
                {"titre": "Ein neues Leben in Leipzig",
                 "paragraphes": [
                     "Als Ravaka vor drei Jahren nach Leipzig kam, sprach sie "
                     "kaum Deutsch. Sie hatte in Antananarivo Informatik "
                     "studiert, aber in Deutschland wurde ihr Abschluss nicht "
                     "sofort anerkannt. „Am Anfang war das sehr frustrierend“, "
                     "erzählt sie. „Ich hatte einen Master, aber ich konnte "
                     "nicht einmal ein Vorstellungsgespräch führen.“",

                     "Also begann sie, jeden Morgen zwei Stunden Deutsch zu "
                     "lernen. „Ich habe mir ein klares Ziel gesetzt: B2 in "
                     "einem Jahr.“ Neben dem Sprachkurs arbeitete sie in einem "
                     "Café. „Die Arbeit war hart, aber sie hat mir geholfen. "
                     "Man lernt eine Sprache nicht nur im Klassenzimmer.“",

                     "Nach acht Monaten bestand Ravaka die B1-Prüfung, ein "
                     "halbes Jahr später die B2-Prüfung. Danach ließ sie ihren "
                     "Abschluss anerkennen — ein Verfahren, das fast ein Jahr "
                     "dauerte und viele Dokumente verlangte. „Wenn ich das "
                     "gewusst hätte, hätte ich früher angefangen“, sagt sie "
                     "heute.",

                     "Inzwischen arbeitet sie bei einer Softwarefirma in "
                     "Leipzig. Sie entwickelt Anwendungen für Krankenhäuser. "
                     "„Ich habe große Pläne“, sagt sie. „In zwei Jahren möchte "
                     "ich ein Team leiten. Und irgendwann möchte ich "
                     "Studierenden aus Madagaskar helfen, die denselben Weg "
                     "gehen.“",
                 ]},
            ],
            "vocabulaire_aide": [
                ["anerkennen", "reconnaître (un diplôme)"],
                ["das Vorstellungsgespräch", "l'entretien d'embauche"],
                ["das Verfahren", "la procédure"],
                ["verlangen", "exiger, demander"],
                ["leiten", "diriger"],
            ],
            "questions": [
                {"q": "Ravaka hat in Deutschland Informatik studiert.",
                 "type": "vrai_faux", "bonne": False,
                 "explication": "FAUX. Elle a étudié à Antananarivo ; en "
                                "Allemagne, son diplôme n'a d'abord pas été "
                                "reconnu (« wurde ihr Abschluss nicht sofort "
                                "anerkannt »)."},
                {"q": "Warum war der Anfang für Ravaka schwierig ?",
                 "type": "qcm",
                 "choix": ["Weil sie keine Arbeit fand.",
                           "Weil sie kaum Deutsch sprach.",
                           "Weil ihr Diplom nicht anerkannt wurde und sie "
                           "deshalb nicht arbeiten konnte."],
                 "bonne": 2,
                 "explication": "Le texte dit deux choses : elle parlait à "
                                "peine allemand ET son diplôme n'était pas "
                                "reconnu. La réponse 3 réunit les deux "
                                "obstacles, ce qui correspond au paragraphe 1."},
                {"q": "Quel objectif Ravaka s'est-elle fixé au début ?",
                 "type": "qcm",
                 "choix": ["B1 en un an.", "B2 en un an.", "B2 en deux ans."],
                 "bonne": 1,
                 "explication": "Elle a dit : « Ich habe mir ein klares Ziel "
                                "gesetzt: B2 in einem Jahr. »"},
                {"q": "Quel rôle Ravaka attribue-t-elle à son travail au café ?",
                 "type": "qcm",
                 "choix": ["Il lui a surtout rapporté de l'argent.",
                           "Il l'a aidée à apprendre la langue au quotidien.",
                           "Il lui a permis de rencontrer son futur employeur."],
                 "bonne": 1,
                 "explication": "« Die Arbeit war hart, aber sie hat mir "
                                "geholfen. Man lernt eine Sprache nicht nur im "
                                "Klassenzimmer. » Le travail complétait le "
                                "cours."},
                {"q": "Combien de temps a duré la reconnaissance de son "
                      "diplôme ?",
                 "type": "qcm",
                 "choix": ["Environ six mois.", "Presque un an.",
                           "Trois ans."],
                 "bonne": 1,
                 "explication": "« ein Verfahren, das fast ein Jahr dauerte » — "
                                "presque un an."},
                {"q": "Quel regret Ravaka exprime-t-elle ?",
                 "type": "qcm",
                 "choix": ["Elle aurait dû commencer la procédure plus tôt.",
                           "Elle aurait dû rester à Madagascar.",
                           "Elle aurait dû étudier autre chose."],
                 "bonne": 0,
                 "explication": "« Wenn ich das gewusst hätte, hätte ich "
                                "früher angefangen. » — condition irréelle au "
                                "passé : elle aurait commencé plus tôt. C'est "
                                "un avant-goût du Konjunktiv II du module 4."},
                {"q": "Ravaka veut aujourd'hui aider des étudiants malgaches.",
                 "type": "vrai_faux", "bonne": True,
                 "explication": "VRAI. « irgendwann möchte ich Studierenden "
                                "aus Madagaskar helfen, die denselben Weg "
                                "gehen. »"},
            ],
        }],

        # ===================================================================
        # HÖREN — écouter (vrais fichiers audio)
        # ===================================================================
        "hoeren": [{
            "cle": "m01-hoeren-01",
            "titre_de": "Der Anruf aus Berlin",
            "titre_fr": "L'appel de Berlin",
            "niveau": "B1",
            "minutes": 10,
            "audio": "audio/b1/m01-hoeren-01.mp3",
            "duree_secondes": 66,
            "consigne_fr": (
                "Écoutez l'enregistrement **deux fois** avant de répondre. La "
                "première écoute sert à comprendre la situation ; la deuxième, "
                "à relever les détails. La transcription reste fermée jusqu'à "
                "ce que vous ayez répondu."
            ),
            "transcription": [
                ["Sprecherin", "Sie hören ein Telefongespräch aus dem Kurs "
                               "„Deutsch für den Beruf“."],
                ["Naina", "Hallo Tobias, hier ist Naina. Störe ich dich gerade?"],
                ["Tobias", "Nein, überhaupt nicht. Ich sitze nur am Küchentisch "
                           "und sortiere Papiere. Was gibt es?"],
                ["Naina", "Ich wollte dich fragen: Hast du am Samstag Zeit? "
                           "Wir wollen im Kurs ein Video drehen."],
                ["Tobias", "Am Samstag? Moment... Ich habe vor, am Vormittag "
                           "meine Mutter vom Bahnhof abzuholen. Aber ab zwei "
                           "Uhr bin ich frei."],
                ["Naina", "Perfekt. Wir treffen uns um zwei am Eingang der "
                          "Bibliothek."],
                ["Tobias", "Gut. Und was machen wir genau?"],
                ["Naina", "Wir interviewen Leute auf der Straße: „Was möchtest "
                          "du in fünf Jahren machen?“ Die Antworten schneiden "
                          "wir zusammen."],
                ["Tobias", "Das klingt spannend. Aber mein Deutsch ist noch "
                           "nicht so gut für ein Interview."],
                ["Naina", "Das ist kein Problem. Falls du eine Frage nicht "
                          "verstehst, sag einfach: „Können Sie das bitte "
                          "wiederholen?“ Das machen alle so."],
                ["Tobias", "Na gut. Und wann ist das Video fertig?"],
                ["Naina", "Ich hoffe, dass wir am Sonntag schneiden können. "
                          "Am Montag zeigen wir es dann im Kurs."],
                ["Tobias", "Einverstanden. Bis Samstag!"],
                ["Sprecherin", "Ende des Gesprächs."],
            ],
            "questions": [
                {"q": "Quel est le sujet de l'appel ?",
                 "type": "qcm",
                 "choix": ["Un cours à rattraper.",
                           "Un projet de vidéo pour le cours.",
                           "Un déménagement."],
                 "bonne": 1,
                 "explication": "Naina demande si Tobias a du temps samedi "
                                "pour tourner une vidéo de classe."},
                {"q": "Quel est le programme de Tobias le samedi matin ?",
                 "type": "qcm",
                 "choix": ["Il travaille.", "Il cherche sa mère à la gare.",
                           "Il dort longtemps."],
                 "bonne": 1,
                 "explication": "« Ich habe vor, am Vormittag meine Mutter vom "
                                "Bahnhof abzuholen. » — vorhaben + zu : c'est "
                                "exactement le schéma de la leçon 2."},
                {"q": "À quelle heure se retrouvent-ils ?",
                 "type": "qcm",
                 "choix": ["À quatorze heures.", "À midi.", "À seize heures."],
                 "bonne": 0,
                 "explication": "« ab zwei Uhr bin ich frei » puis « um zwei am "
                                "Eingang der Bibliothek » — deux heures."},
                {"q": "Quelle question posent-ils aux passants ?",
                 "type": "qcm",
                 "choix": ["« Wo wohnen Sie? »",
                           "« Was möchtest du in fünf Jahren machen? »",
                           "« Wie lernen Sie Deutsch? »"],
                 "bonne": 1,
                 "explication": "C'est la question du projet : ce que tu veux "
                                "faire dans cinq ans — futur et volonté."},
                {"q": "Quelle inquiétude Tobias exprime-t-il ?",
                 "type": "qcm",
                 "choix": ["Il craint de ne pas trouver la bibliothèque.",
                           "Il trouve son allemand encore insuffisant.",
                           "Il n'aime pas les caméras."],
                 "bonne": 1,
                 "explication": "« mein Deutsch ist noch nicht so gut für ein "
                                "Interview »."},
                {"q": "Quel conseil Naina lui donne-t-elle ?",
                 "type": "qcm",
                 "choix": ["Apprendre ses questions par cœur.",
                           "Demander poliment de répéter.",
                           "Répondre en anglais."],
                 "bonne": 1,
                 "explication": "« Können Sie das bitte wiederholen? » — une "
                                "phrase de survie à retenir littéralement."},
                {"q": "Quand le montage est-il prévu ?",
                 "type": "qcm",
                 "choix": ["Dimanche.", "Samedi soir.", "Lundi matin."],
                 "bonne": 0,
                 "explication": "« Ich hoffe, dass wir am Sonntag schneiden "
                                "können. » Le lundi, c'est la projection."},
            ],
        }],

        # ===================================================================
        # SCHREIBEN — écrire
        # ===================================================================
        "schreiben": [{
            "cle": "m01-schreiben-01",
            "titre_de": "Meine Pläne für das nächste Jahr",
            "titre_fr": "Mes projets pour l'année prochaine",
            "niveau": "B1",
            "minutes": 30,
            "longueur": "80 à 100 mots",
            "consigne_fr": (
                "Écrivez un texte de 80 à 100 mots sur vos projets pour "
                "l'année prochaine. Employez **au moins trois fois** le futur "
                "I (werden + infinitif) et **une fois** um … zu."
            ),
            "points_obligatoires": [
                "Un projet professionnel ou scolaire.",
                "Un projet personnel.",
                "Ce que vous ferez pour y arriver (um … zu).",
                "Un doute ou une condition (wenn, vielleicht).",
            ],
            "modele_de": [
                "Nächstes Jahr wird für mich ein wichtiges Jahr. Zuerst werde "
                "ich die B1-Prüfung machen, wahrscheinlich im März. Danach "
                "möchte ich eine Ausbildung im Tourismus beginnen. Um das zu "
                "schaffen, werde ich jeden Tag eine Stunde Vokabeln lernen und "
                "am Wochenende einen Sprachkurs besuchen. Privat habe ich "
                "einen anderen Plan: Ich werde mehr Zeit mit meiner Familie "
                "verbringen, denn ich arbeite zurzeit zu viel. Vielleicht "
                "werde ich auch mit dem Sport anfangen — aber ehrlich gesagt "
                "sage ich das jedes Jahr.",
            ],
            "modele_fr": [
                "L'année prochaine sera une année importante pour moi. "
                "D'abord, je passerai l'examen B1, probablement en mars. "
                "Ensuite, je voudrais commencer une formation dans le "
                "tourisme. Pour y arriver, je réviserai le vocabulaire une "
                "heure par jour et je suivrai un cours de langue le week-end. "
                "Sur le plan privé, j'ai un autre plan : je passerai plus de "
                "temps avec ma famille, car en ce moment je travaille trop. "
                "Peut-être que je commencerai aussi le sport — mais "
                "franchement, je dis ça chaque année.",
            ],
            "grille": [
                {"critere": "Grammaire", "points": 5,
                 "attendu": "werden correctement conjugué, infinitif en fin de "
                            "phrase, um … zu bien formé, un wenn ou falls "
                            "correct."},
                {"critere": "Vocabulaire", "points": 5,
                 "attendu": "Vocabulaire des projets : vorhaben, planen, sich "
                            "vornehmen, das Ziel, erreichen. Pas de mot "
                            "français dans le texte."},
                {"critere": "Construction", "points": 5,
                 "attendu": "Verbe en position 2, virgules devant les "
                            "subordonnées, pas de phrase sans verbe."},
                {"critere": "Cohérence", "points": 5,
                 "attendu": "Trois idées distinctes reliées par des "
                            "connecteurs : zuerst, danach, außerdem, deshalb."},
            ],
            "barreme_fr": (
                "20 points. La réussite est fixée à **12/20**. Un texte "
                "compréhensible avec des fautes de grammaire reste préférable "
                "à un texte court et parfait : la longueur demandée compte."
            ),
        }],

        # ===================================================================
        # SPRECHEN — parler
        # ===================================================================
        "sprechen": [{
            "cle": "m01-sprechen-01",
            "titre_de": "Über die Zukunft sprechen",
            "titre_fr": "Parler de l'avenir",
            "niveau": "B1",
            "minutes": 15,
            "consigne_fr": (
                "Trois tâches orales, à faire **à voix haute**. Lisez le "
                "modèle, écoutez-le, puis répétez en remplaçant les éléments "
                "soulignés par les vôtres. Enregistrez-vous si vous le pouvez : "
                "s'entendre est le meilleur des professeurs."
            ),
            "taches": [
                {
                    "titre": "Teil 1 — Sich vorstellen und Pläne nennen",
                    "consigne_fr": (
                        "Présentez-vous en 60 à 90 secondes : qui vous êtes, "
                        "ce que vous faites, et un projet précis."
                    ),
                    "modele_de": (
                        "Ich heiße Hery und komme aus Antananarivo. Ich "
                        "arbeite seit drei Jahren als Techniker. Nächstes Jahr "
                        "werde ich eine Ausbildung in Deutschland beginnen. "
                        "Um das zu schaffen, lerne ich jeden Tag Deutsch. Mein "
                        "Ziel ist die B1-Prüfung im Juni."
                    ),
                    "modele_fr": (
                        "Je m'appelle Hery et je viens d'Antananarivo. Je "
                        "travaille comme technicien depuis trois ans. L'année "
                        "prochaine, je commencerai une formation en Allemagne. "
                        "Pour y arriver, j'apprends l'allemand chaque jour. "
                        "Mon objectif est l'examen B1 en juin."
                    ),
                    "expressions": [
                        ["Ich heiße … und komme aus …", "Je m'appelle … et je viens de …"],
                        ["seit drei Jahren", "depuis trois ans"],
                        ["Nächstes Jahr werde ich …", "L'année prochaine, je …"],
                        ["Mein Ziel ist …", "Mon objectif est …"],
                    ],
                },
                {
                    "titre": "Teil 2 — Gemeinsam etwas planen",
                    "consigne_fr": (
                        "Avec un partenaire : organisez une sortie pour le "
                        "week-end prochain. Proposez, répondez, négociez, "
                        "concluez."
                    ),
                    "modele_de": (
                        "A: Was machen wir am Samstag?\n"
                        "B: Wir könnten in den Park gehen, wenn das Wetter "
                        "gut ist.\n"
                        "A: Gute Idee. Aber ich habe vor, am Vormittag "
                        "einzukaufen. Passt es dir um zwei?\n"
                        "B: Ja, das passt. Treffen wir uns am Eingang?\n"
                        "A: Einverstanden. Ich bringe etwas zu trinken mit.\n"
                        "B: Perfekt. Ich freue mich darauf!"
                    ),
                    "modele_fr": (
                        "A : Qu'est-ce qu'on fait samedi ?\n"
                        "B : On pourrait aller au parc si le temps est beau.\n"
                        "A : Bonne idée. Mais j'ai prévu de faire les courses "
                        "le matin. Ça te va à deux heures ?\n"
                        "B : Oui, ça va. On se retrouve à l'entrée ?\n"
                        "A : D'accord. J'apporte quelque chose à boire.\n"
                        "B : Parfait. J'ai hâte !"
                    ),
                    "expressions": [
                        ["Wir könnten …", "On pourrait …"],
                        ["Wenn das Wetter gut ist, …", "Si le temps est beau, …"],
                        ["Passt es dir um …?", "Ça te va à … ?"],
                        ["Ich freue mich darauf.", "J'ai hâte / je m'en réjouis."],
                    ],
                },
                {
                    "titre": "Teil 3 — Ein Bild beschreiben und Vermutungen äußern",
                    "consigne_fr": (
                        "Décrivez une photo de votre choix et faites trois "
                        "suppositions sur la situation. C'est l'exercice où le "
                        "futur et le Konjunktiv II se rencontrent."
                    ),
                    "modele_de": (
                        "Auf dem Bild sehe ich eine Frau am Fenster. Sie "
                        "schaut auf die Straße. Vielleicht wartet sie auf "
                        "jemanden. Es sieht so aus, als ob sie müde wäre. Sie "
                        "wird wahrscheinlich bald zur Arbeit gehen, denn sie "
                        "trägt schon ihren Mantel."
                    ),
                    "modele_fr": (
                        "Sur la photo, je vois une femme à la fenêtre. Elle "
                        "regarde la rue. Peut-être qu'elle attend quelqu'un. "
                        "On dirait qu'elle est fatiguée. Elle va "
                        "probablement bientôt aller au travail, car elle porte "
                        "déjà son manteau."
                    ),
                    "expressions": [
                        ["Auf dem Bild sehe ich …", "Sur l'image, je vois …"],
                        ["Vielleicht / Wahrscheinlich", "Peut-être / probablement"],
                        ["Es sieht so aus, als ob …", "On dirait que …"],
                        ["Sie wird … , denn …", "Elle va … , car …"],
                    ],
                },
            ],
            "critere_auto_evaluation": [
                "J'ai parlé au moins 45 secondes sans m'arrêter.",
                "J'ai employé werden + infinitif au moins deux fois.",
                "J'ai employé une formule de politesse ou de proposition.",
                "J'ai relié mes phrases avec weil, wenn ou denn.",
                "J'ai corrigé moi-même au moins une hésitation.",
            ],
        }],
    },
}
