#: Leçon ajoutée au module 12 — méthode des quatre compétences.
def _lecon_methode(cle, ordre, titre_de, titre_fr, minutes, intro, explication,
                   erreurs, vocabulaire, dialogue, resume, essentiel, exemples):
    return {
        "cle": cle, "ordre": ordre, "minutes": minutes,
        "titre_de": titre_de, "titre_fr": titre_fr,
        "objectifs": [
            "Appliquer une procédure précise, adaptée à l'épreuve.",
            "Gérer le temps imparti sans perdre de points faciles.",
            "Repérer les pièges propres à chaque type de tâche.",
            "S'entraîner sur un exemple complet, corrigé pas à pas.",
        ],
        "intro": intro,
        "explication": explication,
        "comparaison_fr": ("Le français et l'allemand n'attendent pas la même "
                           "chose dans une épreuve : l'allemand valorise la "
                           "**structure explicite** (annoncer, énumérer, "
                           "conclure) plus que la finesse stylistique. À niveau "
                           "égal de langue, un candidat structuré obtient plus."),
        "erreurs": erreurs,
        "exceptions": [
            "Le barème officiel prime toujours sur les conseils de méthode : "
            "lisez la consigne avant de commencer.",
            "En cas de doute sur une réponse, ne laissez jamais vide : une "
            "erreur ne retire pas de points, une absence en coûte.",
        ],
        "vocabulaire": vocabulaire,
        "familles": [
            {"titre": "die Prüfung — l'examen",
             "liste": [("die Prüfung", "l'examen"), ("prüfen", "vérifier"),
                       ("der Prüfer", "l'examinateur"),
                       ("die Prüfungsangst", "le trac")]},
        ],
        "synonymes": [
            ("die Aufgabe", "die Übung", "l'exercice / l'entraînement"),
            ("prüfen", "kontrollieren", "vérifier"),
            ("die Lösung", "die Antwort", "la solution / la réponse"),
        ],
        "antonymes": [
            ("bestehen", "durchfallen", "réussir / échouer"),
            ("richtig", "falsch", "juste / faux"),
            ("beginnen", "beenden", "commencer / terminer"),
        ],
        "expressions": [
            ["Zuerst lese ich die Aufgabe genau.", "D'abord, je lis attentivement la consigne.", "Étape 1 de la méthode."],
            ["Ich achte auf die Schlüsselwörter.", "Je fais attention aux mots-clés.", "Étape 2."],
            ["Ich habe keine Zeit zu verlieren.", "Je n'ai pas de temps à perdre.", "Rappel de gestion du temps."],
            ["Ich prüfe meine Antworten.", "Je vérifie mes réponses.", "Dernière étape."],
            ["Das Wichtigste ist die Struktur.", "L'essentiel, c'est la structure.", "Principe général."],
        ],
        "dialogue": dialogue,
        "resume": resume,
        "essentiel": essentiel,
        "exemples": exemples,
    }


