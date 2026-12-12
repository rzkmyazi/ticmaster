# -*- coding: utf-8 -*-
"""Chapitre 9 — Meine Wohnung.

Le logement : pièces, meubles, location, prépositions de lieu avec datif et
accusatif, Wechselpräpositionen, et les formules pour louer un appartement.

**Contenu original.** La progression suit celle du chapitre 9 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c09-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Meine Wohnung — Zimmer und Möbel",
        "titre_fr": "Mon appartement — Pièces et meubles",
        "objectifs": [
            "Nommer les pièces et les meubles d'un logement.",
            "Décrire son appartement avec les verbes stehen, liegen, hängen.",
            "Employer les prépositions de lieu avec le datif.",
            "Comprendre une annonce immobilière simple.",
        ],
        "intro": (
            "Décrire son logement, c'est maîtriser le lieu en allemand : les "
            "prépositions **in, auf, an, neben, zwischen, vor, hinter, über, unter** "
            "et les trois verbes qui disent comment les choses se tiennent : "
            "**stehen** (debout), **liegen** (allongé), **hängen** (suspendu). Cette "
            "leçon installe ce trio, indispensable dès qu'on parle d'un appartement."
        ),
        "explication": [
            {
                "titre": "1. Les pièces du logement",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Wohnung, -en** | l'appartement |\n"
                    "| **das Haus, -̈er** | la maison |\n"
                    "| **das Zimmer, -** | la pièce, la chambre |\n"
                    "| **das Wohnzimmer** | le salon |\n"
                    "| **das Schlafzimmer** | la chambre à coucher |\n"
                    "| **die Küche** | la cuisine |\n"
                    "| **das Bad / das Badezimmer** | la salle de bains |\n"
                    "| **die Toilette** | les toilettes |\n"
                    "| **der Flur** | le couloir |\n"
                    "| **der Balkon** | le balcon |\n"
                    "| **der Garten** | le jardin |\n"
                    "| **der Keller** | la cave |\n\n"
                    "On dit **ein Zimmer** pour une chambre quand on loue, et "
                    "**das Schlafzimmer** pour la pièce."
                ),
            },
            {
                "titre": "2. Les meubles",
                "texte": (
                    "| Allemand | Français | Verbe |\n|---|---|---|\n"
                    "| **der Tisch, -e** | la table | steht |\n"
                    "| **der Stuhl, -̈e** | la chaise | steht |\n"
                    "| **das Sofa, -s** | le canapé | steht |\n"
                    "| **das Bett, -en** | le lit | steht |\n"
                    "| **der Schrank, -̈e** | l'armoire | steht |\n"
                    "| **das Regal, -e** | l'étagère | steht |\n"
                    "| **die Lampe, -n** | la lampe | steht / hängt |\n"
                    "| **der Teppich, -e** | le tapis | liegt |\n"
                    "| **das Bild, -er** | le tableau | hängt |\n"
                    "| **der Kühlschrank** | le réfrigérateur | steht |\n\n"
                    "Règle pratique : les meubles **debout** (armoire, table, lit) → "
                    "**stehen**. Ce qui est **posé à plat** (tapis) → **liegen**. Ce "
                    "qui est **suspendu** (tableau aux murs) → **hängen**."
                ),
            },
            {
                "titre": "3. stehen, liegen, hängen — le trio du lieu",
                "texte": (
                    "**stehen** (être debout, se trouver) — irrégulier :\n"
                    "ich stehe, du stehst, er **steht**, wir stehen, ihr steht, sie stehen\n\n"
                    "**liegen** (être allongé, se trouver) — irrégulier :\n"
                    "ich liege, du **liegst**, er **liegt**, wir liegen, ihr liegt, sie liegen\n\n"
                    "**hängen** (être suspendu) — régulier à l'intransitif :\n"
                    "ich hänge, du hängst, er hängt\n\n"
                    "Exemples :\n"
                    "- *Der Tisch **steht** in der Küche.*\n"
                    "- *Der Teppich **liegt** im Wohnzimmer.*\n"
                    "- *Das Bild **hängt** an der Wand.*"
                ),
            },
            {
                "titre": "4. Les prépositions de lieu + datif",
                "texte": (
                    "Pour dire **où** une chose se trouve (pas de mouvement), on emploie "
                    "le **datif** :\n\n"
                    "| Préposition | Sens | Exemple |\n|---|---|---|\n"
                    "| **in** | dans | in der Küche |\n"
                    "| **auf** | sur (sur une surface) | auf dem Tisch |\n"
                    "| **an** | à, contre | an der Wand |\n"
                    "| **neben** | à côté de | neben dem Bett |\n"
                    "| **zwischen** | entre | zwischen dem Sofa und dem Tisch |\n"
                    "| **vor** | devant | vor dem Haus |\n"
                    "| **hinter** | derrière | hinter der Tür |\n"
                    "| **über** | au-dessus de | über dem Sofa |\n"
                    "| **unter** | sous | unter dem Bett |\n\n"
                    "Contractions : **in + dem = im** · **an + dem = am** · "
                    "**in + der = in der** (pas de contraction)."
                ),
            },
            {
                "titre": "5. Comprendre une annonce de location",
                "texte": (
                    "Une annonce allemande (**Immobilienanzeige**) utilise des "
                    "abréviations :\n\n"
                    "- **Zi.** = Zimmer (pièces) : *2 Zi.*\n"
                    "- **qm** ou **m²** = mètres carrés : *55 qm*\n"
                    "- **KM** = Kaltmiete (loyer hors charges)\n"
                    "- **WM** = Warmmiete (loyer charges comprises)\n"
                    "- **NK** = Nebenkosten (charges)\n"
                    "- **Kaution** = caution (souvent 2 à 3 mois de loyer)\n\n"
                    "Annonce type : *2-Zimmer-Wohnung, 55 qm, 3. Stock, Balkon, KM 650 € "
                    "+ NK 120 €, ab 1. Mai.*"
                ),
            },
            {
                "titre": "6. Die Farben — décrire la couleur des choses",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **rot** | rouge |\n"
                    "| **blau** | bleu |\n"
                    "| **grün** | vert |\n"
                    "| **gelb** | jaune |\n"
                    "| **schwarz** | noir |\n"
                    "| **weiß** | blanc |\n"
                    "| **grau** | gris |\n"
                    "| **braun** | marron |\n"
                    "| **orange** | orange |\n"
                    "| **rosa** | rose |\n"
                    "| **lila / violett** | violet |\n"
                    "| **beige** | beige |\n\n"
                    "**Emploi avec le verbe sein** — la couleur se place **après** le "
                    "verbe, sans terminaison :\n"
                    "- *Die Wand ist **weiß**.* — Le mur est blanc.\n"
                    "- *Der Teppich ist **grau**.* — Le tapis est gris.\n"
                    "- *Die Küche ist **blau**.* — La cuisine est bleue.\n"
                    "- *Die Vorhänge sind **grün**.* — Les rideaux sont verts.\n\n"
                    "**Attention** : avec *sein*, l'adjectif ne prend **aucune** "
                    "terminaison, même au pluriel. On ne dit jamais *die Wände sind "
                    "weiß**e***. Les terminaisons n'apparaissent que devant un nom : "
                    "*die weiß**e** Wand* (le mur blanc) — point plus avancé, à voir "
                    "plus tard.\n\n"
                    "**Avec haben / brauchen / mögen** :\n"
                    "- *Ich möchte ein **blaues** Sofa.* (au choix de l'achat, la "
                    "terminaison est celle du neutre accusatif — forme à mémoriser "
                    "telle quelle)\n"
                    "- *Wir brauchen **weiße** Farbe für die Wand.* — Nous avons besoin "
                    "de peinture blanche pour le mur.\n\n"
                    "**La couleur qui sert partout** : **die Farbe, -n** = la couleur ; "
                    "**farbig** = coloré ; **dunkel-** = foncé (*dunkelblau*) ; "
                    "**hell-** = clair (*hellgrün*). Ces deux préfixes se collent "
                    "toujours au nom de couleur.\n\n"
                    "**Repères culturels** : les toits allemands sont souvent **rot** "
                    "(tuiles), les portes d'entrée souvent **grün** dans le nord, et "
                    "la **schwarze Null** (« le zéro noir ») désigne en politique le "
                    "budget équilibré — une expression qu'on entend à la radio."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — logement",
            "points": [
                {"son": "Wohnung", "explication": "« VO-noung » — le w se prononce « v », "
                                                  "et -ung « oung ».",
                 "exemples": ["Wohnung → VO-noung", "wohnen → VO-nen", "Wand → vant"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["Küche → KÜ-che", "Stühle → CHTÜ-le", "für → für"]},
                {"son": "ö", "explication": "Arrondir les lèvres sur un « e ».",
                 "exemples": ["Möbel → MEU-bel", "schön → cheune", "Köln → keuln"]},
                {"son": "ie", "explication": "« i » long.",
                 "exemples": ["Zimmer → TSI-ma", "vier → fir", "die → dii"]},
                {"son": "ch après ü", "explication": "« Küche » : chuintement après le ü.",
                 "exemples": ["Küche → KÜ-che", "Bücher → BÜ-cheu", "sprechen → CHPRÉ-chen"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — logement et meubles",
            "entrees": [
                {"de": "die Wohnung, -en", "fr": "l'appartement",
                 "exemple": "Meine Wohnung ist klein.", "exemple_fr": "Mon appartement est petit."},
                {"de": "das Zimmer, -", "fr": "la pièce, la chambre",
                 "exemple": "Die Wohnung hat zwei Zimmer.", "exemple_fr": "L'appartement a deux pièces."},
                {"de": "das Wohnzimmer, -", "fr": "le salon",
                 "exemple": "Das Wohnzimmer ist groß.", "exemple_fr": "Le salon est grand."},
                {"de": "das Schlafzimmer, -", "fr": "la chambre à coucher",
                 "exemple": "Im Schlafzimmer steht ein Bett.", "exemple_fr": "Dans la chambre, il y a un lit."},
                {"de": "die Küche, -n", "fr": "la cuisine",
                 "exemple": "Ich koche in der Küche.", "exemple_fr": "Je cuisine dans la cuisine."},
                {"de": "das Bad, -̈er", "fr": "la salle de bains",
                 "exemple": "Das Bad ist klein.", "exemple_fr": "La salle de bains est petite."},
                {"de": "der Balkon, -e", "fr": "le balcon",
                 "exemple": "Die Wohnung hat einen Balkon.", "exemple_fr": "L'appartement a un balcon."},
                {"de": "der Tisch, -e", "fr": "la table",
                 "exemple": "Der Tisch steht im Wohnzimmer.", "exemple_fr": "La table est dans le salon."},
                {"de": "der Stuhl, -̈e", "fr": "la chaise",
                 "exemple": "Die Stühle sind neu.", "exemple_fr": "Les chaises sont neuves."},
                {"de": "das Bett, -en", "fr": "le lit",
                 "exemple": "Das Bett ist bequem.", "exemple_fr": "Le lit est confortable."},
                {"de": "der Schrank, -̈e", "fr": "l'armoire",
                 "exemple": "Der Schrank steht im Schlafzimmer.", "exemple_fr": "L'armoire est dans la chambre."},
                {"de": "das Sofa, -s", "fr": "le canapé",
                 "exemple": "Ein Sofa steht im Wohnzimmer.", "exemple_fr": "Un canapé est dans le salon."},
                {"de": "das Regal, -e", "fr": "l'étagère",
                 "exemple": "Die Bücher stehen im Regal.", "exemple_fr": "Les livres sont sur l'étagère."},
                {"de": "die Lampe, -n", "fr": "la lampe",
                 "exemple": "Die Lampe hängt über dem Tisch.", "exemple_fr": "La lampe est suspendue au-dessus de la table."},
                {"de": "der Teppich, -e", "fr": "le tapis",
                 "exemple": "Der Teppich liegt im Flur.", "exemple_fr": "Le tapis est dans le couloir."},
                {"de": "stehen (steht)", "fr": "être debout, se trouver",
                 "exemple": "Das Sofa steht im Wohnzimmer.", "exemple_fr": "Le canapé est dans le salon."},
                {"de": "liegen (liegt)", "fr": "être allongé, se trouver",
                 "exemple": "Der Teppich liegt auf dem Boden.", "exemple_fr": "Le tapis est sur le sol."},
                {"de": "hängen (hängt)", "fr": "être suspendu",
                 "exemple": "Das Bild hängt an der Wand.", "exemple_fr": "Le tableau est au mur."},
                {"de": "die Miete, -n", "fr": "le loyer",
                 "exemple": "Die Miete ist 650 Euro.", "exemple_fr": "Le loyer est de 650 euros."},
                {"de": "die Nebenkosten (pl.)", "fr": "les charges",
                 "exemple": "Die Nebenkosten sind 120 Euro.", "exemple_fr": "Les charges sont de 120 euros."},
                {"de": "rot", "fr": "rouge",
                 "exemple": "Die Wand im Wohnzimmer ist rot.", "exemple_fr": "Le mur du salon est rouge."},
                {"de": "blau", "fr": "bleu",
                 "exemple": "Der Teppich ist blau.", "exemple_fr": "Le tapis est bleu."},
                {"de": "grün", "fr": "vert",
                 "exemple": "Die Vorhänge sind grün.", "exemple_fr": "Les rideaux sont verts."},
                {"de": "gelb", "fr": "jaune",
                 "exemple": "Die Küche ist gelb.", "exemple_fr": "La cuisine est jaune."},
                {"de": "schwarz", "fr": "noir",
                 "exemple": "Das Sofa ist schwarz.", "exemple_fr": "Le canapé est noir."},
                {"de": "weiß", "fr": "blanc",
                 "exemple": "Die Wand im Bad ist weiß.", "exemple_fr": "Le mur de la salle de bains est blanc."},
                {"de": "grau", "fr": "gris",
                 "exemple": "Der Fußboden ist grau.", "exemple_fr": "Le sol est gris."},
                {"de": "braun", "fr": "marron",
                 "exemple": "Der Schrank ist braun.", "exemple_fr": "L'armoire est marron."},
                {"de": "die Farbe, -n", "fr": "la couleur",
                 "exemple": "Welche Farbe hat dein Zimmer?", "exemple_fr": "De quelle couleur est ta chambre ?"},
                {"de": "hell- / dunkel-", "fr": "clair / foncé",
                 "exemple": "Die Wände sind hellgrau.", "exemple_fr": "Les murs sont gris clair."},
                {"de": "die Wandfarbe, -n", "fr": "la couleur du mur (la peinture)",
                 "exemple": "Wir brauchen weiße Wandfarbe.", "exemple_fr": "Nous avons besoin de peinture murale blanche."},
                {"de": "das Fenster, -", "fr": "la fenêtre",
                 "exemple": "Das Fenster ist groß und hell.", "exemple_fr": "La fenêtre est grande et claire."},
            ],
        },
        "erreurs": [
            {"faux": "Der Tisch steht in die Küche.", "juste": "Der Tisch steht in der Küche.",
             "pourquoi": "Pour situer sans mouvement : datif. in + die → in der."},
            {"faux": "Der Teppich steht im Wohnzimmer.", "juste": "Der Teppich liegt im Wohnzimmer.",
             "pourquoi": "Un tapis est posé à plat : liegen, pas stehen."},
            {"faux": "Das Bild steht an der Wand.", "juste": "Das Bild hängt an der Wand.",
             "pourquoi": "Un tableau est suspendu : hängen."},
            {"faux": "Die Küche ist im Zimmer.", "juste": "Die Küche ist ein Zimmer der Wohnung.",
             "pourquoi": "« im Zimmer » convient pour un objet, pas pour une pièce. Une cuisine est une pièce."},
            {"faux": "Die Wände sind weiße.", "juste": "Die Wände sind weiß.",
             "pourquoi": "Après sein, l'adjectif ne prend pas de terminaison, même au pluriel."},
            {"faux": "Die Farbe von dem Wand ist blau.", "juste": "Die Wand ist blau.",
             "pourquoi": "La tournure « die Farbe von … ist » est lourde. On dit simplement que la chose a cette couleur : Die Wand ist blau."},
        ],
        "dialogue": {
            "titre": "Eine Wohnung besichtigen",
            "presentation": ("Une visiteuse cherche un appartement. La propriétaire "
                             "fait visiter. Vouvoiement."),
            "lignes": [
                {"qui": "Frau Krüger", "de": "Hier ist die Wohnung. Wie gefällt sie Ihnen?",
                 "fr": "Voici l'appartement. Comment vous plaît-il ?"},
                {"qui": "Ravaka", "de": "Sie ist sehr schön. Wie viele Zimmer hat sie?",
                 "fr": "Il est très beau. Combien de pièces a-t-il ?"},
                {"qui": "Frau Krüger", "de": "Zwei Zimmer, eine Küche und ein Bad.",
                 "fr": "Deux pièces, une cuisine et une salle de bains."},
                {"qui": "Ravaka", "de": "Und wo steht der Schrank?",
                 "fr": "Et où se trouve l'armoire ?"},
                {"qui": "Frau Krüger", "de": "Im Schlafzimmer, neben dem Bett.",
                 "fr": "Dans la chambre, à côté du lit."},
                {"qui": "Ravaka", "de": "Ich sehe ein Sofa und einen Tisch. Ist das der Wohnbereich?",
                 "fr": "Je vois un canapé et une table. C'est l'espace salon ?"},
                {"qui": "Frau Krüger", "de": "Ja, das Wohnzimmer. Die Lampe hängt über dem Tisch.",
                 "fr": "Oui, le salon. La lampe est suspendue au-dessus de la table."},
                {"qui": "Ravaka", "de": "Gibt es einen Balkon?",
                 "fr": "Y a-t-il un balcon ?"},
                {"qui": "Frau Krüger", "de": "Ja, hinter der Küche. Er ist klein, aber sonnig.",
                 "fr": "Oui, derrière la cuisine. Il est petit, mais ensoleillé."},
                {"qui": "Ravaka", "de": "Und die Miete?",
                 "fr": "Et le loyer ?"},
                {"qui": "Frau Krüger", "de": "650 Euro plus 120 Euro Nebenkosten.",
                 "fr": "650 euros plus 120 euros de charges."},
            ],
            "explications": [
                {"expression": "Wie gefällt sie Ihnen?", "sens": "Comment vous plaît-il ?",
                 "note": "gefallen + datif : Ihnen. sie renvoie à die Wohnung."},
                {"expression": "der Wohnbereich", "sens": "l'espace séjour",
                 "note": "Mot composé : Wohnen + Bereich. Un mot composé allemand prend "
                         "le genre de son dernier élément : das Wohnzimmer, der Bereich."},
                {"expression": "Der Balkon ist sonnig", "sens": "Le balcon est ensoleillé",
                 "note": "sonnig = ensoleillé, de Sonne (le soleil)."},
                {"expression": "plus", "sens": "plus (addition)",
                 "note": "En allemand courant : « 650 plus 120 ». À l'écrit : zuzüglich (zuzgl.)."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Eine Wohnung besichtigen',
                "presentation": (
                    'Une visiteuse cherche un appartement. La propriétaire fait visiter. Vouvoiement.'
                ),
                "lignes": [
                    {"qui": 'Frau Krüger', "de": 'Hier ist die Wohnung. Wie gefällt sie Ihnen?', "fr": "Voici l'appartement. Comment vous plaît-il ?"},
                    {"qui": 'Ravaka', "de": 'Sie ist sehr schön. Wie viele Zimmer hat sie?', "fr": 'Il est très beau. Combien de pièces a-t-il ?'},
                    {"qui": 'Frau Krüger', "de": 'Zwei Zimmer, eine Küche und ein Bad.', "fr": 'Deux pièces, une cuisine et une salle de bains.'},
                    {"qui": 'Ravaka', "de": 'Und wo steht der Schrank?', "fr": "Et où se trouve l'armoire ?"},
                    {"qui": 'Frau Krüger', "de": 'Im Schlafzimmer, neben dem Bett.', "fr": 'Dans la chambre, à côté du lit.'},
                    {"qui": 'Ravaka', "de": 'Ich sehe ein Sofa und einen Tisch. Ist das der Wohnbereich?', "fr": "Je vois un canapé et une table. C'est l'espace salon ?"},
                    {"qui": 'Frau Krüger', "de": 'Ja, das Wohnzimmer. Die Lampe hängt über dem Tisch.', "fr": 'Oui, le salon. La lampe est suspendue au-dessus de la table.'},
                    {"qui": 'Ravaka', "de": 'Gibt es einen Balkon?', "fr": 'Y a-t-il un balcon ?'},
                    {"qui": 'Frau Krüger', "de": 'Ja, hinter der Küche. Er ist klein, aber sonnig.', "fr": 'Oui, derrière la cuisine. Il est petit, mais ensoleillé.'},
                    {"qui": 'Ravaka', "de": 'Und die Miete?', "fr": 'Et le loyer ?'},
                    {"qui": 'Frau Krüger', "de": '650 Euro plus 120 Euro Nebenkosten.', "fr": '650 euros plus 120 euros de charges.'},
                ],
                "explications": [
                    {"expression": 'Wie gefällt sie Ihnen?', "sens": 'Comment vous plaît-il ?', "note": 'gefallen + datif : Ihnen. sie renvoie à die Wohnung.'},
                    {"expression": 'der Wohnbereich', "sens": "l'espace séjour", "note": 'Mot composé : Wohnen + Bereich. Un mot composé allemand prend le genre de son dernier élément : das Wohnzimmer, der Bereich.'},
                    {"expression": 'Der Balkon ist sonnig', "sens": 'Le balcon est ensoleillé', "note": 'sonnig = ensoleillé, de Sonne (le soleil).'},
                    {"expression": 'plus', "sens": 'plus (addition)', "note": "En allemand courant : « 650 plus 120 ». À l'écrit : zuzüglich (zuzgl.)."},
                ],
            },
            {
                "titre": 'In der Wohngemeinschaft — wer räumt auf?',
                "presentation": (
                    'Trois jeunes en colocation décident de la disposition des meubles. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Mia', "de": 'Wo stellen wir das Sofa hin?', "fr": 'Où mettons-nous le canapé ?'},
                    {"qui": 'Jonas', "de": 'Neben das Fenster, würde ich sagen.', "fr": 'À côté de la fenêtre, je dirais.'},
                    {"qui": 'Tovo', "de": 'Aber dann steht es im Weg. Wie wäre es an der Wand?', "fr": 'Mais alors il gêne le passage. Et contre le mur ?'},
                    {"qui": 'Mia', "de": 'Gute Idee. Und der Tisch? Ins Wohnzimmer oder in die Küche?', "fr": 'Bonne idée. Et la table ? Dans le salon ou dans la cuisine ?'},
                    {"qui": 'Jonas', "de": 'In die Küche, da ist mehr Platz.', "fr": 'Dans la cuisine, il y a plus de place là-bas.'},
                    {"qui": 'Tovo', "de": 'Und wo hängen wir das Bild auf?', "fr": 'Et où accrochons-nous le tableau ?'},
                    {"qui": 'Mia', "de": 'Über das Sofa. Das sieht gut aus.', "fr": 'Au-dessus du canapé. Ça rend bien.'},
                    {"qui": 'Jonas', "de": 'Perfekt. Aber zuerst müssen wir aufräumen!', "fr": "Parfait. Mais d'abord, nous devons ranger !"},
                ],
                "explications": [
                    {"expression": 'stellen / legen / hängen (mouvement)', "sens": 'placer, poser, suspendre', "note": "Au mouvement, les mêmes verbes prennent l'ACCUSATIF : Wo stellen wir das Sofa hin? — neben das Fenster."},
                    {"expression": 'hin- / her-', "sens": 'particules de direction', "note": "hin = vers l'éloignement, her = vers soi. « Wohin stellst du es? » → « dahin / hierher »."},
                    {"expression": 'Wie wäre es …?', "sens": 'Et si on … ?', "note": 'Proposition douce : Wie wäre es an der Wand?'},
                    {"expression": 'im Weg stehen', "sens": 'gêner le passage', "note": 'Locution figée : « es steht im Weg » = ça gêne.'},
                ],
            },
        ],
        "resume": (
            "Les pièces : Wohnzimmer, Schlafzimmer, Küche, Bad, Flur, Balkon. Les "
            "meubles avec leur verbe : ce qui est debout **steht** (Tisch, Bett, "
            "Schrank), ce qui est posé **liegt** (Teppich), ce qui est suspendu "
            "**hängt** (Bild, Lampe). Pour situer sans mouvement, on emploie le "
            "**datif** : in der Küche, auf dem Tisch, an der Wand, neben dem Bett. Et "
            "l'annonce : 2 Zi., 55 qm, KM, NK, Kaution."
        ),
        "essentiel": [
            "Wohnzimmer · Schlafzimmer · Küche · Bad · Flur · Balkon",
            "stehen (debout) · liegen (posé) · hängen (suspendu)",
            "Lieu sans mouvement → DATIF : in der Küche, an der Wand, auf dem Tisch",
            "im / am = contractions obligatoires (in dem, an dem)",
            "Annonce : 2 Zi., 55 qm, KM = loyer hors charges, NK = charges",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c09-l02",
        "ordre": 2,
        "minutes": 32,
        "titre_de": "Wo hängt das Bild? — Wechselpräpositionen",
        "titre_fr": "Où est accroché le tableau ? — Les prépositions mixtes",
        "objectifs": [
            "Distinguer le lieu (wo?) et le mouvement (wohin?).",
            "Employer les prépositions mixtes avec le bon cas.",
            "Placer les objets dans une pièce avec stellen, legen, hängen.",
            "Décrire un déménagement.",
        ],
        "intro": (
            "C'est la règle la plus importante du niveau A1 pour décrire un espace : "
            "les neuf prépositions **in, auf, an, neben, zwischen, vor, hinter, über, "
            "unter** prennent le **datif** quand il n'y a pas de mouvement (wo?) et "
            "l'**accusatif** quand il y en a un (wohin?). Cette leçon l'installe par "
            "l'usage, avec des phrases de déménagement."
        ),
        "explication": [
            {
                "titre": "1. Deux questions, deux cas",
                "texte": (
                    "**Wo?** (où ?) → **datif** :\n"
                    "- *Das Bild hängt **an der** Wand.*\n"
                    "- *Der Schlüssel liegt **auf dem** Tisch.*\n\n"
                    "**Wohin?** (vers où ?) → **accusatif** :\n"
                    "- *Ich hänge das Bild **an die** Wand.*\n"
                    "- *Ich lege den Schlüssel **auf den** Tisch.*\n\n"
                    "Test simple : si l'on peut demander « c'est où ? » sans mouvement, "
                    "c'est le datif. Si l'on peut demander « vers où ? », c'est "
                    "l'accusatif."
                ),
            },
            {
                "titre": "2. Les trois verbes du déplacement d'objets",
                "texte": (
                    "| Verbe | Sens | Avec accusatif |\n|---|---|---|\n"
                    "| **stellen** | mettre debout | Ich stelle die Flasche auf **den Tisch**. |\n"
                    "| **legen** | mettre à plat | Ich lege das Buch auf **den Tisch**. |\n"
                    "| **hängen** | accrocher | Ich hänge das Bild an **die Wand**. |\n\n"
                    "Leurs correspondants au lieu (datif) :\n"
                    "- **stehen** : *Die Flasche steht auf **dem** Tisch.*\n"
                    "- **liegen** : *Das Buch liegt auf **dem** Tisch.*\n"
                    "- **hängen** : *Das Bild hängt an **der** Wand.*\n\n"
                    "Attention : **hängen** est le seul verbe qui prend l'accusatif "
                    "quand il signifie « accrocher » et le datif quand il signifie "
                    "« être suspendu »."
                ),
            },
            {
                "titre": "3. Les contractions au datif",
                "texte": (
                    "| Préposition + article | Contraction |\n|---|---|\n"
                    "| in + dem | **im** |\n"
                    "| in + der | in der (pas de contraction) |\n"
                    "| an + dem | **am** |\n"
                    "| an + der | an der |\n"
                    "| vor + dem | **vorm** (oral, familier) |\n"
                    "| hinter + dem | **hinterm** (oral) |\n"
                    "| über + dem | **überm** (oral) |\n"
                    "| unter + dem | **unterm** (oral) |\n\n"
                    "À l'écrit formel, on écrit en deux mots, sauf **im** et **am** qui "
                    "sont obligatoires."
                ),
            },
            {
                "titre": "4. Les prépositions avec l'accusatif",
                "texte": (
                    "Certaines prépositions sont **toujours** à l'accusatif, même sans "
                    "mouvement :\n\n"
                    "- **durch** (à travers) : *durch den Park*\n"
                    "- **für** (pour) : *für den Vater*\n"
                    "- **gegen** (contre) : *gegen die Wand*\n"
                    "- **ohne** (sans) : *ohne den Schlüssel*\n"
                    "- **um** (autour de) : *um das Haus*\n\n"
                    "Et toujours au **datif** :\n"
                    "- **aus** (de) : *aus dem Haus*\n"
                    "- **bei** (chez) : *bei der Mutter*\n"
                    "- **mit** (avec) : *mit dem Freund*\n"
                    "- **nach** (après, vers) : *nach dem Essen*\n"
                    "- **seit** (depuis) : *seit einem Jahr*\n"
                    "- **von** (de) : *von dem Bahnhof*\n"
                    "- **zu** (vers) : *zu der Schule*"
                ),
            },
            {
                "titre": "5. Décrire un déménagement",
                "texte": (
                    "Le vocabulaire du déménagement :\n\n"
                    "- **der Umzug** — le déménagement\n"
                    "- **umziehen** (séparable) — déménager : *Ich ziehe im Mai um.*\n"
                    "- **die Kiste, die Kisten** — les cartons\n"
                    "- **tragen** (trägt) — porter : *Ich trage die Kisten.*\n"
                    "- **die Möbel (pl.)** — les meubles\n"
                    "- **einrichten** — meubler, aménager\n"
                    "- **die Wand, -̈e** — le mur\n"
                    "- **der Boden** — le sol, le plancher\n"
                    "- **die Decke, -n** — le plafond (aussi : la couverture)\n\n"
                    "Phrases : *Ich ziehe nächsten Monat um.* · *Wir stellen die Möbel "
                    "ins Wohnzimmer.* · *Die Kisten stehen im Flur.*"
                ),
            },
            {
                "titre": "6. Eine Einladung beantworten — répondre à une invitation",
                "texte": (
                    "Après un déménagement, la coutume allemande est d'organiser une "
                    "**Einweihungsparty** (pendaison de crémaillère). On reçoit un "
                    "carton, un message ou un e-mail — et il faut y répondre, "
                    "rapidement et poliment.\n\n"
                    "**Une invitation type**\n"
                    "*Liebe(r) …, wir haben eine neue Wohnung! Am Samstag, den 14. "
                    "Juni, feiern wir unsere Einweihungsparty. Wir fangen um 19 Uhr an. "
                    "Bring bitte gute Laune mit! Adresse: Rosenweg 12, 3. Stock. "
                    "Bitte antworte bis zum 10. Juni. Liebe Grüße, Mia und Jonas*\n\n"
                    "**Accepter**\n"
                    "- **Vielen Dank für die Einladung! Ich komme sehr gern.**\n"
                    "- *Ich freue mich schon darauf.* — Je m'en réjouis déjà.\n"
                    "- *Soll ich etwas mitbringen?* — Dois-je apporter quelque chose ?\n"
                    "- *Ich bringe einen Kuchen mit.* — J'apporte un gâteau.\n\n"
                    "**Décliner poliment** — la structure en trois temps : remercier, "
                    "s'excuser avec une raison, proposer autre chose.\n"
                    "- **Vielen Dank für die Einladung. Leider kann ich nicht kommen, "
                    "weil ich an diesem Wochenende arbeiten muss.**\n"
                    "- *Das ist wirklich schade.* — C'est vraiment dommage.\n"
                    "- *Ich wünsche euch viel Spaß!* — Je vous souhaite beaucoup de plaisir !\n"
                    "- *Wir sehen uns bald, oder?* — On se voit bientôt, non ?\n\n"
                    "**Point culturel** : décliner une invitation sans donner de raison "
                    "paraît impoli. La raison n'a pas besoin d'être grave — « parce que "
                    "je travaille » suffit — mais elle doit être **dite**. Et "
                    "**antworte bis zum …** est à prendre au sérieux : une réponse "
                    "après la date indiquée est un manquement réel, pas un détail.\n\n"
                    "**Le vocabulaire de la réponse** : *die Zusage* (l'acceptation), "
                    "*die Absage* (le refus), *zusagen / absagen* (accepter / "
                    "décliner), *das Geschenk* (le cadeau), *der Kuchen* (le gâteau), "
                    "*die Getränke* (les boissons)."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — prépositions",
            "points": [
                {"son": "über", "explication": "« Ü-ba » — le r final devient un a léger.",
                 "exemples": ["über → Ü-ba", "unter → OUN-ta", "neben → NÉ-ben"]},
                {"son": "zwischen", "explication": "« TSVI-chen » — le z se prononce ts.",
                 "exemples": ["zwischen → TSVI-chen", "zwei → tswaï", "zwanzig → TSVAN-tsig"]},
                {"son": "ch après i", "explication": "Chuintement doux.",
                 "exemples": ["zwischen → TSVI-chen", "ich → ih-ch", "gleich → glaï-ch"]},
                {"son": "hinter", "explication": "« HIN-ta » — le h initial est soufflé.",
                 "exemples": ["hinter → HIN-ta", "heute → HOÏ-te", "Haus → haouss"]},
                {"son": "ä", "explication": "« è » ouvert.",
                 "exemples": ["hängt → hèngt", "Wände → VÈN-de", "spät → chpète"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — lieu et mouvement",
            "entrees": [
                {"de": "die Wand, -̈e", "fr": "le mur",
                 "exemple": "Das Bild hängt an der Wand.", "exemple_fr": "Le tableau est au mur."},
                {"de": "der Boden, -̈", "fr": "le sol",
                 "exemple": "Der Teppich liegt auf dem Boden.", "exemple_fr": "Le tapis est sur le sol."},
                {"de": "die Decke, -n", "fr": "le plafond, la couverture",
                 "exemple": "Die Lampe hängt an der Decke.", "exemple_fr": "La lampe est suspendue au plafond."},
                {"de": "das Fenster, -", "fr": "la fenêtre",
                 "exemple": "Das Sofa steht neben dem Fenster.", "exemple_fr": "Le canapé est à côté de la fenêtre."},
                {"de": "die Tür, -en", "fr": "la porte",
                 "exemple": "Der Schlüssel liegt vor der Tür.", "exemple_fr": "La clé est devant la porte."},
                {"de": "stellen (stellt)", "fr": "mettre debout, placer",
                 "exemple": "Ich stelle die Flasche auf den Tisch.", "exemple_fr": "Je mets la bouteille sur la table."},
                {"de": "legen (legt)", "fr": "poser (à plat)",
                 "exemple": "Ich lege das Buch auf den Tisch.", "exemple_fr": "Je pose le livre sur la table."},
                {"de": "hängen (hängt) transitif", "fr": "accrocher",
                 "exemple": "Ich hänge das Bild an die Wand.", "exemple_fr": "J'accroche le tableau au mur."},
                {"de": "der Schlüssel, -", "fr": "la clé",
                 "exemple": "Wo ist mein Schlüssel?", "exemple_fr": "Où est ma clé ?"},
                {"de": "die Flasche, -n", "fr": "la bouteille",
                 "exemple": "Die Flasche steht auf dem Tisch.", "exemple_fr": "La bouteille est sur la table."},
                {"de": "der Umzug, -̈e", "fr": "le déménagement",
                 "exemple": "Der Umzug ist nächsten Monat.", "exemple_fr": "Le déménagement est le mois prochain."},
                {"de": "umziehen (zieht um)", "fr": "déménager",
                 "exemple": "Ich ziehe im Mai um.", "exemple_fr": "Je déménage en mai."},
                {"de": "die Kiste, -n", "fr": "la caisse, le carton",
                 "exemple": "Die Kisten stehen im Flur.", "exemple_fr": "Les cartons sont dans le couloir."},
                {"de": "tragen (trägt)", "fr": "porter",
                 "exemple": "Ich trage die Kisten.", "exemple_fr": "Je porte les cartons."},
                {"de": "einrichten (richtet ein)", "fr": "meubler, aménager",
                 "exemple": "Wir richten die Wohnung ein.", "exemple_fr": "Nous aménageons l'appartement."},
                {"de": "die Möbel (pl.)", "fr": "les meubles",
                 "exemple": "Die Möbel sind neu.", "exemple_fr": "Les meubles sont neufs."},
                {"de": "neben", "fr": "à côté de",
                 "exemple": "Neben dem Bett steht ein Schrank.", "exemple_fr": "À côté du lit se trouve une armoire."},
                {"de": "zwischen", "fr": "entre",
                 "exemple": "Der Tisch steht zwischen den Stühlen.", "exemple_fr": "La table est entre les chaises."},
                {"de": "gegenüber", "fr": "en face de",
                 "exemple": "Die Küche ist gegenüber dem Bad.", "exemple_fr": "La cuisine est en face de la salle de bains."},
                {"de": "die Ecke, -n", "fr": "le coin",
                 "exemple": "Das Regal steht in der Ecke.", "exemple_fr": "L'étagère est dans le coin."},
                {"de": "die Einladung, -en", "fr": "l'invitation",
                 "exemple": "Danke für die Einladung!", "exemple_fr": "Merci pour l'invitation !"},
                {"de": "einladen (lädt ein)", "fr": "inviter",
                 "exemple": "Wir laden alle Nachbarn ein.", "exemple_fr": "Nous invitons tous les voisins."},
                {"de": "die Einweihungsparty, -s", "fr": "la pendaison de crémaillère",
                 "exemple": "Am Samstag ist unsere Einweihungsparty.",
                 "exemple_fr": "Samedi, c'est notre pendaison de crémaillère."},
                {"de": "zusagen (sagt zu)", "fr": "accepter (une invitation)",
                 "exemple": "Ich sage gern zu.", "exemple_fr": "J'accepte volontiers."},
                {"de": "absagen (sagt ab)", "fr": "décliner, annuler",
                 "exemple": "Leider muss ich absagen.", "exemple_fr": "Malheureusement, je dois décliner."},
                {"de": "die Zusage, -n", "fr": "l'acceptation",
                 "exemple": "Danke für die Zusage!", "exemple_fr": "Merci pour votre acceptation !"},
                {"de": "die Absage, -n", "fr": "le refus",
                 "exemple": "Wir haben drei Absagen bekommen.", "exemple_fr": "Nous avons reçu trois refus."},
                {"de": "Ich komme sehr gern.", "fr": "Je viens avec grand plaisir.",
                 "exemple": "Vielen Dank! Ich komme sehr gern.", "exemple_fr": "Merci beaucoup ! Je viens avec plaisir."},
                {"de": "Leider kann ich nicht kommen.", "fr": "Malheureusement, je ne peux pas venir.",
                 "exemple": "Leider kann ich nicht kommen, ich arbeite.", "exemple_fr": "Je ne peux pas venir, je travaille."},
                {"de": "Soll ich etwas mitbringen?", "fr": "Dois-je apporter quelque chose ?",
                 "exemple": "Soll ich etwas mitbringen? Ein Salat?", "exemple_fr": "Dois-je apporter quelque chose ? Une salade ?"},
                {"de": "Ich freue mich darauf.", "fr": "Je m'en réjouis.",
                 "exemple": "Ich freue mich schon darauf!", "exemple_fr": "Je m'en réjouis déjà !"},
                {"de": "die Adresse, -n", "fr": "l'adresse",
                 "exemple": "Die Adresse ist Rosenweg 12.", "exemple_fr": "L'adresse est Rosenweg 12."},
            ],
        },
        "erreurs": [
            {"faux": "Ich stelle die Flasche auf dem Tisch.", "juste": "Ich stelle die Flasche auf den Tisch.",
             "pourquoi": "Il y a un mouvement (je pose) : accusatif → auf den Tisch."},
            {"faux": "Die Flasche steht auf den Tisch.", "juste": "Die Flasche steht auf dem Tisch.",
             "pourquoi": "Il n'y a pas de mouvement (elle est là) : datif → auf dem Tisch."},
            {"faux": "Ich lege das Buch auf dem Bett.", "juste": "Ich lege das Buch auf das Bett.",
             "pourquoi": "legen implique un mouvement vers : accusatif → auf das Bett."},
            {"faux": "Ich ziehe um im Mai in der neuen Wohnung.", "juste": "Ich ziehe im Mai in die neue Wohnung.",
             "pourquoi": "umziehen vers un nouveau lieu : accusatif → in die neue Wohnung."},
            {"faux": "Leider ich kann nicht kommen.", "juste": "Leider kann ich nicht kommen.",
             "pourquoi": "Leider en tête de phrase occupe la position 1 : le verbe vient ensuite, puis le sujet (inversion)."},
            {"faux": "Ich sage ab, weil keine Zeit.", "juste": "Ich sage ab, weil ich keine Zeit habe.",
             "pourquoi": "weil est une conjonction : elle exige une proposition complète, avec le verbe conjugué à la fin."},
        ],
        "dialogue": {
            "titre": "Ein Umzug in Hamburg",
            "presentation": ("Deux amis aident un troisième à déménager. Ils placent "
                             "les meubles. Tutoiement."),
            "lignes": [
                {"qui": "Tovo", "de": "Wo stellen wir den Schrank hin?",
                 "fr": "Où mettons-nous l'armoire ?"},
                {"qui": "Jonas", "de": "Ins Schlafzimmer, an die Wand links.",
                 "fr": "Dans la chambre, contre le mur de gauche."},
                {"qui": "Tovo", "de": "Und die Kisten mit den Büchern?",
                 "fr": "Et les cartons avec les livres ?"},
                {"qui": "Mia", "de": "Stell sie ins Regal, neben das Fenster.",
                 "fr": "Mets-les sur l'étagère, à côté de la fenêtre."},
                {"qui": "Tovo", "de": "Das Sofa kommt ins Wohnzimmer, oder?",
                 "fr": "Le canapé va dans le salon, non ?"},
                {"qui": "Mia", "de": "Ja. Vor das Fenster, da ist es hell.",
                 "fr": "Oui. Devant la fenêtre, il y a de la lumière là-bas."},
                {"qui": "Jonas", "de": "Und wo hängen wir das Bild auf?",
                 "fr": "Et où accrochons-nous le tableau ?"},
                {"qui": "Tovo", "de": "Über das Sofa. Dann sieht es gemütlich aus.",
                 "fr": "Au-dessus du canapé. Ça aura l'air confortable."},
                {"qui": "Mia", "de": "Super. Aber zuerst trinken wir einen Kaffee!",
                 "fr": "Super. Mais d'abord, on boit un café !"},
            ],
            "explications": [
                {"expression": "Wo stellen wir … hin?", "sens": "Où mettons-nous … ?",
                 "note": "hin- séparable : stellen + hin. Le verbe au mouvement prend "
                         "l'accusatif."},
                {"expression": "Stell sie ins Regal", "sens": "Mets-les sur l'étagère",
                 "note": "sie = les cartons (pluriel, accusatif, identique au nominatif)."},
                {"expression": "hell", "sens": "clair, lumineux",
                 "note": "Contraire : dunkel. S'emploie pour une pièce ou une couleur."},
                {"expression": "gemütlich", "sens": "confortable, cosy",
                 "note": "Un mot très allemand, sans équivalent exact : confortable et "
                         "chaleureux à la fois."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Ein Umzug in Hamburg',
                "presentation": (
                    'Deux amis aident un troisième à déménager. Ils placent les meubles. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Tovo', "de": 'Wo stellen wir den Schrank hin?', "fr": "Où mettons-nous l'armoire ?"},
                    {"qui": 'Jonas', "de": 'Ins Schlafzimmer, an die Wand links.', "fr": 'Dans la chambre, contre le mur de gauche.'},
                    {"qui": 'Tovo', "de": 'Und die Kisten mit den Büchern?', "fr": 'Et les cartons avec les livres ?'},
                    {"qui": 'Mia', "de": 'Stell sie ins Regal, neben das Fenster.', "fr": "Mets-les sur l'étagère, à côté de la fenêtre."},
                    {"qui": 'Tovo', "de": 'Das Sofa kommt ins Wohnzimmer, oder?', "fr": 'Le canapé va dans le salon, non ?'},
                    {"qui": 'Mia', "de": 'Ja. Vor das Fenster, da ist es hell.', "fr": 'Oui. Devant la fenêtre, il y a de la lumière là-bas.'},
                    {"qui": 'Jonas', "de": 'Und wo hängen wir das Bild auf?', "fr": 'Et où accrochons-nous le tableau ?'},
                    {"qui": 'Tovo', "de": 'Über das Sofa. Dann sieht es gemütlich aus.', "fr": "Au-dessus du canapé. Ça aura l'air confortable."},
                    {"qui": 'Mia', "de": 'Super. Aber zuerst trinken wir einen Kaffee!', "fr": "Super. Mais d'abord, on boit un café !"},
                ],
                "explications": [
                    {"expression": 'Wo stellen wir … hin?', "sens": 'Où mettons-nous … ?', "note": "hin- séparable : stellen + hin. Le verbe au mouvement prend l'accusatif."},
                    {"expression": 'Stell sie ins Regal', "sens": "Mets-les sur l'étagère", "note": 'sie = les cartons (pluriel, accusatif, identique au nominatif).'},
                    {"expression": 'hell', "sens": 'clair, lumineux', "note": "Contraire : dunkel. S'emploie pour une pièce ou une couleur."},
                    {"expression": 'gemütlich', "sens": 'confortable, cosy', "note": 'Un mot très allemand, sans équivalent exact : confortable et chaleureux à la fois.'},
                ],
            },
            {
                "titre": 'Wo ist denn mein Schlüssel?',
                "presentation": (
                    'Un jeune cherche ses affaires dans un appartement en désordre. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Tovo', "de": 'Mia, hast du meinen Schlüssel gesehen?', "fr": 'Mia, tu as vu ma clé ?'},
                    {"qui": 'Mia', "de": 'Liegt er nicht auf dem Tisch im Flur?', "fr": "Il n'est pas posé sur la table dans le couloir ?"},
                    {"qui": 'Tovo', "de": 'Nein, da liegt nur die Post.', "fr": "Non, il n'y a que le courrier là-bas."},
                    {"qui": 'Mia', "de": 'Schau mal unter dem Sofa!', "fr": 'Regarde donc sous le canapé !'},
                    {"qui": 'Tovo', "de": 'Nein. Und in der Jacke?', "fr": 'Non. Et dans la veste ?'},
                    {"qui": 'Mia', "de": 'Deine Jacke hängt hinter der Tür.', "fr": 'Ta veste est suspendue derrière la porte.'},
                    {"qui": 'Tovo', "de": 'Ich habe ihn! Er steckt in der Tasche!', "fr": "Je l'ai ! Il est dans la poche !"},
                    {"qui": 'Mia', "de": 'Endlich. Du verlierst alles, wirklich alles!', "fr": 'Enfin. Tu perds tout, vraiment tout !'},
                ],
                "explications": [
                    {"expression": 'Liegt er nicht auf dem Tisch?', "sens": "Il n'est pas sur la table ?", "note": 'Question négative, à laquelle on peut répondre « doch » (« si »).'},
                    {"expression": 'Schau mal', "sens": 'Regarde donc', "note": 'Impératif de schauen + mal, particule qui adoucit.'},
                    {"expression": 'in der Tasche stecken', "sens": 'être dans la poche (coincé)', "note": 'stecken = être coincé, enfoncé. Plus précis que sein.'},
                ],
            },
        ],
        "resume": (
            "Les neuf prépositions mixtes prennent le **datif** sans mouvement (wo?) et "
            "l'**accusatif** avec mouvement (wohin?). **wo?** → stehen, liegen, hängen "
            "+ datif. **wohin?** → stellen, legen, hängen + accusatif. Contractions : "
            "im, am. Prépositions toujours à l'accusatif : durch, für, gegen, ohne, um. "
            "Toujours au datif : aus, bei, mit, nach, seit, von, zu."
        ),
        "essentiel": [
            "wo? → DATIF (Das Bild hängt an der Wand)",
            "wohin? → ACCUSATIF (Ich hänge das Bild an die Wand)",
            "stehen/liegen/hängen (lieu) ↔ stellen/legen/hängen (mouvement)",
            "im / am = in dem / an dem (obligatoires)",
            "Toujours accusatif : durch, für, gegen, ohne, um",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c09-l03",
        "ordre": 3,
        "minutes": 30,
        "titre_de": "Wohnungssuche — suchen, mieten, verstehen",
        "titre_fr": "Chercher un logement — chercher, louer, comprendre",
        "objectifs": [
            "Chercher un logement et comprendre une annonce.",
            "Téléphoner à un bailleur et poser les bonnes questions.",
            "Employer le vocabulaire du contrat et des formalités.",
            "Comprendre les règles de la colocation allemande (WG).",
        ],
        "intro": (
            "Trouver un logement en Allemagne est un vrai parcours : les annonces "
            "utilisent des abréviations, le **WG** (colocation) est une institution, "
            "et une **Kaution** peut atteindre trois mois de loyer. Cette leçon donne "
            "les mots et les questions à poser — celles qui évitent les mauvaises "
            "surprises."
        ),
        "explication": [
            {
                "titre": "1. Chercher — les formules",
                "texte": (
                    "**Annonce :**\n"
                    "- *Ich suche eine Wohnung.* — Je cherche un appartement.\n"
                    "- *Ich suche ein Zimmer in einer WG.* — Je cherche une chambre en colocation.\n"
                    "- *2 Zimmer, Küche, Bad.*\n\n"
                    "**Questions au bailleur :**\n"
                    "- **Ist die Wohnung noch frei?** — L'appartement est-il encore libre ?\n"
                    "- **Wie hoch ist die Miete?** — Quel est le loyer ?\n"
                    "- **Was ist in den Nebenkosten enthalten?** — Qu'est-ce qui est "
                    "inclus dans les charges ?\n"
                    "- **Wie hoch ist die Kaution?** — Quel est le montant de la caution ?\n"
                    "- **Ab wann ist die Wohnung frei?** — À partir de quand est-elle libre ?\n"
                    "- **Ist die Küche eingerichtet?** — La cuisine est-elle équipée ?\n"
                    "- **Sind Haustiere erlaubt?** — Les animaux sont-ils permis ?"
                ),
            },
            {
                "titre": "2. Le vocabulaire du contrat",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Mietvertrag** | le contrat de location |\n"
                    "| **der Vermieter** | le bailleur |\n"
                    "| **der Mieter** | le locataire |\n"
                    "| **die Kaution** | la caution |\n"
                    "| **die Nebenkosten** | les charges |\n"
                    "| **die Warmmiete** | le loyer charges comprises |\n"
                    "| **die Kaltmiete** | le loyer hors charges |\n"
                    "| **die Übergabe** | l'état des lieux (remise des clés) |\n"
                    "| **die Kündigung** | la résiliation |\n"
                    "| **die Anmeldung** | l'enregistrement en mairie |\n\n"
                    "**Important :** en Allemagne, on doit s'enregistrer à la mairie "
                    "(**Anmeldung**) dans les deux semaines après le déménagement. Ce "
                    "papier est indispensable pour ouvrir un compte, obtenir un numéro "
                    "fiscal, etc."
                ),
            },
            {
                "titre": "3. La colocation — die WG",
                "texte": (
                    "**WG** = Wohngemeinschaft (colocation). C'est un mode de logement "
                    "très répandu chez les étudiants.\n\n"
                    "| Allemand | Français |\n"
                    "|---|---|\n"
                    "| **die WG** | la colocation |\n"
                    "| **der Mitbewohner / die Mitbewohnerin** | le/la colocataire |\n"
                    "| **das WG-Zimmer** | la chambre en colocation |\n"
                    "| **die WG-Küche** | la cuisine commune |\n"
                    "| **der Putzplan** | le planning de ménage |\n\n"
                    "Questions typiques d'une visite de WG : *Wie ist die Stimmung in "
                    "der WG?* (quelle est l'ambiance ?) · *Gibt es einen Putzplan?* · "
                    "*Wie werden die Kosten geteilt?* (comment les frais sont-ils partagés ?)"
                ),
            },
            {
                "titre": "4. Les règles du logement en Allemagne",
                "texte": (
                    "Points qui surprennent souvent :\n\n"
                    "1. **Le dimanche est calme** : pas de perceuse, pas de lessive "
                    "bruyante. Le **Ruhetag** (jour de repos) est une règle sociale.\n"
                    "2. **La cuisine peut être vide** : souvent, le locataire précédent "
                    "revend sa cuisine équipée (**Einbauküche**).\n"
                    "3. **Le tri des déchets est obligatoire** : Papier, Verpackung "
                    "(plastique/métal), Bio, Restmüll, Glas par couleur.\n"
                    "4. **La fenêtre se ferme à l'allemande** : elle s'incline "
                    "(**kippen**) ou s'ouvre en grand.\n"
                    "5. **L'aération** : on aère en grand 5 minutes plusieurs fois par "
                    "jour (**Stoßlüften**), plutôt que d'ouvrir en continu."
                ),
            },
            {
                "titre": "5. Les formalités après le déménagement",
                "texte": (
                    "Dans l'ordre :\n\n"
                    "1. **Anmeldung** à la mairie (Bürgeramt) — obligatoire sous deux semaines\n"
                    "2. **Compte bancaire** — souvent exigé pour le prélèvement du loyer\n"
                    "3. **Électricité** — choisir un fournisseur (Stromanbieter)\n"
                    "4. **Assurance habitation** (Hausratversicherung) — facultative "
                    "mais recommandée\n"
                    "5. **Internet** — commander un accès, compter plusieurs semaines\n\n"
                    "Phrases utiles : *Ich möchte mich anmelden.* · *Wo ist das "
                    "Bürgeramt?* · *Welche Unterlagen brauche ich?* (quels documents "
                    "faut-il ?)"
                ),
            },
            {
                "titre": "6. Wohnformen — les formes de logement en Allemagne",
                "texte": (
                    "Le mot **die Wohnform, -en** désigne le type de logement. Il "
                    "structure les annonces et les conversations.\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Mietwohnung, -en** | l'appartement loué |\n"
                    "| **die Eigentumswohnung, -en** | l'appartement en propriété |\n"
                    "| **das Einfamilienhaus, -̈er** | la maison individuelle |\n"
                    "| **das Mehrfamilienhaus** | l'immeuble d'habitation |\n"
                    "| **die WG** (Wohngemeinschaft) | la colocation |\n"
                    "| **das Studentenwohnheim, -e** | la résidence universitaire |\n"
                    "| **das Apartment, -s** | le studio |\n"
                    "| **die Altbauwohnung, -en** | l'appartement ancien (avant 1949) |\n"
                    "| **der Neubau, -ten** | la construction neuve |\n"
                    "| **das Reihenhaus, -̈er** | la maison mitoyenne |\n\n"
                    "**Deux notions culturelles qui reviennent partout** :\n"
                    "1. **der Altbau** — immeuble ancien, plafonds hauts, moulures, "
                    "parquet. Très recherché, plus cher. S'oppose à **der Neubau**, "
                    "neuf et fonctionnel.\n"
                    "2. **die Genossenschaft** — coopérative d'habitation. On en devient "
                    "membre (**Mitglied**), on paie une part sociale, et le loyer reste "
                    "modéré. C'est un pilier du logement abordable en Allemagne, "
                    "souvent méconnu des arrivants.\n\n"
                    "**Autres mots utiles** : *der Quadratmeter* (le mètre carré, "
                    "noté **qm** dans les annonces), *die Zimmerzahl* (le nombre de "
                    "pièces), *der Stock / die Etage* (l'étage), *der Aufzug* "
                    "(l'ascenseur), *die Terrasse* (la terrasse), *der Stellplatz* "
                    "(la place de parking).\n\n"
                    "**Phrases de description** : *Ich wohne in einer Altbauwohnung im "
                    "dritten Stock.* · *Wir haben eine Dreizimmerwohnung mit Balkon.* · "
                    "*Das ist ein Reihenhaus mit kleinem Garten.*"
                ),
            },
            {
                "titre": "7. Gefallen und Missfallen — exprimer son goût",
                "texte": (
                    "**gefallen** est le verbe de l'appréciation esthétique : « plaire "
                    "à ». Sa construction surprend, car **ce qui plaît est sujet** et "
                    "**la personne est au datif**.\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **Die Wohnung gefällt mir.** | L'appartement me plaît. |\n"
                    "| **Die Farben gefallen mir.** | Les couleurs me plaisent. |\n"
                    "| **Das Zimmer gefällt mir nicht.** | La chambre ne me plaît pas. |\n"
                    "| **Wie gefällt dir Hamburg?** | Comment trouves-tu Hambourg ? |\n"
                    "| **Hat es Ihnen gefallen?** | Cela vous a-t-il plu ? |\n\n"
                    "**Le piège** : on ne dit pas *Ich gefalle die Wohnung*. Le sujet est "
                    "la chose. Comparez avec l'anglais *I like it* ou le français "
                    "*ça me plaît* : c'est cette dernière structure qu'il faut calquer.\n\n"
                    "**Les pronoms au datif** : mir, dir, ihm, ihr, uns, euch, ihnen / "
                    "Ihnen.\n"
                    "- *Das Zimmer gefällt **mir**.*\n"
                    "- *Wie gefällt **dir** die Küche?*\n"
                    "- *Die Lage gefällt **uns** sehr.*\n\n"
                    "**Exprimer le mécontentement** — plusieurs degrés :\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **Das gefällt mir nicht.** | Ça ne me plaît pas. |\n"
                    "| **Das ist nicht mein Geschmack.** | Ce n'est pas mon goût. |\n"
                    "| **Das ist mir zu klein / zu dunkel.** | C'est trop petit / trop sombre pour moi. |\n"
                    "| **Die Lage ist ein Problem.** | L'emplacement pose problème. |\n"
                    "| **Ich bin nicht zufrieden.** | Je ne suis pas satisfait(e). |\n\n"
                    "**Nuance utile** : *zu* + adjectif signifie « trop » — *zu teuer* "
                    "(trop cher), *zu laut* (trop bruyant), *zu weit* (trop loin). C'est "
                    "la tournure polie pour refuser : *Es ist mir zu teuer.* plutôt que "
                    "*Es ist teuer.*\n\n"
                    "**L'inverse** : *Ich mag …* (j'aime bien) s'emploie avec un objet "
                    "direct : *Ich mag die Wohnung.* Les deux verbes coexistent, mais "
                    "*gefallen* insiste sur l'apparence et *mögen* sur le goût personnel."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — location",
            "points": [
                {"son": "Miete", "explication": "« MI-te » — ie long.",
                 "exemples": ["Miete → MI-te", "mieten → MI-ten", "Vermieter → fèr-MI-ta"]},
                {"son": "Kaution", "explication": "« kaou-TSION » — le t se prononce ts.",
                 "exemples": ["Kaution → kaou-TSION", "Nation → na-TSION", "Aktion → ak-TSION"]},
                {"son": "WG", "explication": "Se prononce « vé-gué », lettre par lettre.",
                 "exemples": ["WG → vé-gué", "BRD → bé-èr-dé", "USA → ou-èss-a"]},
                {"son": "ü / ö", "explication": "Deux umlauts fréquents ici.",
                 "exemples": ["Kündigung → KÜN-di-goung", "Möbel → MEU-bel", "für → für"]},
                {"son": "Vermieter", "explication": "« fèr-MI-ta » — le V se prononce f.",
                 "exemples": ["Vermieter → fèr-MI-ta", "Vertrag → fèr-TRAK", "vier → fir"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — location",
            "entrees": [
                {"de": "mieten (mietet)", "fr": "louer (en tant que locataire)",
                 "exemple": "Ich miete eine Wohnung.", "exemple_fr": "Je loue un appartement."},
                {"de": "vermieten (vermietet)", "fr": "louer (en tant que bailleur)",
                 "exemple": "Er vermietet zwei Wohnungen.", "exemple_fr": "Il loue deux appartements."},
                {"de": "der Vermieter, -", "fr": "le bailleur",
                 "exemple": "Der Vermieter ist freundlich.", "exemple_fr": "Le bailleur est aimable."},
                {"de": "der Mieter, -", "fr": "le locataire",
                 "exemple": "Der Mieter zahlt die Miete.", "exemple_fr": "Le locataire paie le loyer."},
                {"de": "die Kaution, -en", "fr": "la caution",
                 "exemple": "Die Kaution ist 1.500 Euro.", "exemple_fr": "La caution est de 1 500 euros."},
                {"de": "der Mietvertrag, -̈e", "fr": "le contrat de location",
                 "exemple": "Ich unterschreibe den Mietvertrag.", "exemple_fr": "Je signe le contrat de location."},
                {"de": "die Nebenkosten (pl.)", "fr": "les charges",
                 "exemple": "Sind die Nebenkosten inklusive?", "exemple_fr": "Les charges sont-elles incluses ?"},
                {"de": "die WG, -s", "fr": "la colocation",
                 "exemple": "Ich wohne in einer WG.", "exemple_fr": "Je vis en colocation."},
                {"de": "der Mitbewohner, -", "fr": "le colocataire",
                 "exemple": "Meine Mitbewohner sind nett.", "exemple_fr": "Mes colocataires sont sympas."},
                {"de": "der Putzplan, -̈e", "fr": "le planning de ménage",
                 "exemple": "Gibt es einen Putzplan?", "exemple_fr": "Y a-t-il un planning de ménage ?"},
                {"de": "der Vertrag, -̈e", "fr": "le contrat",
                 "exemple": "Der Vertrag ist auf zwei Jahre.", "exemple_fr": "Le contrat est de deux ans."},
                {"de": "unterschreiben (unterschreibt)", "fr": "signer",
                 "exemple": "Ich unterschreibe den Vertrag.", "exemple_fr": "Je signe le contrat."},
                {"de": "die Anmeldung, -en", "fr": "l'enregistrement (mairie)",
                 "exemple": "Die Anmeldung ist bei der Mairie.", "exemple_fr": "L'enregistrement se fait à la mairie."},
                {"de": "frei", "fr": "libre (disponible)",
                 "exemple": "Ist die Wohnung noch frei?", "exemple_fr": "L'appartement est-il encore libre ?"},
                {"de": "eingerichtet", "fr": "meublé, équipé",
                 "exemple": "Die Küche ist eingerichtet.", "exemple_fr": "La cuisine est équipée."},
                {"de": "die Unterlagen (pl.)", "fr": "les documents",
                 "exemple": "Welche Unterlagen brauche ich?", "exemple_fr": "Quels documents faut-il ?"},
                {"de": "die Hausordnung, -en", "fr": "le règlement de l'immeuble",
                 "exemple": "Die Hausordnung erlaubt keine Haustiere.", "exemple_fr": "Le règlement interdit les animaux."},
                {"de": "der Lärm", "fr": "le bruit",
                 "exemple": "Bitte keinen Lärm am Sonntag!", "exemple_fr": "Pas de bruit le dimanche, s'il vous plaît !"},
                {"de": "die Warmmiete, -n", "fr": "le loyer charges comprises",
                 "exemple": "Die Warmmiete ist 780 Euro.", "exemple_fr": "Le loyer charges comprises est de 780 euros."},
                {"de": "die Kaltmiete, -n", "fr": "le loyer hors charges",
                 "exemple": "Die Kaltmiete ist 650 Euro.", "exemple_fr": "Le loyer hors charges est de 650 euros."},
                {"de": "die Wohnform, -en", "fr": "la forme de logement",
                 "exemple": "Welche Wohnform ist typisch in Deutschland?",
                 "exemple_fr": "Quelle forme de logement est typique en Allemagne ?"},
                {"de": "die Mietwohnung, -en", "fr": "l'appartement loué",
                 "exemple": "Wir suchen eine Mietwohnung.", "exemple_fr": "Nous cherchons un appartement à louer."},
                {"de": "die Eigentumswohnung, -en", "fr": "l'appartement en propriété",
                 "exemple": "Sie kauft eine Eigentumswohnung.", "exemple_fr": "Elle achète un appartement."},
                {"de": "das Einfamilienhaus, -̈er", "fr": "la maison individuelle",
                 "exemple": "Sie wohnen in einem Einfamilienhaus.", "exemple_fr": "Ils habitent dans une maison individuelle."},
                {"de": "das Mehrfamilienhaus, -̈er", "fr": "l'immeuble d'habitation",
                 "exemple": "Das ist ein Mehrfamilienhaus mit vier Wohnungen.",
                 "exemple_fr": "C'est un immeuble de quatre appartements."},
                {"de": "das Studentenwohnheim, -e", "fr": "la résidence universitaire",
                 "exemple": "Im Studentenwohnheim ist es günstig.",
                 "exemple_fr": "En résidence universitaire, ce n'est pas cher."},
                {"de": "die Altbauwohnung, -en", "fr": "l'appartement ancien",
                 "exemple": "Altbauwohnungen haben hohe Decken.",
                 "exemple_fr": "Les appartements anciens ont de hauts plafonds."},
                {"de": "der Neubau, -ten", "fr": "la construction neuve",
                 "exemple": "Der Neubau ist sehr modern.", "exemple_fr": "La construction neuve est très moderne."},
                {"de": "das Reihenhaus, -̈er", "fr": "la maison mitoyenne",
                 "exemple": "Ein Reihenhaus hat oft einen kleinen Garten.",
                 "exemple_fr": "Une maison mitoyenne a souvent un petit jardin."},
                {"de": "die Genossenschaft, -en", "fr": "la coopérative (d'habitation)",
                 "exemple": "Eine Genossenschaft hat günstige Mieten.",
                 "exemple_fr": "Une coopérative pratique des loyers abordables."},
                {"de": "der Stock / die Etage", "fr": "l'étage",
                 "exemple": "Ich wohne im dritten Stock.", "exemple_fr": "J'habite au troisième étage."},
                {"de": "der Quadratmeter, -", "fr": "le mètre carré",
                 "exemple": "Die Wohnung hat 55 Quadratmeter.", "exemple_fr": "L'appartement fait 55 mètres carrés."},
                {"de": "gefallen (gefällt)", "fr": "plaire (à quelqu'un)",
                 "exemple": "Die Wohnung gefällt mir.", "exemple_fr": "L'appartement me plaît."},
                {"de": "Wie gefällt dir …?", "fr": "Comment trouves-tu … ?",
                 "exemple": "Wie gefällt dir die Küche?", "exemple_fr": "Comment trouves-tu la cuisine ?"},
                {"de": "Das gefällt mir nicht.", "fr": "Ça ne me plaît pas.",
                 "exemple": "Die Farbe gefällt mir nicht.", "exemple_fr": "La couleur ne me plaît pas."},
                {"de": "der Geschmack", "fr": "le goût",
                 "exemple": "Das ist nicht mein Geschmack.", "exemple_fr": "Ce n'est pas mon goût."},
                {"de": "zufrieden", "fr": "satisfait",
                 "exemple": "Ich bin mit der Wohnung zufrieden.", "exemple_fr": "Je suis satisfait de l'appartement."},
                {"de": "zu + adjectif (zu klein)", "fr": "trop (trop petit)",
                 "exemple": "Das Zimmer ist zu klein.", "exemple_fr": "La chambre est trop petite."},
                {"de": "die Lage, -n", "fr": "l'emplacement, la situation",
                 "exemple": "Die Lage ist sehr gut.", "exemple_fr": "L'emplacement est très bon."},
                {"de": "die Größe, -n", "fr": "la taille, la grandeur",
                 "exemple": "Die Größe ist ideal.", "exemple_fr": "La taille est idéale."},
                {"de": "hell / dunkel", "fr": "clair / sombre",
                 "exemple": "Das Zimmer ist hell, aber die Küche ist dunkel.",
                 "exemple_fr": "La chambre est claire, mais la cuisine est sombre."},
                {"de": "die Aussicht, -en", "fr": "la vue",
                 "exemple": "Die Aussicht gefällt mir sehr.", "exemple_fr": "La vue me plaît beaucoup."},
                {"de": "die Möbel (pl.)", "fr": "les meubles",
                 "exemple": "Die Möbel sind alt, aber schön.", "exemple_fr": "Les meubles sont vieux mais beaux."},
                {"de": "Ich mag …", "fr": "j'aime bien …",
                 "exemple": "Ich mag die Altbauwohnung.", "exemple_fr": "J'aime bien l'appartement ancien."},
            ],
        },
        "erreurs": [
            {"faux": "Ich vermiete eine Wohnung (pour « je loue pour moi »).", "juste": "Ich miete eine Wohnung.",
             "pourquoi": "mieten = louer en tant que locataire ; vermieten = louer en tant que bailleur."},
            {"faux": "Der Mieter ist der Mann, der die Wohnung gibt.", "juste": "Der Vermieter gibt die Wohnung.",
             "pourquoi": "Vermieter = celui qui loue (le bailleur) ; Mieter = celui qui loue pour soi (le locataire)."},
            {"faux": "Ich frage: ‚Wie viel kostet die Miete?' (sans préciser)", "juste": "Wie hoch ist die Miete?",
             "pourquoi": "Pour un loyer, on emploie « Wie hoch ist …? ». « Wie viel kostet… » convient pour un objet."},
            {"faux": "Die Kaution ist immer ein Monat.", "juste": "La Kaution peut aller jusqu'à trois mois de loyer.",
             "pourquoi": "En Allemagne, la caution est légalement limitée à trois mois de loyer hors charges."},
            {"faux": "Ich wohne in ein Altbau.", "juste": "Ich wohne in einem Altbau.",
             "pourquoi": "wohnen in + datif : einem (masculin). « in ein » exprimerait un mouvement."},
            {"faux": "eine Wohnung mit drei Zimmern heißt « Dreizimmerwohnung » falsch geschrieben: Drei-Zimmer-Wohnung.", "juste": "die Dreizimmerwohnung",
             "pourquoi": "Dans un mot composé, les traits d'union disparaissent : Dreizimmerwohnung s'écrit d'un seul tenant."},
        ],
        "dialogue": {
            "titre": "Ein Anruf beim Vermieter",
            "presentation": ("Un candidat locataire appelle au sujet d'une annonce. "
                             "Vouvoiement."),
            "lignes": [
                {"qui": "Der Vermieter", "de": "Herr Weber, guten Tag.",
                 "fr": "Weber, bonjour."},
                {"qui": "Tovo", "de": "Guten Tag. Mein Name ist Rakoto. Ich rufe wegen der Anzeige an.",
                 "fr": "Bonjour. Je m'appelle Rakoto. J'appelle au sujet de l'annonce."},
                {"qui": "Der Vermieter", "de": "Ja, die Wohnung ist noch frei.",
                 "fr": "Oui, l'appartement est encore libre."},
                {"qui": "Tovo", "de": "Sehr gut. Wie hoch sind Miete und Nebenkosten?",
                 "fr": "Très bien. Quel est le montant du loyer et des charges ?"},
                {"qui": "Der Vermieter", "de": "650 Euro Kaltmiete, 120 Euro Nebenkosten. Warm also 770 Euro.",
                 "fr": "650 euros de loyer hors charges, 120 de charges. Donc 770 euros "
                       "charges comprises."},
                {"qui": "Tovo", "de": "Und die Kaution?",
                 "fr": "Et la caution ?"},
                {"qui": "Der Vermieter", "de": "Drei Monatsmieten, also 1.950 Euro. Ist das möglich?",
                 "fr": "Trois mois de loyer, donc 1 950 euros. Est-ce possible ?"},
                {"qui": "Tovo", "de": "Ja, das ist möglich. Ist die Küche eingerichtet?",
                 "fr": "Oui, c'est possible. La cuisine est-elle équipée ?"},
                {"qui": "Der Vermieter", "de": "Ja, mit Herd und Kühlschrank. Die Wohnung ist ab 1. Juni frei.",
                 "fr": "Oui, avec plaques et réfrigérateur. L'appartement est libre à "
                       "partir du 1er juin."},
                {"qui": "Tovo", "de": "Perfekt. Wann kann ich sie besichtigen?",
                 "fr": "Parfait. Quand puis-je le visiter ?"},
                {"qui": "Der Vermieter", "de": "Am Samstag um elf. Bringen Sie bitte Ihre Unterlagen mit.",
                 "fr": "Samedi à onze heures. Apportez vos documents s'il vous plaît."},
            ],
            "explications": [
                {"expression": "Ich rufe wegen der Anzeige an", "sens": "J'appelle au sujet de l'annonce",
                 "note": "wegen + génitif (mais ici wegen der, employé couramment comme "
                         "du datif dans la langue parlée)."},
                {"expression": "Is das möglich?", "sens": "Est-ce possible ?",
                 "note": "möglich = possible. S'emploie aussi seul : « Das ist leider "
                         "nicht möglich » = malheureusement impossible."},
                {"expression": "Herd", "sens": "les plaques de cuisson",
                 "note": "der Herd = la cuisinière, la plaque. Souvent avec Kühlschrank "
                         "dans les annonces (Herd + Kühlschrank)."},
                {"expression": "besichtigen", "sens": "visiter (un logement)",
                 "note": "Pour un logement : besichtigen. Pour un musée : besuchen."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Ein Anruf beim Vermieter',
                "presentation": (
                    "Un candidat locataire appelle au sujet d'une annonce. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Der Vermieter', "de": 'Herr Weber, guten Tag.', "fr": 'Weber, bonjour.'},
                    {"qui": 'Tovo', "de": 'Guten Tag. Mein Name ist Rakoto. Ich rufe wegen der Anzeige an.', "fr": "Bonjour. Je m'appelle Rakoto. J'appelle au sujet de l'annonce."},
                    {"qui": 'Der Vermieter', "de": 'Ja, die Wohnung ist noch frei.', "fr": "Oui, l'appartement est encore libre."},
                    {"qui": 'Tovo', "de": 'Sehr gut. Wie hoch sind Miete und Nebenkosten?', "fr": 'Très bien. Quel est le montant du loyer et des charges ?'},
                    {"qui": 'Der Vermieter', "de": '650 Euro Kaltmiete, 120 Euro Nebenkosten. Warm also 770 Euro.', "fr": '650 euros de loyer hors charges, 120 de charges. Donc 770 euros charges comprises.'},
                    {"qui": 'Tovo', "de": 'Und die Kaution?', "fr": 'Et la caution ?'},
                    {"qui": 'Der Vermieter', "de": 'Drei Monatsmieten, also 1.950 Euro. Ist das möglich?', "fr": 'Trois mois de loyer, donc 1 950 euros. Est-ce possible ?'},
                    {"qui": 'Tovo', "de": 'Ja, das ist möglich. Ist die Küche eingerichtet?', "fr": "Oui, c'est possible. La cuisine est-elle équipée ?"},
                    {"qui": 'Der Vermieter', "de": 'Ja, mit Herd und Kühlschrank. Die Wohnung ist ab 1. Juni frei.', "fr": "Oui, avec plaques et réfrigérateur. L'appartement est libre à partir du 1er juin."},
                    {"qui": 'Tovo', "de": 'Perfekt. Wann kann ich sie besichtigen?', "fr": 'Parfait. Quand puis-je le visiter ?'},
                    {"qui": 'Der Vermieter', "de": 'Am Samstag um elf. Bringen Sie bitte Ihre Unterlagen mit.', "fr": "Samedi à onze heures. Apportez vos documents s'il vous plaît."},
                ],
                "explications": [
                    {"expression": 'Ich rufe wegen der Anzeige an', "sens": "J'appelle au sujet de l'annonce", "note": 'wegen + génitif (mais ici wegen der, employé couramment comme du datif dans la langue parlée).'},
                    {"expression": 'Is das möglich?', "sens": 'Est-ce possible ?', "note": "möglich = possible. S'emploie aussi seul : « Das ist leider nicht möglich » = malheureusement impossible."},
                    {"expression": 'Herd', "sens": 'les plaques de cuisson', "note": 'der Herd = la cuisinière, la plaque. Souvent avec Kühlschrank dans les annonces (Herd + Kühlschrank).'},
                    {"expression": 'besichtigen', "sens": 'visiter (un logement)', "note": 'Pour un logement : besichtigen. Pour un musée : besuchen.'},
                ],
            },
            {
                "titre": 'Eine WG-Besichtigung',
                "presentation": (
                    'Un étudiant visite une colocation. Tutoiement immédiat : la WG est un espace de vie partagé.'
                ),
                "lignes": [
                    {"qui": 'Mia', "de": 'Hi! Komm rein. Das ist die WG-Küche.', "fr": 'Salut ! Entre. Voici la cuisine de la coloc.'},
                    {"qui": 'Tovo', "de": 'Schön. Wie groß ist das Zimmer?', "fr": 'Joli. Quelle est la taille de la chambre ?'},
                    {"qui": 'Mia', "de": 'Achtzehn Quadratmeter. Mit Bett und Schreibtisch.', "fr": 'Dix-huit mètres carrés. Avec lit et bureau.'},
                    {"qui": 'Tovo', "de": 'Und wie ist die Stimmung in der WG?', "fr": "Et quelle est l'ambiance dans la coloc ?"},
                    {"qui": 'Mia', "de": 'Sehr gut. Wir kochen oft zusammen am Sonntag.', "fr": 'Très bonne. On cuisine souvent ensemble le dimanche.'},
                    {"qui": 'Tovo', "de": 'Gibt es einen Putzplan?', "fr": 'Y a-t-il un planning de ménage ?'},
                    {"qui": 'Mia', "de": 'Ja. Jeder putzt einmal pro Woche. Das ist fair.', "fr": "Oui. Chacun nettoie une fois par semaine. C'est équitable."},
                    {"qui": 'Tovo', "de": 'Und wie hoch ist die Miete?', "fr": 'Et quel est le loyer ?'},
                    {"qui": 'Mia', "de": 'Vierhundert Euro warm. Das ist günstig für Hamburg.', "fr": "Quatre cents euros charges comprises. C'est bon marché pour Hambourg."},
                    {"qui": 'Tovo', "de": 'Sehr günstig. Ich würde gern einziehen!', "fr": "Très bon marché. J'aimerais bien emménager !"},
                ],
                "explications": [
                    {"expression": 'Komm rein', "sens": 'Entre', "note": 'rein- = hinein-. Impératif de reinkommen, verbe séparable.'},
                    {"expression": 'einmal pro Woche', "sens": 'une fois par semaine', "note": 'mal pour la fréquence : einmal, zweimal, dreimal.'},
                    {"expression": 'einziehen', "sens": 'emménager', "note": 'Opposé de ausziehen (déménager, quitter). Séparable : Ich ziehe ein.'},
                ],
            },
        ],
        "resume": (
            "Chercher : Ich suche eine Wohnung. Pour une annonce : Ist die Wohnung "
            "noch frei? · Wie hoch ist die Miete? · Wie hoch ist die Kaution? · Ist die "
            "Küche eingerichtet? Vocabulaire : Mieter (locataire) / Vermieter "
            "(bailleur), Kaltmiete, Warmmiete, Nebenkosten, Kaution (jusqu'à 3 mois). "
            "La WG est la colocation, avec son Putzplan. Et l'Anmeldung à la mairie, "
            "obligatoire sous deux semaines."
        ),
        "essentiel": [
            "mieten (locataire) ↔ vermieten (bailleur) · Mieter ↔ Vermieter",
            "Kaltmiete + Nebenkosten = Warmmiete · Kaution = jusqu'à 3 mois",
            "Ist die Wohnung noch frei? · Wie hoch ist die Miete?",
            "WG = Wohngemeinschaft · Mitbewohner · Putzplan",
            "Anmeldung à la mairie sous 2 semaines après le déménagement",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c09", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : pièces et meubles ------------------------------------------
_ex("c09-l01-ex01", "c09-l01", "qcm", "decouverte",
    "Choisissez le verbe correct (stehen, liegen, hängen).",
    [
        {"q": "« Der Tisch ___ in der Küche. »",
         "choix": ["steht", "liegt", "hängt", "ist"], "bonne": 0,
         "explication": "Une table est debout : stehen → steht."},
        {"q": "« Der Teppich ___ auf dem Boden. »",
         "choix": ["steht", "liegt", "hängt", "sitzt"], "bonne": 1,
         "explication": "Un tapis est posé à plat : liegen → liegt."},
        {"q": "« Das Bild ___ an der Wand. »",
         "choix": ["steht", "liegt", "hängt", "kommt"], "bonne": 2,
         "explication": "Un tableau est suspendu : hängen → hängt."},
        {"q": "« Der Schrank ___ im Schlafzimmer. »",
         "choix": ["steht", "liegt", "hängt", "wohnt"], "bonne": 0,
         "explication": "Une armoire est debout : steht."},
        {"q": "Quelle pièce sert à dormir ?",
         "choix": ["das Wohnzimmer", "das Schlafzimmer", "die Küche", "der Flur"], "bonne": 1,
         "explication": "das Schlafzimmer = la chambre à coucher."},
    ])

_ex("c09-l01-ex02", "c09-l01", "appariement", "entrainement",
    "Associez chaque meuble à sa traduction.",
    [
        {"q": "der Schrank", "bonne": ["l'armoire"], "explication": "der Schrank = l'armoire."},
        {"q": "das Regal", "bonne": ["l'étagère"], "explication": "das Regal = l'étagère."},
        {"q": "der Teppich", "bonne": ["le tapis"], "explication": "der Teppich = le tapis."},
        {"q": "das Kissen", "bonne": ["l'oreiller"], "explication": "das Kissen = l'oreiller, le coussin."},
        {"q": "der Vorhang", "bonne": ["le rideau"], "explication": "der Vorhang = le rideau."},
    ])

_ex("c09-l01-ex03", "c09-l01", "complete", "entrainement",
    "Complétez avec la préposition et l'article au datif.",
    [
        {"q": "Der Tisch steht ___ Küche. (in)", "bonne": ["in der"],
         "explication": "die Küche → datif : in der Küche."},
        {"q": "Das Bild hängt ___ Wand. (an)", "bonne": ["an der"],
         "explication": "die Wand → datif : an der Wand."},
        {"q": "Der Schlüssel liegt ___ Tisch. (auf)", "bonne": ["auf dem"],
         "explication": "der Tisch → datif : auf dem Tisch."},
        {"q": "Der Schrank steht ___ Bett. (neben)", "bonne": ["neben dem"],
         "explication": "das Bett → datif : neben dem Bett."},
        {"q": "Die Lampe hängt ___ Tisch. (über)", "bonne": ["über dem"],
         "explication": "der Tisch → datif : über dem Tisch."},
    ])

_ex("c09-l01-ex04", "c09-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Le canapé est dans le salon.",
         "bonne": ["Das Sofa steht im Wohnzimmer.", "Das Sofa steht im Wohnzimmer"],
         "explication": "stehen + in dem = im Wohnzimmer."},
        {"q": "Le tableau est au mur.",
         "bonne": ["Das Bild hängt an der Wand.", "Das Bild hängt an der Wand"],
         "explication": "hängen + an der Wand (datif)."},
        {"q": "Où est la clé ?",
         "bonne": ["Wo ist der Schlüssel?", "Wo ist der Schlüssel"],
         "explication": "Wo + ist + der Schlüssel."},
        {"q": "L'appartement a deux pièces.",
         "bonne": ["Die Wohnung hat zwei Zimmer.", "Die Wohnung hat zwei Zimmer"],
         "explication": "Zimmer ne prend pas de pluriel distinct : zwei Zimmer."},
    ])

# --- Leçon 2 : prépositions mixtes -----------------------------------------
_ex("c09-l02-ex01", "c09-l02", "qcm", "decouverte",
    "Choisissez le cas correct (datif ou accusatif).",
    [
        {"q": "« Ich stelle die Flasche auf ___ Tisch. »",
         "choix": ["dem", "den", "der", "das"], "bonne": 1,
         "explication": "Mouvement (je pose) → accusatif : auf den Tisch."},
        {"q": "« Die Flasche steht auf ___ Tisch. »",
         "choix": ["dem", "den", "der", "das"], "bonne": 0,
         "explication": "Lieu sans mouvement → datif : auf dem Tisch."},
        {"q": "« Ich hänge das Bild an ___ Wand. »",
         "choix": ["der", "die", "dem", "den"], "bonne": 1,
         "explication": "Mouvement → accusatif : an die Wand."},
        {"q": "« Das Bild hängt an ___ Wand. »",
         "choix": ["der", "die", "dem", "den"], "bonne": 0,
         "explication": "Lieu → datif : an der Wand."},
        {"q": "« Ich lege das Buch auf ___ Bett. »",
         "choix": ["dem", "das", "der", "den"], "bonne": 1,
         "explication": "Mouvement → accusatif neutre : auf das Bett."},
    ])

_ex("c09-l02-ex02", "c09-l02", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "Après eine Wechselpräposition, le datif s'emploie sans mouvement.", "bonne": True,
         "explication": "Exact : wo? → datif, wohin? → accusatif."},
        {"q": "« Ich lege das Buch auf dem Tisch » est correct.", "bonne": False,
         "explication": "legen implique un mouvement : « auf den Tisch » (accusatif)."},
        {"q": "stellen signifie « mettre debout, placer ».", "bonne": True,
         "explication": "stellen = mettre debout ; legen = poser à plat."},
        {"q": "« durch » est suivie du datif.", "bonne": False,
         "explication": "durch est toujours à l'accusatif : durch den Park."},
    ])

_ex("c09-l02-ex03", "c09-l02", "correction", "consolidation",
    "Corrigez chaque phrase.",
    [
        {"q": "Ich stelle die Flasche auf dem Tisch.", "bonne": ["Ich stelle die Flasche auf den Tisch."],
         "explication": "Mouvement → accusatif : auf den Tisch."},
        {"q": "Die Flasche steht auf den Tisch.", "bonne": ["Die Flasche steht auf dem Tisch."],
         "explication": "Lieu → datif : auf dem Tisch."},
        {"q": "Ich lege das Buch auf dem Bett.", "bonne": ["Ich lege das Buch auf das Bett."],
         "explication": "Mouvement → accusatif : auf das Bett."},
        {"q": "Das Bild hängt an die Wand. (lieu)", "bonne": ["Das Bild hängt an der Wand."],
         "explication": "Lieu → datif : an der Wand."},
    ])

_ex("c09-l02-ex04", "c09-l02", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "Je mets la bouteille sur la table.",
         "bonne": ["Ich stelle die Flasche auf den Tisch.", "Ich stelle die Flasche auf den Tisch"],
         "explication": "stellen + accusatif : auf den Tisch."},
        {"q": "La bouteille est sur la table.",
         "bonne": ["Die Flasche steht auf dem Tisch.", "Die Flasche steht auf dem Tisch"],
         "explication": "stehen + datif : auf dem Tisch."},
        {"q": "J'accroche le tableau au mur.",
         "bonne": ["Ich hänge das Bild an die Wand.", "Ich hänge das Bild an die Wand"],
         "explication": "hängen (accrocher) + accusatif : an die Wand."},
        {"q": "Le livre est sur l'étagère.",
         "bonne": ["Das Buch steht im Regal.", "Das Buch liegt im Regal."],
         "explication": "Un livre rangé debout : steht ; posé à plat : liegt."},
    ])

# --- Leçon 3 : location ----------------------------------------------------
_ex("c09-l03-ex01", "c09-l03", "qcm", "decouverte",
    "Choisissez le mot correct.",
    [
        {"q": "Celui qui loue l'appartement au propriétaire est :",
         "choix": ["der Vermieter", "der Mieter", "der Käufer", "der Besitzer"], "bonne": 1,
         "explication": "der Mieter = le locataire ; der Vermieter = le bailleur."},
        {"q": "Le loyer charges comprises se dit :",
         "choix": ["die Kaltmiete", "die Warmmiete", "die Kaution", "die Nebenkosten"],
         "bonne": 1,
         "explication": "Warmmiete = loyer + charges. Kaltmiete = hors charges."},
        {"q": "La caution se dit :",
         "choix": ["die Kaution", "die Miete", "der Vertrag", "die Anmeldung"], "bonne": 0,
         "explication": "die Kaution = la caution."},
        {"q": "Une colocation s'appelle :",
         "choix": ["die WG", "das Zimmer", "die Küche", "der Flur"], "bonne": 0,
         "explication": "WG = Wohngemeinschaft, la colocation."},
        {"q": "Pour demander le loyer :",
         "choix": ["Wie viel kostet?", "Wie hoch ist die Miete?", "Was ist das?", "Wie geht es?"],
         "bonne": 1,
         "explication": "Pour un montant, on emploie « Wie hoch ist … ? »."},
    ])

_ex("c09-l03-ex02", "c09-l03", "appariement", "entrainement",
    "Associez chaque terme à sa définition.",
    [
        {"q": "der Vermieter", "bonne": ["le bailleur"], "explication": "Celui qui loue l'appartement."},
        {"q": "der Mieter", "bonne": ["le locataire"], "explication": "Celui qui loue pour lui."},
        {"q": "die Kaution", "bonne": ["la caution"], "explication": "Somme versée à l'entrée, jusqu'à 3 mois de loyer."},
        {"q": "die Nebenkosten", "bonne": ["les charges"], "explication": "Eau, chauffage, ordures : hors loyer."},
        {"q": "der Putzplan", "bonne": ["le planning de ménage"], "explication": "Dans une WG, chacun nettoie à son tour."},
    ])

_ex("c09-l03-ex03", "c09-l03", "complete", "entrainement",
    "Complétez avec le mot correct (Miete, Kaution, WG, frei, eingerichtet).",
    [
        {"q": "Ist die Wohnung noch ___? (libre)", "bonne": ["frei"],
         "explication": "frei = libre, disponible."},
        {"q": "Wie hoch ist die ___ ? (loyer)", "bonne": ["Miete"],
         "explication": "die Miete = le loyer."},
        {"q": "Die ___ ist sehr hoch: 1.500 Euro. (caution)", "bonne": ["Kaution"],
         "explication": "die Kaution = la caution."},
        {"q": "Ich wohne in einer ___ mit zwei Mitbewohnern. (colocation)", "bonne": ["WG"],
         "explication": "WG = Wohngemeinschaft."},
        {"q": "Die Küche ist voll ___ . (équipée)", "bonne": ["eingerichtet"],
         "explication": "eingerichtet = équipé, meublé."},
    ])

_ex("c09-l03-ex04", "c09-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "L'appartement est-il encore libre ?",
         "bonne": ["Ist die Wohnung noch frei?", "Ist die Wohnung noch frei"],
         "explication": "frei = libre, disponible."},
        {"q": "Quel est le montant de la caution ?",
         "bonne": ["Wie hoch ist die Kaution?", "Wie hoch ist die Kaution"],
         "explication": "Wie hoch pour un montant."},
        {"q": "Je cherche une chambre en colocation.",
         "bonne": ["Ich suche ein Zimmer in einer WG.", "Ich suche ein Zimmer in einer WG"],
         "explication": "in einer WG (datif)."},
        {"q": "Je dois m'enregistrer à la mairie.",
         "bonne": ["Ich muss mich anmelden.", "Ich muss mich anmelden"],
         "explication": "sich anmelden = s'enregistrer. Avec müssen, l'infinitif à la fin."},
    ])

# --- Leçon 1 bis : les couleurs -------------------------------------------
_ex("c09-l01-ex05", "c09-l01", "qcm", "decouverte",
    "Choisissez la couleur décrite.",
    [
        {"q": "La couleur de la neige :",
         "choix": ["schwarz", "weiß", "grau", "braun"], "bonne": 1,
         "explication": "weiß = blanc. Der Schnee ist weiß."},
        {"q": "La couleur du ciel par beau temps :",
         "choix": ["blau", "grün", "gelb", "rot"], "bonne": 0,
         "explication": "blau = bleu. Der Himmel ist blau."},
        {"q": "La couleur de l'herbe :",
         "choix": ["rot", "gelb", "grün", "grau"], "bonne": 2,
         "explication": "grün = vert. Das Gras ist grün."},
        {"q": "La couleur du soleil dessiné par un enfant :",
         "choix": ["gelb", "blau", "schwarz", "weiß"], "bonne": 0,
         "explication": "gelb = jaune. Die Sonne ist gelb."},
        {"q": "« Die Wand ___ weiß. »",
         "choix": ["ist", "hat", "sind", "steht"], "bonne": 0,
         "explication": "Une couleur après sein : Die Wand ist weiß."},
    ])

_ex("c09-l01-ex06", "c09-l01", "complete", "entrainement",
    "Complétez avec la couleur en allemand.",
    [
        {"q": "Die Wand im Bad ist ___ . (blanc)", "bonne": ["weiß"],
         "explication": "weiß = blanc. Pas de terminaison après sein."},
        {"q": "Der Teppich ist ___ . (gris)", "bonne": ["grau"],
         "explication": "grau = gris."},
        {"q": "Die Vorhänge sind ___ . (vert)", "bonne": ["grün"],
         "explication": "grün = vert ; au pluriel, l'adjectif après sein reste invariable."},
        {"q": "Das Sofa ist ___ . (noir)", "bonne": ["schwarz"],
         "explication": "schwarz = noir."},
        {"q": "« Die Wände sind ___ , nicht schwarz. » (blanc)", "bonne": ["weiß", "weiss"],
         "explication": "Après sein au pluriel, l'adjectif ne prend pas de terminaison : weiß."},
    ])

# --- Leçon 2 bis : répondre à une invitation -------------------------------
_ex("c09-l02-ex05", "c09-l02", "qcm", "entrainement",
    "Choisissez la réponse qui convient.",
    [
        {"q": "On vous invite. Vous acceptez poliment :",
         "choix": ["Leider kann ich nicht.", "Vielen Dank! Ich komme sehr gern.",
                   "Das macht nichts.", "Es geht so."],
         "bonne": 1, "explication": "Remercier puis accepter : Vielen Dank! Ich komme sehr gern."},
        {"q": "Vous déclinez. Quelle structure est correcte ?",
         "choix": ["Vielen Dank. Leider kann ich nicht kommen.",
                   "Nein.", "Ich sage nicht zu.", "Das ist nicht mein Problem."],
         "bonne": 0, "explication": "La règle en trois temps : remercier, s'excuser avec une raison, proposer autre chose."},
        {"q": "« Bring bitte gute Laune mit » signifie :",
         "choix": ["Apporte un gâteau", "Apporte de la bonne humeur",
                   "Viens à l'heure", "N'apporte rien"],
         "bonne": 1, "explication": "die Laune = l'humeur. Formule très courante d'invitation."},
        {"q": "Que veut dire « antworte bis zum 10. Juni » ?",
         "choix": ["Réponds le 10 juin au plus tôt", "Réponds avant le 10 juin",
                   "La fête est le 10 juin", "Apporte la réponse le 10 juin"],
         "bonne": 1, "explication": "bis zum = jusqu'au : la réponse est attendue au plus tard le 10 juin."},
        {"q": "Une pendaison de crémaillère se dit :",
         "choix": ["die Einweihungsparty", "der Putzplan", "die Kaution", "der Umzug"],
         "bonne": 0, "explication": "die Einweihungsparty, de einweihen (inaugurer)."},
    ])

_ex("c09-l02-ex06", "c09-l02", "complete", "entrainement",
    "Complétez la réponse à l'invitation.",
    [
        {"q": "Vielen Dank für die ___ ! (invitation)", "bonne": ["Einladung"],
         "explication": "die Einladung = l'invitation."},
        {"q": "Ich komme ___ gern. (très volontiers)", "bonne": ["sehr"],
         "explication": "sehr gern = avec grand plaisir."},
        {"q": "___ kann ich nicht kommen. (malheureusement)", "bonne": ["Leider"],
         "explication": "Leider en tête : le verbe suit, puis le sujet."},
        {"q": "Soll ich etwas ___ ? (apporter)", "bonne": ["mitbringen"],
         "explication": "mitbringen = apporter (en venant)."},
        {"q": "Ich freue ___ schon darauf. (me)", "bonne": ["mich"],
         "explication": "sich freuen : ich freue mich."},
    ])

# --- Leçon 3 bis : gefallen ----------------------------------------------
_ex("c09-l03-ex06", "c09-l03", "qcm", "entrainement",
    "Choisissez la forme correcte.",
    [
        {"q": "« Die Wohnung gefällt ___ . » (à moi)",
         "choix": ["mich", "mir", "ich", "meiner"], "bonne": 1,
         "explication": "gefallen + datif : mir."},
        {"q": "« Wie gefällt ___ die Küche? » (à toi)",
         "choix": ["dich", "dir", "du", "dein"], "bonne": 1,
         "explication": "gefallen + datif : dir."},
        {"q": "Quelle phrase est correcte ?",
         "choix": ["Ich gefalle die Wohnung.", "Die Wohnung gefällt mir.",
                   "Mir gefalle die Wohnung.", "Die Wohnung gefällt mich."],
         "bonne": 1, "explication": "La chose est sujet, la personne au datif."},
        {"q": "« Das ist mir zu ___ . » (trop cher)",
         "choix": ["teuer", "teure", "teurer", "teuren"], "bonne": 0,
         "explication": "zu + adjectif invariable : zu teuer."},
        {"q": "Comment refuser poliment ?",
         "choix": ["Nein.", "Das ist mir zu teuer.", "Ich will nicht.",
                   "Die Wohnung ist schlecht."],
         "bonne": 1, "explication": "« zu + adjectif » est la tournure polie du refus."},
    ])

_ex("c09-l03-ex07", "c09-l03", "complete", "entrainement",
    "Complétez avec le pronom au datif.",
    [
        {"q": "Die Farben gefallen ___ . (à moi)", "bonne": ["mir"],
         "explication": "mir = à moi (datif)."},
        {"q": "Wie gefällt ___ Hamburg? (à toi)", "bonne": ["dir"],
         "explication": "dir = à toi (datif)."},
        {"q": "Die Lage gefällt ___ sehr. (à nous)", "bonne": ["uns"],
         "explication": "uns = à nous."},
        {"q": "Hat es ___ gefallen? (à vous, vouvoiement)", "bonne": ["Ihnen"],
         "explication": "Ihnen = à vous (datif de politesse)."},
        {"q": "Die Möbel gefallen ___ nicht. (à eux)", "bonne": ["ihnen"],
         "explication": "ihnen (minuscule) = à eux / à elles."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c09-exam", "c09-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 9 — toutes les leçons.",
    [
        {"q": "« Der Tisch ___ in der Küche. »",
         "choix": ["steht", "liegt", "hängt", "ist"], "bonne": 0,
         "explication": "Une table est debout : steht."},
        {"q": "« Der Teppich ___ auf dem Boden. »",
         "choix": ["steht", "liegt", "hängt", "sitzt"], "bonne": 1,
         "explication": "Un tapis est posé à plat : liegt."},
        {"q": "« Das Bild ___ an der Wand. »",
         "choix": ["steht", "liegt", "hängt", "kommt"], "bonne": 2,
         "explication": "Suspendu : hängt."},
        {"q": "« Ich stelle die Flasche auf ___ Tisch. »",
         "choix": ["dem", "den", "der", "das"], "bonne": 1,
         "explication": "Mouvement → accusatif."},
        {"q": "« Die Flasche steht auf ___ Tisch. »",
         "choix": ["dem", "den", "der", "das"], "bonne": 0,
         "explication": "Lieu → datif."},
        {"q": "« Ich hänge das Bild an ___ Wand. »",
         "choix": ["der", "die", "dem", "den"], "bonne": 1,
         "explication": "Mouvement → accusatif, féminin : an die Wand."},
        {"q": "Le locataire est :",
         "choix": ["der Vermieter", "der Mieter", "der Käufer", "der Besitzer"], "bonne": 1,
         "explication": "der Mieter = le locataire."},
        {"q": "Le loyer charges comprises :",
         "choix": ["die Kaltmiete", "die Warmmiete", "die Kaution", "die Nebenkosten"],
         "bonne": 1,
         "explication": "Warmmiete = loyer + charges."},
        {"q": "La colocation :",
         "choix": ["die WG", "das Zimmer", "die Küche", "die Miete"], "bonne": 0,
         "explication": "WG = Wohngemeinschaft."},
        {"q": "Combien de mois de loyer la caution peut-elle atteindre ?",
         "choix": ["1 mois", "2 mois", "3 mois", "6 mois"], "bonne": 2,
         "explication": "Trois mois de loyer hors charges maximum."},
        {"q": "Traduisez : « Le canapé est dans le salon. »",
         "bonne": ["Das Sofa steht im Wohnzimmer.", "Das Sofa steht im Wohnzimmer"],
         "explication": "stehen + im Wohnzimmer."},
        {"q": "Traduisez : « L'appartement est-il encore libre ? »",
         "bonne": ["Ist die Wohnung noch frei?", "Ist die Wohnung noch frei"],
         "explication": "frei = libre."},
    ])

MODULE = [{
    "cle": "c09",
    "numero": 9,
    "genre": "chapitre",
    "titre_de": "Meine Wohnung",
    "titre_fr": "Mon logement",
    "resume_fr": ("Décrire son logement et ses meubles, situer les objets, chercher "
                  "et louer un appartement. Les prépositions mixtes avec datif et "
                  "accusatif."),
    "objectifs": [
        "Nommer les pièces et les meubles.",
        "Décrire où se trouvent les objets (stehen, liegen, hängen).",
        "Distinguer le lieu et le mouvement (wo / wohin).",
        "Chercher et louer un logement.",
        "Comprendre les formalités allemandes (Anmeldung, Kaution).",
    ],
    "grammaire": "Prépositions de lieu + datif\nWechselpräpositionen (datif / accusatif)\nstehen, liegen, hängen / stellen, legen, hängen\nContractions im, am\nPrépositions toujours accusatif ou toujours datif",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
