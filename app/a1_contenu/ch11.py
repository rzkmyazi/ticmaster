# -*- coding: utf-8 -*-
"""Chapitre 11 — Die Jacke gefällt mir!

S'habiller, acheter, essayer, offrir : le vocabulaire des vêtements et des
magasins, les démonstratifs et les interrogatifs de choix, les pronoms au
datif, et le parfait des verbes à particule séparable et inséparable.

**Contenu original.** La progression suit celle du chapitre 11 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c11-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Welche Jacke nimmst du? — Kleidung und Farben",
        "titre_fr": "Quelle veste prends-tu ? — Vêtements et couleurs",
        "objectifs": [
            "Nommer les vêtements et les couleurs.",
            "Employer welcher / welches / welche pour demander lequel.",
            "Répondre avec dieser / dieses / diese.",
            "Décrire une tenue et réagir : Das steht dir gut.",
        ],
        "intro": (
            "Le chapitre 11 ouvre sur le magasin : on regarde, on demande, on "
            "essaie, on hésite, on achète — ou pas. Trois outils suffisent pour "
            "presque tout dire : **welcher** (lequel ?), **dieser** (celui-ci) et "
            "**stehen** (aller à quelqu'un, en parlant d'un vêtement). La "
            "difficulté n'est pas le vocabulaire, qui se voit dans une vitrine, "
            "mais les terminaisons qui accompagnent ces trois mots."
        ),
        "explication": [
            {
                "titre": "1. Die Kleidung — le vocabulaire des vêtements",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Jacke, -n** | la veste |\n"
                    "| **die Hose, -n** | le pantalon |\n"
                    "| **das Hemd, -en** | la chemise |\n"
                    "| **das T-Shirt, -s** | le t-shirt |\n"
                    "| **der Pullover, -** | le pull |\n"
                    "| **die Bluse, -n** | le chemisier |\n"
                    "| **das Kleid, -er** | la robe |\n"
                    "| **der Rock, -̈e** | la jupe |\n"
                    "| **die Schuhe (pl.)** | les chaussures |\n"
                    "| **der Mantel, -̈** | le manteau |\n"
                    "| **der Schal, -s** | l'écharpe |\n"
                    "| **die Mütze, -n** | le bonnet |\n\n"
                    "**Attention au genre** : *das Hemd*, *das Kleid*, *das T-Shirt* "
                    "(neutres), mais *die Jacke*, *die Hose*, *die Bluse* "
                    "(féminins) et *der Pullover*, *der Mantel*, *der Rock* "
                    "(masculins). Une erreur de genre entraîne une erreur de "
                    "terminaison dans tout ce qui suit — c'est pourquoi il faut "
                    "apprendre les mots avec leur article.\n\n"
                    "**Le singulier des chaussures ne s'emploie pas** en allemand "
                    "courant : on dit *Wo sind meine Schuhe?* (au pluriel), jamais "
                    "*mein Schuh* pour une paire."
                ),
            },
            {
                "titre": "2. Die Farben — les couleurs",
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
                    "| **rosa** | rose |\n"
                    "| **orange** | orange (invariable) |\n"
                    "| **beige** | beige (invariable) |\n\n"
                    "**Devant le nom, la couleur prend une terminaison** — comme "
                    "tout adjectif épithète : *die **rote** Jacke*, *ein **rotes** "
                    "Hemd*, *der **schwarze** Rock*. **Après sein**, elle reste "
                    "invariable : *Die Jacke ist rot.*\n\n"
                    "**Nuances utiles** : *hellblau* (bleu clair), *dunkelgrün* "
                    "(vert foncé), *einfarbig* (uni), *gemustert* (à motifs). Ces "
                    "composés ne prennent jamais de trait d'union."
                ),
            },
            {
                "titre": "3. Welcher? Welches? Welche? — demander lequel",
                "texte": (
                    "C'est l'interrogatif du choix, celui du magasin. Il s'accorde "
                    "en genre et en nombre avec le nom qu'il accompagne.\n\n"
                    "| Genre | Question | Réponse |\n|---|---|---|\n"
                    "| masculin | **Welcher** Pullover? | **Der** / **dieser** |\n"
                    "| neutre | **Welches** Hemd? | **Das** / **dieses** |\n"
                    "| féminin | **Welche** Jacke? | **Die** / **diese** |\n"
                    "| pluriel | **Welche** Schuhe? | **Die** / **diese** |\n\n"
                    "**Au nominatif** (sujet), les formes sont donc : *welcher / "
                    "welches / welche / welche*. C'est le cas le plus fréquent : "
                    "*Welche Jacke ist günstiger?*\n\n"
                    "**Au nominatif neutre et féminin**, *welcher* et *welches* "
                    "**ne changent pas** avec l'article défini — mais avec un nom "
                    "masculin, la terminaison devient **-er** là où l'article dit "
                    "*der*. C'est le seul point à retenir par cœur.\n\n"
                    "**Utilisation dialoguée** :\n"
                    "- *Ich suche ein Hemd.* — **Welches** denn? (lequel donc ?)\n"
                    "- *Welche Größe haben Sie?* — Quelle taille faites-vous ?\n"
                    "- *Welche Farbe möchten Sie?* — Quelle couleur voulez-vous ?\n\n"
                    "**Devant un adjectif**, la terminaison s'aligne : *Welche "
                    "**rote** Jacke meinst du?*"
                ),
            },
            {
                "titre": "4. dieser / dieses / diese — celui-ci, celle-ci",
                "texte": (
                    "Le démonstratif proche, celui qu'on emploie en montrant un "
                    "article. Ses formes au nominatif sont **identiques** à celles "
                    "de *welcher* :\n\n"
                    "| Genre | dieser |\n|---|---|\n"
                    "| masculin | **dieser** Pullover |\n"
                    "| neutre | **dieses** Hemd |\n"
                    "| féminin | **diese** Jacke |\n"
                    "| pluriel | **diese** Schuhe |\n\n"
                    "Exemples :\n"
                    "- ***Dieser** Mantel ist zu teuer.* — Ce manteau est trop cher.\n"
                    "- ***Dieses** Kleid gefällt mir.* — Cette robe me plaît.\n"
                    "- ***Diese** Farbe steht dir gut.* — Cette couleur te va bien.\n\n"
                    "**L'astuce** : *dieser* suit exactement le modèle de *welcher*. "
                    "Apprendre l'un donne l'autre gratuitement.\n\n"
                    "**Seul, sans nom**, le démonstratif devient *der / das / die* : "
                    "*Ich nehme **den** (Pullover).* — Je prends celui-là. À "
                    "l'accusatif, *den* pour le masculin : *Nehmen Sie **den** "
                    "oder **den**?*"
                ),
            },
            {
                "titre": "5. Größen und Passform — taille et coupe",
                "texte": (
                    "**Question indispensable** : *Welche Größe haben Sie?* — "
                    "Quelle taille faites-vous ? La réponse : *Ich habe Größe "
                    "38.* (38 en France, 36 en Allemagne — les tailles "
                    "allemandes sont **deux crans en dessous** des françaises).\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Größe, -n** | la taille |\n"
                    "| **die Passform** | la coupe |\n"
                    "| **eng / weit** | serré / large |\n"
                    "| **lang / kurz** | long / court |\n"
                    "| **die Umkleidekabine** | la cabine d'essayage |\n"
                    "| **anprobieren** | essayer (un vêtement) |\n"
                    "| **passen** | aller (à la bonne taille) |\n"
                    "| **stehen** | aller (à la personne, esthétiquement) |\n\n"
                    "**passen ou stehen ?** C'est la nuance la plus utile du "
                    "chapitre :\n"
                    "- *Die Hose **passt** mir.* — Le pantalon est à ma taille.\n"
                    "- *Die Farbe **steht** dir.* — La couleur te va bien.\n"
                    "On peut donc dire : *Die Jacke passt, aber sie steht mir "
                    "nicht.* — La veste est à ma taille, mais elle ne me va pas "
                    "(esthétiquement).\n\n"
                    "**Essayer** : *Kann ich das anprobieren?* — Puis-je l'essayer ? "
                    "Le verbe est **séparable** : *Ich probiere die Jacke **an**.*"
                ),
            },
            {
                "titre": "6. Im Kaufhaus — dans le grand magasin",
                "texte": (
                    "Les rayons et les étages. En Allemagne, le **Kaufhaus** "
                    "(grand magasin) et le **Geschäft** (magasin) se distinguent "
                    "des **Laden** (boutique) et de la **Boutique** (mode).\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Damenbekleidung** | les vêtements femmes |\n"
                    "| **die Herrenbekleidung** | les vêtements hommes |\n"
                    "| **die Kinderabteilung** | le rayon enfants |\n"
                    "| **die Kasse, -n** | la caisse |\n"
                    "| **die Etage, -n** | l'étage |\n"
                    "| **der Aufzug, -̈e** | l'ascenseur |\n"
                    "| **die Rolltreppe, -n** | l'escalier roulant |\n"
                    "| **das Sonderangebot, -e** | l'offre spéciale |\n"
                    "| **der Schlussverkauf** | les soldes (de fin de saison) |\n"
                    "| **umtauschen** | échanger |\n\n"
                    "**Formules du commerce** :\n"
                    "- *Kann ich Ihnen helfen?* — Puis-je vous aider ?\n"
                    "- *Ich schaue nur.* — Je regarde seulement.\n"
                    "- *Wo ist bitte die Kasse?* — Où est la caisse, s'il vous plaît ?\n"
                    "- *Kann ich das umtauschen?* — Puis-je l'échanger ?\n\n"
                    "**Le droit d'échange** : en Allemagne, un magasin n'est **pas** "
                    "obligé de reprendre un article non défectueux. Beaucoup le "
                    "font par politique commerciale, en affichant *Umtausch "
                    "innerhalb von 14 Tagen* (échange sous 14 jours)."
                ),
            },
            {
                "titre": "7. Gern, lieber, am liebsten — choisir",
                "texte": (
                    "Trois degrés pour exprimer une préférence, très utiles dans "
                    "un magasin :\n"
                    "- **gern** — volontiers\n"
                    "- **lieber** — plutôt\n"
                    "- **am liebsten** — de préférence, le plus volontiers\n\n"
                    "Exemples :\n"
                    "- *Ich trage **gern** bunte Kleidung.* — J'aime porter des "
                    "vêtements colorés.\n"
                    "- ***Lieber** eine Jacke als einen Mantel.* — Plutôt une veste "
                    "qu'un manteau.\n"
                    "- ***Am liebsten** trage ich Schwarz.* — Ce que je préfère "
                    "porter, c'est le noir.\n\n"
                    "**La construction de comparaison** : *lieber A als B* — plutôt "
                    "A que B. On l'entend sans cesse dans un magasin : *Lieber "
                    "diese Farbe als die andere.*"
                ),
            },
            {
                "titre": "8. Aussprache — les mots composés",
                "texte": (
                    "Les vêtements allemands se composent souvent : *die "
                    "Regenjacke* (veste de pluie), *die Wintermütze* (bonnet "
                    "d'hiver), *das Baumwollhemd* (chemise en coton).\n\n"
                    "**La règle d'accent** : dans un composé, l'accent tombe sur le "
                    "**premier** élément — celui qui précise :\n"
                    "- **REgen**jacke · **WINter**mütze · **BAUM**wollhemd\n"
                    "- die Damen**be**kleidung — ici le composé est plus long, "
                    "l'accent reste sur la partie porteuse de sens\n\n"
                    "**Le genre est celui du dernier élément** : *die Jacke* + "
                    "*der Regen* → **die** Regenjacke. C'est une règle absolue et "
                    "très rentable : connaître *die Jacke* suffit pour que le "
                    "composé soit féminin.\n\n"
                    "**Le « ch » de Jacke** est le son dur de *Bach*, pas celui de "
                    "*ich* : *JA-ke*, jamais *JA-che*."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — vêtements et couleurs",
            "points": [
                {"son": "Jacke", "explication": "« YA-ke » : J se prononce comme le J français adouci en Y, le ch est dur.",
                 "exemples": ["die Jacke → dii YA-ke", "der Pullover → dèr pou-LO-va",
                              "die Hose → dii HO-ze"]},
                {"son": "eu", "explication": "« oï » : le tréma donne un son entre « ou » et « e », les lèvres arrondies.",
                 "exemples": ["die Kleider → dii KLAÏ-da", "teuer → TOÏ-a",
                              "die Mütze → dii MU-tse"]},
                {"son": "ä", "explication": "« è » ouvert, plus clair que le a.",
                 "exemples": ["das Geschäft → das gué-CHÈFT", "die Größe → dii GRÖ-se",
                              "spät → chpèt"]},
                {"son": "Wortakzent im Kompositum", "explication": "Dans un mot composé, l'accent tombe sur le premier élément, celui qui précise.",
                 "exemples": ["REgenjacke", "WINtermütze", "BAUMwollhemd"]},
                {"son": "z", "explication": "« ts » : jamais le z français.",
                 "exemples": ["die Größe → dii GRÖ-se", "zu → tsou", "die Kasse → dii KA-se"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — les vêtements",
            "entrees": [
                {"de": "die Kleidung", "fr": "les vêtements",
                 "exemple": "Die Kleidung ist im Sonderangebot.",
                 "exemple_fr": "Les vêtements sont en offre spéciale."},
                {"de": "die Jacke, -n", "fr": "la veste",
                 "exemple": "Diese Jacke gefällt mir.", "exemple_fr": "Cette veste me plaît."},
                {"de": "die Hose, -n", "fr": "le pantalon",
                 "exemple": "Die Hose passt mir nicht.", "exemple_fr": "Le pantalon n'est pas à ma taille."},
                {"de": "das Hemd, -en", "fr": "la chemise",
                 "exemple": "Ich suche ein weißes Hemd.", "exemple_fr": "Je cherche une chemise blanche."},
                {"de": "das T-Shirt, -s", "fr": "le t-shirt",
                 "exemple": "Das T-Shirt kostet zwölf Euro.", "exemple_fr": "Le t-shirt coûte douze euros."},
                {"de": "der Pullover, -", "fr": "le pull",
                 "exemple": "Der Pullover ist zu warm.", "exemple_fr": "Le pull est trop chaud."},
                {"de": "die Bluse, -n", "fr": "le chemisier",
                 "exemple": "Die blaue Bluse steht dir gut.", "exemple_fr": "Le chemisier bleu te va bien."},
                {"de": "das Kleid, -er", "fr": "la robe",
                 "exemple": "Sie trägt ein schwarzes Kleid.", "exemple_fr": "Elle porte une robe noire."},
                {"de": "der Rock, -̈e", "fr": "la jupe",
                 "exemple": "Der Rock ist zu kurz.", "exemple_fr": "La jupe est trop courte."},
                {"de": "die Schuhe (pl.)", "fr": "les chaussures",
                 "exemple": "Wo sind meine Schuhe?", "exemple_fr": "Où sont mes chaussures ?"},
                {"de": "der Mantel, -̈", "fr": "le manteau",
                 "exemple": "Im Winter trage ich einen Mantel.", "exemple_fr": "En hiver, je porte un manteau."},
                {"de": "der Schal, -s", "fr": "l'écharpe",
                 "exemple": "Der Schal ist aus Wolle.", "exemple_fr": "L'écharpe est en laine."},
                {"de": "die Mütze, -n", "fr": "le bonnet",
                 "exemple": "Nimm eine Mütze mit, es ist kalt.",
                 "exemple_fr": "Prends un bonnet, il fait froid."},
                {"de": "rot", "fr": "rouge",
                 "exemple": "Die rote Jacke ist schöner.", "exemple_fr": "La veste rouge est plus jolie."},
                {"de": "blau", "fr": "bleu",
                 "exemple": "Ich mag blau.", "exemple_fr": "J'aime le bleu."},
                {"de": "schwarz", "fr": "noir",
                 "exemple": "Schwarz steht allen.", "exemple_fr": "Le noir va à tout le monde."},
                {"de": "weiß", "fr": "blanc",
                 "exemple": "Ein weißes Hemd ist klassisch.", "exemple_fr": "Une chemise blanche est classique."},
                {"de": "grün", "fr": "vert",
                 "exemple": "Grün ist meine Lieblingsfarbe.", "exemple_fr": "Le vert est ma couleur préférée."},
                {"de": "welcher / welches / welche", "fr": "quel / quel / quelle",
                 "exemple": "Welche Jacke meinst du?", "exemple_fr": "Quelle veste veux-tu dire ?"},
                {"de": "dieser / dieses / diese", "fr": "ce / cet / cette",
                 "exemple": "Dieses Hemd nehme ich.", "exemple_fr": "Je prends cette chemise."},
                {"de": "die Größe, -n", "fr": "la taille",
                 "exemple": "Welche Größe haben Sie?", "exemple_fr": "Quelle taille faites-vous ?"},
                {"de": "anprobieren (probiert an)", "fr": "essayer (un vêtement)",
                 "exemple": "Kann ich die Jacke anprobieren?",
                 "exemple_fr": "Puis-je essayer la veste ?"},
                {"de": "passen (passt)", "fr": "aller (à la taille)",
                 "exemple": "Die Hose passt mir.", "exemple_fr": "Le pantalon est à ma taille."},
                {"de": "stehen (steht)", "fr": "aller (à la personne)",
                 "exemple": "Die Farbe steht dir gut.", "exemple_fr": "La couleur te va bien."},
                {"de": "das Kaufhaus, -̈er", "fr": "le grand magasin",
                 "exemple": "Ich gehe ins Kaufhaus.", "exemple_fr": "Je vais au grand magasin."},
                {"de": "die Kasse, -n", "fr": "la caisse",
                 "exemple": "Bitte zahlen Sie an der Kasse.", "exemple_fr": "Veuillez payer à la caisse."},
                {"de": "der Preis, -e", "fr": "le prix",
                 "exemple": "Der Preis ist okay.", "exemple_fr": "Le prix est correct."},
                {"de": "kosten (kostet)", "fr": "coûter",
                 "exemple": "Was kostet der Pullover?", "exemple_fr": "Combien coûte le pull ?"},
                {"de": "teuer / günstig", "fr": "cher / avantageux",
                 "exemple": "Das ist mir zu teuer.", "exemple_fr": "C'est trop cher pour moi."},
                {"de": "umtauschen (tauscht um)", "fr": "échanger",
                 "exemple": "Kann ich das umtauschen?", "exemple_fr": "Puis-je l'échanger ?"},
                {"de": "lieber / am liebsten", "fr": "plutôt / de préférence",
                 "exemple": "Am liebsten trage ich Jeans.", "exemple_fr": "Je préfère porter un jean."},
                {"de": "tragen (trägt)", "fr": "porter (un vêtement)",
                 "exemple": "Was trägst du heute?", "exemple_fr": "Qu'est-ce que tu portes aujourd'hui ?"},
            ],
        },
        "erreurs": [
            {"faux": "Ich probiere die Jacke.", "juste": "Ich probiere die Jacke an.",
             "pourquoi": "anprobieren est séparable : la particule an- va à la fin de la phrase."},
            {"faux": "Die Farbe passt mir gut.", "juste": "Die Farbe steht mir gut.",
             "pourquoi": "passen = être à la taille ; stehen = aller esthétiquement. Une couleur ne peut pas être « à la taille »."},
            {"faux": "Welcher Hemd nimmst du?", "juste": "Welches Hemd nimmst du?",
             "pourquoi": "das Hemd est neutre : welches."},
            {"faux": "Das rote Jacke ist schön.", "juste": "Die rote Jacke ist schön.",
             "pourquoi": "die Jacke est féminin : le déterminant et l'adjectif s'accordent au féminin."},
            {"faux": "Ich habe Größe 40 in Frankreich, also Größe 40 in Deutschland.", "juste": "Ich habe Größe 42 in Deutschland.",
             "pourquoi": "Les tailles allemandes sont deux crans en dessous des françaises : 40 en France correspond à 38 en Allemagne."},
        ],
        "dialogues": [
            {
                "titre": "Im Bekleidungsgeschäft — welche Jacke?",
                "presentation": (
                    "Une cliente hésite entre deux vestes dans un magasin. "
                    "Vouvoiement commercial."
                ),
                "lignes": [
                    {"qui": "Die Verkäuferin", "de": "Guten Tag! Kann ich Ihnen helfen?", "fr": "Bonjour ! Puis-je vous aider ?"},
                    {"qui": "Fanja", "de": "Ja, gern. Ich suche eine Jacke für den Herbst.", "fr": "Oui, volontiers. Je cherche une veste pour l'automne."},
                    {"qui": "Die Verkäuferin", "de": "Welche Größe haben Sie?", "fr": "Quelle taille faites-vous ?"},
                    {"qui": "Fanja", "de": "Größe achtunddreißig.", "fr": "Trente-huit."},
                    {"qui": "Die Verkäuferin", "de": "Hier sind zwei. Welche Farbe möchten Sie?", "fr": "En voici deux. Quelle couleur voulez-vous ?"},
                    {"qui": "Fanja", "de": "Dunkelblau oder schwarz. Welche gefällt Ihnen besser?", "fr": "Bleu foncé ou noir. Laquelle vous plaît davantage ?"},
                    {"qui": "Die Verkäuferin", "de": "Die schwarze steht Ihnen gut.", "fr": "La noire vous va bien."},
                    {"qui": "Fanja", "de": "Kann ich sie anprobieren?", "fr": "Puis-je l'essayer ?"},
                    {"qui": "Die Verkäuferin", "de": "Natürlich. Die Umkleidekabine ist dort rechts.", "fr": "Bien sûr. La cabine d'essayage est là, à droite."},
                    {"qui": "Fanja", "de": "Sie passt, aber sie ist ein bisschen weit.", "fr": "Elle est à ma taille, mais un peu large."},
                    {"qui": "Die Verkäuferin", "de": "Ich bringe Ihnen eine Nummer kleiner.", "fr": "Je vous apporte une taille en dessous."},
                    {"qui": "Fanja", "de": "Perfekt. Diese nehme ich!", "fr": "Parfait. Je prends celle-ci !"},
                ],
                "explications": [
                    {"expression": "Kann ich Ihnen helfen?", "sens": "Puis-je vous aider ?", "note": "Formule d'approche du vendeur. À ne pas traduire littéralement par « aider » : c'est une ouverture."},
                    {"expression": "sie passt", "sens": "elle est à ma taille", "note": "Le pronom sie reprend die Jacke. passen = convenir par la taille."},
                    {"expression": "eine Nummer kleiner", "sens": "une taille en dessous", "note": "die Nummer désigne la taille numérotée. On dit aussi eine Nummer größer."},
                ],
            },
            {
                "titre": "Zu Hause — was ziehe ich an?",
                "presentation": (
                    "Deux amies se préparent pour une fête. Tutoiement."
                ),
                "lignes": [
                    {"qui": "Noro", "de": "Was ziehst du heute an?", "fr": "Qu'est-ce que tu mets aujourd'hui ?"},
                    {"qui": "Mialy", "de": "Ich weiß nicht. Das Kleid oder die Hose?", "fr": "Je ne sais pas. La robe ou le pantalon ?"},
                    {"qui": "Noro", "de": "Welches Kleid meinst du?", "fr": "Quelle robe veux-tu dire ?"},
                    {"qui": "Mialy", "de": "Das blaue, das du so magst.", "fr": "La bleue, celle que tu aimes tant."},
                    {"qui": "Noro", "de": "Zieh das an! Es steht dir wirklich gut.", "fr": "Mets celle-là ! Elle te va vraiment bien."},
                    {"qui": "Mialy", "de": "Aber ist es nicht zu festlich?", "fr": "Mais ce n'est pas trop habillé ?"},
                    {"qui": "Noro", "de": "Nein, es ist eine Party. Nimm den Mantel mit.", "fr": "Non, c'est une fête. Prends le manteau."},
                    {"qui": "Mialy", "de": "Ok. Und welche Schuhe?", "fr": "D'accord. Et quelles chaussures ?"},
                    {"qui": "Noro", "de": "Die schwarzen. Schwarz passt immer.", "fr": "Les noires. Le noir va toujours."},
                    {"qui": "Mialy", "de": "Du hast recht. Danke, du bist die Beste!", "fr": "Tu as raison. Merci, tu es la meilleure !"},
                ],
                "explications": [
                    {"expression": "Was ziehst du an?", "sens": "Qu'est-ce que tu mets ?", "note": "anziehen = mettre (un vêtement), verbe séparable : an à la fin."},
                    {"expression": "Nimm den Mantel mit.", "sens": "Prends le manteau.", "note": "mitnehmen, séparable : mit à la fin. Accusatif : den Mantel."},
                    {"expression": "Du hast recht.", "sens": "Tu as raison.", "note": "recht haben, en deux mots. Ne pas confondre avec das Recht (le droit)."},
                ],
            },
        ],
        "resume": (
            "Le magasin se joue sur trois mots : **welcher** (demander lequel), "
            "**dieser** (montrer celui-ci) et **stehen** (dire ce qui va bien). "
            "Les vêtements s'apprennent avec leur article — le genre décide de "
            "toutes les terminaisons. Deux verbes séparables commandent la "
            "leçon : **anprobieren** (essayer) et **anziehen** (mettre). Et la "
            "nuance à ne pas manquer : **passen** parle de taille, **stehen** "
            "parle d'allure."
        ),
        "essentiel": [
            "die Jacke · die Hose · das Hemd · das Kleid · der Pullover",
            "Welcher / welches / welche + nom",
            "dieser / dieses / diese",
            "Die Jacke passt mir (taille) · Die Farbe steht mir (allure)",
            "Ich probiere die Jacke an (séparable)",
            "Größe 38 en Allemagne = 40 en France",
        ],
    },
    # -----------------------------------------------------------------------
    # -----------------------------------------------------------------------
    {
        "cle": "c11-l02",
        "ordre": 2,
        "minutes": 34,
        "titre_de": "Das steht dir gut! — Pronomen im Dativ",
        "titre_fr": "Ça te va bien ! — Les pronoms au datif",
        "objectifs": [
            "Employer les pronoms personnels au datif.",
            "Distinguer mir / mich et dir / dich.",
            "Utiliser les verbes qui appellent le datif : gefallen, passen, stehen, helfen.",
            "Faire un compliment et réagir à un compliment.",
        ],
        "intro": (
            "C'est le chapitre du compliment — et du compliment raté. *Das steht "
            "**dir** gut* contient le mot clé : le datif, le cas de la personne à qui "
            "quelque chose arrive. Le piège est simple et tenace : beaucoup "
            "d'apprenants disent *Das steht **dich** gut*, parce que le français "
            "emploie un pronom objet sans distinguer. En allemand, il faut choisir "
            "entre l'accusatif (mich, dich) et le datif (mir, dir) — et le verbe "
            "décide."
        ),
        "explication": [
            {
                "titre": "1. Die Personalpronomen im Dativ",
                "texte": (
                    "| Nominatif | Accusatif | Datif |\n|---|---|---|\n"
                    "| ich | mich | **mir** |\n"
                    "| du | dich | **dir** |\n"
                    "| er | ihn | **ihm** |\n"
                    "| sie | sie | **ihr** |\n"
                    "| es | es | **ihm** |\n"
                    "| wir | uns | **uns** |\n"
                    "| ihr | euch | **euch** |\n"
                    "| sie | sie | **ihnen** |\n"
                    "| Sie | Sie | **Ihnen** |\n\n"
                    "**Deux formes seulement changent entre l'accusatif et le datif "
                    "au singulier** : mich → mir, dich → dir. Les autres sont "
                    "identiques (ihn → ihm, sie → ihr, es → ihm) ou communes aux deux "
                    "cas (uns, euch).\n\n"
                    "**Pourquoi c'est difficile** : le français dit « ça me va » et "
                    "« il m'aide » avec le même pronom. L'allemand distingue : "
                    "*Das steht **mir** gut* (datif) mais *Er hilft **mir*** (datif "
                    "aussi) et *Er sieht **mich*** (accusatif). C'est le verbe qui "
                    "commande."
                ),
            },
            {
                "titre": "2. Verben mit Dativ — les verbes qui appellent le datif",
                "texte": (
                    "Ces verbes ne prennent **jamais** l'accusatif pour la personne. "
                    "Il faut les apprendre ainsi, avec leur cas :\n\n"
                    "| Verbe | Sens | Exemple |\n|---|---|---|\n"
                    "| **gefallen** | plaire | Die Jacke gefällt **mir**. |\n"
                    "| **passen** | aller (taille) | Die Hose passt **mir**. |\n"
                    "| **stehen** | aller (allure) | Das steht **dir** gut. |\n"
                    "| **helfen** | aider | Kannst du **mir** helfen? |\n"
                    "| **danken** | remercier | Ich danke **Ihnen**. |\n"
                    "| **gehören** | appartenir | Das gehört **mir**. |\n"
                    "| **schmecken** | avoir bon goût | Der Kaffee schmeckt **mir**. |\n"
                    "| **antworten** | répondre | Er antwortet **ihr** nicht. |\n"
                    "| **gratulieren** | féliciter | Ich gratuliere **dir**! |\n"
                    "| **wehtun** | faire mal | Mein Kopf tut **mir** weh. |\n\n"
                    "**Le moyen mnémotechnique** : la personne **reçoit** quelque "
                    "chose — un compliment, une aide, une réponse — sans être "
                    "transformée par l'action. C'est la définition même du datif."
                ),
            },
            {
                "titre": "3. mich oder mir? — la décision",
                "texte": (
                    "**Test simple** : remplacez la personne par « à moi » en "
                    "français. Si « à » est possible, c'est le datif.\n\n"
                    "| Phrase | Traduction | Cas |\n|---|---|---|\n"
                    "| Er sieht **mich**. | Il me voit (moi). | accusatif |\n"
                    "| Er hilft **mir**. | Il m'aide (à moi). | datif |\n"
                    "| Das Kleid gefällt **mir**. | La robe me plaît (à moi). | datif |\n"
                    "| Sie besucht **mich**. | Elle me rend visite. | accusatif |\n"
                    "| Das gehört **mir**. | Cela m'appartient (à moi). | datif |\n\n"
                    "**Erreurs typiques à corriger dès maintenant** :\n"
                    "- ✗ *Das steht dich gut* → ✓ *Das steht **dir** gut.*\n"
                    "- ✗ *Kannst du mich helfen?* → ✓ *Kannst du **mir** helfen?*\n"
                    "- ✗ *Die Jacke gefällt mich* → ✓ *Die Jacke gefällt **mir**.*\n\n"
                    "**Point de vigilance** : *helfen*, *danken*, *antworten* et "
                    "*gratulieren* sont les quatre verbes où l'erreur est la plus "
                    "fréquente chez les francophones, parce que le français emploie "
                    "l'objet direct."
                ),
            },
            {
                "titre": "4. Komplimente machen — faire un compliment",
                "texte": (
                    "Un compliment en allemand est **direct** mais toujours "
                    "accompagné d'un motif précis : la couleur, la coupe, la "
                    "personne.\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **Das steht dir gut.** | Ça te va bien. |\n"
                    "| **Das steht dir sehr gut.** | Ça te va vraiment bien. |\n"
                    "| **Die Farbe steht dir.** | La couleur te va. |\n"
                    "| **Das passt perfekt.** | C'est parfait (à la taille). |\n"
                    "| **Du siehst toll aus!** | Tu es superbe ! |\n"
                    "| **Schick!** | Élégant ! |\n"
                    "| **Das ist genau dein Stil.** | C'est exactement ton style. |\n\n"
                    "**Réagir à un compliment** : contrairement au français, on "
                    "accepte et on remercie, on ne minimise pas.\n"
                    "- *Danke! Das ist nett von dir.* — Merci ! C'est gentil.\n"
                    "- *Danke, ich habe es neu gekauft.* — Merci, je viens de l'acheter.\n"
                    "- *Meinst du wirklich? Danke!* — Tu trouves vraiment ? Merci !\n\n"
                    "**Ne dites pas** *Ach nein, das ist alt* pour refuser le "
                    "compliment : en Allemagne, cela sonne comme un désaccord poli mais "
                    "maladroit. Un simple **Danke** suffit."
                ),
            },
            {
                "titre": "5. aussehen — avoir l'air",
                "texte": (
                    "**aussehen** (avoir l'air) est séparable et très fréquent dans "
                    "les compliments :\n"
                    "- *Du siehst heute gut **aus**.* — Tu as bonne mine aujourd'hui.\n"
                    "- *Wie sieht das **aus**?* — De quoi ça a l'air ?\n"
                    "- *Das sieht schön **aus**.* — Ça a l'air beau.\n\n"
                    "**Conjugaison** : ich sehe aus, du siehst aus, er sieht aus, wir "
                    "sehen aus, ihr seht aus, sie sehen aus.\n\n"
                    "**Différence avec stehen** : *aussehen* décrit l'impression "
                    "générale, *stehen* parle du vêtement précis.\n"
                    "- *Du siehst gut aus.* (toi, en général)\n"
                    "- *Die Jacke steht dir gut.* (la veste, précisément)"
                ),
            },
            {
                "titre": "6. Gefallen und Missfallen — réagir à un vêtement",
                "texte": (
                    "Trois réactions possibles devant un vêtement, du plus positif au "
                    "plus négatif :\n\n"
                    "**Positif** :\n"
                    "- *Das gefällt mir sehr.* — Ça me plaît beaucoup.\n"
                    "- *Das ist genau mein Geschmack.* — C'est exactement mon goût.\n"
                    "- *Wunderschön!* — Magnifique !\n\n"
                    "**Neutre** :\n"
                    "- *Nicht schlecht.* — Pas mal.\n"
                    "- *Es geht.* — Ça va (sans enthousiasme).\n"
                    "- *Das ist nicht mein Stil, aber interessant.*\n\n"
                    "**Négatif poli** :\n"
                    "- *Das gefällt mir nicht so gut.* — Ça ne me plaît pas trop.\n"
                    "- *Das ist mir zu auffällig.* — C'est trop voyant pour moi.\n"
                    "- *Die Farbe ist nichts für mich.* — La couleur n'est pas pour moi.\n\n"
                    "**Nuance culturelle** : la franchise allemande tolère un « das "
                    "gefällt mir nicht » que le français juge souvent brutal. Ce n'est "
                    "pas de l'impolitesse : c'est une information."
                ),
            },
            {
                "titre": "7. Dativ mit Präpositionen — bei, mit, nach, von, zu",
                "texte": (
                    "Cinq prépositions appellent **toujours** le datif. Utiles dans "
                    "l'univers du vêtement :\n\n"
                    "| Préposition | Sens | Exemple |\n|---|---|---|\n"
                    "| **bei** | chez | Ich kaufe das **bei H&M**. |\n"
                    "| **mit** | avec | Ich gehe **mit dir** einkaufen. |\n"
                    "| **nach** | après, vers | **Nach der Arbeit** gehe ich ins Kaufhaus. |\n"
                    "| **von** | de | Das ist **von meiner Mutter**. |\n"
                    "| **zu** | chez, à | Ich gehe **zu Hause** anziehen. |\n\n"
                    "**Contractions courantes** : bei + dem = **beim** · von + dem = "
                    "**vom** · zu + dem = **zum** · zu + der = **zur**.\n\n"
                    "**Phrase utile** : *Ich gehe **mit meiner Schwester** ins "
                    "Kaufhaus.* — Je vais au grand magasin avec ma sœur."
                ),
            },
            {
                "titre": "8. Aussprache — l'accent des verbes à préposition",
                "texte": (
                    "Les verbes séparables portent l'accent sur la **particule** : "
                    "c'est elle qu'on entend en premier, c'est elle qui part à la fin "
                    "de la phrase.\n\n"
                    "| Verbe | Accent |\n|---|---|\n"
                    "| **AN**probieren | an- |\n"
                    "| **AN**ziehen | an- |\n"
                    "| **AUS**sehen | aus- |\n"
                    "| **UM**tauschen | um- |\n"
                    "| **AUF**passen | auf- |\n\n"
                    "Mais les verbes à particule **inséparable** (be-, ver-, er-, "
                    "ge-) ne sont jamais accentués sur la particule : **be**STELLEN, "
                    "**ver**KAUFEN, **er**KLÄREN.\n\n"
                    "**Conséquence pour l'oreille** : dans *Ich probiere die Jacke "
                    "**an***, l'accent final sur *an* est le signal que le verbe vient "
                    "de finir. Un apprenant qui accentue mal semble ne jamais terminer "
                    "sa phrase."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — compliments et datif",
            "points": [
                {"son": "dir / mir", "explication": "« dii-a » / « mii-a » : le i est long, le r final s'efface presque.",
                 "exemples": ["Das steht dir gut → das chtèt dii-a gout",
                              "Das gefällt mir → das gué-fèll mii-a"]},
                {"son": "ihm / ihnen", "explication": "« iim » / « II-nen » : i long, h muet.",
                 "exemples": ["Das gehört ihm → das gué-HÖRT iim",
                              "Ich danke Ihnen → ikh DAN-ke II-nen"]},
                {"son": "gefällt", "explication": "« gué-FÈLL » : l'accent sur la fin, le ä ouvre le è.",
                 "exemples": ["die Jacke gefällt mir", "es gefällt dir nicht"]},
                {"son": "schick", "explication": "« chik » court : le ch est dur après i dans ce mot.",
                 "exemples": ["Schick! → chik", "die Jacke ist schick"]},
                {"son": "aussieht", "explication": "« AOUS-ziit » : ei se prononce « aï ».",
                 "exemples": ["Du siehst toll aus → dou ziist tol aos", "wie sieht das aus → vii ziit das aos"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — compliments et datif",
            "entrees": [
                {"de": "mir", "fr": "à moi (datif)",
                 "exemple": "Das gefällt mir.", "exemple_fr": "Ça me plaît."},
                {"de": "dir", "fr": "à toi (datif)",
                 "exemple": "Das steht dir gut.", "exemple_fr": "Ça te va bien."},
                {"de": "ihm", "fr": "à lui (datif)",
                 "exemple": "Das gehört ihm.", "exemple_fr": "Cela lui appartient."},
                {"de": "ihr", "fr": "à elle (datif)",
                 "exemple": "Die Jacke passt ihr.", "exemple_fr": "La veste lui va."},
                {"de": "ihnen", "fr": "à eux / à elles (datif)",
                 "exemple": "Ich helfe ihnen.", "exemple_fr": "Je les aide."},
                {"de": "Ihnen", "fr": "à vous (datif de politesse)",
                 "exemple": "Kann ich Ihnen helfen?", "exemple_fr": "Puis-je vous aider ?"},
                {"de": "helfen (hilft)", "fr": "aider",
                 "exemple": "Kannst du mir helfen?", "exemple_fr": "Peux-tu m'aider ?"},
                {"de": "danken (dankt)", "fr": "remercier",
                 "exemple": "Ich danke dir sehr.", "exemple_fr": "Je te remercie beaucoup."},
                {"de": "gehören (gehört)", "fr": "appartenir",
                 "exemple": "Wem gehört das?", "exemple_fr": "À qui cela appartient-il ?"},
                {"de": "schmecken (schmeckt)", "fr": "avoir bon goût",
                 "exemple": "Der Kaffee schmeckt mir.", "exemple_fr": "Le café me plaît (goût)."},
                {"de": "antworten (antwortet)", "fr": "répondre",
                 "exemple": "Er antwortet ihr nicht.", "exemple_fr": "Il ne lui répond pas."},
                {"de": "gratulieren (gratuliert)", "fr": "féliciter",
                 "exemple": "Ich gratuliere dir!", "exemple_fr": "Je te félicite !"},
                {"de": "Das steht dir gut.", "fr": "Ça te va bien.",
                 "exemple": "Der Rock steht dir gut.", "exemple_fr": "La jupe te va bien."},
                {"de": "Du siehst toll aus!", "fr": "Tu es superbe !",
                 "exemple": "Du siehst heute toll aus!", "exemple_fr": "Tu es superbe aujourd'hui !"},
                {"de": "aussehen (sieht aus)", "fr": "avoir l'air",
                 "exemple": "Das sieht gut aus.", "exemple_fr": "Ça a l'air bien."},
                {"de": "schick", "fr": "élégant, chic",
                 "exemple": "Schick! Wo hast du das gekauft?", "exemple_fr": "Élégant ! Où l'as-tu acheté ?"},
                {"de": "der Geschmack", "fr": "le goût",
                 "exemple": "Das ist mein Geschmack.", "exemple_fr": "C'est mon goût."},
                {"de": "der Stil, -e", "fr": "le style",
                 "exemple": "Das ist genau dein Stil.", "exemple_fr": "C'est exactement ton style."},
                {"de": "das Kompliment, -e", "fr": "le compliment",
                 "exemple": "Danke für das Kompliment!", "exemple_fr": "Merci pour le compliment !"},
                {"de": "die Meinung, -en", "fr": "l'avis, l'opinion",
                 "exemple": "Wie ist deine Meinung?", "exemple_fr": "Quel est ton avis ?"},
                {"de": "einkaufen (kauft ein)", "fr": "faire des achats",
                 "exemple": "Ich gehe mit dir einkaufen.", "exemple_fr": "Je vais faire les magasins avec toi."},
                {"de": "die Umkleidekabine, -n", "fr": "la cabine d'essayage",
                 "exemple": "Die Umkleidekabine ist besetzt.", "exemple_fr": "La cabine est occupée."},
                {"de": "die Abteilung, -en", "fr": "le rayon (magasin)",
                 "exemple": "Die Abteilung ist im ersten Stock.", "exemple_fr": "Le rayon est au premier étage."},
                {"de": "der erste Stock", "fr": "le premier étage",
                 "exemple": "Die Kasse ist im ersten Stock.", "exemple_fr": "La caisse est au premier étage."},
                {"de": "das Erdgeschoss", "fr": "le rez-de-chaussée",
                 "exemple": "Die Schuhe sind im Erdgeschoss.", "exemple_fr": "Les chaussures sont au rez-de-chaussée."},
                {"de": "natürlich", "fr": "bien sûr",
                 "exemple": "Natürlich, probieren Sie es an.", "exemple_fr": "Bien sûr, essayez-le."},
                {"de": "wirklich", "fr": "vraiment",
                 "exemple": "Meinst du das wirklich?", "exemple_fr": "Tu le penses vraiment ?"},
                {"de": "nett", "fr": "gentil, aimable",
                 "exemple": "Das ist nett von dir.", "exemple_fr": "C'est gentil de ta part."},
                {"de": "auffällig", "fr": "voyant, tapageur",
                 "exemple": "Die Farbe ist zu auffällig.", "exemple_fr": "La couleur est trop voyante."},
                {"de": "unauffällig", "fr": "discret",
                 "exemple": "Ich mag unauffällige Kleidung.", "exemple_fr": "J'aime les vêtements discrets."},
                {"de": "unbedingt", "fr": "absolument",
                 "exemple": "Du musst es unbedingt anprobieren.",
                 "exemple_fr": "Tu dois absolument l'essayer."},
                {"de": "übrigens", "fr": "d'ailleurs, au fait",
                 "exemple": "Übrigens, das steht dir sehr gut.",
                 "exemple_fr": "D'ailleurs, ça te va vraiment bien."},
            ],
        },
        "erreurs": [
            {"faux": "Das steht dich gut.", "juste": "Das steht dir gut.",
             "pourquoi": "stehen appelle le datif : dir, pas dich."},
            {"faux": "Kannst du mich helfen?", "juste": "Kannst du mir helfen?",
             "pourquoi": "helfen est un verbe au datif, contrairement au français « aider quelqu'un »."},
            {"faux": "Ich gefalle die Jacke.", "juste": "Die Jacke gefällt mir.",
             "pourquoi": "Le sujet est la chose ; la personne au datif. On ne peut pas « gefallen » quelque chose."},
            {"faux": "Ich danke Sie sehr.", "juste": "Ich danke Ihnen sehr.",
             "pourquoi": "danken veut le datif : Ihnen au vouvoiement, dir au tutoiement."},
            {"faux": "Ich gehe zu dem Kaufhaus.", "juste": "Ich gehe zum Kaufhaus.",
             "pourquoi": "zu + dem se contracte toujours en zum."},
        ],
        "dialogues": [
            {
                "titre": "Ein Kompliment unter Kolleginnen",
                "presentation": (
                    "Deux collègues se retrouvent le lundi. Tutoiement entre elles."
                ),
                "lignes": [
                    {"qui": "Lalao", "de": "Morgen, Hasina! Du siehst heute toll aus!", "fr": "Bonjour, Hasina ! Tu es superbe aujourd'hui !"},
                    {"qui": "Hasina", "de": "Danke! Das ist nett von dir.", "fr": "Merci ! C'est gentil de ta part."},
                    {"qui": "Lalao", "de": "Ist das neu?", "fr": "C'est neuf ?"},
                    {"qui": "Hasina", "de": "Ja, ich habe es am Samstag gekauft.", "fr": "Oui, je l'ai acheté samedi."},
                    {"qui": "Lalao", "de": "Die Farbe steht dir wirklich gut.", "fr": "La couleur te va vraiment bien."},
                    {"qui": "Hasina", "de": "Meinst du? Ich war nicht sicher.", "fr": "Tu trouves ? Je n'étais pas sûre."},
                    {"qui": "Lalao", "de": "Doch, blau ist dein Stil.", "fr": "Si, le bleu est ton style."},
                    {"qui": "Hasina", "de": "Und die Jacke? Gefällt sie dir?", "fr": "Et la veste ? Elle te plaît ?"},
                    {"qui": "Lalao", "de": "Sehr. Wo hast du sie gekauft?", "fr": "Beaucoup. Où l'as-tu achetée ?"},
                    {"qui": "Hasina", "de": "Im Kaufhaus in der Innenstadt. Es war günstig!", "fr": "Au grand magasin du centre-ville. C'était bon marché !"},
                ],
                "explications": [
                    {"expression": "Du siehst toll aus", "sens": "Tu es superbe", "note": "aussehen, séparable : aus à la fin. Compliment global sur la personne."},
                    {"expression": "Die Farbe steht dir", "sens": "La couleur te va", "note": "stehen + datif. On dit aussi Das steht dir gut."},
                    {"expression": "Doch", "sens": "Si (réponse à une question négative)", "note": "Doch contredit une négation ou un doute. C'est le mot allemand que le français rend par « si »."},
                ],
            },
            {
                "titre": "Im Laden — die Beratung",
                "presentation": (
                    "Un client hésite, une vendeuse conseille. Vouvoiement."
                ),
                "lignes": [
                    {"qui": "Der Verkäufer", "de": "Kann ich Ihnen helfen?", "fr": "Puis-je vous aider ?"},
                    {"qui": "Tovo", "de": "Ich suche ein Geschenk für meine Mutter.", "fr": "Je cherche un cadeau pour ma mère."},
                    {"qui": "Der Verkäufer", "de": "Wie gefällt ihr denn Blau?", "fr": "Est-ce que le bleu lui plaît ?"},
                    {"qui": "Tovo", "de": "Sehr gut. Blau steht ihr.", "fr": "Beaucoup. Le bleu lui va."},
                    {"qui": "Der Verkäufer", "de": "Dann zeige ich Ihnen diesen Schal.", "fr": "Alors je vous montre cette écharpe."},
                    {"qui": "Tovo", "de": "Der ist schön. Was kostet er?", "fr": "Elle est belle. Combien coûte-t-elle ?"},
                    {"qui": "Der Verkäufer", "de": "Neunzehn Euro. Das ist ein Sonderangebot.", "fr": "Dix-neuf euros. C'est une offre spéciale."},
                    {"qui": "Tovo", "de": "Perfekt. Ich nehme ihn. Kann ich mit Karte zahlen?", "fr": "Parfait. Je la prends. Puis-je payer par carte ?"},
                    {"qui": "Der Verkäufer", "de": "Natürlich. Die Kasse ist dort vorne.", "fr": "Bien sûr. La caisse est là devant."},
                    {"qui": "Tovo", "de": "Danke für Ihre Hilfe!", "fr": "Merci pour votre aide !"},
                    {"qui": "Der Verkäufer", "de": "Gern. Ihre Mutter wird sich freuen.", "fr": "Volontiers. Votre mère sera contente."},
                ],
                "explications": [
                    {"expression": "Wie gefällt ihr Blau?", "sens": "Le bleu lui plaît-il ?", "note": "ihr = à elle (datif). gefallen + datif pour la personne concernée."},
                    {"expression": "Ich nehme ihn", "sens": "Je le prends", "note": "ihn reprend der Schal (masculin, accusatif)."},
                    {"expression": "sich freuen", "sens": "se réjouir", "note": "Sie wird sich freuen = elle sera contente. Futur avec werden."},
                ],
            },
        ],
        "resume": (
            "Le datif est le cas de la personne à qui quelque chose arrive. Six "
            "verbes l'imposent : **gefallen, passen, stehen, helfen, danken, "
            "gehören**. Deux formes changent au singulier : **mich → mir**, **dich → "
            "dir**. Le compliment allemand est direct et se reçoit par un simple "
            "**Danke**. Et cinq prépositions ne quittent jamais le datif : *bei, mit, "
            "nach, von, zu*."
        ),
        "essentiel": [
            "mir · dir · ihm · ihr · uns · euch · ihnen / Ihnen",
            "Das steht dir gut (stehen + datif)",
            "gefallen · passen · stehen · helfen · danken · gehören",
            "mich/dich = accusatif ; mir/dir = datif",
            "bei · mit · nach · von · zu + datif",
            "Ein Kompliment: Danke! Das ist nett von dir.",
        ],
    },
    # -----------------------------------------------------------------------
    {
        "cle": "c11-l03",
        "ordre": 3,
        "minutes": 34,
        "titre_de": "Ich habe die Jacke anprobiert — das Perfekt",
        "titre_fr": "J'ai essayé la veste — le parfait des verbes à particule",
        "objectifs": [
            "Former le participe passé des verbes séparables et inséparables.",
            "Raconter un achat au parfait.",
            "Distinguer les particules séparables des préfixes inséparables.",
            "Situer une action dans le temps : zuerst, dann, danach, schließlich.",
        ],
        "intro": (
            "Le parfait a été installé au chapitre 6 ; il s'agit ici d'un point de "
            "précision, celui qui trahit les apprenants avancés : **ge- se glisse "
            "entre la particule et le verbe** pour les verbes séparables "
            "(*an**ge**probiert*), mais **disparaît complétement** pour les verbes à "
            "préfixe inséparable (*verkauft*, jamais *geverkauft*). Deux règles, "
            "deux réflexes — et un récit d'achat qui tient debout."
        ),
        "explication": [
            {
                "titre": "1. Das Perfekt — rappel de la structure",
                "texte": (
                    "Le parfait se forme avec **haben** ou **sein** au présent, suivi "
                    "du **participe passé** placé en fin de phrase :\n\n"
                    "> **Ich habe** die Jacke **anprobiert**.\n"
                    "> **Wir sind** ins Kaufhaus **gegangen**.\n\n"
                    "**La Satzklammer** — la parenthèse verbale — encadre le reste de "
                    "la phrase. Tout ce qui complète le verbe se place entre "
                    "l'auxiliaire et le participe.\n\n"
                    "| Auxiliaire | Emploi | Exemple |\n|---|---|---|\n"
                    "| **haben** | verbes transitifs, verbes d'état | Ich habe gekauft. |\n"
                    "| **sein** | verbes de mouvement, changement d'état | Ich bin gefahren. |\n\n"
                    "**Point à ne pas oublier** : les verbes de position (*stehen, "
                    "liegen, sitzen*) prennent **haben** au parfait, même s'ils "
                    "décrivent un lieu."
                ),
            },
            {
                "titre": "2. Trennbare Verben — le ge- s'insère",
                "texte": (
                    "Pour un verbe **séparable**, le participe se construit en "
                    "enfermant la particule autour de ge- :\n\n"
                    "> particule + **ge** + radical + **-t** (ou -en pour les "
                    "irréguliers)\n\n"
                    "| Infinitif | Participe |\n|---|---|\n"
                    "| **an**probieren | **an**geprobiert |\n"
                    "| **an**ziehen | **an**gezogen (irrégulier) |\n"
                    "| **ein**kaufen | **ein**gekauft |\n"
                    "| **auf**stehen | **auf**gestanden (irrégulier) |\n"
                    "| **mit**nehmen | **mit**genommen (irrégulier) |\n"
                    "| **um**tauschen | **um**getauscht |\n"
                    "| **zu**machen | **zu**gemacht |\n\n"
                    "Exemples :\n"
                    "- *Ich habe die Jacke **anprobiert**.*\n"
                    "- *Sie hat die Schuhe **umgetauscht**.*\n"
                    "- *Wir haben im Kaufhaus **eingekauft**.*\n\n"
                    "**Vigilance** : le ge- ne se place **jamais** avant la "
                    "particule. *GeproBIERt an* est impossible."
                ),
            },
            {
                "titre": "3. Untrennbare Verben — jamais de ge-",
                "texte": (
                    "Quatre préfixes sont **inséparables** et ne prennent **jamais** "
                    "ge- au participe : **be-, ver-, er-, ge-**. On les retient par "
                    "l'astuce *be-ver-er-ge*, ou par la phrase mnémotechnique "
                    "« **be**aucoup, **ver**s, **er**reur, **ge**nre ».\n\n"
                    "| Infinitif | Participe | Erreur à éviter |\n|---|---|---|\n"
                    "| **be**zahlen | **be**zahlt | ✗ gebezahlt |\n"
                    "| **ver**kaufen | **ver**kauft | ✗ geverkauft |\n"
                    "| **er**klären | **er**klärt | ✗ gegerklärt |\n"
                    "| **ge**fallen | **ge**fallen | ✗ geggefallen (irrégulier) |\n"
                    "| **be**kommen | **be**kommen | ✗ gebekommen |\n"
                    "| **ver**gessen | **ver**gessen | ✗ gevergessen |\n\n"
                    "**Remarque sur gefallen** : le verbe commence par *ge-* sans que "
                    "ce soit une marque de participe. *Die Jacke hat mir gefallen* — "
                    "c'est bien un parfait, et il n'y a qu'un seul *ge-*.\n\n"
                    "**Les verbes en -ieren** suivent la même règle, sans ge- non "
                    "plus : *probieren* → **probiert**, *fotografieren* → "
                    "**fotografiert**. Ce point est déjà acquis au chapitre 10."
                ),
            },
            {
                "titre": "4. Die unregelmäßigen Partizipien",
                "texte": (
                    "Les verbes forts changent de voyelle et prennent **-en** au lieu "
                    "de -t. Ceux du chapitre :\n\n"
                    "| Infinitif | Participe |\n|---|---|\n"
                    "| **tragen** | getragen |\n"
                    "| **nehmen** | genommen |\n"
                    "| **geben** | gegeben |\n"
                    "| **finden** | gefunden |\n"
                    "| **stehen** | gestanden |\n"
                    "| **anziehen** | angezogen |\n"
                    "| **anbieten** | angeboten |\n\n"
                    "**Moyen de les retenir** : la liste des verbes irréguliers du "
                    "manuel (Anhang, page 160) se lit par familles de voyelles : "
                    "*a → a* (tragen/getragen), *e → o* (nehmen/genommen), *i → u* "
                    "(finden/gefunden).\n\n"
                    "**Les trois qu'on écrit le plus souvent** dans un récit d'achat : "
                    "*gegessen* (mangé), *getrunken* (bu), *genommen* (pris)."
                ),
            },
            {
                "titre": "5. Ein Einkauf erzählen — raconter un achat",
                "texte": (
                    "Un récit d'achat tient en cinq étapes, et chacune a son "
                    "connecteur :\n\n"
                    "| Connecteur | Sens |\n|---|---|\n"
                    "| **zuerst** | d'abord |\n"
                    "| **dann** | ensuite |\n"
                    "| **danach** | après cela |\n"
                    "| **schließlich** | finalement |\n"
                    "| **zum Schluss** | pour finir |\n\n"
                    "**Exemple complet** :\n"
                    "> *Zuerst bin ich ins Kaufhaus gegangen. Dann habe ich eine "
                    "Jacke gesehen und sie anprobiert. Danach habe ich die Farbe "
                    "geprüft. Schließlich habe ich sie **b**ezahlt und bin nach Hause "
                    "gegangen.*\n\n"
                    "**Remarque sur l'ordre** : avec un connecteur en tête, le verbe "
                    "conjugué vient en **deuxième position** — c'est l'inversion : "
                    "*Dann **habe** ich …*, jamais *Dann ich habe …*.\n\n"
                    "**Le préterit de sein et haben** (*war*, *hatte*) reste préférable "
                    "à l'oral pour les états (*Es war teuer*), et le parfait pour les "
                    "actions."
                ),
            },
            {
                "titre": "6. seit / vor / in — situer dans le temps",
                "texte": (
                    "Trois prépositions de temps, avec le datif :\n"
                    "- **seit** + datif — depuis : *Seit einem Jahr trage ich Brille.*\n"
                    "- **vor** + datif — il y a : *Vor drei Jahren habe ich sie "
                    "gekauft.*\n"
                    "- **in** + datif — dans (futur) : *In zwei Wochen beginnt der "
                    "Schlussverkauf.*\n\n"
                    "**Point de vocabulaire** : *seit* appelle le **présent** en "
                    "allemand là où le français emploie souvent un passé : *Seit "
                    "zwei Jahren **arbeite** ich hier.* — Je travaille ici depuis deux "
                    "ans.\n\n"
                    "**Avec une durée** : *Ich habe **seit** zehn Minuten **gewartet**.* "
                    "— J'attends depuis dix minutes."
                ),
            },
            {
                "titre": "7. Kleidung und Kaufhäuser — Landeskunde",
                "texte": (
                    "Quelques repères allemands pour situer un magasin :\n\n"
                    "| Enseigne | Quoi |\n|---|---|\n"
                    "| **Kaufhof / Galeria** | grand magasin historique |\n"
                    "| **C&A** | mode familiale |\n"
                    "| **Zara · H&M** | mode rapide |\n"
                    "| **Second-Hand-Laden** | friperie |\n"
                    "| **Flohmarkt** | marché aux puces |\n\n"
                    "**Le centre-ville** : *die Innenstadt* (hypercentre), *die "
                    "Fußgängerzone* (rue piétonne), *das Einkaufszentrum* (centre "
                    "commercial). Les magasins ferment **le dimanche** — sauf dans "
                    "les gares et aux stations-service, d'où l'expression *Sonntags "
                    "ist alles zu* (le dimanche, tout est fermé).\n\n"
                    "**Les soldes** ont deux noms : *der Winterschlussverkauf* "
                    "(janvier) et *der Sommerschlussverkauf* (juillet). Ce ne sont "
                    "plus des périodes légalement encadrées depuis 2004, mais les "
                    "enseignes les maintiennent."
                ),
            },
            {
                "titre": "8. Berlin — Trendstadt",
                "texte": (
                    "Berlin est la capitale allemande de la mode indépendante, et le "
                    "chapitre du vêtement y fait naturellement allusion.\n\n"
                    "**Quartiers de mode** : *Mitte* (boutiques de créateurs), "
                    "*Kreuzberg* (vintage et friperies), *Prenzlauer Berg* (mode "
                    "enfantine et familiale).\n\n"
                    "**La Berlin Fashion Week** a lieu deux fois par an (janvier et "
                    "juillet). Elle s'est imposée depuis 2007 comme la semaine de la "
                    "mode alternative en Europe, à côté de Paris et Milan.\n\n"
                    "**Vocabulaire du secteur** : *der Designer*, *das Label*, *die "
                    "Kollektion*, *der Laufsteg* (le podium), *nachhaltige Mode* (mode "
                    "durable).\n\n"
                    "**À l'oral** : *Berlin ist bekannt für seinen Stil.* — Berlin est "
                    "connu pour son style."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — le participe passé",
            "points": [
                {"son": "ge-", "explication": "« gué- » toujours non accentué : la voyelle du radical porte l'accent.",
                 "exemples": ["gekauft → gué-KAOFT", "gegangen → gué-GANG-uen",
                              "anprobiert → AN-guo-piirt"]},
                {"son": "-t / -en", "explication": "La terminaison du participe est sourde en -t, plus ouverte en -en.",
                 "exemples": ["gekauft → gué-KAOFT", "gefunden → gué-FOUN-den",
                              "genommen → gué-NO-men"]},
                {"son": "un- / an-", "explication": "La particule est accentuée : c'est elle qu'on entend d'abord.",
                 "exemples": ["UNgetauscht → OUN-guo-tao-sht", "ANgezogen → AN-guo-tso-guén"]},
                {"son": "schließlich", "explication": "« CHLUSS-likh » : le ch dur, le ß en sifflante forte.",
                 "exemples": ["schließlich → CHLUESS-likh", "zuerst → TSOU-èrst"]},
                {"son": "seit", "explication": "« zaït » : ei se prononce toujours « aï ».",
                 "exemples": ["seit zwei Jahren → zaït tsvai YA-ren", "vor drei Tagen → for draï TA-guén"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — le parfait du vêtement",
            "entrees": [
                {"de": "anprobiert", "fr": "essayé (participe)",
                 "exemple": "Ich habe die Jacke anprobiert.", "exemple_fr": "J'ai essayé la veste."},
                {"de": "angezogen", "fr": "mis (participe de anziehen)",
                 "exemple": "Sie hat das Kleid angezogen.", "exemple_fr": "Elle a mis la robe."},
                {"de": "eingekauft", "fr": "acheté (participe de einkaufen)",
                 "exemple": "Wir haben im Zentrum eingekauft.", "exemple_fr": "Nous avons fait des achats au centre-ville."},
                {"de": "umgetauscht", "fr": "échangé (participe)",
                 "exemple": "Ich habe die Schuhe umgetauscht.", "exemple_fr": "J'ai échangé les chaussures."},
                {"de": "bezahlt", "fr": "payé (participe de bezahlen)",
                 "exemple": "Ich habe mit Karte bezahlt.", "exemple_fr": "J'ai payé par carte."},
                {"de": "verkauft", "fr": "vendu (participe de verkaufen)",
                 "exemple": "Sie hat die Jacke verkauft.", "exemple_fr": "Elle a vendu la veste."},
                {"de": "genommen", "fr": "pris (participe de nehmen)",
                 "exemple": "Ich habe die blaue genommen.", "exemple_fr": "J'ai pris la bleue."},
                {"de": "getragen", "fr": "porté (participe de tragen)",
                 "exemple": "Er hat einen Mantel getragen.", "exemple_fr": "Il a porté un manteau."},
                {"de": "gefunden", "fr": "trouvé (participe de finden)",
                 "exemple": "Ich habe nichts gefunden.", "exemple_fr": "Je n'ai rien trouvé."},
                {"de": "gefallen (hat gefallen)", "fr": "plu (participe)",
                 "exemple": "Die Jacke hat mir gefallen.", "exemple_fr": "La veste m'a plu."},
                {"de": "zuerst", "fr": "d'abord",
                 "exemple": "Zuerst bin ich ins Kaufhaus gegangen.", "exemple_fr": "D'abord, je suis allé au grand magasin."},
                {"de": "dann", "fr": "ensuite",
                 "exemple": "Dann habe ich sie anprobiert.", "exemple_fr": "Ensuite, je l'ai essayée."},
                {"de": "danach", "fr": "après cela",
                 "exemple": "Danach habe ich bezahlt.", "exemple_fr": "Après cela, j'ai payé."},
                {"de": "schließlich", "fr": "finalement",
                 "exemple": "Schließlich bin ich nach Hause gegangen.", "exemple_fr": "Finalement, je suis rentré."},
                {"de": "zum Schluss", "fr": "pour finir",
                 "exemple": "Zum Schluss habe ich noch Schuhe gekauft.", "exemple_fr": "Pour finir, j'ai encore acheté des chaussures."},
                {"de": "seit", "fr": "depuis",
                 "exemple": "Seit einem Jahr kaufe ich dort.", "exemple_fr": "Depuis un an, j'achète là-bas."},
                {"de": "vor", "fr": "il y a",
                 "exemple": "Vor zwei Wochen war ich dort.", "exemple_fr": "Il y a deux semaines, j'y étais."},
                {"de": "die Innenstadt, -̈e", "fr": "le centre-ville",
                 "exemple": "Die Innenstadt ist sonntags leer.", "exemple_fr": "Le centre-ville est vide le dimanche."},
                {"de": "die Fußgängerzone, -n", "fr": "la rue piétonne",
                 "exemple": "Ich gehe durch die Fußgängerzone.", "exemple_fr": "Je traverse la rue piétonne."},
                {"de": "das Einkaufszentrum, -en", "fr": "le centre commercial",
                 "exemple": "Das Einkaufszentrum ist neu.", "exemple_fr": "Le centre commercial est neuf."},
                {"de": "der Schlussverkauf", "fr": "les soldes de fin de saison",
                 "exemple": "Im Juli ist Sommerschlussverkauf.", "exemple_fr": "En juillet, ce sont les soldes d'été."},
                {"de": "das Sonderangebot, -e", "fr": "l'offre spéciale",
                 "exemple": "Das ist ein Sonderangebot.", "exemple_fr": "C'est une offre spéciale."},
                {"de": "die Quittung, -en", "fr": "le ticket de caisse",
                 "exemple": "Kann ich die Quittung haben?", "exemple_fr": "Puis-je avoir le ticket ?"},
                {"de": "mit Karte zahlen", "fr": "payer par carte",
                 "exemple": "Kann ich mit Karte zahlen?", "exemple_fr": "Puis-je payer par carte ?"},
                {"de": "bar zahlen", "fr": "payer en espèces",
                 "exemple": "Ich zahle lieber bar.", "exemple_fr": "Je préfère payer en espèces."},
                {"de": "anziehen (zieht an)", "fr": "mettre (un vêtement)",
                 "exemple": "Ich ziehe die Jacke an.", "exemple_fr": "Je mets la veste."},
                {"de": "ausziehen (zieht aus)", "fr": "enlever (un vêtement)",
                 "exemple": "Zieh die Schuhe aus!", "exemple_fr": "Enlève tes chaussures !"},
                {"de": "der Laufsteg, -e", "fr": "le podium",
                 "exemple": "Die Models gehen auf den Laufsteg.", "exemple_fr": "Les mannequins montent sur le podium."},
                {"de": "nachhaltig", "fr": "durable",
                 "exemple": "Nachhaltige Mode ist teurer.", "exemple_fr": "La mode durable est plus chère."},
                {"de": "günstig", "fr": "avantageux",
                 "exemple": "Es war sehr günstig.", "exemple_fr": "C'était très avantageux."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe geverkauft.", "juste": "Ich habe verkauft.",
             "pourquoi": "ver- est inséparable : jamais de ge- au participe."},
            {"faux": "Ich habe geproBIERt an.", "juste": "Ich habe anprobiert.",
             "pourquoi": "Le ge- s'insère entre la particule et le radical : an-ge-probiert."},
            {"faux": "Ich habe ins Kaufhaus gegangen.", "juste": "Ich bin ins Kaufhaus gegangen.",
             "pourquoi": "gehen est un verbe de mouvement : il prend sein au parfait."},
            {"faux": "Dann ich habe bezahlt.", "juste": "Dann habe ich bezahlt.",
             "pourquoi": "Après un connecteur en tête, le verbe conjugué occupe la deuxième place — inversion."},
            {"faux": "Ich habe die Jacke bezahlt gut.", "juste": "Ich habe die Jacke gut bezahlt.",
             "pourquoi": "L'adverbe se place avant le participe, à l'intérieur de la parenthèse verbale."},
        ],
        "dialogues": [
            {
                "titre": "Nach dem Einkauf — was hast du gekauft?",
                "presentation": (
                    "Deux amies se retrouvent après une après-midi de magasins. "
                    "Tutoiement."
                ),
                "lignes": [
                    {"qui": "Vola", "de": "Und, was hast du gekauft?", "fr": "Alors, qu'as-tu acheté ?"},
                    {"qui": "Nirina", "de": "Zuerst habe ich nichts gefunden.", "fr": "D'abord, je n'ai rien trouvé."},
                    {"qui": "Vola", "de": "Wirklich? Und dann?", "fr": "Vraiment ? Et ensuite ?"},
                    {"qui": "Nirina", "de": "Dann bin ich ins Einkaufszentrum gegangen.", "fr": "Ensuite, je suis allée au centre commercial."},
                    {"qui": "Vola", "de": "Und dort?", "fr": "Et là-bas ?"},
                    {"qui": "Nirina", "de": "Dort habe ich eine Jacke gesehen und anprobiert.", "fr": "Là-bas, j'ai vu une veste et je l'ai essayée."},
                    {"qui": "Vola", "de": "Und? Hat sie dir gefallen?", "fr": "Et alors ? Elle t'a plu ?"},
                    {"qui": "Nirina", "de": "Sehr! Aber sie war zu teuer.", "fr": "Beaucoup ! Mais elle était trop chère."},
                    {"qui": "Vola", "de": "Also hast du sie nicht gekauft?", "fr": "Donc tu ne l'as pas achetée ?"},
                    {"qui": "Nirina", "de": "Nein. Aber ich habe die Schuhe bezahlt, sie waren im Angebot.", "fr": "Non. Mais j'ai payé les chaussures, elles étaient en promotion."},
                    {"qui": "Vola", "de": "Gut gemacht! Zeig sie mir!", "fr": "Bien joué ! Montre-les-moi !"},
                ],
                "explications": [
                    {"expression": "Was hast du gekauft?", "sens": "Qu'as-tu acheté ?", "note": "Parfait : auxiliaire haben, participe gekauft en fin de phrase."},
                    {"expression": "sie war zu teuer", "sens": "elle était trop chère", "note": "Préterit de sein : war. Les états s'expriment au préterit même à l'oral."},
                    {"expression": "im Angebot", "sens": "en promotion", "note": "Im Angebot sein = être en promotion. Plus courant que Sonderangebot dans la conversation."},
                ],
            },
            {
                "titre": "Ein Umtausch im Kaufhaus",
                "presentation": (
                    "Un client rapporte un article trop petit. Vouvoiement commercial."
                ),
                "lignes": [
                    {"qui": "Der Verkäufer", "de": "Guten Tag, kann ich Ihnen helfen?", "fr": "Bonjour, puis-je vous aider ?"},
                    {"qui": "Frau Rasoa", "de": "Ich habe gestern diese Bluse gekauft.", "fr": "J'ai acheté ce chemisier hier."},
                    {"qui": "Der Verkäufer", "de": "Gibt es ein Problem?", "fr": "Y a-t-il un problème ?"},
                    {"qui": "Frau Rasoa", "de": "Sie ist zu klein. Ich habe Größe vierzig gebraucht.", "fr": "Il est trop petit. J'avais besoin du quarante."},
                    {"qui": "Der Verkäufer", "de": "Haben Sie die Quittung?", "fr": "Avez-vous le ticket de caisse ?"},
                    {"qui": "Frau Rasoa", "de": "Ja, hier bitte.", "fr": "Oui, voici."},
                    {"qui": "Der Verkäufer", "de": "Danke. Möchten Sie umtauschen oder zurückgeben?", "fr": "Merci. Voulez-vous échanger ou vous faire rembourser ?"},
                    {"qui": "Frau Rasoa", "de": "Umtauschen, bitte. Haben Sie sie in vierzig?", "fr": "Échanger, s'il vous plaît. L'avez-vous en quarante ?"},
                    {"qui": "Der Verkäufer", "de": "Einen Moment… Ja, in blau und in weiß.", "fr": "Un instant… Oui, en bleu et en blanc."},
                    {"qui": "Frau Rasoa", "de": "Dann nehme ich die blaue. Danke!", "fr": "Alors je prends la bleue. Merci !"},
                ],
                "explications": [
                    {"expression": "Gibt es ein Problem?", "sens": "Y a-t-il un problème ?", "note": "es gibt + accusatif : la formule d'ouverture d'un service après-vente."},
                    {"expression": "zurückgeben", "sens": "rendre, se faire rembourser", "note": "Verbe séparable : zurück- à la fin, participe zurückgegeben."},
                    {"expression": "Haben Sie sie in vierzig?", "sens": "L'avez-vous en quarante ?", "note": "En allemand, la taille se dit avec in + datif : in vierzig."},
                ],
            },
        ],
        "resume": (
            "Le parfait des verbes à particule repose sur deux réflexes opposés : "
            "**ge- s'insère** dans les séparables (*angezogen*, *eingekauft*) et "
            "**disparaît** dans les inséparables (*verkauft*, *bezahlt*). Les verbes "
            "en -ieren suivent les inséparables. **sein** accompagne les mouvements, "
            "**haben** tout le reste. Et un récit d'achat s'articule avec *zuerst, "
            "dann, danach, schließlich* — en n'oubliant jamais l'inversion après le "
            "connecteur."
        ),
        "essentiel": [
            "anprobiert · angezogen · eingekauft · umgetauscht",
            "verkauft · bezahlt · erklärt — jamais de ge-",
            "Ich bin ins Kaufhaus gegangen (sein)",
            "Zuerst … dann … danach … schließlich",
            "seit + datif (depuis) · vor + datif (il y a)",
            "be- ver- er- ge- : inséparables",
        ],
    },
]

EXERCICES: list[dict] = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c11", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- c11-l01 : vêtements et couleurs -----------------------------------
_ex("c11-l01-ex01", "c11-l01", "qcm", "decouverte",
    "Quel vêtement est-ce ?",
    [
        {"q": "Un vêtement féminin qui se porte sur les jambes :",
         "choix": ["der Rock", "das Hemd", "der Mantel", "der Schal"], "bonne": 0,
         "explication": "der Rock = la jupe. Attention : au pluriel Röcke, comme toujours avec l'umlaut."},
        {"q": "« la chemise » en allemand :",
         "choix": ["das Kleid", "das Hemd", "die Bluse", "der Pullover"], "bonne": 1,
         "explication": "das Hemd = la chemise (homme) ; die Bluse = le chemisier."},
        {"q": "Le genre de « Jacke » :",
         "choix": ["der", "die", "das", "aucun"], "bonne": 1,
         "explication": "die Jacke, ein composé féminin — comme Regenjacke, Winterjacke."},
        {"q": "« les chaussures » :",
         "choix": ["der Schuh", "die Schuhe", "das Schuh", "die Schüh"], "bonne": 1,
         "explication": "Le pluriel est la forme normale pour une paire : meine Schuhe."},
        {"q": "Quelle couleur n'est pas une couleur ?",
         "choix": ["grau", "braun", "weit", "gelb"], "bonne": 2,
         "explication": "weit signifie large — ce n'est pas une couleur."},
    ])

_ex("c11-l01-ex02", "c11-l01", "qcm", "entrainement",
    "Welcher / welches / welche : choisissez la forme correcte.",
    [
        {"q": "« ___ Jacke meinst du? »",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 2,
         "explication": "die Jacke est féminin : welche."},
        {"q": "« ___ Hemd gefällt dir? »",
         "choix": ["Welcher", "Welches", "Welche", "Welchem"], "bonne": 1,
         "explication": "das Hemd est neutre : welches."},
        {"q": "« ___ Pullover nimmst du? »",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 0,
         "explication": "der Pullover est masculin : welcher."},
        {"q": "« ___ Schuhe passen dir? »",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 2,
         "explication": "Pluriel : welche."},
        {"q": "« ___ Größe haben Sie? »",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 2,
         "explication": "die Größe est féminin : welche Größe."},
    ])

_ex("c11-l01-ex03", "c11-l01", "complete", "entrainement",
    "Complétez avec dieser / dieses / diese.",
    [
        {"q": "___ Mantel ist zu teuer. (masculin)", "bonne": ["Dieser"],
         "explication": "der Mantel : dieser."},
        {"q": "___ Kleid gefällt mir. (neutre)", "bonne": ["Dieses"],
         "explication": "das Kleid : dieses."},
        {"q": "___ Farbe steht dir gut. (féminin)", "bonne": ["Diese"],
         "explication": "die Farbe : diese."},
        {"q": "___ Schuhe sind zu eng. (pluriel)", "bonne": ["Diese"],
         "explication": "Pluriel : diese."},
        {"q": "___ Jacke nehme ich. (féminin)", "bonne": ["Diese"],
         "explication": "die Jacke : diese."},
    ])

_ex("c11-l01-ex04", "c11-l01", "vrai_faux", "entrainement",
    "Vrai ou faux : la phrase est-elle correcte ?",
    [
        {"q": "« Die Farbe passt mir gut. » (pour dire que la couleur me va bien)", "bonne": False,
         "explication": "passen = convenir par la taille. Pour une couleur, c'est stehen : Die Farbe steht mir gut."},
        {"q": "« Die Jacke ist teuer. »", "bonne": True,
         "explication": "Phrase correcte : teuer après sein reste invariable."},
        {"q": "« Welcher Hemd nimmst du? »", "bonne": False,
         "explication": "das Hemd est neutre : Welches Hemd nimmst du?"},
        {"q": "« Ich probiere die Jacke an. »", "bonne": True,
         "explication": "anprobieren est séparable : an à la fin."},
        {"q": "« Das rote Jacke ist schön. »", "bonne": False,
         "explication": "die Jacke est féminin : Die rote Jacke ist schön."},
    ])

_ex("c11-l01-ex05", "c11-l01", "appariement", "consolidation",
    "Associez chaque mot à sa traduction.",
    [
        {"q": "der Pullover", "bonne": ["le pull"],
         "explication": "der Pullover, pluriel die Pullover (invariable)."},
        {"q": "die Hose", "bonne": ["le pantalon"],
         "explication": "die Hose : féminin, comme die Jacke."},
        {"q": "das Kleid", "bonne": ["la robe"],
         "explication": "das Kleid : neutre ; pluriel die Kleider."},
        {"q": "der Schal", "bonne": ["l'écharpe"],
         "explication": "der Schal : masculin, pluriel die Schals."},
        {"q": "die Mütze", "bonne": ["le bonnet"],
         "explication": "die Mütze : féminin, à ne pas confondre avec der Hut (le chapeau)."},
    ])

_ex("c11-l01-ex06", "c11-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "« Quelle veste prends-tu ? »",
         "bonne": ["Welche Jacke nimmst du?", "Welche Jacke nimmst du"],
         "explication": "welche + nom féminin ; nimmst du (nehmen, 2e pers.)."},
        {"q": "« Cette chemise me plaît. »",
         "bonne": ["Dieses Hemd gefällt mir.", "Dieses Hemd gefällt mir"],
         "explication": "dieses (neutre) + gefallen + datif mir."},
        {"q": "« Le pantalon est à ma taille. »",
         "bonne": ["Die Hose passt mir.", "Die Hose passt mir"],
         "explication": "passen + datif : mir."},
        {"q": "« Puis-je essayer la veste ? »",
         "bonne": ["Kann ich die Jacke anprobieren?", "Kann ich die Jacke anprobieren"],
         "explication": "Modal + infinitif en fin ; anprobieren reste à l'infinitif."},
    ])

    # --- c11-l02 : datif et compliments ------------------------------------
_ex("c11-l02-ex01", "c11-l02", "qcm", "decouverte",
    "Choisissez le pronom au datif.",
    [
        {"q": "« Das steht ___ gut. » (à toi)",
         "choix": ["dich", "dir", "du", "dein"], "bonne": 1,
         "explication": "stehen + datif : dir."},
        {"q": "« Kannst du ___ helfen? » (à moi)",
         "choix": ["mich", "mir", "ich", "mein"], "bonne": 1,
         "explication": "helfen + datif : mir."},
        {"q": "« Das gehört ___ . » (à lui)",
         "choix": ["ihn", "ihm", "er", "sein"], "bonne": 1,
         "explication": "gehören + datif : ihm."},
        {"q": "« Ich danke ___ sehr. » (à vous, poli)",
         "choix": ["Sie", "Ihnen", "euch", "dich"], "bonne": 1,
         "explication": "danken + datif : Ihnen (majuscule de politesse)."},
        {"q": "Quelle forme est identique à l'accusatif et au datif ?",
         "choix": ["ich", "du", "uns", "er"], "bonne": 2,
         "explication": "uns (et euch) ne changent pas ; mich → mir, dich → dir, ihn → ihm."},
    ])

_ex("c11-l02-ex02", "c11-l02", "complete", "entrainement",
    "Complétez avec le pronom personnel au datif.",
    [
        {"q": "Die Jacke gefällt ___ . (à moi)", "bonne": ["mir"],
         "explication": "gefallen + datif : mir."},
        {"q": "Das Kleid steht ___ gut. (à elle)", "bonne": ["ihr"],
         "explication": "ihr = à elle (datif)."},
        {"q": "Ich helfe ___ gern. (à eux)", "bonne": ["ihnen"],
         "explication": "ihnen = à eux (datif), avec un i minuscule."},
        {"q": "Kann ich ___ helfen? (à vous, poli)", "bonne": ["Ihnen"],
         "explication": "Ihnen avec majuscule au vouvoiement."},
        {"q": "Der Kaffee schmeckt ___ . (à nous)", "bonne": ["uns"],
         "explication": "schmecken + datif : uns."},
    ])

_ex("c11-l02-ex03", "c11-l02", "correction", "entrainement",
    "Corrigez chaque phrase.",
    [
        {"q": "Das steht dich gut.", "bonne": ["Das steht dir gut."],
         "explication": "stehen + datif : dir."},
        {"q": "Kannst du mich helfen?", "bonne": ["Kannst du mir helfen?"],
         "explication": "helfen + datif : mir."},
        {"q": "Ich danke Sie sehr.", "bonne": ["Ich danke Ihnen sehr."],
         "explication": "danken + datif de politesse : Ihnen."},
        {"q": "Die Jacke gefällt mich.", "bonne": ["Die Jacke gefällt mir."],
         "explication": "gefallen + datif : mir."},
    ])

_ex("c11-l02-ex04", "c11-l02", "ordre", "entrainement",
    "Remettez les mots dans l'ordre.",
    [
        {"q": "steht / die / dir / Jacke / gut",
         "bonne": ["Die Jacke steht dir gut."],
         "explication": "Sujet + verbe + datif + adverbe + complément."},
        {"q": "mir / gefällt / Farbe / diese",
         "bonne": ["Diese Farbe gefällt mir."],
         "explication": "Le sujet est la chose ; la personne au datif."},
        {"q": "helfen / du / kannst / mir",
         "bonne": ["Kannst du mir helfen?"],
         "explication": "Question : verbe en tête, infinitif à la fin."},
        {"q": "gehört / wem / Jacke / diese",
         "bonne": ["Wem gehört diese Jacke?"],
         "explication": "wem = à qui (datif)."},
    ])

_ex("c11-l02-ex05", "c11-l02", "qcm", "consolidation",
    "mich ou mir ? Choisissez.",
    [
        {"q": "Er sieht ___ jeden Tag.",
         "choix": ["mich", "mir"], "bonne": 0,
         "explication": "sehen + accusatif : mich."},
        {"q": "Er hilft ___ immer.",
         "choix": ["mich", "mir"], "bonne": 1,
         "explication": "helfen + datif : mir."},
        {"q": "Das Kleid gefällt ___ .",
         "choix": ["mich", "mir"], "bonne": 1,
         "explication": "gefallen + datif : mir."},
        {"q": "Sie besucht ___ am Sonntag.",
         "choix": ["mich", "mir"], "bonne": 0,
         "explication": "besuchen + accusatif : mich."},
        {"q": "Das gehört ___ .",
         "choix": ["mich", "mir"], "bonne": 1,
         "explication": "gehören + datif : mir."},
    ])

_ex("c11-l02-ex06", "c11-l02", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "« Ça te va bien. »",
         "bonne": ["Das steht dir gut.", "Das steht dir gut"],
         "explication": "stehen + datif : dir."},
        {"q": "« Peux-tu m'aider ? »",
         "bonne": ["Kannst du mir helfen?", "Kannst du mir helfen"],
         "explication": "helfen + datif : mir. Verbe en tête à la question."},
        {"q": "« Cette couleur lui plaît. » (à elle)",
         "bonne": ["Diese Farbe gefällt ihr.", "Diese Farbe gefällt ihr"],
         "explication": "gefallen + datif : ihr."},
        {"q": "« Je te remercie. »",
         "bonne": ["Ich danke dir.", "Ich danke dir"],
         "explication": "danken + datif : dir."},
    ])

    # --- c11-l03 : le parfait des verbes à particule -----------------------
_ex("c11-l03-ex01", "c11-l03", "qcm", "entrainement",
    "Choisissez le participe passé correct.",
    [
        {"q": "Le participe de « anprobieren » :",
         "choix": ["geanprobiert", "anprobiert", "angeproBIERt", "angeprobt"], "bonne": 1,
         "explication": "Verbe en -ieren : pas de ge-. Le participe est anprobiert."},
        {"q": "Le participe de « einkaufen » :",
         "choix": ["eingekauft", "geeinkauft", "eingekaufen", "gekauft ein"], "bonne": 0,
         "explication": "Séparable : ein-ge-kauft."},
        {"q": "Le participe de « verkaufen » :",
         "choix": ["geverkauft", "verkauft", "vergekauft", "verkaufen"], "bonne": 1,
         "explication": "ver- est inséparable : jamais de ge-."},
        {"q": "Le participe de « anziehen » :",
         "choix": ["angezogen", "angezieht", "geanzogen", "gezogen an"], "bonne": 0,
         "explication": "Séparable et irrégulier : an-ge-zogen."},
        {"q": "Le participe de « bezahlen » :",
         "choix": ["gebezahlt", "bezahlt", "begezahlt", "bezahlen"], "bonne": 1,
         "explication": "be- est inséparable : bezahlt."},
    ])

_ex("c11-l03-ex02", "c11-l03", "complete", "entrainement",
    "Complétez au parfait avec le bon auxiliaire.",
    [
        {"q": "Ich ___ die Jacke anprobiert. (haben)", "bonne": ["habe"],
         "explication": "anprobieren est transitif : haben."},
        {"q": "Wir ___ ins Kaufhaus gegangen. (sein)", "bonne": ["sind"],
         "explication": "gehen est un mouvement : sein."},
        {"q": "Sie ___ die Schuhe umgetauscht. (haben)", "bonne": ["hat"],
         "explication": "umtauschen est transitif : hat."},
        {"q": "Er ___ mit Karte bezahlt. (haben)", "bonne": ["hat"],
         "explication": "bezahlen : haben."},
        {"q": "Ich ___ nach Hause gefahren. (sein)", "bonne": ["bin"],
         "explication": "fahren est un mouvement : sein."},
    ])

_ex("c11-l03-ex03", "c11-l03", "correction", "entrainement",
    "Corrigez le participe passé.",
    [
        {"q": "Ich habe geverkauft.", "bonne": ["Ich habe verkauft."],
         "explication": "ver- est inséparable : pas de ge-."},
        {"q": "Ich habe geanprobiert.", "bonne": ["Ich habe anprobiert."],
         "explication": "Les verbes en -ieren ne prennent pas de ge-."},
        {"q": "Ich bin die Jacke gekauft.", "bonne": ["Ich habe die Jacke gekauft."],
         "explication": "kaufen est transitif : haben."},
        {"q": "Ich habe ins Kino gegangen.", "bonne": ["Ich bin ins Kino gegangen."],
         "explication": "gehen : auxiliaire sein."},
    ])

_ex("c11-l03-ex04", "c11-l03", "ordre", "consolidation",
    "Remettez dans l'ordre du récit.",
    [
        {"q": "ins / bin / zuerst / gegangen / ich / Kaufhaus",
         "bonne": ["Zuerst bin ich ins Kaufhaus gegangen."],
         "explication": "Connecteur en tête → inversion : bin ich."},
        {"q": "anprobiert / dann / habe / sie / ich",
         "bonne": ["Dann habe ich sie anprobiert."],
         "explication": "Parenthèse verbale : habe … anprobiert."},
        {"q": "bezahlt / schließlich / habe / ich",
         "bonne": ["Schließlich habe ich bezahlt."],
         "explication": "Le participe à la fin."},
        {"q": "nach Hause / danach / bin / gegangen / ich",
         "bonne": ["Danach bin ich nach Hause gegangen."],
         "explication": "danach + inversion avec sein."},
    ])

_ex("c11-l03-ex05", "c11-l03", "dictee", "consolidation",
    "Écoutez et écrivez la phrase (dictée).",
    [
        {"q": "Écrivez : « J'ai essayé la veste. »",
         "bonne": ["Ich habe die Jacke anprobiert.", "Ich habe die Jacke anprobiert"],
         "explication": "anprobieren : participe sans ge-, auxiliaire haben."},
        {"q": "Écrivez : « Elle a acheté les chaussures. »",
         "bonne": ["Sie hat die Schuhe gekauft.", "Sie hat die Schuhe gekauft"],
         "explication": "kaufen régulier : gekauft."},
    ])

    # --- Évaluation de fin de chapitre -------------------------------------
_ex("c11-exam", "c11", "evaluation", "consolidation",
    "Évaluation — chapitre 11 : Die Jacke gefällt mir!",
    [
        {"q": "Quel est le genre de « Hemd » ?",
         "choix": ["der", "die", "das", "aucun"], "bonne": 2,
         "explication": "das Hemd, comme das Kleid et das T-Shirt."},
        {"q": "« ___ Rock ist zu kurz. »",
         "choix": ["Welcher", "Welches", "Welche", "Welchen"], "bonne": 0,
         "explication": "der Rock : welcher."},
        {"q": "« ___ Kleid gefällt mir. »",
         "choix": ["Dieser", "Dieses", "Diese", "Diesen"], "bonne": 1,
         "explication": "das Kleid : dieses."},
        {"q": "« Das steht ___ gut. » (à toi)",
         "choix": ["dich", "dir", "du", "dein"], "bonne": 1,
         "explication": "stehen + datif : dir."},
        {"q": "Le participe de « einkaufen » :",
         "choix": ["gekauft", "eingekauft", "geeinkauft", "einkaufen"], "bonne": 1,
         "explication": "ein-ge-kauft : le ge- s'insère après la particule."},
        {"q": "Le participe de « verkaufen » :",
         "choix": ["geverkauft", "verkauft", "vergekauft", "verkaufte"], "bonne": 1,
         "explication": "ver- inséparable : pas de ge-."},
        {"q": "« Ich ___ ins Kaufhaus gegangen. »",
         "choix": ["habe", "bin", "hat", "ist"], "bonne": 1,
         "explication": "gehen : mouvement, auxiliaire sein, 1re personne bin."},
        {"q": "Que signifie « Die Hose passt mir » ?",
         "choix": ["Le pantalon me plaît", "Le pantalon est à ma taille",
                   "Le pantalon me va bien (allure)", "Le pantalon est trop grand"],
         "bonne": 1, "explication": "passen = convenir par la taille. Pour l'allure, c'est stehen."},
        {"q": "Que signifie « Schick! » ?",
         "choix": ["Cher !", "Élégant !", "Trop grand !", "Vieux !"], "bonne": 1,
         "explication": "schick = élégant, chic."},
        {"q": "Quel connecteur signifie « finalement » ?",
         "choix": ["zuerst", "dann", "danach", "schließlich"], "bonne": 3,
         "explication": "zuerst (d'abord), dann (ensuite), danach (après), schließlich (finalement)."},
        {"q": "Traduisez : « Quelle taille faites-vous ? »",
         "bonne": ["Welche Größe haben Sie?", "Welche Größe haben Sie"],
         "explication": "welche Größe + haben Sie (vouvoiement)."},
        {"q": "Traduisez : « Je prends cette veste. »",
         "bonne": ["Ich nehme diese Jacke.", "Ich nehme diese Jacke"],
         "explication": "nehmen + accusatif ; diese au féminin."},
    ])


MODULE = [{
    "cle": "c11",
    "numero": 11,
    "genre": "chapitre",
    "titre_de": "Die Jacke gefällt mir!",
    "titre_fr": "La veste me plaît !",
    "resume_fr": ("Parler des vêtements et des couleurs, faire un compliment, "
                  "acheter et échanger. Pronoms au datif, parfait des verbes à "
                  "particule séparable et inséparable."),
    "objectifs": [
        "Nommer les vêtements et les couleurs avec leur article.",
        "Employer welcher / welches / welche et dieser / dieses / diese.",
        "Utiliser les pronoms personnels au datif.",
        "Faire un compliment et réagir à un compliment.",
        "Raconter un achat au parfait.",
    ],
    "grammaire": ("Welcher? / Welches? / Welche?\n"
                  "dieser / dieses / diese\n"
                  "Personalpronomen im Dativ\n"
                  "Verben mit Dativ : gefallen, passen, stehen, helfen\n"
                  "Partizip II : trennbar und untrennbar\n"
                  "Perfekt mit haben und sein"),
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