METHODE_LESEN = _lecon_methode(
    "m12-l04", 4, "Methode: Lesen", "Méthode : l'épreuve de lecture", 26,
    ("L'épreuve de lecture vérifie que vous savez **trouver une information "
     "précise** dans un texte, pas que vous comprenez chaque mot. Un candidat "
     "qui lit tout mot à mot manque de temps ; celui qui repère la question "
     "avant de lire réussit. Cette leçon donne la procédure, puis l'applique "
     "sur un texte complet."),
    [
     {"titre": "1. La procédure en quatre étapes",
      "texte": ("**1)** Lisez d'abord les **questions**, pas le texte. **2)** "
                "Repérez les **mots-clés** de chaque question (un nom propre, "
                "une date, un chiffre). **3)** Cherchez ces mots dans le texte "
                "— ils sont presque toujours là, parfois sous une forme "
                "proche. **4)** Lisez la **phrase entière** autour du mot-clé "
                "avant de répondre : c'est là que se cache la nuance.")},
     {"titre": "2. Les trois pièges classiques",
      "texte": ("**Le piège du mot identique** : la question reprend un mot du "
                "texte, mais la réponse est fausse. **Le piège de la "
                "généralisation** : le texte dit « souvent », la question dit "
                "« toujours ». **Le piège de la négation** : *nicht*, *kein*, "
                "*ohne* renversent le sens — soulignez-les.")},
     {"titre": "3. Vrai/Faux : la règle de prudence",
      "texte": ("Si l'information **n'est pas dans le texte**, la réponse est "
                "fausse, même si elle paraît logique. On ne répond jamais avec "
                "sa connaissance du monde, mais avec **ce que le texte dit**. "
                "C'est la règle la plus mal respectée.")},
     {"titre": "4. Gérer le temps",
      "texte": ("Comptez **une minute par question** et trente secondes de "
                "lecture préalable. Si une question résiste, marquez-la et "
                "passez : vous y reviendrez. Ne relisez jamais tout le texte "
                "en entier à la fin.")},
     {"titre": "5. S'entraîner avec un chronomètre",
      "texte": ("Refaites les exercices de la banque **en temps limité**. Un "
                "exercice compris sans chronomètre ne dit rien de votre "
                "performance réelle. Notez vos scores dans la page Progression : "
                "c'est la courbe, pas la note isolée, qui compte.")},
    ],
    [
     {"faux": "Je lis le texte en entier avant de regarder les questions.",
      "juste": "Je lis d'abord les questions, puis je cherche les mots-clés dans le texte.",
      "pourquoi": "Lire tout d'abord fait perdre 3 à 4 minutes et biaise la lecture."},
     {"faux": "La question reprend les mots du texte, donc la réponse est vraie.",
      "juste": "Je vérifie la phrase entière : la reprise lexicale est souvent un piège.",
      "pourquoi": "Les rédacteurs d'épreuves glissent des reprises trompeuses."},
     {"faux": "Cette information est vraie dans la réalité, donc je réponds vrai.",
      "juste": "Je réponds uniquement d'après le texte.",
      "pourquoi": "L'épreuve mesure la compréhension, pas les connaissances générales."},
    ],
    [
     ["die Aufgabe, -n", "", "l'exercice, la tâche", "Lesen Sie die Aufgabe genau.",
      "Lisez attentivement la consigne."],
     ["das Schlüsselwort, -ä+e", "", "le mot-clé", "Unterstreichen Sie die Schlüsselwörter.",
      "Soulignez les mots-clés."],
     ["die Aussage, -n", "", "l'affirmation", "Ist die Aussage richtig oder falsch?",
      "L'affirmation est-elle vraie ou fausse?"],
     ["der Absatz, -ä+e", "", "le paragraphe", "Lesen Sie den zweiten Absatz.",
      "Lisez le deuxième paragraphe."],
     ["die Überschrift, -en", "", "le titre", "Die Überschrift gibt das Thema an.",
      "Le titre indique le thème."],
     ["der Zusammenhang", "", "le contexte", "Aus dem Zusammenhang verstehen.",
      "Comprendre d'après le contexte."],
     ["die Zeitvorgabe, -n", "", "le temps imparti", "Die Zeitvorgabe ist knapp.",
      "Le temps imparti est serré."],
     ["überfliegen", "überflog, hat überflogen", "survoler (un texte)",
      "Überfliegen Sie den Text zuerst.", "Survolez d'abord le texte."],
     ["die Einzelheit, -en", "", "le détail", "Achten Sie auf Einzelheiten.",
      "Faites attention aux détails."],
     ["die Schlussfolgerung, -en", "", "la conclusion", "Ziehen Sie eine Schlussfolgerung.",
      "Tirez une conclusion."],
     ["prüfen", "", "vérifier", "Prüfen Sie Ihre Antworten.", "Vérifiez vos réponses."],
     ["die Prozentangabe, -n", "", "le pourcentage", "Achten Sie auf die Prozentangaben.",
      "Faites attention aux pourcentages."],
     ["der Widerspruch, -ä+e", "", "la contradiction", "Es gibt einen Widerspruch.",
      "Il y a une contradiction."],
     ["die Reihenfolge, -n", "", "l'ordre", "Achten Sie auf die Reihenfolge.",
      "Faites attention à l'ordre."],
     ["der Text, -e", "", "le texte", "Der Text ist kurz.", "Le texte est court."],
    ],
    {"titre": "Eine Prüfungssituation",
     "presentation": ("Une candidate explique à une amie comment elle a "
                      "aborder l'épreuve de lecture. Chaque réplique applique "
                      "une étape de la méthode."),
     "de": [
       "Lala: Wie hast du beim Lesen so schnell geantwortet?",
       "Vola: Ich lese zuerst die Fragen, nicht den Text.",
       "Lala: Wirklich? Und dann?",
       "Vola: Dann suche ich die Schlüsselwörter im Text.",
       "Lala: Und wenn du ein Wort nicht kennst?",
       "Vola: Das ist egal. Ich lese die ganze Zeile, um den Zusammenhang zu verstehen.",
       "Lala: Und die Antworten, die logisch klingen?",
       "Vola: Achtung! Ich antworte nur nach dem Text, nicht nach meiner Meinung.",
     ],
     "fr": [
       "Lala : Comment as-tu répondu si vite à la lecture ?",
       "Vola : Je lis d'abord les questions, pas le texte.",
       "Lala : Vraiment ? Et ensuite ?",
       "Vola : Ensuite je cherche les mots-clés dans le texte.",
       "Lala : Et si tu ne connais pas un mot ?",
       "Vola : Ce n'est pas grave. Je lis la ligne entière pour comprendre le contexte.",
       "Lala : Et les réponses qui paraissent logiques ?",
       "Vola : Attention ! Je réponds seulement d'après le texte, pas selon mon opinion.",
     ]},
    ("L'épreuve de lecture se gagne par la méthode, pas par le vocabulaire. "
     "Questions d'abord, mots-clés ensuite, réponse d'après le texte, jamais "
     "d'après la logique personnelle."),
    ["Questions d'abord, texte ensuite.",
     "Mots-clés soulignés dans la question.",
     "Une minute par question.",
     "Répondre d'après le texte uniquement.",
     "Vérifier la phrase entière autour du mot-clé."],
    [
     {"de": "In der Aufgabe steht: „Amelia arbeitet seit 2019 in Wien.“ Stimmt das?",
      "mot_a_mot": "dans l'exercice se trouve: Amelia travaille depuis 2019 à Vienne. Est-ce vrai?",
      "fr": "L'énoncé dit : « Amelia travaille à Vienne depuis 2019. » Est-ce exact ?",
      "cas": [["seit 2019", "datif", "seit + datif, durée en cours ; année sans article"],
              ["in Wien", "datif", "in + lieu de ville, sans article"]],
      "note": "Méthode : je cherche d'abord 2019 et Wien dans le texte, puis je lis la phrase. C'est la démarche, pas la traduction, qui compte."},
     {"de": "Der Absatz nennt keine genauen Zahlen.",
      "mot_a_mot": "le paragraphe ne nomme aucun précis nombres",
      "fr": "Le paragraphe ne mentionne aucun chiffre précis.",
      "cas": [["keine genauen Zahlen", "accusatif", "pluriel de kein ; l'adjectif prend -en (déclinaison mixte)"],
              ["Der Absatz", "nominatif", "sujet de nennt"]],
      "note": "Repérage : « keine genauen Zahlen » est exactement le type de piège où le texte dit « viele » sans donner de chiffre."},
     {"de": "Viele Studierende suchen eine günstige Wohnung in der Nähe der Universität.",
      "mot_a_mot": "beaucoup d'étudiants cherchent un bon marché logement dans la proximité de l'université",
      "fr": "Beaucoup d'étudiants cherchent un logement bon marché près de l'université.",
      "cas": [["eine günstige Wohnung", "accusatif", "COD de suchen ; féminin après ein : -e"],
              ["in der Nähe der Universität", "datif", "in der Nähe + génitif der Universität"],
              ["der Universität", "génitif", "complément de nom, féminin : der"]],
      "note": "Un même groupe peut contenir deux cas : datif pour la préposition, génitif pour le complément de nom."},
     {"de": "Achten Sie im Text auf Wörter wie „immer“, „nie“, „oft“.",
      "mot_a_mot": "faites attention dans le texte à des mots comme toujours, jamais, souvent",
      "fr": "Dans le texte, faites attention aux mots comme « toujours », « jamais », « souvent ».",
      "cas": [["auf Wörter", "accusatif", "achten auf + accusatif"],
              ["im Text", "datif", "in + dem, lieu"]],
      "note": "Ces adverbes de fréquence sont la source des pièges de généralisation : „oft“ dans le texte ≠ „immer“ dans la question."},
    ])

