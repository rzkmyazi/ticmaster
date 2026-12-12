# -*- coding: utf-8 -*-
"""Chapitre 12 — Ab in den Urlaub!

Partir : destinations, moyens de transport, météo, itinéraires. Les pronoms
interrogatifs Wer/Wen/Wem/Was, le pronom indéfini man, denn, et les
prépositions de temps au datif.

**Contenu original.** La progression suit celle du chapitre 12 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c12-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Urlaub — wohin fährst du?",
        "titre_fr": "Les vacances — où vas-tu ?",
        "objectifs": [
            "Nommer les types de vacances et les destinations.",
            "Parler des moyens de transport.",
            "Décrire la météo au présent.",
            "Poser une question avec wohin / wo / woher.",
        ],
        "intro": (
            "Le dernier chapitre du parcours A1 s'ouvre sur le départ. Trois "
            "questions organisent toute la leçon : **wohin** (vers où ?), **wo** "
            "(où ?) et **woher** (d'où ?). Les réponses changent de cas — "
            "l'accusatif pour la direction, le datif pour le lieu, et le moyen de "
            "transport s'exprime avec **mit** + datif ou **nach** + ville."
        ),
        "explication": [
            {
                "titre": "1. Urlaubsarten — les types de vacances",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **der Urlaub, -e** | les vacances (congé) |\n"
                    "| **die Ferien (pl.)** | les vacances scolaires |\n"
                    "| **der Strandurlaub** | les vacances à la plage |\n"
                    "| **der Städtereise** | le city-trip |\n"
                    "| **die Bergtour, -en** | la randonnée en montagne |\n"
                    "| **der Campingurlaub** | les vacances en camping |\n"
                    "| **die Kreuzfahrt, -en** | la croisière |\n"
                    "| **die Sprachreise, -n** | le séjour linguistique |\n"
                    "| **der Badeurlaub** | les vacances balnéaires |\n\n"
                    "**Attention à la distinction** : **der Urlaub** est le congé "
                    "du travailleur ; **die Ferien** désigne les vacances "
                    "scolaires. On dit *Ich habe drei Wochen Urlaub* (j'ai trois "
                    "semaines de congé) mais *Die Sommerferien beginnen im Juli* "
                    "(les grandes vacances commencent en juillet).\n\n"
                    "**Formules** : *Wohin fährst du in den Urlaub?* · *Ich fahre "
                    "**in den** Urlaub.* (accusatif — il y a un mouvement) · *Ich "
                    "bin **im** Urlaub.* (datif — état)"
                ),
            },
            {
                "titre": "2. Reiseziele — les destinations",
                "texte": (
                    "**Les pays et villes** : la plupart des pays n'ont pas "
                    "d'article : *Deutschland, Frankreich, Italien, Spanien, "
                    "Madagaskar*. Pour eux, on emploie **nach** :\n"
                    "- *Ich fahre **nach** Italien.* — Je vais en Italie.\n"
                    "- *Wir fliegen **nach** Berlin.* — Nous volons vers Berlin.\n\n"
                    "**Les exceptions** — les pays qui ont un article : *die "
                    "Schweiz, die Türkei, die USA (pl.), der Iran, der Libanon*. "
                    "Ils prennent **in + accusatif** :\n"
                    "- *Ich fahre **in die** Schweiz.*\n"
                    "- *Ich fliege **in die** USA.*\n\n"
                    "**Les lieux géographiques** :\n"
                    "| Allemand | Français | Préposition |\n|---|---|---|\n"
                    "| **der Strand** | la plage | an den Strand |\n"
                    "| **die Küste** | la côte | an die Küste |\n"
                    "| **der See** | le lac | an den See |\n"
                    "| **das Meer** | la mer | ans Meer |\n"
                    "| **die Berge (pl.)** | la montagne | in die Berge |\n"
                    "| **die Insel** | l'île | auf die Insel |\n"
                    "| **der Wald** | la forêt | in den Wald |\n\n"
                    "**Remarque** : *auf die Insel* et *ans Meer* sont les deux "
                    "formules qu'on entend le plus souvent."
                ),
            },
            {
                "titre": "3. Verkehrsmittel — les moyens de transport",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **das Auto, -s** | la voiture |\n"
                    "| **der Zug, -̈e** | le train |\n"
                    "| **das Flugzeug, -e** | l'avion |\n"
                    "| **der Bus, -se** | le bus |\n"
                    "| **das Fahrrad, -̈er** | le vélo |\n"
                    "| **das Schiff, -e** | le bateau |\n"
                    "| **die Bahn** | le train (société ferroviaire) |\n"
                    "| **der Fernbus** | le car longue distance |\n\n"
                    "**La construction clé** : **mit** + datif pour le moyen de "
                    "transport.\n"
                    "- *Ich fahre **mit dem** Auto.* — Je vais en voiture.\n"
                    "- *Wir fahren **mit dem** Zug.* — Nous prenons le train.\n"
                    "- *Sie fliegt **mit dem** Flugzeug.* — Elle prend l'avion.\n\n"
                    "**Exception** : à pied se dit **zu Fuß** — jamais *mit dem "
                    "Fuß* : *Ich gehe zu Fuß.*\n\n"
                    "**Différence fahren / fliegen / gehen** : *fahren* pour tout "
                    "véhicule terrestre (voiture, train, vélo), *fliegen* pour "
                    "l'avion, *gehen* pour la marche. En allemand, on **fahren** "
                    "un vélo : *Ich fahre Fahrrad.*"
                ),
            },
            {
                "titre": "4. Das Wetter — la météo",
                "texte": (
                    "| Allemand | Français |\n|---|---|\n"
                    "| **die Sonne scheint** | le soleil brille |\n"
                    "| **es regnet** | il pleut |\n"
                    "| **es schneit** | il neige |\n"
                    "| **der Wind weht** | le vent souffle |\n"
                    "| **es ist wolkenlos** | il n'y a pas un nuage |\n"
                    "| **es ist bewölkt** | il y a des nuages |\n"
                    "| **das Gewitter, -** | l'orage |\n"
                    "| **der Nebel** | le brouillard |\n"
                    "| **warm / kalt** | chaud / froid |\n"
                    "| **die Temperatur, -en** | la température |\n\n"
                    "**La question** : ***Wie ist das Wetter?*** — Quel temps "
                    "fait-il ?\n"
                    "**La réponse** : ***Es ist** warm und die Sonne **scheint**.* "
                    "— Il fait chaud et le soleil brille.\n\n"
                    "**Remarque de construction** : l'allemand emploie **es ist** "
                    "+ adjectif là où le français dit « il fait » : *Es ist "
                    "kalt* — il fait froid. Le verbe *machen* ne s'emploie jamais "
                    "pour la météo.\n\n"
                    "**Les saisons** : *der Frühling* (printemps), *der Sommer* "
                    "(été), *der Herbst* (automne), *der Winter* (hiver). Avec la "
                    "saison : **im** Sommer, **im** Winter."
                ),
            },
            {
                "titre": "5. Wohin? Wo? Woher? — les trois questions",
                "texte": (
                    "C'est le trio que les apprenants confondent le plus "
                    "longtemps.\n\n"
                    "| Question | Sens | Réponse | Cas |\n|---|---|---|---|\n"
                    "| **Wohin?** | vers où ? | **nach** Italien / **in die** Berge | accusatif |\n"
                    "| **Wo?** | où ? | **in** Italien / **in den** Bergen | datif |\n"
                    "| **Woher?** | d'où ? | **aus** Italien | — |\n\n"
                    "**Exemples** :\n"
                    "- *Wohin fährst du?* — **Nach** Italien.\n"
                    "- *Wo bist du?* — **In** Italien.\n"
                    "- *Woher kommst du?* — **Aus** Italien.\n\n"
                    "**Avec article** :\n"
                    "- *Wohin?* → **in die** Schweiz (accusatif)\n"
                    "- *Wo?* → **in der** Schweiz (datif)\n"
                    "- *Woher?* → **aus der** Schweiz (datif)\n\n"
                    "**Le test** : si la phrase contient un **mouvement vers**, "
                    "c'est l'accusatif. Si elle décrit une **position**, c'est le "
                    "datif. On pose la question *Wohin?* ou *Wo?* pour décider."
                ),
            },
            {
                "titre": "6. Reisen — verbes et expressions du voyage",
                "texte": (
                    "| Verbe | Sens | Exemple |\n|---|---|---|\n"
                    "| **fahren (fährt)** | aller (véhicule) | Ich fahre nach Berlin. |\n"
                    "| **fliegen (fliegt)** | voler | Wir fliegen nach Rom. |\n"
                    "| **reisen (reist)** | voyager | Sie reist gern. |\n"
                    "| **buchen (bucht)** | réserver | Ich buche ein Hotel. |\n"
                    "| **packen (packt)** | faire sa valise | Ich packe den Koffer. |\n"
                    "| **abfahren (fährt ab)** | partir (train, bus) | Der Zug fährt um acht ab. |\n"
                    "| **ankommen (kommt an)** | arriver | Wir kommen um zehn an. |\n"
                    "| **übernachten (übernachtet)** | passer la nuit | Wir übernachten im Hotel. |\n\n"
                    "**Fragen utiles au guichet** :\n"
                    "- *Wann fährt der nächste Zug nach München?*\n"
                    "- *Wie viel kostet die Fahrkarte?*\n"
                    "- *Muss ich umsteigen?* — Dois-je changer de train ?\n"
                    "- *Von welchem Gleis fährt der Zug ab?* — De quel quai part le train ?\n\n"
                    "**Vocabulaire de la gare** : *der Bahnhof* (la gare), *das "
                    "Gleis* (le quai, la voie), *die Fahrkarte* (le billet), *die "
                    "Abfahrt* (le départ), *die Ankunft* (l'arrivée), *der "
                    "Anschluss* (la correspondance)."
                ),
            },
            {
                "titre": "7. Reiseziele in Deutschland — Landeskunde",
                "texte": (
                    "Quatre destinations allemandes que tout le monde connaît :\n\n"
                    "| Destination | Où | Pourquoi |\n|---|---|---|\n"
                    "| **die Ostsee** | nord-est | plages, vent, îles |\n"
                    "| **der Schwarzwald** | sud-ouest | forêt, villages, randonnée |\n"
                    "| **die Alpen / Bayern** | sud | montagne, lacs, châteaux |\n"
                    "| **der Harz** | centre | moyenne montagne, forêts |\n\n"
                    "**Les lacs** : *der Bodensee* (au sud, partagé avec la "
                    "Suisse et l'Autriche), *der Chiemsee* (Bavière), *die Müritz* "
                    "(Mecklembourg).\n\n"
                    "**Le vocabulaire du séjour** : *die Unterkunft* (l'hébergement), "
                    "*die Ferienwohnung* (l'appartement de vacances), *die "
                    "Pension* (la petite auberge), *der Campingplatz* (le camping), "
                    "*die Jugendherberge* (l'auberge de jeunesse).\n\n"
                    "**Remarque culturelle** : les Allemands partent volontiers en "
                    "**Wanderurlaub** (vacances de randonnée). Le mot *wandern* "
                    "signifie marcher en pleine nature, pas se promener en ville."
                ),
            },
            {
                "titre": "8. Aussprache — f, v, w",
                "texte": (
                    "Trois lettres qui se confondent facilement — et qui changent "
                    "le sens.\n\n"
                    "| Lettre | Son | Exemple |\n|---|---|---|\n"
                    "| **f** | « f » net | **fahren** → FA-ren |\n"
                    "| **v** | « f » dans les mots d'origine germanique | **vier** → fiir |\n"
                    "| **v** | « v » dans les mots étrangers | **Vase** → VA-ze |\n"
                    "| **w** | « v » français, jamais « w » | **Wetter** → VÈ-ta |\n\n"
                    "**Le piège principal pour un francophone** : le **w** allemand "
                    "se prononce comme le **v** français. *Wetter* (le temps) ne "
                    "se dit pas « ouètre » mais « VÈ-ta ».\n\n"
                    "**Le cas du v** se décide par l'origine : *Vater, viel, vier, "
                    "vor, von* (mots anciens) → « f » ; *Vase, Villa, Video* "
                    "(emprunts) → « v ».\n\n"
                    "**Paire à ne jamais confondre** : *wein* (vin) et *fein* "
                    "(fin) ; *Welt* (monde) et *Feld* (champ)."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — voyage et météo",
            "points": [
                {"son": "w", "explication": "« v » comme dans « vase » : jamais le w anglais.",
                 "exemples": ["das Wetter → das VÈ-ta", "der Wind → dèr VINT",
                              "wohin → vo-HIN"]},
                {"son": "v", "explication": "« f » dans les mots anciens, « v » dans les emprunts.",
                 "exemples": ["vier → fiir", "der Vater → dèr FA-ta", "die Vase → dii VA-ze"]},
                {"son": "eu / äu", "explication": "« oï », lèvres arrondies.",
                 "exemples": ["die Ferien → dii FÉ-ri-en", "träumen → TROÏ-men",
                              "die Kreuzfahrt → dii KROÏTS-fart"]},
                {"son": "ei", "explication": "« aï » : toujours, sans exception.",
                 "exemples": ["die Reise → dii RAÏ-ze", "der Strand → chtrant",
                              "der Zug → tsoukh"]},
                {"son": "z / tz", "explication": "« ts » : le z allemand n'est jamais sifflant.",
                 "exemples": ["die Zeit → dii TSAÏT", "der Zug → dèr TSOUK",
                              "die Kreuzfahrt → dii KROÏTS-fart"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — vacances et transports",
            "entrees": [
                {"de": "der Urlaub, -e", "fr": "les vacances (congé)",
                 "exemple": "Ich habe drei Wochen Urlaub.", "exemple_fr": "J'ai trois semaines de congé."},
                {"de": "die Ferien (pl.)", "fr": "les vacances scolaires",
                 "exemple": "Die Sommerferien beginnen im Juli.",
                 "exemple_fr": "Les grandes vacances commencent en juillet."},
                {"de": "die Reise, -n", "fr": "le voyage",
                 "exemple": "Die Reise war schön.", "exemple_fr": "Le voyage était beau."},
                {"de": "fahren (fährt)", "fr": "aller (en véhicule)",
                 "exemple": "Ich fahre nach Italien.", "exemple_fr": "Je vais en Italie."},
                {"de": "fliegen (fliegt)", "fr": "voler, prendre l'avion",
                 "exemple": "Wir fliegen nach Rom.", "exemple_fr": "Nous prenons l'avion pour Rome."},
                {"de": "reisen (reist)", "fr": "voyager",
                 "exemple": "Sie reist gern allein.", "exemple_fr": "Elle aime voyager seule."},
                {"de": "der Strand, -̈e", "fr": "la plage",
                 "exemple": "Wir gehen an den Strand.", "exemple_fr": "Nous allons à la plage."},
                {"de": "das Meer", "fr": "la mer",
                 "exemple": "Das Meer ist ruhig heute.", "exemple_fr": "La mer est calme aujourd'hui."},
                {"de": "der See, -n", "fr": "le lac",
                 "exemple": "Der See ist sehr kalt.", "exemple_fr": "Le lac est très froid."},
                {"de": "die Berge (pl.)", "fr": "la montagne",
                 "exemple": "Wir fahren in die Berge.", "exemple_fr": "Nous allons à la montagne."},
                {"de": "die Insel, -n", "fr": "l'île",
                 "exemple": "Sie fahren auf die Insel Rügen.",
                 "exemple_fr": "Ils vont sur l'île de Rügen."},
                {"de": "das Wetter", "fr": "le temps (météo)",
                 "exemple": "Wie ist das Wetter?", "exemple_fr": "Quel temps fait-il ?"},
                {"de": "die Sonne", "fr": "le soleil",
                 "exemple": "Die Sonne scheint.", "exemple_fr": "Le soleil brille."},
                {"de": "es regnet", "fr": "il pleut",
                 "exemple": "Es regnet den ganzen Tag.", "exemple_fr": "Il pleut toute la journée."},
                {"de": "es schneit", "fr": "il neige",
                 "exemple": "Im Januar schneit es oft.", "exemple_fr": "En janvier, il neige souvent."},
                {"de": "warm / kalt", "fr": "chaud / froid",
                 "exemple": "Es ist heute sehr warm.", "exemple_fr": "Il fait très chaud aujourd'hui."},
                {"de": "der Wind", "fr": "le vent",
                 "exemple": "Der Wind ist stark.", "exemple_fr": "Le vent est fort."},
                {"de": "das Gewitter, -", "fr": "l'orage",
                 "exemple": "Am Abend gibt es ein Gewitter.", "exemple_fr": "Le soir, il y aura un orage."},
                {"de": "der Koffer, -", "fr": "la valise",
                 "exemple": "Ich packe den Koffer.", "exemple_fr": "Je fais ma valise."},
                {"de": "buchen (bucht)", "fr": "réserver",
                 "exemple": "Ich buche ein Hotel.", "exemple_fr": "Je réserve un hôtel."},
                {"de": "die Fahrkarte, -n", "fr": "le billet (transport)",
                 "exemple": "Ich kaufe eine Fahrkarte.", "exemple_fr": "J'achète un billet."},
                {"de": "der Bahnhof, -̈e", "fr": "la gare",
                 "exemple": "Der Bahnhof ist im Zentrum.", "exemple_fr": "La gare est au centre."},
                {"de": "das Gleis, -e", "fr": "le quai, la voie",
                 "exemple": "Der Zug fährt auf Gleis drei.", "exemple_fr": "Le train part voie trois."},
                {"de": "umsteigen (steigt um)", "fr": "changer (de train)",
                 "exemple": "Ich muss in Frankfurt umsteigen.",
                 "exemple_fr": "Je dois changer à Francfort."},
                {"de": "die Unterkunft, -̈e", "fr": "l'hébergement",
                 "exemple": "Die Unterkunft war günstig.", "exemple_fr": "L'hébergement était bon marché."},
                {"de": "die Ferienwohnung, -en", "fr": "l'appartement de vacances",
                 "exemple": "Wir mieten eine Ferienwohnung.",
                 "exemple_fr": "Nous louons un appartement de vacances."},
                {"de": "die Jugendherberge, -n", "fr": "l'auberge de jeunesse",
                 "exemple": "Wir schlafen in einer Jugendherberge.",
                 "exemple_fr": "Nous dormons dans une auberge de jeunesse."},
                {"de": "wandern (wandert)", "fr": "randonner",
                 "exemple": "Wir wandern im Schwarzwald.", "exemple_fr": "Nous randonnons en Forêt-Noire."},
                {"de": "die Aussicht, -en", "fr": "la vue",
                 "exemple": "Von hier ist die Aussicht toll.", "exemple_fr": "D'ici, la vue est superbe."},
                {"de": "der Ausflug, -̈e", "fr": "l'excursion",
                 "exemple": "Wir machen einen Ausflug.", "exemple_fr": "Nous faisons une excursion."},
                {"de": "zurückkommen (kommt zurück)", "fr": "revenir",
                 "exemple": "Wann kommst du zurück?", "exemple_fr": "Quand reviens-tu ?"},
                {"de": "die Postkarte, -n", "fr": "la carte postale",
                 "exemple": "Ich schreibe eine Postkarte.", "exemple_fr": "J'écris une carte postale."},
            ],
        },
        "erreurs": [
            {"faux": "Ich fahre nach Italien mit dem Auto nach Hause.", "juste": "Ich fahre mit dem Auto nach Italien.",
             "pourquoi": "Le moyen de transport se place avant la destination, ou la destination reste seule : nach est déjà pris pour l'Italie."},
            {"faux": "Ich gehe mit dem Fuß.", "juste": "Ich gehe zu Fuß.",
             "pourquoi": "« à pied » se dit zu Fuß — c'est la seule expression du voyage qui n'emploie pas mit."},
            {"faux": "Es macht kalt.", "juste": "Es ist kalt.",
             "pourquoi": "La météo emploie sein, jamais machen : Es ist kalt, Es ist warm."},
            {"faux": "Ich fahre in der Schweiz.", "juste": "Ich fahre in die Schweiz.",
             "pourquoi": "Mouvement vers → accusatif : in die Schweiz. in der Schweiz indique la position."},
            {"faux": "Wohin bist du? ", "juste": "Wo bist du?",
             "pourquoi": "wohin implique un mouvement. Pour une position, c'est wo : Wo bist du?"},
        ],
        "dialogues": [
            {
                "titre": "Im Reisebüro — wohin im Sommer?",
                "presentation": (
                    "Un client réserve ses vacances d'été. Vouvoiement commercial."
                ),
                "lignes": [
                    {"qui": "Die Beraterin", "de": "Guten Tag! Wie kann ich Ihnen helfen?", "fr": "Bonjour ! Comment puis-je vous aider ?"},
                    {"qui": "Hery", "de": "Ich möchte im Sommer verreisen.", "fr": "Je voudrais partir en voyage cet été."},
                    {"qui": "Die Beraterin", "de": "Wohin möchten Sie denn?", "fr": "Où voudriez-vous aller ?"},
                    {"qui": "Hery", "de": "Am liebsten ans Meer. Ich war noch nie in Spanien.", "fr": "De préférence à la mer. Je ne suis encore jamais allé en Espagne."},
                    {"qui": "Die Beraterin", "de": "Spanien ist im Juli sehr warm.", "fr": "L'Espagne est très chaude en juillet."},
                    {"qui": "Hery", "de": "Das ist perfekt. Wie kommt man am besten hin?", "fr": "C'est parfait. Comment y aller le mieux ?"},
                    {"qui": "Die Beraterin", "de": "Mit dem Flugzeug, das dauert nur drei Stunden.", "fr": "En avion, cela ne dure que trois heures."},
                    {"qui": "Hery", "de": "Und wie viel kostet die Reise?", "fr": "Et combien coûte le voyage ?"},
                    {"qui": "Die Beraterin", "de": "Vierhundert Euro mit Hotel und Frühstück.", "fr": "Quatre cents euros avec hôtel et petit-déjeuner."},
                    {"qui": "Hery", "de": "Das nehme ich. Können Sie das buchen?", "fr": "Je le prends. Pouvez-vous réserver ?"},
                    {"qui": "Die Beraterin", "de": "Natürlich. Ich brauche nur Ihren Pass.", "fr": "Bien sûr. J'ai seulement besoin de votre passeport."},
                ],
                "explications": [
                    {"expression": "Wohin möchten Sie?", "sens": "Où voulez-vous aller ?", "note": "wohin = vers où, mouvement. La réponse emploie nach ou ans Meer."},
                    {"expression": "Wie kommt man hin?", "sens": "Comment y aller ?", "note": "man = on, forme indéfinie. hin- renforce la direction."},
                    {"expression": "Ich brauche nur Ihren Pass", "sens": "J'ai seulement besoin de votre passeport", "note": "brauchen + accusatif : Ihren Pass (masculin)."},
                ],
            },
            {
                "titre": "Am Bahnhof — die Fahrkarte",
                "presentation": (
                    "Un voyageur achète un billet et demande le quai. Vouvoiement."
                ),
                "lignes": [
                    {"qui": "Der Beamte", "de": "Guten Morgen, was wünschen Sie?", "fr": "Bonjour, que souhaitez-vous ?"},
                    {"qui": "Soa", "de": "Eine Fahrkarte nach München, bitte.", "fr": "Un billet pour Munich, s'il vous plaît."},
                    {"qui": "Der Beamte", "de": "Einfach oder hin und zurück?", "fr": "Aller simple ou aller-retour ?"},
                    {"qui": "Soa", "de": "Hin und zurück. Wann fährt der nächste Zug?", "fr": "Aller-retour. Quand part le prochain train ?"},
                    {"qui": "Der Beamte", "de": "Um neun Uhr vierzig von Gleis fünf.", "fr": "À neuf heures quarante, voie cinq."},
                    {"qui": "Soa", "de": "Muss ich umsteigen?", "fr": "Dois-je changer de train ?"},
                    {"qui": "Der Beamte", "de": "Nein, der Zug fährt direkt.", "fr": "Non, le train est direct."},
                    {"qui": "Soa", "de": "Und wie lange dauert die Fahrt?", "fr": "Et combien de temps dure le trajet ?"},
                    {"qui": "Der Beamte", "de": "Vier Stunden. Sie kommen um dreizehn Uhr vierzig an.", "fr": "Quatre heures. Vous arrivez à treize heures quarante."},
                    {"qui": "Soa", "de": "Perfekt. Was kostet das?", "fr": "Parfait. Combien ça coûte ?"},
                    {"qui": "Der Beamte", "de": "Achtundneunzig Euro, bitte.", "fr": "Quatre-vingt-dix-huit euros, s'il vous plaît."},
                ],
                "explications": [
                    {"expression": "Einfach oder hin und zurück?", "sens": "Aller simple ou aller-retour ?", "note": "Formule du guichet. einfach = simple ; hin und zurück = aller-retour."},
                    {"expression": "Muss ich umsteigen?", "sens": "Dois-je changer ?", "note": "umsteigen, séparable : um- à la fin à l'infinitif, mais ici dans une question avec müssen."},
                    {"expression": "Sie kommen an", "sens": "Vous arrivez", "note": "ankommen = arriver. Le vouvoiement emploie la 3e personne du pluriel."},
                ],
            },
        ],
        "resume": (
            "Trois questions pour tout le voyage : **wohin** (accusatif, "
            "mouvement), **wo** (datif, position), **woher** (origine, avec "
            "*aus*). **nach** + ville ou pays sans article ; **in** + accusatif "
            "pour les pays à article. Le transport s'exprime avec **mit** + "
            "datif, sauf **zu Fuß**. La météo emploie **es ist** + adjectif, "
            "jamais *machen*."
        ),
        "essentiel": [
            "nach Italien · in die Schweiz · aus Spanien",
            "wohin (acc.) / wo (dat.) / woher (aus)",
            "mit dem Zug · mit dem Auto · zu Fuß",
            "Es ist warm · Die Sonne scheint · Es regnet",
            "der Strand · das Meer · die Berge · die Insel",
            "umsteigen · die Fahrkarte · das Gleis",
        ],
    },
    # -----------------------------------------------------------------------
    {
        "cle": "c12-l02",
        "ordre": 2,
        "minutes": 34,
        "titre_de": "Wer, wen, wem, was? — Fragen und man",
        "titre_fr": "Qui, qui, à qui, quoi ? — Les questions et le pronom man",
        "objectifs": [
            "Distinguer wer, wen, wem et was.",
            "Employer le pronom indéfini man.",
            "Nuancer une question avec denn et mal.",
            "Poser des questions indirectes simples.",
        ],
        "intro": (
            "Ce chapitre rassemble les petits mots qui font la différence entre un "
            "A1 qui se débrouille et un A1 qui converse. **man** (on) permet de "
            "parler sans désigner personne — c'est le pronom des règles et des "
            "usages. **denn** adoucit une question. Et le trio **wer / wen / wem** "
            "suit les trois cas : nominatif, accusatif, datif."
        ),
        "explication": [
            {
                "titre": "1. Wer? Wen? Wem? — les questions sur la personne",
                "texte": (
                    "| Question | Cas | Emploi | Réponse |\n|---|---|---|---|\n"
                    "| **Wer?** | nominatif | Qui (sujet) ? | Der Mann. |\n"
                    "| **Wen?** | accusatif | Qui (objet) ? | Den Mann. |\n"
                    "| **Wem?** | datif | À qui ? | Dem Mann. |\n\n"
                    "**Exemples** :\n"
                    "- ***Wer** kommt heute?* — Qui vient aujourd'hui ? → Der Bruder kommt.\n"
                    "- ***Wen** besuchst du?* — Qui visites-tu ? → Ich besuche den Bruder.\n"
                    "- ***Wem** hilfst du?* — À qui aides-tu ? → Ich helfe dem Bruder.\n\n"
                    "**Le piège** : le français emploie « qui » dans les trois cas ; "
                    "l'allemand distingue. Le verbe décide du cas : *besuchen* prend "
                    "l'accusatif, *helfen* le datif. Si l'on connaît le verbe, on "
                    "connaît la question.\n\n"
                    "**Raccourci** : *wer* et *was* pour le nominatif ; *wen* et *was* "
                    "pour l'accusatif ; *wem* seulement pour le datif."
                ),
            },
            {
                "titre": "2. Was? — la question sur la chose",
                "texte": (
                    "**was** (quoi) est invariable : il sert au nominatif comme à "
                    "l'accusatif.\n"
                    "- ***Was** ist das?* — Qu'est-ce que c'est ? (nominatif)\n"
                    "- ***Was** kaufst du?* — Qu'achètes-tu ? (accusatif)\n"
                    "- ***Was** kostet das?* — Combien ça coûte ?\n"
                    "- ***Was** machst du im Urlaub?* — Que fais-tu en vacances ?\n\n"
                    "**was für ein / eine** — quel genre de :\n"
                    "- ***Was für ein** Hotel suchst du?* — Quel genre d'hôtel "
                    "cherches-tu ?\n"
                    "- ***Was für eine** Reise ist das?* — Quel genre de voyage est-ce ?\n\n"
                    "**Remarque** : *was* s'emploie aussi dans les expressions "
                    "familières : *Was ist los?* (qu'est-ce qui se passe ?), *Na "
                    "was?* (alors ?), *Was denn?* (quoi donc ?)."
                ),
            },
            {
                "titre": "3. man — le pronom indéfini",
                "texte": (
                    "**man** correspond au français « on ». Il ne désigne personne en "
                    "particulier : il énonce une règle, un usage, une généralité.\n\n"
                    "**Conjugaison : toujours la 3e personne du singulier.**\n\n"
                    "| Forme | Exemple |\n|---|---|\n"
                    "| **man fährt** | *In die Berge fährt man mit dem Zug.* |\n"
                    "| **man kann** | *Hier kann man gut schwimmen.* |\n"
                    "| **man muss** | *In Spanien muss man früh essen.* |\n"
                    "| **man sollte** | *Man sollte das Hotel früh buchen.* |\n\n"
                    "**Ne pas confondre man et Mann** : *man* (on) a un seul n ; *der "
                    "Mann* (l'homme) en a deux. Une faute de frappe change le sens.\n\n"
                    "**Au datif et à l'accusatif**, man se décline :\n"
                    "- *Das gefällt **einem**.* — Ça plaît à quelqu'un (en général).\n"
                    "- *Das überrascht **einen**.* — Cela surprend.\n\n"
                    "**Le tourniquet très utile** : *Wie kommt man dahin?* — Comment "
                    "y va-t-on ? On l'entend sans cesse en voyage."
                ),
            },
            {
                "titre": "4. denn und mal — adoucir une question",
                "texte": (
                    "**denn** est un petit mot de la question, intraduisible isolément. "
                    "Il ajoute de l'intérêt, de la curiosité — jamais de l'agressivité.\n"
                    "- *Wo wohnst du **denn**?* — Où habites-tu donc ?\n"
                    "- *Was machst du **denn** im Urlaub?* — Que fais-tu donc en "
                    "vacances ?\n"
                    "- *Wie war es **denn**?* — C'était comment alors ?\n\n"
                    "Sans *denn*, la question reste correcte, mais plus neutre. "
                    "*Wo wohnst du?* est une demande d'information ; *Wo wohnst du "
                    "denn?* est une question intéressée, presque conversationnelle.\n\n"
                    "**mal** rend la question plus légère :\n"
                    "- *Schau **mal**!* — Regarde un peu !\n"
                    "- *Komm **mal** her!* — Viens un peu ici !\n"
                    "- *Was ist **mal**?* — Qu'est-ce qu'il y a ?\n\n"
                    "**denn** et **mal** sont des mots de l'oral. À l'écrit formel "
                    "(courrier, exposé), on les évite."
                ),
            },
            {
                "titre": "5. Ja, nein, doch — répondre à une question négative",
                "texte": (
                    "Trois mots, trois situations :\n\n"
                    "| Mot | Sens | Après |\n|---|---|---|\n"
                    "| **ja** | oui | une question affirmative |\n"
                    "| **nein** | non | une question affirmative |\n"
                    "| **doch** | si | une question négative |\n\n"
                    "**Exemples** :\n"
                    "- *Kommst du mit?* — **Ja**, ich komme mit. / **Nein**, ich "
                    "komme nicht mit.\n"
                    "- *Kommst du **nicht** mit?* — **Doch**, ich komme mit !\n\n"
                    "**Le français dit « si »** dans exactement ce cas : réponse "
                    "positive à une question négative. L'allemand dit **doch**. "
                    "C'est un mot que les francophones oublient souvent.\n\n"
                    "**Nuance** : *doch* peut aussi renforcer une affirmation contraire "
                    "à l'attente : *Das ist **doch** möglich!* — C'est pourtant "
                    "possible !"
                ),
            },
            {
                "titre": "6. Indirekte Fragen — les questions indirectes",
                "texte": (
                    "Une question posée dans une question : le verbe conjugué part à "
                    "la fin.\n\n"
                    "| Directe | Indirecte |\n|---|---|\n"
                    "| Wo ist der Bahnhof? | *Wissen Sie, **wo** der Bahnhof **ist**?* |\n"
                    "| Wann fährt der Zug? | *Können Sie mir sagen, **wann** der Zug **fährt**?* |\n"
                    "| Muss ich umsteigen? | *Ich möchte wissen, **ob** ich umsteigen **muss**.* |\n\n"
                    "**ob** = si (interrogatif). Il s'emploie quand la question "
                    "directe n'a pas de mot interrogatif :\n"
                    "- *Ist das Hotel frei?* → *Wissen Sie, **ob** das Hotel frei **ist**?*\n"
                    "- *Gibt es hier ein Restaurant?* → *Kannst du mir sagen, **ob** es "
                    "hier ein Restaurant **gibt**?*\n\n"
                    "**C'est la politesse du voyageur** : au lieu d'asséner une "
                    "question, on l'encadre. *Könnten Sie mir sagen, …* est la formule "
                    "la plus sûre."
                ),
            },
            {
                "titre": "7. Aussprache — les mots interrogatifs",
                "texte": (
                    "L'accent tombe sur la **première syllabe** des mots "
                    "interrogatifs :\n\n"
                    "| Mot | Prononciation |\n|---|---|\n"
                    "| **WER** | vèr |\n"
                    "| **WEN** | vèn |\n"
                    "| **WEM** | vèm |\n"
                    "| **WAS** | vas |\n"
                    "| **WOHIN** | vo-HIN (accent sur la fin, car composé) |\n"
                    "| **WOHER** | vo-HÉR |\n\n"
                    "**Attention** : *wer* se prononce « vèr » — le w est un v, et le "
                    "e est ouvert. Beaucoup de francophones disent « ouère », ce qui "
                    "n'est pas compris.\n\n"
                    "**wohin et woher** portent l'accent sur la particule finale, "
                    "comme tous les composés de *wo-* : *worum, womit, wofür*."
                ),
            },
            {
                "titre": "8. Reisefragen — les questions qu'on pose vraiment",
                "texte": (
                    "Une liste courte, à apprendre par cœur, qui suffit à un séjour :\n\n"
                    "| Question | Sens |\n|---|---|\n"
                    "| **Wie komme ich zum Bahnhof?** | Comment aller à la gare ? |\n"
                    "| **Wo ist die nächste Apotheke?** | Où est la pharmacie la plus proche ? |\n"
                    "| **Was kostet der Eintritt?** | Combien coûte l'entrée ? |\n"
                    "| **Wann schließt das Museum?** | Quand ferme le musée ? |\n"
                    "| **Kann man hier mit Karte zahlen?** | Peut-on payer par carte ici ? |\n"
                    "| **Gibt es hier WLAN?** | Y a-t-il du wifi ici ? |\n"
                    "| **Wie lange dauert die Führung?** | Combien de temps dure la visite guidée ? |\n\n"
                    "**Remarque** : *Wie komme ich zum …?* est la formule "
                    "indispensable. Elle emploie **zu + datif** contracté : zu + dem = "
                    "**zum**, zu + der = **zur**.\n"
                    "- *Wie komme ich **zum** Bahnhof?*\n"
                    "- *Wie komme ich **zur** Post?*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — les mots interrogatifs",
            "points": [
                {"son": "wer / wen / wem", "explication": "« vèr / vèn / vèm » : w = v, e ouvert et court.",
                 "exemples": ["Wer kommt? → vèr kompt", "Wen suchst du? → vèn zoukhest dou",
                              "Wem hilfst du? → vèm hilfst dou"]},
                {"son": "was", "explication": "« vas » : a bref, s dur.",
                 "exemples": ["Was ist das? → vas ist das", "Was kostet das? → vas KOS-tet das"]},
                {"son": "wohin / woher", "explication": "Accent sur la seconde syllabe, comme tous les composés de wo-.",
                 "exemples": ["wohin → vo-HIN", "woher → vo-HÉR", "womit → vo-MIT"]},
                {"son": "denn", "explication": "« dèn » : e ouvert, n final net, jamais « dène ».",
                 "exemples": ["Wo wohnst du denn? → vo vonst dou dèn",
                              "Was denn? → vas dèn"]},
                {"son": "doch", "explication": "« dokh » : le ch dur de Bach.",
                 "exemples": ["Doch! → dokh", "Das ist doch möglich → das ist dokh MÖ-klich"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — questions et vie pratique",
            "entrees": [
                {"de": "wer", "fr": "qui (sujet)",
                 "exemple": "Wer kommt heute?", "exemple_fr": "Qui vient aujourd'hui ?"},
                {"de": "wen", "fr": "qui (objet direct)",
                 "exemple": "Wen besuchst du?", "exemple_fr": "Qui visites-tu ?"},
                {"de": "wem", "fr": "à qui (datif)",
                 "exemple": "Wem hilfst du?", "exemple_fr": "À qui aides-tu ?"},
                {"de": "was", "fr": "quoi",
                 "exemple": "Was machst du?", "exemple_fr": "Que fais-tu ?"},
                {"de": "was für ein", "fr": "quel genre de",
                 "exemple": "Was für ein Hotel suchst du?",
                 "exemple_fr": "Quel genre d'hôtel cherches-tu ?"},
                {"de": "man", "fr": "on (indéfini)",
                 "exemple": "In Spanien isst man spät.", "exemple_fr": "En Espagne, on mange tard."},
                {"de": "man kann", "fr": "on peut",
                 "exemple": "Hier kann man gut schwimmen.",
                 "exemple_fr": "Ici, on peut bien nager."},
                {"de": "man muss", "fr": "on doit",
                 "exemple": "Man muss früh buchen.", "exemple_fr": "Il faut réserver tôt."},
                {"de": "denn", "fr": "(donc) — adoucit la question",
                 "exemple": "Wo wohnst du denn?", "exemple_fr": "Où habites-tu donc ?"},
                {"de": "mal", "fr": "(un peu) — adoucit l'énoncé",
                 "exemple": "Schau mal!", "exemple_fr": "Regarde un peu !"},
                {"de": "ja / nein / doch", "fr": "oui / non / si",
                 "exemple": "Kommst du nicht? — Doch!", "exemple_fr": "Tu ne viens pas ? — Si !"},
                {"de": "ob", "fr": "si (interrogatif indirect)",
                 "exemple": "Wissen Sie, ob das Hotel frei ist?",
                 "exemple_fr": "Savez-vous si l'hôtel est libre ?"},
                {"de": "Wie komme ich zum…?", "fr": "Comment aller à… ?",
                 "exemple": "Wie komme ich zum Bahnhof?", "exemple_fr": "Comment aller à la gare ?"},
                {"de": "die Apotheke, -n", "fr": "la pharmacie",
                 "exemple": "Wo ist die nächste Apotheke?", "exemple_fr": "Où est la pharmacie la plus proche ?"},
                {"de": "die Post", "fr": "la poste",
                 "exemple": "Wie komme ich zur Post?", "exemple_fr": "Comment aller à la poste ?"},
                {"de": "der Eintritt", "fr": "l'entrée (prix)",
                 "exemple": "Was kostet der Eintritt?", "exemple_fr": "Combien coûte l'entrée ?"},
                {"de": "die Führung, -en", "fr": "la visite guidée",
                 "exemple": "Die Führung dauert eine Stunde.",
                 "exemple_fr": "La visite guidée dure une heure."},
                {"de": "geöffnet / geschlossen", "fr": "ouvert / fermé",
                 "exemple": "Das Museum ist heute geschlossen.",
                 "exemple_fr": "Le musée est fermé aujourd'hui."},
                {"de": "die Öffnungszeiten (pl.)", "fr": "les heures d'ouverture",
                 "exemple": "Wie sind die Öffnungszeiten?",
                 "exemple_fr": "Quelles sont les heures d'ouverture ?"},
                {"de": "wissen (weiß)", "fr": "savoir",
                 "exemple": "Wissen Sie, wo das ist?", "exemple_fr": "Savez-vous où c'est ?"},
                {"de": "können Sie mir sagen…", "fr": "pouvez-vous me dire…",
                 "exemple": "Können Sie mir sagen, wann der Zug fährt?",
                 "exemple_fr": "Pouvez-vous me dire quand part le train ?"},
                {"de": "die Auskunft", "fr": "le renseignement",
                 "exemple": "Fragen Sie an der Auskunft.", "exemple_fr": "Renseignez-vous à l'accueil."},
                {"de": "die Richtung, -en", "fr": "la direction",
                 "exemple": "In welche Richtung geht es?", "exemple_fr": "Dans quelle direction est-ce ?"},
                {"de": "links / rechts", "fr": "à gauche / à droite",
                 "exemple": "Gehen Sie nach links.", "exemple_fr": "Allez à gauche."},
                {"de": "geradeaus", "fr": "tout droit",
                 "exemple": "Gehen Sie geradeaus.", "exemple_fr": "Allez tout droit."},
                {"de": "die Ecke, -n", "fr": "le coin (de rue)",
                 "exemple": "Das Hotel ist an der Ecke.", "exemple_fr": "L'hôtel est au coin."},
                {"de": "die Nähe", "fr": "la proximité",
                 "exemple": "In der Nähe gibt es ein Café.", "exemple_fr": "Il y a un café à proximité."},
                {"de": "weit / nah", "fr": "loin / proche",
                 "exemple": "Ist es weit von hier?", "exemple_fr": "Est-ce loin d'ici ?"},
                {"de": "Wie lange dauert das?", "fr": "Combien de temps cela dure-t-il ?",
                 "exemple": "Wie lange dauert die Fahrt?", "exemple_fr": "Combien de temps dure le trajet ?"},
                {"de": "Gibt es…?", "fr": "Y a-t-il… ?",
                 "exemple": "Gibt es hier WLAN?", "exemple_fr": "Y a-t-il du wifi ici ?"},
                {"de": "der Eingang", "fr": "l'entrée (lieu)",
                 "exemple": "Der Eingang ist hinten.", "exemple_fr": "L'entrée est derrière."},
                {"de": "der Ausgang", "fr": "la sortie",
                 "exemple": "Der Ausgang ist links.", "exemple_fr": "La sortie est à gauche."},
            ],
        },
        "erreurs": [
            {"faux": "Wen ist das?", "juste": "Wer ist das?",
             "pourquoi": "Le sujet d'un verbe d'état est au nominatif : Wer ist das?"},
            {"faux": "Wem besuchst du?", "juste": "Wen besuchst du?",
             "pourquoi": "besuchen appelle l'accusatif : wen. wem serait pour helfen ou danken."},
            {"faux": "Man muss man früh buchen.", "juste": "Man muss früh buchen.",
             "pourquoi": "man est déjà le sujet ; le répéter est une faute."},
            {"faux": "Kommst du nicht? — Ja, ich komme nicht.", "juste": "Kommst du nicht? — Doch, ich komme!",
             "pourquoi": "Une réponse affirmative à une question négative se fait avec doch, pas ja."},
            {"faux": "Wissen Sie, wo ist der Bahnhof?", "juste": "Wissen Sie, wo der Bahnhof ist?",
             "pourquoi": "Dans une question indirecte, le verbe conjugué va à la fin."},
        ],
        "dialogues": [
            {
                "titre": "Nach dem Weg fragen — wie komme ich zum Bahnhof?",
                "presentation": (
                    "Un touriste demande son chemin. Vouvoiement avec un passant."
                ),
                "lignes": [
                    {"qui": "Rado", "de": "Entschuldigung, kann ich Sie etwas fragen?", "fr": "Excusez-moi, puis-je vous poser une question ?"},
                    {"qui": "Ein Passant", "de": "Natürlich, bitte.", "fr": "Bien sûr, je vous en prie."},
                    {"qui": "Rado", "de": "Wie komme ich zum Bahnhof?", "fr": "Comment aller à la gare ?"},
                    {"qui": "Ein Passant", "de": "Gehen Sie hier geradeaus, dann links.", "fr": "Allez tout droit ici, puis à gauche."},
                    {"qui": "Rado", "de": "Ist es weit?", "fr": "C'est loin ?"},
                    {"qui": "Ein Passant", "de": "Nein, etwa zehn Minuten zu Fuß.", "fr": "Non, environ dix minutes à pied."},
                    {"qui": "Rado", "de": "Und wissen Sie, wann der nächste Zug nach Köln fährt?", "fr": "Et savez-vous quand part le prochain train pour Cologne ?"},
                    {"qui": "Ein Passant", "de": "Das weiß ich nicht genau. Fragen Sie an der Auskunft.", "fr": "Je ne le sais pas exactement. Renseignez-vous à l'accueil."},
                    {"qui": "Rado", "de": "Gibt es dort auch einen Fahrkartenautomaten?", "fr": "Y a-t-il aussi un automate à billets là-bas ?"},
                    {"qui": "Ein Passant", "de": "Ja, im Erdgeschoss. Kann man auch mit Karte zahlen.", "fr": "Oui, au rez-de-chaussée. On peut aussi payer par carte."},
                    {"qui": "Rado", "de": "Vielen Dank für Ihre Hilfe!", "fr": "Merci beaucoup pour votre aide !"},
                ],
                "explications": [
                    {"expression": "Wie komme ich zum Bahnhof?", "sens": "Comment aller à la gare ?", "note": "zu + dem = zum ; zu + der = zur. La question indispensable du voyageur."},
                    {"expression": "ob man mit Karte zahlen kann", "sens": "si l'on peut payer par carte", "note": "man = on ; question indirecte, verbe à la fin."},
                    {"expression": "Das weiß ich nicht genau", "sens": "Je ne le sais pas exactement", "note": "wissen est irrégulier : ich weiß, du weißt, er weiß."},
                ],
            },
            {
                "titre": "Wer? Wen? Wem? — ein Spiel mit Fragen",
                "presentation": (
                    "Deux amis jouent à poser des questions. Tutoiement."
                ),
                "lignes": [
                    {"qui": "Tsiky", "de": "Ich frage dich jetzt. Wer hat gestern angerufen?", "fr": "Je te pose une question. Qui a appelé hier ?"},
                    {"qui": "Ando", "de": "Meine Schwester. Sie hat ein Hotel gebucht.", "fr": "Ma sœur. Elle a réservé un hôtel."},
                    {"qui": "Tsiky", "de": "Wen besuchst du im Urlaub?", "fr": "Qui visites-tu pendant les vacances ?"},
                    {"qui": "Ando", "de": "Meine Großeltern in Italien.", "fr": "Mes grands-parents en Italie."},
                    {"qui": "Tsiky", "de": "Und wem hilfst du dort?", "fr": "Et à qui aides-tu là-bas ?"},
                    {"qui": "Ando", "de": "Meinem Onkel. Er hat ein kleines Restaurant.", "fr": "Mon oncle. Il a un petit restaurant."},
                    {"qui": "Tsiky", "de": "Was machst du denn dort?", "fr": "Que fais-tu donc là-bas ?"},
                    {"qui": "Ando", "de": "Ich kellnere ein bisschen. Man muss früh aufstehen.", "fr": "Je sers un peu. Il faut se lever tôt."},
                    {"qui": "Tsiky", "de": "Und ist es weit?", "fr": "Et c'est loin ?"},
                    {"qui": "Ando", "de": "Nein, man fliegt nur zwei Stunden.", "fr": "Non, on ne vole que deux heures."},
                    {"qui": "Tsiky", "de": "Dann fährst du nicht mit dem Auto?", "fr": "Alors tu n'y vas pas en voiture ?"},
                    {"qui": "Ando", "de": "Nein. Aber mit dem Zug geht es auch nicht. Man braucht zwanzig Stunden!", "fr": "Non. Mais en train, ce n'est pas possible non plus. Il faut vingt heures !"},
                ],
                "explications": [
                    {"expression": "Wer hat angerufen?", "sens": "Qui a appelé ?", "note": "wer = nominatif, sujet. Parfait : hat angerufen (anrufen, séparable, participe sans ge- car -ieren)."},
                    {"expression": "Wen besuchst du?", "sens": "Qui visites-tu ?", "note": "besuchen + accusatif : wen."},
                    {"expression": "Wem hilfst du?", "sens": "À qui aides-tu ?", "note": "helfen + datif : wem. Le cas dépend du verbe, pas du hasard."},
                ],
            },
        ],
        "resume": (
            "Trois questions pour une personne : **wer** (nominatif), **wen** "
            "(accusatif), **wem** (datif) ; une seule pour la chose : **was**. "
            "**man** remplace « on » et se conjugue à la 3e personne du singulier — "
            "il ne faut pas le confondre avec *der Mann*. **denn** et **mal** "
            "adoucissent la question. Et à une question négative, on répond "
            "**doch**, jamais *ja*."
        ),
        "essentiel": [
            "wer (nom.) · wen (acc.) · wem (dat.) · was",
            "man = on, conjugué à la 3e personne du singulier",
            "Wo wohnst du denn? (denn adoucit)",
            "Kommst du nicht? — Doch!",
            "Wissen Sie, wo der Bahnhof ist? (verbe à la fin)",
            "Wie komme ich zum Bahnhof? / zur Post?",
        ],
    },
    # -----------------------------------------------------------------------
    {
        "cle": "c12-l03",
        "ordre": 3,
        "minutes": 34,
        "titre_de": "Die Reise war schön — Zeitangaben und Rückblick",
        "titre_fr": "Le voyage était beau — le temps et le bilan",
        "objectifs": [
            "Employer les prépositions de temps au datif.",
            "Raconter un voyage au parfait et au préterit.",
            "Situer une durée : von … bis, ab, während.",
            "Faire le bilan d'une expérience et exprimer un souhait.",
        ],
        "intro": (
            "Dernière leçon du parcours : celle du retour. On y raconte ce qu'on a "
            "vu, on situe les moments, on compare. Les prépositions de temps "
            "forment un système cohérent — presque toutes demandent le **datif** — "
            "et le récit de voyage mêle **parfait** (actions) et **préterit** "
            "(états, *war*, *hatte*). C'est le moment de vérifier que tout le "
            "chapitre tient debout en une seule conversation."
        ),
        "explication": [
            {
                "titre": "1. Zeitpräpositionen im Dativ — les prépositions de temps",
                "texte": (
                    "| Préposition | Sens | Exemple |\n|---|---|---|\n"
                    "| **am** | le (jour) | **Am** Montag fahre ich los. |\n"
                    "| **im** | en (mois, saison) | **Im** Juli ist es warm. |\n"
                    "| **um** | à (heure) | Der Zug fährt **um** acht. |\n"
                    "| **in** | dans (durée future) | **In** zwei Tagen bin ich da. |\n"
                    "| **vor** | il y a | **Vor** einer Woche war ich in Rom. |\n"
                    "| **nach** | après | **Nach** dem Urlaub arbeite ich wieder. |\n"
                    "| **seit** | depuis | **Seit** einem Jahr lerne ich Deutsch. |\n"
                    "| **bis** | jusqu'à | Ich bleibe **bis** Sonntag. |\n"
                    "| **während** | pendant | **Während** der Fahrt lese ich. |\n"
                    "| **ab** | à partir de | **Ab** morgen bin ich weg. |\n\n"
                    "**Presque toutes demandent le datif** — sauf *bis*, qui reste "
                    "souvent sans article, et *während*, qui appelle le génitif "
                    "(mais on tolère le datif à l'oral).\n\n"
                    "**Les contractions obligatoires** : an + dem = **am** · in + dem "
                    "= **im** · bei + dem = **beim** · von + dem = **vom**."
                ),
            },
            {
                "titre": "2. Von … bis, ab, während — exprimer une durée",
                "texte": (
                    "**von … bis** encadre une période :\n"
                    "- *Ich bin **von** Montag **bis** Freitag in Hamburg.*\n"
                    "- *Der Laden ist **von** neun **bis** achtzehn Uhr geöffnet.*\n\n"
                    "Avec des heures, on ajoute souvent **Uhr** : *von acht bis zehn "
                    "Uhr*.\n\n"
                    "**ab** marque un point de départ, sans fin précisée :\n"
                    "- ***Ab** morgen habe ich Urlaub.* — À partir de demain, je suis "
                    "en congé.\n"
                    "- ***Ab** wann ist das Zimmer frei?* — À partir de quand la "
                    "chambre est-elle libre ?\n\n"
                    "**während** + génitif (ou datif oral) :\n"
                    "- ***Während** des Urlaubs lese ich viel.* — Pendant les vacances, "
                    "je lis beaucoup.\n"
                    "- ***Während** der Fahrt schlafe ich.* — Pendant le trajet, je dors.\n\n"
                    "**Attention à la place** : un complément de temps en tête de "
                    "phrase provoque l'**inversion** du verbe : *Am Montag **fahre** "
                    "ich los*, jamais *Am Montag ich fahre los*."
                ),
            },
            {
                "titre": "3. Tageszeiten und Uhrzeiten — moments de la journée",
                "texte": (
                    "| Moment | Allemand | Exemple |\n|---|---|---|\n"
                    "| le matin | **am Morgen / morgens** | Am Morgen trinke ich Kaffee. |\n"
                    "| midi | **am Mittag / mittags** | Mittags esse ich wenig. |\n"
                    "| l'après-midi | **am Nachmittag / nachmittags** | Nachmittags gehe ich schwimmen. |\n"
                    "| le soir | **am Abend / abends** | Am Abend gehen wir essen. |\n"
                    "| la nuit | **in der Nacht / nachts** | Nachts ist es ruhig. |\n\n"
                    "**Deux formes, deux sens** : *am Morgen* désigne un matin précis ; "
                    "**morgens** (avec -s) signifie « le matin, habituellement ». "
                    "C'est la même différence qu'entre *am Montag* et *montags*.\n\n"
                    "**Les heures** : heures pleines avec *Uhr* (*um acht Uhr*), "
                    "heures et minutes sans *Uhr* (*um acht Uhr zwanzig*), et le "
                    "système familier *halb neun* = **8 h 30** (demi-heure avant "
                    "neuf) — déjà vu au chapitre 5."
                ),
            },
            {
                "titre": "4. Einen Urlaub erzählen — raconter un voyage",
                "texte": (
                    "Le récit de voyage combine **parfait** et **préterit** :\n\n"
                    "**Parfait** pour les actions :\n"
                    "- *Wir **sind** nach Italien **gefahren**.*\n"
                    "- *Ich **habe** viele Fotos **gemacht**.*\n"
                    "- *Wir **haben** im Meer **geschwommen**.*\n\n"
                    "**Préterit** pour les états et le décor :\n"
                    "- *Das Wetter **war** super.*\n"
                    "- *Das Hotel **hatte** einen Balkon.*\n"
                    "- *Es **gab** viele Touristen.*\n\n"
                    "**es gab** — le préterit de *es gibt* : « il y avait ». Forme très "
                    "fréquente dans un récit.\n\n"
                    "**L'articulation du récit** : *zuerst* · *am ersten Tag* · *dann* "
                    "· *am dritten Tag* · *zum Schluss* · *leider* · *zum Glück*.\n\n"
                    "**Exemple complet** :\n"
                    "> *Am ersten Tag **sind** wir am Strand **gewesen**. Das Wetter "
                    "**war** schön. Dann **haben** wir eine kleine Stadt **besucht**. "
                    "Zum Schluss **haben** wir Fisch **gegessen**. **Leider** war die "
                    "Reise zu kurz!*"
                ),
            },
            {
                "titre": "5. Bewerten — évaluer un voyage",
                "texte": (
                    "Les adjectifs de l'appréciation, du meilleur au pire :\n\n"
                    "| Allemand | Français |\n|---|---|\n"
                    "| **fantastisch** | fantastique |\n"
                    "| **toll / super** | formidable |\n"
                    "| **schön** | beau |\n"
                    "| **interessant** | intéressant |\n"
                    "| **in Ordnung** | correct |\n"
                    "| **langweilig** | ennuyeux |\n"
                    "| **enttäuschend** | décevant |\n"
                    "| **schrecklich** | affreux |\n\n"
                    "**Formules** :\n"
                    "- *Die Reise **war** total schön.*\n"
                    "- *Es **hat** mir sehr gut **gefallen**.*\n"
                    "- *Ich **würde** gern wieder hin **fahren**.* — J'aimerais y "
                    "retourner. (*würde* + infinitif = conditionnel)\n"
                    "- *Das **war** eine tolle Erfahrung.*\n\n"
                    "**Nuance** : *gefallen* insiste sur le plaisir ; *schön sein* "
                    "décrit l'impression générale. Les deux s'emploient sans "
                    "distinction marquée dans un récit oral."
                ),
            },
            {
                "titre": "6. Wünsche und Pläne — souhaits et projets",
                "texte": (
                    "Pour terminer A1, deux outils pour parler de l'avenir :\n\n"
                    "**1. werden** + infinitif (futur) :\n"
                    "- *Nächstes Jahr **werde** ich nach Deutschland **fliegen**.*\n"
                    "- *Es **wird** morgen **regnen**.*\n\n"
                    "**2. möchten** (souhait) et **würde gern** (conditionnel de "
                    "politesse) :\n"
                    "- *Ich **möchte** nach Berlin fahren.*\n"
                    "- *Ich **würde** gern Deutsch **sprechen**.*\n\n"
                    "**formes de werden** : ich werde, du wirst, er wird, wir werden, "
                    "ihr werdet, sie werden.\n\n"
                    "**Le futur avec werden** est moins fréquent qu'en français : "
                    "l'allemand préfère souvent le **présent** avec un mot de temps. "
                    "- *Morgen **fahre** ich nach Berlin.* (plus courant que *werde "
                    "fahren*)\n"
                    "- *Nächstes Jahr **lerne** ich weiter Deutsch.*\n\n"
                    "**Le mot de la fin** : *Ich freue mich auf die Reise!* — Je me "
                    "réjouis du voyage ! (*sich freuen auf* + accusatif)"
                ),
            },
            {
                "titre": "7. Ein Jahr in Deutschland — Landeskunde",
                "texte": (
                    "Quelques rendez-vous qui rythment l'année allemande — utiles "
                    "pour choisir la date d'un séjour :\n\n"
                    "| Moment | Événement |\n|---|---|\n"
                    "| **Janvier** | Karneval (Rhénanie), début des soldes |\n"
                    "| **Mars – avril** | Ostern, œufs et lapin de Pâques |\n"
                    "| **Mai** | Maifest, 1er mai férié |\n"
                    "| **Juin – août** | festivals d'été en plein air |\n"
                    "| **Septembre – octobre** | Oktoberfest (Munich), vendanges |\n"
                    "| **Décembre** | Weihnachtsmärkte, marchés de Noël |\n\n"
                    "**Les jours fériés** : *der Tag der Deutschen Einheit* (3 "
                    "octobre), *der Heilige Abend* (24 décembre, demi-journée), *der "
                    "zweite Weihnachtstag* (26 décembre).\n\n"
                    "**Remarque** : le **dimanche**, presque tout est fermé — "
                    "*Sonntags ist alles zu* — sauf restaurants, gares et "
                    "stations-service."
                ),
            },
            {
                "titre": "8. Aussprache — le bilan du parcours",
                "texte": (
                    "Les sons à surveiller quand on parle de voyage :\n\n"
                    "| Son | Attention | Exemple |\n|---|---|---|\n"
                    "| **w** | jamais « ou » | **während** → VÈ-rent |\n"
                    "| **v** | « f » le plus souvent | **von** → fon |\n"
                    "| **z** | « ts » | **zwei** → tsvai |\n"
                    "| **ei** | « aï » | **die Reise** → dii RAÏ-ze |\n"
                    "| **eu** | « oï » | **die Leute** → dii LOÏ-te |\n"
                    "| **ü** | lèvres en « ou », langue en « i » | **würde** → VUR-de |\n"
                    "| **ch** | dur après a/o/u, doux après e/i | **Bach** / **ich** |\n\n"
                    "**Le conseil final** : la longueur des voyelles et l'accent "
                    "tonique comptent plus que la perfection des sons isolés. Un "
                    "débit régulier, avec l'accent sur la première syllabe des mots "
                    "simples, rend un allemand compréhensible même imparfait."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — temps et bilan",
            "points": [
                {"son": "während", "explication": "« VÈ-rent » : w = v, ä ouvert et long.",
                 "exemples": ["während der Fahrt → VÈ-rent dèr fart",
                              "während des Urlaubs → VÈ-rent dès OUR-laoups"]},
                {"son": "Uhr", "explication": "« ou-a » : u long, h muet ; ne pas dire « ure ».",
                 "exemples": ["um acht Uhr → oum akht ou-a", "wie viel Uhr ist es? → vii fiil ou-a ist ès"]},
                {"son": "schön", "explication": "« chön » : ö arrondi, ch doux après ö.",
                 "exemples": ["die Reise war schön → dii RAÏ-ze var chön",
                              "schöner → CHÖ-na"]},
                {"son": "würde", "explication": "« VUR-de » : ü arrondi, w = v.",
                 "exemples": ["ich würde gern → ikh VUR-de guèrn",
                              "es würde regnen → ès VUR-de RÉG-nen"]},
                {"son": "Weihnachten", "explication": "« VAÏ-nakh-ten » : ei = aï, ch dur après a.",
                 "exemples": ["Weihnachten → VAÏ-nakh-ten", "der Weihnachtsmarkt → dèr VAÏ-nakh-ts-markt"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — temps et bilan du voyage",
            "entrees": [
                {"de": "am Montag", "fr": "lundi (date précise)",
                 "exemple": "Am Montag fahre ich los.", "exemple_fr": "Lundi, je pars."},
                {"de": "im Juli", "fr": "en juillet",
                 "exemple": "Im Juli ist es sehr warm.", "exemple_fr": "En juillet, il fait très chaud."},
                {"de": "um acht Uhr", "fr": "à huit heures",
                 "exemple": "Der Zug fährt um acht Uhr.", "exemple_fr": "Le train part à huit heures."},
                {"de": "in zwei Tagen", "fr": "dans deux jours",
                 "exemple": "In zwei Tagen bin ich zu Hause.",
                 "exemple_fr": "Dans deux jours, je suis à la maison."},
                {"de": "vor einer Woche", "fr": "il y a une semaine",
                 "exemple": "Vor einer Woche war ich in Rom.",
                 "exemple_fr": "Il y a une semaine, j'étais à Rome."},
                {"de": "seit einem Jahr", "fr": "depuis un an",
                 "exemple": "Seit einem Jahr lerne ich Deutsch.",
                 "exemple_fr": "Depuis un an, j'apprends l'allemand."},
                {"de": "von … bis", "fr": "de … à",
                 "exemple": "Ich bin von Montag bis Freitag in Hamburg.",
                 "exemple_fr": "Je suis à Hambourg de lundi à vendredi."},
                {"de": "ab", "fr": "à partir de",
                 "exemple": "Ab morgen habe ich Urlaub.", "exemple_fr": "À partir de demain, je suis en congé."},
                {"de": "während", "fr": "pendant",
                 "exemple": "Während der Fahrt lese ich.", "exemple_fr": "Pendant le trajet, je lis."},
                {"de": "morgens / abends", "fr": "le matin / le soir (habitude)",
                 "exemple": "Abends gehe ich spazieren.", "exemple_fr": "Le soir, je vais me promener."},
                {"de": "die Nacht, -̈e", "fr": "la nuit",
                 "exemple": "In der Nacht ist es ruhig.", "exemple_fr": "La nuit, c'est calme."},
                {"de": "es gab", "fr": "il y avait",
                 "exemple": "Es gab viele Touristen.", "exemple_fr": "Il y avait beaucoup de touristes."},
                {"de": "das Wetter war…", "fr": "le temps était…",
                 "exemple": "Das Wetter war fantastisch.", "exemple_fr": "Le temps était fantastique."},
                {"de": "fantastisch", "fr": "fantastique",
                 "exemple": "Die Reise war fantastisch.", "exemple_fr": "Le voyage était fantastique."},
                {"de": "toll", "fr": "formidable",
                 "exemple": "Das war toll!", "exemple_fr": "C'était formidable !"},
                {"de": "langweilig", "fr": "ennuyeux",
                 "exemple": "Der Film war langweilig.", "exemple_fr": "Le film était ennuyeux."},
                {"de": "enttäuschend", "fr": "décevant",
                 "exemple": "Das Hotel war enttäuschend.", "exemple_fr": "L'hôtel était décevant."},
                {"de": "die Erfahrung, -en", "fr": "l'expérience",
                 "exemple": "Das war eine tolle Erfahrung.", "exemple_fr": "C'était une belle expérience."},
                {"de": "es hat mir gefallen", "fr": "ça m'a plu",
                 "exemple": "Es hat mir sehr gut gefallen.", "exemple_fr": "Ça m'a beaucoup plu."},
                {"de": "wieder", "fr": "de nouveau",
                 "exemple": "Ich komme gern wieder.", "exemple_fr": "Je reviendrai volontiers."},
                {"de": "werden (wird)", "fr": "devenir (aussi : futur)",
                 "exemple": "Nächstes Jahr werde ich fliegen.",
                 "exemple_fr": "L'année prochaine, je prendrai l'avion."},
                {"de": "nächstes Jahr", "fr": "l'année prochaine",
                 "exemple": "Nächstes Jahr fahre ich nach Berlin.",
                 "exemple_fr": "L'année prochaine, je vais à Berlin."},
                {"de": "sich freuen auf", "fr": "se réjouir de",
                 "exemple": "Ich freue mich auf den Urlaub.",
                 "exemple_fr": "Je me réjouis des vacances."},
                {"de": "leider", "fr": "malheureusement",
                 "exemple": "Leider war die Reise zu kurz.", "exemple_fr": "Malheureusement, le voyage était trop court."},
                {"de": "zum Glück", "fr": "heureusement",
                 "exemple": "Zum Glück war das Hotel gut.", "exemple_fr": "Heureusement, l'hôtel était bon."},
                {"de": "der Tag der Deutschen Einheit", "fr": "la fête nationale allemande (3 octobre)",
                 "exemple": "Am 3. Oktober ist der Tag der Deutschen Einheit.",
                 "exemple_fr": "Le 3 octobre, c'est la fête nationale allemande."},
                {"de": "der Weihnachtsmarkt, -̈e", "fr": "le marché de Noël",
                 "exemple": "Im Dezember gibt es überall Weihnachtsmärkte.",
                 "exemple_fr": "En décembre, il y a des marchés de Noël partout."},
                {"de": "das Oktoberfest", "fr": "la fête de la bière de Munich",
                 "exemple": "Das Oktoberfest ist in München.", "exemple_fr": "L'Oktoberfest se tient à Munich."},
                {"de": "der Sonntag", "fr": "le dimanche",
                 "exemple": "Sonntags ist alles zu.", "exemple_fr": "Le dimanche, tout est fermé."},
                {"de": "die Ferien sind zu Ende", "fr": "les vacances sont finies",
                 "exemple": "Leider sind die Ferien zu Ende.", "exemple_fr": "Malheureusement, les vacances sont finies."},
                {"de": "sich verabschieden", "fr": "prendre congé",
                 "exemple": "Ich verabschiede mich von euch.",
                 "exemple_fr": "Je prends congé de vous tous."},
                {"de": "Auf Wiedersehen!", "fr": "Au revoir !",
                 "exemple": "Auf Wiedersehen und bis bald!", "exemple_fr": "Au revoir et à bientôt !"},
            ],
        },
        "erreurs": [
            {"faux": "Am Montag ich fahre los.", "juste": "Am Montag fahre ich los.",
             "pourquoi": "Un complément de temps en tête provoque l'inversion : le verbe reste en deuxième position."},
            {"faux": "In der Nacht ich schlafe.", "juste": "In der Nacht schlafe ich.",
             "pourquoi": "Même règle : le verbe conjugué occupe la deuxième place après le complément."},
            {"faux": "Von Montag bis Freitag ich arbeite.", "juste": "Von Montag bis Freitag arbeite ich.",
             "pourquoi": "von … bis forme un seul complément en tête : inversion ensuite."},
            {"faux": "Ich habe in Rom gewesen.", "juste": "Ich bin in Rom gewesen.",
             "pourquoi": "sein prend sein au parfait : ich bin gewesen."},
            {"faux": "Es hat viele Touristen gegeben.", "juste": "Es gab viele Touristen.",
             "pourquoi": "es gibt fait son préterit avec gab : es gab. On l'emploie dans un récit au passé."},
        ],
        "dialogues": [
            {
                "titre": "Nach dem Urlaub — wie war es?",
                "presentation": (
                    "Deux collègues se retrouvent après les vacances. Tutoiement."
                ),
                "lignes": [
                    {"qui": "Hanta", "de": "Du bist zurück! Wie war der Urlaub?", "fr": "Te voilà revenu ! Comment étaient les vacances ?"},
                    {"qui": "Tojo", "de": "Fantastisch! Wir waren zwei Wochen in Italien.", "fr": "Fantastiques ! Nous étions deux semaines en Italie."},
                    {"qui": "Hanta", "de": "Und wie war das Wetter?", "fr": "Et quel temps faisait-il ?"},
                    {"qui": "Tojo", "de": "Am ersten Tag hat es geregnet, aber dann war es super.", "fr": "Le premier jour, il a plu, mais ensuite c'était super."},
                    {"qui": "Hanta", "de": "Was habt ihr denn gemacht?", "fr": "Qu'avez-vous donc fait ?"},
                    {"qui": "Tojo", "de": "Wir sind viel geschwommen und haben Städte besucht.", "fr": "Nous avons beaucoup nagé et visité des villes."},
                    {"qui": "Hanta", "de": "Und das Essen?", "fr": "Et la nourriture ?"},
                    {"qui": "Tojo", "de": "Göttlich. Es gab jeden Abend frischen Fisch.", "fr": "Divine. Il y avait du poisson frais chaque soir."},
                    {"qui": "Hanta", "de": "Hört sich toll an. Würdest du wieder hinfahren?", "fr": "Ça a l'air formidable. Y retournerais-tu ?"},
                    {"qui": "Tojo", "de": "Auf jeden Fall! Nächstes Jahr fliege ich wieder hin.", "fr": "Absolument ! L'année prochaine, j'y retourne en avion."},
                ],
                "explications": [
                    {"expression": "Wie war der Urlaub?", "sens": "Comment étaient les vacances ?", "note": "Préterit de sein : war. Le récit d'un séjour passé commence presque toujours ainsi."},
                    {"expression": "Es gab jeden Abend frischen Fisch", "sens": "Il y avait du poisson frais chaque soir", "note": "es gab = il y avait. Remarquez l'accusatif frischen Fisch (masculin)."},
                    {"expression": "Hört sich toll an", "sens": "Ça a l'air formidable", "note": "sich anhören, séparable : an à la fin. Synonyme de klingt toll."},
                ],
            },
            {
                "titre": "Die Ferien sind zu Ende — und jetzt?",
                "presentation": (
                    "Une conversation de fin de séjour linguistique. Vouvoiement avec la professeure."
                ),
                "lignes": [
                    {"qui": "Frau Weber", "de": "So, morgen ist der letzte Tag. Wie war der Kurs?", "fr": "Voilà, demain c'est le dernier jour. Comment était le cours ?"},
                    {"qui": "Ravaka", "de": "Sehr gut, aber zu kurz!", "fr": "Très bien, mais trop court !"},
                    {"qui": "Frau Weber", "de": "Was hat Ihnen am besten gefallen?", "fr": "Qu'est-ce qui vous a le plus plu ?"},
                    {"qui": "Ravaka", "de": "Die Gespräche in der Gruppe. Ich habe viel gesprochen.", "fr": "Les conversations en groupe. J'ai beaucoup parlé."},
                    {"qui": "Frau Weber", "de": "Sie machen gute Fortschritte.", "fr": "Vous faites de bons progrès."},
                    {"qui": "Ravaka", "de": "Danke. Leider finde ich zu Hause keine Gesprächspartner.", "fr": "Merci. Malheureusement, je ne trouve pas de partenaires de conversation chez moi."},
                    {"qui": "Frau Weber", "de": "Sprechen Sie doch jeden Tag zehn Minuten laut!", "fr": "Parlez donc à voix haute dix minutes chaque jour !"},
                    {"qui": "Ravaka", "de": "Gute Idee. Und nächstes Jahr komme ich wieder.", "fr": "Bonne idée. Et l'année prochaine, je reviens."},
                    {"qui": "Frau Weber", "de": "Das freut mich! Dann bis nächstes Jahr.", "fr": "Cela me fait plaisir ! Alors à l'année prochaine."},
                    {"qui": "Ravaka", "de": "Auf Wiedersehen, Frau Weber. Vielen Dank für alles!", "fr": "Au revoir, Madame Weber. Merci pour tout !"},
                ],
                "explications": [
                    {"expression": "Was hat Ihnen am besten gefallen?", "sens": "Qu'est-ce qui vous a le plus plu ?", "note": "gefallen + datif de politesse Ihnen. am besten = superlatif de gern."},
                    {"expression": "Sie machen gute Fortschritte", "sens": "Vous faites de bons progrès", "note": "Fortschritte machen : pluriel obligatoire. On dit aussi Fortschritte machen in + datif."},
                    {"expression": "Das freut mich", "sens": "Cela me fait plaisir", "note": "freuen + accusatif : mich. À comparer avec sich freuen auf (se réjouir de)."},
                ],
            },
        ],
        "resume": (
            "Les prépositions de temps demandent le **datif**, presque toutes : "
            "*am* (jour), *im* (mois), *um* (heure), *in* (dans), *vor* (il y a), "
            "*nach* (après), *seit* (depuis), *bis* (jusqu'à), *während* (pendant), "
            "*ab* (à partir de). Un complément en tête de phrase provoque "
            "l'**inversion**. Pour raconter : parfait pour les actions, préterit "
            "pour les états (*war*, *hatte*, *es gab*). Et pour l'avenir, le "
            "**présent** suffit presque toujours, avec *werden* en renfort."
        ),
        "essentiel": [
            "am Montag · im Juli · um acht Uhr",
            "von … bis · ab · während · seit · vor",
            "vor einer Woche (il y a) ≠ in einer Woche (dans)",
            "Das Wetter war schön · Es gab viele Touristen",
            "Ich bin in Rom gewesen (sein)",
            "Nächstes Jahr fahre ich wieder hin",
        ],
    },
]

EXERCICES: list[dict] = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c12", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- c12-l01 : vacances et transports -------------------------------------
_ex("c12-l01-ex01", "c12-l01", "qcm", "decouverte",
    "Choisissez la bonne réponse.",
    [
        {"q": "Comment dit-on « les vacances scolaires » ?",
         "choix": ["der Urlaub", "die Ferien", "die Reise", "der Ausflug"], "bonne": 1,
         "explication": "die Ferien = vacances scolaires ; der Urlaub = congé du travailleur."},
        {"q": "« Je vais en Italie » se dit :",
         "choix": ["Ich fahre nach Italien.", "Ich fahre in Italien.",
                   "Ich fahre zu Italien.", "Ich fahre auf Italien."], "bonne": 0,
         "explication": "Pays sans article → nach : nach Italien."},
        {"q": "« Je vais en Suisse » se dit :",
         "choix": ["nach Schweiz", "in die Schweiz", "in der Schweiz", "zu Schweiz"], "bonne": 1,
         "explication": "die Schweiz a un article : in + accusatif → in die Schweiz."},
        {"q": "« à pied » :",
         "choix": ["mit dem Fuß", "zu Fuß", "auf Fuß", "per Fuß"], "bonne": 1,
         "explication": "zu Fuß est la seule expression sans mit."},
        {"q": "Quel temps fait-il si « die Sonne scheint » ?",
         "choix": ["Il pleut", "Il neige", "Le soleil brille", "Il y a du vent"], "bonne": 2,
         "explication": "scheinen = briller. Die Sonne scheint = le soleil brille."},
    ])

_ex("c12-l01-ex02", "c12-l01", "complete", "entrainement",
    "Complétez avec la préposition correcte (nach, in, an, aus).",
    [
        {"q": "Ich fahre ___ Spanien. (pays sans article)", "bonne": ["nach"],
         "explication": "Pays sans article : nach."},
        {"q": "Wir fliegen ___ die Türkei. (pays avec article)", "bonne": ["in"],
         "explication": "die Türkei : in + accusatif."},
        {"q": "Wir gehen ___ den Strand. (mouvement)", "bonne": ["an"],
         "explication": "an den Strand : à la plage, avec mouvement."},
        {"q": "Ich komme ___ Madagaskar. (origine)", "bonne": ["aus"],
         "explication": "Origine d'un pays : aus."},
        {"q": "Sie fahren ___ die Berge. (montagne)", "bonne": ["in"],
         "explication": "in die Berge : mouvement vers la montagne."},
    ])

_ex("c12-l01-ex03", "c12-l01", "qcm", "entrainement",
    "wohin, wo ou woher ?",
    [
        {"q": "« ___ fährst du? — Nach Berlin. »",
         "choix": ["Wohin", "Wo", "Woher", "Wann"], "bonne": 0,
         "explication": "Mouvement vers : wohin."},
        {"q": "« ___ bist du? — In Berlin. »",
         "choix": ["Wohin", "Wo", "Woher", "Was"], "bonne": 1,
         "explication": "Position : wo."},
        {"q": "« ___ kommst du? — Aus Berlin. »",
         "choix": ["Wohin", "Wo", "Woher", "Wem"], "bonne": 2,
         "explication": "Origine : woher, avec aus."},
        {"q": "Quelle question appelle l'accusatif ?",
         "choix": ["Wo?", "Wohin?", "Woher?", "Wann?"], "bonne": 1,
         "explication": "wohin exprime le mouvement → accusatif."},
        {"q": "« ___ ist das Wetter heute? »",
         "choix": ["Wie", "Wohin", "Wo", "Wer"], "bonne": 0,
         "explication": "Pour la météo : Wie ist das Wetter?"},
    ])

_ex("c12-l01-ex04", "c12-l01", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "« Ich gehe mit dem Fuß. »", "bonne": False,
         "explication": "On dit zu Fuß."},
        {"q": "« Es macht kalt heute. »", "bonne": False,
         "explication": "La météo emploie sein : Es ist kalt."},
        {"q": "« Ich fahre mit dem Zug nach München. »", "bonne": True,
         "explication": "mit + datif pour le transport, nach + ville."},
        {"q": "« Ich fahre in der Schweiz. » (pour exprimer le mouvement)", "bonne": False,
         "explication": "Mouvement → in die Schweiz (accusatif)."},
        {"q": "« Die Sonne scheint. »", "bonne": True,
         "explication": "Phrase correcte : le soleil brille."},
    ])

_ex("c12-l01-ex05", "c12-l01", "appariement", "consolidation",
    "Associez le moyen de transport à sa traduction.",
    [
        {"q": "der Zug", "bonne": ["le train"],
         "explication": "der Zug, pluriel die Züge."},
        {"q": "das Flugzeug", "bonne": ["l'avion"],
         "explication": "das Flugzeug : l'avion. fliegen = voler."},
        {"q": "das Schiff", "bonne": ["le bateau"],
         "explication": "das Schiff : le bateau."},
        {"q": "das Fahrrad", "bonne": ["le vélo"],
         "explication": "das Fahrrad : le vélo. On dit Fahrrad fahren."},
        {"q": "der Fernbus", "bonne": ["le car longue distance"],
         "explication": "der Fernbus : car longue distance, très courant en Allemagne."},
    ])

_ex("c12-l01-ex06", "c12-l01", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "« Nous allons à la plage. »",
         "bonne": ["Wir gehen an den Strand.", "Wir gehen an den Strand"],
         "explication": "an den Strand : mouvement vers la plage (accusatif)."},
        {"q": "« Je pars en vacances en Italie. »",
         "bonne": ["Ich fahre in den Urlaub nach Italien.",
                   "Ich fahre nach Italien in den Urlaub.",
                   "Ich fahre in den Urlaub nach Italien",
                   "Ich fahre nach Italien in den Urlaub"],
         "explication": "in den Urlaub (accusatif) + nach Italien."},
        {"q": "« Il fait froid aujourd'hui. »",
         "bonne": ["Es ist heute kalt.", "Heute ist es kalt.", "Es ist heute kalt", "Heute ist es kalt"],
         "explication": "La météo emploie sein : Es ist kalt."},
        {"q": "« Nous prenons le train. »",
         "bonne": ["Wir fahren mit dem Zug.", "Wir fahren mit dem Zug"],
         "explication": "mit + datif : mit dem Zug."},
    ])

# --- c12-l02 : questions et man -------------------------------------------
_ex("c12-l02-ex01", "c12-l02", "qcm", "decouverte",
    "wer, wen ou wem ?",
    [
        {"q": "« ___ kommt heute? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 0,
         "explication": "Sujet → nominatif : wer."},
        {"q": "« ___ besuchst du? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 1,
         "explication": "besuchen + accusatif : wen."},
        {"q": "« ___ hilfst du? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 2,
         "explication": "helfen + datif : wem."},
        {"q": "« ___ kostet das? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 3,
         "explication": "Question sur la chose : was."},
        {"q": "« ___ gehört diese Tasche? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 2,
         "explication": "gehören + datif : wem."},
    ])

_ex("c12-l02-ex02", "c12-l02", "complete", "entrainement",
    "Complétez avec man et le verbe au présent.",
    [
        {"q": "In Spanien ___ man spät. (essen)", "bonne": ["isst"],
         "explication": "man + 3e personne du singulier : man isst."},
        {"q": "Hier ___ man gut schwimmen. (können)", "bonne": ["kann"],
         "explication": "man kann."},
        {"q": "In den Bergen ___ man wandern. (können)", "bonne": ["kann"],
         "explication": "man kann : capacité générale."},
        {"q": "___ muss das Hotel früh buchen. (on)", "bonne": ["Man"],
         "explication": "man = on, un seul n."},
        {"q": "Wie ___ man nach Berlin? (kommen)", "bonne": ["kommt"],
         "explication": "man kommt : 3e personne du singulier."},
    ])

_ex("c12-l02-ex03", "c12-l02", "correction", "entrainement",
    "Corrigez chaque phrase.",
    [
        {"q": "Wen ist das?", "bonne": ["Wer ist das?"],
         "explication": "sein appelle le nominatif : wer."},
        {"q": "Wem besuchst du?", "bonne": ["Wen besuchst du?"],
         "explication": "besuchen + accusatif : wen."},
        {"q": "Man muss man früh buchen.", "bonne": ["Man muss früh buchen."],
         "explication": "man est déjà sujet ; il ne se répète pas."},
        {"q": "Kommst du nicht? — Ja, ich komme.", "bonne": ["Kommst du nicht? — Doch, ich komme."],
         "explication": "Réponse affirmative à une question négative : doch."},
        {"q": "Wissen Sie, wo ist der Bahnhof?", "bonne": ["Wissen Sie, wo der Bahnhof ist?"],
         "explication": "Question indirecte : verbe conjugué à la fin."},
    ])

_ex("c12-l02-ex04", "c12-l02", "ordre", "entrainement",
    "Remettez les mots dans l'ordre.",
    [
        {"q": "du / wohnst / wo / denn",
         "bonne": ["Wo wohnst du denn?"],
         "explication": "Question avec denn en fin de phrase."},
        {"q": "sagen / können / Sie / mir / wann / der Zug / fährt",
         "bonne": ["Können Sie mir sagen, wann der Zug fährt?"],
         "explication": "Question indirecte : fährt à la fin."},
        {"q": "man / in / Italien / isst / spät",
         "bonne": ["In Italien isst man spät."],
         "explication": "Complément en tête → inversion : isst man."},
        {"q": "zum / komme / wie / ich / Bahnhof",
         "bonne": ["Wie komme ich zum Bahnhof?"],
         "explication": "zu + dem = zum."},
    ])

_ex("c12-l02-ex05", "c12-l02", "qcm", "consolidation",
    "Choisissez la réaction correcte.",
    [
        {"q": "« Kommst du nicht mit? » — réponse affirmative :",
         "choix": ["Ja.", "Nein.", "Doch.", "Denn."], "bonne": 2,
         "explication": "À une question négative, l'affirmation se fait avec doch."},
        {"q": "« Ist das Hotel frei? » — question indirecte :",
         "choix": ["Wissen Sie, ob das Hotel frei ist?",
                   "Wissen Sie, ist das Hotel frei?",
                   "Wissen Sie, dass das Hotel frei ist?",
                   "Wissen Sie, wo das Hotel frei ist?"],
         "bonne": 0, "explication": "ob = si (interrogatif) ; le verbe va à la fin."},
        {"q": "Que signifie « Was ist los? »",
         "choix": ["Qu'est-ce que c'est ?", "Qu'est-ce qui se passe ?",
                   "Où est-ce ?", "Combien ça coûte ?"],
         "bonne": 1, "explication": "Was ist los? = qu'est-ce qui se passe ?"},
        {"q": "« Man ___ hier nicht rauchen. »",
         "choix": ["darf", "dürfen", "darfe", "dürft"], "bonne": 0,
         "explication": "man + 3e personne du singulier : darf."},
        {"q": "« Gibt es hier ___ Restaurant? »",
         "choix": ["ein", "einen", "einem", "eines"], "bonne": 0,
         "explication": "es gibt + accusatif ; das Restaurant est neutre : ein."},
    ])

_ex("c12-l02-ex06", "c12-l02", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "« Comment aller à la gare ? »",
         "bonne": ["Wie komme ich zum Bahnhof?", "Wie komme ich zum Bahnhof"],
         "explication": "zu + dem = zum."},
        {"q": "« On mange tard en Espagne. »",
         "bonne": ["In Spanien isst man spät.", "In Spanien isst man spät"],
         "explication": "man + 3e personne ; inversion après le complément."},
        {"q": "« Qui visites-tu ? »",
         "bonne": ["Wen besuchst du?", "Wen besuchst du"],
         "explication": "besuchen + accusatif : wen."},
        {"q": "« Savez-vous si l'hôtel est libre ? »",
         "bonne": ["Wissen Sie, ob das Hotel frei ist?", "Wissen Sie, ob das Hotel frei ist"],
         "explication": "ob + verbe à la fin."},
    ])

# --- c12-l03 : temps et bilan ---------------------------------------------
_ex("c12-l03-ex01", "c12-l03", "qcm", "entrainement",
    "Choisissez la préposition de temps.",
    [
        {"q": "« ___ Montag fahre ich los. »",
         "choix": ["Am", "Im", "Um", "An"], "bonne": 0,
         "explication": "Jour : am Montag."},
        {"q": "« ___ Juli ist es warm. »",
         "choix": ["Am", "Im", "Um", "In"], "bonne": 1,
         "explication": "Mois : im Juli."},
        {"q": "« Der Zug fährt ___ acht Uhr. »",
         "choix": ["am", "im", "um", "in"], "bonne": 2,
         "explication": "Heure : um acht Uhr."},
        {"q": "« ___ einer Woche war ich in Rom. » (il y a)",
         "choix": ["In", "Vor", "Seit", "Nach"], "bonne": 1,
         "explication": "vor + datif = il y a."},
        {"q": "« ___ einem Jahr lerne ich Deutsch. » (depuis)",
         "choix": ["Vor", "In", "Seit", "Ab"], "bonne": 2,
         "explication": "seit + datif = depuis."},
    ])

_ex("c12-l03-ex02", "c12-l03", "complete", "entrainement",
    "Complétez au préterit.",
    [
        {"q": "Das Wetter ___ fantastisch. (sein)", "bonne": ["war"],
         "explication": "Préterit de sein : war."},
        {"q": "Das Hotel ___ einen Balkon. (haben)", "bonne": ["hatte"],
         "explication": "Préterit de haben : hatte."},
        {"q": "Es ___ viele Touristen. (es gibt)", "bonne": ["gab"],
         "explication": "Préterit de es gibt : es gab."},
        {"q": "Wir ___ zwei Wochen in Italien. (sein)", "bonne": ["waren"],
         "explication": "wir waren."},
        {"q": "Die Reise ___ zu kurz. (sein)", "bonne": ["war"],
         "explication": "war : 3e personne du singulier."},
    ])

_ex("c12-l03-ex03", "c12-l03", "correction", "entrainement",
    "Corrigez chaque phrase.",
    [
        {"q": "Am Montag ich fahre los.", "bonne": ["Am Montag fahre ich los."],
         "explication": "Inversion : complément en tête, verbe en deuxième position."},
        {"q": "Ich habe in Rom gewesen.", "bonne": ["Ich bin in Rom gewesen."],
         "explication": "sein prend l'auxiliaire sein : ich bin gewesen."},
        {"q": "Es hat viele Touristen gegeben.", "bonne": ["Es gab viele Touristen."],
         "explication": "Dans un récit au passé, on emploie es gab."},
        {"q": "Von Montag bis Freitag ich arbeite.", "bonne": ["Von Montag bis Freitag arbeite ich."],
         "explication": "von … bis forme un complément en tête : inversion."},
    ])

_ex("c12-l03-ex04", "c12-l03", "ordre", "consolidation",
    "Remettez dans l'ordre du récit.",
    [
        {"q": "am Strand / wir / gewesen / sind",
         "bonne": ["Wir sind am Strand gewesen."],
         "explication": "Parenthèse verbale : sind … gewesen."},
        {"q": "hat / es / geregnet / ersten Tag / am",
         "bonne": ["Am ersten Tag hat es geregnet."],
         "explication": "Complément en tête → inversion : hat es."},
        {"q": "viel / wir / geschwommen / sind",
         "bonne": ["Wir sind viel geschwommen."],
         "explication": "schwimmen : mouvement → sein."},
        {"q": "gab / es / Touristen / viele",
         "bonne": ["Es gab viele Touristen."],
         "explication": "es gab + accusatif pluriel."},
    ])

_ex("c12-l03-ex05", "c12-l03", "dictee", "consolidation",
    "Écrivez les phrases (dictée).",
    [
        {"q": "Écrivez : « Le temps était fantastique. »",
         "bonne": ["Das Wetter war fantastisch.", "Das Wetter war fantastisch"],
         "explication": "Préterit de sein : war."},
        {"q": "Écrivez : « Il y avait beaucoup de touristes. »",
         "bonne": ["Es gab viele Touristen.", "Es gab viele Touristen"],
         "explication": "es gab + viele Touristen (pluriel)."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c12-exam", "c12", "evaluation", "consolidation",
    "Évaluation — chapitre 12 : Ab in den Urlaub!",
    [
        {"q": "« Je vais en Italie » :",
         "choix": ["nach Italien", "in Italien", "zu Italien", "auf Italien"], "bonne": 0,
         "explication": "Pays sans article : nach."},
        {"q": "« Je vais en Turquie » :",
         "choix": ["nach Türkei", "in die Türkei", "in der Türkei", "zu der Türkei"], "bonne": 1,
         "explication": "die Türkei : in + accusatif."},
        {"q": "« à pied » :",
         "choix": ["mit dem Fuß", "zu Fuß", "per Fuß", "auf Fuß"], "bonne": 1,
         "explication": "zu Fuß, sans mit."},
        {"q": "Quelle question appelle l'accusatif ?",
         "choix": ["Wo?", "Wohin?", "Woher?", "Wann?"], "bonne": 1,
         "explication": "wohin : mouvement → accusatif."},
        {"q": "« ___ besuchst du? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 1,
         "explication": "besuchen + accusatif : wen."},
        {"q": "« ___ hilfst du? »",
         "choix": ["Wer", "Wen", "Wem", "Was"], "bonne": 2,
         "explication": "helfen + datif : wem."},
        {"q": "« In Spanien ___ man spät. » (essen)",
         "choix": ["esse", "isst", "essen", "esst"], "bonne": 1,
         "explication": "man + 3e personne du singulier : isst."},
        {"q": "Réponse affirmative à « Kommst du nicht? » :",
         "choix": ["Ja.", "Nein.", "Doch.", "Denn."], "bonne": 2,
         "explication": "doch contredit une négation."},
        {"q": "« ___ einer Woche war ich in Rom. » (il y a)",
         "choix": ["In", "Vor", "Seit", "Ab"], "bonne": 1,
         "explication": "vor + datif = il y a."},
        {"q": "« ___ Juli ist es warm. »",
         "choix": ["Am", "Im", "Um", "In"], "bonne": 1,
         "explication": "Mois : im Juli."},
        {"q": "Le préterit de « es gibt » :",
         "choix": ["es gab", "es gebte", "es gibtete", "es hat gegeben"], "bonne": 0,
         "explication": "es gab = il y avait."},
        {"q": "Traduisez : « Comment aller à la gare ? »",
         "bonne": ["Wie komme ich zum Bahnhof?", "Wie komme ich zum Bahnhof"],
         "explication": "zu + dem = zum."},
    ])


MODULE = [{
    "cle": "c12",
    "numero": 12,
    "genre": "chapitre",
    "titre_de": "Ab in den Urlaub!",
    "titre_fr": "En vacances !",
    "resume_fr": ("Parler des vacances, des destinations et du temps, poser des "
                  "questions (wer, wen, wem, was), employer man, situer dans le "
                  "temps et faire le bilan d'un voyage."),
    "objectifs": [
        "Nommer les types de vacances et les destinations.",
        "Employer les moyens de transport avec mit + datif.",
        "Décrire la météo.",
        "Distinguer wer, wen, wem et was.",
        "Situer une action dans le temps au datif.",
    ],
    "grammaire": ("man (pronom indéfini)\n"
                  "denn (nuance de question)\n"
                  "Wer? Wen? Wem? Was?\n"
                  "Prépositions de temps + datif\n"
                  "Questions indirectes avec ob\n"
                  "Perfekt et Präteritum dans le récit"),
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
