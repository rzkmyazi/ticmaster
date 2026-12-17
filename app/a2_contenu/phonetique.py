# -*- coding: utf-8 -*-
"""HÖREN UND AUSSPRACHE — écoute et prononciation A2.1.

Le manuel de référence (*Pluspunkt Deutsch – Leben in Deutschland, Kursbuch
Teilband 1*, Cornelsen) comprend une partie **Phonetik** (page 96) et des
**Hörtexte** (page 109). Aucun fichier audio ni vidéo n'a été fourni avec
cette intégration : cette section ne crée donc **aucun bouton audio factice**.

Elle propose :

* des **règles de prononciation** expliquées en français, avec des exemples à
  répéter à voix haute (avec un locuteur natif ou un enregistrement libre de
  droits de ton choix) ;
* des **activités d'écoute écrites** : reconnaissance de mots, dialogue à
  compléter, repérage d'intrus, dictée de révision ;
* une **auto-évaluation de prononciation** indicative.

Les exercices d'expression orale demandent de s'enregistrer ou de lire à voix
haute ; ils ne simulent pas une correction audio.
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction)

CLE = "phonetique"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=25,
        titre_de="Die Laute — les sons de l'allemand",
        titre_fr="Les sons de l'allemand",
        objectifs=[
            "Distinguer les sons qui n'existent pas en français.",
            "Répéter des paires de mots à voix haute.",
            "Identifier le son entendu dans une liste lue par un tiers.",
        ],
        intro=(
            "Certains sons allemands n'existent pas en français : le **ch** "
            "doux (ich), le **ü**, le **ö**, le **eu**, le **z** (ts). "
            "L'important n'est pas la perfection : c'est la **constance**. "
            "Répète chaque paire à voix haute, lentement, puis plus vite."
        ),
        grammaire=[
            grammaire(
                titre="1. ch, sch, sp, st, z",
                texte=(
                    "**ch** se prononce de deux façons : doux après i, e, ä, ö, "
                    "ü, au (**ich**, **durch**) ; fort après a, o, u (**ach**, "
                    "**Buch**). **sch** = « ch » français (**Schule**). **sp** "
                    "et **st** se prononcent « ch-p » et « cht-t » en début de "
                    "mot (**sprechen**, **stehen**). **z** = « ts » (**zu**, "
                    "**Zeit**)."
                ),
                tableau={
                    "entetes": ["Son", "Exemples", "Astuce"],
                    "lignes": [
                        ["ch doux", "ich, durch, auch", "i/e/ä/ö/ü/au"],
                        ["ch fort", "ach, Buch, doch", "a/o/u"],
                        ["sch", "Schule, schön", "comme « ch »"],
                        ["sp", "sprechen, Spaß", "« ch-p »"],
                        ["st", "stehen, ist", "« cht-t »"],
                        ["z", "zu, Zeit, Tsunami", "« ts »"],
                    ],
                },
                exemples=[
                    ["Ich spreche Deutsch.", "Je parle allemand.", "ch doux + sp"],
                    ["Das Buch ist doch schön.", "Le livre est pourtant beau.",
                     "ch fort"],
                    ["Wir stehen an der Haltestelle.", "Nous sommes à l'arrêt.", "st"],
                    ["Sie schreibt eine Nachricht.", "Elle écrit un message.", "sch"],
                    ["Ich komme zu spät.", "J'arrive en retard.", "z = ts"],
                ],
                erreurs=[
                    ["Ich (prononcer « ich » avec ch fort)", "ich (ch doux)",
                     "après i : ch doux."],
                    ["Zeit (prononcer « zè »)", "Zeit (« ts-ail-e »)", "z = ts."],
                ],
                comparaison=(
                    "Le **ch** français (« chat ») n'existe pas en allemand : "
                    "l'allemand a deux **ch** différents, doux et fort."
                ),
                conseil="Répète des paires : ich/ach, sprechen/stehen, zu/Zeit.",
            ),
            grammaire(
                titre="2. ü, ö, eu, ei/ie, au",
                texte=(
                    "**ü** : arrondis les lèvres comme « u » français et dis « i "
                    "» (**schön**, **müssen**). **ö** : pareil, dis « eu » "
                    "(**können**, **schön**). **eu** = « eul » (**heute**, "
                    "**Deutschland**). **ei** = « aille » (**ein**, **mein**) ; "
                    "**ie** = « i » long (**viel**, **sie**). **au** = « aou » "
                    "(**auch**, **Haus**)."
                ),
                tableau={
                    "entetes": ["Son", "Exemples", "Astuce"],
                    "lignes": [
                        ["ü", "schön, müssen, für", "lèvres en « u », son « i »"],
                        ["ö", "können, hören, schön", "lèvres en « eu »"],
                        ["eu", "heute, neu, Deutschland", "« eul »"],
                        ["ei", "ein, mein, Zeit", "« aille »"],
                        ["ie", "viel, sie, mir", "« i » long"],
                        ["au", "auch, Haus, drauf", "« aou »"],
                    ],
                },
                exemples=[
                    ["Können Sie mir helfen?", "Pouvez-vous m'aider ?", "ö"],
                    ["Ich muss heute lernen.", "Je dois apprendre aujourd'hui.", "ü"],
                    ["Das ist mein Buch.", "C'est mon livre.", "ei"],
                    ["Vielen Dank für alles.", "Merci beaucoup pour tout.", "ie"],
                    ["Wir wohnen auf dem Land.", "Nous habitons à la campagne.", "au"],
                ],
                erreurs=[
                    ["ein (prononcer « è-ne »)", "ein (« aille »)", "ei = « aille »."],
                    ["schön (prononcer « schine »)", "schön (« cheul-ne »)", "ö = « eu »."],
                ],
                comparaison=(
                    "Le **ü** et le **ö** allemands sont proches des « u » et « eu » "
                    "français, mais les lèvres restent arrondies en disant « i »."
                ),
                conseil="Huit paires à répéter : ein/een, schön/scheune, heute/haute.",
            ),
        ],
        vocabulaire=[
            mot("der Laut (die Laute)", "le son", "Der Laut ist klar.",
                "Le son est clair."),
            mot("die Aussprache (die Aussprachen)", "la prononciation",
                "Die Aussprache ist wichtig.", "La prononciation est importante."),
            mot("das Wort (die Wörter)", "le mot", "Das Wort ist neu.",
                "Le mot est nouveau."),
            mot("der Satz (die Sätze)", "la phrase", "Der Satz ist kurz.",
                "La phrase est courte."),
            mot("die Silbe (die Silben)", "la syllabe", "Das Wort hat zwei Silben.",
                "Le mot a deux syllabes."),
            mot("der Akzent (die Akzente)", "l'accent", "Der Akzent ist auf der ersten Silbe.",
                "L'accent est sur la première syllabe."),
            mot("das Paar (die Paare)", "la paire", "Wiederhole die Paare.",
                "Répète les paires."),
            mot("die Übung (die Übungen)", "l'exercice", "Die Übung ist leicht.",
                "L'exercice est facile."),
            mot("sprechen", "parler", "Ich spreche langsam.", "Je parle lentement."),
            mot("wiederholen", "répéter", "Wiederhole das Wort.", "Répète le mot."),
            mot("hören", "écouter", "Hör gut zu.", "Écoute bien."),
            mot("lauthals", "à voix haute", "Lies lauthals.", "Lis à voix haute."),
            mot("langsam", "lentement", "Sprich langsam.", "Parle lentement."),
        ],
        dialogues=[
            dialogue(
                titre="Paire de mots",
                presentation="Un professeur fait répéter des paires à un élève.",
                situation="En classe, en début d'heure.",
                lignes=[
                    ("Lehrer", "Wiederhole die Paare: ich — ach.", "Répète les paires : ich — ach."),
                    ("Schüler", "Ich — ach.", "Ich — ach."),
                    ("Lehrer", "Gut. Und: sprechen — stehen.",
                     "Bien. Et : sprechen — stehen."),
                    ("Schüler", "Sprechen — stehen.", "Sprechen — stehen."),
                    ("Lehrer", "Und jetzt: schön — können.",
                     "Et maintenant : schön — können."),
                    ("Schüler", "Schön — können.", "Schön — können."),
                ],
                explications=[
                    {"expression": "Wiederhole die Paare",
                     "sens": "répète les paires",
                     "note": "impératif."},
                    {"expression": "Hör gut zu", "sens": "écoute bien",
                     "note": "zuhören, séparable."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux/fort.", "exemples": ["ich", "ach"]},
                ],
            ),
            dialogue(
                titre="Écouter et répéter",
                presentation="Deux élèves s'entraînent à l'écoute.",
                situation="Dans une salle de classe, après le cours.",
                lignes=[
                    ("Amina", "Hörst du den Unterschied? ein — mein.",
                     "Entends-tu la différence ? ein — mein."),
                    ("Jonas", "Ja, ein ist « aille ».", "Oui, ein est « aille »."),
                    ("Amina", "Und schön?", "Et schön ?"),
                    ("Jonas", "Schön est « cheul-ne ».", "Schön est « cheul-ne »."),
                    ("Amina", "Wiederholen wir!", "Répétons !"),
                    ("Jonas", "Gern.", "Volontiers."),
                ],
                explications=[
                    {"expression": "Hörst du den Unterschied?",
                     "sens": "entends-tu la différence ?",
                     "note": "question."},
                    {"expression": "Wiederholen wir!", "sens": "répétons !",
                     "note": "impératif avec « wir »."},
                ],
                prononciation=[
                    {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ch", "explication": "doux/fort.", "exemples": ["ich", "ach", "Buch"]},
            {"son": "z", "explication": "« ts ».", "exemples": ["zu", "Zeit", "zwar"]},
        ],
        erreurs=[
            ["Zeit (prononcer « zè »)", "Zeit (« ts-ail-e »)", "z = ts."],
            ["ich (ch fort)", "ich (ch doux)", "après i : ch doux."],
        ],
        resume=(
            "Sons : ch (doux/fort), sch, sp, st, z (ts). Voyelles : ü, ö, eu, "
            "ei (« aille »), ie (« i »), au (« aou »). Règle : répéter des "
            "paires à voix haute."
        ),
        essentiel=[
            "ch doux après i/e/ä/ö/ü/au ; ch fort après a/o/u.",
            "z = ts ; sp = « ch-p » ; st = « cht-t ».",
            "ei = « aille » ; ie = « i » ; au = « aou ».",
            "Répéter des paires à voix haute.",
        ],
        expressions=[
            "Wiederhole die Paare. — Répète les paires.",
            "Hör gut zu. — Écoute bien.",
            "Lies lauthals. — Lis à voix haute.",
            "Sprich langsam. — Parle lentement.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=25,
        titre_de="Hören — écouter et comprendre",
        titre_fr="Écouter et comprendre",
        objectifs=[
            "Développer une stratégie d'écoute.",
            "Reconnaître des mots et des chiffres dans un texte entendu.",
            "Repérer des informations clés sans tout comprendre.",
        ],
        intro=(
            "Écouter, ce n'est pas comprendre chaque mot : c'est repérer des "
            "**informations clés** (qui, où, quand, combien) et accepter de ne "
            "pas tout saisir. Voici une méthode en quatre étapes, à appliquer "
            "avec n'importe quel enregistrement libre de droits."
        ),
        grammaire=[
            grammaire(
                titre="1. Stratégie d'écoute en quatre étapes",
                texte=(
                    "1. **Écouter une première fois** sans arrêter : repérer le "
                    "thème. 2. **Écouter une deuxième fois** : noter qui, où, "
                    "quand, combien. 3. **Vérifier** avec les questions. 4. "
                    "**Réécouter** si possible en lisant la transcription. "
                    "Noms utiles : **wer** (qui), **wo** (où), **wann** "
                    "(quand), **wie viel** (combien)."
                ),
                tableau={
                    "entetes": ["Étape", "Question"],
                    "lignes": [
                        ["1. thème", "Worum geht es?"],
                        ["2. détails", "Wer? Wo? Wann? Wie viel?"],
                        ["3. vérifier", "Was weißt du jetzt?"],
                        ["4. approfondir", "Was verstehst du besser?"],
                    ],
                },
                exemples=[
                    ["Worum geht es?", "De quoi s'agit-il ?", "étape 1"],
                    ["Wer spricht?", "Qui parle ?", "étape 2"],
                    ["Wo ist das Gespräch?", "Où est la conversation ?", "étape 2"],
                    ["Wann beginnt der Kurs?", "Quand commence le cours ?", "étape 2"],
                    ["Was verstehst du jetzt?", "Que comprends-tu maintenant ?",
                     "étape 3"],
                ],
                erreurs=[
                    ["Ich verstehe alles.", "Ich verstehe das Wichtigste.",
                     "on n'a pas besoin de tout comprendre."],
                ],
                comparaison=(
                    "En français, on dit « écouter » et « entendre ». L'allemand "
                    "distingue **hören** (écouter) et **verstehen** (comprendre)."
                ),
                conseil="Quatre questions : qui, où, quand, combien.",
            ),
            grammaire(
                titre="2. Repérer les nombres et les heures",
                texte=(
                    "Les nombres utiles : **eins, zwei, drei, vier, fünf, sechs, "
                    "sieben, acht, neun, zehn, elf, zwölf**. Heures : **um acht "
                    "Uhr**, **um halb neun**, **um Viertel nach zehn**, **um "
                    "zwölf Uhr**. Pour demander : **Wie viel Uhr ist es?** → "
                    "**Es ist drei Uhr.**"
                ),
                tableau={
                    "entetes": ["Élément", "Exemple"],
                    "lignes": [
                        ["heure", "um acht Uhr"],
                        ["demi", "um halb neun"],
                        ["quart", "um Viertel nach zehn"],
                        ["midi/minuit", "um zwölf Uhr"],
                        ["question", "Wie viel Uhr ist es?"],
                    ],
                },
                exemples=[
                    ["Der Kurs beginnt um acht Uhr.", "Le cours commence à huit heures.",
                     "heure"],
                    ["Es ist halb neun.", "Il est huit heures et demie.", "halb"],
                    ["Wir treffen uns um Viertel nach zehn.",
                     "On se retrouve à dix heures et quart.", "Viertel nach"],
                    ["Wie viel Uhr ist es?", "Quelle heure est-il ?", "question"],
                    ["Es ist zwölf Uhr.", "Il est midi/minuit.", "zwölf"],
                ],
                erreurs=[
                    ["um halb neun (comprendre « huit heures et demie »)",
                     "um halb neun = huit heures et demie", "halb neun = 8h30."],
                ],
                comparaison=(
                    "L'allemand dit **halb neuf** pour « huit heures et demie » "
                    "(la moitié avant neuf), comme en français « huit heures et "
                    "demie »."
                ),
                conseil="halb + heure suivante ; Viertel nach / Viertel vor.",
            ),
        ],
        vocabulaire=[
            mot("das Gespräch (die Gespräche)", "la conversation",
                "Das Gespräch ist kurz.", "La conversation est courte."),
            mot("die Information (die Informationen)", "l'information",
                "Die Information ist da.", "L'information est là."),
            mot("der Tipp (die Tipps)", "le conseil", "Das ist ein guter Tipp.",
                "C'est un bon conseil."),
            mot("die Transkription (die Transkriptionen)", "la transcription",
                "Die Transkription hilft.", "La transcription aide."),
            mot("die Zahl (die Zahlen)", "le nombre", "Die Zahl ist groß.",
                "Le nombre est grand."),
            mot("die Uhrzeit (die Uhrzeiten)", "l'heure", "Die Uhrzeit ist klar.",
                "L'heure est claire."),
            mot("der Anfang (die Anfänge)", "le début", "Der Anfang ist leicht.",
                "Le début est facile."),
            mot("das Ende (die Enden)", "la fin", "Das Ende ist gut.",
                "La fin est bonne."),
            mot("hören", "écouter", "Ich höre zu.", "J'écoute."),
            mot("verstehen", "comprendre", "Ich verstehe dich.", "Je te comprends."),
            mot("notieren", "noter", "Ich notiere die Zahl.", "Je note le nombre."),
            mot("wiederholen", "répéter", "Wiederhole das.", "Répète ça."),
            mot("beachten", "faire attention à", "Beachte die Uhrzeit.",
                "Fais attention à l'heure."),
            mot("wichtig", "important", "Das Wichtigste zuerst.", "L'important d'abord."),
        ],
        dialogues=[
            dialogue(
                titre="Écouter un message",
                presentation="Amina écoute un message et note les informations.",
                situation="À la maison, un soir.",
                lignes=[
                    ("Amina", "Hör zu: Der Kurs beginnt am Montag, um acht Uhr.",
                     "Écoute : le cours commence lundi à huit heures."),
                    ("Jonas (Nachricht)", "Guten Tag, der Kurs beginnt am Montag, um acht Uhr, in Raum 12.",
                     "Bonjour, le cours commence lundi à huit heures, salle 12."),
                    ("Amina", "Notiere: Montag, acht Uhr, Raum 12.",
                     "Note : lundi, huit heures, salle 12."),
                    ("Jonas (Nachricht)", "Bitte bringen Sie einen Stift mit.",
                     "Apportez un stylo."),
                    ("Amina", "Verstanden. Ich verstehe das Wichtigste.",
                     "Compris. Je comprends l'essentiel."),
                    ("Jonas (Nachricht)", "Vielen Dank und bis bald.",
                     "Merci et à bientôt."),
                ],
                explications=[
                    {"expression": "Notiere: …", "sens": "note…",
                     "note": "impératif."},
                    {"expression": "Ich verstehe das Wichtigste.",
                     "sens": "je comprends l'essentiel",
                     "note": "stratégie d'écoute."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux.", "exemples": ["ich", "auch", "durch"]},
                ],
            ),
            dialogue(
                titre="Écouter et noter",
                presentation="Leila s'entraîne à repérer les heures.",
                situation="Avec un enregistrement libre de droits.",
                lignes=[
                    ("Leila", "Ich höre zu und notiere die Uhrzeit.",
                     "J'écoute et je note l'heure."),
                    ("Aufnahme", "Treffpunkt: Bahnhof, um Viertel nach zehn.",
                     "Point de rencontre : gare, à dix heures et quart."),
                    ("Leila", "Zehn Uhr fünfzehn. Notiert.", "Dix heures quinze. Noté."),
                    ("Aufnahme", "Dauer: zwei Stunden.", "Durée : deux heures."),
                    ("Leila", "Zwei Stunden. Verstanden.", "Deux heures. Compris."),
                    ("Leila", "Ich beachte die Zahlen.", "Je fais attention aux nombres."),
                ],
                explications=[
                    {"expression": "Treffpunkt", "sens": "point de rencontre",
                     "note": "mot-clé."},
                    {"expression": "Ich beachte die Zahlen.",
                     "sens": "je fais attention aux nombres",
                     "note": "beachten + acc."},
                ],
                prononciation=[
                    {"son": "ie", "explication": "« i » long.", "exemples": ["viel", "sie", "mir"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ei", "explication": "« aille ».", "exemples": ["ein", "mein", "Zeit"]},
            {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
        ],
        erreurs=[
            ["Ich verstehe alles.", "Ich verstehe das Wichtigste.",
             "l'essentiel suffit."],
            ["um halb neun = neuf heures et demie", "um halb neun = huit heures et demie",
             "halb + heure suivante."],
        ],
        resume=(
            "Stratégie d'écoute : thème, détails, vérification, réécoute. "
            "Repères : wer, wo, wann, wie viel. Heures : um acht Uhr, halb neun, "
            "Viertel nach zehn."
        ),
        essentiel=[
            "Worum geht es? — de quoi s'agit-il ?",
            "Wer? Wo? Wann? Wie viel?",
            "halb neun = 8h30.",
            "Transkription, Tipp, Information.",
        ],
        expressions=[
            "Worum geht es ? — De quoi s'agit-il ?",
            "Ich verstehe das Wichtigste. — Je comprends l'essentiel.",
            "Wie viel Uhr ist es ? — Quelle heure est-il ?",
            "Ich notiere die Uhrzeit. — Je note l'heure.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=25,
        titre_de="Sprechen — parler et s'entraîner",
        titre_fr="Parler et s'entraîner",
        objectifs=[
            "Rédiger une courte présentation orale.",
            "Employer des connecteurs simples.",
            "S'auto-évaluer sur la clarté et le rythme.",
        ],
        intro=(
            "Parler, c'est d'abord **préparer**. Une présentation courte suit "
            "trois étapes : saluer, dire qui l'on est, dire ce que l'on fait ou "
            "veut. Les connecteurs **zuerst**, **dann**, **danach**, **zum "
            "Schluss** aident à structurer."
        ),
        grammaire=[
            grammaire(
                titre="1. Structurer avec zuerst, dann, danach, zum Schluss",
                texte=(
                    "Connecteurs : **zuerst** (d'abord), **dann** (ensuite), "
                    "**danach** (après), **zum Schluss** (enfin), **außerdem** "
                    "(de plus), **deshalb** (c'est pourquoi). Chacun introduit "
                    "une étape."
                ),
                tableau={
                    "entetes": ["Connecteur", "Sens", "Exemple"],
                    "lignes": [
                        ["zuerst", "d'abord", "Zuerst sage ich meinen Namen."],
                        ["dann", "ensuite", "Dann erzähle ich etwas."],
                        ["danach", "après", "Danach stelle ich Fragen."],
                        ["zum Schluss", "enfin", "Zum Schluss sage ich Tschüs."],
                        ["außerdem", "de plus", "Außerdem lerne ich Deutsch."],
                    ],
                },
                exemples=[
                    ["Zuerst sage ich meinen Namen.", "D'abord je dis mon nom.",
                     "zuerst"],
                    ["Dann erzähle ich von meinem Land.",
                     "Ensuite je parle de mon pays.", "dann"],
                    ["Danach stelle ich Fragen.", "Après je pose des questions.",
                     "danach"],
                    ["Zum Schluss sage ich Tschüs.", "Enfin je dis au revoir.",
                     "zum Schluss"],
                    ["Außerdem lerne ich Deutsch.", "De plus j'apprends l'allemand.",
                     "außerdem"],
                ],
                erreurs=[
                    ["Zuerst ich sage meinen Namen.",
                     "Zuerst sage ich meinen Namen.",
                     "verbe en deuxième position."],
                ],
                comparaison=(
                    "En français, « d'abord je dis » est courant. L'allemand "
                    "place le verbe juste après le connecteur."
                ),
                conseil="zuerst → dann → danach → zum Schluss.",
            ),
            grammaire(
                titre="2. S'auto-évaluer",
                texte=(
                    "Après toute prise de parole, pose trois questions : "
                    "**War es verständlich?** (c'était clair ?), **Habe ich "
                    "langsam gesprochen?** (parlé lentement ?), **Was kann ich "
                    "besser machen?** (quoi améliorer ?). Note une seule "
                    "amélioration à la fois."
                ),
                tableau={
                    "entetes": ["Question", "Cible"],
                    "lignes": [
                        ["War es verständlich?", "clarté"],
                        ["Habe ich langsam gesprochen?", "rythme"],
                        ["Was kann ich besser machen?", "une amélioration"],
                    ],
                },
                exemples=[
                    ["War es verständlich?", "C'était clair ?", "auto-évaluation"],
                    ["Habe ich langsam gesprochen?", "Ai-je parlé lentement ?",
                     "auto-évaluation"],
                    ["Was kann ich besser machen?", "Que puis-je améliorer ?",
                     "auto-évaluation"],
                    ["Ich spreche langsamer.", "Je parle plus lentement.",
                     "amélioration"],
                    ["Ich wiederhole die Wörter.", "Je répète les mots.",
                     "amélioration"],
                ],
                erreurs=[
                    ["Ich kann alles besser machen.", "Ich kann eins besser machen.",
                     "une seule amélioration."],
                ],
                comparaison=(
                    "L'auto-évaluation en langue se fait sur des critères "
                    "simples : clarté, rythme, une amélioration concrète."
                ),
                conseil="Un seul objectif à la fois : clarté, rythme ou prononciation.",
            ),
        ],
        vocabulaire=[
            mot("die Präsentation (die Präsentationen)", "la présentation",
                "Die Präsentation ist kurz.", "La présentation est courte."),
            mot("der Vortrag (die Vorträge)", "l'exposé", "Der Vortrag ist gut.",
                "L'exposé est bon."),
            mot("die Rede (die Reden)", "le discours", "Die Rede ist kurz.",
                "Le discours est court."),
            mot("die Frage (die Fragen)", "la question", "Die Frage ist klar.",
                "La question est claire."),
            mot("die Antwort (die Antworten)", "la réponse", "Die Antwort ist da.",
                "La réponse est là."),
            mot("der Anfang (die Anfänge)", "le début", "Der Anfang ist leicht.",
                "Le début est facile."),
            mot("das Ende (die Enden)", "la fin", "Das Ende ist gut.",
                "La fin est bonne."),
            mot("der Fehler (die Fehler)", "l'erreur", "Der Fehler ist klein.",
                "L'erreur est petite."),
            mot("die Verbesserung (die Verbesserungen)", "l'amélioration",
                "Die Verbesserung ist gut.", "L'amélioration est bonne."),
            mot("die Klarheit (sans pluriel)", "la clarté", "Die Klarheit ist wichtig.",
                "La clarté est importante."),
            mot("sprechen", "parler", "Ich spreche langsam.", "Je parle lentement."),
            mot("vorbereiten", "préparer", "Ich bereite den Vortrag vor.",
                "Je prépare l'exposé."),
            mot("vorstellen", "présenter", "Ich stelle mich vor.", "Je me présente."),
            mot("wiederholen", "répéter", "Ich wiederhole.", "Je répète."),
            mot("verbessern", "améliorer", "Ich verbessere meine Aussprache.",
                "J'améliore ma prononciation."),
        ],
        dialogues=[
            dialogue(
                titre="Eine kurze Präsentation",
                presentation="Amina se présente en trois étapes.",
                situation="Devant la classe.",
                lignes=[
                    ("Amina", "Guten Tag, ich heiße Amina.",
                     "Bonjour, je m'appelle Amina."),
                    ("Amina", "Zuerst sage ich meinen Namen.",
                     "D'abord je dis mon nom."),
                    ("Amina", "Dann erzähle ich von meinem Land.",
                     "Ensuite je parle de mon pays."),
                    ("Amina", "Danach stelle ich Fragen.",
                     "Après je pose des questions."),
                    ("Amina", "Zum Schluss sage ich Tschüs.",
                     "Enfin je dis au revoir."),
                    ("Klasse", "Danke, Amina!", "Merci, Amina !"),
                ],
                explications=[
                    {"expression": "Zuerst sage ich …", "sens": "d'abord je dis…",
                     "note": "verbe en 2e position."},
                    {"expression": "Zum Schluss", "sens": "enfin",
                     "note": "connecteur."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["schön", "können", "hören"]},
                ],
            ),
            dialogue(
                titre="S'auto-évaluer",
                presentation="Jonas fait le bilan de sa présentation.",
                situation="Après le cours.",
                lignes=[
                    ("Jonas", "War meine Präsentation verständlich?",
                     "Ma présentation était-elle claire ?"),
                    ("Amina", "Ja, ganz klar.", "Oui, tout à fait."),
                    ("Jonas", "Habe ich langsam gesprochen?",
                     "Ai-je parlé lentement ?"),
                    ("Amina", "Ja, sehr gut.", "Oui, très bien."),
                    ("Jonas", "Was kann ich besser machen?",
                     "Que puis-je améliorer ?"),
                    ("Amina", "Wiederhole die Wörter.", "Répète les mots."),
                ],
                explications=[
                    {"expression": "War … verständlich?",
                     "sens": "était-il clair ?",
                     "note": "auto-évaluation."},
                    {"expression": "Was kann ich besser machen?",
                     "sens": "que puis-je améliorer ?",
                     "note": "objectif."},
                ],
                prononciation=[
                    {"son": "ü", "explication": "« u » arrondi.", "exemples": ["für", "über", "müssen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "au", "explication": "« aou ».", "exemples": ["auch", "Haus", "drauf"]},
            {"son": "eu", "explication": "« eul ».", "exemples": ["heute", "neu", "Deutschland"]},
        ],
        erreurs=[
            ["Zuerst ich sage meinen Namen.",
             "Zuerst sage ich meinen Namen.", "verbe en 2e position."],
            ["Ich kann alles besser machen.", "Ich kann eins besser machen.",
             "un objectif."],
        ],
        resume=(
            "Connecteurs : zuerst, dann, danach, zum Schluss. Auto-évaluation : "
            "clarté, rythme, une amélioration. Structure : saluer, se présenter, "
            "dire ce que l'on fait."
        ),
        essentiel=[
            "zuerst → dann → danach → zum Schluss.",
            "Le verbe suit le connecteur.",
            "S'auto-évaluer : verständlich, langsam, une amélioration.",
            "Vocabulaire : Präsentation, Vortrag, Fehler, Verbesserung.",
        ],
        expressions=[
            "Zuerst sage ich … — D'abord je dis…",
            "Zum Schluss sage ich Tschüs. — Enfin je dis au revoir.",
            "War es verständlich ? — C'était clair ?",
            "Was kann ich besser machen ? — Que puis-je améliorer ?",
        ],
    ),
]

EXERCICES = [
    exercice("phonetique-l01-ex01", "phonetique", "phonetique-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["der Laut", "le son"], ["die Aussprache", "la prononciation"],
                 ["das Wort", "le mot"], ["der Satz", "la phrase"],
                 ["die Silbe", "la syllabe"], ["der Akzent", "l'accent"],
                 ["das Paar", "la paire"], ["die Übung", "l'exercice"],
                 ["die Präsentation", "la présentation"], ["der Fehler", "l'erreur"],
             ], "Vérifiez l'article.")]),
    exercice("phonetique-l01-ex02", "phonetique", "phonetique-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["parler", "sprechen"], ["répéter", "wiederholen"],
                 ["écouter", "hören"], ["noter", "notieren"],
                 ["à voix haute", "lauthals"], ["lentement", "langsam"],
                 ["comprendre", "verstehen"], ["améliorer", "verbessern"],
                 ["la conversation", "das Gespräch"], ["le nombre", "die Zahl"],
             ], "Pensez à l'article.")]),
    exercice("phonetique-l01-ex03", "phonetique", "phonetique-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("Die ___ ist klar. (Aussprache)",
                  ["Aussprache", "Aussprachen", "Ausspraches"], 0, "singulier."),
              qcm("Das ___ ist neu. (Wort)",
                  ["Wort", "Wörter", "Wortes"], 0, "singulier."),
              qcm("Der ___ ist kurz. (Satz)",
                  ["Satz", "Sätze", "Satzes"], 0, "singulier."),
              qcm("Die ___ ist gut. (Übung)",
                  ["Übung", "Übungen", "Übungs"], 0, "singulier."),
              qcm("Der ___ ist klein. (Fehler)",
                  ["Fehler", "Fehlern", "Fehlers"], 0, "singulier.")]),
    exercice("phonetique-l01-ex04", "phonetique", "phonetique-l01", "conjugaison",
             "Conjuguez les verbes au présent.",
             [completion("Ich ___ das Wort. (wiederholen)",
                         ["wiederhole"], "1re personne."),
              completion("Ich ___ die Silben. (hören)",
                         ["höre"], "1re personne."),
              completion("Ich ___ die Zahl. (notieren)",
                         ["notiere"], "1re personne."),
              completion("Ich ___ meine Aussprache. (verbessern)",
                         ["verbessere"], "1re personne.")]),
    exercice("phonetique-l02-ex01", "phonetique", "phonetique-l02", "grammaire",
             "Choisissez la bonne réponse sur les sons.",
             [qcm("« ich » se prononce avec :",
                  ["le ch doux", "le ch fort", "le k"], 0, "après i : ch doux."),
              qcm("« Zeit » commence par :",
                  ["ts", "z", "s"], 0, "z = ts."),
              qcm("« sprechen » commence par :",
                  ["ch-p", "s-p", "sp"], 0, "sp = « ch-p »."),
              qcm("« schön » se prononce :",
                  ["chine", "cheul-ne", "sin"], 0, "ö = « eu »."),
              qcm("« ein » se prononce :",
                  ["aille", "è-ne", "in"], 0, "ei = « aille ».")]),
    exercice("phonetique-l02-ex02", "phonetique", "phonetique-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("___ die Paare: ich — ach. (wiederholen)",
                         ["Wiederhole"], "impératif."),
              completion("Das Wort hat zwei ___ . (Silben)",
                         ["Silben"], "pluriel."),
              completion("Ich ___ die Aussprache. (verbessern)",
                         ["verbessere"], "1re personne."),
              completion("Lies ___ . (lauthals)",
                         ["lauthals"], "à voix haute.")]),
    exercice("phonetique-l02-ex03", "phonetique", "phonetique-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / spreche / langsam",
                    ["Ich spreche langsam."], "phrase."),
              ordre("wiederhole / die / Paare",
                    ["Wiederhole die Paare."], "impératif."),
              ordre("ich / höre / zu",
                    ["Ich höre zu."], "zuhören."),
              ordre("ich / verbessere / meine / Aussprache",
                    ["Ich verbessere meine Aussprache."], "phrase.")]),
    exercice("phonetique-l02-ex04", "phonetique", "phonetique-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich spreche langsam.", ["Je parle lentement."], "phrase."),
              traduction("Wiederhole die Paare.", ["Répète les paires."], "impératif."),
              traduction("Ich verbessere meine Aussprache.",
                         ["J'améliore ma prononciation."], "phrase.")]),
    exercice("phonetique-l02-ex05", "phonetique", "phonetique-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je parle lentement.",
                         ["Ich spreche langsam.", "Ich spreche langsam"], "phrase."),
              traduction("Répète le mot.",
                         ["Wiederhole das Wort.", "Wiederhole das Wort"], "impératif."),
              traduction("J'améliore ma prononciation.",
                         ["Ich verbessere meine Aussprache.",
                          "Ich verbessere meine Aussprache"], "phrase.")]),
    exercice("phonetique-l02-ex06", "phonetique", "phonetique-l02", "comprehension-ecrite",
             "Lisez le conseil et répondez.",
             [qcm("Texte : « Écoute une première fois : repère le thème. Écoute une deuxième fois : note qui, où, quand, combien. » — Combien d'écoutes ?",
                  ["Deux", "Une", "Trois"], 0, "zwei."),
              qcm("Que note-t-on ?",
                  ["Qui, où, quand, combien", "Tout", "Rien"], 0, "wer/wo/wann."),
              qcm("« Worum geht es? » signifie :",
                  ["de quoi s'agit-il ?", "qui est-ce ?", "où est-ce ?"], 0, "thème.")]),
    exercice("phonetique-l02-ex07", "phonetique", "phonetique-l02", "comprehension-orale",
             "Activité écrite de reconnaissance (à lire ou à faire lire par un tiers).",
             [dictee("Lis à voix haute et recopie : « Ich spreche langsam. »",
                     ["Ich spreche langsam.", "Ich spreche langsam"], "phrase."),
              dictee("Lis à voix haute et recopie : « Wiederhole die Paare. »",
                     ["Wiederhole die Paare.", "Wiederhole die Paare"], "impératif."),
              dictee("Lis à voix haute et recopie : « Ich höre zu. »",
                     ["Ich höre zu.", "Ich höre zu"], "zuhören.")]),
    exercice("phonetique-l03-ex01", "phonetique", "phonetique-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Wiederhole die Paare: ___ — ach. (ich)",
                         ["ich"], "paire."),
              completion("Gut. Und: sprechen — ___ . (stehen)",
                         ["stehen"], "paire."),
              completion("Schön — ___ . (können)",
                         ["können"], "paire."),
              completion("___ wir! (wiederholen)",
                         ["Wiederholen"], "impératif.")]),
    exercice("phonetique-l03-ex02", "phonetique", "phonetique-l03", "expression-ecrite",
             "Préparez une présentation orale de trois phrases.",
             [production("Préparez une présentation : saluer, nom, une activité.",
                         "Guten Tag, ich heiße … . Zuerst sage ich … . Danach … .",
                         ["guten tag", "ich heiße", "zuerst", "danach"],
                         "Utilisez zuerst/danach.",
                         "Répétez à voix haute.")]),
    exercice("phonetique-l03-ex03", "phonetique", "phonetique-l03", "expression-orale",
             "Lisez à voix haute et enregistrez-vous si possible.",
             [production("Lisez à voix haute : une présentation de trois phrases.",
                         "Guten Tag, ich heiße … . Ich wohne in … . Ich lerne Deutsch, weil … .",
                         ["guten tag", "ich heiße", "ich lerne deutsch"],
                         "Parlez lentement et clairement.",
                         "Écoutez-vous et notez une amélioration.")]),
    exercice("phonetique-l03-ex04", "phonetique", "phonetique-l03", "mise-en-situation",
             "Mise en situation : aidez un camarade à prononcer.",
             [production("Faites répéter trois paires de mots à un camarade.",
                         "Wiederhole: ich — ach. …",
                         ["wiederhole", "ich", "ach"],
                         "Corrigez doucement.",
                         "Jouez la scène.")]),
    exercice("phonetique-l03-ex05", "phonetique", "phonetique-l03", "mini-evaluation",
             "Mini-évaluation de la section écoute et prononciation.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich spreche langsam.", "Ich spreche langsamment.",
                   "Ich sprecht langsam."], 0, "phrase."),
              qcm("« Wiederhole die Paare » est :",
                  ["un impératif", "une question", "un refus"], 0, "impératif."),
              completion("Ich ___ meine Aussprache. (verbessern)",
                         ["verbessere"], "1re personne."),
              traduction("J'écoute et je note.",
                         ["Ich höre zu und ich notiere.",
                          "Ich höre zu und ich notiere"], "zuhören."),
              qcm("« halb neun » signifie :",
                  ["huit heures et demie", "neuf heures et demie", "neuf heures moins demie"],
                  0, "8h30.")]),
]

MODULE = [module(
    cle=CLE, numero=90, genre="phonetique",
    titre_de="HÖREN UND AUSSPRACHE", titre_fr="Écoute et prononciation",
    resume_fr=(
        "Sons de l'allemand, stratégie d'écoute, prise de parole. Aucun "
        "fichier audio n'a été fourni : cette section ne crée aucun bouton "
        "audio factice et propose des activités écrites et indicatives."
    ),
    objectifs=[
        "Distinguer les sons qui n'existent pas en français.",
        "Développer une stratégie d'écoute en quatre étapes.",
        "Préparer une courte présentation orale et s'auto-évaluer.",
    ],
    grammaire=("ch / sch / sp / st / z\nü / ö / eu / ei / ie / au\nStratégie d'écoute\nzuerst / dann / danach / zum Schluss"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="",
)]