METHODE_HOEREN = _lecon_methode(
    "m12-l05", 5, "Methode: Hören", "Méthode : l'épreuve d'écoute", 26,
    ("À l'écoute, on n'entend qu'un texte **une ou deux fois**, sans pouvoir "
     "revenir en arrière. La méthode compte donc encore plus qu'en lecture : "
     "il faut lire les questions pendant la pause, anticiper les mots "
     "attendus, et ne jamais rester bloqué sur une information manquée."),
    [
     {"titre": "1. Exploiter la pause avant l'écoute",
      "texte": ("Avant que l'enregistrement commence, lisez **toutes** les "
                "questions et soulignez les mots-clés. Vous savez alors quoi "
                "écouter — un nom, un chiffre, une heure. Cette anticipation "
                "est la seule partie de l'épreuve où vous maîtrisez le temps.")},
     {"titre": "2. Écouter l'intention, pas les mots",
      "texte": ("Le premier passage sert à comprendre **qui parle, où et "
                "pourquoi** : un dialogue, une annonce, un message sur "
                "répondeur. Le second passage sert à **confirmer** les "
                "réponses. Ne cherchez pas à traduire, suivez le fil.")},
     {"titre": "3. Le coût d'une question manquée",
      "texte": ("Si vous manquez une information, **abandonnez-la** et "
                "accrochez-vous à la suivante. S'obstiner fait perdre les trois "
                "questions suivantes. Une question perdue sur sept vaut mieux "
                "que quatre perdues.")},
     {"titre": "4. Les mots-signal",
      "texte": ("Écoutez les connecteurs : *aber*, *trotzdem*, *deshalb*, "
                "*eigentlich*, *zum Schluss*. Ils annoncent un revirement ou "
                "une conclusion, et c'est souvent là que se trouve la réponse "
                "juste — le locuteur commence par une idée qu'il corrige.")},
     {"titre": "5. Distribuer son attention",
      "texte": ("Dans un dialogue, ne fixez pas votre attention sur un seul "
                "locuteur : la réponse vient souvent de l'autre. Dans une "
                "annonce, repérez d'abord l'heure et le lieu, qui sont presque "
                "toujours demandés.")},
    ],
    [
     {"faux": "Je traduis mentalement chaque mot entendu.",
      "juste": "Je suis le fil du discours et je repère les mots-clés.",
      "pourquoi": "La traduction mentale fait décrocher au bout de deux phrases."},
     {"faux": "Je reste bloqué sur une question que j'ai ratée.",
      "juste": "Je la marque et je continue.",
      "pourquoi": "S'obstiner coûte les questions suivantes."},
     {"faux": "J'écoute une seule fois, l'essentiel est clair.",
      "juste": "J'utilise la pause et les deux passages comme prévu.",
      "pourquoi": "Le second passage sert à confirmer, pas à redécouvrir."},
    ],
    [
     ["die Ansage, -n", "", "l'annonce", "Hören Sie die Ansage.",
      "Écoutez l'annonce."],
     ["die Nachricht, -en", "", "le message", "Sie haben eine Nachricht.",
      "Vous avez un message."],
     ["der Hörtext, -e", "", "le texte audio", "Der Hörtext dauert zwei Minuten.",
      "L'audio dure deux minutes."],
     ["die Aufnahme, -n", "", "l'enregistrement", "Die Aufnahme beginnt jetzt.",
      "L'enregistrement commence maintenant."],
     ["der Sprecher, -", "", "le locuteur", "Der Sprecher ist ein Mann.",
      "Le locuteur est un homme."],
     ["verstehen", "verstand, hat verstanden", "comprendre", "Ich verstehe nicht alles.",
      "Je ne comprends pas tout."],
     ["der Lärm", "", "le bruit", "Bei diesem Lärm ist es schwer.",
      "Avec ce bruit, c'est difficile."],
     ["die Betonung, -en", "", "l'accentuation", "Achten Sie auf die Betonung.",
      "Faites attention à l'accentuation."],
     ["der Überblick", "", "la vue d'ensemble", "Verschaffen Sie sich einen Überblick.",
      "Prenez une vue d'ensemble."],
     ["die Notiz, -en", "", "la note", "Machen Sie sich Notizen.",
      "Prenez des notes."],
     ["die Zwischenzeit, -n", "", "l'intervalle", "In der Zwischenzeit lesen Sie die Fragen.",
      "Dans l'intervalle, lisez les questions."],
     ["der Zusammenhang", "", "le contexte", "Der Zusammenhang hilft beim Verstehen.",
      "Le contexte aide à comprendre."],
     ["wiederholen", "", "répéter", "Der Text wird zweimal wiederholt.",
      "Le texte est répété deux fois."],
     ["die Stichpunkte", "", "les notes en mots-clés", "Notieren Sie Stichpunkte.",
      "Notez des mots-clés."],
     ["die Konzentration", "", "la concentration", "Konzentration ist wichtig.",
      "La concentration est importante."],
    ],
    {"titre": "Vor der Hörprüfung",
     "presentation": ("Deux candidats échangent leurs astuces avant "
                      "l'épreuve d'écoute. Chaque réplique reprend une étape "
                      "de la méthode."),
     "de": [
       "Hery: Ich habe Angst vor dem Hören.",
       "Naina: Warum? Du musst nicht alles verstehen.",
       "Hery: Und wenn ich einen Satz nicht verstehe?",
       "Naina: Dann denkst du nicht mehr daran. Du hörst weiter.",
       "Hery: Und die Pause vor dem Text?",
       "Naina: Die nutzt du! Du liest alle Fragen und unterstreichst die Schlüsselwörter.",
       "Hery: Und beim zweiten Hören?",
       "Naina: Beim zweiten Hören bestätigst du nur deine Antworten.",
     ],
     "fr": [
       "Hery : J'ai peur de l'épreuve d'écoute.",
       "Naina : Pourquoi ? Tu n'as pas besoin de tout comprendre.",
       "Hery : Et si je ne comprends pas une phrase ?",
       "Naina : Alors tu n'y penses plus. Tu continues d'écouter.",
       "Hery : Et la pause avant le texte ?",
       "Naina : Tu l'exploites ! Tu lis toutes les questions et tu soulignes les mots-clés.",
       "Hery : Et à la deuxième écoute ?",
       "Naina : À la deuxième écoute, tu confirmes seulement tes réponses.",
     ]},
    ("L'écoute se prépare avant l'enregistrement : lire les questions, "
     "souligner les mots-clés, accepter de ne pas tout comprendre. Pendant : "
     "suivre le fil, lâcher ce qui est manqué. Après : confirmer."),
    ["Exploiter la pause : lire les questions.",
     "Ne jamais s'arrêter sur une information manquée.",
     "Suivre les mots-signal : aber, trotzdem, deshalb.",
     "Le second passage confirme, il ne découvre pas.",
     "En dialogue, la réponse vient souvent de l'autre locuteur."],
    [
     {"de": "Die Ansage sagt: „Der Zug nach München fällt heute aus.“",
      "mot_a_mot": "l'annonce dit: le train vers Munich tombe aujourd'hui hors",
      "fr": "L'annonce dit : « Le train pour Munich est annulé aujourd'hui. »",
      "cas": [["nach München", "accusatif", "nach de direction ; ville sans article"],
              ["heute", "—", "adverbe de temps"]],
      "note": "À l'écoute, le mot-clé est ausfallen : il est inconfortable, mais c'est lui qui décide toute la réponse."},
     {"de": "„Eigentlich wollte ich früher kommen, aber der Bus hatte Verspätung.“",
      "mot_a_mot": "en fait voulais je plus tôt venir, mais le bus avait retard",
      "fr": "« En fait, je voulais venir plus tôt, mais le bus était en retard. »",
      "cas": [["der Bus", "nominatif", "sujet de hatte"],
              ["Verspätung", "accusatif", "COD sans article"]],
      "note": "Le mot-signal aber renverse l'information : la vraie réponse est après aber."},
     {"de": "Legen Sie den Hörer nicht auf, ich verbinde Sie.",
      "mot_a_mot": "posez pas le écouteur sur, je connecte vous",
      "fr": "Ne raccrochez pas, je vous passe quelqu'un.",
      "cas": [["den Hörer", "accusatif", "COD de auflegen ; der Hörer → den"],
              ["Sie", "accusatif", "COD de verbinden"]],
      "note": "Dans une annonce téléphonique, les verbes séparables auflegen et verbinden portent l'information."},
     {"de": "Achten Sie beim Hören auf Uhrzeiten und Zahlen.",
      "mot_a_mot": "faites attention à-l'écoute aux heures et nombres",
      "fr": "À l'écoute, faites attention aux heures et aux chiffres.",
      "cas": [["auf Uhrzeiten und Zahlen", "accusatif", "achten auf + accusatif, pluriel"]],
      "note": "Deux chiffres voisins (14 et 40, 15 et 50) sont un piège d'oral classique en allemand."},
    ])

