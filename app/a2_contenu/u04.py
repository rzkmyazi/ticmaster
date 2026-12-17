# -*- coding: utf-8 -*-
"""Unité 4 — SCHULE (L'école).

Thème du manuel : l'école et le système scolaire.
Objectifs : parler de l'école en Allemagne et dans son pays d'origine ·
comprendre des informations scolaires · poser des questions · parler de son
passé scolaire · comprendre une communication destinée aux parents · décrire
des expériences scolaires.

Grammaire du sommaire : Nebensätze mit wenn · Modalverben im Präteritum.

**Contenu original.**
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "u04"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Das Schulsystem in Deutschland",
        titre_fr="Le système scolaire en Allemagne",
        objectifs=[
            "Nommer les types d'école et les matières.",
            "Comparer le système allemand et celui de son pays.",
            "Employer le Nebensatz mit wenn.",
        ],
        intro=(
            "En Allemagne, l'école est organisée par Land, et les parcours "
            "diffèrent de la France ou de Madagascar. Pour en parler, il faut "
            "connaître les mots clés et savoir dire « quand j'étais enfant, … » "
            "ou « si l'on veut, … » : c'est le rôle de **wenn**."
        ),
        grammaire=[
            grammaire(
                titre="1. Le Nebensatz mit wenn : quand et si",
                texte=(
                    "**wenn** introduit une proposition de temps ou de condition. "
                    "Le verbe conjugué est **à la fin** : **Wenn ich in der "
                    "Schule bin, lerne ich Deutsch.** (quand je suis à l'école, "
                    "j'apprends l'allemand).\n\n"
                    "« Wenn » se distingue de « als » : **als** pour une action "
                    "unique dans le passé (**Als ich ein Kind war, …**), **wenn** "
                    "pour une habitude ou une répétition (**Wenn ich ein Kind "
                    "war, …**, à l'imparfait) ou une condition."
                ),
                tableau={
                    "entetes": ["Mot", "Emploi", "Exemple"],
                    "lignes": [
                        ["wenn", "habitude, condition",
                         "Wenn ich Zeit habe, lerne ich."],
                        ["als", "action unique passée",
                         "Als ich ein Kind war, wohnte ich in …"],
                        ["wann", "question (temps)",
                         "Wann beginnt die Schule?"],
                    ],
                },
                exemples=[
                    ["Wenn ich in der Schule bin, habe ich viele Fächer.",
                     "Quand je suis à l'école, j'ai beaucoup de matières.",
                     "wenn + verbe à la fin"],
                    ["Wenn du möchtest, können wir zusammen lernen.",
                     "Si tu veux, nous pouvons apprendre ensemble.", "condition"],
                    ["Als ich in Madagaskar war, ging ich in eine kleine Schule.",
                     "Quand j'étais à Madagascar, j'allais dans une petite école.",
                     "als + action unique"],
                    ["Wenn es regnet, bleiben wir zu Hause.",
                     "Quand il pleut, nous restons à la maison.", "habitude"],
                    ["Wann hast du Deutsch gelernt?",
                     "Quand as-tu appris l'allemand ?", "question en wann"],
                ],
                erreurs=[
                    ["Wenn ich ein Kind war, habe ich in einer kleinen Schule gegangen.",
                     "Als ich ein Kind war, ging ich in eine kleine Schule.",
                     "pour une action passée unique : als."],
                    ["Wann du kommst, lerne ich.",
                     "Wenn du kommst, lerne ich.",
                     "condition/habitude : wenn, pas wann."],
                ],
                comparaison=(
                    "En français, « quand » couvre les deux emplois. L'allemand "
                    "distingue wenn (condition/répétition) et als (passé unique)."
                ),
                conseil="Passé unique → als ; condition ou habitude → wenn.",
            ),
            grammaire(
                titre="2. Le vocabulaire de l'école",
                texte=(
                    "Les types d'école : **die Grundschule** (école primaire), "
                    "**die Realschule**, **das Gymnasium** (lycée), **die "
                    "Gesamtschule** (école polyvalente), **die Berufsschule** "
                    "(école professionnelle), **die Universität**. Les matières : "
                    "**das Fach** (la matière), **Mathematik**, **Deutsch**, "
                    "**Englisch**, **Geschichte**, **Biologie**, **Sport**."
                ),
                tableau={
                    "entetes": ["Allemand", "Français"],
                    "lignes": [
                        ["die Grundschule", "l'école primaire"],
                        ["die Realschule", "le collège (filère)"],
                        ["das Gymnasium", "le lycée"],
                        ["die Gesamtschule", "l'école polyvalente"],
                        ["die Berufsschule", "l'école professionnelle"],
                        ["die Universität", "l'université"],
                        ["das Fach", "la matière"],
                        ["die Schulnote", "la note"],
                    ],
                },
                exemples=[
                    ["In Deutschland geht man zuerst auf die Grundschule.",
                     "En Allemagne, on va d'abord à l'école primaire.", "Grundschule"],
                    ["Mein Lieblingsfach ist Mathematik.",
                     "Ma matière préférée est les maths.", "das Fach"],
                    ["Er geht aufs Gymnasium.", "Il va au lycée.", "aufs = auf das"],
                    ["Sie lernt an der Berufsschule.",
                     "Elle apprend à l'école professionnelle.", "Berufsschule"],
                    ["Wir haben acht Fächer.", "Nous avons huit matières.", "Fächer"],
                ],
                erreurs=[
                    ["Ich gehe in das Gymnasium.", "Ich gehe aufs Gymnasium.",
                     "pour les écoles, on dit « auf » : aufs Gymnasium."],
                ],
                conseil="Apprenez les paires : Grundschule/Realschule/Gymnasium.",
            ),
        ],
        vocabulaire=[
            mot("die Schule (die Schulen)", "l'école", "Die Schule ist groß.",
                "L'école est grande."),
            mot("die Grundschule (die Grundschulen)", "l'école primaire",
                "Ich ging auf die Grundschule.", "J'allais à l'école primaire."),
            mot("das Gymnasium (die Gymnasien)", "le lycée", "Er geht aufs Gymnasium.",
                "Il va au lycée."),
            mot("die Realschule (die Realschulen)", "le collège",
                "Sie geht auf die Realschule.", "Elle va au collège."),
            mot("die Berufsschule (die Berufsschulen)", "l'école professionnelle",
                "Er lernt an der Berufsschule.", "Il apprend à l'école professionnelle."),
            mot("die Universität (die Universitäten)", "l'université",
                "Sie studiert an der Universität.", "Elle étudie à l'université."),
            mot("das Fach (die Fächer)", "la matière", "Mein Fach ist Deutsch.",
                "Ma matière est l'allemand."),
            mot("die Note (die Noten)", "la note", "Die Note ist gut.", "La note est bonne."),
            mot("das Zeugnis (die Zeugnisse)", "le bulletin", "Das Zeugnis ist am Freitag.",
                "Le bulletin est vendredi."),
            mot("die Prüfung (die Prüfungen)", "l'examen", "Die Prüfung war leicht.",
                "L'examen était facile."),
            mot("der Lehrer / die Lehrerin", "le professeur", "Der Lehrer ist streng.",
                "Le professeur est sévère."),
            mot("der Schüler / die Schülerin", "l'élève", "Der Schüler liest.",
                "L'élève lit."),
            mot("lernen", "apprendre", "Ich lerne viel.", "J'apprends beaucoup."),
            mot("wiederholen", "répéter", "Wiederhole das!", "Répète ça !"),
            mot("verstehen", "comprendre", "Ich verstehe die Frage.",
                "Je comprends la question."),
            mot("fragen", "demander", "Ich frage den Lehrer.", "Je demande au professeur."),
        ],
        dialogues=[
            dialogue(
                titre="Schulsysteme im Vergleich",
                presentation="Amina et Jonas comparent leurs écoles.",
                situation="Cours d'allemand, échange interculturel.",
                lignes=[
                    ("Herr Braun", "Erzählt mir von eurer Schule in eurem Heimatland.",
                     "Parlez-moi de votre école dans votre pays."),
                    ("Amina", "In Madagaskar ging ich in eine kleine Schule. Wir hatten zwölf Fächer.",
                     "À Madagascar, j'allais dans une petite école. Nous avions douze matières."),
                    ("Jonas", "In der Türkei war die Schule groß, und wir hatten viele Prüfungen.",
                     "En Turquie, l'école était grande et nous avions beaucoup d'examens."),
                    ("Herr Braun", "Und wie ist das deutsche System?",
                     "Et comment est le système allemand ?"),
                    ("Amina", "Hier geht man zuerst auf die Grundschule, dann auf die Realschule oder aufs Gymnasium.",
                     "Ici on va d'abord à l'école primaire, puis au collège ou au lycée."),
                    ("Jonas", "Ich finde, das ist gut, weil man selbst wählen kann.",
                     "Je trouve que c'est bien, parce qu'on peut choisir soi-même."),
                    ("Herr Braun", "Sehr gut. Danke für den Vergleich.",
                     "Très bien. Merci pour la comparaison."),
                ],
                explications=[
                    {"expression": "im Vergleich", "sens": "en comparaison",
                     "note": "pour comparer."},
                    {"expression": "man selbst wählen", "sens": "choisir soi-même",
                     "note": "man = on."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux après i, e.",
                     "exemples": ["ich", "Realschule", "wählen"]},
                ],
            ),
            dialogue(
                titre="Ein Elterngespräch",
                presentation="Une mère parle avec le professeur de sa fille.",
                situation="À l'école, en fin de journée.",
                lignes=[
                    ("Frau Keller", "Guten Tag, Herr Braun. Wie geht es meiner Tochter?",
                     "Bonjour, Herr Braun. Comment va ma fille ?"),
                    ("Herr Braun", "Sie ist fleißig und hat gute Noten.",
                     "Elle est travailleuse et a de bonnes notes."),
                    ("Frau Keller", "Das freut mich. Was kann sie noch verbessern?",
                     "Ça me fait plaisir. Que peut-elle encore améliorer ?"),
                    ("Herr Braun", "Wenn sie mehr liest, wird ihr Deutsch besser.",
                     "Si elle lit plus, son allemand s'améliorera."),
                    ("Frau Keller", "Verstehe. Wir lesen zu Hause oft.",
                     "Je comprends. Nous lisons souvent à la maison."),
                    ("Herr Braun", "Das ist sehr gut. Vielen Dank!",
                     "C'est très bien. Merci beaucoup !"),
                ],
                explications=[
                    {"expression": "Wie geht es meiner Tochter?",
                     "sens": "comment va ma fille ?",
                     "note": "datif : meiner Tochter."},
                    {"expression": "Das freut mich.", "sens": "ça me fait plaisir",
                     "note": "réponse polie."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["meiner", "Zeit", "Reihen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ä", "explication": "« è » ouvert.", "exemples": ["Mädchen", "wählen", "Grundschule"]},
        ],
        erreurs=[
            ["Wenn ich ein Kind war, ging ich in die Schule.",
             "Als ich ein Kind war, ging ich in die Schule.",
             "passé unique → als."],
        ],
        resume=(
            "**wenn** pour la condition et l'habitude, **als** pour une action "
            "unique passée. Le verbe de la subordonnée est à la fin. Vocabulaire "
            "scolaire : Grundschule, Realschule, Gymnasium, Berufsschule, das "
            "Fach, die Note, das Zeugnis."
        ),
        essentiel=[
            "wenn : condition/habitude ; als : passé unique.",
            "Verbe à la fin de la subordonnée.",
            "Écoles : Grundschule, Realschule, Gymnasium, Berufsschule.",
            "Matières : das Fach, die Note, das Zeugnis.",
        ],
        expressions=[
            "Wenn ich Zeit habe, … — Quand j'ai le temps, …",
            "Als ich ein Kind war, … — Quand j'étais enfant, …",
            "Wie geht es meiner Tochter ? — Comment va ma fille ?",
            "Das freut mich. — Ça me fait plaisir.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Schulnoten und Zeugnis",
        titre_fr="Notes et bulletin",
        objectifs=[
            "Comprendre et donner des notes.",
            "Conjuguer les modaux au Präteritum.",
            "Parler de son passé scolaire.",
        ],
        intro=(
            "Les notes en Allemagne vont de 1 (très bien) à 6 (insuffisant). Pour "
            "raconter vos années d'école, il faut le prétérit des modaux : **ich "
            "musste**, **ich konnte**, **ich durfte**. C'est simple et régulier."
        ),
        grammaire=[
            grammaire(
                titre="1. Les modaux au Präteritum",
                texte=(
                    "Les six modaux forment leur prétérit avec un **-t** et sans "
                    "umlaut (sauf müssen → musste, dürfen → durfte) : **musste, "
                    "konnte, durfte, musste, sollte, wollte**. On les emploie pour "
                    "parler du passé : **Als ich in der Schule war, musste ich "
                    "viel lernen.**\n\n"
                    "Attention au sens : **müssen** exprime l'obligation, **sollen** "
                    "le conseil/devoir, **wollen** la volonté, **können** la "
                    "capacité, **dürfen** l'autorisation, **mögen** le goût."
                ),
                tableau={
                    "entetes": ["Modal (présent)", "Präteritum", "Exemple au passé"],
                    "lignes": [
                        ["müssen", "musste", "Ich musste viel lernen."],
                        ["können", "konnte", "Ich konnte gut rechnen."],
                        ["dürfen", "durfte", "Ich durfte früh nach Hause."],
                        ["sollen", "sollte", "Ich sollte mehr üben."],
                        ["wollen", "wollte", "Ich wollte Arzt werden."],
                        ["mögen", "mochte", "Ich mochte Sport."],
                    ],
                },
                exemples=[
                    ["Als ich in der Schule war, musste ich jeden Tag lernen.",
                     "Quand j'étais à l'école, je devais apprendre tous les jours.",
                     "musste, obligation"],
                    ["Ich konnte nicht gut schreiben.",
                     "Je ne savais pas bien écrire.", "konnte, capacité"],
                    ["Meine Mutter sagte, ich sollte mehr lesen.",
                     "Ma mère disait que je devrais lire plus.", "sollte, conseil"],
                    ["Ich durfte am Wochenende spielen.",
                     "J'avais le droit de jouer le week-end.", "durfte, autorisation"],
                    ["Er wollte Lehrer werden.",
                     "Il voulait devenir professeur.", "wollte, volonté"],
                ],
                erreurs=[
                    ["Ich muss viel gelernt.", "Ich musste viel lernen.",
                     "au prétérit, on utilise musste + infinitif, pas « gelernt »."],
                    ["Ich kannte nicht.", "Ich konnte nicht.",
                     "pour une capacité au passé : konnte."],
                ],
                comparaison=(
                    "En français, « je devais » recouvre müssen et sollen. En "
                    "allemand, le prétérit distingue : ich musste (obligation "
                    "externe), ich sollte (conseil)."
                ),
                conseil="Retenez la série : musste, konnte, durfte, sollte, wollte, mochte.",
            ),
            grammaire(
                titre="2. Les notes et le bulletin",
                texte=(
                    "En Allemagne : **1 = sehr gut**, **2 = gut**, **3 = "
                    "befriedigend**, **4 = ausreichend**, **5 = mangelhaft**, "
                    "**6 = ungenügend**. On dit **eine gute Note bekommen**, "
                    "**ein gutes Zeugnis haben**. Pour commenter : **Das ist eine "
                    "gute Note.**, **Du kannst das besser.**"
                ),
                tableau={
                    "entetes": ["Note", "Sens", "Exemple"],
                    "lignes": [
                        ["1", "sehr gut", "Er hat eine Eins in Mathematik."],
                        ["2", "gut", "Sie hat eine Zwei in Deutsch."],
                        ["3", "befriedigend", "Das ist eine Drei."],
                        ["4", "ausreichend", "Vier ist gerade noch gut."],
                        ["5", "mangelhaft", "Fünf ist nicht gut."],
                    ],
                },
                exemples=[
                    ["Ich habe eine gute Note in Mathematik bekommen.",
                     "J'ai eu une bonne note en maths.", "Note bekommen"],
                    ["Mein Zeugnis war gut.", "Mon bulletin était bon.", "Zeugnis"],
                    ["In welchem Fach hast du eine Eins?",
                     "Dans quelle matière as-tu un 1 ?", "question"],
                    ["Die Note war nicht so gut.", "La note n'était pas si bonne.", "commentaire"],
                    ["Er hat eine Sechs in Sport.", "Il a un 6 en sport.", "ungenügend"],
                ],
                erreurs=[
                    ["Ich habe eine gute Note gemacht.", "Ich habe eine gute Note bekommen.",
                     "on reçoit une note : bekommen, pas machen."],
                ],
                conseil="1 = sehr gut, 6 = ungenügend. Retenez l'échelle, pas le raisonnement français.",
            ),
        ],
        vocabulaire=[
            mot("die Note (die Noten)", "la note", "Die Note ist gut.", "La note est bonne."),
            mot("das Zeugnis (die Zeugnisse)", "le bulletin", "Das Zeugnis ist da.",
                "Le bulletin est arrivé."),
            mot("die Eins", "le 1 (note)", "Er hat eine Eins.", "Il a un 1."),
            mot("die Sechs", "le 6 (note)", "Sie hat eine Sechs.", "Elle a un 6."),
            mot("der Test (die Tests)", "le test", "Der Test war leicht.", "Le test était facile."),
            mot("die Klausur (die Klausuren)", "l'examen écrit", "Die Klausur ist morgen.",
                "L'examen écrit est demain."),
            mot("die Hausaufgabe (die Hausaufgaben)", "le devoir à la maison",
                "Ich mache die Hausaufgaben.", "Je fais mes devoirs."),
            mot("die Prüfung (die Prüfungen)", "l'examen", "Die Prüfung dauert zwei Stunden.",
                "L'examen dure deux heures."),
            mot("das Abitur", "le baccalauréat", "Er macht das Abitur.", "Il passe le bac."),
            mot("bestehen", "réussir (un examen)", "Ich bestehe die Prüfung.",
                "Je réussis l'examen."),
            mot("durchfallen", "rater (un examen)", "Er ist durchgefallen.", "Il a raté."),
            mot("die Klasse (die Klassen)", "la classe", "Die Klasse ist groß.",
                "La classe est grande."),
            mot("der Stundenplan (die Stundenpläne)", "l'emploi du temps",
                "Der Stundenplan ist neu.", "L'emploi du temps est nouveau."),
            mot("die Pause (die Pausen)", "la récréation", "In der Pause spielen wir.",
                "À la récré, nous jouons."),
            mot("das Lehrbuch (die Lehrbücher)", "le manuel", "Das Lehrbuch ist schwer.",
                "Le manuel est lourd."),
        ],
        dialogues=[
            dialogue(
                titre="Über Noten sprechen",
                presentation="Deux élèves comparent leurs bulletins.",
                situation="Cour de récréation, lundi.",
                lignes=[
                    ("Jonas", "Was hast du in Mathematik?",
                     "As-tu eu quelle note en maths ?"),
                    ("Amina", "Ich habe eine Zwei. Und du?",
                     "J'ai eu un 2. Et toi ?"),
                    ("Jonas", "Ich habe eine Drei. In Deutsch habe ich eine Eins.",
                     "J'ai eu un 3. En allemand, j'ai eu un 1."),
                    ("Amina", "Das ist super! Ich hatte Angst vor Deutsch.",
                     "C'est super ! J'avais peur de l'allemand."),
                    ("Jonas", "Als ich angefangen habe, konnte ich kaum sprechen.",
                     "Quand j'ai commencé, je savais à peine parler."),
                    ("Amina", "Ich sollte mehr lesen, sagt meine Lehrerin.",
                     "Ma professeure dit que je devrais lire plus."),
                    ("Jonas", "Das hilft wirklich. Viel Erfolg!",
                     "Ça aide vraiment. Bonne réussite !"),
                ],
                explications=[
                    {"expression": "Ich hatte Angst vor Deutsch.",
                     "sens": "j'avais peur de l'allemand",
                     "note": "Angst haben vor + datif."},
                    {"expression": "Ich sollte mehr lesen",
                     "sens": "je devrais lire plus",
                     "note": "sollte, conseil au prétérit."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts ».", "exemples": ["Zwei", "Zeugnis", "gutes"]},
                ],
            ),
            dialogue(
                titre="Der Elternabend",
                presentation="Une lettre de l'école aux parents, lue par Amina.",
                situation="À la maison, le soir.",
                lignes=[
                    ("Amina", "Mama, die Schule schreibt einen Brief an die Eltern.",
                     "Maman, l'école écrit une lettre aux parents."),
                    ("Frau Keller", "Was steht da?", "Que dit-il ?"),
                    ("Amina", "Am Donnerstag ist Elternabend. Wir sprechen über die Noten und das Zeugnis.",
                     "Jeudi, il y a la réunion des parents. Nous parlons des notes et du bulletin."),
                    ("Frau Keller", "Müssen wir kommen?", "Devons-nous venir ?"),
                    ("Amina", "Ja, du solltest kommen, weil ich dir das Zeugnis zeigen will.",
                     "Oui, tu devrais venir, parce que je veux te montrer le bulletin."),
                    ("Frau Keller", "Gut, ich komme gern.", "Bien, je viens volontiers."),
                ],
                explications=[
                    {"expression": "Was steht da?", "sens": "que dit-il ?",
                     "note": "stehen dans un texte."},
                    {"expression": "Elternabend", "sens": "réunion des parents",
                     "note": "composé : Eltern + Abend."},
                ],
                prononciation=[
                    {"son": "mm", "explication": "« m » long.", "exemples": ["kommen", "Mama", "immer"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ö", "explication": "eu fermé.", "exemples": ["möchte", "schön", "können"]},
        ],
        erreurs=[
            ["Ich musst viel lernen.", "Ich musste viel lernen.", "prétérit : musste."],
            ["Ich habe eine gute Note gemacht.", "Ich habe eine gute Note bekommen.",
             "bekommen, pas machen."],
        ],
        resume=(
            "Modaux au prétérit : musste, konnte, durfte, sollte, wollte, mochte. "
            "Notes allemandes : 1 = sehr gut, 6 = ungenügend. **bekommen** une "
            "note, **bestehen** un examen, **durchfallen** rater."
        ),
        essentiel=[
            "Präteritum des modaux : musste, konnte, durfte, sollte, wollte.",
            "Notes : 1 sehr gut … 6 ungenügend.",
            "Note bekommen, Zeugnis haben, Prüfung bestehen.",
            "Vocabulaire : das Zeugnis, die Klausur, die Hausaufgabe.",
        ],
        expressions=[
            "Was hast du in … ? — Quelle note as-tu en … ?",
            "Ich habe eine Zwei. — J'ai eu un 2.",
            "Müssen wir kommen ? — Devons-nous venir ?",
            "Viel Erfolg! — Bonne réussite !",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Am Elternabend — Fragen und Informationen",
        titre_fr="À la réunion des parents — questions et informations",
        objectifs=[
            "Comprendre les informations destinées aux parents.",
            "Poser des questions simples.",
            "Décrire des expériences scolaires.",
        ],
        intro=(
            "Une lettre de l'école, une réunion de parents, une question à un "
            "enseignant : trois situations où il faut comprendre des informations "
            "et poser des questions. Cette leçon rassemble les tournures de "
            "question et le vocabulaire de la communication école-famille."
        ),
        grammaire=[
            grammaire(
                titre="1. Poser des questions simples",
                texte=(
                    "Trois types de questions : **oui/non** (verbe en tête : **"
                    "Kommen Sie?**), **W-questions** (**Wann beginnt der "
                    "Elternabend?**), et les questions avec **ob** (**Ich weiß "
                    "nicht, ob er kommt.**). Attention : **ob** introduit une "
                    "subordonnée, verbe à la fin."
                ),
                tableau={
                    "entetes": ["Type", "Exemple"],
                    "lignes": [
                        ["oui/non", "Kommen Sie zum Elternabend?"],
                        ["W-question", "Wann beginnt die Besprechung?"],
                        ["ob", "Ich frage mich, ob er kommen kann."],
                        ["question de choix", "Ist das im Saal A oder im Saal B?"],
                    ],
                },
                exemples=[
                    ["Wann ist der Elternabend?", "Quand est la réunion des parents ?",
                     "wann, temps"],
                    ["Wer spricht mit wem?", "Qui parle avec qui ?", "wer/wem"],
                    ["Ich weiß nicht, ob ich kommen kann.",
                     "Je ne sais pas si je peux venir.", "ob + verbe à la fin"],
                    ["Können Sie mir sagen, wo der Saal ist?",
                     "Pouvez-vous me dire où est la salle ?", "question indirecte"],
                    ["Ist das Zeugnis da oder nicht?",
                     "Le bulletin est-il arrivé ou non ?", "question de choix"],
                ],
                erreurs=[
                    ["Ich weiß nicht, ob ich kann kommen.",
                     "Ich weiß nicht, ob ich kommen kann.",
                     "ob + verbe à la fin."],
                    ["Wann der Elternabend ist?",
                     "Wann ist der Elternabend?",
                     "question directe : verbe en tête."],
                ],
                conseil="Question directe → verbe en tête ; question indirecte (ob, wann) → verbe à la fin.",
            ),
            grammaire(
                titre="2. Comprendre une lettre de l'école",
                texte=(
                    "Une lettre officielle contient des tournures simples : **Wir "
                    "laden Sie herzlich ein** (nous vous invitons cordialement), "
                    "**Bitte bringen Sie … mit** (apportez …), **Die Besprechung "
                    "findet … statt** (la réunion a lieu …), **Wir bitten um "
                    "Rückmeldung** (nous vous demandons de nous répondre)."
                ),
                tableau={
                    "entetes": ["Formule", "Sens"],
                    "lignes": [
                        ["Wir laden Sie herzlich ein", "nous vous invitons cordialement"],
                        ["Bitte bringen Sie … mit", "apportez …"],
                        ["Die Besprechung findet … statt", "la réunion a lieu …"],
                        ["Wir bitten um Rückmeldung", "merci de nous répondre"],
                    ],
                },
                exemples=[
                    ["Wir laden Sie zum Elternabend ein.",
                     "Nous vous invitons à la réunion des parents.", "invitation"],
                    ["Bitte bringen Sie das Zeugnis mit.",
                     "Apportez le bulletin.", "consigne"],
                    ["Die Besprechung findet um 18 Uhr im Saal 2 statt.",
                     "La réunion a lieu à 18 h dans la salle 2.", "lieu et heure"],
                    ["Wir bitten um Rückmeldung bis Freitag.",
                     "Merci de nous répondre avant vendredi.", "demande de réponse"],
                    ["Liebe Eltern,", "Chers parents,", "formule d'appel"],
                ],
                erreurs=[
                    ["Die Besprechung findet um 18 Uhr.", "Die Besprechung findet um 18 Uhr statt.",
                     "stattfinden est séparable : findet … statt."],
                ],
                conseil="Retenez les quatre formules : einladen, mitbringen, stattfinden, um Rückmeldung bitten.",
            ),
        ],
        vocabulaire=[
            mot("der Elternabend (die Elternabende)", "la réunion des parents",
                "Der Elternabend ist am Donnerstag.", "La réunion est jeudi."),
            mot("die Einladung (die Einladungen)", "l'invitation",
                "Die Einladung ist da.", "L'invitation est arrivée."),
            mot("der Brief (die Briefe)", "la lettre", "Der Brief ist wichtig.",
                "La lettre est importante."),
            mot("die Besprechung (die Besprechungen)", "la réunion, l'entretien",
                "Die Besprechung ist um 18 Uhr.", "La réunion est à 18 h."),
            mot("die Rückmeldung (die Rückmeldungen)", "la réponse",
                "Wir bitten um Rückmeldung.", "Nous demandons une réponse."),
            mot("der Saal (die Säle)", "la salle", "Der Saal ist groß.",
                "La salle est grande."),
            mot("der Direktor / die Direktorin", "le directeur / la directrice",
                "Der Direktor spricht.", "Le directeur parle."),
            mot("die Konferenz (die Konferenzen)", "le conseil des professeurs",
                "Die Konferenz tagt morgen.", "Le conseil siège demain."),
            mot("laden ein", "inviter", "Wir laden Sie ein.", "Nous vous invitons."),
            mot("stattfinden", "avoir lieu", "Wann findet es statt?", "Quand a-t-il lieu ?"),
            mot("mitbringen", "apporter", "Bringen Sie das Zeugnis mit.",
                "Apportez le bulletin."),
            mot("besprechen", "discuter", "Wir besprechen die Noten.", "Nous discutons des notes."),
            mot("zustimmen", "être d'accord", "Ich stimme zu.", "Je suis d'accord."),
            mot("verstehen", "comprendre", "Ich verstehe den Brief.", "Je comprends la lettre."),
        ],
        dialogues=[
            dialogue(
                titre="Eine Einladung der Schule",
                presentation="Amina lit la lettre de l'école à sa mère.",
                situation="À la maison, le soir.",
                lignes=[
                    ("Frau Keller", "Was ist das für ein Brief?", "Quelle est cette lettre ?"),
                    ("Amina", "Die Schule lädt die Eltern zum Elternabend ein.",
                     "L'école invite les parents à la réunion."),
                    ("Frau Keller", "Wann ist das?", "Quand est-ce ?"),
                    ("Amina", "Am Donnerstag um 18 Uhr, in der Aula.",
                     "Jeudi à 18 h, dans le grand hall."),
                    ("Frau Keller", "Was steht sonst noch?", "Que dit-on d'autre ?"),
                    ("Amina", "Wir besprechen die Noten, und bitte soll man das Zeugnis mitbringen.",
                     "On discute des notes, et il faut apporter le bulletin."),
                    ("Frau Keller", "Gut, ich komme. Danke für die Info.",
                     "Bien, je viens. Merci pour l'info."),
                ],
                explications=[
                    {"expression": "Was ist das für ein Brief?",
                     "sens": "quelle est cette lettre ?",
                     "note": "was für + article indéfini."},
                    {"expression": "bitte soll man … mitbringen",
                     "sens": "il faut apporter …",
                     "note": "consigne polie dans une lettre."},
                ],
                prononciation=[
                    {"son": "th", "explication": "« t ».", "exemples": ["Thema", "Thun", "thüringisch"]},
                ],
            ),
            dialogue(
                titre="Fragen beim Elternabend",
                presentation="Frau Keller pose des questions au professeur.",
                situation="Après la réunion, dans la salle de classe.",
                lignes=[
                    ("Frau Keller", "Entschuldigung, ich habe eine Frage. Wann sind die nächsten Prüfungen?",
                     "Pardon, j'ai une question. Quand sont les prochains examens ?"),
                    ("Herr Braun", "Die nächsten Klausuren sind im Januar.",
                     "Les prochaines épreuves écrites sont en janvier."),
                    ("Frau Keller", "Weiß ich nicht, ob meine Tochter sich vorbereiten kann. Was soll sie tun?",
                     "Je ne sais pas si ma fille peut se préparer. Que doit-elle faire ?"),
                    ("Herr Braun", "Sie sollte regelmäßig üben und das Lehrbuch lesen.",
                     "Elle devrait s'entraîner régulièrement et lire le manuel."),
                    ("Frau Keller", "Verstehe. Vielen Dank für die Information.",
                     "Je comprends. Merci beaucoup pour l'information."),
                ],
                explications=[
                    {"expression": "Entschuldigung, ich habe eine Frage.",
                     "sens": "pardon, j'ai une question",
                     "note": "pour interpeller poliment."},
                    {"expression": "regelmäßig", "sens": "régulièrement",
                     "note": "adverbe fréquent."},
                ],
                prononciation=[
                    {"son": "r", "explication": "r léger, plutôt vibré à la fin.",
                     "exemples": ["Frage", "Prüfung", "regelmäßig"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ng", "explication": "« ng » long.", "exemples": ["lang", "Prüfung", "besprechen"]},
        ],
        erreurs=[
            ["Ich weiß nicht, ob ich kann kommen.", "Ich weiß nicht, ob ich kommen kann.",
             "ob + verbe à la fin."],
            ["Wann der Elternabend ist?", "Wann ist der Elternabend?",
             "question directe : verbe en tête."],
        ],
        resume=(
            "Questions : oui/non (verbe en tête), W-questions, ob (subordonnée, "
            "verbe à la fin). Formules d'une lettre d'école : einladen, "
            "mitbringen, stattfinden, um Rückmeldung bitten."
        ),
        essentiel=[
            "Question directe : verbe en tête.",
            "ob + verbe à la fin.",
            "Formules : einladen, mitbringen, stattfinden, Rückmeldung.",
            "Vocabulaire : Elternabend, Einladung, Besprechung, der Saal.",
        ],
        expressions=[
            "Wann ist der Elternabend ? — Quand est la réunion ?",
            "Ich weiß nicht, ob … — Je ne sais pas si …",
            "Wir laden Sie ein. — Nous vous invitons.",
            "Vielen Dank für die Information. — Merci pour l'information.",
        ],
    ),
]

EXERCICES = [
    exercice("u04-l01-ex01", "u04", "u04-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Grundschule", "l'école primaire"], ["das Gymnasium", "le lycée"],
                 ["die Realschule", "le collège"], ["die Berufsschule", "l'école professionnelle"],
                 ["die Universität", "l'université"], ["das Fach", "la matière"],
                 ["die Note", "la note"], ["das Zeugnis", "le bulletin"],
                 ["die Prüfung", "l'examen"], ["der Lehrer", "le professeur"],
             ], "Vérifiez l'article.")]),
    exercice("u04-l01-ex02", "u04", "u04-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["l'élève", "der Schüler"], ["le devoir", "die Hausaufgabe"],
                 ["le test", "der Test"], ["le manuel", "das Lehrbuch"],
                 ["la récréation", "die Pause"], ["l'emploi du temps", "der Stundenplan"],
                 ["la classe", "die Klasse"], ["le bac", "das Abitur"],
                 ["réussir", "bestehen"], ["rater", "durchfallen"],
             ], "Pensez à l'article.")]),
    exercice("u04-l01-ex03", "u04", "u04-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Ich gehe auf ___ Gymnasium. (das)",
                  ["das", "dem", "den"], 0, "auf + accusatif : aufs Gymnasium."),
              qcm("Er lernt an ___ Berufsschule. (die)",
                  ["der", "die", "dem"], 0, "an + datif : an der Berufsschule."),
              qcm("Sie hat eine gute ___. (Note)",
                  ["Note", "Noten", "Noten"], 0, "singulier : eine Note."),
              qcm("Wir haben viele ___. (Fächer)",
                  ["Fächer", "Fach", "Fache"], 0, "pluriel : Fächer."),
              qcm("Der Brief ist an ___ Eltern. (die)",
                  ["die", "den", "dem"], 0, "an + accusatif pluriel : die Eltern.")]),
    exercice("u04-l01-ex04", "u04", "u04-l01", "conjugaison",
             "Mettez les modaux au Präteritum.",
             [completion("Ich ___ viel lernen. (müssen)",
                         ["musste"], "musste."),
              completion("Ich ___ gut rechnen. (können)",
                         ["konnte"], "konnte."),
              completion("Ich ___ früh nach Hause. (dürfen)",
                         ["durfte"], "durfte."),
              completion("Ich ___ mehr üben. (sollen)",
                         ["sollte"], "sollte."),
              completion("Ich ___ Arzt werden. (wollen)",
                         ["wollte"], "wollte.")]),
    exercice("u04-l02-ex01", "u04", "u04-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("___ ich Zeit habe, lerne ich. (wenn)",
                  ["Wenn", "Wann", "Als"], 0, "condition/habitude : wenn."),
              qcm("___ ich ein Kind war, ging ich in die Schule. (als)",
                  ["Als", "Wenn", "Wann"], 0, "passé unique : als."),
              qcm("Ich weiß nicht, ob er ___ kann. (kommen)",
                  ["kommen", "kommt"], 0, "ob + verbe à la fin."),
              qcm("___ beginnt die Besprechung? (wann)",
                  ["Wann", "Wenn", "Wann"], 0, "question : wann."),
              qcm("Die Besprechung findet um 18 Uhr ___. (statt)",
                  ["statt", "an", "bei"], 0, "stattfinden, séparable.")]),
    exercice("u04-l02-ex02", "u04", "u04-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich habe eine gute ___ in Mathematik. (Note)",
                         ["Note"], "die Note."),
              completion("Das ___ ist am Freitag da. (Zeugnis)",
                         ["Zeugnis"], "das Zeugnis."),
              completion("Die Besprechung findet im ___ statt. (Saal)",
                         ["Saal"], "der Saal."),
              completion("Wir bitten um ___ bis Freitag. (Rückmeldung)",
                         ["Rückmeldung"], "die Rückmeldung.")]),
    exercice("u04-l02-ex03", "u04", "u04-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("wenn / ich / Zeit / habe / lerne / ich",
                    ["Wenn ich Zeit habe, lerne ich."], "wenn + verbe à la fin."),
              ordre("ich / weiß / nicht / ob / er / kommen / kann",
                    ["Ich weiß nicht, ob er kommen kann."], "ob + verbe à la fin."),
              ordre("die / Besprechung / findet / um / 18 / Uhr / statt",
                    ["Die Besprechung findet um 18 Uhr statt."], "stattfinden."),
              ordre("ich / hatte / eine / gute / Note",
                    ["Ich hatte eine gute Note."], "phrase simple.")]),
    exercice("u04-l02-ex04", "u04", "u04-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Wenn ich in der Schule bin, lerne ich Deutsch.",
                         ["Quand je suis à l'école, j'apprends l'allemand."],
                         "wenn + verbe à la fin."),
              traduction("Ich musste viel lernen.",
                         ["Je devais apprendre beaucoup."], "musste."),
              traduction("Ich habe eine gute Note bekommen.",
                         ["J'ai eu une bonne note."], "Note bekommen.")]),
    exercice("u04-l02-ex05", "u04", "u04-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Quand il pleut, nous restons à la maison.",
                         ["Wenn es regnet, bleiben wir zu Hause.",
                          "Wenn es regnet, bleiben wir zu Hause"], "wenn."),
              traduction("Je devais apprendre tous les jours.",
                         ["Ich musste jeden Tag lernen.", "Ich musste jeden Tag lernen"],
                         "musste."),
              traduction("J'ai eu un 2 en maths.",
                         ["Ich habe eine Zwei in Mathematik bekommen.",
                          "Ich habe eine Zwi in Mathematik bekommen"],
                         "Note bekommen.")]),
    exercice("u04-l02-ex06", "u04", "u04-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Liebe Eltern, wir laden Sie herzlich zum Elternabend ein. Die Besprechung findet am Donnerstag um 18 Uhr in der Aula statt. Bitte bringen Sie das Zeugnis mit. » — Que doit-on apporter ?",
                  ["Le bulletin", "Le manuel", "Une lettre"], 0, "das Zeugnis mitbringen."),
              qcm("Où a lieu la réunion ?",
                  ["Dans le grand hall", "Dans la salle 2", "Chez le professeur"], 0,
                  "in der Aula."),
              qcm("Quel jour ?", ["Jeudi", "Vendredi", "Lundi"], 0, "am Donnerstag.")]),
    exercice("u04-l02-ex07", "u04", "u04-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Die Besprechung findet um 18 Uhr statt. »",
                     ["Die Besprechung findet um 18 Uhr statt.",
                      "Die Besprechung findet um 18 Uhr statt"],
                     "stattfinden."),
              dictee("Écoute : « Ich musste viel lernen. »",
                     ["Ich musste viel lernen.", "Ich musste viel lernen"],
                     "musste."),
              dictee("Écoute : « Wenn es regnet, bleiben wir zu Hause. »",
                     ["Wenn es regnet, bleiben wir zu Hause.",
                      "Wenn es regnet, bleiben wir zu Hause"],
                     "wenn + verbe à la fin.")]),
    exercice("u04-l03-ex01", "u04", "u04-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("___ ich in der Schule bin, lerne ich. (Wenn)",
                         ["Wenn"], "wenn."),
              completion("Ich ___ nicht, ob er kommen kann. (weiß)",
                         ["weiß"], "wissen, présent."),
              completion("Die Besprechung findet im ___ statt. (Saal)",
                         ["Saal"], "der Saal."),
              completion("Bitte ___ Sie das Zeugnis mit. (bringen)",
                         ["bringen"], "impératif Sie.")]),
    exercice("u04-l03-ex02", "u04", "u04-l03", "expression-ecrite",
             "Écrivez un petit texte sur votre passé scolaire.",
             [production("Écrivez cinq phrases sur votre école et vos matières préférées.",
                         "Als ich ein Kind war, ging ich in … . Mein Lieblingsfach war … . Ich hatte eine … in … .",
                         ["als ich", "mein lieblingsfach", "ich hatte"],
                         "Utilisez als pour le passé et le prétérit des modaux.",
                         "Relisez : verbe à la fin après wenn.")]),
    exercice("u04-l03-ex03", "u04", "u04-l03", "expression-orale",
             "Préparez une présentation orale sur votre scolarité.",
             [production("Présentez oralement votre parcours scolaire.",
                         "Ich ging in … . Mein Lieblingsfach war … . Ich hatte … .",
                         ["ich ging", "mein lieblingsfach", "ich hatte"],
                         "Utilisez le prétérit.",
                         "Enregistrez-vous si possible.")]),
    exercice("u04-l03-ex04", "u04", "u04-l03", "mise-en-situation",
             "Mise en situation : comprendre une lettre de l'école.",
             [production("Vous recevez une lettre de l'école. Résumez-la en allemand (date, lieu, consigne).",
                         "Die Schule lädt zum Elternabend ein. Die Besprechung findet … statt. Bitte bringen Sie … mit.",
                         ["elternabend", "besprechung", "statt", "mitbringen"],
                         "Utilisez les formules de la leçon.",
                         "Jouez la scène avec un partenaire.")]),
    exercice("u04-l03-ex05", "u04", "u04-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 4.",
             [qcm("Choisissez la phrase correcte.",
                  ["Wenn ich Zeit habe, lerne ich.", "Wenn ich Zeit habe, ich lerne.",
                   "Wenn ich Zeit habe, lerne ich."], 0, "wenn + verbe à la fin."),
              qcm("Prétérit de « müssen » :",
                  ["musste", "muss", "mochte"], 0, "musste."),
              completion("Die Besprechung findet um 18 Uhr ___. (statt)",
                         ["statt"], "stattfinden."),
              traduction("J'ai eu une bonne note.",
                         ["Ich habe eine gute Note bekommen.",
                          "Ich habe eine gute Note bekommen"], "bekommen."),
              qcm("« Als ich ein Kind war » signifie :",
                  ["quand j'étais enfant", "si j'étais enfant", "quand j'ai un enfant"], 0,
                  "passé unique → als.")]),
]

MODULE = [module(
    cle=CLE, numero=4, genre="unite",
    titre_de="Schule", titre_fr="L'école",
    resume_fr=(
        "Parler de l'école en Allemagne et dans son pays, comprendre des "
        "informations scolaires, poser des questions et comprendre une "
        "communication aux parents. Grammaire : Nebensätze mit wenn, modaux au "
        "Präteritum."
    ),
    objectifs=[
        "Parler de l'école en Allemagne et dans son pays d'origine.",
        "Comprendre des informations scolaires et poser des questions.",
        "Parler de son passé scolaire avec le Präteritum.",
        "Comprendre une communication destinée aux parents.",
    ],
    grammaire=("Nebensätze mit wenn\nModalverben im Präteritum"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="4",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 4 — Schule",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Die Besprechung findet um 18 Uhr statt. »",
                    ["Die Besprechung findet um 18 Uhr statt.",
                     "Die Besprechung findet um 18 Uhr statt"], "stattfinden."),
             dictee("Écoute : « Ich musste viel lernen. »",
                    ["Ich musste viel lernen.", "Ich musste viel lernen"], "musste."),
             qcm("Écoute : que signifie « wenn » ?",
                 ["quand / si", "parce que", "donc"], 0, "wenn."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Wir laden Sie herzlich zum Elternabend ein. Bitte bringen Sie das Zeugnis mit. » — Que doit-on apporter ?",
                 ["Le bulletin", "Le manuel", "Une lettre"], 0, "das Zeugnis."),
             qcm("Quel temps est employé pour raconter le passé ?",
                 ["Le Präteritum", "Le futur", "Le conditionnel"], 0, "Präteritum."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez cinq phrases sur votre passé scolaire.",
                       "Als ich ein Kind war, ging ich in … . Ich hatte eine … in … .",
                       ["als ich", "ich hatte", "mein lieblingsfach"],
                       "Utilisez als et le Präteritum.",
                       "Relisez."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Décrivez votre école et vos matières préférées.",
                       "Ich ging in … . Mein Lieblingsfach war … .",
                       ["ich ging", "mein lieblingsfach"],
                       "Utilisez le Präteritum.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
