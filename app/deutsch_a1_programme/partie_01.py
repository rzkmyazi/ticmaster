# -*- coding: utf-8 -*-
"""Programme A1 complet — partie 1 sur 7.

Le fondateur a fourni le sommaire officiel du cours d'allemand A1 (A1.1 puis
A1.2 « Berlin ») et a demandé **un très long cours sur chaque sous-titre**,
avec des explications professionnelles, des exemples traduits et beaucoup
d'exercices.

Ce paquet ne contient que des données ; il est assemblé par
``app/deutsch_a1_programme/__init__.py`` puis ajouté aux leçons de
``app/deutsch.py``. Aucune leçon existante n'est modifiée : les 31 nouvelles
leçons prolongent le parcours (a1-21 → a1-51).
"""

LECONS = [

    # =====================================================================
    # A1.1 — THÈME 1 : se présenter, pays, professions
    # =====================================================================
    {
        "cle": "a1-21", "niveau": "A1", "ordre": 21, "minutes": 20,
        "titre": "Se présenter : identité, pays et professions",
        "objectif": ("Dire qui l'on est, d'où l'on vient et ce que l'on fait, "
                     "au tutoiement comme au vouvoiement."),
        "explication": (
            "Se présenter tient en cinq phrases : saluer, donner son nom, dire "
            "son origine, son lieu de vie et sa profession. Le choix des "
            "prépositions (aus, in, bei) et la place du verbe sont les deux "
            "points que les débutants ratent le plus souvent."
        ),
        "cours": [
            {"titre": "1. Le rituel de la rencontre",
             "paragraphes": [
                 "En allemand, une présentation suit toujours le même ordre : on "
                 "salue, on donne son nom, puis on ajoute une information qui "
                 "ouvre la conversation — l'origine, la ville, le métier. On "
                 "termine par une formule courte : « Freut mich » (enchanté), "
                 "« Sehr angenehm » (très heureux) ou, plus neutre, « Schön, "
                 "dich kennenzulernen » (content de te connaître).",
                 "Le registre change la forme du verbe et le pronom. Entre "
                 "étudiants, entre amis, dans une colocation, on tutoie : "
                 "« Wie heißt du? ». Face à un professeur, un employeur, un "
                 "voisin plus âgé, on vouvoie : « Wie heißen Sie? ». Le verbe "
                 "porte la marque du registre : du heißt, Sie heißen.",
                 "Une présentation n'est pas un discours : trois ou quatre "
                 "phrases suffisent. Ce qui compte est la clarté. Les "
                 "Allemands apprécient qu'on annonce son prénom distinctement "
                 "et, si le nom est difficile, qu'on l'épelle (voir la leçon "
                 "sur l'alphabet).",
             ]},
            {"titre": "2. Les cinq phrases de base",
             "paragraphes": [
                 "Toute présentation se construit avec cinq structures. "
                 "Apprenez-les comme des blocs : elles reviennent à l'hôtel, "
                 "à l'université, au travail et dans un formulaire.",
             ],
             "tableau": {
                 "entetes": ["Allemand", "Français", "Remarque"],
                 "lignes": [
                     ["Ich heiße Miora.", "Je m'appelle Miora.",
                      "la forme la plus courante"],
                     ["Ich bin Miora.", "Je suis Miora.", "familier, direct"],
                     ["Ich komme aus Madagaskar.", "Je viens de Madagascar.",
                      "aus + pays"],
                     ["Ich wohne in Antananarivo.", "J'habite à Antananarivo.",
                      "in + ville"],
                     ["Ich bin Lehrerin.", "Je suis professeure.",
                      "métier sans article"],
                 ],
             }},
            {"titre": "3. D'où je viens, où j'habite",
             "paragraphes": [
                 "« Kommen aus » indique l'origine, « wohnen in » le lieu où "
                 "l'on vit aujourd'hui. Les deux ne coïncident pas forcément : "
                 "on peut venir de Tuléar et habiter à Berlin. C'est une "
                 "question fréquente en cours de langue, alors préparez vos "
                 "deux phrases.",
                 "La plupart des pays s'emploient sans article : aus "
                 "Madagaskar, aus Deutschland, aus Frankreich, aus Japan. "
                 "Quelques-uns gardent l'article et se mettent au datif : aus "
                 "der Schweiz, aus der Türkei, aus dem Iran, aus den USA, aus "
                 "der Slowakei. Il faut les apprendre par cœur, ils sont peu "
                 "nombreux.",
                 "Pour les villes, on emploie toujours « in » avec l'accusatif "
                 "quand il y a un mouvement, le datif quand on situe : Ich "
                 "fahre nach Berlin (ville = nach), Ich wohne in Berlin "
                 "(datif). Retenez surtout : wohnen in + ville, sans article.",
             ]},
            {"titre": "4. Parler de son métier",
             "paragraphes": [
                 "En allemand, on ne met pas d'article devant le métier quand "
                 "on présente le sien : Ich bin Student, Ich bin Lehrerin, Er "
                 "ist Arzt. Dire « Ich bin ein Lehrer » est compris, mais "
                 "sonne comme une traduction mot à mot du français.",
                 "Deux variantes utiles : « Ich arbeite als Krankenpfleger » "
                 "(je travaille comme infirmier) insiste sur l'activité ; "
                 "« Ich arbeite bei Siemens » (je travaille chez Siemens) "
                 "ajoute l'employeur. La question correspondante est « Was "
                 "machst du? » (que fais-tu ?) ou, plus formel, « Was sind Sie "
                 "von Beruf? » (quelle est votre profession ?).",
                 "Le féminin se forme presque toujours avec -in : Lehrer → "
                 "Lehrerin, Student → Studentin, Arzt → Ärztin. Certains "
                 "métiers ont un féminin irrégulier : der Kaufmann → die "
                 "Kauffrau.",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Hallo, ich heiße Nina. Und du?", "Bonjour, je m'appelle Nina. Et toi ?",
                  "tutoiement : entre étudiants"],
                 ["Guten Tag, ich bin Frau Rasoanaivo.", "Bonjour, je suis Mme Rasoanaivo.",
                  "vouvoiement : la personne ne se connaît pas encore"],
                 ["Ich komme aus Madagaskar, aber ich wohne in München.",
                  "Je viens de Madagascar, mais j'habite à Munich.", "aus + pays / wohnen in + ville"],
                 ["Sie kommt aus der Schweiz.", "Elle vient de Suisse.",
                  "pays avec article : aus der Schweiz"],
                 ["Ich bin Student und studiere Informatik.",
                  "Je suis étudiant et j'étudie l'informatique.", "métier sans article"],
                 ["Mein Vater ist Bäcker von Beruf.", "Mon père est boulanger de profession.",
                  "« von Beruf » pour préciser"],
                 ["Arbeiten Sie hier?", "Travaillez-vous ici ?",
                  "vouvoiement, verbe en tête"],
                 ["Ich arbeite bei einer Bank in Berlin.",
                  "Je travaille dans une banque à Berlin.", "bei + employeur"],
                 ["Freut mich, dich kennenzulernen.", "Enchanté de te connaître.",
                  "formule de clôture"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "Le verbe est toujours en deuxième position dans une phrase déclarative : « Ich heiße Anna », jamais « Ich Anna heiße ».",
                 "Ne confondez pas « heißen » (s'appeler) et « heißen » au sens de « signifier » : « Wie heißt das auf Deutsch? » = comment dit-on cela en allemand ?",
                 "Le nom du pays ne prend pas d'article dans 90 % des cas ; retenez la liste courte des exceptions.",
                 "Pour l'âge, on dit « Ich bin 22 Jahre alt », avec le verbe sein, jamais haben.",
                 "La nationalité est un adjectif : « Ich bin madagassisch » est correct, mais on préfère en général « Ich komme aus Madagaskar ».",
             ]},
        ],
        "vocabulaire": [
            ("sich vorstellen", "se présenter", "zikh forchtélèn"),
            ("der Name", "le nom", "dèr namè"),
            ("der Vorname", "le prénom", "dèr forn-hamè"),
            ("der Nachname", "le nom de famille", "dèr nakh-hamè"),
            ("die Adresse", "l'adresse", "di adrèssè"),
            ("das Land", "le pays", "dass lant"),
            ("die Stadt", "la ville", "di chtat"),
            ("der Beruf", "le métier", "dèr bèrouf"),
            ("die Firma", "l'entreprise", "di firma"),
            ("der Kollege", "le collègue", "dèr koléguè"),
            ("das Alter", "l'âge", "dass altèr"),
            ("verheiratet", "marié(e)", "fèr-haïratèt"),
            ("ledig", "célibataire", "lédig"),
            ("die Muttersprache", "la langue maternelle", "di moutèrshtrakhè"),
            ("Woher kommen Sie?", "D'où venez-vous ?", "vo-hèr komèn zi"),
            ("Was sind Sie von Beruf?", "Quelle est votre profession ?", "vass zint zi fon bèrouf"),
        ],
        "phrases": [
            ("Ich heiße Miora und komme aus Madagaskar.",
             "Je m'appelle Miora et je viens de Madagascar.", "ikh haïssè Miora ount komè aous Madagaskar"),
            ("Ich wohne seit zwei Jahren in Antananarivo.",
             "J'habite à Antananarivo depuis deux ans.", "ikh vonè zaït tsvaï yarèn in Antananarivo"),
            ("Wie heißen Sie, bitte?", "Comment vous appelez-vous, s'il vous plaît ?", "vi haïssèn zi bitè"),
            ("Ich bin Studentin an der Universität.",
             "Je suis étudiante à l'université.", "ikh bin chtoudèntin an dèr ounivèrzitèt"),
            ("Ich arbeite als Lehrer in einer Schule.",
             "Je travaille comme professeur dans une école.", "ikh arbaïtè als lérèr in aïnèr choulè"),
            ("Meine Eltern wohnen auf dem Land.",
             "Mes parents habitent à la campagne.", "maïnè èltèrn vonèn aouf dém lant"),
            ("Ich bin 23 Jahre alt und ledig.",
             "J'ai 23 ans et je suis célibataire.", "ikh bin draïountsvaïntsikh yarè alt ount lédig"),
            ("Das ist mein Kollege, Herr Rakoto.",
             "Voici mon collègue, M. Rakoto.", "dass ist maïn koléguè, hèr Rakoto"),
            ("Freut mich, Sie kennenzulernen.",
             "Enchanté de faire votre connaissance.", "froït mikh, zi kènèn-tsou-lèrnèn"),
            ("Sprichst du Englisch?", "Parles-tu anglais ?", "chprikhst dou ènglich"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich ___ aus Österreich. » (Je viens d'Autriche.)",
             "reponses": ["komme"], "explication": "kommen aus = venir de ; 1re personne : ich komme."},
            {"type": "complete", "question": "Complète : « Ich ___ in Berlin. » (J'habite à Berlin.)",
             "reponses": ["wohne"], "explication": "wohnen in + ville : ich wohne."},
            {"type": "qcm", "question": "Quelle phrase est correcte pour dire son métier ?",
             "choix": ["Ich bin ein Lehrer.", "Ich bin Lehrer.", "Ich habe Lehrer."],
             "bonne": 1, "explication": "Devant un métier, pas d'article : Ich bin Lehrer."},
            {"type": "qcm", "question": "Quel pays demande un article ?",
             "choix": ["Deutschland", "Frankreich", "die Schweiz"],
             "bonne": 2, "explication": "On dit « aus der Schweiz » : la Suisse garde son article."},
            {"type": "traduction", "question": "Traduis en allemand : « Je m'appelle Klaus. »",
             "reponses": ["Ich heiße Klaus", "Ich heisse Klaus", "Ich bin Klaus"],
             "explication": "« Ich heiße » (ou « Ich bin ») + prénom."},
            {"type": "traduction", "question": "Traduis en allemand : « Comment vous appelez-vous ? »",
             "reponses": ["Wie heißen Sie", "Wie heissen Sie"],
             "explication": "Vouvoiement : Wie heißen Sie?"},
            {"type": "qcm", "question": "Comment demander son âge de façon polie ?",
             "choix": ["Wie alt bist du?", "Wie viel Jahre hast du?", "Wie alt sind Sie?"],
             "bonne": 2, "explication": "Le vouvoiement est « Wie alt sind Sie? »."},
            {"type": "complete", "question": "Complète : « Ich arbeite ___ einer Bank. » (chez une banque)",
             "reponses": ["bei"], "explication": "bei + employeur : bei einer Bank."},
            {"type": "qcm", "question": "Que signifie « Freut mich » ?",
             "choix": ["À bientôt", "Enchanté", "Excusez-moi"],
             "bonne": 1, "explication": "C'est la formule de politesse quand on rencontre quelqu'un."},
            {"type": "traduction", "question": "Traduis en allemand : « Je viens de France. »",
             "reponses": ["Ich komme aus Frankreich"],
             "explication": "Les pays sans article s'emploient nus après aus."},
            {"type": "complete", "question": "Complète : « Woher ___ du? » (D'où viens-tu ?)",
             "reponses": ["kommst"], "explication": "kommen : du kommst."},
            {"type": "qcm", "question": "Quelle forme est le féminin de « Lehrer » ?",
             "choix": ["die Lehrerine", "die Lehrerin", "die Lehrer"],
             "bonne": 1, "explication": "Le féminin se forme avec -in : die Lehrerin."},
            {"type": "traduction", "question": "Traduis en allemand : « Il est célibataire. »",
             "reponses": ["Er ist ledig"],
             "explication": "ledig = célibataire ; verheiratet = marié."},
            {"type": "complete", "question": "Complète : « Sie ___ aus der Türkei. » (Elle vient de Turquie.)",
             "reponses": ["kommt"], "explication": "Troisième personne du singulier : sie kommt."},
        ],
    },

    # =====================================================================
    # A1.1 — THÈME 2 : l'alphabet et les chiffres en situation
    # =====================================================================
    {
        "cle": "a1-22", "niveau": "A1", "ordre": 22, "minutes": 20,
        "titre": "L'alphabet et les chiffres en situation",
        "objectif": ("Épeler un nom, lire un numéro de téléphone, comprendre un "
                     "prix et une heure, reconnaître les nombres de 0 à 1000."),
        "explication": (
            "Épeler et compter sont deux compétences d'urgence : au téléphone, "
            "à la réception d'un hôtel, à la caisse. L'allemand a ses pièges — "
            "les nombres se lisent à l'envers (einundzwanzig = un-et-vingt) et "
            "certaines lettres portent des noms inattendus (j = jot, y = "
            "ypsilon)."
        ),
        "cours": [
            {"titre": "1. L'alphabet allemand et ses noms de lettres",
             "paragraphes": [
                 "L'alphabet compte 26 lettres, plus les trois voyelles avec "
                 "tréma (ä, ö, ü) et le ß (Eszett). Pour épeler, il faut "
                 "connaître le nom des lettres, qui diffère souvent du français. "
                 "C'est indispensable au téléphone : « Ich buchstabiere » "
                 "(j'épelle) est une phrase qu'on entend sans arrêt en "
                 "administration.",
                 "Quatre noms de lettres déroutent les francophones : e = « eh », "
                 "i = « ih », j = « jot », y = « ypsilon ». Attention aussi au "
                 "« v » qui se dit « fau » et au « w » qui se dit « vé » "
                 "— l'inverse du français. Le ß se nomme Eszett ou "
                 "scharfes S.",
                 "Quand un nom est compliqué, on précise : « M wie Martha » "
                 "(M comme Martha), « B wie Berlin ». Ce code de épellation "
                 "allemand utilise des prénoms ou des villes connues.",
             ]},
            {"titre": "2. Les nombres : de 0 à 20",
             "paragraphes": [
                 "Les nombres de 0 à 12 s'apprennent par cœur : null, eins, "
                 "zwei, drei, vier, fünf, sechs, sieben, acht, neun, zehn, elf, "
                 "zwölf. À partir de 13, on ajoute -zehn : dreizehn, vierzehn, "
                 "fünfzehn… avec une petite irrégularité à 16 (sechzehn, sans "
                 "le s) et 17 (siebzehn, sans le en).",
                 "Les dizaines : zwanzig, dreißig (avec ß), vierzig, fünfzig, "
                 "sechzig, siebzig, achtzig, neunzig, hundert.",
             ]},
            {"titre": "3. De 21 à 99 : la fameuse lecture à l'envers",
             "paragraphes": [
                 "C'est le point qui surprend le plus : entre 21 et 99, "
                 "l'allemand annonce l'unité avant la dizaine, reliée par "
                 "« und ». 21 se dit « ein-und-zwanzig » (un et vingt), 47 "
                 "« sieben-und-vierzig ». On écrit le tout en un seul mot.",
                 "Cette logique se retrouve dans les numéros : un numéro de "
                 "téléphone se lit chiffre par chiffre, mais un prix, une "
                 "surface ou une année se lisent comme un nombre. « 1990 » se "
                 "dit « neunzehnhundertneunzig » (dix-neuf cent quatre-vingt-dix), "
                 "comme en français pour les siècles.",
             ],
             "tableau": {
                 "entetes": ["Nombre", "Allemand", "Prononciation"],
                 "lignes": [
                     ["21", "einundzwanzig", "aïnoun-tsvantsikh"],
                     ["34", "vierunddreißig", "firount-draïssikh"],
                     ["56", "sechsundfünfzig", "zèksount-funfttsikh"],
                     ["78", "achtundsiebzig", "akhtount-zibtsikh"],
                     ["100", "hundert", "houndèrt"],
                     ["1000", "tausend", "taouzènt"],
                 ],
             }},
            {"titre": "4. Les nombres dans la vie réelle",
             "paragraphes": [
                 "Au téléphone : on lit chaque chiffre séparément, et le 0 se "
                 "dit « null ». On sépare souvent par groupes : « null-eins-"
                 "sieben-drei… ». Si l'on n'a pas compris, on demande : « "
                 "Können Sie das bitte wiederholen? » (pouvez-vous répéter ?).",
                 "À la caisse : les prix s'expriment avec « Euro » et « Cent ». "
                 "3,50 € se dit « drei Euro fünfzig ». Pour demander le prix : "
                 "« Was kostet das? » ou « Wie viel kostet das? ».",
                 "Pour l'heure : « um sieben Uhr » (à sept heures), « halb "
                 "acht » signifie 7 h 30 et non 8 h 30 — c'est le piège "
                 "classique. « Viertel nach sieben » = 7 h 15, « Viertel vor "
                 "acht » = 7 h 45.",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Mein Name ist Rasoanaivo. Ich buchstabiere: R-A-S-O-A-N-A-I-V-O.",
                  "Mon nom est Rasoanaivo. J'épelle : R-A-S-O-A-N-A-I-V-O.", "au téléphone"],
                 ["Wie bitte? Können Sie das buchstabieren?",
                  "Pardon ? Pouvez-vous l'épeler ?", "quand on n'a pas compris"],
                 ["Ich wohne in der Nummer vierundzwanzig.",
                  "J'habite au numéro 24.", "numéro d'immeuble"],
                 ["Meine Handynummer ist null-eins-sieben-drei.",
                  "Mon numéro de portable est 0173.", "chiffre par chiffre"],
                 ["Das kostet neunzehn Euro neunzig.",
                  "Cela coûte 19,90 €.", "prix"],
                 ["Der Kurs beginnt um halb neun.",
                  "Le cours commence à 8 h 30.", "halb neun = 8 h 30"],
                 ["Ich bin im Jahr neunzehnhundertneunzig geboren.",
                  "Je suis né en 1990.", "année"],
                 ["Zweimal drei macht sechs.", "Deux fois trois font six.", "calcul simple"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "« halb acht » = 7 h 30 : en allemand, « halb » annonce l'heure qui vient.",
                 "« einundzwanzig » s'écrit en un seul mot, jamais avec des tirets.",
                 "Le ß n'existe qu'en minuscule après une voyelle longue : Straße, groß.",
                 "« zwei » et « zwo » : dans un numéro, on dit « zwo », pour éviter la confusion avec « drei ».",
                 "N'oubliez pas la marque du féminin dans les nombres composés parlés : « einundzwanzig » et non « einsundzwanzig ».",
             ]},
        ],
        "vocabulaire": [
            ("die Zahl", "le nombre", "di tsal"),
            ("die Nummer", "le numéro", "di noumèr"),
            ("buchstabieren", "épeler", "boukhshtabirèn"),
            ("der Buchstabe", "la lettre", "dèr boukhshtabè"),
            ("die Telefonnummer", "le numéro de téléphone", "di téléfon-noumèr"),
            ("der Preis", "le prix", "dèr praïs"),
            ("das Euro", "l'euro", "dass oïro"),
            ("der Cent", "le centime", "dèr tsènt"),
            ("die Uhr", "l'heure / la montre", "di our"),
            ("halb", "et demie (moins la demi-heure)", "halb"),
            ("das Viertel", "le quart", "dass firtèl"),
            ("erste", "premier", "èrchtè"),
            ("zweite", "deuxième", "tsvaïtè"),
            ("die Postleitzahl", "le code postal", "di postlaïts-tsal"),
            ("Wie viel kostet das?", "Combien cela coûte-t-il ?", "vi fil kostèt dass"),
            ("Wie schreibt man das?", "Comment cela s'écrit-il ?", "vi chraïbt man dass"),
        ],
        "phrases": [
            ("Können Sie das bitte buchstabieren?",
             "Pouvez-vous l'épeler, s'il vous plaît ?", "keunèn zi dass bitè boukhshtabirèn"),
            ("Meine Nummer ist null-eins-sieben-drei.",
             "Mon numéro est le 0173.", "maïnè noumèr ist noul-aïns-zibèn-draï"),
            ("Das kostet vierzehn Euro fünfzig.",
             "Cela coûte 14,50 €.", "dass kostèt firzéèn oïro funfttsikh"),
            ("Ich hätte gern zwei Fahrkarten.",
             "Je voudrais deux billets.", "ikh hètè guèrn tsvaï farkartèn"),
            ("Der Zug fährt um halb sieben.",
             "Le train part à 6 h 30.", "dèr tsoug fèrt oum halb zibèn"),
            ("Wir treffen uns um Viertel nach acht.",
             "Nous nous retrouvons à 8 h 15.", "vir trèfèn ouns oum firtèl nakh akht"),
            ("Ich habe siebenundzwanzig Schüler in der Klasse.",
             "J'ai vingt-sept élèves dans la classe.", "ikh habè zibènount-tsvantsikh chulèr in dèr klassè"),
            ("Wie ist Ihre Postleitzahl?",
             "Quel est votre code postal ?", "vi ist irè postlaïts-tsal"),
            ("Zahlen Sie bar oder mit Karte?",
             "Payez-vous en espèces ou par carte ?", "tsalèn zi bar odèr mit kartè"),
        ],
        "exercices": [
            {"type": "qcm", "question": "Comment dit-on « 21 » en allemand ?",
             "choix": ["zwanzigeins", "einundzwanzig", "zwanzig und eins"],
             "bonne": 1, "explication": "L'unité passe avant la dizaine : einundzwanzig."},
            {"type": "qcm", "question": "Que signifie « halb acht » ?",
             "choix": ["8 h 30", "7 h 30", "7 h 50"],
             "bonne": 1, "explication": "« Halb » annonce l'heure suivante : 8 heures moins la demie = 7 h 30."},
            {"type": "traduction", "question": "Écris en chiffres : « dreiundsechzig »",
             "reponses": ["63"], "explication": "drei + und + sechzig = 63."},
            {"type": "complete", "question": "Complète : « Das kostet ___ Euro. » (12 euros)",
             "reponses": ["zwölf"], "explication": "12 = zwölf (avec le tréma)."},
            {"type": "qcm", "question": "Comment se nomme la lettre « j » en allemand ?",
             "choix": ["ji", "jot", "ypsilon"],
             "bonne": 1, "explication": "j = jot ; y = ypsilon."},
            {"type": "qcm", "question": "Comment lit-on un prix de 3,50 € ?",
             "choix": ["drei Euro fünfzig", "drei Euro und fünf", "drei fünfzig Euro"],
             "bonne": 0, "explication": "On dit « drei Euro fünfzig »."},
            {"type": "traduction", "question": "Traduis en allemand : « Comment ça s'écrit ? »",
             "reponses": ["Wie schreibt man das"],
             "explication": "Formule toute faite : Wie schreibt man das?"},
            {"type": "complete", "question": "Complète : « Der Kurs beginnt ___ neun Uhr. » (à)",
             "reponses": ["um"], "explication": "Pour l'heure, on emploie « um »."},
            {"type": "qcm", "question": "Comment dit-on « 4 h 45 » ?",
             "choix": ["Viertel vor fünf", "Viertel nach fünf", "halb fünf"],
             "bonne": 0, "explication": "4 h 45 = cinq heures moins le quart : Viertel vor fünf."},
            {"type": "traduction", "question": "Traduis en allemand : « 30 »",
             "reponses": ["dreißig", "dreissig"], "explication": "Attention au ß : dreißig."},
            {"type": "complete", "question": "Complète : « Ich bin im Jahr neunzehnhundert___ geboren. » (90)",
             "reponses": ["neunzig"], "explication": "1990 = neunzehnhundertneunzig."},
            {"type": "qcm", "question": "Quel mot désigne le code postal ?",
             "choix": ["die Postleitzahl", "die Telefonnummer", "der Buchstabe"],
             "bonne": 0, "explication": "Postleitzahl = PLZ."},
            {"type": "traduction", "question": "Traduis en allemand : « Pouvez-vous épeler cela ? »",
             "reponses": ["Können Sie das buchstabieren", "Koen nen Sie das buchstabieren"],
             "explication": "Können Sie das buchstabieren?"},
        ],
    },

    # =====================================================================
    # A1.1 — THÈME 3 : langues et pays
    # =====================================================================
    {
        "cle": "a1-23", "niveau": "A1", "ordre": 23, "minutes": 20,
        "titre": "Langues et pays",
        "objectif": ("Nommer les langues et les pays, dire ce que l'on parle et "
                     "ce que l'on comprend, situer un pays sur la carte."),
        "explication": (
            "Les noms de langues sont neutres et se disent sans article : "
            "Deutsch, Englisch, Französisch. Elles s'emploient avec sprechen, "
            "verstehen, lernen. Les pays, eux, sont presque tous neutres, sauf "
            "quelques exceptions qui gardent l'article."
        ),
        "cours": [
            {"titre": "1. Nommer une langue",
             "paragraphes": [
                 "Les langues sont des noms neutres : das Deutsch, das "
                 "Englisch. Mais dans l'usage, on ne met pas l'article : « Ich "
                 "spreche Deutsch » (je parle allemand), « Sie lernt "
                 "Französisch » (elle apprend le français). L'article ne "
                 "revient que si l'on veut désigner la langue comme objet "
                 "d'étude : « Das Deutsch der Schweiz ist anders ».",
                 "Les adverbes de manière se forment sur le nom de la langue : "
                 "auf Deutsch (en allemand), auf Französisch (en français). "
                 "C'est la formule qu'on emploie pour demander une traduction : "
                 "« Wie sagt man das auf Deutsch? »",
                 "Attention : l'adjectif de nationalité s'écrit avec une "
                 "minuscule, le nom de langue avec une majuscule. « deutsch » "
                 "(allemand, adjectif) / « Deutsch » (l'allemand, la langue).",
             ]},
            {"titre": "2. Les pays et leurs articles",
             "paragraphes": [
                 "La majorité des pays sont neutres et ne prennent pas "
                 "d'article : Deutschland, Frankreich, Italien, Spanien, "
                 "Madagaskar, Japan, China. D'autres gardent l'article, et il "
                 "faut alors le mettre au datif après « aus ».",
             ],
             "tableau": {
                 "entetes": ["Pays", "Avec article", "Après « aus »"],
                 "lignes": [
                     ["Deutschland", "—", "aus Deutschland"],
                     ["Madagaskar", "—", "aus Madagaskar"],
                     ["Schweiz", "die", "aus der Schweiz"],
                     ["Türkei", "die", "aus der Türkei"],
                     ["Iran", "der", "aus dem Iran"],
                     ["USA", "die (pluriel)", "aus den USA"],
                 ],
             }},
            {"titre": "3. Dire ce que l'on parle, ce que l'on comprend",
             "paragraphes": [
                 "Trois verbes couvrent presque tous les besoins : sprechen "
                 "(parler), verstehen (comprendre), lernen (apprendre). Le "
                 "degré de maîtrise s'exprime avec des adverbes : « ein "
                 "bisschen » (un peu), « gut » (bien), « sehr gut » (très bien), "
                 "« fließend » (couramment), « nur wenig » (seulement un peu).",
                 "La question la plus fréquente en voyage : « Sprechen Sie "
                 "Englisch? » (parlez-vous anglais ?). La réponse honnête est "
                 "toujours appréciée : « Ich spreche nur ein bisschen Deutsch » "
                 "(je ne parle qu'un peu allemand). Personne ne vous en tiendra "
                 "rigueur : la tentative est déjà un signe de respect.",
                 "Pour demander de répéter ou de ralentir : « Können Sie das "
                 "bitte wiederholen? » et « Sprechen Sie bitte langsamer. » "
                 "Deux phrases à connaître par cœur, elles sauvent une "
                 "conversation.",
             ]},
            {"titre": "4. Situer : où se trouve ce pays ?",
             "paragraphes": [
                 "Les points cardinaux : Norden, Süden, Osten, Westen. On les "
                 "emploie avec « im » : im Norden von Deutschland (au nord de "
                 "l'Allemagne). Pour comparer deux pays : « Österreich liegt "
                 "südlich von Deutschland » (l'Autriche se trouve au sud de "
                 "l'Allemagne).",
                 "Les nationalités s'écrivent avec une minuscule comme "
                 "adjectif (eine deutsche Stadt) et avec une majuscule comme "
                 "nom (der Deutsche, die Deutsche). C'est une subtilité que "
                 "les débutants peuvent laisser pour plus tard, mais qu'il faut "
                 "reconnaître à l'écrit.",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Ich spreche Madagassisch, Französisch und ein bisschen Deutsch.",
                  "Je parle malgache, français et un peu allemand.", "énumération des langues"],
                 ["Sprechen Sie Englisch?", "Parlez-vous anglais ?", "question de voyage"],
                 ["Meine Muttersprache ist Madagassisch.",
                  "Ma langue maternelle est le malgache.", "le nom de langue sans article"],
                 ["Sie kommt aus der Schweiz und spricht Deutsch und Französisch.",
                  "Elle vient de Suisse et parle allemand et français.", "pays avec article + deux langues"],
                 ["Wie sagt man « merci » auf Deutsch?",
                  "Comment dit-on « merci » en allemand ?", "auf + langue"],
                 ["Ich verstehe nur wenig Deutsch.",
                  "Je ne comprends que peu l'allemand.", "degré de maîtrise"],
                 ["Österreich liegt südlich von Deutschland.",
                  "L'Autriche se situe au sud de l'Allemagne.", "situation géographique"],
                 ["In Brasilien spricht man Portugiesisch.",
                  "Au Brésil, on parle portugais.", "« man » = on"],
                 ["Können Sie bitte langsamer sprechen?",
                  "Pouvez-vous parler plus lentement ?", "phrase de secours"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "« Ich spreche Deutsch » : pas d'article devant la langue.",
                 "« auf Deutsch » = en allemand ; « in Deutsch » est une faute fréquente.",
                 "Les noms de pays avec article se mettent au datif après « aus » : aus der Schweiz, aus dem Iran.",
                 "« Englisch » prend une majuscule comme langue, « englisch » en minuscule comme adjectif.",
                 "« fließend » signifie couramment ; ne le confondez pas avec « flüssig » (liquide).",
             ]},
        ],
        "vocabulaire": [
            ("die Sprache", "la langue", "di chprakhè"),
            ("sprechen", "parler", "chprékhèn"),
            ("verstehen", "comprendre", "fèrshtéèn"),
            ("lernen", "apprendre", "lèrnèn"),
            ("fließend", "couramment", "flissènt"),
            ("ein bisschen", "un peu", "aïn bisskhèn"),
            ("die Muttersprache", "la langue maternelle", "di moutèrshtrakhè"),
            ("das Ausland", "l'étranger", "dass aouslant"),
            ("der Norden", "le nord", "dèr nordèn"),
            ("der Süden", "le sud", "dèr zudèn"),
            ("der Osten", "l'est", "dèr ostèn"),
            ("der Westen", "l'ouest", "dèr vèstèn"),
            ("die Grenze", "la frontière", "di grèntsè"),
            ("der Deutsche", "l'Allemand", "dèr doïtchè"),
            ("Sprechen Sie Englisch?", "Parlez-vous anglais ?", "chprékhèn zi ènglich"),
            ("Wie sagt man das auf Deutsch?", "Comment dit-on cela en allemand ?", "vi zakt man dass aouf doïtch"),
        ],
        "phrases": [
            ("Ich spreche ein bisschen Deutsch.",
             "Je parle un peu allemand.", "ikh chprékhè aïn bisskhèn doïtch"),
            ("Meine Muttersprache ist Madagassisch.",
             "Ma langue maternelle est le malgache.", "maïnè moutèrshtrakhè ist madagassich"),
            ("Verstehen Sie mich?", "Me comprenez-vous ?", "fèrshtéèn zi mikh"),
            ("Ich verstehe das Wort nicht.",
             "Je ne comprends pas ce mot.", "ikh fèrshtéè dass vort nikht"),
            ("Können Sie das auf Französisch sagen?",
             "Pouvez-vous le dire en français ?", "keunèn zi dass aouf frantsézich zagèn"),
            ("Ich lerne seit drei Monaten Deutsch.",
             "J'apprends l'allemand depuis trois mois.", "ikh lèrnè zaït draï monatèn doïtch"),
            ("In Deutschland spricht man Deutsch.",
             "En Allemagne, on parle allemand.", "in doïtchland chprikht man doïtch"),
            ("Ich komme aus Madagaskar, einer Insel im Indischen Ozean.",
             "Je viens de Madagascar, une île de l'océan Indien.", "ikh komè aous Madagaskar, aïnèr inzèl im indigèn ozéan"),
            ("Sprechen Sie bitte langsamer.",
             "Parlez plus lentement, s'il vous plaît.", "chprékhèn zi bitè langzamèr"),
        ],
        "exercices": [
            {"type": "qcm", "question": "Quelle phrase est correcte pour dire que l'on parle allemand ?",
             "choix": ["Ich spreche Deutsch.", "Ich spreche das Deutsch.", "Ich spreche in Deutsch."],
             "bonne": 0, "explication": "Le nom de langue s'emploie sans article après sprechen."},
            {"type": "complete", "question": "Complète : « Sie kommt ___ der Schweiz. » (de Suisse)",
             "reponses": ["aus"], "explication": "aus + pays ; la Suisse garde son article : aus der Schweiz."},
            {"type": "traduction", "question": "Traduis en allemand : « Je parle un peu allemand. »",
             "reponses": ["Ich spreche ein bisschen Deutsch"],
             "explication": "ein bisschen = un peu."},
            {"type": "qcm", "question": "Que signifie « fließend » ?",
             "choix": ["lentement", "couramment", "difficilement"],
             "bonne": 1, "explication": "fließend = couramment, avec fluidité."},
            {"type": "complete", "question": "Complète : « Wie sagt man das ___ Deutsch? » (en allemand)",
             "reponses": ["auf"], "explication": "La formule est « auf Deutsch »."},
            {"type": "qcm", "question": "Quel pays s'emploie avec l'article ?",
             "choix": ["Frankreich", "Italien", "die Türkei"],
             "bonne": 2, "explication": "La Turquie garde l'article : aus der Türkei."},
            {"type": "traduction", "question": "Traduis en allemand : « Parlez-vous anglais ? »",
             "reponses": ["Sprechen Sie Englisch"],
             "explication": "Verbe en tête pour la question, vouvoiement."},
            {"type": "qcm", "question": "Quelle est la langue maternelle en allemand ?",
             "choix": ["die Muttersprache", "die Fremdsprache", "die Aussprache"],
             "bonne": 0, "explication": "Mutter = mère, Sprache = langue."},
            {"type": "complete", "question": "Complète : « Ich ___ nur wenig Deutsch. » (je comprends)",
             "reponses": ["verstehe"], "explication": "verstehen : ich verstehe."},
            {"type": "traduction", "question": "Traduis en allemand : « Parlez plus lentement. »",
             "reponses": ["Sprechen Sie bitte langsamer", "Sprechen Sie langsamer"],
             "explication": "langsamer = plus lentement."},
            {"type": "qcm", "question": "Comment dit-on « le sud » ?",
             "choix": ["der Norden", "der Süden", "der Osten"],
             "bonne": 1, "explication": "Süden = sud."},
            {"type": "complete", "question": "Complète : « In Deutschland ___ man Deutsch. » (on parle)",
             "reponses": ["spricht"], "explication": "man spricht = on parle (3e personne du singulier)."},
            {"type": "traduction", "question": "Traduis en allemand : « J'apprends l'allemand. »",
             "reponses": ["Ich lerne Deutsch"],
             "explication": "lernen + langue, sans article."},
        ],
    },

    # =====================================================================
    # A1.1 — THÈME 4 : personnes et loisirs
    # =====================================================================
    {
        "cle": "a1-24", "niveau": "A1", "ordre": 24, "minutes": 20,
        "titre": "Personnes et loisirs",
        "objectif": ("Décrire une personne, parler de ses loisirs et demander à "
                     "quelqu'un ce qu'il aime faire."),
        "explication": (
            "Décrire quelqu'un, c'est enchaîner un nom, un adjectif et un "
            "verbe : « Mein Bruder ist sehr sportlich ». Parler de ses loisirs "
            "demande trois verbes — mögen, gern, spielen — et un vocabulaire "
            "précis des activités."
        ),
        "cours": [
            {"titre": "1. Décrire une personne : l'ordre des informations",
             "paragraphes": [
                 "Une description utile va du général au particulier : d'abord "
                 "le lien (das ist mein Bruder), puis l'âge, puis le physique "
                 "et le caractère. En allemand, l'adjectif attribut se place "
                 "après le verbe, sans terminaison : « Er ist groß » (il est "
                 "grand), « Sie ist freundlich » (elle est aimable).",
                 "Les adjectifs de caractère les plus fréquents : nett "
                 "(gentil), freundlich (aimable), ruhig (calme), lustig "
                 "(drôle), schüchtern (timide), fleißig (travailleur), faul "
                 "(paresseux), zuverlässig (fiable).",
                 "Pour parler du physique : groß / klein (grand / petit), "
                 "schlank (mince), kräftig (robuste), die Haare (les cheveux), "
                 "die Augen (les yeux). Attention : les parties du corps sont "
                 "pluriel quand elles vont par paire.",
             ]},
            {"titre": "2. Les occupations : jouer, faire, aller",
             "tableau": {
                 "entetes": ["Verbe", "Ce qu'il introduit", "Exemple"],
                 "lignes": [
                     ["spielen", "un sport, un jeu, un instrument", "Ich spiele Fußball."],
                     ["machen", "une activité, un sport, la cuisine", "Wir machen Sport."],
                     ["gehen + infinitif", "une activité où l'on se déplace", "Sie geht schwimmen."],
                     ["treffen", "des personnes", "Ich treffe meine Freunde."],
                     ["hören / sehen", "la musique, un film, une série", "Er hört Musik."],
                     ["lesen / malen", "un livre, un dessin", "Sie liest gern."],
                 ]},
             "paragraphes": [
                 "Trois verbes suffisent pour presque tous les loisirs : "
                 "spielen (jouer), machen (faire) et gehen (aller). « Ich "
                 "spiele Fußball », « Ich mache Sport », « Ich gehe schwimmen ».",
                 "Certaines activités se construisent avec un verbe à "
                 "l'infinitif : schwimmen gehen (aller nager), einkaufen gehen "
                 "(aller faire les courses), spazieren gehen (aller se "
                 "promener). C'est une structure très fréquente, à connaître "
                 "telle quelle.",
                 "Les noms de sports sont masculins quand ils viennent de "
                 "l'anglais : der Fußball, der Basketball, der Volleyball. Les "
                 "activités en -en sont neutres ou féminins : das Schwimmen, "
                 "die Musik.",
             ]},
            {"titre": "3. Exprimer ses goûts : mögen, gern, lieber",
             "paragraphes": [
                 "« Gern » est l'adverbe de la préférence ; il se place juste "
                 "après le verbe : « Ich lese gern » (j'aime lire). Le verbe "
                 "« mögen » (aimer) se conjugue irrégulièrement : ich mag, du "
                 "magst, er mag, wir mögen.",
                 "Le comparatif de préférence est « lieber » (plutôt) et le "
                 "superlatif « am liebsten » (le plus). « Ich trinke gern Tee, "
                 "aber am liebsten trinke ich Kaffee » : je bois volontiers du "
                 "thé, mais ce que je préfère, c'est le café.",
                 "Pour la négation du goût : « Ich mag keinen Sport » (je "
                 "n'aime pas le sport) — « nicht » ne convient pas ici, il faut "
                 "« kein » devant un nom.",
             ]},
            {"titre": "4. Inviter et proposer une activité",
             "paragraphes": [
                 "Proposer : « Hast du Lust, ins Kino zu gehen? » (as-tu envie "
                 "d'aller au cinéma ?), « Wollen wir zusammen essen? » (on mange "
                 "ensemble ?). Ces deux formules sont la base des invitations.",
                 "Accepter : « Ja, gern! » (oui, volontiers), « Gute Idee! », "
                 "« Das passt mir gut » (cela me convient). Refuser poliment : "
                 "« Leider habe ich keine Zeit » (malheureusement je n'ai pas "
                 "le temps), « Vielleicht ein andermal » (peut-être une autre "
                 "fois).",
             ]},
            {"titre": "5. Exemples commentés",
             "exemples": [
                 ["Das ist meine Schwester. Sie ist 19 und sehr sportlich.",
                  "Voici ma sœur. Elle a 19 ans et elle est très sportive.", "description en deux phrases"],
                 ["Ich spiele gern Gitarre, aber ich singe nicht gern.",
                  "J'aime jouer de la guitare, mais je n'aime pas chanter.", "gern / nicht gern"],
                 ["Am Wochenende gehe ich oft schwimmen.",
                  "Le week-end, je vais souvent nager.", "aller + infinitif"],
                 ["Mein Bruder ist ein bisschen schüchtern.",
                  "Mon frère est un peu timide.", "adjectif attribut"],
                 ["Hast du Lust, morgen ins Kino zu gehen?",
                  "As-tu envie d'aller au cinéma demain ?", "invitation"],
                 ["Ich mag keinen Fußball, ich lese lieber.",
                  "Je n'aime pas le football, je préfère lire.", "kein + comparatif de préférence"],
                 ["Meine Eltern hören gern Musik.",
                  "Mes parents aiment écouter de la musique.", "gern après le verbe"],
                 ["Was machst du in deiner Freizeit?",
                  "Que fais-tu pendant ton temps libre ?", "question classique"],
             ]},
            {"titre": "6. Points de vigilance",
             "puces": [
                 "« Ich spiele gern Fußball » : gern après le verbe, jamais en fin de phrase.",
                 "Ne dites pas « Ich mag Sport nicht » ; préférez « Ich mag keinen Sport ».",
                 "« gehen » + infinitif ne prend pas « zu » : Ich gehe schwimmen, pas « Ich gehe zu schwimmen ».",
                 "L'adjectif attribut reste invariable : « Die Kinder sind nett », pas « nette ».",
                 "Pour l'âge de quelqu'un : « Sie ist 19 Jahre alt », avec sein.",
             ]},
        ],
        "vocabulaire": [
            ("die Freizeit", "le temps libre", "di fraïtsaït"),
            ("der Sport", "le sport", "dèr chport"),
            ("die Musik", "la musique", "di mouzik"),
            ("das Kino", "le cinéma", "dass kino"),
            ("lesen", "lire", "lézèn"),
            ("singen", "chanter", "zingèn"),
            ("tanzen", "danser", "tantsèn"),
            ("spazieren gehen", "se promener", "chpatsirèn guéèn"),
            ("der Freund", "l'ami", "dèr froïnt"),
            ("die Freundin", "l'amie", "di froïndin"),
            ("nett", "gentil", "nèt"),
            ("schüchtern", "timide", "choukhèrn"),
            ("fleißig", "travailleur", "flaïssikh"),
            ("faul", "paresseux", "faoul"),
            ("gern", "volontiers", "guèrn"),
            ("Hast du Lust?", "As-tu envie ?", "hast dou loust"),
        ],
        "phrases": [
            ("In meiner Freizeit lese ich gern Romane.",
             "Pendant mon temps libre, j'aime lire des romans.", "in maïnèr fraïtsaït lézè ikh guèrn romànè"),
            ("Was machst du gern am Wochenende?",
             "Que fais-tu volontiers le week-end ?", "vass makhst dou guèrn am vokhèntè"),
            ("Ich spiele Fußball mit meinen Freunden.",
             "Je joue au football avec mes amis.", "ikh chpilè foussbal mit maïnèn froïndèn"),
            ("Meine Schwester ist sehr freundlich und lustig.",
             "Ma sœur est très aimable et drôle.", "maïnè chvèstèr ist zér froïntlikh ount loustikh"),
            ("Wir gehen heute Abend ins Kino.",
             "Nous allons au cinéma ce soir.", "vir guéèn hoïtè abènt ins kino"),
            ("Ich habe leider keine Zeit.",
             "Je n'ai malheureusement pas le temps.", "ikh habè laïdèr kaïnè tsaït"),
            ("Hast du Lust, mitzukommen?",
             "As-tu envie de venir avec nous ?", "hast dou loust, mitsoukomèn"),
            ("Er hört gern Musik, aber er tanzt nicht gern.",
             "Il aime écouter de la musique, mais il n'aime pas danser.", "èr heurt guèrn mouzik, abèr èr tantst nikht guèrn"),
            ("Sie ist eine zuverlässige Kollegin.",
             "C'est une collègue fiable.", "zi ist aïnè tsoufèrlèssigè koléguin"),
        ],
        "exercices": [
            {"type": "complete", "question": "Complète : « Ich lese ___ Bücher. » (volontiers)",
             "reponses": ["gern"], "explication": "gern se place juste après le verbe conjugué."},
            {"type": "qcm", "question": "Comment dire « Je n'aime pas le sport » ?",
             "choix": ["Ich mag nicht Sport.", "Ich mag keinen Sport.", "Ich mag Sport nicht kein."],
             "bonne": 1, "explication": "Devant un nom, la négation est « kein » : keinen Sport."},
            {"type": "traduction", "question": "Traduis en allemand : « J'aime lire. »",
             "reponses": ["Ich lese gern"],
             "explication": "gern exprime le goût."},
            {"type": "qcm", "question": "Quelle structure est correcte ?",
             "choix": ["Ich gehe zu schwimmen.", "Ich gehe schwimmen.", "Ich gehe schwimmen zu."],
             "bonne": 1, "explication": "gehen + infinitif, sans « zu »."},
            {"type": "complete", "question": "Complète : « Er ___ gern Musik. » (il écoute)",
             "reponses": ["hört", "hoert"], "explication": "hören : er hört."},
            {"type": "traduction", "question": "Traduis en allemand : « As-tu envie d'aller au cinéma ? »",
             "reponses": ["Hast du Lust, ins Kino zu gehen", "Hast du Lust ins Kino zu gehen"],
             "explication": "Hast du Lust, … zu gehen?"},
            {"type": "qcm", "question": "Quel adjectif signifie « fiable » ?",
             "choix": ["faul", "zuverlässig", "schüchtern"],
             "bonne": 1, "explication": "zuverlässig = fiable ; faul = paresseux."},
            {"type": "complete", "question": "Complète : « Sie ist 19 Jahre ___. » (âgée)",
             "reponses": ["alt"], "explication": "L'âge s'exprime avec sein … Jahre alt."},
            {"type": "traduction", "question": "Traduis en allemand : « Je joue au football. »",
             "reponses": ["Ich spiele Fußball", "Ich spiele Fussball"],
             "explication": "spielen + sport, sans article."},
            {"type": "qcm", "question": "Que répond-on pour accepter une invitation ?",
             "choix": ["Leider keine Zeit.", "Ja, gern!", "Das ist falsch."],
             "bonne": 1, "explication": "« Ja, gern! » = oui, volontiers."},
            {"type": "complete", "question": "Complète : « Am Wochenende ___ ich oft spazieren. » (je vais)",
             "reponses": ["gehe"], "explication": "gehen : ich gehe spazieren."},
            {"type": "traduction", "question": "Traduis en allemand : « Elle est très gentille. »",
             "reponses": ["Sie ist sehr nett"],
             "explication": "L'adjectif attribut reste invariable."},
            {"type": "qcm", "question": "Quel est le comparatif de préférence de « gern » ?",
             "choix": ["am liebsten", "lieber", "gerner"],
             "bonne": 1, "explication": "gern → lieber → am liebsten."},
        ],
    },
]
