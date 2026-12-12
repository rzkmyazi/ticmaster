# -*- coding: utf-8 -*-
"""Plateformes de révision — p1 à p4.

Quatre haltes dans le parcours, placées après les chapitres 3, 6, 9 et 12.
Une plateforme n'apprend rien de neuf : elle **rebrasse** ce qui précède,
sous un angle différent, pour consolider avant d'avancer.

Ancrage dans le manuel de référence (Netzwerk neu A1) :

* **p1** — page 38, après le chapitre 3 ;
* **p2** — page 74, après le chapitre 6 ;
* **p3** — page 110, avec la chanson « Like, like » et les Wohntypen ;
* **p4** — page 146, avec le jeu « eine Reise durch D-A-CH ».

**Contenu original.** Les exercices sont écrits pour TIC MASTER ; le thème de
chaque plateforme suit celui du manuel.
"""

MODULES = [
    # =======================================================================
    {
        "cle": "p1",
        "numero": 101,
        "genre": "revision",
        "couvre": "1,2,3",
        "titre_de": "Plattform 1 — Guten Tag, Freunde und Hamburg",
        "titre_fr": "Plateforme 1 — Salutations, amis et Hambourg",
        "resume_fr": (
            "Première halte après trois chapitres : se présenter, parler de "
            "ses loisirs et de sa semaine, décrire une ville et s'y orienter. "
            "On rebrasse sans rien ajouter de neuf."
        ),
        "objectifs": [
            "Se présenter et présenter quelqu'un.",
            "Parler de ses loisirs et de ses rendez-vous.",
            "Employer les articles, le pluriel et les verbes irréguliers.",
            "Décrire une ville et demander son chemin.",
        ],
        "grammaire": (
            "Articles der / das / die\n"
            "Pluriel des noms\n"
            "Verbes irréguliers au présent\n"
            "Ja-/Nein-Frage et W-Frage\n"
            "Impératif avec Sie\n"
            "Adjectif avec sein"
        ),
        "lecons": [
            {
                "cle": "p1-l01",
                "ordre": 1,
                "minutes": 28,
                "titre_de": "Rückblick 1 — Bekanntschaft und Alltag",
                "titre_fr": "Révision 1 — Faire connaissance et le quotidien",
                "objectifs": [
                    "Réviser les formules de salutation et de présentation.",
                    "Revoir les articles et le pluriel.",
                    "Consolider les verbes irréguliers au présent.",
                ],
                "intro": (
                    "Cette première plateforme ne présente aucun point nouveau. "
                    "Elle reprend les trois premiers chapitres sous forme de "
                    "**situations** : une rencontre, une semaine ordinaire, une "
                    "ville à visiter. L'objectif est de vérifier que les "
                    "automatismes sont là — pas de découvrir."
                ),
                "explication": [
                    {
                        "titre": "1. Begrüßung und Vorstellung — le bilan",
                        "texte": (
                            "| Registre | Salutation | Présentation |\n|---|---|---|\n"
                            "| **Formel** | Guten Tag! | Ich heiße… / Mein Name ist… |\n"
                            "| **Familier** | Hallo! | Ich bin… |\n"
                            "| **Matin** | Guten Morgen! | — |\n"
                            "| **Soir** | Guten Abend! | — |\n"
                            "| **Départ** | Auf Wiedersehen! | Tschüs! (familier) |\n\n"
                            "**Les trois questions de la rencontre** :\n"
                            "1. *Wie heißen Sie?* — Comment vous appelez-vous ?\n"
                            "2. *Woher kommen Sie?* — D'où venez-vous ?\n"
                            "3. *Wo wohnen Sie?* — Où habitez-vous ?\n\n"
                            "**Le vouvoiement** : *Sie* prend toujours une majuscule "
                            "quand il désigne la personne à qui l'on parle. Le verbe "
                            "se conjugue comme la 3e personne du pluriel : *Woher "
                            "**kommen** Sie?*\n\n"
                            "**Erreur à ne plus faire** : *Ich bin gut* ne signifie "
                            "pas « je vais bien » mais « je suis bon ». On dit "
                            "***Mir geht es gut***."
                        ),
                    },
                    {
                        "titre": "2. Artikel und Plural — le point clé",
                        "texte": (
                            "| Article | Pluriel | Exemple |\n|---|---|---|\n"
                            "| **der** | die | der Tisch → die Tische |\n"
                            "| **das** | die | das Buch → die Bücher |\n"
                            "| **die** | die | die Frau → die Frauen |\n\n"
                            "**Les cinq terminaisons du féminin pluriel** :\n"
                            "- **-n** : die Jacke → die Jacken\n"
                            "- **-en** : die Frau → die Frauen\n"
                            "- **-nen** : die Lehrerin → die Lehrerinnen\n"
                            "- **-er** avec umlaut : das Haus → die Häuser\n"
                            "- **-e** avec umlaut : der Stuhl → die Stühle\n\n"
                            "**Les mots en -er ne changent pas** : der Lehrer → die "
                            "Lehrer, das Zimmer → die Zimmer.\n\n"
                            "**Rappel** : le genre s'apprend avec le mot. Il n'y a "
                            "pas de règle infaillible — sauf pour les terminaisons "
                            "typiques : **-ung, -heit, -keit, -schaft** sont "
                            "toujours féminins ; **-chen, -lein** toujours neutres."
                        ),
                    },
                    {
                        "titre": "3. Unregelmäßige Verben — la liste de survie",
                        "texte": (
                            "| Infinitif | ich | du | er/sie |\n|---|---|---|---|\n"
                            "| **sein** | bin | bist | ist |\n"
                            "| **haben** | habe | hast | hat |\n"
                            "| **werden** | werde | wirst | wird |\n"
                            "| **sprechen** | spreche | **sprichst** | **spricht** |\n"
                            "| **lesen** | lese | **liest** | **liest** |\n"
                            "| **fahren** | fahre | **fährst** | **fährt** |\n"
                            "| **essen** | esse | **isst** | **isst** |\n"
                            "| **nehmen** | nehme | **nimmst** | **nimmt** |\n\n"
                            "**La règle** : le changement de voyelle ne touche que "
                            "**du** et **er/sie/es**. À *ich* et au pluriel, la "
                            "forme reste régulière.\n\n"
                            "**L'exception** : *sein* change partout (bin, bist, "
                            "ist, sind, seid, sind)."
                        ),
                    },
                    {
                        "titre": "4. Wortschatz — les trois thèmes réunis",
                        "texte": (
                            "**Se présenter** : der Name, der Beruf, das Alter, der "
                            "Familienstand, die Adresse, die Telefonnummer.\n\n"
                            "**Les loisirs** : das Hobby, der Sport, die Musik, ins "
                            "Kino gehen, Freunde treffen, lesen, schwimmen.\n\n"
                            "**La ville** : der Bahnhof, die Kirche, das Museum, der "
                            "Markt, die Straße, der Platz, die Altstadt.\n\n"
                            "| Question | Réponse type |\n|---|---|\n"
                            "| Was ist Ihr Hobby? | Ich spiele gern Fußball. |\n"
                            "| Wo wohnen Sie? | Ich wohne in Antananarivo. |\n"
                            "| Wie alt bist du? | Ich bin dreißig Jahre alt. |\n\n"
                            "**Rappel** : l'âge s'énonce avec **sein**, jamais "
                            "*haben* : *Ich **bin** dreißig*, pas *Ich habe dreißig*."
                        ),
                    },
                    {
                        "titre": "5. Wie wiederholt man? — la méthode",
                        "texte": (
                            "Une plateforme ne sert à rien si l'on se contente de "
                            "relire. Trois gestes valent mieux qu'une relecture :\n\n"
                            "**1. Réciter à voix haute** — reprendre les formules de "
                            "salutation et les questions, sans regarder. Ce qui ne "
                            "revient pas est ce qu'il faut revoir.\n\n"
                            "**2. Écrire de mémoire** — la conjugaison de *sein*, "
                            "*haben* et de trois verbes irréguliers, puis comparer. "
                            "L'écart entre ce qu'on croyait savoir et ce qu'on a "
                            "écrit est l'information la plus utile.\n\n"
                            "**3. Se mettre en situation** — jouer le dialogue de la "
                            "rencontre en changeant les prénoms, les villes, les "
                            "métiers. Une phrase apprise par cœur ne sert qu'une "
                            "fois ; une phrase transformée sert toujours.\n\n"
                            "**Le test de sortie** : tenir trois minutes de "
                            "présentation sans notes, en employant les articles "
                            "corrects et le pluriel. Si l'article hésite, le genre "
                            "n'est pas su — c'est le signal."
                        ),
                    },
                ],
                "prononciation": {
                    "titre": "Prononciation — les sons du bilan",
                    "points": [
                        {"son": "Umlaut ä / ö / ü",
                         "explication": "Les trois voyelles arrondies : ä ouvert, ö et ü avec les lèvres en avant.",
                         "exemples": ["fünfundzwanzig → FÜNF-ount-tsvan-tsikh",
                                      "möchten → MÖKH-ten", "Mädchen → MÈT-khen"]},
                        {"son": "ch après a/o/u", "explication": "Son dur, comme la jota espagnole.",
                         "exemples": ["Bach → bakh", "die Woche → dii VO-khe",
                                      "das Buch → das boukh"]},
                        {"son": "ch après e/i", "explication": "Son doux, proche du « ch » de « ich ».",
                         "exemples": ["ich → ikh", "die Kirche → dii KIR-khe",
                                      "sprechen → CHPRÈ-khen"]},
                        {"son": "s initial", "explication": "Se prononce « ch » devant une voyelle.",
                         "exemples": ["die Straße → dii CHTRA-se", "der Sport → dèr CHPORT",
                                      "die Stadt → dii CHTAT"]},
                        {"son": "Zahlen", "explication": "Les nombres se disent à l'envers pour les unités et les dizaines.",
                         "exemples": ["25 → fünfundzwanzig (cinq-et-vingt)",
                                      "42 → zweiundvierzig", "100 → hundert"]},
                    ],
                },
                "vocabulaire": {
                    "titre": "Vocabulaire — la révision des trois chapitres",
                    "entrees": [
                        {"de": "Guten Tag!", "fr": "Bonjour ! (formel)",
                         "exemple": "Guten Tag, ich heiße Ravaka.", "exemple_fr": "Bonjour, je m'appelle Ravaka."},
                        {"de": "Ich heiße…", "fr": "je m'appelle…",
                         "exemple": "Ich heiße Tovo.", "exemple_fr": "Je m'appelle Tovo."},
                        {"de": "Woher kommen Sie?", "fr": "D'où venez-vous ?",
                         "exemple": "Woher kommen Sie? — Aus Madagaskar.",
                         "exemple_fr": "D'où venez-vous ? — De Madagascar."},
                        {"de": "der Beruf, -e", "fr": "le métier",
                         "exemple": "Was ist Ihr Beruf?", "exemple_fr": "Quel est votre métier ?"},
                        {"de": "der Familienstand", "fr": "la situation de famille",
                         "exemple": "Mein Familienstand? Verheiratet.", "exemple_fr": "Ma situation ? Marié."},
                        {"de": "das Hobby, -s", "fr": "le loisir",
                         "exemple": "Mein Hobby ist Musik.", "exemple_fr": "Mon loisir, c'est la musique."},
                        {"de": "gern / lieber / am liebsten", "fr": "volontiers / plutôt / de préférence",
                         "exemple": "Ich spiele am liebsten Fußball.",
                         "exemple_fr": "Ce que je préfère, c'est jouer au football."},
                        {"de": "der Montag", "fr": "lundi",
                         "exemple": "Am Montag habe ich frei.", "exemple_fr": "Lundi, je suis libre."},
                        {"de": "am Wochenende", "fr": "le week-end",
                         "exemple": "Am Wochenende treffe ich Freunde.",
                         "exemple_fr": "Le week-end, je vois des amis."},
                        {"de": "sich verabreden", "fr": "se donner rendez-vous",
                         "exemple": "Wir verabreden uns für acht Uhr.",
                         "exemple_fr": "Nous nous donnons rendez-vous à huit heures."},
                        {"de": "der Bahnhof, -̈e", "fr": "la gare",
                         "exemple": "Wo ist der Bahnhof?", "exemple_fr": "Où est la gare ?"},
                        {"de": "die Kirche, -n", "fr": "l'église",
                         "exemple": "Die Kirche ist alt.", "exemple_fr": "L'église est vieille."},
                        {"de": "das Museum, Museen", "fr": "le musée",
                         "exemple": "Das Museum ist geschlossen.", "exemple_fr": "Le musée est fermé."},
                        {"de": "die Altstadt", "fr": "la vieille ville",
                         "exemple": "Die Altstadt ist sehr schön.", "exemple_fr": "La vieille ville est très belle."},
                        {"de": "Wo ist…?", "fr": "Où est… ?",
                         "exemple": "Wo ist bitte der Markt?", "exemple_fr": "Où est le marché, s'il vous plaît ?"},
                        {"de": "Gehen Sie geradeaus.", "fr": "Allez tout droit.",
                         "exemple": "Gehen Sie geradeaus, dann rechts.", "exemple_fr": "Allez tout droit, puis à droite."},
                        {"de": "der Platz, -̈e", "fr": "la place",
                         "exemple": "Der Platz ist groß.", "exemple_fr": "La place est grande."},
                        {"de": "die Straße, -n", "fr": "la rue",
                         "exemple": "Die Straße ist laut.", "exemple_fr": "La rue est bruyante."},
                        {"de": "schön / groß / alt", "fr": "beau / grand / vieux",
                         "exemple": "Die Stadt ist schön.", "exemple_fr": "La ville est belle."},
                        {"de": "Verkehrsmittel", "fr": "les moyens de transport",
                         "exemple": "Welches Verkehrsmittel nimmst du?",
                         "exemple_fr": "Quel moyen de transport prends-tu ?"},
                        {"de": "der Bus, -se", "fr": "le bus",
                         "exemple": "Ich fahre mit dem Bus.", "exemple_fr": "Je prends le bus."},
                        {"de": "die U-Bahn, -en", "fr": "le métro",
                         "exemple": "Die U-Bahn fährt alle fünf Minuten.",
                         "exemple_fr": "Le métro passe toutes les cinq minutes."},
                        {"de": "zu Fuß gehen", "fr": "aller à pied",
                         "exemple": "Ich gehe zu Fuß zur Arbeit.", "exemple_fr": "Je vais au travail à pied."},
                        {"de": "der Stadtplan, -̈e", "fr": "le plan de la ville",
                         "exemple": "Haben Sie einen Stadtplan?", "exemple_fr": "Avez-vous un plan de la ville ?"},
                        {"de": "die Jahreszeit, -en", "fr": "la saison",
                         "exemple": "Der Herbst ist meine Lieblingsjahreszeit.",
                         "exemple_fr": "L'automne est ma saison préférée."},
                        {"de": "im Sommer", "fr": "en été",
                         "exemple": "Im Sommer fahren wir ans Meer.", "exemple_fr": "En été, nous allons à la mer."},
                    ],
                },
                "erreurs": [
                    {"faux": "Ich bin gut.", "juste": "Mir geht es gut.",
                     "pourquoi": "« Je vais bien » se dit mir geht es gut. Ich bin gut signifie « je suis bon »."},
                    {"faux": "Ich habe dreißig Jahre.", "juste": "Ich bin dreißig Jahre alt.",
                     "pourquoi": "L'âge s'exprime avec sein en allemand, jamais avec haben."},
                    {"faux": "Woher du kommst?", "juste": "Woher kommst du?",
                     "pourquoi": "Dans une question directe, le verbe conjugué vient en deuxième position."},
                    {"faux": "Die Buch ist neu.", "juste": "Das Buch ist neu.",
                     "pourquoi": "das Buch est neutre."},
                ],
                "dialogues": [
                    {
                        "titre": "Eine Begegnung im Deutschkurs",
                        "presentation": "Deux nouveaux élèves font connaissance. Tutoiement entre jeunes adultes.",
                        "lignes": [
                            {"qui": "Miora", "de": "Hallo! Ich bin Miora. Und du?", "fr": "Salut ! Je suis Miora. Et toi ?"},
                            {"qui": "Tahiry", "de": "Hallo, ich heiße Tahiry.", "fr": "Salut, je m'appelle Tahiry."},
                            {"qui": "Miora", "de": "Woher kommst du, Tahiry?", "fr": "D'où viens-tu, Tahiry ?"},
                            {"qui": "Tahiry", "de": "Aus Antananarivo. Und du?", "fr": "D'Antananarivo. Et toi ?"},
                            {"qui": "Miora", "de": "Ich komme aus Toamasina, aber ich wohne hier.", "fr": "Je viens de Toamasina, mais j'habite ici."},
                            {"qui": "Tahiry", "de": "Was machst du beruflich?", "fr": "Que fais-tu comme métier ?"},
                            {"qui": "Miora", "de": "Ich bin Lehrerin. Und du?", "fr": "Je suis enseignante. Et toi ?"},
                            {"qui": "Tahiry", "de": "Ich bin Student. Ich studiere Informatik.", "fr": "Je suis étudiant. J'étudie l'informatique."},
                            {"qui": "Miora", "de": "Und was machst du am Wochenende?", "fr": "Et que fais-tu le week-end ?"},
                            {"qui": "Tahiry", "de": "Ich spiele gern Fußball. Hast du auch Lust?", "fr": "J'aime jouer au football. Ça te dit aussi ?"},
                            {"qui": "Miora", "de": "Ja, gern! Dann verabreden wir uns für Samstag.", "fr": "Oui, volontiers ! Alors on se donne rendez-vous samedi."},
                        ],
                        "explications": [
                            {"expression": "Woher kommst du?", "sens": "D'où viens-tu ?", "note": "woher + aus pour l'origine. Tutoiement : kommst du."},
                            {"expression": "Was machst du beruflich?", "sens": "Que fais-tu comme métier ?", "note": "Formule standard pour demander le métier sans être direct : beruflich = professionnellement."},
                            {"expression": "Hast du Lust?", "sens": "Ça te dit ?", "note": "Lust haben = avoir envie. Suivi de la forme infinitive avec zu : Lust, Fußball zu spielen."},
                        ],
                    },
                    {
                        "titre": "In Hamburg — nach dem Weg fragen",
                        "presentation": "Un visiteur demande son chemin. Vouvoiement.",
                        "lignes": [
                            {"qui": "Der Tourist", "de": "Entschuldigung, wo ist der Bahnhof?", "fr": "Excusez-moi, où est la gare ?"},
                            {"qui": "Eine Frau", "de": "Der Bahnhof ist nicht weit. Gehen Sie geradeaus.", "fr": "La gare n'est pas loin. Allez tout droit."},
                            {"qui": "Der Tourist", "de": "Und dann?", "fr": "Et ensuite ?"},
                            {"qui": "Eine Frau", "de": "Dann links in die Hauptstraße.", "fr": "Ensuite à gauche dans la rue principale."},
                            {"qui": "Der Tourist", "de": "Wie lange dauert das zu Fuß?", "fr": "Combien de temps faut-il à pied ?"},
                            {"qui": "Eine Frau", "de": "Etwa zehn Minuten.", "fr": "Environ dix minutes."},
                            {"qui": "Der Tourist", "de": "Gibt es auch einen Bus?", "fr": "Y a-t-il aussi un bus ?"},
                            {"qui": "Eine Frau", "de": "Ja, die Linie fünf. Aber zu Fuß ist es schneller.", "fr": "Oui, la ligne cinq. Mais à pied, c'est plus rapide."},
                            {"qui": "Der Tourist", "de": "Dann gehe ich zu Fuß. Vielen Dank!", "fr": "Alors j'y vais à pied. Merci beaucoup !"},
                            {"qui": "Eine Frau", "de": "Gern. Schönen Tag noch!", "fr": "Volontiers. Bonne journée !"},
                        ],
                        "explications": [
                            {"expression": "Gehen Sie geradeaus", "sens": "Allez tout droit", "note": "Impératif de politesse : verbe + Sie. geradeaus = tout droit."},
                            {"expression": "Wie lange dauert das?", "sens": "Combien de temps cela prend-il ?", "note": "dauern = durer. On l'emploie pour un trajet, une visite, un film."},
                            {"expression": "Schönen Tag noch!", "sens": "Bonne journée !", "note": "Formule de congé très courante. Le noch ajoute « encore » — sous-entendu : pour le reste de la journée."},
                        ],
                    },
                ],
                "resume": (
                    "Trois chapitres en un : se présenter (**Ich heiße…**, **Woher "
                    "kommen Sie?**), parler de sa semaine et de ses loisirs "
                    "(**gern, lieber, am liebsten**, **sich verabreden**), décrire "
                    "et parcourir une ville (**der Bahnhof**, **Gehen Sie "
                    "geradeaus**). Les articles et le pluriel restent le point "
                    "faible à surveiller : ils se révisent mot par mot."
                ),
                "essentiel": [
                    "Guten Tag! · Hallo! · Auf Wiedersehen!",
                    "Ich heiße… · Woher kommen Sie?",
                    "Ich bin dreißig Jahre alt (sein)",
                    "sich verabreden · Hast du Lust?",
                    "der/das/die + pluriel die",
                    "Gehen Sie geradeaus, dann links.",
                ],
            },
        ],
        "exercices": [
            {
                "cle": "p1-ex01", "module_cle": "p1", "lecon_cle": "p1-l01",
                "type": "qcm", "difficulte": "decouverte",
                "consigne": "Révision des chapitres 1 à 3.",
                "questions": [
                    {"q": "Comment répond-on à « Wie geht es Ihnen? »",
                     "choix": ["Ich bin gut.", "Mir geht es gut.", "Ich habe gut.",
                               "Ich gehe gut."], "bonne": 1,
                     "explication": "Mir geht es gut = je vais bien. Ich bin gut signifie « je suis bon »."},
                    {"q": "Le pluriel de « das Buch » :",
                     "choix": ["die Buchs", "die Bücher", "die Buchen", "die Buche"], "bonne": 1,
                     "explication": "das Buch → die Bücher, avec umlaut et -er."},
                    {"q": "« Ich ___ dreißig Jahre alt. »",
                     "choix": ["habe", "bin", "ist", "hat"], "bonne": 1,
                     "explication": "L'âge s'exprime avec sein : ich bin dreißig."},
                    {"q": "Le contraire de « teuer » :",
                     "choix": ["groß", "günstig", "alt", "laut"], "bonne": 1,
                     "explication": "teuer (cher) ↔ günstig (avantageux)."},
                    {"q": "« Nous nous donnons rendez-vous à huit heures » :",
                     "choix": ["Wir verabreden uns um acht Uhr.",
                               "Wir verabreden um acht Uhr.",
                               "Wir uns verabreden um acht Uhr.",
                               "Wir haben verabreden um acht Uhr."],
                     "bonne": 0, "explication": "sich verabreden + pronom réfléchi : wir verabreden uns."},
                ],
                "points": 5,
            },
            {
                "cle": "p1-ex02", "module_cle": "p1", "lecon_cle": "p1-l01",
                "type": "complete", "difficulte": "entrainement",
                "consigne": "Complétez avec le verbe conjugué.",
                "questions": [
                    {"q": "Er ___ gern Fußball. (spielen)", "bonne": ["spielt"],
                     "explication": "3e personne du singulier : spielt."},
                    {"q": "___ du am Wochenende Zeit? (haben)", "bonne": ["Hast"],
                     "explication": "Question : verbe en tête. haben → hast."},
                    {"q": "Sie ___ aus Deutschland. (kommen)", "bonne": ["kommt"],
                     "explication": "Sie (vouvoiement) se conjugue comme la 3e personne du pluriel : kommen. Mais ici Sie = elle : kommt."},
                    {"q": "Am Montag ___ ich frei. (sein)", "bonne": ["bin"],
                     "explication": "ich bin."},
                    {"q": "Wo ___ der Bahnhof? (sein)", "bonne": ["ist"],
                     "explication": "3e personne du singulier : ist."},
                ],
                "points": 5,
            },
            {
                "cle": "p1-ex03", "module_cle": "p1", "lecon_cle": "p1-l01",
                "type": "appariement", "difficulte": "entrainement",
                "consigne": "Associez le mot allemand à sa traduction.",
                "questions": [
                    {"q": "der Bahnhof", "bonne": ["la gare"],
                     "explication": "der Bahnhof, pluriel die Bahnhöfe."},
                    {"q": "die Altstadt", "bonne": ["la vieille ville"],
                     "explication": "die Altstadt : le centre historique."},
                    {"q": "das Hobby", "bonne": ["le loisir"],
                     "explication": "das Hobby, pluriel die Hobbys."},
                    {"q": "die Kirche", "bonne": ["l'église"],
                     "explication": "die Kirche : féminin, pluriel die Kirchen."},
                    {"q": "der Beruf", "bonne": ["le métier"],
                     "explication": "der Beruf, pluriel die Berufe."},
                ],
                "points": 5,
            },
            {
                "cle": "p1-ex04", "module_cle": "p1", "lecon_cle": "p1-l01",
                "type": "correction", "difficulte": "consolidation",
                "consigne": "Corrigez les phrases.",
                "questions": [
                    {"q": "Ich bin gut heute.", "bonne": ["Mir geht es heute gut."],
                     "explication": "« Je vais bien » se dit mir geht es gut."},
                    {"q": "Ich habe fünfundzwanzig Jahre.", "bonne": ["Ich bin fünfundzwanzig Jahre alt."],
                     "explication": "L'âge emploie sein et l'adjectif alt."},
                    {"q": "Die Buch ist interessant.", "bonne": ["Das Buch ist interessant."],
                     "explication": "das Buch est neutre."},
                    {"q": "Woher du kommst?", "bonne": ["Woher kommst du?"],
                     "explication": "Question directe : verbe en deuxième position."},
                ],
                "points": 4,
            },
        ],
    },
    # =======================================================================
    {
        "cle": "p2",
        "numero": 102,
        "genre": "revision",
        "couvre": "4,5,6",
        "titre_de": "Plattform 2 — Essen, Familie und Freizeit",
        "titre_fr": "Plateforme 2 — Repas, famille et temps libre",
        "resume_fr": (
            "Deuxième halte : commander au restaurant, décrire sa famille et "
            "son logement, parler de son temps libre et raconter au passé. "
            "L'accent est mis sur l'accusatif et le parfait."
        ),
        "objectifs": [
            "Commander au restaurant et payer.",
            "Présenter sa famille et décrire son logement.",
            "Employer les modaux et les possessifs à l'accusatif.",
            "Raconter une activité au parfait.",
        ],
        "grammaire": (
            "Accusatif et articles définis / indéfinis\n"
            "Possessifs à l'accusatif\n"
            "Modalverben : können, müssen, wollen, dürfen\n"
            "Perfekt avec haben et sein\n"
            "Datif devant l'accusatif"
        ),
        "lecons": [
            {
                "cle": "p2-l01",
                "ordre": 1,
                "minutes": 28,
                "titre_de": "Rückblick 2 — Essen, Familie und Freizeit",
                "titre_fr": "Révision 2 — Repas, famille et temps libre",
                "objectifs": [
                    "Réviser l'accusatif et les possessifs.",
                    "Consolider les modaux.",
                    "Raconter une sortie au parfait.",
                ],
                "intro": (
                    "Les chapitres 4 à 6 ont introduit l'accusatif, les modaux et "
                    "le parfait — trois outils qui se croisent dans toute "
                    "conversation réelle. Cette plateforme les fait travailler "
                    "ensemble, dans des situations de repas, de famille et de "
                    "sortie."
                ),
                "explication": [
                    {
                        "titre": "1. Akkusativ — le bilan",
                        "texte": (
                            "À l'accusatif, **seul le masculin change** :\n\n"
                            "| Cas | Masculin | Neutre | Féminin | Pluriel |\n|---|---|---|---|---|\n"
                            "| Nominatif | **der** / ein | das / ein | die / eine | die / — |\n"
                            "| Accusatif | **den** / einen | das / ein | die / eine | die / — |\n\n"
                            "**Exemples** :\n"
                            "- *Ich nehme **den** Fisch.* (masculin)\n"
                            "- *Ich nehme **das** Schnitzel.* (neutre)\n"
                            "- *Ich nehme **die** Suppe.* (féminin)\n"
                            "- *Ich nehme **einen** Kaffee.* (indéfini masculin)\n\n"
                            "**Les possessifs suivent le même modèle** : mein / meinen, "
                            "dein / deinen, sein / seinen, ihr / ihren, unser / "
                            "unseren.\n"
                            "- *Wo ist **mein** Kaffee?* (nominatif)\n"
                            "- *Ich trinke **meinen** Kaffee.* (accusatif)"
                        ),
                    },
                    {
                        "titre": "2. Modalverben — la place du verbe",
                        "texte": (
                            "| Modal | Sens |\n|---|---|\n"
                            "| **können** | pouvoir (capacité) |\n"
                            "| **müssen** | devoir (nécessité) |\n"
                            "| **wollen** | vouloir |\n"
                            "| **dürfen** | avoir le droit |\n"
                            "| **mögen / möchten** | aimer / désirer |\n\n"
                            "**La Satzklammer** : le modal se conjugue en deuxième "
                            "position, l'infinitif va à la fin.\n"
                            "- *Ich **kann** heute nicht **kommen**.*\n"
                            "- *Wir **wollen** ins Restaurant **gehen**.*\n"
                            "- *Du **darfst** hier nicht **rauchen**.*\n\n"
                            "**Sans terminaison à ich et er/sie/es** : ich kann, er "
                            "kann — jamais *ich kanne*.\n\n"
                            "**Ne pas confondre** : *nicht müssen* (ne pas être "
                            "obligé) ≠ *nicht dürfen* (ne pas avoir le droit). "
                            "*Du musst nicht kommen* = tu n'es pas obligé ; *Du "
                            "darfst nicht kommen* = tu n'as pas le droit."
                        ),
                    },
                    {
                        "titre": "3. Perfekt — le récit d'une sortie",
                        "texte": (
                            "**Construction** : haben ou sein + participe passé en "
                            "fin de phrase.\n\n"
                            "| Infinitif | Participe | Auxiliaire |\n|---|---|---|\n"
                            "| essen | gegessen | haben |\n"
                            "| trinken | getrunken | haben |\n"
                            "| gehen | gegangen | sein |\n"
                            "| fahren | gefahren | sein |\n"
                            "| besuchen | besucht | haben |\n"
                            "| treffen | getroffen | haben |\n\n"
                            "**Exemple de récit** :\n"
                            "> *Am Samstag **habe** ich Freunde **getroffen**. Wir "
                            "**sind** ins Restaurant **gegangen** und **haben** "
                            "Fisch **gegessen**. Danach **haben** wir einen Kaffee "
                            "**getrunken**.*\n\n"
                            "**Rappel** : *treffen* est irrégulier et prend haben : "
                            "*getroffen*, jamais *getriftet*."
                        ),
                    },
                    {
                        "titre": "4. Familie und Wohnen — le vocabulaire",
                        "texte": (
                            "**La famille** : die Eltern, der Vater, die Mutter, "
                            "der Bruder, die Schwester, die Großeltern, der Sohn, "
                            "die Tochter, das Kind.\n\n"
                            "**Le logement** : die Wohnung, das Haus, das Zimmer, "
                            "die Küche, das Bad, der Balkon, der Garten, der "
                            "Aufzug.\n\n"
                            "**Situer** : *im Erdgeschoss* (rez-de-chaussée), *im "
                            "ersten Stock* (1er étage), *im Zentrum*, *am Rand* "
                            "(en périphérie), *in der Nähe von* (à proximité de).\n\n"
                            "**Formules** :\n"
                            "- *Ich wohne in einer Wohnung im dritten Stock.*\n"
                            "- *Meine Wohnung hat zwei Zimmer und einen Balkon.*\n"
                            "- *Wir haben einen kleinen Garten.*\n\n"
                            "**Point de civilisation** : en Allemagne, l'indication "
                            "de surface (*die Quadratmeter*) accompagne toujours une "
                            "annonce : *65 Quadratmeter, zwei Zimmer*."
                        ),
                    },
                    {
                        "titre": "5. Wie wiederholt man? — la méthode",
                        "texte": (
                            "Cette plateforme porte sur trois points qui se "
                            "confondent à l'usage : l'accusatif, les modaux et le "
                            "parfait.\n\n"
                            "**1. Séparer les questions** — pour l'accusatif, ne "
                            "travaillez que le masculin (den, einen, meinen) : "
                            "c'est le seul qui change. Pour le parfait, ne "
                            "travaillez que les verbes de mouvement : c'est le seul "
                            "cas où l'auxiliaire surprend.\n\n"
                            "**2. Raconter sa semaine** — cinq phrases au parfait, "
                            "une par jour. C'est l'exercice le plus rentable du "
                            "niveau A1 : il mobilise les verbes les plus fréquents "
                            "(*gehen, essen, trinken, treffen, kaufen*).\n\n"
                            "**3. Vérifier l'auxiliaire** — devant chaque participe, "
                            "poser la question : « y a-t-il un déplacement ? » Si "
                            "oui, *sein* ; sinon, *haben*.\n\n"
                            "**Le test de sortie** : raconter un week-end en six "
                            "phrases, dont deux au moins avec *sein*."
                        ),
                    },
                ],
                "prononciation": {
                    "titre": "Prononciation — repas et famille",
                    "points": [
                        {"son": "ie", "explication": "« ii » long, jamais « i-é ».",
                         "exemples": ["die Familie → dii fa-MI-li-e", "vier → fiir",
                                      "die Küche → dii KU-khe"]},
                        {"son": "eu / äu", "explication": "« oï », lèvres arrondies.",
                         "exemples": ["die Leute → dii LOÏ-te", "heute → HOÏ-te",
                                      "die Häuser → dii HOÏ-za"]},
                        {"son": "r final", "explication": "S'efface en « a » bref après une voyelle longue.",
                         "exemples": ["der Vater → dèr FA-ta", "die Mutter → dii MOUT-ta",
                                      "das Zimmer → das TSI-ma"]},
                        {"son": "ß", "explication": "Sifflante forte, comme « ss ».",
                         "exemples": ["die Straße → dii CHTRA-se", "groß → gross",
                                      "der Fuß → dèr fouss"]},
                        {"son": "ö", "explication": "« e » avec les lèvres arrondies en « o ».",
                         "exemples": ["die Brötchen → dii BRÖT-khen", "schön → chön",
                                      "die Wohnung → dii VO-noung"]},
                    ],
                },
                "vocabulaire": {
                    "titre": "Vocabulaire — repas, famille et logement",
                    "entrees": [
                        {"de": "die Speisekarte, -n", "fr": "la carte (menu)",
                         "exemple": "Die Speisekarte, bitte!", "exemple_fr": "La carte, s'il vous plaît !"},
                        {"de": "bestellen (bestellt)", "fr": "commander",
                         "exemple": "Ich möchte bestellen.", "exemple_fr": "Je voudrais commander."},
                        {"de": "Ich nehme…", "fr": "je prends…",
                         "exemple": "Ich nehme den Fisch.", "exemple_fr": "Je prends le poisson."},
                        {"de": "die Rechnung, -en", "fr": "l'addition",
                         "exemple": "Die Rechnung, bitte!", "exemple_fr": "L'addition, s'il vous plaît !"},
                        {"de": "zusammen / getrennt", "fr": "ensemble / séparément",
                         "exemple": "Zusammen oder getrennt?", "exemple_fr": "Ensemble ou séparément ?"},
                        {"de": "das Trinkgeld", "fr": "le pourboire",
                         "exemple": "Fünf bis zehn Prozent Trinkgeld.", "exemple_fr": "Cinq à dix pour cent de pourboire."},
                        {"de": "die Eltern (pl.)", "fr": "les parents",
                         "exemple": "Meine Eltern wohnen in Deutschland.",
                         "exemple_fr": "Mes parents habitent en Allemagne."},
                        {"de": "der Bruder, -̈", "fr": "le frère",
                         "exemple": "Ich habe einen Bruder.", "exemple_fr": "J'ai un frère."},
                        {"de": "die Schwester, -n", "fr": "la sœur",
                         "exemple": "Meine Schwester ist Ärztin.", "exemple_fr": "Ma sœur est médecin."},
                        {"de": "verheiratet / ledig", "fr": "marié / célibataire",
                         "exemple": "Ich bin ledig.", "exemple_fr": "Je suis célibataire."},
                        {"de": "die Wohnung, -en", "fr": "l'appartement",
                         "exemple": "Die Wohnung hat drei Zimmer.", "exemple_fr": "L'appartement a trois pièces."},
                        {"de": "das Zimmer, -", "fr": "la chambre, la pièce",
                         "exemple": "Das Zimmer ist groß.", "exemple_fr": "La pièce est grande."},
                        {"de": "die Küche, -n", "fr": "la cuisine",
                         "exemple": "Die Küche ist neu.", "exemple_fr": "La cuisine est neuve."},
                        {"de": "der Balkon, -s", "fr": "le balcon",
                         "exemple": "Wir haben einen Balkon.", "exemple_fr": "Nous avons un balcon."},
                        {"de": "das Erdgeschoss", "fr": "le rez-de-chaussée",
                         "exemple": "Die Wohnung ist im Erdgeschoss.", "exemple_fr": "L'appartement est au rez-de-chaussée."},
                        {"de": "die Miete, -n", "fr": "le loyer",
                         "exemple": "Die Miete ist hoch.", "exemple_fr": "Le loyer est élevé."},
                        {"de": "die Freizeit", "fr": "le temps libre",
                         "exemple": "In meiner Freizeit lese ich.", "exemple_fr": "Pendant mon temps libre, je lis."},
                        {"de": "das Kino, -s", "fr": "le cinéma",
                         "exemple": "Wir gehen ins Kino.", "exemple_fr": "Nous allons au cinéma."},
                        {"de": "die Einladung, -en", "fr": "l'invitation",
                         "exemple": "Danke für die Einladung!", "exemple_fr": "Merci pour l'invitation !"},
                        {"de": "sich freuen", "fr": "se réjouir",
                         "exemple": "Ich freue mich auf das Wochenende.",
                         "exemple_fr": "Je me réjouis du week-end."},
                        {"de": "das Frühstück", "fr": "le petit-déjeuner",
                         "exemple": "Zum Frühstück esse ich Brot.", "exemple_fr": "Au petit-déjeuner, je mange du pain."},
                        {"de": "das Mittagessen", "fr": "le déjeuner",
                         "exemple": "Das Mittagessen ist um zwölf.", "exemple_fr": "Le déjeuner est à midi."},
                        {"de": "das Abendessen", "fr": "le dîner",
                         "exemple": "Wir essen Abendessen um sieben.", "exemple_fr": "Nous dînons à sept heures."},
                        {"de": "gesund / ungesund", "fr": "sain / malsain",
                         "exemple": "Obst ist gesund.", "exemple_fr": "Les fruits sont sains."},
                        {"de": "die Hausarbeit", "fr": "le travail ménager",
                         "exemple": "Die Hausarbeit macht keinen Spaß.",
                         "exemple_fr": "Le travail ménager n'amuse pas."},
                        {"de": "aufräumen (räumt auf)", "fr": "ranger",
                         "exemple": "Ich muss mein Zimmer aufräumen.",
                         "exemple_fr": "Je dois ranger ma chambre."},
                    ],
                },
                "erreurs": [
                    {"faux": "Ich habe Hunger groß.", "juste": "Ich habe großen Hunger.",
                     "pourquoi": "L'adjectif épithète prend une terminaison : großer Hunger, à l'accusatif großen."},
                    {"faux": "Ich kann nicht kommen heute.", "juste": "Ich kann heute nicht kommen.",
                     "pourquoi": "L'infinitif reste en fin de phrase ; l'adverbe de temps se place avant lui."},
                    {"faux": "Ich habe im Kino gegangen.", "juste": "Ich bin ins Kino gegangen.",
                     "pourquoi": "gehen est un mouvement : auxiliaire sein, et direction → ins Kino."},
                    {"faux": "Ich habe dreißig Jahre.", "juste": "Ich bin dreißig Jahre alt.",
                     "pourquoi": "L'âge s'exprime avec sein."},
                ],
                "dialogues": [
                    {
                        "titre": "Im Restaurant — bestellen",
                        "presentation": "Deux amis commandent. Tutoiement avec le serveur, registre courant.",
                        "lignes": [
                            {"qui": "Der Kellner", "de": "Guten Abend! Haben Sie schon gewählt?", "fr": "Bonsoir ! Avez-vous déjà choisi ?"},
                            {"qui": "Voary", "de": "Noch nicht. Was empfehlen Sie?", "fr": "Pas encore. Que recommandez-vous ?"},
                            {"qui": "Der Kellner", "de": "Der Fisch ist heute sehr gut.", "fr": "Le poisson est très bon aujourd'hui."},
                            {"qui": "Voary", "de": "Dann nehme ich den Fisch.", "fr": "Alors je prends le poisson."},
                            {"qui": "Der Kellner", "de": "Mit Kartoffeln oder mit Reis?", "fr": "Avec des pommes de terre ou du riz ?"},
                            {"qui": "Voary", "de": "Mit Kartoffeln, bitte. Und einen Salat.", "fr": "Avec des pommes de terre, s'il vous plaît. Et une salade."},
                            {"qui": "Der Kellner", "de": "Und was trinken Sie?", "fr": "Et que buvez-vous ?"},
                            {"qui": "Voary", "de": "Ein Wasser, bitte.", "fr": "Une eau, s'il vous plaît."},
                            {"qui": "Der Kellner", "de": "Sehr gern. Guten Appetit!", "fr": "Très volontiers. Bon appétit !"},
                            {"qui": "Voary", "de": "Danke. Die Rechnung später, bitte.", "fr": "Merci. L'addition plus tard, s'il vous plaît."},
                        ],
                        "explications": [
                            {"expression": "Haben Sie schon gewählt?", "sens": "Avez-vous déjà choisi ?", "note": "wählen = choisir. Au parfait : hat gewählt."},
                            {"expression": "Was empfehlen Sie?", "sens": "Que recommandez-vous ?", "note": "empfehlen est irrégulier : er empfiehlt. Formule polie au restaurant."},
                            {"expression": "Guten Appetit!", "sens": "Bon appétit !", "note": "Se dit avant de manger, comme en français. À la fin du repas : Hat es geschmeckt?"},
                        ],
                    },
                    {
                        "titre": "Am Wochenende — was hast du gemacht?",
                        "presentation": "Deux collègues se racontent leur week-end. Tutoiement.",
                        "lignes": [
                            {"qui": "Fara", "de": "Und, was hast du am Wochenende gemacht?", "fr": "Alors, qu'as-tu fait ce week-end ?"},
                            {"qui": "Naivo", "de": "Ich habe Freunde getroffen.", "fr": "J'ai retrouvé des amis."},
                            {"qui": "Fara", "de": "Was habt ihr gemacht?", "fr": "Qu'avez-vous fait ?"},
                            {"qui": "Naivo", "de": "Wir sind ins Kino gegangen.", "fr": "Nous sommes allés au cinéma."},
                            {"qui": "Fara", "de": "Welchen Film habt ihr gesehen?", "fr": "Quel film avez-vous vu ?"},
                            {"qui": "Naivo", "de": "Einen französischen Film. Er war sehr gut.", "fr": "Un film français. Il était très bien."},
                            {"qui": "Fara", "de": "Und danach?", "fr": "Et après ?"},
                            {"qui": "Naivo", "de": "Wir haben noch ein Bier getrunken.", "fr": "Nous avons encore bu une bière."},
                            {"qui": "Fara", "de": "Das klingt schön. Ich war leider nur zu Hause.", "fr": "Ça a l'air bien. Moi, malheureusement, je suis restée à la maison."},
                            {"qui": "Naivo", "de": "Schade! Nächstes Wochenende kommst du mit.", "fr": "Dommage ! Le week-end prochain, tu viens avec nous."},
                        ],
                        "explications": [
                            {"expression": "Was hast du gemacht?", "sens": "Qu'as-tu fait ?", "note": "Parfait : hast … gemacht. Question type du lundi matin."},
                            {"expression": "Wir sind ins Kino gegangen", "sens": "Nous sommes allés au cinéma", "note": "gehen : mouvement → sein ; ins = in + das (accusatif)."},
                            {"expression": "Das klingt schön", "sens": "Ça a l'air bien", "note": "klingen = sonner. klingt + adjectif, comme l'anglais sounds."},
                        ],
                    },
                ],
                "resume": (
                    "Les chapitres 4 à 6 en une page : **l'accusatif** ne change "
                    "que le masculin (**den**, **einen**, **meinen**) ; les "
                    "**modaux** envoient l'infinitif à la fin ; le **parfait** "
                    "emploie **haben** sauf pour les mouvements (**sein**). Et dans "
                    "un restaurant, trois formules suffisent : *Was empfehlen "
                    "Sie?*, *Ich nehme…*, *Die Rechnung, bitte*."
                ),
                "essentiel": [
                    "den / einen / meinen (accusatif masculin)",
                    "Ich kann heute nicht kommen (infinitif à la fin)",
                    "nicht müssen ≠ nicht dürfen",
                    "Ich bin ins Kino gegangen (sein)",
                    "Die Rechnung, bitte! · Zusammen oder getrennt?",
                    "Ich habe Freunde getroffen (getroffen)",
                ],
            },
        ],
        "exercices": [
            {
                "cle": "p2-ex01", "module_cle": "p2", "lecon_cle": "p2-l01",
                "type": "qcm", "difficulte": "decouverte",
                "consigne": "Révision des chapitres 4 à 6.",
                "questions": [
                    {"q": "« Ich nehme ___ Fisch. »",
                     "choix": ["der", "den", "dem", "das"], "bonne": 1,
                     "explication": "Accusatif masculin : den Fisch."},
                    {"q": "Au restaurant, on dit :",
                     "choix": ["Die Rechnung, bitte!", "Das Rechnung, bitte!",
                               "Der Rechnung, bitte!", "Den Rechnung, bitte!"],
                     "bonne": 0, "explication": "die Rechnung est féminin, invariable à l'accusatif."},
                    {"q": "Quel auxiliaire pour « gehen » au parfait ?",
                     "choix": ["haben", "sein", "werden", "aucun"], "bonne": 1,
                     "explication": "gehen est un mouvement : ich bin gegangen."},
                    {"q": "« Du ___ hier nicht rauchen. » (interdiction)",
                     "choix": ["musst", "darfst", "kannst", "willst"], "bonne": 1,
                     "explication": "Interdiction = dürfen : du darfst nicht rauchen."},
                    {"q": "Le pluriel de « der Bruder » :",
                     "choix": ["die Bruders", "die Brüder", "die Brudern", "die Bruder"],
                     "bonne": 1, "explication": "der Bruder → die Brüder, avec umlaut."},
                ],
                "points": 5,
            },
            {
                "cle": "p2-ex02", "module_cle": "p2", "lecon_cle": "p2-l01",
                "type": "complete", "difficulte": "entrainement",
                "consigne": "Complétez au parfait.",
                "questions": [
                    {"q": "Ich habe Freunde ___ . (treffen)", "bonne": ["getroffen"],
                     "explication": "treffen est irrégulier : getroffen."},
                    {"q": "Wir sind ins Kino ___ . (gehen)", "bonne": ["gegangen"],
                     "explication": "gehen : gegangen, avec sein."},
                    {"q": "Er hat Fisch ___ . (essen)", "bonne": ["gegessen"],
                     "explication": "essen : gegessen."},
                    {"q": "Sie haben ein Bier ___ . (trinken)", "bonne": ["getrunken"],
                     "explication": "trinken : getrunken."},
                    {"q": "Ich bin nach Hause ___ . (fahren)", "bonne": ["gefahren"],
                     "explication": "fahren : gefahren, avec sein."},
                ],
                "points": 5,
            },
            {
                "cle": "p2-ex03", "module_cle": "p2", "lecon_cle": "p2-l01",
                "type": "vrai_faux", "difficulte": "entrainement",
                "consigne": "Vrai ou faux ?",
                "questions": [
                    {"q": "« Ich habe ins Kino gegangen. »", "bonne": False,
                     "explication": "gehen prend sein : ich bin ins Kino gegangen."},
                    {"q": "« Ich nehme einen Kaffee. »", "bonne": True,
                     "explication": "Accusatif masculin indéfini : einen Kaffee."},
                    {"q": "« Du musst nicht kommen » signifie « tu n'as pas le droit de venir ».",
                     "bonne": False,
                     "explication": "nicht müssen = ne pas être obligé. L'interdiction est nicht dürfen."},
                    {"q": "« Die Wohnung hat drei Zimmer. »", "bonne": True,
                     "explication": "Phrase correcte : haben pour la composition d'un logement."},
                    {"q": "« Ich bin dreißig Jahre. »", "bonne": False,
                     "explication": "Il manque alt : ich bin dreißig Jahre alt."},
                ],
                "points": 5,
            },
            {
                "cle": "p2-ex04", "module_cle": "p2", "lecon_cle": "p2-l01",
                "type": "traduction", "difficulte": "consolidation",
                "consigne": "Traduisez en allemand.",
                "questions": [
                    {"q": "« L'addition, s'il vous plaît. »",
                     "bonne": ["Die Rechnung, bitte.", "Die Rechnung, bitte"],
                     "explication": "die Rechnung est féminin."},
                    {"q": "« Nous sommes allés au cinéma. »",
                     "bonne": ["Wir sind ins Kino gegangen.", "Wir sind ins Kino gegangen"],
                     "explication": "sein + gegangen ; ins = in + das."},
                    {"q": "« Je ne peux pas venir aujourd'hui. »",
                     "bonne": ["Ich kann heute nicht kommen.", "Ich kann heute nicht kommen"],
                     "explication": "Modal en 2e position, infinitif à la fin."},
                    {"q": "« J'ai retrouvé des amis. »",
                     "bonne": ["Ich habe Freunde getroffen.", "Ich habe Freunde getroffen"],
                     "explication": "Parfait avec haben : getroffen."},
                ],
                "points": 4,
            },
        ],
    },
    # =======================================================================
    {
        "cle": "p3",
        "numero": 103,
        "genre": "revision",
        "couvre": "7,8,9",
        "titre_de": "Plattform 3 — Arbeit, Gesundheit und Wohnen",
        "titre_fr": "Plateforme 3 — Travail, santé et logement",
        "resume_fr": (
            "Troisième halte : le monde du travail, le corps et la santé, le "
            "logement. On y consolide le datif, l'impératif et les verbes de "
            "position. La chanson « Like, like » et les Wohntypen du manuel "
            "servent de point de départ."
        ),
        "objectifs": [
            "Parler de son travail et de son lieu de travail.",
            "Décrire un problème de santé chez le médecin.",
            "Décrire un logement et le situer.",
            "Employer stehen / liegen / hängen et l'impératif.",
        ],
        "grammaire": (
            "Artikel im Dativ\n"
            "mit + Dativ\n"
            "Imperativ mit du, ihr und Sie\n"
            "sollen / müssen / dürfen\n"
            "Wechselpräpositionen : Dativ et Akkusativ\n"
            "sein + Adjektiv"
        ),
        "lecons": [
            {
                "cle": "p3-l01",
                "ordre": 1,
                "minutes": 28,
                "titre_de": "Rückblick 3 — Arbeit, Gesundheit und Wohnen",
                "titre_fr": "Révision 3 — Travail, santé et logement",
                "objectifs": [
                    "Réviser le datif et ses prépositions.",
                    "Consolider l'impératif.",
                    "Décrire un logement avec les verbes de position.",
                ],
                "intro": (
                    "Les chapitres 7 à 9 tournent autour d'un même cas : le "
                    "**datif**. Il sert à dire où l'on travaille, ce qui fait mal, "
                    "où se trouve un meuble. Cette plateforme le fait travailler "
                    "dans trois situations concrètes — le bureau, le cabinet "
                    "médical, l'appartement."
                ),
                "explication": [
                    {
                        "titre": "1. Dativ — le bilan complet",
                        "texte": (
                            "| Cas | Masculin | Neutre | Féminin | Pluriel |\n|---|---|---|---|---|\n"
                            "| Nominatif | der / ein | das / ein | die / eine | die / — |\n"
                            "| Accusatif | den / einen | das / ein | die / eine | die / — |\n"
                            "| **Datif** | **dem / einem** | **dem / einem** | **der / einer** | **den** + -n |\n\n"
                            "**Deux particularités du datif** :\n"
                            "1. le masculin et le neutre ont **la même forme** : dem / einem ;\n"
                            "2. le pluriel ajoute **-n** au nom : *mit den Freund**en***.\n\n"
                            "**Les prépositions du datif** : *mit, nach, bei, seit, "
                            "von, zu, aus, gegenüber*.\n"
                            "- *Ich fahre **mit dem** Bus.*\n"
                            "- *Ich arbeite **bei** **einem** großen Unternehmen.*\n"
                            "- *Seit **einem** Jahr wohne ich hier.*\n\n"
                            "**Contractions** : bei + dem = beim · von + dem = vom · "
                            "zu + dem = zum · zu + der = zur · in + dem = im · an + "
                            "dem = am."
                        ),
                    },
                    {
                        "titre": "2. Wechselpräpositionen — Dativ ou Akkusativ",
                        "texte": (
                            "Neuf prépositions varient selon le mouvement : **an, "
                            "auf, hinter, in, neben, über, unter, vor, zwischen**.\n\n"
                            "| Question | Cas | Exemple |\n|---|---|---|\n"
                            "| **Wohin?** (mouvement) | accusatif | Ich stelle den Tisch **ins** Zimmer. |\n"
                            "| **Wo?** (position) | datif | Der Tisch steht **im** Zimmer. |\n\n"
                            "**Le couple de verbes** :\n"
                            "- **stellen / legen / hängen** (mouvement) → accusatif\n"
                            "- **stehen / liegen / hängen** (position) → datif\n\n"
                            "**Exemple décisif** :\n"
                            "- *Ich hänge das Bild **an die** Wand.* (je l'accroche)\n"
                            "- *Das Bild hängt **an der** Wand.* (il est accroché)\n\n"
                            "**Remarque** : hängen existe dans les deux camps — *hängte* "
                            
                        ),
                    },
                    {
                        "titre": "3. Imperativ — les trois formes",
                        "texte": (
                            "| Destinataire | Formation | Exemple |\n|---|---|---|\n"
                            "| **du** | radical sans -st | **Komm!** · **Nimm!** |\n"
                            "| **ihr** | radical en -t | **Kommt!** · **Nehmt!** |\n"
                            "| **Sie** | verbe + Sie | **Kommen Sie!** · **Nehmen Sie!** |\n\n"
                            "**Irréguliers** : sein → **Sei!** / **Seid!** / **Seien "
                            "Sie!** · haben → **Hab!** · werden → **Werde!**\n\n"
                            "**Au médecin** — c'est le contexte du chapitre 8 :\n"
                            "- *Nehmen Sie diese Tabletten dreimal täglich.*\n"
                            "- *Bleiben Sie drei Tage im Bett.*\n"
                            "- *Trinken Sie viel Wasser!*\n\n"
                            "**Adoucir** : *bitte* (*Komm bitte her*), *mal* (*Schau "
                            "mal*), ou une question (*Könnten Sie…?*)."
                        ),
                    },
                    {
                        "titre": "4. Arbeit und Gesundheit — le vocabulaire",
                        "texte": (
                            "**Le travail** : die Firma, das Büro, die Abteilung, "
                            "der Kollege, der Chef, die Besprechung, der Termin, "
                            "die Bewerbung, das Gehalt.\n\n"
                            "**La santé** : der Arzt, die Ärztin, die Praxis, der "
                            "Termin, das Rezept, die Tablette, die Apotheke, die "
                            "Krankenkasse.\n\n"
                            "**Le corps** : der Kopf, der Hals, der Bauch, der "
                            "Rücken, der Arm, das Bein, der Zahn, das Ohr.\n\n"
                            "**Les maux** :\n"
                            "- *Mein Kopf **tut** mir **weh**.* — J'ai mal à la tête.\n"
                            "- *Ich **habe** Fieber.* — J'ai de la fièvre.\n"
                            "- *Mir **ist** schlecht.* — J'ai mal au cœur.\n"
                            "- *Ich **fühle** mich nicht gut.* — Je ne me sens pas bien.\n\n"
                            "**Point de grammaire** : *wehtun* est séparable et "
                            "appelle le **datif** : *Mein Kopf tut **mir** weh.*"
                        ),
                    },
                    {
                        "titre": "5. Wie wiederholt man? — la méthode",
                        "texte": (
                            "Le datif ne s'apprend pas par la liste des "
                            "terminaisons : il s'apprend par les verbes et les "
                            "prépositions qui le déclenchent.\n\n"
                            "**1. Apprendre les déclencheurs** — *helfen, danken, "
                            "gefallen, passen, stehen, gehören, antworten, "
                            "gratulieren* ; puis *mit, nach, bei, seit, von, zu, "
                            "aus*. Si le déclencheur est connu, le cas suit "
                            "automatiquement.\n\n"
                            "**2. Opposer les paires** — *stellen / stehen*, "
                            "*legen / liegen*, *hängen / hängen*. Pour chacune, "
                            "poser la question *wohin?* ou *wo?* : la réponse donne "
                            "le cas, sans réfléchir.\n\n"
                            "**3. Décrire une pièce** — dix phrases avec les "
                            "verbes de position et les prépositions mixtes. C'est "
                            "l'exercice qui fait le plus progresser au chapitre 9.\n\n"
                            "**Le test de sortie** : décrire son salon en huit "
                            "phrases, avec au moins trois prépositions mixtes au "
                            "datif."
                        ),
                    },
                ],
                "prononciation": {
                    "titre": "Prononciation — travail et santé",
                    "points": [
                        {"son": "ie", "explication": "« ii » long.",
                         "exemples": ["die Miete → dii MI-te", "der Termin → dèr tèr-MIIN",
                                      "die Apotheke → dii a-po-TÉ-ke"]},
                        {"son": "ch dur / doux", "explication": "Dur après a/o/u, doux après e/i.",
                         "exemples": ["der Bauch → dèr baoukh", "die Küche → dii KU-khe",
                                      "die Besprechung → dii bé-CHPRÈ-khoung"]},
                        {"son": "r final", "explication": "S'efface en « a » bref.",
                         "exemples": ["der Arzt → dèr artst", "die Ärztin → dii ÈRTS-tin",
                                      "der Termin → dèr tèr-MIIN"]},
                        {"son": "ei", "explication": "« aï », toujours.",
                         "exemples": ["der Chef → dèr chèf", "die Bewerbung → dii bé-VÈR-boung",
                                      "das Gehalt → das gué-HALT"]},
                        {"son": "ü", "explication": "Lèvres en « ou », langue en « i ».",
                         "exemples": ["die Küche → dii KU-khe", "fünf → fünf",
                                      "müssen → MU-sen"]},
                    ],
                },
                "vocabulaire": {
                    "titre": "Vocabulaire — travail, santé et logement",
                    "entrees": [
                        {"de": "die Firma, Firmen", "fr": "l'entreprise",
                         "exemple": "Die Firma ist groß.", "exemple_fr": "L'entreprise est grande."},
                        {"de": "die Abteilung, -en", "fr": "le service",
                         "exemple": "Ich arbeite in der Abteilung für Marketing.",
                         "exemple_fr": "Je travaille au service marketing."},
                        {"de": "der Kollege, -n", "fr": "le collègue",
                         "exemple": "Mein Kollege ist krank.", "exemple_fr": "Mon collègue est malade."},
                        {"de": "die Besprechung, -en", "fr": "la réunion",
                         "exemple": "Die Besprechung ist um zehn.", "exemple_fr": "La réunion est à dix heures."},
                        {"de": "der Termin, -e", "fr": "le rendez-vous",
                         "exemple": "Ich habe einen Termin.", "exemple_fr": "J'ai un rendez-vous."},
                        {"de": "die Bewerbung, -en", "fr": "la candidature",
                         "exemple": "Ich schreibe eine Bewerbung.", "exemple_fr": "J'écris une candidature."},
                        {"de": "das Gehalt, -̈er", "fr": "le salaire",
                         "exemple": "Das Gehalt ist gut.", "exemple_fr": "Le salaire est bon."},
                        {"de": "der Arzt, -̈e", "fr": "le médecin",
                         "exemple": "Ich gehe zum Arzt.", "exemple_fr": "Je vais chez le médecin."},
                        {"de": "die Praxis, Praxen", "fr": "le cabinet médical",
                         "exemple": "Die Praxis ist heute zu.", "exemple_fr": "Le cabinet est fermé aujourd'hui."},
                        {"de": "der Kopf, -̈e", "fr": "la tête",
                         "exemple": "Mein Kopf tut weh.", "exemple_fr": "J'ai mal à la tête."},
                        {"de": "der Hals, -̈e", "fr": "la gorge, le cou",
                         "exemple": "Mein Hals ist entzündet.", "exemple_fr": "Ma gorge est enflammée."},
                        {"de": "der Bauch, -̈e", "fr": "le ventre",
                         "exemple": "Ich habe Bauchschmerzen.", "exemple_fr": "J'ai mal au ventre."},
                        {"de": "der Rücken, -", "fr": "le dos",
                         "exemple": "Mein Rücken tut weh.", "exemple_fr": "J'ai mal au dos."},
                        {"de": "das Fieber", "fr": "la fièvre",
                         "exemple": "Ich habe Fieber.", "exemple_fr": "J'ai de la fièvre."},
                        {"de": "wehtun (tut weh)", "fr": "faire mal",
                         "exemple": "Was tut Ihnen weh?", "exemple_fr": "Où avez-vous mal ?"},
                        {"de": "die Tablette, -n", "fr": "le comprimé",
                         "exemple": "Nehmen Sie zwei Tabletten.", "exemple_fr": "Prenez deux comprimés."},
                        {"de": "das Rezept, -e", "fr": "l'ordonnance",
                         "exemple": "Ich brauche ein Rezept.", "exemple_fr": "J'ai besoin d'une ordonnance."},
                        {"de": "die Apotheke, -n", "fr": "la pharmacie",
                         "exemple": "Die Apotheke ist um die Ecke.", "exemple_fr": "La pharmacie est au coin."},
                        {"de": "die Krankenkasse, -n", "fr": "l'assurance maladie",
                         "exemple": "Die Krankenkasse zahlt das.", "exemple_fr": "L'assurance maladie paie cela."},
                        {"de": "die Wohnung, -en", "fr": "l'appartement",
                         "exemple": "Die Wohnung ist hell.", "exemple_fr": "L'appartement est lumineux."},
                        {"de": "die Möbel (pl.)", "fr": "les meubles",
                         "exemple": "Die Möbel sind alt.", "exemple_fr": "Les meubles sont vieux."},
                        {"de": "der Schrank, -̈e", "fr": "l'armoire",
                         "exemple": "Der Schrank steht im Schlafzimmer.", "exemple_fr": "L'armoire est dans la chambre."},
                        {"de": "das Regal, -e", "fr": "l'étagère",
                         "exemple": "Das Regal hängt an der Wand.", "exemple_fr": "L'étagère est accrochée au mur."},
                        {"de": "der Teppich, -e", "fr": "le tapis",
                         "exemple": "Der Teppich liegt auf dem Boden.", "exemple_fr": "Le tapis est sur le sol."},
                        {"de": "die Wand, -̈e", "fr": "le mur",
                         "exemple": "An der Wand hängt ein Bild.", "exemple_fr": "Au mur est accroché un tableau."},
                        {"de": "der Boden, -̈", "fr": "le sol",
                         "exemple": "Der Boden ist aus Holz.", "exemple_fr": "Le sol est en bois."},
                    ],
                },
                "erreurs": [
                    {"faux": "Ich arbeite mit der Bus.", "juste": "Ich fahre mit dem Bus.",
                     "pourquoi": "mit appelle le datif : dem Bus. Et on ne « travaille » pas avec un bus."},
                    {"faux": "Ich stelle den Tisch in dem Zimmer.", "juste": "Ich stelle den Tisch ins Zimmer.",
                     "pourquoi": "stelle exprime un mouvement → accusatif : in das Zimmer = ins Zimmer."},
                    {"faux": "Mein Kopf tut weh mir.", "juste": "Mein Kopf tut mir weh.",
                     "pourquoi": "Le pronom datif se place avant l'adverbe weh : mir weh."},
                    {"faux": "Komm du her!", "juste": "Komm her!",
                     "pourquoi": "À l'impératif du tutoiement, le pronom du disparaît."},
                ],
                "dialogues": [
                    {
                        "titre": "Beim Arzt — was fehlt Ihnen?",
                        "presentation": "Un patient consulte. Vouvoiement médical.",
                        "lignes": [
                            {"qui": "Die Ärztin", "de": "Guten Tag. Was fehlt Ihnen denn?", "fr": "Bonjour. Qu'est-ce qui ne va pas ?"},
                            {"qui": "Rivo", "de": "Ich fühle mich nicht gut. Mein Kopf tut weh.", "fr": "Je ne me sens pas bien. J'ai mal à la tête."},
                            {"qui": "Die Ärztin", "de": "Seit wann haben Sie die Schmerzen?", "fr": "Depuis quand avez-vous ces douleurs ?"},
                            {"qui": "Rivo", "de": "Seit drei Tagen.", "fr": "Depuis trois jours."},
                            {"qui": "Die Ärztin", "de": "Haben Sie auch Fieber?", "fr": "Avez-vous aussi de la fièvre ?"},
                            {"qui": "Rivo", "de": "Ja, achtunddreißig Grad.", "fr": "Oui, trente-huit degrés."},
                            {"qui": "Die Ärztin", "de": "Das ist eine Erkältung. Nehmen Sie diese Tabletten.", "fr": "C'est un rhume. Prenez ces comprimés."},
                            {"qui": "Rivo", "de": "Wie oft?", "fr": "Combien de fois ?"},
                            {"qui": "Die Ärztin", "de": "Dreimal täglich, nach dem Essen.", "fr": "Trois fois par jour, après les repas."},
                            {"qui": "Rivo", "de": "Und muss ich zu Hause bleiben?", "fr": "Et dois-je rester à la maison ?"},
                            {"qui": "Die Ärztin", "de": "Ja, bleiben Sie zwei Tage im Bett und trinken Sie viel Wasser.", "fr": "Oui, restez deux jours au lit et buvez beaucoup d'eau."},
                        ],
                        "explications": [
                            {"expression": "Was fehlt Ihnen?", "sens": "Qu'est-ce qui ne va pas ?", "note": "Formule d'ouverture du médecin, avec Ihnen au datif. Littéralement : « que vous manque-t-il ? »"},
                            {"expression": "Seit wann?", "sens": "Depuis quand ?", "note": "seit + datif ; la réponse garde le même cas : seit drei Tagen."},
                            {"expression": "Bleiben Sie zwei Tage im Bett", "sens": "Restez deux jours au lit", "note": "Impératif de politesse ; im = in + dem (datif, position)."},
                        ],
                    },
                    {
                        "titre": "Die Wohnung besichtigen",
                        "presentation": "Une visite d'appartement. Vouvoiement avec le propriétaire.",
                        "lignes": [
                            {"qui": "Der Vermieter", "de": "Das ist die Wohnung. Sie ist achtzig Quadratmeter groß.", "fr": "Voici l'appartement. Il fait quatre-vingts mètres carrés."},
                            {"qui": "Lova", "de": "Sehr hell. Und wo ist die Küche?", "fr": "Très lumineux. Et où est la cuisine ?"},
                            {"qui": "Der Vermieter", "de": "Hier rechts. Die Küche ist neu.", "fr": "Ici à droite. La cuisine est neuve."},
                            {"qui": "Lova", "de": "Und das Schlafzimmer?", "fr": "Et la chambre ?"},
                            {"qui": "Der Vermieter", "de": "Am Ende des Flurs. Der Schrank steht schon drin.", "fr": "Au fond du couloir. L'armoire y est déjà."},
                            {"qui": "Lova", "de": "Gibt es auch einen Balkon?", "fr": "Y a-t-il aussi un balcon ?"},
                            {"qui": "Der Vermieter", "de": "Ja, neben dem Wohnzimmer.", "fr": "Oui, à côté du salon."},
                            {"qui": "Lova", "de": "Und wie hoch ist die Miete?", "fr": "Et combien s'élève le loyer ?"},
                            {"qui": "Der Vermieter", "de": "Neunhundert Euro, ohne Nebenkosten.", "fr": "Neuf cents euros, hors charges."},
                            {"qui": "Lova", "de": "Das ist ein bisschen viel. Kann man über den Preis sprechen?", "fr": "C'est un peu beaucoup. Peut-on parler du prix ?"},
                        ],
                        "explications": [
                            {"expression": "Sie ist achtzig Quadratmeter groß", "sens": "Il fait quatre-vingts mètres carrés", "note": "La surface se dit avec groß et l'adjectif après sein, invariable."},
                            {"expression": "Der Schrank steht schon drin", "sens": "L'armoire y est déjà", "note": "stehen pour un meuble en position verticale ; drin = darin, à l'intérieur."},
                            {"expression": "ohne Nebenkosten", "sens": "hors charges", "note": "die Nebenkosten = les charges locatives. ohne est suivi de l'accusatif."},
                        ],
                    },
                ],
                "resume": (
                    "Les chapitres 7 à 9 tiennent sur un cas : le **datif** "
                    "(**dem / der / den** + -n). Il commande *mit, nach, bei, seit, "
                    "von, zu, aus* et l'alternance des Wechselpräpositionen "
                    "(**wohin** = accusatif, **wo** = datif). L'impératif a trois "
                    "formes ; au médecin, c'est le vouvoiement qui domine. Et "
                    "**wehtun** + datif suffit à décrire presque tous les maux."
                ),
                "essentiel": [
                    "mit dem Bus · bei der Firma · zum Arzt",
                    "wohin → accusatif / wo → datif",
                    "stellen ↔ stehen · legen ↔ liegen · hängen",
                    "Komm! · Kommt! · Kommen Sie!",
                    "Mein Kopf tut mir weh (datif)",
                    "Nehmen Sie dreimal täglich…",
                ],
            },
        ],
        "exercices": [
            {
                "cle": "p3-ex01", "module_cle": "p3", "lecon_cle": "p3-l01",
                "type": "qcm", "difficulte": "decouverte",
                "consigne": "Révision des chapitres 7 à 9.",
                "questions": [
                    {"q": "« Ich fahre ___ Bus. »",
                     "choix": ["mit der", "mit dem", "mit den", "mit das"], "bonne": 1,
                     "explication": "der Bus est masculin, datif : dem Bus."},
                    {"q": "« Mein Kopf tut ___ weh. »",
                     "choix": ["mich", "mir", "ich", "mein"], "bonne": 1,
                     "explication": "wehtun appelle le datif : mir."},
                    {"q": "Où se place le verbe dans « Ich stelle den Tisch ins Zimmer » ?",
                     "choix": ["Accusatif", "Datif", "Nominatif", "Génitif"], "bonne": 0,
                     "explication": "stellen exprime un mouvement → accusatif : ins = in das."},
                    {"q": "L'impératif de « nehmen » (du) :",
                     "choix": ["Nehm!", "Nimm!", "Nehmen!", "Nimmst!"], "bonne": 1,
                     "explication": "nehmen est irrégulier : Nimm! (sans -st)."},
                    {"q": "« Ich arbeite ___ der Firma Bosch. »",
                     "choix": ["bei", "mit", "zu", "aus"], "bonne": 0,
                     "explication": "bei + entreprise : bei der Firma Bosch."},
                ],
                "points": 5,
            },
            {
                "cle": "p3-ex02", "module_cle": "p3", "lecon_cle": "p3-l01",
                "type": "complete", "difficulte": "entrainement",
                "consigne": "Complétez au datif.",
                "questions": [
                    {"q": "Ich fahre mit ___ Zug. (der)", "bonne": ["dem"],
                     "explication": "mit + datif masculin : dem Zug."},
                    {"q": "Sie wohnt seit ___ Jahr hier. (ein)", "bonne": ["einem"],
                     "explication": "seit + datif : einem Jahr."},
                    {"q": "Ich gehe zu ___ Arzt. (der)", "bonne": ["dem"],
                     "explication": "zu + dem = zum Arzt."},
                    {"q": "Das Bild hängt an ___ Wand. (die)", "bonne": ["der"],
                     "explication": "Position (wo?) → datif féminin : an der Wand."},
                    {"q": "Ich stelle das Bild an ___ Wand. (die)", "bonne": ["die"],
                     "explication": "Mouvement (wohin?) → accusatif : an die Wand."},
                ],
                "points": 5,
            },
            {
                "cle": "p3-ex03", "module_cle": "p3", "lecon_cle": "p3-l01",
                "type": "correction", "difficulte": "entrainement",
                "consigne": "Corrigez les phrases.",
                "questions": [
                    {"q": "Ich stelle den Tisch in dem Zimmer.", "bonne": ["Ich stelle den Tisch ins Zimmer."],
                     "explication": "Mouvement → accusatif : in das = ins."},
                    {"q": "Mein Kopf tut weh mir.", "bonne": ["Mein Kopf tut mir weh."],
                     "explication": "Le pronom datif précède weh."},
                    {"q": "Komm du her!", "bonne": ["Komm her!"],
                     "explication": "Le pronom du disparaît à l'impératif du singulier."},
                    {"q": "Ich arbeite mit der Bus.", "bonne": ["Ich fahre mit dem Bus."],
                     "explication": "mit + datif : dem Bus ; et le verbe est fahren."},
                ],
                "points": 4,
            },
            {
                "cle": "p3-ex04", "module_cle": "p3", "lecon_cle": "p3-l01",
                "type": "ordre", "difficulte": "consolidation",
                "consigne": "Remettez les mots dans l'ordre.",
                "questions": [
                    {"q": "weh / Kopf / mir / mein / tut",
                     "bonne": ["Mein Kopf tut mir weh."],
                     "explication": "Sujet + verbe + datif + adverbe."},
                    {"q": "Sie / drei / im / bleiben / Bett / Tage",
                     "bonne": ["Bleiben Sie drei Tage im Bett."],
                     "explication": "Impératif de politesse : verbe + Sie."},
                    {"q": "hängt / Wand / Bild / der / an / das",
                     "bonne": ["Das Bild hängt an der Wand."],
                     "explication": "Position → datif : an der Wand."},
                    {"q": "zum / ich / gehe / Arzt",
                     "bonne": ["Ich gehe zum Arzt."],
                     "explication": "zu + dem = zum."},
                ],
                "points": 4,
            },
        ],
    },
    # =======================================================================
    {
        "cle": "p4",
        "numero": 104,
        "genre": "revision",
        "couvre": "10,11,12",
        "titre_de": "Plattform 4 — Eine Reise durch D-A-CH",
        "titre_fr": "Plateforme 4 — Un voyage à travers l'Allemagne, l'Autriche et la Suisse",
        "resume_fr": (
            "Dernière halte du parcours : un jeu de piste à travers les trois "
            "pays germanophones. On y rebrasse tout — parfait, datif, "
            "interrogatifs, prépositions de temps — en parcourant D-A-CH : "
            "Deutschland, Austria, Confoederatio Helvetica."
        ),
        "objectifs": [
            "Réinvestir tout le parcours dans une situation nouvelle.",
            "Comparer trois pays germanophones.",
            "Raconter un itinéraire et justifier un choix.",
            "Réviser l'ensemble des points de grammaire A1.",
        ],
        "grammaire": (
            "Révision générale : cas, temps, modaux\n"
            "Perfekt et Präteritum\n"
            "Prépositions de lieu et de temps\n"
            "Wer / Wen / Wem / Was\n"
            "man et les questions indirectes"
        ),
        "lecons": [
            {
                "cle": "p4-l01",
                "ordre": 1,
                "minutes": 30,
                "titre_de": "Eine Reise durch D-A-CH — das Spiel",
                "titre_fr": "Un voyage à travers D-A-CH — le jeu",
                "objectifs": [
                    "Réviser tout le parcours dans une seule situation.",
                    "Découvrir les trois pays germanophones.",
                    "Raconter un itinéraire au parfait.",
                ],
                "intro": (
                    "**D-A-CH** : *Deutschland*, *Austria* (Autriche), "
                    "*Confoederatio Helvetica* (Suisse). Trois pays, une langue, "
                    "des usages différents — et c'est le prétexte idéal pour "
                    "rebrasser tout le parcours en une seule fois.\n\n"
                    "Cette plateforme se lit comme un jeu de piste : chaque étape "
                    "réactive un chapitre. Le voyage commence à Hambourg et "
                    "s'achève à Vienne."
                ),
                "explication": [
                    {
                        "titre": "1. D-A-CH — trois pays, une langue",
                        "texte": (
                            "| Pays | Capitale | Monnaie | Particularité |\n|---|---|---|---|\n"
                            "| **Deutschland (D)** | Berlin | Euro | 16 Länder fédérés |\n"
                            "| **Österreich (A)** | Wien | Euro | 9 Länder fédérés |\n"
                            "| **Schweiz (CH)** | Bern | Franc suisse | 4 langues officielles |\n\n"
                            "**Attention au nom de la Suisse** : en allemand, *die "
                            "Schweiz* est **féminin** et prend un article — donc *in "
                            "**die** Schweiz*, *in **der** Schweiz*.\n\n"
                            "**Les salutations diffèrent** :\n"
                            "- Allemagne du Nord : *Guten Tag!* / *Moin!*\n"
                            "- Autriche : *Grüß Gott!* — très courant, même entre "
                            "jeunes\n"
                            "- Suisse : *Grüezi!* ou *Grüß Sie!*\n\n"
                            "**Point culturel** : à Vienne, on dit *Erdapfel* pour "
                            "la pomme de terre, *Paradeiser* pour la tomate, *Topfen* "
                            "pour le fromage blanc. Le vocabulaire alimentaire "
                            "change d'un pays à l'autre."
                        ),
                    },
                    {
                        "titre": "2. Station 1 — Hamburg (chapitres 1 à 3)",
                        "texte": (
                            "**Chapitre 3** a présenté Hambourg : le port, la "
                            "Speicherstadt, la Philharmonie de l'Elbe.\n\n"
                            "**Réactivation** :\n"
                            "- Se présenter : *Ich heiße…, ich komme aus…*\n"
                            "- Décrire : *Die Altstadt ist **schön**.* (adjectif après sein)\n"
                            "- S'orienter : *Gehen Sie **geradeaus**, dann **links**.*\n"
                            "- Impératif de politesse : ***Kommen Sie** mit!*\n\n"
                            "**Question du jeu** : *Wohin fahren die Schiffe?* — Où "
                            "vont les bateaux ?\n"
                            "**Réponse** : *Sie fahren **in die** Nordsee **und in "
                            "die** Ostsee.*\n\n"
                            "**Le vocabulaire du port** : der Hafen, das Schiff, "
                            "der Container, die Speicherstadt, die Elbe, die "
                            "Landungsbrücken."
                        ),
                    },
                    {
                        "titre": "3. Station 2 — Berlin (chapitres 4 à 7)",
                        "texte": (
                            "**Réactivation** :\n"
                            "- Commander : *Ich nehme **den** Currywurst-Teller.* (accusatif)\n"
                            "- Parfait : *Ich **habe** das Museum **besucht**.*\n"
                            "- Datif : *Ich arbeite **bei** einer Firma in **der** Innenstadt.*\n"
                            "- Impératif : ***Fahr** mit der U-Bahn!*\n\n"
                            "**Sites berlinois** : das Brandenburger Tor, der "
                            "Reichstag, die Museumsinsel, der Alexanderplatz, der "
                            "Fernsehturm, die East Side Gallery.\n\n"
                            "**Question du jeu** : *Wann **ist** die Mauer "
                            "**gefallen**?* — Quand le mur est-il tombé ?\n"
                            "**Réponse** : *Am 9. November 1989.* — parfait avec "
                            "**sein**, car c'est un changement d'état.\n\n"
                            "**Point de vocabulaire** : *die Wende* désigne le "
                            "tournant de 1989-1990. C'est le mot qu'emploient les "
                            "manuels d'histoire allemands."
                        ),
                    },
                    {
                        "titre": "4. Station 3 — Wien und Zürich (chapitres 8 à 12)",
                        "texte": (
                            "**À Vienne** : der Stephansdom, das Schloss "
                            "Schönbrunn, die Kaffeehäuser, die Wiener Philharmoniker.\n"
                            "**À Zurich** : der Zürichsee, die Altstadt, das "
                            "Bahnhofstrasse-Viertel, der Uetliberg.\n\n"
                            "**Réactivation finale** :\n"
                            "- Métiers : *Ich bin **Lehrerin**.* (sans article)\n"
                            "- Vêtements et datif : *Die Jacke **gefällt mir**.*\n"
                            "- Temps : *Im Winter **ist** es kalt in Wien.*\n"
                            "- Interrogatifs : ***Wer** kommt mit? **Wen** "
                            "besuchen wir?*\n"
                            "- man : *In Wien **kann man** gut Kaffee trinken.*\n\n"
                            "**Question du jeu** : *Wie **kommt man** vom Bahnhof "
                            "zum Stephansdom?*\n"
                            "**Réponse** : *Man **nimmt** die U-Bahn und **geht** "
                            "dann **zu Fuß**.*\n\n"
                            "**Et pour finir** : *Die Reise **war** fantastisch. Ich "
                            "**habe** viel **gesehen** und viel **gelernt**.*"
                        ),
                    },
                    {
                        "titre": "5. Grammatik — la révision en une page",
                        "texte": (
                            "| Point | Règle | Chapitre |\n|---|---|---|\n"
                            "| **Nominatif** | der / das / die · ein / ein / eine | 1-2 |\n"
                            "| **Accusatif** | den / das / die (seul le masculin change) | 4 |\n"
                            "| **Datif** | dem / dem / der · den + -n | 7-9 |\n"
                            "| **Présent irrégulier** | du sprichst, er fährt, du isst | 2 |\n"
                            "| **Modalverben** | infinitif à la fin, pas de -t à ich/er | 5 |\n"
                            "| **Perfekt** | haben + participe · sein pour le mouvement | 6 |\n"
                            "| **Imperativ** | Komm! / Kommt! / Kommen Sie! | 3, 8 |\n"
                            "| **Wechselpräpositionen** | wohin → acc. · wo → dat. | 9 |\n"
                            "| **Prépositions de temps** | am · im · um · vor · seit | 12 |\n"
                            "| **Interrogatifs** | wer / wen / wem / was | 12 |\n\n"
                            "**Le test final** : savoir raconter un voyage de trois "
                            "phrases — une au parfait, une au préterit, une au "
                            "présent — c'est avoir le niveau A1."
                        ),
                    },
                ],
                "prononciation": {
                    "titre": "Prononciation — les trois accents",
                    "points": [
                        {"son": "Autriche — Wien", "explication": "Accent chantant, voyelles plus longues ; le -en final se prononce nettement.",
                         "exemples": ["Grüß Gott → grouss got", "Schönbrunn → CHÖN-broun",
                                      "Wiener → VI-na"]},
                        {"son": "Suisse — Zürich", "explication": "ch toujours dur (même après i), et le -ch final très marqué.",
                         "exemples": ["Zürich → TSU-rikh (ch dur)", "Grüezi → GRUÉ-tsi",
                                      "ich → ikh (ch dur en suisse allemand)"]},
                        {"son": "Allemagne du Nord — Hamburg", "explication": "Consonnes nettes, voyelles longues, sp = « chp ».",
                         "exemples": ["Hamburg → HAM-bourk", "die Speicherstadt → dii CHPAÏ-kha-chtat",
                                      "Moin → moïn"]},
                        {"son": "ei / ie", "explication": "ei = « aï » ; ie = « ii ». Ne jamais les confondre.",
                         "exemples": ["Wien → viin", "die Reise → dii RAÏ-ze",
                                      "vier → fiir"]},
                        {"son": "ß / ss", "explication": "Après une voyelle longue : ß ; après une voyelle brève : ss.",
                         "exemples": ["die Straße → dii CHTRA-se", "der Fluss → dèr flouss",
                                      "groß → gross"]},
                    ],
                },
                "vocabulaire": {
                    "titre": "Vocabulaire — D-A-CH et révision finale",
                    "entrees": [
                        {"de": "Deutschland", "fr": "l'Allemagne",
                         "exemple": "Deutschland hat sechzehn Länder.", "exemple_fr": "L'Allemagne compte seize Länder."},
                        {"de": "Österreich", "fr": "l'Autriche",
                         "exemple": "Österreich liegt im Süden.", "exemple_fr": "L'Autriche est au sud."},
                        {"de": "die Schweiz", "fr": "la Suisse",
                         "exemple": "Ich fahre in die Schweiz.", "exemple_fr": "Je vais en Suisse."},
                        {"de": "Grüß Gott!", "fr": "Bonjour ! (Autriche, Bavière)",
                         "exemple": "Grüß Gott, wie geht es Ihnen?", "exemple_fr": "Bonjour, comment allez-vous ?"},
                        {"de": "Grüezi!", "fr": "Bonjour ! (Suisse alémanique)",
                         "exemple": "Grüezi, ich heiße Anna.", "exemple_fr": "Bonjour, je m'appelle Anna."},
                        {"de": "Moin!", "fr": "Salut ! (nord de l'Allemagne)",
                         "exemple": "Moin! Wie geht's?", "exemple_fr": "Salut ! Ça va ?"},
                        {"de": "die Hauptstadt, -̈e", "fr": "la capitale",
                         "exemple": "Berlin ist die Hauptstadt.", "exemple_fr": "Berlin est la capitale."},
                        {"de": "die Wende", "fr": "le tournant (1989)",
                         "exemple": "Die Wende war 1989.", "exemple_fr": "Le tournant de 1989."},
                        {"de": "die Mauer", "fr": "le mur",
                         "exemple": "Die Mauer ist 1989 gefallen.", "exemple_fr": "Le mur est tombé en 1989."},
                        {"de": "das Brandenburger Tor", "fr": "la porte de Brandebourg",
                         "exemple": "Das Brandenburger Tor ist in Berlin.", "exemple_fr": "La porte de Brandebourg est à Berlin."},
                        {"de": "der Stephansdom", "fr": "la cathédrale Saint-Étienne",
                         "exemple": "Der Stephansdom ist in Wien.", "exemple_fr": "La cathédrale Saint-Étienne est à Vienne."},
                        {"de": "der Zürichsee", "fr": "le lac de Zurich",
                         "exemple": "Der Zürichsee ist wunderschön.", "exemple_fr": "Le lac de Zurich est magnifique."},
                        {"de": "die Reise, -n", "fr": "le voyage",
                         "exemple": "Die Reise war fantastisch.", "exemple_fr": "Le voyage était fantastique."},
                        {"de": "der Bahnhof, -̈e", "fr": "la gare",
                         "exemple": "Wir treffen uns am Bahnhof.", "exemple_fr": "On se retrouve à la gare."},
                        {"de": "das Denkmal, -̈er", "fr": "le monument",
                         "exemple": "Das Denkmal ist alt.", "exemple_fr": "Le monument est ancien."},
                        {"de": "die Sehenswürdigkeit, -en", "fr": "le lieu touristique",
                         "exemple": "Berlin hat viele Sehenswürdigkeiten.",
                         "exemple_fr": "Berlin a beaucoup de sites touristiques."},
                        {"de": "der Dom, -e", "fr": "la cathédrale",
                         "exemple": "Der Kölner Dom ist berühmt.", "exemple_fr": "La cathédrale de Cologne est célèbre."},
                        {"de": "die Altstadt", "fr": "la vieille ville",
                         "exemple": "Die Altstadt von Zürich ist schön.", "exemple_fr": "La vieille ville de Zurich est belle."},
                        {"de": "die Grenze, -n", "fr": "la frontière",
                         "exemple": "Die Grenze ist nah.", "exemple_fr": "La frontière est proche."},
                        {"de": "das Kaffeehaus, -̈er", "fr": "le café viennois",
                         "exemple": "In Wien gibt es viele Kaffeehäuser.",
                         "exemple_fr": "À Vienne, il y a beaucoup de cafés."},
                        {"de": "der Berg, -e", "fr": "la montagne",
                         "exemple": "Die Berge sind hoch.", "exemple_fr": "Les montagnes sont hautes."},
                        {"de": "die Landschaft, -en", "fr": "le paysage",
                         "exemple": "Die Landschaft ist wunderschön.", "exemple_fr": "Le paysage est magnifique."},
                        {"de": "die Erfahrung, -en", "fr": "l'expérience",
                         "exemple": "Das war eine tolle Erfahrung.", "exemple_fr": "C'était une belle expérience."},
                        {"de": "lernen (lernt)", "fr": "apprendre",
                         "exemple": "Ich habe viel gelernt.", "exemple_fr": "J'ai beaucoup appris."},
                        {"de": "sehen (sieht)", "fr": "voir",
                         "exemple": "Ich habe viel gesehen.", "exemple_fr": "J'ai beaucoup vu."},
                        {"de": "Auf Wiedersehen!", "fr": "Au revoir !",
                         "exemple": "Auf Wiedersehen und viel Erfolg!",
                         "exemple_fr": "Au revoir et bonne chance !"},
                    ],
                },
                "erreurs": [
                    {"faux": "Ich fahre nach Schweiz.", "juste": "Ich fahre in die Schweiz.",
                     "pourquoi": "die Schweiz a un article : in + accusatif."},
                    {"faux": "Die Mauer ist 1989 gefallen mit sein.", "juste": "Die Mauer ist 1989 gefallen.",
                     "pourquoi": "Phrase correcte déjà avec sein : fallen est un changement d'état."},
                    {"faux": "Ich habe nach Wien gefahren.", "juste": "Ich bin nach Wien gefahren.",
                     "pourquoi": "fahren est un mouvement : auxiliaire sein."},
                    {"faux": "In Wien kann man gut Kaffee trinkt.", "juste": "In Wien kann man gut Kaffee trinken.",
                     "pourquoi": "Après un modal, l'infinitif reste à l'infinitif et va à la fin."},
                ],
                "dialogues": [
                    {
                        "titre": "Das Spiel — eine Reise durch D-A-CH",
                        "presentation": "Deux amis jouent au jeu de piste du manuel. Tutoiement.",
                        "lignes": [
                            {"qui": "Lalaina", "de": "Also, wir spielen « Eine Reise durch D-A-CH ». Bist du bereit?", "fr": "Alors, on joue à « Un voyage à travers D-A-CH ». Tu es prêt ?"},
                            {"qui": "Feno", "de": "Klar! Erste Frage: Wohin fahren die Schiffe in Hamburg?", "fr": "Bien sûr ! Première question : où vont les bateaux à Hambourg ?"},
                            {"qui": "Lalaina", "de": "In die Nordsee und in die Ostsee!", "fr": "En mer du Nord et en mer Baltique !"},
                            {"qui": "Feno", "de": "Richtig. Nächste Frage: Wann ist die Mauer gefallen?", "fr": "Correct. Question suivante : quand le mur est-il tombé ?"},
                            {"qui": "Lalaina", "de": "Am neunten November neunzehnhundertneunundachtzig.", "fr": "Le neuf novembre mille neuf cent quatre-vingt-neuf."},
                            {"qui": "Feno", "de": "Perfekt. Und jetzt: Wie kommt man in Wien vom Bahnhof zum Stephansdom?", "fr": "Parfait. Et maintenant : comment aller de la gare au Stephansdom à Vienne ?"},
                            {"qui": "Lalaina", "de": "Man nimmt die U-Bahn und geht dann zu Fuß.", "fr": "On prend le métro et on finit à pied."},
                            {"qui": "Feno", "de": "Sehr gut! Letzte Frage: Wie sagt man « bonjour » in Zürich?", "fr": "Très bien ! Dernière question : comment dit-on « bonjour » à Zurich ?"},
                            {"qui": "Lalaina", "de": "Grüezi! Und in Wien sagt man Grüß Gott.", "fr": "Grüezi ! Et à Vienne, on dit Grüß Gott."},
                            {"qui": "Feno", "de": "Du hast gewonnen! Die Reise geht nach Wien.", "fr": "Tu as gagné ! Le voyage mène à Vienne."},
                        ],
                        "explications": [
                            {"expression": "Bist du bereit?", "sens": "Es-tu prêt ?", "note": "bereit = prêt. Frage mit sein : bist du."},
                            {"expression": "Am neunten November", "sens": "le neuf novembre", "note": "Les dates emploient l'ordinal au datif avec -ten : am neunten November."},
                            {"expression": "Du hast gewonnen", "sens": "Tu as gagné", "note": "gewinnen est irrégulier : gewonnen. Parfait avec haben."},
                        ],
                    },
                    {
                        "titre": "Am Ende des Kurses — der Rückblick",
                        "presentation": "Une apprenante et sa professeure font le bilan. Vouvoiement.",
                        "lignes": [
                            {"qui": "Frau Berger", "de": "Wir sind am Ende des Kurses. Was war für Sie am wichtigsten?", "fr": "Nous sommes à la fin du cours. Qu'est-ce qui a été le plus important pour vous ?"},
                            {"qui": "Hasina", "de": "Der Parfait. Jetzt kann ich von meiner Reise erzählen.", "fr": "Le parfait. Maintenant, je peux raconter mon voyage."},
                            {"qui": "Frau Berger", "de": "Und was war schwierig?", "fr": "Et qu'est-ce qui était difficile ?"},
                            {"qui": "Hasina", "de": "Der Dativ. Aber ich habe viel geübt.", "fr": "Le datif. Mais j'ai beaucoup pratiqué."},
                            {"qui": "Frau Berger", "de": "Sie haben große Fortschritte gemacht.", "fr": "Vous avez fait de grands progrès."},
                            {"qui": "Hasina", "de": "Danke. Ich möchte nächstes Jahr in Deutschland studieren.", "fr": "Merci. Je voudrais étudier en Allemagne l'année prochaine."},
                            {"qui": "Frau Berger", "de": "Das ist ein gutes Ziel. Sie sind bereit.", "fr": "C'est un bon objectif. Vous êtes prête."},
                            {"qui": "Hasina", "de": "Ich freue mich schon auf die Reise!", "fr": "Je me réjouis déjà du voyage !"},
                            {"qui": "Frau Berger", "de": "Viel Erfolg! Und bleiben Sie in Kontakt.", "fr": "Bonne chance ! Et gardez le contact."},
                            {"qui": "Hasina", "de": "Auf Wiedersehen, Frau Berger. Danke für alles!", "fr": "Au revoir, Madame Berger. Merci pour tout !"},
                        ],
                        "explications": [
                            {"expression": "Was war für Sie am wichtigsten?", "sens": "Qu'est-ce qui a été le plus important pour vous ?", "note": "Superlatif avec am + -sten ; für + accusatif."},
                            {"expression": "Sie haben Fortschritte gemacht", "sens": "Vous avez fait des progrès", "note": "Fortschritte machen au parfait : gemacht. Le verbe machen est régulier."},
                            {"expression": "Ich freue mich schon auf die Reise", "sens": "Je me réjouis déjà du voyage", "note": "sich freuen auf + accusatif : on se réjouit de quelque chose à venir."},
                        ],
                    },
                ],
                "resume": (
                    "D-A-CH réunit trois pays et tout le parcours A1 : les trois "
                    "cas (**der / den / dem**), les temps (**présent, parfait, "
                    "préterit**), les modaux, l'impératif, les prépositions et les "
                    "interrogatifs. Une seule phrase suffit à mesurer le chemin "
                    "parcouru : *Ich bin nach Wien gefahren, habe viel gesehen "
                    "und möchte nächstes Jahr wieder hinfahren.*"
                ),
                "essentiel": [
                    "D-A-CH : Deutschland · Österreich · die Schweiz",
                    "Grüß Gott! (Autriche) · Grüezi! (Suisse) · Moin! (nord)",
                    "in die Schweiz (article obligatoire)",
                    "Die Mauer ist gefallen (sein)",
                    "am neunten November",
                    "Ich habe viel gelernt und viel gesehen.",
                ],
            },
        ],
        "exercices": [
            {
                "cle": "p4-ex01", "module_cle": "p4", "lecon_cle": "p4-l01",
                "type": "qcm", "difficulte": "consolidation",
                "consigne": "Révision générale du parcours.",
                "questions": [
                    {"q": "« Ich fahre ___ Schweiz. »",
                     "choix": ["nach", "in die", "in der", "zu"], "bonne": 1,
                     "explication": "die Schweiz : in + accusatif → in die Schweiz."},
                    {"q": "Comment dit-on « bonjour » en Autriche ?",
                     "choix": ["Moin", "Grüezi", "Grüß Gott", "Servus nur in Deutschland"],
                     "bonne": 2, "explication": "Grüß Gott s'emploie en Autriche et en Bavière."},
                    {"q": "« Die Mauer ist 1989 ___. » (tomber)",
                     "choix": ["gefallt", "gefallen", "fiel", "gefallte"], "bonne": 1,
                     "explication": "fallen : participe gefallen, auxiliaire sein."},
                    {"q": "« In Wien kann man gut Kaffee ___. »",
                     "choix": ["trinkt", "trinken", "getrunken", "trank"], "bonne": 1,
                     "explication": "Après un modal, l'infinitif reste à la fin."},
                    {"q": "Les trois cas au masculin sont :",
                     "choix": ["der / den / dem", "der / dem / den",
                               "den / der / dem", "das / den / dem"], "bonne": 0,
                     "explication": "Nominatif der, accusatif den, datif dem."},
                ],
                "points": 5,
            },
            {
                "cle": "p4-ex02", "module_cle": "p4", "lecon_cle": "p4-l01",
                "type": "complete", "difficulte": "consolidation",
                "consigne": "Complétez — révision de tout le parcours.",
                "questions": [
                    {"q": "Ich ___ nach Wien gefahren. (sein)", "bonne": ["bin"],
                     "explication": "fahren : mouvement, auxiliaire sein, ich bin."},
                    {"q": "Wir haben viel ___ . (sehen)", "bonne": ["gesehen"],
                     "explication": "sehen : participe gesehen."},
                    {"q": "Die Jacke gefällt ___ . (à moi)", "bonne": ["mir"],
                     "explication": "gefallen + datif : mir."},
                    {"q": "___ Mann ist das? (nominatif)", "bonne": ["Welcher"],
                     "explication": "der Mann : welcher."},
                    {"q": "Wir treffen uns ___ neunten November. (date)", "bonne": ["am"],
                     "explication": "an + dem = am, devant une date."},
                ],
                "points": 5,
            },
            {
                "cle": "p4-ex03", "module_cle": "p4", "lecon_cle": "p4-l01",
                "type": "ordre", "difficulte": "consolidation",
                "consigne": "Remettez les mots dans l'ordre.",
                "questions": [
                    {"q": "viel / ich / gesehen / habe",
                     "bonne": ["Ich habe viel gesehen."],
                     "explication": "Parenthèse verbale : habe … gesehen."},
                    {"q": "man / Wien / in / gut / kann / trinken / Kaffee",
                     "bonne": ["In Wien kann man gut Kaffee trinken."],
                     "explication": "Complément en tête → inversion ; infinitif à la fin."},
                    {"q": "gefallen / Mauer / ist / die",
                     "bonne": ["Die Mauer ist gefallen."],
                     "explication": "sein + participe pour un changement d'état."},
                    {"q": "Grüß Gott / wie / Ihnen / geht / es",
                     "bonne": ["Grüß Gott, wie geht es Ihnen?"],
                     "explication": "Salutation autrichienne + formule de politesse avec Ihnen."},
                ],
                "points": 4,
            },
            {
                "cle": "p4-ex04", "module_cle": "p4", "lecon_cle": "p4-l01",
                "type": "traduction", "difficulte": "consolidation",
                "consigne": "Traduisez en allemand.",
                "questions": [
                    {"q": "« Je suis allé à Vienne. »",
                     "bonne": ["Ich bin nach Wien gefahren.", "Ich bin nach Wien gefahren"],
                     "explication": "sein + gefahren ; nach + ville."},
                    {"q": "« J'ai beaucoup appris. »",
                     "bonne": ["Ich habe viel gelernt.", "Ich habe viel gelernt"],
                     "explication": "lernen régulier : gelernt."},
                    {"q": "« Je voudrais étudier en Allemagne. »",
                     "bonne": ["Ich möchte in Deutschland studieren.",
                               "Ich möchte in Deutschland studieren"],
                     "explication": "Modal + infinitif à la fin."},
                    {"q": "« Nous nous réjouissons du voyage. »",
                     "bonne": ["Wir freuen uns auf die Reise.", "Wir freuen uns auf die Reise"],
                     "explication": "sich freuen auf + accusatif : auf die Reise."},
                ],
                "points": 4,
            },
        ],
    },
]
