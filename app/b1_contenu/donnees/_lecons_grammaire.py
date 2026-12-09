
#: Leçon ajoutée au module 9 — la déclinaison de l'adjectif après article.
LECON_ADJEKTIV = {
    "cle": "m09-l03",
    "ordre": 3,
    "minutes": 32,
    "titre_de": "Die Adjektivdeklination",
    "titre_fr": "La déclinaison de l'adjectif avec article",
    "objectifs": [
        "Décliner l'adjectif après l'article défini (déclinaison faible).",
        "Décliner l'adjectif après ein, kein et les possessifs (déclinaison mixte).",
        "Reconnaître d'un coup d'œil la terminaison attendue.",
        "Éviter les fautes de terminaison les plus fréquentes.",
    ],
    "intro": ("Quand un adjectif se place **devant un nom**, il prend une "
              "terminaison qui dépend du genre, du cas et du déterminant. "
              "Après der/die/das, la marque est portée par l'article : "
              "l'adjectif prend presque toujours **-e** ou **-en**. Après "
              "ein/kein/mein, l'article ne porte aucune marque au nominatif "
              "masculin et neutre : c'est alors l'adjectif qui la porte. "
              "C'est le point de grammaire le plus visible aux yeux d'un "
              "correcteur — une terminaison fautive se voit immédiatement."),
    "explication": [
        {"titre": "1. La règle qui évite d'apprendre trois tableaux",
         "texte": ("La terminaison de l'adjectif est **la marque du cas et du "
                   "genre**, sauf quand un autre mot la porte déjà. Après "
                   "**der/die/das**, l'article porte la marque : l'adjectif "
                   "reçoit une marque atténuée (-e ou -en). Après "
                   "**ein/kein/mein**, l'article porte la marque au datif et "
                   "au génitif, mais **pas** au nominatif masculin/neutre ni à "
                   "l'accusatif neutre : là, l'adjectif prend la marque forte.")},
        {"titre": "2. Déclinaison faible (après der, die, das, dieser…)",
         "texte": ("**-e** au nominatif singulier (toutes genres) et à "
                   "l'accusatif féminin/neutre. **-en** partout ailleurs : "
                   "accusatif masculin, datif, génitif, et tout le pluriel. "
                   "*der gut**e** Wein* → *den gut**en** Wein* → *dem "
                   "gut**en** Wein* → *des gut**en** Weins*.")},
        {"titre": "3. Déclinaison mixte (après ein, kein, mein…)",
         "texte": ("Même système, avec une différence : au nominatif masculin "
                   "et neutre, et à l'accusatif neutre, l'article n'a **pas** "
                   "de marque visible — l'adjectif prend donc la marque forte : "
                   "*ein gut**er** Wein*, *ein gut**es** Brot*, *ein "
                   "gut**es** Brot* (accusatif). Partout ailleurs, l'article "
                   "porte la marque et l'adjectif prend -en.")},
        {"titre": "4. La méthode en trois questions",
         "texte": ("Pour choisir la terminaison, posez-vous trois questions, "
                   "toujours dans cet ordre : **1)** quel est le genre du nom ? "
                   "**2)** quel cas exige la fonction (sujet → nominatif, COD → "
                   "accusatif, à qui → datif, de qui → génitif) ? **3)** quel "
                   "déterminant précède l'adjectif — défini, indéfini ou aucun ? "
                   "La réponse à la troisième question décide entre la "
                   "déclinaison faible, mixte ou forte.")},
        {"titre": "5. Les adjectifs qui ne se déclinent pas",
         "texte": ("Quelques adjectifs restent **invariables** : *rosa*, "
                   "*lila*, *beige*, les adjectifs en -er venus de noms de "
                   "villes (*die Berliner Mauer*, *der Kölner Dom*), et les "
                   "adjectifs ordinaux composés en -er (*der erste*, non : "
                   "celui-là se décline ; mais *eine halbe Stunde* se décline "
                   "aussi). Retenez surtout les noms de villes en -er : ils ne "
                   "prennent jamais de terminaison.")},
    ],
    "comparaison_fr": ("Le français accorde l'adjectif en genre et en nombre, "
                       "jamais en cas : « un bon vin » / « avec un bon vin » ne "
                       "change rien. L'allemand ajoute une troisième dimension, "
                       "le cas, d'où quatre à six formes par adjectif. La bonne "
                       "nouvelle : ces formes sont mécaniques, et trois "
                       "questions suffisent à les retrouver."),
    "erreurs": [
        {"faux": "Ein guter Wein? Ich trinke guten Wein.",
         "juste": "Ich trinke guten Wein — forme correcte, mais l'article manque dans la première phrase.",
         "pourquoi": ("Le diagnostic est ailleurs : sans article, on est en "
                      "déclinaison FORTE (guten Wein, accusatif masculin). Avec "
                      "ein, on serait en mixte : *einen guten Wein*.")},
        {"faux": "Ich trinke ein guten Wein.",
         "juste": "Ich trinke einen guten Wein.",
         "pourquoi": ("Accusatif masculin après ein : l'article prend -en "
                      "(einen), l'adjectif aussi (-en, mixte).")},
        {"faux": "Das ist ein gutes Wein.",
         "juste": "Das ist ein guter Wein.",
         "pourquoi": ("Wein est masculin : nominatif mixte → l'adjectif porte "
                      "la marque forte -er, puisque ein n'en porte aucune.")},
        {"faux": "Mit dem guten Wein — mais : mit dem gutes Wein.",
         "juste": "Mit dem guten Wein.",
         "pourquoi": ("Datif : l'article porte la marque (-em), l'adjectif prend "
                      "-en, quelle que soit la déclinaison.")},
    ],
    "exceptions": [
        "Les adjectifs en **-er** venus de noms de villes restent invariables : "
        "*die Berliner Mauer*, *ein Kölner Student*.",
        "**hoch** perd le c devant une terminaison : *ein hohes Gebäude*, "
        "*die hohe Mauer*.",
        "**teuer** perd le e : *ein teures Auto*, *der teure Wein*.",
        "Après **alle**, **beide**, **manche**, l'adjectif prend -en : *alle "
        "jungen Leute*, *beide neuen Kollegen*.",
        "Au superlatif en -ste, les terminaisons restent les mêmes : *der "
        "beste Wein*, *ein bester Wein*.",
    ],
    "vocabulaire": [
        ["der Rotwein, -e", "", "le vin rouge", "Ein guter Rotwein passt dazu.",
         "Un bon vin rouge accompagne cela."],
        ["das Gebäude, -", "", "le bâtiment", "Ein hohes Gebäude steht dort.",
         "Un bâtiment haut se dresse là."],
        ["die Mauer, -n", "", "le mur", "Die Berliner Mauer ist Geschichte.",
         "Le mur de Berlin appartient à l'histoire."],
        ["lecker", "", "savoureux", "Ein leckeres Brot!",
         "Un pain savoureux !"],
        ["frisch", "", "frais", "Mit frischem Gemüse kocht sie besser.",
         "Avec des légumes frais, elle cuisine mieux."],
        ["ruhig", "", "calme", "Wir suchen eine ruhige Wohnung.",
         "Nous cherchons un appartement calme."],
        ["gemütlich", "", "confortable, douillet", "Ein gemütliches Sofa.",
         "Un canapé confortable."],
        ["praktisch", "", "pratique", "Ein praktischer Tisch.",
         "Une table pratique."],
        ["zuverlässig", "", "fiable", "Ein zuverlässiger Kollege.",
         "Un collègue fiable."],
        ["bekannt", "", "connu", "Die bekannte Stadt zieht Touristen an.",
         "La ville connue attire les touristes."],
        ["zufrieden", "", "satisfait", "Ein zufriedener Kunde kommt wieder.",
         "Un client satisfait revient."],
        ["der Kollege, -n", "", "le collègue", "Mit ihrem neuen Kollegen spricht sie viel.",
         "Elle parle beaucoup avec son nouveau collègue."],
        ["die Möbel", "", "les meubles", "Die alten Möbel sind verkauft.",
         "Les vieux meubles sont vendus."],
        ["der Preis, -e", "", "le prix", "Der niedrige Preis überrascht uns.",
         "Le prix bas nous surprend."],
        ["die Qualität", "", "la qualité", "Die hohe Qualität rechtfertigt den Preis.",
         "La qualité élevée justifie le prix."],
    ],
    "familles": [
        {"titre": "gut — bon",
         "liste": [("gut", "bon"), ("die Güte", "la qualité, la bonté"),
                   ("besser", "meilleur"), ("am besten", "le meilleur")]},
        {"titre": "die Qualität — la qualité",
         "liste": [("die Qualität", "la qualité"),
                   ("qualitativ", "qualitatif"),
                   ("die Hochqualität", "la haute qualité"),
                   ("die Minderwertigkeit", "la médiocrité")]},
    ],
    "synonymes": [
        ("gut", "hochwertig", "bon / de qualité"),
        ("lecker", "schmackhaft", "savoureux"),
        ("gemütlich", "behaglich", "confortable"),
    ],
    "antonymes": [
        ("gut", "schlecht", "bon / mauvais"),
        ("hoch", "niedrig", "haut / bas"),
        ("frisch", "verdorben", "frais / gâté"),
    ],
    "expressions": [
        ["Ein gutes Beispiel dafür ist …", "Un bon exemple en est …", "Exemple avec ein + gutes."],
        ["Mit großem Interesse", "Avec grand intérêt", "Datif figé : -em."],
        ["Der beste Preis", "Le meilleur prix", "Superlatif décliné."],
        ["Ein Berliner Student", "Un étudiant berlinois", "Adjectif de ville invariable."],
        ["Die alten Möbel", "Les vieux meubles", "Pluriel après die : -en."],
    ],
    "dialogue": {
        "titre": "Eine Wohnung besichtigen",
        "presentation": ("Deux personnes visitent un appartement. Chaque "
                         "phrase contient un adjectif décliné : observez les "
                         "terminaisons."),
        "de": [
            "Vermieterin: Das ist der helle Wohnraum mit dem großen Fenster.",
            "Besucher: Ein schöner Raum! Und die Küche?",
            "Vermieterin: Die Küche hat einen neuen Herd und ein kleines Fenster.",
            "Besucher: Mit so einem kleinen Fenster ist es dunkel.",
            "Vermieterin: Dafür gibt es eine ruhige Lage und einen niedrigen Preis.",
            "Besucher: Ein niedriger Preis ist immer interessant.",
            "Vermieterin: Und die alten Möbel können wir auch lassen.",
            "Besucher: Dann nehme ich die helle Wohnung mit dem großen Fenster!",
        ],
        "fr": [
            "Bailleur : Voici la pièce à vivre lumineuse avec la grande fenêtre.",
            "Visiteur : Une belle pièce ! Et la cuisine ?",
            "Bailleur : La cuisine a une cuisinière neuve et une petite fenêtre.",
            "Visiteur : Avec une si petite fenêtre, c'est sombre.",
            "Bailleur : En revanche, il y a un emplacement calme et un loyer bas.",
            "Visiteur : Un loyer bas, c'est toujours intéressant.",
            "Bailleur : Et nous pouvons laisser les vieux meubles.",
            "Visiteur : Alors je prends l'appartement lumineux avec la grande fenêtre !",
        ],
    },
    "resume": ("Devant un nom, l'adjectif se décline. Après der/die/das : "
               "faible (-e au nominatif singulier et à l'accusatif féminin/"
               "neutre, -en partout ailleurs). Après ein/kein/mein : mixte "
               "(l'adjectif porte -er, -es quand l'article n'a pas de marque). "
               "Sans article : forte (l'adjectif porte toute la marque)."),
    "essentiel": [
        "der gute Wein / den guten Wein / dem guten Wein.",
        "ein guter Wein / ein gutes Brot (nominatif et accusatif neutre).",
        "einen guten Wein (l'article porte la marque → adjectif -en).",
        "Sans article : gute**n** Wein (accusatif masculin).",
        "Noms de villes en -er : invariables (Berliner Mauer).",
    ],
    "exemples": [
        {"de": "Ich trinke einen guten Rotwein.",
         "mot_a_mot": "je bois un bon vin rouge",
         "fr": "Je bois un bon vin rouge.",
         "cas": [["einen guten Rotwein", "accusatif", "COD de trinken ; masculin après ein : einen + guten (mixte)"]],
         "note": "L'article porte -en, l'adjectif prend -en : la marque est double, jamais *ein guter Rotwein* à l'accusatif."},
        {"de": "Das ist ein hohes Gebäude mit einer schönen Aussicht.",
         "mot_a_mot": "c'est un haut bâtiment avec une belle vue",
         "fr": "C'est un bâtiment haut avec une belle vue.",
         "cas": [["ein hohes Gebäude", "nominatif", "attribut neutre ; ein n'a pas de marque → adjectif -es"],
                 ["einer schönen Aussicht", "datif", "mit + datif ; die Aussicht → einer schönen"]],
         "note": "hoch perd le c : hohes, pas *hoches*. Le datif féminin prend -er à l'article, -en à l'adjectif."},
        {"de": "Wir suchen eine ruhige Wohnung, aber die alten Wohnungen sind billiger.",
         "mot_a_mot": "nous cherchons un calme appartement, mais les vieux appartements sont moins chers",
         "fr": "Nous cherchons un appartement calme, mais les vieux appartements sont moins chers.",
         "cas": [["eine ruhige Wohnung", "accusatif", "COD de suchen ; féminin après ein : -e"],
                 ["die alten Wohnungen", "nominatif", "sujet pluriel après die : -en"]],
         "note": "Féminin avec ein : l'article porte la marque (eine), donc adjectif -e. Pluriel avec die : -en."},
        {"de": "Mit dem neuen Kollegen arbeite ich gern zusammen.",
         "mot_a_mot": "avec le nouveau collègue travaille je volontiers ensemble",
         "fr": "J'aime travailler avec le nouveau collègue.",
         "cas": [["dem neuen Kollegen", "datif", "mit + datif ; faible : dem neuen (nom faible : Kollegen)"]],
         "note": "Datif = toujours -en à l'adjectif, quelle que soit la déclinaison. Et Kollege est un nom faible."},
    ],
}