METHODE_SCHREIBEN = _lecon_methode(
    "m12-l06", 6, "Methode: Schreiben", "Méthode : l'expression écrite", 28,
    ("L'expression écrite B1 n'est pas un exercice de style : c'est un "
     "**courriel structuré** avec trois points imposés. La consigne indique "
     "toujours combien de mots écrire et quels éléments inclure. Respecter "
     "ces contraintes rapporte plus de points qu'une phrase élégante hors "
     "sujet."),
    [
     {"titre": "1. Décortiquer la consigne",
      "texte": ("Soulignez **les trois éléments obligatoires** et la longueur "
                "demandée. Exemple : « Écrivez à votre voisin pour expliquer "
                "le problème, proposer une solution et fixer un rendez-vous. » "
                "Trois éléments, trois paragraphes, un point par paragraphe.")},
     {"titre": "2. La structure en quatre blocs",
      "texte": ("**Salutation** (une ligne) · **Introduction** (une phrase : "
                "pourquoi j'écris) · **Développement** (un paragraphe court par "
                "point imposé) · **Clôture + formule + signature**. Cette "
                "structure vaut des points de **cohérence**, notés à part.")},
     {"titre": "3. La longueur : ni trop, ni trop peu",
      "texte": ("Si la consigne demande 80 mots, écrivez **80 à 100**. Trop "
                "court, la consigne n'est pas remplie ; trop long, vous "
                "multipliez les fautes. Comptez approximativement : une ligne "
                "manuscrite fait 8 à 10 mots.")},
     {"titre": "4. Le contrôle en trois minutes",
      "texte": ("Relisez uniquement pour trois choses : **les terminaisons de "
                "verbes** (le sujet est-il le bon ?), **la place du verbe** "
                "(position 2 dans la principale, fin dans la subordonnée), "
                "**les majuscules** (tous les noms, sans exception). Ces trois "
                "points représentent la majorité des points de langue.")},
     {"titre": "5. Le squelette réutilisable",
      "texte": ("*Sehr geehrte/r …, leider muss ich Ihnen mitteilen, dass … "
                "Ich möchte vorschlagen, dass … Könnten wir uns am … treffen? "
                "Vielen Dank im Voraus. Mit freundlichen Grüßen, …* Ce "
                "squelette s'adapte à presque tous les sujets de courriel B1 : "
                "le remplir avec le vocabulaire du thème suffit.")},
    ],
    [
     {"faux": "J'écris 50 mots quand la consigne en demande 80.",
      "juste": "Je vise 80 à 100 mots, en développant chaque point imposé.",
      "pourquoi": "Un texte trop court ne remplit pas la consigne, quelle que soit sa qualité."},
     {"faux": "J'écris un texte élégant sur un autre sujet que la consigne.",
      "juste": "Je réponds exactement aux éléments imposés.",
      "pourquoi": "Le hors-sujet est la faute la plus coûteuse."},
     {"faux": "J'oublie la formule de clôture.",
      "juste": "Je termine toujours par Mit freundlichen Grüßen + mon nom.",
      "pourquoi": "La formule fait partie des critères de correction."},
    ],
    [
     ["der Brief, -e", "", "la lettre", "Ich schreibe einen Brief.",
      "J'écris une lettre."],
     ["die E-Mail, -s", "", "le courriel", "Ich schreibe eine E-Mail.",
      "J'écris un courriel."],
     ["der Empfänger, -", "", "le destinataire", "Der Empfänger ist mein Nachbar.",
      "Le destinataire est mon voisin."],
     ["der Betreff", "", "l'objet", "Der Betreff ist kurz.",
      "L'objet est court."],
     ["die Anrede, -n", "", "la formule d'appel", "Die Anrede steht oben.",
      "La formule d'appel est en haut."],
     ["der Gruß, -ü+e", "", "la salutation", "Mit freundlichen Grüßen.",
      "Cordialement."],
     ["die Unterschrift, -en", "", "la signature", "Die Unterschrift fehlt.",
      "La signature manque."],
     ["der Absatz, -ä+e", "", "le paragraphe", "Schreiben Sie drei Absätze.",
      "Écrivez trois paragraphes."],
     ["der Wortschatz", "", "le vocabulaire", "Der Wortschatz ist wichtig.",
      "Le vocabulaire est important."],
     ["die Wortzahl", "", "le nombre de mots", "Achten Sie auf die Wortzahl.",
      "Faites attention au nombre de mots."],
     ["die Anredeform", "", "la forme d'adresse", "Sie oder du? Achten Sie auf die Anredeform.",
      "Vous ou tu ? Faites attention à la forme d'adresse."],
     ["formell", "", "formel", "Ein formeller Brief.", "Une lettre formelle."],
     ["persönlich", "", "personnel", "Ein persönlicher Brief.",
      "Une lettre personnelle."],
     ["die Korrektur, -en", "", "la correction", "Lesen Sie die Korrektur.",
      "Lisez la correction."],
     ["überarbeiten", "", "retravailler (un texte)", "Überarbeiten Sie Ihren Text.",
      "Retravaillez votre texte."],
    ],
    {"titre": "Die Schreibaufgabe",
     "presentation": ("Une candidate décortique avec sa professeure une "
                      "consigne d'expression écrite."),
     "de": [
       "Lehrerin: Lesen Sie die Aufgabe. Was müssen Sie schreiben?",
       "Fara: Eine E-Mail an meinen Nachbarn. Drei Punkte: das Problem, eine Lösung, ein Termin.",
       "Lehrerin: Sehr gut. Und wie viele Wörter?",
       "Fara: Achtzig bis hundert Wörter.",
       "Lehrerin: Also drei Absätze. Wie beginnen Sie?",
       "Fara: Mit „Sehr geehrter Herr Weber,“ und einem Satz über den Grund.",
       "Lehrerin: Und am Ende?",
       "Fara: Mit „Mit freundlichen Grüßen“ und meinem Namen. Dann kontrolliere ich die Verben.",
     ],
     "fr": [
       "Professeure : Lisez la consigne. Que devez-vous écrire ?",
       "Fara : Un courriel à mon voisin. Trois points : le problème, une solution, un rendez-vous.",
       "Professeure : Très bien. Et combien de mots ?",
       "Fara : Quatre-vingts à cent mots.",
       "Professeure : Donc trois paragraphes. Comment commencez-vous ?",
       "Fara : Par « Sehr geehrter Herr Weber, » et une phrase sur la raison.",
       "Professeure : Et à la fin ?",
       "Fara : Par « Mit freundlichen Grüßen » et mon nom. Ensuite je vérifie les verbes.",
     ]},
    ("L'expression écrite est un exercice de contraintes, pas d'inspiration : "
     "trois éléments imposés, trois paragraphes, 80 à 100 mots, formule "
     "d'appel et de clôture, puis un contrôle en trois minutes."),
    ["Un point de la consigne = un paragraphe.",
     "80 à 100 mots quand la consigne demande 80.",
     "Sehr geehrte… en ouverture, Mit freundlichen Grüßen en clôture.",
     "Relire : verbes, place du verbe, majuscules.",
     "Le hors-sujet est la faute la plus coûteuse."],
    [
     {"de": "Sehr geehrter Herr Weber, leider muss ich Ihnen ein Problem mitteilen.",
      "mot_a_mot": "très honoré monsieur Weber, malheureusement dois je à vous un problème communiquer",
      "fr": "Monsieur Weber, je dois malheureusement vous signaler un problème.",
      "cas": [["Ihnen", "datif", "mitteilen + datif du destinataire"],
              ["ein Problem", "accusatif", "COD de mitteilen"]],
      "note": "mitteilen demande deux compléments : datif (personne) + accusatif (chose)."},
     {"de": "Ich möchte vorschlagen, dass wir uns am Samstag treffen.",
      "mot_a_mot": "je voudrais proposer, que nous nous le samedi rencontrons",
      "fr": "Je voudrais proposer que nous nous rencontrions samedi.",
      "cas": [["uns", "accusatif", "verbe réfléchi sich treffen"],
              ["am Samstag", "datif", "an + dem, jour"]],
      "note": "Dans une subordonnée avec dass, le verbe réfléchi et le verbe restent groupés à la fin."},
     {"de": "Könnten Sie mir bitte bis Freitag antworten?",
      "mot_a_mot": "pourriez vous à moi s'il vous plaît jusqu'à vendredi répondre",
      "fr": "Pourriez-vous me répondre avant vendredi ?",
      "cas": [["mir", "datif", "antworten + datif de la personne"],
              ["bis Freitag", "accusatif", "bis + accusatif, limite"]],
      "note": "antworten est au datif : *mich* serait faux — c'est l'une des fautes les plus fréquentes."},
     {"de": "Vielen Dank im Voraus. Mit freundlichen Grüßen",
      "mot_a_mot": "beaucoup merci dans l'avance. Avec amicaux saluts",
      "fr": "Merci d'avance. Cordialement",
      "cas": [["im Voraus", "datif", "in + dem, locution figée"],
              ["freundlichen Grüßen", "datif", "mit + datif pluriel"]],
      "note": "Deux formules figées : aucune ne change de forme, quelle que soit la lettre."},
    ])

