# -*- coding: utf-8 -*-
"""Programme A1 complet — partie 4 sur 7 (fin de la grammaire A1.1, début de A1.2)."""

LECONS = [

    # =====================================================================
    # A1.1 — GRAMMAIRE 4 : la négation
    # =====================================================================
    {
        "cle": "a1-33", "niveau": "A1", "ordre": 33, "minutes": 21,
        "titre": "La négation : nicht, kein, nichts",
        "objectif": ("Choisir entre nicht et kein, placer la négation et "
                     "employer kein à tous les cas utiles au niveau A1."),
        "explication": (
            "Deux mots suffisent pour nier en allemand : « nicht » nie un "
            "verbe, un adjectif ou une phrase entière ; « kein » nie un nom "
            "quand on aurait employé « ein » ou pas d'article. La place de "
            "« nicht » est l'autre difficulté."
        ),
        "cours": [
            {"titre": "1. Quand employer kein, quand employer nicht",
             "paragraphes": [
                 "Règle simple : si le nom nié était introduit par « ein » ou "
                 "par aucun article, on emploie « kein ». « Ich habe ein Auto » "
                 "→ « Ich habe kein Auto ». « Ich habe Zeit » → « Ich habe keine "
                 "Zeit ».",
                 "Si la négation porte sur un verbe, un adjectif ou une phrase "
                 "complète, on emploie « nicht ». « Ich arbeite nicht », « Das "
                 "ist nicht gut », « Ich verstehe das nicht ».",
                 "Si le nom est introduit par un article défini ou un "
                 "possessif, la négation se fait avec « nicht » : « Das ist "
                 "nicht mein Bruder », jamais « kein mein Bruder ».",
             ],
             "tableau": {
                 "entetes": ["Affirmatif", "Négatif", "Pourquoi"],
                 "lignes": [
                     ["Ich habe ein Handy.", "Ich habe kein Handy.", "ein → kein"],
                     ["Ich habe Zeit.", "Ich habe keine Zeit.", "nom sans article → kein"],
                     ["Ich arbeite.", "Ich arbeite nicht.", "verbe → nicht"],
                     ["Das ist gut.", "Das ist nicht gut.", "adjectif → nicht"],
                     ["Das ist mein Bruder.", "Das ist nicht mein Bruder.", "possessif → nicht"],
                 ],
             }},
            {"titre": "2. La déclinaison de kein",
             "paragraphes": [
                 "« Kein » se décline comme « ein » : au nominatif masculin "
                 "kein, féminin keine, neutre kein ; au pluriel keine. À "
                 "l'accusatif, seul le masculin change : keinen Mann.",
                 "Comparaison utile : ein → einen (masculin accusatif) et kein "
                 "→ keinen. « Ich habe einen Bruder » / « Ich habe keinen "
                 "Bruder ».",
                 "Devant un nom au pluriel, « keine » reste identique dans tous "
                 "les cas : « Ich habe keine Kinder », « Wir haben keine Zeit ».",
             ]},
            {"titre": "3. Placer « nicht »",
             "paragraphes": [
                 "« Nicht » se place en fin de phrase quand il nie toute la "
                 "phrase, mais juste avant l'élément nié quand il ne nie qu'une "
                 "partie : « Ich fahre morgen nicht nach Berlin » (je ne vais "
                 "pas à Berlin demain).",
                 "Si un verbe à l'infinitif ou un participe termine la phrase, "
                 "« nicht » se place avant : « Ich kann heute nicht kommen », « "
                 "Ich habe das nicht verstanden ».",
                 "Avec un adjectif attribut, « nicht » se place devant "
                 "l'adjectif : « Das Essen ist nicht warm ». Avec un adverbe de "
                 "lieu, il se place juste avant l'adverbe : « Er ist nicht "
                 "hier ».",
             ]},
            {"titre": "4. Nier avec « nichts », « niemand », « nie »",
             "paragraphes": [
                 "« Nichts » (rien), « niemand » (personne), « nie » (jamais), "
                 "« nirgends » (nulle part) sont déjà négatifs : on n'ajoute "
                 "pas « nicht ». « Ich sehe nichts » = je ne vois rien.",
                 "L'allemand ne pratique pas la double négation du français : « "
                 "Ich habe nie Zeit » signifie « je n'ai jamais le temps », "
                 "sans second mot négatif.",
                 "Nuance : « nicht mehr » (ne … plus) et « noch nicht » (pas "
                 "encore) sont deux expressions très fréquentes : « Ich arbeite "
                 "nicht mehr dort » (je ne travaille plus là-bas), « Er ist "
                 "noch nicht da » (il n'est pas encore là).",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Ich habe kein Geld.", "Je n'ai pas d'argent.", "nom sans article"],
                 ["Das ist keine gute Idee.", "Ce n'est pas une bonne idée.", "kein + adjectif + nom"],
                 ["Ich verstehe die Frage nicht.", "Je ne comprends pas la question.", "nicht en fin de phrase"],
                 ["Wir haben keinen Hund.", "Nous n'avons pas de chien.", "keinen au masculin accusatif"],
                 ["Ich kann heute nicht kommen.", "Je ne peux pas venir aujourd'hui.", "nicht avant l'infinitif"],
                 ["Niemand ist hier.", "Personne n'est ici.", "niemand sans nicht"],
                 ["Ich trinke nie Alkohol.", "Je ne bois jamais d'alcool.", "nie sans nicht"],
                 ["Er ist noch nicht zu Hause.", "Il n'est pas encore à la maison.", "noch nicht"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "Jamais deux négations : « Ich sehe nichts nicht » est faux.",
                 "« kein » devant un nom pluriel est invariable : keine Kinder, keine Zeit.",
                 "Avec un article défini, la négation est « nicht » : « nicht das Buch ».",
                 "« nicht » avant l'infinitif : « Ich möchte nicht essen ».",
                 "« nichts » est invariable et neutre : « Das ist nichts ».",
             ]},
        ],
        "vocabulaire": [
            ("nicht", "ne … pas", "nikht"),
            ("kein", "aucun (devant un nom)", "kaïn"),
            ("nichts", "rien", "nikhts"),
            ("niemand", "personne", "nimant"),
            ("nie", "jamais", "ni"),
            ("nirgends", "nulle part", "nirguènts"),
            ("noch nicht", "pas encore", "nokh nikht"),
            ("nicht mehr", "ne … plus", "nikht mér"),
            ("das Geld", "l'argent", "dass guèlt"),
            ("die Idee", "l'idée", "di idé"),
            ("der Hund", "le chien", "dèr hount"),
            ("möglich", "possible", "meuglikh"),
            ("unmöglich", "impossible", "ounmeuglikh"),
            ("die Zeit", "le temps", "di tsaït"),
            ("falsch", "faux", "falch"),
            ("richtig", "juste", "rikhtikh"),
        ],
        "phrases": [
            ("Ich habe keine Zeit.", "Je n'ai pas le temps.", "ikh habè kaïnè tsaït"),
            ("Das ist nicht richtig.", "Ce n'est pas juste.", "dass ist nikht rikhtikh"),
            ("Ich verstehe das nicht.", "Je ne comprends pas cela.", "ikh fèrshtéè dass nikht"),
            ("Wir haben kein Auto.", "Nous n'avons pas de voiture.", "vir habèn kaïn aouto"),
            ("Niemand hat angerufen.", "Personne n'a appelé.", "nimant hat anguèroufèn"),
            ("Ich gehe nie ins Kino.", "Je ne vais jamais au cinéma.", "ikh guéè ni ins kino"),
            ("Er ist noch nicht fertig.", "Il n'a pas encore terminé.", "èr ist nokh nikht fèrtikh"),
            ("Das ist nicht mein Problem.", "Ce n'est pas mon problème.", "dass ist nikht maïn problèm"),
        ],
        "exercices": [
            {"type": "qcm", "question": "Quelle négation convient : « Ich habe ___ Bruder. »",
             "choix": ["nicht", "kein", "keinen"],
             "bonne": 2, "explication": "der Bruder, accusatif masculin : keinen."},
            {"type": "qcm", "question": "Quelle phrase nie correctement le verbe « arbeiten » ?",
             "choix": ["Ich arbeite kein.", "Ich arbeite nicht.", "Ich nicht arbeite."],
             "bonne": 1, "explication": "Un verbe se nie avec « nicht »."},
            {"type": "complete", "question": "Complète : « Ich habe ___ Geld. » (pas d')",
             "reponses": ["kein"], "explication": "das Geld, neutre : kein Geld."},
            {"type": "traduction", "question": "Traduis en allemand : « Je ne comprends rien. »",
             "reponses": ["Ich verstehe nichts"],
             "explication": "nichts = rien, sans « nicht » en plus."},
            {"type": "complete", "question": "Complète : « Das ist ___ gute Idee. » (pas une)",
             "reponses": ["keine"], "explication": "die Idee, féminin : keine gute Idee."},
            {"type": "qcm", "question": "Que signifie « nichts » ?",
             "choix": ["personne", "rien", "jamais"],
             "bonne": 1, "explication": "nichts = rien."},
            {"type": "traduction", "question": "Traduis en allemand : « Nous n'avons pas d'enfants. »",
             "reponses": ["Wir haben keine Kinder"],
             "explication": "Pluriel : keine Kinder."},
            {"type": "complete", "question": "Complète : « Ich kann heute nicht ___. » (venir)",
             "reponses": ["kommen"], "explication": "nicht se place avant l'infinitif."},
            {"type": "qcm", "question": "Quelle phrase est fautive ?",
             "choix": ["Ich sehe nichts.", "Ich sehe nichts nicht.", "Ich sehe das nicht."],
             "bonne": 1, "explication": "On n'ajoute pas « nicht » à « nichts »."},
            {"type": "traduction", "question": "Traduis en allemand : « Il n'est pas encore là. »",
             "reponses": ["Er ist noch nicht da", "Er ist noch nicht hier"],
             "explication": "noch nicht = pas encore."},
            {"type": "complete", "question": "Complète : « Ich trinke ___ Alkohol. » (jamais)",
             "reponses": ["nie"], "explication": "nie = jamais."},
            {"type": "qcm", "question": "Quel mot nie un adjectif ?",
             "choix": ["kein", "nicht", "keine"],
             "bonne": 1, "explication": "Adjectif attribut → nicht : Das ist nicht gut."},
        ],
    },

    # =====================================================================
    # A1.1 — GRAMMAIRE 5 : les prépositions de lieu
    # =====================================================================
    {
        "cle": "a1-34", "niveau": "A1", "ordre": 34, "minutes": 22,
        "titre": "Les prépositions de lieu",
        "objectif": ("Situer un objet ou un lieu avec in, auf, unter, neben, "
                     "vor, hinter, zwischen, über ; choisir entre datif et "
                     "accusatif."),
        "explication": (
            "Sept prépositions régissent tantôt le datif (position), tantôt "
            "l'accusatif (déplacement) : in, auf, unter, über, vor, hinter, "
            "neben, zwischen, an. La question « wo? » appelle le datif, la "
            "question « wohin? » l'accusatif."
        ),
        "cours": [
            {"titre": "1. Wo? (datif) contre Wohin? (accusatif)",
             "paragraphes": [
                 "La règle est mécanique : si l'on demande « wo? » (où ?), on "
                 "décrit une position → datif. Si l'on demande « wohin? » (vers "
                 "où ?), on décrit un déplacement → accusatif.",
                 "Exemple : « Das Buch liegt auf dem Tisch » (le livre est sur "
                 "la table — position, datif dem). « Ich lege das Buch auf den "
                 "Tisch » (je pose le livre sur la table — déplacement, "
                 "accusatif den).",
                 "Le changement ne se voit qu'au masculin (der → dem / den). Au "
                 "féminin (der), au neutre (dem) et au pluriel (den), la forme "
                 "est la même aux deux cas — c'est une chance à saisir.",
             ],
             "tableau": {
                 "entetes": ["Préposition", "Français", "Exemple (datif)"],
                 "lignes": [
                     ["in", "dans", "in dem Zimmer = im Zimmer"],
                     ["auf", "sur", "auf dem Tisch"],
                     ["unter", "sous", "unter dem Bett"],
                     ["über", "au-dessus de", "über der Tür"],
                     ["vor", "devant", "vor dem Haus"],
                     ["hinter", "derrière", "hinter dem Haus"],
                     ["neben", "à côté de", "neben der Schule"],
                     ["zwischen", "entre", "zwischen den Häusern"],
                 ],
             }},
            {"titre": "2. Les contractions obligatoires",
             "paragraphes": [
                 "Certaines combinaisons se contractent toujours à l'oral "
                 "courant : in + dem = im, in + das = ins, an + dem = am, an + "
                 "das = ans. « Ich gehe ins Kino », « Ich bin im Kino ».",
                 "D'autres contractions existent mais sont plus familières : "
                 "auf + das = aufs, zu + dem = zum, zu + der = zur. « Ich gehe "
                 "zum Arzt », « Ich fahre zur Schule ».",
                 "Attention : « bei » et « mit » sont toujours au datif et ne "
                 "dépendent pas du mouvement : « beim Arzt » (chez le médecin), "
                 "« mit dem Bus ».",
             ]},
            {"titre": "3. Les prépositions de lieu fixes",
             "paragraphes": [
                 "Quelques prépositions ne varient pas : « zu » (vers, chez) "
                 "appelle toujours le datif, « nach » (vers un pays ou une "
                 "ville) ne prend pas d'article, « aus » (de) appelle le datif.",
                 "« zu Hause » (à la maison, sans mouvement) et « nach Hause » "
                 "(vers la maison) sont deux formules figées qu'il faut "
                 "retenir ensemble : « Ich bin zu Hause » / « Ich gehe nach "
                 "Hause ».",
                 "Pour un pays avec article, on emploie « in » + accusatif : "
                 "Ich fahre in die Schweiz, in die Türkei, in den Iran.",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Die Katze schläft auf dem Sofa.", "Le chat dort sur le canapé.", "position → datif"],
                 ["Ich lege das Buch auf den Tisch.", "Je pose le livre sur la table.", "déplacement → accusatif"],
                 ["Wir wohnen in einem kleinen Haus.", "Nous habitons dans une petite maison.", "in + datif"],
                 ["Sie geht in die Schule.", "Elle va à l'école.", "in + accusatif (mouvement)"],
                 ["Der Schlüssel liegt unter dem Tisch.", "La clé est sous la table.", "unter + datif"],
                 ["Stell die Flasche neben das Glas.", "Mets la bouteille à côté du verre.", "neben + accusatif"],
                 ["Ich bin zu Hause.", "Je suis à la maison.", "position"],
                 ["Ich gehe nach Hause.", "Je rentre à la maison.", "mouvement"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« wo? » → datif, « wohin? » → accusatif : c'est la seule question à se poser.",
                 "Seul le masculin change visiblement : dem (datif) / den (accusatif).",
                 "« nach Hause » (mouvement) / « zu Hause » (position) — ne les inversez pas.",
                 "« im » = in dem ; « ins » = in das : la contraction est obligatoire à l'oral.",
                 "Les prépositions « mit », « bei », « nach », « aus », « zu » sont toujours au datif.",
             ]},
        ],
        "vocabulaire": [
            ("die Präposition", "la préposition", "di prèpozitsion"),
            ("der Ort", "le lieu", "dèr ort"),
            ("die Richtung", "la direction", "di rikhtoung"),
            ("oben", "en haut", "obèn"),
            ("unten", "en bas", "ountèn"),
            ("das Sofa", "le canapé", "dass zofa"),
            ("das Bett", "le lit", "dass bèt"),
            ("der Schrank", "l'armoire", "dèr chrank"),
            ("die Flasche", "la bouteille", "di flachè"),
            ("das Glas", "le verre", "dass glas"),
            ("legen", "poser (à plat)", "léguèn"),
            ("stellen", "poser (debout)", "chtèlèn"),
            ("hängen", "accrocher / être suspendu", "hènguèn"),
            ("zwischen", "entre", "tsvichèn"),
            ("gegenüber", "en face de", "guégènubèr"),
            ("zu Hause", "à la maison", "tsou haouzè"),
        ],
        "phrases": [
            ("Das Buch liegt auf dem Tisch.",
             "Le livre est sur la table.", "dass boukh likht aouf dém tich"),
            ("Ich lege das Buch auf den Tisch.",
             "Je pose le livre sur la table.", "ikh léguè dass boukh aouf dén tich"),
            ("Die Schule ist neben dem Park.",
             "L'école est à côté du parc.", "di choulè ist nébèn dém park"),
            ("Wir gehen ins Kino.", "Nous allons au cinéma.", "vir guéèn ins kino"),
            ("Er wohnt in der Schweiz.",
             "Il habite en Suisse.", "èr vont in dèr chvaïts"),
            ("Der Hund ist unter dem Tisch.",
             "Le chien est sous la table.", "dèr hount ist ountèr dém tich"),
            ("Ich fahre zum Bahnhof.",
             "Je vais à la gare.", "ikh farè tsoum banhof"),
            ("Sie kommt aus der Schule.",
             "Elle revient de l'école.", "zi komt aous dèr choulè"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Das Buch liegt ___ dem Tisch. » (sur)",
             "reponses": ["auf"], "explication": "Position sur une surface : auf + datif."},
            {"type": "complete", "question": "Complète : « Ich gehe ___ Kino. » (au)",
             "reponses": ["ins"], "explication": "in + das = ins (mouvement)."},
            {"type": "qcm", "question": "Quel cas après « wo? »",
             "choix": ["accusatif", "datif", "nominatif"],
             "bonne": 1, "explication": "Wo (position) → datif."},
            {"type": "qcm", "question": "Quelle phrase est correcte avec « legen » et « auf » ?",
             "choix": ["Ich lege das Buch auf dem Tisch.", "Ich lege das Buch auf den Tisch.", "Ich lege das Buch auf der Tisch."],
             "bonne": 1, "explication": "Déplacement → accusatif : auf den Tisch."},
            {"type": "traduction", "question": "Traduis en allemand : « Je suis à la maison. »",
             "reponses": ["Ich bin zu Hause"],
             "explication": "zu Hause = à la maison (position)."},
            {"type": "complete", "question": "Complète : « Er wohnt ___ Berlin. » (à)",
             "reponses": ["in"], "explication": "in + ville, au datif (ici sans article)."},
            {"type": "qcm", "question": "Quelle est la contraction de « in dem » ?",
             "choix": ["im", "ins", "am"],
             "bonne": 0, "explication": "in + dem = im."},
            {"type": "traduction", "question": "Traduis en allemand : « Je rentre à la maison. »",
             "reponses": ["Ich gehe nach Hause"],
             "explication": "nach Hause = vers la maison (mouvement)."},
            {"type": "complete", "question": "Complète : « Der Hund ist ___ dem Tisch. » (sous)",
             "reponses": ["unter"], "explication": "unter + datif : sous."},
            {"type": "qcm", "question": "Quelle préposition signifie « entre » ?",
             "choix": ["neben", "zwischen", "hinter"],
             "bonne": 1, "explication": "zwischen = entre."},
            {"type": "traduction", "question": "Traduis en allemand : « Le livre est sur la table. »",
             "reponses": ["Das Buch liegt auf dem Tisch", "Das Buch ist auf dem Tisch"],
             "explication": "Position : auf dem Tisch."},
            {"type": "complete", "question": "Complète : « Ich fahre ___ Arzt. » (chez le médecin)",
             "reponses": ["zum"], "explication": "zu + dem = zum (datif, mouvement)."},

        ],
    },

    # =====================================================================
    # A1.1 — GRAMMAIRE 6 : les pronoms personnels à l'accusatif
    # =====================================================================
    {
        "cle": "a1-35", "niveau": "A1", "ordre": 35, "minutes": 21,
        "titre": "Les pronoms personnels à l'accusatif",
        "objectif": ("Remplacer un complément d'objet direct par mich, dich, "
                     "ihn, sie, es, uns, euch, sie/Sie."),
        "explication": (
            "Quand on reprend un nom déjà cité, on emploie un pronom à "
            "l'accusatif : mich, dich, ihn, sie, es, uns, euch, sie, Sie. Le "
            "pronom se place juste après le verbe conjugué."
        ),
        "cours": [
            {"titre": "1. La forme des pronoms à l'accusatif",
             "paragraphes": [
                 "Sept pronoms changent à peine : mich (me), dich (te), ihn "
                 "(le), sie (la), es (le neutre), uns (nous), euch (vous "
                 "familier), sie (les), Sie (vous de politesse).",
                 "Seuls « ich → mich », « du → dich », « er → ihn » changent "
                 "vraiment. Les autres sont identiques au nominatif : sie / sie, "
                 "es / es, uns / uns, euch / euch.",
                 "« Sie » de politesse reste « Sie » à l'accusatif et garde sa "
                 "majuscule : « Ich sehe Sie » (je vous vois).",
             ],
             "tableau": {
                 "entetes": ["Nominatif", "Accusatif", "Français"],
                 "lignes": [
                     ["ich", "mich", "me, moi"],
                     ["du", "dich", "te, toi"],
                     ["er", "ihn", "le"],
                     ["sie", "sie", "la"],
                     ["es", "es", "le (neutre)"],
                     ["wir", "uns", "nous"],
                     ["ihr", "euch", "vous (familier)"],
                     ["sie / Sie", "sie / Sie", "les / vous (politesse)"],
                 ],
             }},
            {"titre": "2. Où placer le pronom",
             "paragraphes": [
                 "Le pronom se place juste après le verbe conjugué : « Ich sehe "
                 "ihn », « Ich rufe dich später an ». Il ne part pas en fin de "
                 "phrase comme le nom.",
                 "Si la phrase commence par un adverbe, le pronom reste après le "
                 "verbe : « Heute sehe ich ihn ». C'est la place naturelle, "
                 "avant les autres compléments.",
                 "Avec un verbe séparable, le pronom reste après le verbe "
                 "conjugué et la particule va en fin : « Ich hole dich um acht "
                 "Uhr ab » (je viens te chercher à huit heures).",
             ]},
            {"titre": "3. Accusatif ou datif : ne pas confondre",
             "paragraphes": [
                 "Certains verbes appellent l'accusatif : sehen (voir), kennen "
                 "(connaître), haben (avoir), kaufen (acheter), suchen "
                 "(chercher), brauchen (avoir besoin de), besuchen (rendre "
                 "visite à), fragen (demander à).",
                 "D'autres appellent le datif : helfen (aider), danken "
                 "(remercier), gefallen (plaire), gehören (appartenir à), "
                 "antworten (répondre à). Après eux, on emploie mir, dir, ihm, "
                 "ihr, uns, euch, ihnen, Ihnen.",
                 "Deux verbes à retenir absolument : « Ich helfe dir » (je "
                 "t'aide) et « Das gefällt mir » (cela me plaît). Ce sont des "
                 "datifs, même si le français emploie un objet direct.",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Kennst du ihn? — Ja, ich kenne ihn gut.",
                  "Le connais-tu ? — Oui, je le connais bien.", "ihn = er / le"],
                 ["Ich rufe dich morgen an.",
                  "Je t'appelle demain.", "pronom après le verbe conjugué"],
                 ["Sie besucht uns am Sonntag.",
                  "Elle nous rend visite dimanche.", "uns = nous"],
                 ["Ich verstehe Sie nicht.", "Je ne vous comprends pas.", "Sie de politesse invariable"],
                 ["Das gefällt mir sehr.", "Cela me plaît beaucoup.", "gefallen + datif"],
                 ["Ich helfe dir gern.", "Je t'aide volontiers.", "helfen + datif"],
                 ["Wir sehen euch später.",
                  "Nous vous voyons plus tard.", "euch = vous familier"],
                 ["Ich brauche es nicht.",
                  "Je n'en ai pas besoin.", "es = nom neutre"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« ihn » (lui, masculin accusatif) ne se confondez pas avec « ihm » (lui, datif).",
                 "Le pronom ne va jamais en fin de phrase : après le verbe.",
                 "« helfen », « danken », « gefallen », « gehören » imposent le datif.",
                 "« Sie » (vous) garde toujours la majuscule.",
                 "« euch » = vous au pluriel familier ; « Ihnen » = vous de politesse au datif.",
             ]},
        ],
        "vocabulaire": [
            ("mich", "me / moi", "mikh"),
            ("dich", "te / toi", "dikh"),
            ("ihn", "le (lui)", "in"),
            ("ihm", "lui (datif)", "im"),
            ("uns", "nous", "ouns"),
            ("euch", "vous (familier)", "oïkh"),
            ("kennen", "connaître", "kènèn"),
            ("sehen", "voir", "zéèn"),
            ("helfen", "aider", "hèlfèn"),
            ("danken", "remercier", "dankèn"),
            ("gefallen", "plaire", "guèfalèn"),
            ("brauchen", "avoir besoin de", "braoukhèn"),
            ("abholen", "aller chercher", "aphokholèn"),
            ("die Hilfe", "l'aide", "di hilfè"),
            ("der Freund", "l'ami", "dèr froïnt"),
            ("Kannst du mir helfen?", "Peux-tu m'aider ?", "kanst dou mir hèlfèn"),
        ],
        "phrases": [
            ("Ich sehe ihn jeden Tag.",
             "Je le vois chaque jour.", "ikh zéè in yédèn tak"),
            ("Kannst du mir bitte helfen?",
             "Peux-tu m'aider, s'il vous plaît ?", "kanst dou mir bitè hèlfèn"),
            ("Ich rufe dich später an.",
             "Je t'appelle plus tard.", "ikh roufè dikh chpétèr an"),
            ("Das gefällt mir sehr.",
             "Cela me plaît beaucoup.", "dass guèfèlt mir zér"),
            ("Wir besuchen euch im Sommer.",
             "Nous vous rendons visite en été.", "vir bèzoukhèn oïkh im zomèr"),
            ("Ich danke dir für die Hilfe.",
             "Je te remercie pour l'aide.", "ikh dankè dir für di hilfè"),
            ("Sie kennt uns gut.",
             "Elle nous connaît bien.", "zi kènt ouns gout"),
            ("Ich verstehe Sie nicht.",
             "Je ne vous comprends pas.", "ikh fèrshtéè zi nikht"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Kennst du ___? » (lui, l'homme)",
             "reponses": ["ihn"], "explication": "er → ihn à l'accusatif."},
            {"type": "qcm", "question": "Quel pronom remplace « die Frau » à l'accusatif ?",
             "choix": ["ihn", "sie", "es"],
             "bonne": 1, "explication": "die Frau → sie (identique au nominatif)."},
            {"type": "complete", "question": "Complète : « Kannst du ___ helfen? » (à moi)",
             "reponses": ["mir"], "explication": "helfen impose le datif : mir."},
            {"type": "qcm", "question": "Quelle phrase emploie correctement le pronom « ihn » ?",
             "choix": ["Ich sehe ihn.", "Ich ihn sehe.", "Ich sehe er."],
             "bonne": 0, "explication": "Accusatif de er = ihn, après le verbe."},
            {"type": "traduction", "question": "Traduis en allemand : « Je t'appelle. »",
             "reponses": ["Ich rufe dich an"],
             "explication": "anrufen : particule an en fin de phrase."},
            {"type": "complete", "question": "Complète : « Das gefällt ___ sehr. » (à moi)",
             "reponses": ["mir"], "explication": "gefallen + datif."},
            {"type": "qcm", "question": "Que signifie « euch » ?",
             "choix": ["vous (pluriel familier)", "nous", "vous (politesse)"],
             "bonne": 0, "explication": "euch = ihr à l'accusatif/datif."},
            {"type": "traduction", "question": "Traduis en allemand : « Je le connais bien. »",
             "reponses": ["Ich kenne ihn gut"],
             "explication": "kennen + accusatif : ihn."},
            {"type": "complete", "question": "Complète : « Wir sehen ___ morgen. » (vous, politesse)",
             "reponses": ["Sie"], "explication": "Sie reste Sie à l'accusatif (majuscule)."},
            {"type": "qcm", "question": "Quel verbe demande le datif ?",
             "choix": ["sehen", "helfen", "kaufen"],
             "bonne": 1, "explication": "helfen + datif : Ich helfe dir."},
            {"type": "traduction", "question": "Traduis en allemand : « Il nous rend visite. »",
             "reponses": ["Er besucht uns"],
             "explication": "besuchen + accusatif : uns."},
            {"type": "complete", "question": "Complète : « Ich brauche ___ nicht. » (cela, neutre)",
             "reponses": ["es"], "explication": "Le pronom neutre accusatif est es."},
        ],
    },

    # =====================================================================
    # A1.2 — THÈME 1 : la routine quotidienne
    # =====================================================================
    {
        "cle": "a1-36", "niveau": "A1", "ordre": 36, "minutes": 22,
        "titre": "La routine quotidienne",
        "objectif": ("Raconter sa journée du matin au soir avec les verbes "
                     "pronominaux et les indicateurs de temps."),
        "explication": (
            "La journée se raconte avec des verbes pronominaux (sich duschen, "
            "sich anziehen) et des moments précis (am Morgen, mittags, am "
            "Abend). Le pronom réfléchi se place après le verbe conjugué."
        ),
        "cours": [
            {"titre": "1. Du réveil au coucher : les verbes",
             "tableau": {
                 "entetes": ["Verbe", "Sens", "Exemple (particule séparée)"],
                 "lignes": [
                     ["aufstehen", "se lever", "Ich stehe um sechs Uhr auf."],
                     ["frühstücken", "prendre le petit-déjeuner", "Ich frühstücke in der Küche."],
                     ["sich waschen", "se laver", "Ich wasche mich kalt."],
                     ["sich anziehen", "s'habiller", "Ich ziehe mich schnell an."],
                     ["losfahren", "partir (en véhicule)", "Ich fahre um sieben Uhr los."],
                     ["einschlafen", "s'endormir", "Ich schlafe um elf Uhr ein."],
                 ]},
             "paragraphes": [
                 "Le matin : aufwachen (se réveiller), aufstehen (se lever), "
                 "sich duschen (se doucher), sich waschen (se laver), sich "
                 "anziehen (s'habiller), frühstücken (petit-déjeuner).",
                 "La journée : zur Arbeit gehen (aller au travail), arbeiten "
                 "(travailler), zu Mittag essen (déjeuner), nach Hause kommen "
                 "(rentrer), kochen (cuisiner), fernsehen (regarder la télé).",
                 "Le soir : sich entspannen (se détendre), lesen (lire), "
                 "schlafen gehen (aller dormir), sich hinlegen (s'allonger), "
                 "einschlafen (s'endormir).",
             ]},
            {"titre": "2. Les verbes pronominaux",
             "paragraphes": [
                 "Le pronom réfléchi à l'accusatif : mich, dich, sich, uns, "
                 "euch, sich. « Ich dusche mich » est correct, mais l'usage "
                 "courant emploie plutôt « Ich dusche » sans pronom. En "
                 "revanche « sich anziehen » garde toujours son pronom : « Ich "
                 "ziehe mich an ».",
                 "Beaucoup de verbes de routine sont séparables : aufstehen, "
                 "sich anziehen, fernsehen, einkaufen. La particule part en fin "
                 "de phrase : « Ich stehe um sechs Uhr auf ».",
                 "Le pronom réfléchi se place juste après le verbe conjugué : « "
                 "Ich wasche mich jeden Morgen ». Si la phrase commence par un "
                 "autre élément, il suit le verbe : « Jeden Morgen wasche ich "
                 "mich ».",
             ]},
            {"titre": "3. Les moments de la journée",
             "paragraphes": [
                 "Les moments : am Morgen (le matin), am Vormittag (en fin de "
                 "matinée), mittags (à midi), am Nachmittag (l'après-midi), am "
                 "Abend (le soir), nachts (la nuit).",
                 "Les heures : « um sechs Uhr » (à six heures), « gegen sieben "
                 "Uhr » (vers sept heures), « von acht bis zwölf » (de huit à "
                 "midi). Pour la fréquence : « jeden Tag », « montags » (le "
                 "lundi, chaque lundi), « einmal pro Woche ».",
                 "Pour enchaîner : zuerst (d'abord), dann (ensuite), danach "
                 "(après), schließlich (enfin), normalerweise (normalement). "
                 "Ces mots rendent un récit vivant.",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Ich stehe um sechs Uhr auf und dusche mich.",
                  "Je me lève à six heures et je me douche.", "deux verbes séparables"],
                 ["Normalerweise frühstücke ich um halb acht.",
                  "Normalement, je prends mon petit-déjeuner à 7 h 30.", "habitude"],
                 ["Danach gehe ich zur Arbeit.",
                  "Ensuite, je vais au travail.", "enchaînement"],
                 ["Am Abend sehe ich fern oder lese ich.",
                  "Le soir, je regarde la télévision ou je lis.", "am Abend + deux activités"],
                 ["Ich ziehe mich schnell an.",
                  "Je m'habille rapidement.", "verbe pronominal séparable"],
                 ["Wir essen um zwölf Uhr zu Mittag.",
                  "Nous déjeunons à midi.", "mittags"],
                 ["Sie geht um zehn Uhr schlafen.",
                  "Elle va se coucher à dix heures.", "schlafen gehen"],
                 ["Mein Wecker klingelt um fünf Uhr.",
                  "Mon réveil sonne à cinq heures.", "objet du quotidien"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« aufstehen » est séparable : « Ich stehe … auf ».",
                 "Le pronom réfléchi se place après le verbe conjugué.",
                 "« am Morgen » (le matin) et « morgens » (le matin, habitude) se ressemblent : le second exprime la répétition.",
                 "« schlafen gehen » : l'infinitif est en fin de phrase.",
                 "« Ich bin müde » (je suis fatigué) : müde est un adjectif, pas un nom.",
             ]},
        ],
        "vocabulaire": [
            ("der Wecker", "le réveil", "dèr vèkèr"),
            ("aufstehen", "se lever", "aoufchtéèn"),
            ("sich duschen", "se doucher", "zikh douchèn"),
            ("sich waschen", "se laver", "zikh vachèn"),
            ("sich anziehen", "s'habiller", "zikh antsièn"),
            ("frühstücken", "prendre le petit-déjeuner", "fruchteukèn"),
            ("die Arbeit", "le travail", "di arbaït"),
            ("mittags", "à midi", "mitaks"),
            ("der Feierabend", "la fin de journée", "dèr faïèr-abènt"),
            ("kochen", "cuisiner", "kokhèn"),
            ("fernsehen", "regarder la télévision", "fèrnzéèn"),
            ("schlafen gehen", "aller se coucher", "chlaftène guéèn"),
            ("müde", "fatigué", "mudè"),
            ("der Morgen", "le matin", "dèr morguèn"),
            ("der Abend", "le soir", "dèr abènt"),
            ("pünktlich", "à l'heure", "pounktlikh"),
        ],
        "phrases": [
            ("Ich stehe jeden Tag um sechs Uhr auf.",
             "Je me lève tous les jours à six heures.", "ikh chtéè yédèn tak oum zèks our aouf"),
            ("Danach frühstücke ich mit meiner Familie.",
             "Ensuite, je prends mon petit-déjeuner avec ma famille.", "danakh fruchteukè ikh mit maïnèr familè"),
            ("Ich fahre mit dem Bus zur Arbeit.",
             "Je vais au travail en bus.", "ikh farè mit dém bous tsour arbaït"),
            ("Am Abend koche ich und sehe fern.",
             "Le soir, je cuisine et je regarde la télévision.", "am abènt kokhè ikh ount zéè fèrn"),
            ("Ich gehe um elf Uhr schlafen.",
             "Je vais me coucher à onze heures.", "ikh guéè oum èlf our chlaftène"),
            ("Mein Wecker klingelt um fünf Uhr.",
             "Mon réveil sonne à cinq heures.", "maïn vèkèr klingèlt oum funf our"),
            ("Ich bin heute sehr müde.",
             "Je suis très fatigué aujourd'hui.", "ikh bin hoïtè zér mudè"),
            ("Normalerweise bin ich pünktlich.",
             "Normalement, je suis à l'heure.", "normalèrvaïzè bin ikh pounktlikh"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich stehe um sechs Uhr ___. » (me lever)",
             "reponses": ["auf"], "explication": "aufstehen : particule auf en fin de phrase."},
            {"type": "qcm", "question": "Quel verbe signifie « se doucher » ?",
             "choix": ["sich waschen", "sich duschen", "sich anziehen"],
             "bonne": 1, "explication": "duschen = se doucher ; waschen = se laver."},
            {"type": "traduction", "question": "Traduis en allemand : « Je me lève à sept heures. »",
             "reponses": ["Ich stehe um sieben Uhr auf"],
             "explication": "aufstehen, particule en fin de phrase."},
            {"type": "complete", "question": "Complète : « Am ___ koche ich. » (le soir)",
             "reponses": ["Abend"], "explication": "am Abend = le soir."},
            {"type": "qcm", "question": "Que signifie « pünktlich » ?",
             "choix": ["en retard", "à l'heure", "tôt"],
             "bonne": 1, "explication": "pünktlich = ponctuel, à l'heure."},
            {"type": "traduction", "question": "Traduis en allemand : « Je regarde la télévision. »",
             "reponses": ["Ich sehe fern"],
             "explication": "fernsehen : Ich sehe … fern."},
            {"type": "complete", "question": "Complète : « Er ___ um zehn Uhr ins Bett. » (va)",
             "reponses": ["geht"], "explication": "gehen : er geht ins Bett."},
            {"type": "qcm", "question": "Quel mot introduit une habitude : « le lundi » ?",
             "choix": ["am Montag", "montags", "der Montag"],
             "bonne": 1, "explication": "montags = chaque lundi."},
            {"type": "traduction", "question": "Traduis en allemand : « Je prends mon petit-déjeuner à huit heures. »",
             "reponses": ["Ich frühstücke um acht Uhr", "Ich fruehstuecke um acht Uhr"],
             "explication": "frühstücken, verbe régulier."},
            {"type": "complete", "question": "Complète : « Ich ziehe ___ schnell an. » (me)",
             "reponses": ["mich"], "explication": "sich anziehen : ich ziehe mich an."},
            {"type": "qcm", "question": "Quel enchaînement signifie « ensuite » ?",
             "choix": ["zuerst", "dann", "schließlich"],
             "bonne": 1, "explication": "zuerst (d'abord) → dann (ensuite) → schließlich (enfin)."},
            {"type": "traduction", "question": "Traduis en allemand : « Je suis fatigué. »",
             "reponses": ["Ich bin müde", "Ich bin muede"],
             "explication": "müde = fatigué."},
        ],
    },
]