#: Leçon ajoutée au module 1 — les prépositions à double cas.
LECON_WECHSEL = {
    "cle": "m01-l05",
    "ordre": 5,
    "minutes": 30,
    "titre_de": "Wo? Wohin? – Wechselpräpositionen",
    "titre_fr": "Où ? Vers où ? Les prépositions à double cas",
    "objectifs": [
        "Distinguer le lieu où l'on est (datif) et le lieu où l'on va (accusatif).",
        "Employer correctement in, an, auf, über, unter, vor, hinter, neben, zwischen.",
        "Maîtriser les contractions ins, im, am, ans, aufs.",
        "Éviter la confusion entre position et mouvement.",
    ],
    "intro": ("Neuf prépositions peuvent régir **deux cas** : le datif quand "
              "elles expriment une **position**, l'accusatif quand elles "
              "expriment un **mouvement vers un but**. C'est la distinction "
              "« où ? » contre « vers où ? ». Un francophone les confond "
              "constamment, parce que le français ne change rien : « dans la "
              "maison » et « à la maison » ont la même forme."),
    "explication": [
        {"titre": "1. Les neuf prépositions",
         "texte": ("**in** (dans), **an** (à, au bord de), **auf** (sur), "
                   "**über** (au-dessus de), **unter** (sous), **vor** (devant), "
                   "**hinter** (derrière), **neben** (à côté de), **zwischen** "
                   "(entre). Les autres prépositions de lieu (aus, nach, bei, "
                   "zu, von, mit) ne changent jamais de cas.")},
        {"titre": "2. Datif : la position",
         "texte": ("On répond à **wo?** (où ?). *Ich bin **in der** Küche.* "
                   "*Das Buch liegt **auf dem** Tisch.* *Sie wohnt **an der** "
                   "Küste.* L'action est **immobile**, du moins le lieu est-il "
                   "considéré comme un espace où l'on se trouve.")},
        {"titre": "3. Accusatif : le mouvement vers",
         "texte": ("On répond à **wohin?** (vers où ?). *Ich gehe **in die** "
                   "Küche.* *Ich lege das Buch **auf den** Tisch.* *Wir fahren "
                   "**an die** Küste.* Il y a un **changement de lieu** : on "
                   "franchit une limite pour entrer dans le lieu.")},
        {"titre": "4. Les contractions",
         "texte": ("**in + dem** = im ; **in + das** = ins ; **an + dem** = am ; "
                   "**an + das** = ans ; **auf + das** = aufs. On les emploie "
                   "quand le nom n'a pas d'adjectif : *im Zimmer*, *ins Kino*, "
                   "*am Bahnhof*, *ans Meer*. Avec un adjectif, on garde les "
                   "deux mots : *in dem großen Zimmer*.")},
        {"titre": "5. Les verbes qui décident",
         "texte": ("Certains verbes indiquent déjà le cas : **legen, stellen, "
                   "setzen, hängen** (transitifs, mouvement) → accusatif. "
                   "**liegen, stehen, sitzen, hängen** (position) → datif. "
                   "Ainsi : *Ich **lege** das Buch auf **den** Tisch* / *Das "
                   "Buch **liegt** auf **dem** Tisch*. C'est la paire la plus "
                   "utile à connaître.")},
    ],
    "comparaison_fr": ("Le français ne distingue pas : « je suis dans la "
                       "cuisine » / « je vais dans la cuisine » emploient la même "
                       "préposition. L'allemand change le cas — et parfois la "
                       "préposition : « je vais à la maison » = *ich gehe nach "
                       "Hause*, sans préposition double."),
    "erreurs": [
        {"faux": "Ich gehe in der Küche.",
         "juste": "Ich gehe in die Küche.",
         "pourquoi": ("gehen indique un mouvement vers : accusatif (in die).")},
        {"faux": "Ich bin in die Küche.",
         "juste": "Ich bin in der Küche.",
         "pourquoi": ("sein indique une position : datif (in der).")},
        {"faux": "Ich lege das Buch auf dem Tisch.",
         "juste": "Ich lege das Buch auf den Tisch.",
         "pourquoi": ("legen = poser, mouvement → accusatif.")},
        {"faux": "Das Buch liegt auf den Tisch.",
         "juste": "Das Buch liegt auf dem Tisch.",
         "pourquoi": ("liegen = être posé, position → datif.")},
    ],
    "exceptions": [
        "**nach Hause** (aller à la maison) et **zu Hause** (être à la "
        "maison) ne suivent pas la règle : ce sont des formes figées.",
        "**auf** peut être employé avec des lieux « ouverts » : *auf dem "
        "Markt*, *auf der Straße*, alors que le français dirait « dans ».",
        "Certains verbes de position sont irréguliers : *stehen* (stand), "
        "*sitzen* (saß), *liegen* (lag).",
    ],
    "vocabulaire": [
        ["die Küche, -n", "", "la cuisine", "Ich bin in der Küche.",
         "Je suis dans la cuisine."],
        ["der Tisch, -e", "", "la table", "Das Buch liegt auf dem Tisch.",
         "Le livre est sur la table."],
        ["die Straße, -n", "", "la rue", "Wir gehen auf die Straße.",
         "Nous sortons dans la rue."],
        ["der Bahnhof, -ä+e", "", "la gare", "Wir treffen uns am Bahnhof.",
         "Nous nous retrouvons à la gare."],
        ["das Regal, -e", "", "l'étagère", "Die Bücher stehen im Regal.",
         "Les livres sont sur l'étagère."],
        ["der Schrank, -ä+e", "", "l'armoire", "Die Kleidung hängt im Schrank.",
         "Les vêtements sont dans l'armoire."],
        ["der Kühlschrank, -ä+e", "", "le réfrigérateur", "Die Milch steht im Kühlschrank.",
         "Le lait est dans le réfrigérateur."],
        ["legen", "", "poser (à plat)", "Ich lege das Buch auf den Tisch.",
         "Je pose le livre sur la table."],
        ["stellen", "", "poser (debout)", "Ich stelle die Flasche in den Kühlschrank.",
         "Je mets la bouteille au réfrigérateur."],
        ["hängen", "", "accrocher / être accroché", "Ich hänge das Bild an die Wand.",
         "J'accroche le tableau au mur."],
        ["liegen", "lag, hat gelegen", "être couché, posé", "Das Buch liegt auf dem Tisch.",
         "Le livre est sur la table."],
        ["stehen", "stand, hat gestanden", "être debout, posé", "Die Flasche steht im Kühlschrank.",
         "La bouteille est au réfrigérateur."],
        ["sitzen", "saß, hat gesessen", "être assis", "Wir sitzen im Garten.",
         "Nous sommes assis dans le jardin."],
        ["die Wand, -ä+e", "", "le mur (intérieur)", "Das Bild hängt an der Wand.",
         "Le tableau est accroché au mur."],
        ["der Boden, -ö+", "", "le sol", "Die Tasche steht auf dem Boden.",
         "Le sac est par terre."],
    ],
    "familles": [
        {"titre": "legen — poser",
         "liste": [("legen", "poser (transitif)"), ("liegen", "être posé"),
                   ("die Lage", "la situation"), ("die Anlage", "l'installation")]},
        {"titre": "stellen — mettre debout",
         "liste": [("stellen", "mettre debout"), ("stehen", "être debout"),
                   ("der Stand", "l'état, le stand"), ("der Standort", "le site")]},
    ],
    "synonymes": [
        ("legen", "hinlegen", "poser — hinlegen insiste sur le geste"),
        ("stellen", "hinstellen", "mettre debout"),
        ("die Straße", "die Gasse", "la rue / la ruelle"),
    ],
    "antonymes": [
        ("legen", "liegen", "poser / être posé"),
        ("stellen", "stehen", "mettre debout / être debout"),
        ("hineingehen", "hinausgehen", "entrer / sortir"),
    ],
    "expressions": [
        ["Ich bin zu Hause.", "Je suis à la maison.", "Forme figée : zu Hause."],
        ["Ich gehe nach Hause.", "Je rentre à la maison.", "Forme figée : nach Hause."],
        ["Auf der Straße", "Dans la rue", "auf + datif pour un espace ouvert."],
        ["Ins Kino gehen", "Aller au cinéma", "in + das = ins, mouvement."],
        ["Am Bahnhof", "À la gare", "an + dem = am, position."],
    ],
    "dialogue": {
        "titre": "Wo ist der Schlüssel?",
        "presentation": ("Deux colocataires cherchent un objet, en jouant "
                         "constamment sur position et mouvement."),
        "de": [
            "Noro: Wo ist der Schlüssel? Liegt er auf dem Tisch?",
            "Faly: Nein, ich habe ihn in die Schublade gelegt.",
            "Noro: Und die Tasche? Ich habe sie gestern auf den Stuhl gestellt.",
            "Faly: Sie steht noch im Flur, neben der Tür.",
            "Noro: Also gehe ich in den Flur, nehme sie und lege sie ins Zimmer.",
            "Faly: Gut. Und danach gehst du bitte in die Küche und holst das Brot.",
            "Noro: Das Brot liegt schon auf dem Tisch!",
            "Faly: Perfekt. Dann sind wir fertig — alles ist am richtigen Ort.",
        ],
        "fr": [
            "Noro : Où est la clé ? Elle est sur la table ?",
            "Faly : Non, je l'ai posée dans le tiroir.",
            "Noro : Et le sac ? Je l'ai posé sur la chaise hier.",
            "Faly : Il est encore dans le couloir, à côté de la porte.",
            "Noro : Alors je vais dans le couloir, je le prends et je le pose dans la chambre.",
            "Faly : Bien. Et ensuite, va dans la cuisine et rapporte le pain.",
            "Noro : Le pain est déjà sur la table !",
            "Faly : Parfait. Alors c'est fini — tout est au bon endroit.",
        ],
    },
    "resume": ("Neuf prépositions à double cas. Position (wo?) → datif. "
               "Mouvement vers (wohin?) → accusatif. Contractions : im, ins, "
               "am, ans, aufs. Verbes clés : legen (acc.) contre liegen (dat.), "
               "stellen (acc.) contre stehen (dat.)."),
    "essentiel": [
        "Wo? → datif : in der Küche, auf dem Tisch.",
        "Wohin? → accusatif : in die Küche, auf den Tisch.",
        "legen / stellen / hängen + accusatif ; liegen / stehen / sitzen + datif.",
        "im, ins, am, ans, aufs : contractions devant un nom sans adjectif.",
        "zu Hause (position) / nach Hause (mouvement) : formes figées.",
    ],
    "exemples": [
        {"de": "Ich gehe in die Küche, aber die Kinder sind in der Stube.",
         "mot_a_mot": "je vais dans la cuisine, mais les enfants sont dans la chambre",
         "fr": "Je vais dans la cuisine, mais les enfants sont dans le salon.",
         "cas": [["in die Küche", "accusatif", "gehen + mouvement vers → in die (die Küche)"],
                 ["in der Stube", "datif", "sein + position → in der (die Stube)"]],
         "note": "Même préposition, deux cas : tout dépend du verbe et du sens."},
        {"de": "Er stellt die Flasche in den Kühlschrank.",
         "mot_a_mot": "il met la bouteille dans le réfrigérateur",
         "fr": "Il met la bouteille au réfrigérateur.",
         "cas": [["die Flasche", "accusatif", "COD de stellen"],
                 ["in den Kühlschrank", "accusatif", "mouvement vers ; der Kühlschrank → den"]],
         "note": "stellen = mettre debout, transitif → accusatif obligatoire."},
        {"de": "Die Flasche steht im Kühlschrank.",
         "mot_a_mot": "la bouteille est debout dans le réfrigérateur",
         "fr": "La bouteille est au réfrigérateur.",
         "cas": [["im Kühlschrank", "datif", "in + dem = im ; position, in + datif"]],
         "note": "stehen = être debout, intransitif → datif. Le même objet, un autre verbe, un autre cas."},
        {"de": "Wir hängen das Bild an die Wand, danach hängt es an der Wand.",
         "mot_a_mot": "nous accrochons l'image au mur, ensuite elle pend au mur",
         "fr": "Nous accrochons le tableau au mur, ensuite il sera accroché au mur.",
         "cas": [["an die Wand", "accusatif", "mouvement, die Wand → die"],
                 ["an der Wand", "datif", "position, die Wand → der"]],
         "note": "hängen change de cas selon qu'il est transitif (accrocher) ou intransitif (être accroché)."},
    ],
}
