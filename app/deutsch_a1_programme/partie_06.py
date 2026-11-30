# -*- coding: utf-8 -*-
"""Programme A1 complet — partie 6 sur 7 (fin des thèmes A1.2)."""

LECONS = [

    # =====================================================================
    # A1.2 — THÈME 7 : les moyens de transport
    # =====================================================================
    {
        "cle": "a1-42", "niveau": "A1", "ordre": 42, "minutes": 21,
        "titre": "Les moyens de transport",
        "objectif": ("Nommer les transports, acheter un billet et comprendre "
                     "les annonces d'une gare ou d'un aéroport."),
        "explication": (
            "Les transports s'emploient avec « mit » + datif : mit dem Bus, mit "
            "dem Zug, mit dem Fahrrad. Pour aller à pied, on dit « zu Fuß ». "
            "Les annonces reprennent toujours trois éléments : la destination, "
            "la voie et l'heure."
        ),
        "cours": [
            {"titre": "1. Les moyens de transport",
             "tableau": {
                 "entetes": ["Moyen", "Avec « mit » (datif)", "Exemple"],
                 "lignes": [
                     ["der Bus", "mit dem Bus", "Ich fahre mit dem Bus zur Arbeit."],
                     ["der Zug", "mit dem Zug", "Wir fahren mit dem Zug nach Hamburg."],
                     ["die U-Bahn", "mit der U-Bahn", "Sie kommt mit der U-Bahn."],
                     ["das Fahrrad", "mit dem Fahrrad", "Ich fahre mit dem Fahrrad."],
                     ["das Auto", "mit dem Auto", "Er fährt mit dem Auto."],
                     ["à pied", "zu Fuß", "Ich gehe zu Fuß."],
                 ]},
             "paragraphes": [
                 "Les transports publics : der Bus, der Zug (le train), die "
                 "U-Bahn (le métro), die S-Bahn (le RER), die Straßenbahn (le "
                 "tram), das Taxi. Les transports individuels : das Auto, das "
                 "Fahrrad (le vélo), das Motorrad.",
                 "La formule est toujours « mit » + datif : mit dem Bus, mit der "
                 "U-Bahn (die U-Bahn → mit der), mit dem Fahrrad, mit dem Auto. "
                 "Pour l'avion : « mit dem Flugzeug » ou « fliegen ».",
                 "À pied : « zu Fuß gehen ». C'est une expression figée : « Ich "
                 "gehe zu Fuß zur Arbeit ».",
             ]},
            {"titre": "2. Acheter un billet",
             "paragraphes": [
                 "À la gare : « Eine Fahrkarte nach München, bitte » (un billet "
                 "pour Munich, s'il vous plaît), « Einmal nach Hamburg, bitte » "
                 "(un aller pour Hambourg, s'il vous plaît). « Einfach » = "
                 "aller simple, « hin und zurück » = aller-retour.",
                 "Les questions du guichetier : « Einfach oder hin und zurück? » "
                 "« Erste oder zweite Klasse? » « Mit welchem Zug? ». On répond : "
                 "« Zweite Klasse, bitte », « Mit dem IC um zehn Uhr ».",
                 "Le vocabulaire clé : der Bahnsteig (le quai), das Gleis (la "
                 "voie), die Abfahrt (le départ), die Ankunft (l'arrivée), der "
                 "Anschluss (la correspondance), die Verspätung (le retard).",
             ]},
            {"titre": "3. Comprendre les annonces",
             "paragraphes": [
                 "Une annonce type : « Der Zug nach Berlin fährt von Gleis drei "
                 "ab. Abfahrt zehn Uhr fünfzehn. » (Le train pour Berlin part de "
                 "la voie 3. Départ 10 h 15.)",
                 "En cas de retard : « Der Zug hat zwanzig Minuten Verspätung » "
                 "(le train a vingt minutes de retard). En cas de "
                 "correspondance : « Umsteigen in Frankfurt » (changement à "
                 "Francfort).",
                 "Dans les transports : « Ist dieser Platz frei? » (cette place "
                 "est-elle libre ?), « Wo muss ich umsteigen? » (où dois-je "
                 "changer ?), « Wie viele Stationen sind es? » (combien y a-t-il "
                 "d'arrêts ?).",
             ]},
            {"titre": "4. Exemples commentés",
            "exemples": [
                 ["Ich fahre mit dem Bus zur Arbeit.",
                  "Je vais au travail en bus.", "mit + datif"],
                 ["Wir nehmen den Zug nach Hamburg.",
                  "Nous prenons le train pour Hambourg.", "nehmen + accusatif"],
                 ["Der Zug hat fünfzehn Minuten Verspätung.",
                  "Le train a quinze minutes de retard.", "retard"],
                 ["Wo muss ich umsteigen?",
                  "Où dois-je changer ?", "correspondance"],
                 ["Eine Fahrkarte nach Köln, bitte.",
                  "Un billet pour Cologne, s'il vous plaît.", "achat de billet"],
                 ["Der Bus hält an der nächsten Haltestelle.",
                  "Le bus s'arrête au prochain arrêt.", "arrêt"],
                 ["Ich gehe zu Fuß, es ist nicht weit.",
                  "J'y vais à pied, ce n'est pas loin.", "zu Fuß"],
                 ["Das Flugzeug landet um achtzehn Uhr.",
                  "L'avion atterrit à dix-huit heures.", "avion"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« mit dem Bus » (datif) et non « mit den Bus ».",
                 "« die U-Bahn » donne « mit der U-Bahn » : le genre change l'article.",
                 "« umsteigen » est séparable : « Ich steige in Frankfurt um ».",
                 "« Gleis » (voie) et « Bahnsteig » (quai) s'emploient ensemble dans les annonces.",
                 "« Ich fahre Auto » peut se dire, mais « mit dem Auto » est la forme standard.",
             ]},
        ],
        "vocabulaire": [
            ("der Bus", "le bus", "dèr bous"),
            ("der Zug", "le train", "dèr tsoug"),
            ("die U-Bahn", "le métro", "di u-ban"),
            ("die Straßenbahn", "le tram", "di chtrassènban"),
            ("das Auto", "la voiture", "dass aouto"),
            ("das Fahrrad", "le vélo", "dass farrad"),
            ("das Flugzeug", "l'avion", "dass flouktsaïk"),
            ("der Bahnhof", "la gare", "dèr banhof"),
            ("der Bahnsteig", "le quai", "dèr banchtaïk"),
            ("das Gleis", "la voie", "dass glaïs"),
            ("die Fahrkarte", "le billet", "di farkartè"),
            ("umsteigen", "changer (de train)", "oumchtaïguèn"),
            ("die Verspätung", "le retard", "di fèrchpétoung"),
            ("die Abfahrt", "le départ", "di apfart"),
            ("die Ankunft", "l'arrivée", "di ankounft"),
            ("zu Fuß", "à pied", "tsou fouss"),
        ],
        "phrases": [
            ("Ich fahre mit dem Zug nach Berlin.",
             "Je vais à Berlin en train.", "ikh farè mit dém tsoug nakh bèrlin"),
            ("Eine Fahrkarte nach München, bitte.",
             "Un billet pour Munich, s'il vous plaît.", "aïnè farkartè nakh munshen, bitè"),
            ("Wann fährt der nächste Zug?",
             "Quand part le prochain train ?", "van fèrt dèr nèkhstè tsoug"),
            ("Der Zug hat Verspätung.",
             "Le train a du retard.", "dèr tsoug hat fèrchpétoung"),
            ("Ich muss in Frankfurt umsteigen.",
             "Je dois changer à Francfort.", "ikh mous in frankfourd oumchtaïguèn"),
            ("Ist dieser Platz frei?",
             "Cette place est-elle libre ?", "ist dizèr plats fraï"),
            ("Ich gehe zu Fuß zur Schule.",
             "Je vais à l'école à pied.", "ikh guéè tsou fouss tsour choulè"),
            ("Das Flugzeug landet pünktlich.",
             "L'avion atterrit à l'heure.", "dass flouktsaïk landet pounktlikh"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich fahre mit ___ Bus. » (le)",
             "reponses": ["dem"], "explication": "mit + datif : mit dem Bus."},
            {"type": "qcm", "question": "Quel article avec « U-Bahn » après « mit » ?",
             "choix": ["mit dem U-Bahn", "mit der U-Bahn", "mit den U-Bahn"],
             "bonne": 1, "explication": "die U-Bahn → mit der U-Bahn."},
            {"type": "traduction", "question": "Traduis en allemand : « Je vais en train. »",
             "reponses": ["Ich fahre mit dem Zug"],
             "explication": "mit dem Zug."},
            {"type": "qcm", "question": "Que signifie « die Verspätung » ?",
             "choix": ["le départ", "le retard", "l'arrivée"],
             "bonne": 1, "explication": "Verspätung = retard."},
            {"type": "complete", "question": "Complète : « Ich steige in Köln ___. » (changer)",
             "reponses": ["um"], "explication": "umsteigen : Ich steige … um."},
            {"type": "traduction", "question": "Traduis en allemand : « Où dois-je changer ? »",
             "reponses": ["Wo muss ich umsteigen"],
             "explication": "müssen + infinitif en fin de phrase."},
            {"type": "qcm", "question": "Comment dit-on « en bus » ?",
             "choix": ["mit dem Bus", "mit der Bus", "mit den Bus"],
             "bonne": 0, "explication": "der Bus → mit dem Bus (datif)."},
            {"type": "complete", "question": "Complète : « Der Zug fährt von ___ drei ab. » (voie)",
             "reponses": ["Gleis"], "explication": "von Gleis drei = de la voie 3."},
            {"type": "traduction", "question": "Traduis en allemand : « un billet pour Berlin »",
             "reponses": ["eine Fahrkarte nach Berlin"],
             "explication": "nach + ville."},
            {"type": "qcm", "question": "Quel mot signifie « le quai » ?",
             "choix": ["der Bahnsteig", "der Bahnhof", "die Abfahrt"],
             "bonne": 0, "explication": "Bahnsteig = quai."},
            {"type": "complete", "question": "Complète : « Das Flugzeug ___ um acht Uhr. » (atterrit)",
             "reponses": ["landet"], "explication": "landen = atterrir."},
            {"type": "traduction", "question": "Traduis en allemand : « Cette place est-elle libre ? »",
             "reponses": ["Ist dieser Platz frei"],
             "explication": "frei = libre."},
        ],
    },

    # =====================================================================
    # A1.2 — THÈME 8 : la vie et l'ameublement de la maison
    # =====================================================================
    {
        "cle": "a1-43", "niveau": "A1", "ordre": 43, "minutes": 22,
        "titre": "La vie et l'ameublement de la maison",
        "objectif": ("Décrire son logement, nommer les meubles et les pièces, "
                     "indiquer où se trouve chaque chose."),
        "explication": (
            "Le logement se décrit pièce par pièce (die Küche, das Wohnzimmer, "
            "das Schlafzimmer) et meuble par meuble (der Tisch, das Sofa, der "
            "Schrank). Les prépositions de lieu reviennent ici en permanence."
        ),
        "cours": [
            {"titre": "1. Les pièces du logement",
             "paragraphes": [
                 "Les pièces : das Wohnzimmer (le salon), das Schlafzimmer (la "
                 "chambre), die Küche (la cuisine), das Badezimmer (la salle de "
                 "bain), das Kinderzimmer (la chambre d'enfant), der Flur (le "
                 "couloir), der Balkon (le balcon), der Keller (la cave), der "
                 "Garten (le jardin).",
                 "Les types de logement : die Wohnung (l'appartement), das Haus "
                 "(la maison), das Zimmer (la chambre), die WG (la colocation, "
                 "Wohngemeinschaft). « Ich wohne in einer WG » = je vis en "
                 "colocation.",
                 "Annoncer : « Die Wohnung hat drei Zimmer, eine Küche und ein "
                 "Bad » (l'appartement a trois pièces, une cuisine et une salle "
                 "de bain). C'est la formulation des annonces immobilières.",
             ]},
            {"titre": "2. Les meubles et les objets",
             "tableau": {
                 "entetes": ["Pièce", "Meubles typiques", "Exemple"],
                 "lignes": [
                     ["das Wohnzimmer", "das Sofa, der Tisch, das Regal", "Im Wohnzimmer steht ein Sofa."],
                     ["die Küche", "der Kühlschrank, der Herd, der Schrank", "Die Küche ist klein, aber praktisch."],
                     ["das Schlafzimmer", "das Bett, der Schrank, die Lampe", "Im Schlafzimmer gibt es ein Bett."],
                     ["das Badezimmer", "die Dusche, das Waschbecken, der Spiegel", "Das Badezimmer hat eine Dusche."],
                     ["der Flur", "die Tür, der Schuhschrank", "Im Flur steht ein Schuhschrank."],
                     ["der Balkon", "der Stuhl, der Blumentopf", "Auf dem Balkon stehen zwei Stühle."],
                 ]},
             "paragraphes": [
                 "Le mobilier : der Tisch (la table), der Stuhl (la chaise), das "
                 "Sofa, das Bett (le lit), der Schrank (l'armoire), das Regal "
                 "(l'étagère), die Lampe, der Teppich (le tapis).",
                 "La cuisine : der Kühlschrank (le réfrigérateur), der Herd (la "
                 "cuisinière), die Spüle (l'évier), der Ofen (le four), die "
                 "Mikrowelle.",
                 "La salle de bain : die Dusche (la douche), die Badewanne (la "
                 "baignoire), das Waschbecken (le lavabo), der Spiegel (le "
                 "miroir), die Waschmaschine (le lave-linge).",
             ]},
            {"titre": "3. Situer les objets",
             "paragraphes": [
                 "On emploie les prépositions de lieu avec le datif : « Der "
                 "Tisch steht in der Küche », « Das Bild hängt an der Wand » "
                 "(le tableau est accroché au mur), « Die Katze liegt auf dem "
                 "Sofa ».",
                 "Les verbes de position : stehen (être debout), liegen (être "
                 "allongé), hängen (être suspendu), sitzen (être assis). En "
                 "allemand, la position de l'objet détermine le verbe : un "
                 "tableau « hängt », un livre « liegt », une bouteille "
                 "« steht ».",
                 "Pour décrire : « In meinem Zimmer gibt es ein Bett, einen "
                 "Schrank und einen Schreibtisch » (dans ma chambre il y a un "
                 "lit, une armoire et un bureau). « Es gibt » + accusatif.",
             ]},
            {"titre": "4. Exemples commentés",
            "exemples": [
                 ["Ich wohne in einer kleinen Wohnung.",
                  "J'habite dans un petit appartement.", "in + datif"],
                 ["Die Küche ist neben dem Wohnzimmer.",
                  "La cuisine est à côté du salon.", "neben + datif"],
                 ["Das Sofa steht im Wohnzimmer.",
                  "Le canapé est dans le salon.", "stehen"],
                 ["In meinem Zimmer gibt es ein Bett und einen Tisch.",
                  "Dans ma chambre, il y a un lit et une table.", "es gibt + accusatif"],
                 ["Der Schrank ist zu groß für das Zimmer.",
                  "L'armoire est trop grande pour la chambre.", "description"],
                 ["Wir suchen eine Wohnung mit zwei Zimmern.",
                  "Nous cherchons un appartement de deux pièces.", "recherche"],
                 ["Die Miete ist nicht teuer.",
                  "Le loyer n'est pas cher.", "vocabulaire du logement"],
                 ["Ich putze das Badezimmer am Samstag.",
                  "Je nettoie la salle de bain le samedi.", "tâche ménagère"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« das Zimmer » peut désigner une pièce ou une chambre : le contexte décide.",
                 "stehen / liegen / hängen : le verbe dépend de la position réelle de l'objet.",
                 "« es gibt » + accusatif : es gibt einen Tisch (pas « ein Tisch »).",
                 "« die Miete » (le loyer) et « die Möbel » (les meubles, pluriel).",
                 "« im Wohnzimmer » (contraction de in dem) est obligatoire à l'oral.",
             ]},
        ],
        "vocabulaire": [
            ("die Wohnung", "l'appartement", "di vonoung"),
            ("das Haus", "la maison", "dass haous"),
            ("das Zimmer", "la pièce, la chambre", "dass tsimèr"),
            ("die Küche", "la cuisine", "di kukhè"),
            ("das Wohnzimmer", "le salon", "dass von-tsimèr"),
            ("das Schlafzimmer", "la chambre à coucher", "dass chlaftsimèr"),
            ("das Badezimmer", "la salle de bain", "dass badètsimèr"),
            ("der Schrank", "l'armoire", "dèr chrank"),
            ("das Sofa", "le canapé", "dass zofa"),
            ("der Teppich", "le tapis", "dèr tèpikh"),
            ("die Lampe", "la lampe", "di lampè"),
            ("der Kühlschrank", "le réfrigérateur", "dèr koulchrank"),
            ("die Miete", "le loyer", "di mitè"),
            ("die Möbel", "les meubles", "di meubèl"),
            ("umziehen", "déménager", "oumtsièn"),
            ("gemütlich", "confortable, douillet", "guèmutlikh"),
        ],
        "phrases": [
            ("Ich wohne in einer Wohnung im dritten Stock.",
             "J'habite un appartement au troisième étage.", "ikh vonè in aïnèr vonoung im dritèn chtok"),
            ("Das Wohnzimmer ist groß und hell.",
             "Le salon est grand et lumineux.", "dass von-tsimèr ist gros ount hèl"),
            ("Der Tisch steht in der Küche.",
             "La table est dans la cuisine.", "dèr tich chtéè in dèr kukhè"),
            ("In meinem Zimmer gibt es ein Bett.",
             "Dans ma chambre, il y a un lit.", "in maïnem tsimèr guip ès aïn bèt"),
            ("Wir suchen eine größere Wohnung.",
             "Nous cherchons un appartement plus grand.", "vir zoukhèn aïnè greussèrè vonoung"),
            ("Die Möbel sind neu.",
             "Les meubles sont neufs.", "di meubèl zint noï"),
            ("Ich putze jeden Samstag die Küche.",
             "Je nettoie la cuisine chaque samedi.", "ikh poutsè yédèn zamtak di kukhè"),
            ("Meine Wohnung ist sehr gemütlich.",
             "Mon appartement est très confortable.", "maïnè vonoung ist zér guèmutlikh"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Das Sofa ___ im Wohnzimmer. » (se trouve, debout)",
             "reponses": ["steht"], "explication": "stehen pour un objet posé au sol."},
            {"type": "qcm", "question": "Que signifie « der Kühlschrank » ?",
             "choix": ["l'armoire", "le réfrigérateur", "le four"],
             "bonne": 1, "explication": "kühl = froid, Schrank = armoire."},
            {"type": "traduction", "question": "Traduis en allemand : « J'habite dans un appartement. »",
             "reponses": ["Ich wohne in einer Wohnung"],
             "explication": "in + datif : einer Wohnung."},
            {"type": "qcm", "question": "Quelle pièce est la salle de bain ?",
             "choix": ["das Schlafzimmer", "das Badezimmer", "das Wohnzimmer"],
             "bonne": 1, "explication": "Bad = bain."},
            {"type": "complete", "question": "Complète : « In meinem Zimmer ___ es ein Bett. » (il y a)",
             "reponses": ["gibt"], "explication": "es gibt = il y a."},
            {"type": "traduction", "question": "Traduis en allemand : « La table est dans la cuisine. »",
             "reponses": ["Der Tisch steht in der Küche", "Der Tisch ist in der Küche"],
             "explication": "in + datif : in der Küche."},
            {"type": "qcm", "question": "Que signifie « gemütlich » ?",
             "choix": ["bruyant", "confortable", "vide"],
             "bonne": 1, "explication": "gemütlich = douillet, agréable."},
            {"type": "complete", "question": "Complète : « Die Miete ist zu ___. » (chère)",
             "reponses": ["teuer"], "explication": "teuer = cher."},
            {"type": "traduction", "question": "Traduis en allemand : « Nous cherchons un appartement. »",
             "reponses": ["Wir suchen eine Wohnung"],
             "explication": "suchen + accusatif."},
            {"type": "qcm", "question": "Quel verbe pour un tableau accroché au mur ?",
             "choix": ["stehen", "liegen", "hängen"],
             "bonne": 2, "explication": "hängen = être suspendu."},
            {"type": "complete", "question": "Complète : « Ich ___ die Küche am Samstag. » (nettoie)",
             "reponses": ["putze"], "explication": "putzen = nettoyer."},
            {"type": "traduction", "question": "Traduis en allemand : « Les meubles sont neufs. »",
             "reponses": ["Die Möbel sind neu"],
             "explication": "Möbel (pluriel) + sind."},
        ],
    },

    # =====================================================================
    # A1.2 — THÈME 9 : la santé
    # =====================================================================
    {
        "cle": "a1-44", "niveau": "A1", "ordre": 44, "minutes": 22,
        "titre": "La santé : chez le médecin",
        "objectif": ("Décrire un symptôme, prendre rendez-vous chez le médecin "
                     "et comprendre une ordonnance simple."),
        "explication": (
            "Chez le médecin, trois phrases dominent : « Ich fühle mich "
            "nicht gut », « Ich habe Kopfschmerzen » et « Ich brauche ein "
            "Rezept ». Les douleurs se disent avec « Schmerzen » ou « tut weh »."
        ),
        "cours": [
            {"titre": "1. Décrire un symptôme",
             "tableau": {
                 "entetes": ["Question", "Réponse", "Remarque"],
                 "lignes": [
                     ["Was fehlt Ihnen?", "Ich habe Kopfschmerzen.", "fehlen = manquer (impersonnel)"],
                     ["Haben Sie Fieber?", "Ja, ich habe 38 Grad Fieber.", "das Fieber"],
                     ["Tut es hier weh?", "Ja, es tut weh.", "weh tun = faire mal"],
                     ["Seit wann?", "Seit zwei Tagen.", "seit + datif pour la durée"],
                     ["Husten Sie?", "Ja, ich huste viel.", "der Husten / husten"],
                     ["Sind Sie müde?", "Ja, ich bin sehr müde.", "müde = fatigué"],
                 ]},
             "paragraphes": [
                 "Les douleurs : Kopfschmerzen (mal de tête), Bauchschmerzen "
                 "(mal au ventre), Halsschmerzen (mal à la gorge), "
                 "Zahnschmerzen (mal aux dents), Rückenschmerzen (mal au dos). "
                 "Le mot « Schmerzen » est toujours au pluriel.",
                 "La structure « … tut weh » : « Mein Kopf tut weh » (ma tête me "
                 "fait mal), « Mein Hals tut weh ». Le sujet est la partie du "
                 "corps, pas la personne.",
                 "Autres symptômes : Ich habe Fieber (j'ai de la fièvre), ich "
                 "habe Husten (je tousse), ich bin erkältet (je suis enrhumé), "
                 "mir ist schlecht (j'ai la nausée), mir ist schwindelig (j'ai "
                 "le vertige).",
             ]},
            {"titre": "2. Prendre rendez-vous et consulter",
             "paragraphes": [
                 "Au téléphone : « Ich möchte einen Termin bei Dr. Weber » (je "
                 "voudrais un rendez-vous chez le Dr Weber), « Ich bin krank » "
                 "(je suis malade), « Es ist dringend » (c'est urgent).",
                 "Chez le médecin, il pose des questions : « Was fehlt Ihnen? » "
                 "(qu'avez-vous ?), « Seit wann? » (depuis quand ?), « Haben Sie "
                 "Fieber? » (avez-vous de la fièvre ?). On répond : « Seit zwei "
                 "Tagen » (depuis deux jours).",
                 "Le médecin conclut : « Sie haben eine Erkältung » (vous avez "
                 "un rhume), « Sie brauchen Antibiotika » (vous avez besoin "
                 "d'antibiotiques), « Bleiben Sie im Bett » (restez au lit).",
             ]},
            {"titre": "3. À la pharmacie",
             "paragraphes": [
                 "La pharmacie se reconnaît à sa croix rouge : die Apotheke. On "
                 "y va avec l'ordonnance (das Rezept) ou pour un conseil : « "
                 "Haben Sie etwas gegen Kopfschmerzen? » (avez-vous quelque "
                 "chose contre le mal de tête ?).",
                 "Le pharmacien demande : « Haben Sie ein Rezept? ». On répond : "
                 "« Ja, hier bitte » ou « Nein, ich brauche etwas ohne Rezept » "
                 "(non, j'ai besoin de quelque chose sans ordonnance).",
                 "Les formes : die Tabletten (les comprimés), der Sirup (le "
                 "sirop), die Salbe (la pommade), die Tropfen (les gouttes). La "
                 "posologie : « dreimal täglich nach dem Essen » (trois fois par "
                 "jour après le repas).",
             ]},
            {"titre": "4. Exemples commentés",
            "exemples": [
                 ["Ich fühle mich nicht gut.",
                  "Je ne me sens pas bien.", "sich fühlen"],
                 ["Ich habe starke Kopfschmerzen.",
                  "J'ai un fort mal de tête.", "Schmerzen au pluriel"],
                 ["Mein Bauch tut weh.",
                  "J'ai mal au ventre.", "weh tun"],
                 ["Ich möchte einen Termin beim Arzt.",
                  "Je voudrais un rendez-vous chez le médecin.", "beim = bei dem"],
                 ["Seit wann haben Sie Fieber?",
                  "Depuis quand avez-vous de la fièvre ?", "question du médecin"],
                 ["Nehmen Sie diese Tabletten zweimal täglich.",
                  "Prenez ces comprimés deux fois par jour.", "ordonnance"],
                 ["Ich bin erkältet und habe Husten.",
                  "Je suis enrhumé et je tousse.", "rhume"],
                 ["Gute Besserung!",
                  "Bon rétablissement !", "formule de politesse"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« der Arzt » (le médecin) devient « beim Arzt » chez le médecin.",
                 "« Schmerzen » est toujours au pluriel : Kopfschmerzen, keine Kopfschmerzen.",
                 "« weh tun » : le sujet est la partie du corps, le datif la personne (Mir tut der Kopf weh).",
                 "« die Apotheke » (pharmacie) et « die Drogerie » (droguerie) ne sont pas équivalentes.",
                 "« Gute Besserung » est la formule standard pour souhaiter un rétablissement.",
             ]},
        ],
        "vocabulaire": [
            ("der Arzt", "le médecin", "dèr artst"),
            ("die Ärztin", "la médecin", "di èrtstin"),
            ("das Krankenhaus", "l'hôpital", "dass krankènhaous"),
            ("die Apotheke", "la pharmacie", "di apotékè"),
            ("die Schmerzen", "les douleurs", "di chmèrtsèn"),
            ("das Fieber", "la fièvre", "dass fibèr"),
            ("der Husten", "la toux", "dèr houchtèn"),
            ("erkältet", "enrhumé", "èrkèltèt"),
            ("das Rezept", "l'ordonnance", "dass rètsèpt"),
            ("die Tablette", "le comprimé", "di tablètè"),
            ("der Termin", "le rendez-vous", "dèr tèrmin"),
            ("krank", "malade", "krank"),
            ("gesund", "en bonne santé", "guèzount"),
            ("weh tun", "faire mal", "vé toun"),
            ("sich fühlen", "se sentir", "zikh fulèn"),
            ("Gute Besserung!", "Bon rétablissement !", "goutè bèssèroung"),
        ],
        "phrases": [
            ("Ich fühle mich nicht gut.",
             "Je ne me sens pas bien.", "ikh fulè mikh nikht gout"),
            ("Ich habe Kopfschmerzen.",
             "J'ai mal à la tête.", "ikh habè kopfchmèrtsèn"),
            ("Ich möchte einen Termin beim Arzt.",
             "Je voudrais un rendez-vous chez le médecin.", "ikh meukhtè aïnen tèrmin baïm artst"),
            ("Seit wann haben Sie diese Schmerzen?",
             "Depuis quand avez-vous ces douleurs ?", "zaït van habèn zi dizè chmèrtsèn"),
            ("Ich brauche ein Rezept.",
             "J'ai besoin d'une ordonnance.", "ikh braoukhè aïn rètsèpt"),
            ("Nehmen Sie die Tabletten nach dem Essen.",
             "Prenez les comprimés après le repas.", "némèn zi di tablètèn nakh dém èssèn"),
            ("Ich bin krank, ich kann nicht kommen.",
             "Je suis malade, je ne peux pas venir.", "ikh bin krank, ikh kan nikht komèn"),
            ("Gute Besserung!", "Bon rétablissement !", "goutè bèssèroung"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich habe ___. » (mal à la tête)",
             "reponses": ["Kopfschmerzen"], "explication": "Kopf + Schmerzen = mal de tête."},
            {"type": "qcm", "question": "Que signifie « die Apotheke » ?",
             "choix": ["l'hôpital", "la pharmacie", "le cabinet médical"],
             "bonne": 1, "explication": "Apotheke = pharmacie."},
            {"type": "traduction", "question": "Traduis en allemand : « Je suis malade. »",
             "reponses": ["Ich bin krank"],
             "explication": "krank = malade."},
            {"type": "complete", "question": "Complète : « Mein Kopf ___ weh. » (fait)",
             "reponses": ["tut"], "explication": "weh tun : er/sie/es tut weh."},
            {"type": "qcm", "question": "Quel mot désigne l'ordonnance ?",
             "choix": ["das Rezept", "die Tablette", "der Termin"],
             "bonne": 0, "explication": "Rezept = ordonnance (aussi : recette)."},
            {"type": "traduction", "question": "Traduis en allemand : « Je voudrais un rendez-vous chez le médecin. »",
             "reponses": ["Ich möchte einen Termin beim Arzt", "Ich moechte einen Termin beim Arzt"],
             "explication": "beim Arzt = chez le médecin."},
            {"type": "complete", "question": "Complète : « Seit ___ Tagen bin ich krank. » (deux)",
             "reponses": ["zwei"], "explication": "seit zwei Tagen = depuis deux jours."},
            {"type": "qcm", "question": "Quelle formule pour souhaiter un rétablissement ?",
             "choix": ["Viel Glück!", "Gute Besserung!", "Guten Appetit!"],
             "bonne": 1, "explication": "Gute Besserung = bon rétablissement."},
            {"type": "traduction", "question": "Traduis en allemand : « J'ai de la fièvre. »",
             "reponses": ["Ich habe Fieber"],
             "explication": "Fieber haben = avoir de la fièvre."},
            {"type": "complete", "question": "Complète : « Nehmen Sie die Tabletten ___ dem Essen. » (après)",
             "reponses": ["nach"], "explication": "nach dem Essen = après le repas."},
            {"type": "qcm", "question": "Quel mot exprime « enrhumé » ?",
             "choix": ["erkältet", "gesund", "müde"],
             "bonne": 0, "explication": "erkältet = enrhumé."},
            {"type": "traduction", "question": "Traduis en allemand : « Je ne me sens pas bien. »",
             "reponses": ["Ich fühle mich nicht gut", "Ich fuehle mich nicht gut"],
             "explication": "sich fühlen : ich fühle mich."},
        ],
    },

    # =====================================================================
    # A1.2 — THÈME 10 : les excuses et la politesse
    # =====================================================================
    {
        "cle": "a1-45", "niveau": "A1", "ordre": 45, "minutes": 21,
        "titre": "Les excuses et la politesse",
        "objectif": ("S'excuser, expliquer un retard ou une absence, remercier "
                     "et répondre à un remerciement."),
        "explication": (
            "S'excuser en allemand se fait avec « Entschuldigung », « Es tut mir "
            "leid » et « Verzeihung ». La politesse repose aussi sur « bitte » "
            "et « danke », qui changent de sens selon le contexte."
        ),
        "cours": [
            {"titre": "1. Les trois degrés d'excuse",
             "paragraphes": [
                 "« Entschuldigung » est l'excuse légère, pour déranger "
                 "quelqu'un : dans le bus, pour passer, pour attirer "
                 "l'attention. C'est le mot le plus fréquent.",
                 "« Es tut mir leid » exprime un regret sincère : on l'emploie "
                 "quand on a causé un problème (retard, oubli, erreur). « Das "
                 "tut mir leid » est encore plus personnel.",
                 "« Verzeihung » ou « Verzeihen Sie mir » est plus formel et "
                 "plus rare ; on le trouve plutôt à l'écrit ou dans un contexte "
                 "soutenu.",
             ],
             "tableau": {
                 "entetes": ["Allemand", "Français", "Quand l'employer"],
                 "lignes": [
                     ["Entschuldigung!", "Excusez-moi !", "déranger, passer"],
                     ["Es tut mir leid.", "Je suis désolé.", "regret réel"],
                     ["Verzeihung.", "Pardonnez-moi.", "registre soutenu"],
                     ["Kein Problem.", "Pas de problème.", "réponse"],
                     ["Schon gut.", "Ce n'est rien.", "réponse"],
                 ],
             }},
            {"titre": "2. Expliquer un retard ou une absence",
             "paragraphes": [
                 "Le retard : « Entschuldigung, ich bin zu spät » (désolé, je "
                 "suis en retard). On donne une raison simple : « Der Bus hatte "
                 "Verspätung » (le bus était en retard), « Ich habe den Bus "
                 "verpasst » (j'ai raté le bus), « Es gab viel Verkehr » (il y "
                 "avait beaucoup de circulation).",
                 "L'absence : « Ich kann leider nicht kommen » (je ne peux "
                 "malheureusement pas venir), « Ich bin krank » (je suis "
                 "malade), « Ich habe einen Termin » (j'ai un rendez-vous).",
                 "Pour excuser quelqu'un : « Ich muss mich entschuldigen » (je "
                 "dois m'excuser). La forme pronominale est indispensable : "
                 "sich entschuldigen bei + datif (auprès de quelqu'un) / für + "
                 "accusatif (pour quelque chose).",
             ]},
            {"titre": "3. Remercier et répondre",
             "paragraphes": [
                 "Remercier : « Danke », « Vielen Dank », « Danke schön », « "
                 "Herzlichen Dank » (plus soutenu). Pour accepter poliment : « "
                 "Ja, bitte » ou « Gern! » (volontiers).",
                 "Répondre à un remerciement : « Bitte », « Bitte schön », « "
                 "Gern geschehen » (avec plaisir), « Nichts zu danken » (il n'y "
                 "a pas de quoi), « Kein Problem » (pas de problème).",
                 "« Bitte » a plusieurs sens : « s'il vous plaît » quand on "
                 "demande, « je vous en prie » quand on répond, et « voici » "
                 "quand on tend un objet : « Bitte schön ».",
             ]},
            {"titre": "4. Exemples commentés",
            "exemples": [
                 ["Entschuldigung, ich bin zu spät.",
                  "Excusez-moi, je suis en retard.", "excuse simple"],
                 ["Es tut mir leid, ich habe den Termin vergessen.",
                  "Je suis désolé, j'ai oublié le rendez-vous.", "regret réel"],
                 ["Ich konnte nicht kommen, ich war krank.",
                  "Je n'ai pas pu venir, j'étais malade.", "absence justifiée"],
                 ["Vielen Dank für Ihre Hilfe!",
                  "Merci beaucoup pour votre aide !", "remerciement"],
                 ["Gern geschehen!", "Avec plaisir !", "réponse"],
                 ["Kein Problem, das kann passieren.",
                  "Pas de problème, cela peut arriver.", "réconciliation"],
                 ["Entschuldigung, können Sie das wiederholen?",
                  "Excusez-moi, pouvez-vous répéter ?", "demande polie"],
                 ["Ich muss mich bei Ihnen entschuldigen.",
                  "Je dois m'excuser auprès de vous.", "excuse formelle"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "« es tut mir leid » : le « es » est obligatoire.",
                 "« sich entschuldigen bei » (personne) / « für » (chose).",
                 "« bitte » ne se traduit pas toujours par « s'il vous plaît » : il peut vouloir dire « voici ».",
                 "« Verzeihung » est plus rare à l'oral que « Entschuldigung ».",
                 "Le tutoiement change la formule : « Es tut mir leid » reste identique, mais « Entschuldige » s'emploie avec du.",
             ]},
        ],
        "vocabulaire": [
            ("Entschuldigung", "excusez-moi", "èntshouldigoung"),
            ("sich entschuldigen", "s'excuser", "zikh èntshouldiguèn"),
            ("leidtun", "faire de la peine", "laïttoun"),
            ("der Fehler", "l'erreur", "dèr félèr"),
            ("die Verspätung", "le retard", "di fèrchpétoung"),
            ("verpassen", "rater (un bus)", "fèrpazèn"),
            ("der Verkehr", "la circulation", "dèr fèrké"),
            ("dringend", "urgent", "dringuènt"),
            ("Danke schön", "merci beaucoup", "dankè cheun"),
            ("Vielen Dank", "merci beaucoup", "filèn dank"),
            ("Gern geschehen", "avec plaisir", "guèrn guèchéèn"),
            ("Kein Problem", "pas de problème", "kaïn problèm"),
            ("Nichts zu danken", "il n'y a pas de quoi", "nikhts tsou dankèn"),
            ("die Hilfe", "l'aide", "di hilfè"),
            ("höflich", "poli", "heuflik"),
            ("zu spät", "en retard", "tsou chpèt"),
        ],
        "phrases": [
            ("Entschuldigung, ich bin zu spät.",
             "Excusez-moi, je suis en retard.", "èntshouldigoung, ikh bin tsou chpèt"),
            ("Es tut mir leid, das war mein Fehler.",
             "Je suis désolé, c'était mon erreur.", "ès tout mir laït, dass var maïn félèr"),
            ("Ich kann leider nicht kommen.",
             "Je ne peux malheureusement pas venir.", "ikh kan laïdèr nikht komèn"),
            ("Vielen Dank für Ihre Hilfe.",
             "Merci beaucoup pour votre aide.", "filèn dank für irè hilfè"),
            ("Gern geschehen!", "Avec plaisir !", "guèrn guèchéèn"),
            ("Kein Problem, das kann passieren.",
             "Pas de problème, cela peut arriver.", "kaïn problèm, dass kan passirèn"),
            ("Entschuldigen Sie bitte die Störung.",
             "Excusez-moi de vous déranger.", "èntshouldiguèn zi bitè di chteurng"),
            ("Ich muss mich bei Ihnen entschuldigen.",
             "Je dois m'excuser auprès de vous.", "ikh mous mikh baï inèn èntshouldiguèn"),
        ],
        "exercices": [
            {"type": "qcm", "question": "Quelle formule exprime un regret sincère ?",
             "choix": ["Entschuldigung!", "Es tut mir leid.", "Bitte schön."],
             "bonne": 1, "explication": "Es tut mir leid = je suis désolé."},
            {"type": "complete", "question": "Complète : « Ich bin ___ spät. » (trop)",
             "reponses": ["zu"], "explication": "zu spät = trop tard."},
            {"type": "traduction", "question": "Traduis en allemand : « Je suis désolé. »",
             "reponses": ["Es tut mir leid", "Tut mir leid"],
             "explication": "Formule figée."},
            {"type": "qcm", "question": "Comment répond-on à un remerciement ?",
             "choix": ["Gern geschehen.", "Entschuldigung.", "Wie bitte?"],
             "bonne": 0, "explication": "Gern geschehen = avec plaisir."},
            {"type": "complete", "question": "Complète : « Ich habe den Bus ___. » (raté)",
             "reponses": ["verpasst"], "explication": "verpassen = rater."},
            {"type": "traduction", "question": "Traduis en allemand : « Merci beaucoup ! »",
             "reponses": ["Vielen Dank", "Danke schön", "Danke schoen"],
             "explication": "Vielen Dank / Danke schön."},
            {"type": "qcm", "question": "Que signifie « die Störung » ?",
             "choix": ["le dérangement", "l'erreur", "le retard"],
             "bonne": 0, "explication": "Störung = dérangement, perturbation."},
            {"type": "complete", "question": "Complète : « Ich muss mich ___ Ihnen entschuldigen. » (auprès de)",
             "reponses": ["bei"], "explication": "sich entschuldigen bei + datif."},
            {"type": "traduction", "question": "Traduis en allemand : « Je ne peux pas venir. »",
             "reponses": ["Ich kann nicht kommen"],
             "explication": "können + infinitif en fin de phrase."},
            {"type": "qcm", "question": "Quel mot signifie « poli » ?",
             "choix": ["höflich", "leise", "schnell"],
             "bonne": 0, "explication": "höflich = poli."},
            {"type": "complete", "question": "Complète : « Das war mein ___. » (erreur)",
             "reponses": ["Fehler"], "explication": "der Fehler = l'erreur."},
            {"type": "traduction", "question": "Traduis en allemand : « Pas de problème. »",
             "reponses": ["Kein Problem"],
             "explication": "Kein Problem."},
        ],
    },

    # =====================================================================
    # A1.2 — GRAMMAIRE 1 : les verbes (temps, place, régime)
    # =====================================================================
    {
        "cle": "a1-46", "niveau": "A1", "ordre": 46, "minutes": 23,
        "titre": "Les verbes : temps, place et régime",
        "objectif": ("Employer les verbes de modalité, le parfait et l'impératif "
                     "dans les situations courantes du niveau A1.2."),
        "explication": (
            "À ce stade, trois outils complètent la conjugaison : les verbes de "
            "modalité (können, müssen, wollen, dürfen, sollen), le parfait pour "
            "raconter et l'impératif pour donner un ordre ou un conseil."
        ),
        "cours": [
            {"titre": "1. Les verbes de modalité",
             "paragraphes": [
                 "Six verbes modaux : können (pouvoir), müssen (devoir), wollen "
                 "(vouloir), dürfen (avoir le droit), sollen (devoir, au sens de "
                 "mission) et mögen (aimer). Ils placent l'infinitif en fin de "
                 "phrase : « Ich kann heute nicht kommen ».",
                 "Leur conjugaison est irrégulière à la 1re et 3e personne du "
                 "singulier, qui n'ont pas de terminaison : ich kann, er kann ; "
                 "ich muss, er muss ; ich will, er will.",
                 "Nuance : « müssen » exprime une nécessité objective, « sollen » "
                 "une consigne donnée par quelqu'un, « dürfen » une permission. "
                 "« Du musst nicht » = tu n'es pas obligé ; « Du darfst nicht » = "
                 "tu n'as pas le droit.",
             ],
             "tableau": {
                 "entetes": ["Verbe", "ich", "er / sie", "Sens"],
                 "lignes": [
                     ["können", "kann", "kann", "pouvoir, savoir"],
                     ["müssen", "muss", "muss", "devoir (nécessité)"],
                     ["wollen", "will", "will", "vouloir"],
                     ["dürfen", "darf", "darf", "avoir le droit"],
                     ["sollen", "soll", "soll", "devoir (consigne)"],
                     ["mögen", "mag", "mag", "aimer"],
                 ],
             }},
            {"titre": "2. Le parfait : raconter ce qui s'est passé",
             "paragraphes": [
                 "Le parfait se forme avec l'auxiliaire haben ou sein au présent "
                 "et le participe passé en fin de phrase : « Ich habe gearbeitet "
                 "», « Ich bin nach Berlin gefahren ».",
                 "Les verbes de mouvement et de changement d'état prennent "
                 "« sein » : gehen, fahren, fliegen, kommen, aufstehen, "
                 "einschlafen. Les autres prennent « haben ».",
                 "Le participe passé des verbes faibles se forme avec ge-…-t : "
                 "arbeiten → gearbeitet, kaufen → gekauft. Les verbes forts "
                 "prennent ge-…-en avec un changement de voyelle : sprechen → "
                 "gesprochen, sehen → gesehen, essen → gegessen.",
             ]},
            {"titre": "3. L'impératif",
             "paragraphes": [
                 "Pour tutoyer une personne : on prend le radical du verbe sans "
                 "terminaison : « Komm! », « Geh! », « Öffne die Tür! ». Les "
                 "verbes forts qui changent de voyelle gardent ce changement : "
                 "« Sprich langsamer! », « Iss dein Brot! ».",
                 "Pour vouvoyer : on emploie la forme du verbe avec « Sie » "
                 "inversée : « Kommen Sie! », « Gehen Sie geradeaus! ». C'est la "
                 "forme polie, la plus utilisée dans la rue.",
                 "Pour plusieurs personnes tutoyées : « Kommt! », « Geht! ». Pour "
                 "« nous » : « Gehen wir! » (allons-y). L'impératif avec « bitte » "
                 "adoucit toujours : « Bitte setzen Sie sich ».",
             ]},
            {"titre": "4. Exemples commentés",
             "exemples": [
                 ["Ich kann heute nicht kommen.",
                  "Je ne peux pas venir aujourd'hui.", "modal + infinitif"],
                 ["Du darfst hier nicht parken.",
                  "Tu n'as pas le droit de stationner ici.", "dürfen"],
                 ["Wir müssen den Bericht morgen abgeben.",
                  "Nous devons rendre le rapport demain.", "müssen"],
                 ["Ich habe gestern gearbeitet.",
                  "J'ai travaillé hier.", "parfait avec haben"],
                 ["Sie ist nach Hamburg gefahren.",
                  "Elle est allée à Hambourg.", "parfait avec sein"],
                 ["Sprich bitte langsamer!",
                  "Parle plus lentement s'il te plaît !", "impératif tutoiement"],
                 ["Nehmen Sie bitte Platz.",
                  "Veuillez vous asseoir.", "impératif vouvoiement"],
                 ["Wir haben zu Hause gegessen.",
                  "Nous avons mangé à la maison.", "participe fort"],
             ]},
            {"titre": "5. Points de vigilance",
             "puces": [
                 "Le modal occupe la 2e place et l'infinitif va en fin de phrase.",
                 "« nicht müssen » = ne pas être obligé ; « nicht dürfen » = ne pas avoir le droit.",
                 "Le parfait avec « sein » : mouvement ou changement d'état uniquement.",
                 "L'impératif tutoiement perd le -e final dans la langue courante : Komm! (et non Komme!).",
                 "Les verbes séparables forment leur parfait avec -ge- intercalé : aufstehen → aufgestanden.",
             ]},
        ],
        "vocabulaire": [
            ("können", "pouvoir", "keunèn"),
            ("müssen", "devoir", "mussèn"),
            ("wollen", "vouloir", "volèn"),
            ("dürfen", "avoir le droit", "durfen"),
            ("sollen", "devoir (consigne)", "zolèn"),
            ("mögen", "aimer bien", "meuguèn"),
            ("das Perfekt", "le parfait", "dass pèrfèkt"),
            ("das Partizip", "le participe", "dass partitsip"),
            ("der Imperativ", "l'impératif", "dèr impèratif"),
            ("gestern", "hier", "guèchtèrn"),
            ("vorgestern", "avant-hier", "forguèchtèrn"),
            ("letzte Woche", "la semaine dernière", "lètstè vokhè"),
            ("schon", "déjà", "chon"),
            ("noch nicht", "pas encore", "nokh nikht"),
            ("erlauben", "permettre", "èrlaoubèn"),
            ("verboten", "interdit", "fèrbottèn"),
        ],
        "phrases": [
            ("Ich kann gut Deutsch sprechen.",
             "Je sais bien parler allemand.", "ikh kan gout doïtch chprékhèn"),
            ("Wir müssen jetzt gehen.",
             "Nous devons partir maintenant.", "vir mussèn yèts guéèn"),
            ("Ich bin gestern zu Hause geblieben.",
             "Hier, je suis resté à la maison.", "ikh bin guèchtèrn tsou haouzè guèblibèn"),
            ("Hast du schon gegessen?",
             "As-tu déjà mangé ?", "hast dou chon guèguèssèn"),
            ("Kommen Sie bitte herein!",
             "Entrez, s'il vous plaît !", "komèn zi bitè hèraïn"),
            ("Setzen Sie sich, bitte.",
             "Asseyez-vous, s'il vous plaît.", "zètsèn zi zikh, bitè"),
            ("Ich darf heute nicht ausgehen.",
             "Je n'ai pas le droit de sortir aujourd'hui.", "ikh darf hoïtè nikht aousguéèn"),
            ("Wir haben den Film gesehen.",
             "Nous avons vu le film.", "vir habèn dén film guèzéèn"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich ___ heute nicht kommen. » (pouvoir)",
             "reponses": ["kann"], "explication": "können : ich kann."},
            {"type": "qcm", "question": "Quel auxiliaire pour « Ich ___ mit dem Zug gefahren » ?",
             "choix": ["habe", "bin", "ist"],
             "bonne": 1, "explication": "fahren est un verbe de mouvement : sein → bin."},
            {"type": "traduction", "question": "Traduis en allemand : « Je dois partir. »",
             "reponses": ["Ich muss gehen"],
             "explication": "müssen + infinitif en fin de phrase."},
            {"type": "complete", "question": "Complète le parfait : « Ich habe gestern ___. » (travaillé)",
             "reponses": ["gearbeitet"], "explication": "arbeiten → gearbeitet."},
            {"type": "qcm", "question": "Que signifie « Du darfst nicht rauchen » ?",
             "choix": ["Tu n'es pas obligé de fumer.", "Tu n'as pas le droit de fumer.", "Tu ne sais pas fumer."],
             "bonne": 1, "explication": "dürfen = avoir le droit."},
            {"type": "traduction", "question": "Traduis en allemand : « Parlez plus lentement ! » (vouvoiement)",
             "reponses": ["Sprechen Sie langsamer", "Sprechen Sie bitte langsamer"],
             "explication": "Impératif de politesse = infinitif + Sie."},
            {"type": "complete", "question": "Complète : « Er ___ nach Hause gegangen. » (est)",
             "reponses": ["ist"], "explication": "gehen → sein."},
            {"type": "qcm", "question": "Quel est le participe passé de « essen » ?",
             "choix": ["geesst", "gegessen", "geessen"],
             "bonne": 1, "explication": "essen → gegessen."},
            {"type": "traduction", "question": "Traduis en allemand : « Nous avons vu le film. »",
             "reponses": ["Wir haben den Film gesehen"],
             "explication": "sehen → gesehen, avec haben."},
            {"type": "complete", "question": "Complète : « ___ Sie bitte Platz! » (prenez)",
             "reponses": ["Nehmen"], "explication": "Impératif de politesse : Nehmen Sie Platz!"},
            {"type": "qcm", "question": "Quel modal exprime la permission ?",
             "choix": ["müssen", "dürfen", "sollen"],
             "bonne": 1, "explication": "dürfen = avoir le droit."},
            {"type": "traduction", "question": "Traduis en allemand : « J'ai déjà mangé. »",
             "reponses": ["Ich habe schon gegessen"],
             "explication": "schon = déjà ; essen → gegessen."},
        ],
    },
]