METHODE_SPRECHEN = _lecon_methode(
    "m12-l07", 7, "Methode: Sprechen", "Méthode : l'expression orale", 28,
    ("L'oral B1 se compose de trois tâches : se présenter, décrire ou "
     "raconter, puis **interagir** avec un partenaire. Ce qui est noté, ce "
     "n'est pas la perfection grammaticale mais la **capacité à tenir un "
     "échange** : prendre la parole, réagir, relancer."),
    [
     {"titre": "1. La première tâche : se présenter",
      "texte": ("Quatre-vingt-dix secondes, quatre blocs : **qui je suis** "
                "(nom, âge, origine), **ce que je fais** (études, travail), "
                "**où j'habite**, **un projet**. Préparez un squelette de six "
                "phrases : il sert à chaque passage et libère l'attention pour "
                "la prononciation.")},
     {"titre": "2. La deuxième tâche : décrire une image ou raconter",
      "texte": ("Utilisez une **grille spatiale** : *Auf dem Bild sehe ich … "
                "Im Vordergrund … Im Hintergrund … Links … Rechts …* Puis "
                "interprétez en une phrase : *Ich glaube, die Personen …* Le "
                "jury attend une description **ordonnée**, pas exhaustive.")},
     {"titre": "3. La troisième tâche : interagir",
      "texte": ("C'est la plus notée. Il faut **poser des questions**, "
                "**réagir** et **proposer** : *Was meinst du?* *Das sehe ich "
                "auch so.* *Wollen wir … ?* *Einverstanden, aber …* Un candidat "
                "qui parle seul perd des points même si sa grammaire est bonne.")},
     {"titre": "4. Les formules qui sauvent",
      "texte": ("Quand un mot manque : *Wie sagt man das?* *Ich meine so etwas "
                "wie …* *Das kann ich nicht genau erklären, aber …* Ces "
                "formules montrent une **compétence de contournement**, "
                "explicitement valorisée par les grilles d'évaluation.")},
     {"titre": "5. S'entraîner à voix haute",
      "texte": ("L'oral ne s'apprend pas en lisant. Enregistrez-vous, écoutez, "
                "recommencez. Trois passages de la même présentation valent "
                "mieux qu'une lecture silencieuse de dix textes. Et parlez "
                "**plus lentement** que vous ne le souhaitez : la clarté prime.")},
    ],
    [
     {"faux": "Je récite une présentation apprise par cœur, sans pause.",
      "juste": "Je garde un squelette et je parle naturellement.",
      "pourquoi": "La récitation empêche de réagir si une question est posée."},
     {"faux": "Je laisse mon partenaire parler pour éviter les fautes.",
      "juste": "Je pose des questions et je réagis.",
      "pourquoi": "L'interaction est notée : le silence coûte plus que la faute."},
     {"faux": "Quand je ne connais pas un mot, je m'arrête.",
      "juste": "Je contourne avec une périphrase.",
      "pourquoi": "La compétence de contournement est explicitement évaluée."},
    ],
    [
     ["das Gespräch, -e", "", "la conversation", "Führen Sie ein Gespräch.",
      "Menez une conversation."],
     ["die Meinung, -en", "", "l'avis", "Was ist Ihre Meinung?",
      "Quel est votre avis ?"],
     ["die Frage, -n", "", "la question", "Stellen Sie eine Frage.",
      "Posez une question."],
     ["antworten", "", "répondre", "Antworten Sie kurz.",
      "Répondez brièvement."],
     ["der Vorschlag, -ä+e", "", "la proposition", "Machen Sie einen Vorschlag.",
      "Faites une proposition."],
     ["einverstanden", "", "d'accord", "Ich bin einverstanden.",
      "Je suis d'accord."],
     ["der Vordergrund", "", "le premier plan", "Im Vordergrund steht ein Mann.",
      "Au premier plan se tient un homme."],
     ["der Hintergrund, -ä+e", "", "l'arrière-plan", "Im Hintergrund sieht man Bäume.",
      "À l'arrière-plan, on voit des arbres."],
     ["beschreiben", "beschrieb, hat beschrieben", "décrire", "Beschreiben Sie das Bild.",
      "Décrivez l'image."],
     ["sich vorstellen", "", "se présenter", "Stellen Sie sich vor.",
      "Présentez-vous."],
     ["die Aussprache, -n", "", "la prononciation", "Achten Sie auf die Aussprache.",
      "Faites attention à la prononciation."],
     ["das Bild, -er", "", "l'image", "Sehen Sie das Bild an.",
      "Regardez l'image."],
     ["die Aufgabe, -n", "", "la tâche", "Die dritte Aufgabe ist ein Gespräch.",
      "La troisième tâche est une conversation."],
     ["nachfragen", "", "demander une précision", "Fragen Sie nach!",
      "Demandez des précisions !"],
     ["zustimmen", "", "approuver", "Stimmen Sie zu.",
      "Approuvez."],
    ],
    {"titre": "Die mündliche Prüfung",
     "presentation": ("Deux candidats passent la troisième tâche : organiser "
                      "ensemble une sortie. Observez les prises de parole."),
     "de": [
       "Prüferin: Sie möchten zusammen ein Fest organisieren. Sprechen Sie jetzt.",
       "Hery: Wollen wir zuerst über das Datum sprechen?",
       "Naina: Ja, gern. Ich würde den Samstag vorschlagen.",
       "Hery: Das sehe ich auch so. Und wo feiern wir?",
       "Naina: Vielleicht im Gemeinschaftsgarten? Was meinst du?",
       "Hery: Einverstanden, aber es könnte regnen.",
       "Naina: Dann könnten wir ein Zelt organisieren.",
       "Hery: Gute Idee. Ich frage meine Nachbarn, ob sie helfen können.",
     ],
     "fr": [
       "Examinatrice : Vous voulez organiser ensemble une fête. Parlez maintenant.",
       "Hery : On parle d'abord de la date ?",
       "Naina : Oui, volontiers. Je proposerais le samedi.",
       "Hery : Je le vois pareil. Et où on fête ?",
       "Naina : Peut-être dans le jardin communautaire ? Qu'en penses-tu ?",
       "Hery : D'accord, mais il pourrait pleuvoir.",
       "Naina : Alors nous pourrions organiser une tente.",
       "Hery : Bonne idée. Je demande à mes voisins s'ils peuvent aider.",
     ]},
    ("L'oral se joue sur l'interaction : se présenter avec un squelette, "
     "décrire avec une grille spatiale, interagir en posant des questions et "
     "en réagissant. Contourner un mot manquant vaut mieux que s'arrêter."),
    ["Quatre blocs pour la présentation : qui, quoi, où, un projet.",
     "Décrire : vordergrund, hintergrund, links, rechts.",
     "Interagir : poser des questions, réagir, proposer.",
     "Contourner : Wie sagt man das ? / Ich meine so etwas wie …",
     "Parler lentement et clairement."],
    [
     {"de": "Ich würde vorschlagen, dass wir uns um sieben Uhr treffen.",
      "mot_a_mot": "je voudrais proposer, que nous nous à sept heures rencontrons",
      "fr": "Je proposerais que nous nous retrouvions à sept heures.",
      "cas": [["uns", "accusatif", "sich treffen, réfléchi"],
              ["um sieben Uhr", "datif", "um + heure"]],
      "note": "À l'oral, würde vorschlagen adoucit la proposition et laisse la porte ouverte au partenaire."},
     {"de": "Was hältst du von einem Fest im Garten?",
      "mot_a_mot": "que tiens tu de une fête dans le jardin",
      "fr": "Que penses-tu d'une fête dans le jardin ?",
      "cas": [["von einem Fest", "datif", "halten von + datif ; das Fest → einem"],
              ["im Garten", "datif", "in + dem"]],
      "note": "Formule clé de l'interaction : halten von + datif pour demander l'avis."},
     {"de": "Das ist eine gute Idee, aber wir müssten ein Zelt organisieren.",
      "mot_a_mot": "c'est une bonne idée, mais nous devrions une tente organiser",
      "fr": "C'est une bonne idée, mais il faudrait organiser une tente.",
      "cas": [["eine gute Idee", "nominatif", "attribut ; die Idee, féminin"],
              ["ein Zelt", "accusatif", "COD de organisieren ; das Zelt"]],
      "note": "Accepter puis nuancer : la structure gagnante de l'interaction en B1."},
     {"de": "Stimmt es, dass du im Gemeinschaftsgarten wohnst?",
      "mot_a_mot": "vrai est-ce, que tu dans le jardin communautaire habites",
      "fr": "Est-ce vrai que tu habites près du jardin communautaire ?",
      "cas": [["du", "nominatif", "sujet de wohnst"],
              ["im Gemeinschaftsgarten", "datif", "in + dem, position"]],
      "note": "Poser une question qui relance l'échange : c'est exactement ce que note le jury."},
    ])

LECONS_METHODES = [METHODE_LESEN, METHODE_HOEREN, METHODE_SCHREIBEN, METHODE_SPRECHEN]
