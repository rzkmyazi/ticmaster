# -*- coding: utf-8 -*-
"""Contenu du parcours « Aller en Allemagne » — build 1.038.0.

Un seul endroit pour les cours : ce module ne contient **que des données**
(aucun accès à la base, aucune requête). Les routes, les gabarits et les tests
lisent tous cette même source, ce qui garantit que ce qui est affiché, ce qui
est corrigé et ce qui est compté ne peuvent pas diverger.

Chaque leçon :

    clé, niveau, titre, objectif, minutes, explication (français),
    vocabulaire [(allemand, français, prononciation)],
    phrases     [(allemand, français, prononciation)],
    exercices   [{type, question, …}]   types : qcm | traduction | complete

Les prononciations sont volontairement « à la française » : elles ne
remplacent pas l'audio (bouton 🔊, voix allemande du navigateur) mais elles
aident à se lancer.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Les niveaux, dans l'ordre du parcours
# ---------------------------------------------------------------------------
NIVEAUX = [
    #: « socle » = nombre de leçons qui comptent pour déverrouiller le niveau
    #: suivant. Le programme officiel a porté l'A1 de 20 à 51 leçons (build
    #: 1.041.2) : le socle garde les 20 leçons historiques, pour qu'un élève
    #: ayant déjà fait la moitié du programme d'hier ne perde pas l'accès à A2.
    {"cle": "A1", "nom": "A1 — Débutant", "couleur": "#DD0000", "socle": 20,
     "resume": "Cinquante et une leçons : le programme officiel complet "
               "(A1.1 et A1.2 Berlin) — se présenter, chiffres, langues, "
               "loisirs, travail, hôtel, ville, restaurant, routine, bureau, "
               "ordinateur, rendez-vous, météo, voyages, transports, logement, "
               "santé, excuses, et toute la grammaire du niveau."},
    {"cle": "A2", "nom": "A2 — Élémentaire", "couleur": "#1d4ed8",
     "resume": "La vie quotidienne : routine, courses, décrire, raconter."},
    {"cle": "B1", "nom": "B1 — Intermédiaire", "couleur": "#0f766e",
     "resume": "Conversations, opinions, projets et entretien en allemand."},
    {"cle": "B2", "nom": "B2 — Intermédiaire avancé", "couleur": "#7c3aed",
     "resume": "Argumenter, hypothèses, passif, style soutenu, candidature "
               "et presse : l'allemand des études et du travail."},
    {"cle": "AUP", "nom": "Deutsch für Au-pairs ❤️", "couleur": "#f97316",
     "resume": "Le parcours spécial famille d'accueil et enfants."},
]

# ---------------------------------------------------------------------------
# Les leçons
# ---------------------------------------------------------------------------
LECONS = []


def _lecon(**kw):
    kw.setdefault("quiz", True)
    LECONS.append(kw)


# ============================ NIVEAU A1 ====================================
_lecon(
    cle="a1-01", niveau="A1", ordre=1, minutes=8,
    titre="Alphabet et prononciation",
    objectif="Lire à voix haute l'allemand et connaître les lettres pièges.",
    explication=(
        "L'allemand s'écrit avec le même alphabet que le français, plus la lettre "
        "« ß » (le s dur, appelé Eszett). Trois pièges de prononciation : « w » se "
        "prononce [v] (Wasser = vassèr), « v » se prononce souvent [f] (Vater = "
        "fatèr) et « z » se prononce [ts] (Zug = tsoug). Les voyelles avec tréma "
        "(ä, ö, ü) sont plus fermées : « schön » ne se prononce pas comme « schon »."
    ),
    vocabulaire=[
        ("das Alphabet", "l'alphabet", "dass alfabète"),
        ("der Buchstabe", "la lettre", "dèr boukhshtabè"),
        ("das Wort", "le mot", "dass vort"),
        ("sprechen", "parler", "shprékhèn"),
        ("buchstabieren", "épeler", "boukhshtabirèn"),
        ("Wie schreibt man das?", "Comment ça s'écrit ?", "vi shraïbt mann dass"),
    ],
    phrases=[
        ("Ich buchstabiere meinen Namen.", "J'épelle mon nom.", "ikh boukhshtabirè maïnen namèn"),
        ("Sprechen Sie bitte langsam.", "Parlez lentement, s'il vous plaît.", "shprékhèn zi bitè langzam"),
        ("Das spricht man « ü ».", "Ça se prononce « ü ».", "dass shprikht mann uu"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment se prononce la lettre « w » en allemand ?",
         "choix": ["[w] comme dans « wagon »", "[v] comme dans « vélo »", "[f] comme dans « fille »"],
         "bonne": 1, "explication": "« Wasser » se prononce [vassèr]."},
        {"type": "qcm", "question": "Que prononce-t-on dans « Zug » ?",
         "choix": ["[z] doux", "[ts]", "[ch]" ], "bonne": 1,
         "explication": "Le « z » allemand se prononce toujours [ts]."},
        {"type": "complete", "question": "Complète : « ___ schreibt man das? » (Comment ça s'écrit ?)",
         "reponses": ["Wie", "wie"], "explication": "« Wie » = comment."},
    ],
)

_lecon(
    cle="a1-02", niveau="A1", ordre=2, minutes=9,
    titre="Salutations et présentations",
    objectif="Dire bonjour, se nommer et demander le nom de quelqu'un.",
    explication=(
        "Il existe deux registres : « Hallo » (familier, entre amis) et « Guten Tag » "
        "(poli, avec un adulte). Le soir, on dit « Guten Abend ». En Autriche et en "
        "Suisse du Sud, « Grüß Gott » remplace « Guten Tag ». Pour se présenter : "
        "« Ich heiße… » (je m'appelle) ou « Ich bin… » (je suis). Pour demander : "
        "« Wie heißt du? » (tutoiement) ou « Wie heißen Sie? » (vouvoiement)."
    ),
    vocabulaire=[
        ("Hallo", "bonjour (familier)", "halo"),
        ("Guten Tag", "bonjour (poli)", "goutèn tak"),
        ("Guten Morgen", "bonjour (le matin)", "goutèn morguèn"),
        ("Guten Abend", "bonsoir", "goutèn abènt"),
        ("Tschüss", "salut (au revoir)", "tchuss"),
        ("Auf Wiedersehen", "au revoir (poli)", "aouf vidèrzéèn"),
        ("der Name", "le nom", "dèr namè"),
    ],
    phrases=[
        ("Ich heiße Miora.", "Je m'appelle Miora.", "ikh haïssè Miora"),
        ("Wie heißt du?", "Comment tu t'appelles ?", "vi haïsst dou"),
        ("Freut mich!", "Enchanté(e) !", "froït mikh"),
        ("Ich komme aus Madagaskar.", "Je viens de Madagascar.", "ikh komè aos Madagaskar"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel salut utilise-t-on le matin ?",
         "choix": ["Guten Abend", "Guten Morgen", "Gute Nacht"], "bonne": 1,
         "explication": "« Guten Morgen » = bonjour le matin."},
        {"type": "traduction", "question": "Traduis : « Freut mich! »",
         "reponses": ["enchanté", "enchantee", "enchanté(e)", "ravi de te connaître", "ravi"],
         "explication": "Littéralement « ça me réjouit » : enchanté(e)."},
        {"type": "complete", "question": "Complète : « Ich ___ aus Madagaskar. » (Je viens de Madagascar.)",
         "reponses": ["komme"], "explication": "kommen = venir ; « ich komme »."},
    ],
)

_lecon(
    cle="a1-03", niveau="A1", ordre=3, minutes=8,
    titre="Les chiffres et les nombres",
    objectif="Compter de 0 à 100 et dire son âge.",
    explication=(
        "De 13 à 19 : on ajoute « -zehn » (dreizehn, vierzehn…). À partir de 21, "
        "l'allemand inverse l'ordre : on dit d'abord l'unité, puis « und », puis la "
        "dizaine. 21 = « einundzwanzig » (un-et-vingt). Attention, « eins » devient "
        "« ein » devant un nom : « ein Kind » (un enfant)."
    ),
    vocabulaire=[
        ("eins", "un", "aïnss"), ("zwei", "deux", "tsvaï"), ("drei", "trois", "draï"),
        ("vier", "quatre", "fir"), ("fünf", "cinq", "fünf"), ("zehn", "dix", "tséèn"),
        ("zwanzig", "vingt", "tsvantsikh"), ("hundert", "cent", "houndèrt"),
    ],
    phrases=[
        ("Ich bin achtzehn Jahre alt.", "J'ai dix-huit ans.", "ikh binn akhttséèn yarè alt"),
        ("Wie alt bist du?", "Quel âge as-tu ?", "vi alt bist dou"),
        ("Ich habe zwei Geschwister.", "J'ai deux frères et sœurs.", "ikh habè tsvaï gèshvistèr"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment dit-on 21 ?",
         "choix": ["zwanzigeins", "einundzwanzig", "zwanzig-und-ein"], "bonne": 1,
         "explication": "Unité + und + dizaine : ein-und-zwanzig."},
        {"type": "traduction", "question": "Écris en chiffres : « siebenundvierzig »",
         "reponses": ["47"], "explication": "sept et quarante = 47."},
        {"type": "complete", "question": "Complète : « Ich ___ sechzehn Jahre alt. » (J'ai seize ans.)",
         "reponses": ["bin"], "explication": "L'âge se dit avec « sein » : ich bin … Jahre alt."},
    ],
)

_lecon(
    cle="a1-04", niveau="A1", ordre=4, minutes=9,
    titre="Les jours, les mois et les dates",
    objectif="Fixer un rendez-vous et écrire une date.",
    explication=(
        "Les jours : Montag, Dienstag, Mittwoch, Donnerstag, Freitag, Samstag, "
        "Sonntag. Les mois ressemblent au français. Pour une date on utilise "
        "« am » : « am dritten Mai » (le 3 mai), et on écrit l'ordre : der Erste, "
        "der Zweite, der Dritte… Pour demander : « Welcher Tag ist heute? »"
    ),
    vocabulaire=[
        ("der Montag", "lundi", "dèr montak"), ("der Freitag", "vendredi", "dèr fraïtak"),
        ("der Samstag", "samedi", "dèr zamstak"), ("der Sonntag", "dimanche", "dèr zontak"),
        ("heute", "aujourd'hui", "hoïtè"), ("morgen", "demain", "morguèn"),
        ("der Termin", "le rendez-vous", "dèr tèrmin"),
    ],
    phrases=[
        ("Welcher Tag ist heute?", "Quel jour sommes-nous ?", "vèlkhèr tak ist hoïtè"),
        ("Am Montag habe ich keinen Unterricht.", "Lundi, je n'ai pas cours.", "am montak habè ikh kaïnen ountèrikht"),
        ("Wir sehen uns am Freitag.", "On se voit vendredi.", "vir zéèn ouns am fraïtak"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel est le jour « Mittwoch » ?",
         "choix": ["lundi", "mercredi", "dimanche"], "bonne": 1,
         "explication": "Mittwoch = le milieu de la semaine, mercredi."},
        {"type": "traduction", "question": "Traduis : « heute »",
         "reponses": ["aujourd'hui", "aujourdhui"], "explication": "heute = aujourd'hui ; morgen = demain."},
        {"type": "complete", "question": "Complète : « ___ Montag habe ich Zeit. » (Lundi, j'ai le temps.)",
         "reponses": ["Am", "am"], "explication": "Pour un jour : am Montag."},
    ],
)

_lecon(
    cle="a1-05", niveau="A1", ordre=5, minutes=8,
    titre="Les couleurs et les objets",
    objectif="Nommer ce qu'on voit et décrire un objet.",
    explication=(
        "Les trois articles sont « der » (masculin), « die » (féminin) et « das » "
        "(neutre). Ils n'ont rien à voir avec le français : « das Kind » est neutre "
        "même pour une petite fille ! En cas de doute, apprends toujours le nom "
        "avec son article. Les couleurs sont des adjectifs et s'accordent : "
        "« ein rotes Auto », « eine rote Tasche »."
    ),
    vocabulaire=[
        ("rot", "rouge", "rot"), ("blau", "bleu", "blaou"), ("grün", "vert", "grün"),
        ("schwarz", "noir", "shvarts"), ("weiß", "blanc", "vaïss"), ("gelb", "jaune", "guèlb"),
        ("das Buch", "le livre", "dass boukh"), ("der Stuhl", "la chaise", "dèr shtoul"),
        ("die Tasche", "le sac", "di tashè"),
    ],
    phrases=[
        ("Das ist ein rotes Buch.", "C'est un livre rouge.", "dass ist aïn rotèss boukh"),
        ("Meine Tasche ist blau.", "Mon sac est bleu.", "maïnè tashè ist blaou"),
        ("Welche Farbe hat dein Auto?", "Quelle est la couleur de ta voiture ?", "vèlkhè farbè hat daïn aoto"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel article pour « Buch » ?",
         "choix": ["der", "die", "das"], "bonne": 2, "explication": "das Buch (neutre)."},
        {"type": "traduction", "question": "Traduis : « grün »",
         "reponses": ["vert", "verte"], "explication": "grün = vert."},
        {"type": "complete", "question": "Complète : « Das ist ___ rotes Buch. »",
         "reponses": ["ein"], "explication": "Devant « rotes » (neutre) : ein."},
    ],
)

_lecon(
    cle="a1-06", niveau="A1", ordre=6, minutes=9,
    titre="La famille",
    objectif="Présenter sa famille à une famille d'accueil.",
    explication=(
        "La famille est un sujet incontournable d'un entretien Au Pair : on vous "
        "demandera qui vous êtes et d'où vous venez. « Die Geschwister » désigne "
        "les frères ET sœurs, sans distinction. Pour dire « mon/ma », on ajoute "
        "« -er » au masculin et au neutre, « -e » au féminin : mein Vater, meine "
        "Mutter, mein Kind."
    ),
    vocabulaire=[
        ("die Familie", "la famille", "di familïè"),
        ("der Vater", "le père", "dèr fatèr"), ("die Mutter", "la mère", "di moutèr"),
        ("der Bruder", "le frère", "dèr broudèr"), ("die Schwester", "la sœur", "di shvèstèr"),
        ("das Kind", "l'enfant", "dass kint"), ("die Eltern", "les parents", "di èltèrn"),
    ],
    phrases=[
        ("Das ist meine Familie.", "Voici ma famille.", "dass ist maïnè familïè"),
        ("Ich habe einen Bruder und zwei Schwestern.",
         "J'ai un frère et deux sœurs.", "ikh habè aïnen broudèr ount tsvaï shvèstèrn"),
        ("Meine Eltern wohnen in Antananarivo.",
         "Mes parents habitent à Antananarivo.", "maïnè èltèrn vonèn in Antananarivo"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « die Geschwister » ?",
         "choix": ["les cousins", "les frères et sœurs", "les grands-parents"], "bonne": 1,
         "explication": "Geschwister = frères et sœurs."},
        {"type": "traduction", "question": "Traduis : « meine Mutter »",
         "reponses": ["ma mère", "ma mere"], "explication": "meine Mutter = ma mère."},
        {"type": "complete", "question": "Complète : « Ich habe ___ Bruder. » (J'ai un frère.)",
         "reponses": ["einen"], "explication": "Accusatif masculin : einen Bruder."},
    ],
)

_lecon(
    cle="a1-07", niveau="A1", ordre=7, minutes=10,
    titre="Les verbes essentiels",
    objectif="Conjuguer les six verbes du quotidien au présent.",
    explication=(
        "Au présent, la terminaison change avec la personne : ich -e, du -st, "
        "er/sie/es -t, wir -en, ihr -t, sie/Sie -en. « sein » (être) et « haben » "
        "(avoir) sont irréguliers : ich bin, du bist, er ist ; ich habe, du hast, "
        "er hat. « möchten » (souhaiter) est indispensable : ich möchte."
    ),
    vocabulaire=[
        ("sein", "être", "zaïn"), ("haben", "avoir", "habèn"), ("gehen", "aller", "guéèn"),
        ("kommen", "venir", "komèn"), ("wohnen", "habiter", "vonèn"),
        ("arbeiten", "travailler", "arbaïtèn"), ("möchten", "souhaiter", "meukhtèn"),
    ],
    phrases=[
        ("Ich bin Schülerin.", "Je suis élève.", "ikh bin shulèrin"),
        ("Ich wohne in Antananarivo.", "J'habite à Antananarivo.", "ikh vonè in Antananarivo"),
        ("Ich möchte Deutsch lernen.", "Je souhaite apprendre l'allemand.", "ikh meukhtè doïtch lèrnèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quelle est la forme correcte de « sein » avec « du » ?",
         "choix": ["du bist", "du bistest", "du sein"], "bonne": 0, "explication": "du bist."},
        {"type": "traduction", "question": "Traduis : « Ich arbeite. »",
         "reponses": ["je travaille"], "explication": "arbeiten = travailler ; ich arbeite."},
        {"type": "complete", "question": "Complète : « Ich ___ in Antananarivo. » (J'habite à Antananarivo.)",
         "reponses": ["wohne"], "explication": "wohnen → ich wohne."},
    ],
)

_lecon(
    cle="a1-08", niveau="A1", ordre=8, minutes=10,
    titre="Construire des phrases simples",
    objectif="Placer le verbe au bon endroit : la règle d'or.",
    explication=(
        "En allemand, le verbe conjugué occupe la **deuxième position** dans une "
        "phrase déclarative. Si l'on commence par autre chose, le sujet passe "
        "après le verbe : « Heute gehe ich… » (aujourd'hui, je vais) et non "
        "« Heute ich gehe ». La négation se fait avec « nicht » (ne pas) ou "
        "« kein » (aucun, devant un nom)."
    ),
    vocabulaire=[
        ("nicht", "ne … pas", "nikht"), ("kein", "aucun", "kaïn"),
        ("auch", "aussi", "aokh"), ("aber", "mais", "abèr"), ("sehr", "très", "zéèr"),
        ("gern", "volontiers", "guèrn"),
    ],
    phrases=[
        ("Heute gehe ich zur Schule.", "Aujourd'hui, je vais à l'école.", "hoïtè guéè ikh tsour shoulè"),
        ("Ich verstehe nicht.", "Je ne comprends pas.", "ikh fèrshtéè nikht"),
        ("Sprechen Sie Englisch? Nein, aber ein bisschen Deutsch.",
         "Parlez-vous anglais ? Non, mais un peu d'allemand.",
         "shprékhèn zi ènglish · naïn, abèr aïn bisshèn doïtch"),
    ],
    exercices=[
        {"type": "qcm", "question": "Où se place le verbe dans une phrase déclarative ?",
         "choix": ["en premier", "en deuxième position", "à la fin"], "bonne": 1,
         "explication": "Le verbe conjugué est toujours en deuxième position."},
        {"type": "complete", "question": "Remets dans l'ordre : « heute / ich / gehe / zur Schule »",
         "reponses": ["Heute gehe ich zur Schule", "heute gehe ich zur schule"],
         "explication": "Le sujet passe après le verbe : Heute gehe ich…"},
        {"type": "traduction", "question": "Traduis : « Ich verstehe nicht. »",
         "reponses": ["je ne comprends pas", "je comprends pas"],
         "explication": "nicht = ne … pas."},
    ],
)

_lecon(
    cle="a1-09", niveau="A1", ordre=9, minutes=9,
    titre="Poser des questions",
    objectif="Demander une information avec W- ou oui/non.",
    explication=(
        "Deux familles de questions. 1) Les questions « W » (questions ouvertes) : "
        "le mot interrogatif vient en premier, puis le verbe : Wer? Was? Wo? "
        "Wann? Wie? Warum? Wohin? Wieviel? 2) Les questions fermées (réponse "
        "oui/non) : le verbe passe en premier : « Sprichst du Deutsch? »"
    ),
    vocabulaire=[
        ("wer?", "qui ?", "véèr"), ("was?", "quoi ?", "vass"), ("wo?", "où ?", "vo"),
        ("wann?", "quand ?", "vann"), ("wie?", "comment ?", "vi"),
        ("warum?", "pourquoi ?", "varoum"), ("wieviel?", "combien ?", "vifil"),
    ],
    phrases=[
        ("Wo wohnst du?", "Où habites-tu ?", "vo vonst dou"),
        ("Sprichst du Deutsch?", "Parles-tu allemand ?", "shprikhst dou doïtch"),
        ("Was bedeutet das?", "Qu'est-ce que cela signifie ?", "vass bèdoïtèt dass"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel mot pour « pourquoi ? »",
         "choix": ["wann", "warum", "wo"], "bonne": 1, "explication": "warum = pourquoi."},
        {"type": "complete", "question": "Complète : « ___ wohnst du? » (Où habites-tu ?)",
         "reponses": ["Wo", "wo"], "explication": "wo = où."},
        {"type": "traduction", "question": "Traduis : « Was bedeutet das? »",
         "reponses": ["qu'est-ce que cela signifie", "qu'est ce que cela signifie", "ça veut dire quoi", "que signifie cela"],
         "explication": "bedeuten = signifier."},
    ],
)

_lecon(
    cle="a1-10", niveau="A1", ordre=10, minutes=12,
    titre="Dialogues de la vie quotidienne",
    objectif="Commander au café et demander son chemin.",
    explication=(
        "Deux situations incontournables : commander (« Ich möchte einen Kaffee, "
        "bitte ») et demander son chemin (« Wo ist der Bahnhof? »). Pour être poli, "
        "« bitte » (s'il vous plaît) et « danke » (merci) suffisent presque "
        "toujours. « Entschuldigung » (excusez-moi) est la formule pour aborder "
        "quelqu'un dans la rue."
    ),
    vocabulaire=[
        ("Entschuldigung", "excusez-moi", "èntshouldigoung"),
        ("bitte", "s'il vous plaît", "bitè"), ("danke", "merci", "dankè"),
        ("der Kaffee", "le café", "dèr kafé"),
        ("der Bahnhof", "la gare", "dèr banhof"),
        ("die Straße", "la rue", "di shtrassè"),
    ],
    phrases=[
        ("Ich möchte einen Kaffee, bitte.", "Je voudrais un café, s'il vous plaît.",
         "ikh meukhtè aïnen kafé, bitè"),
        ("Wo ist der Bahnhof?", "Où est la gare ?", "vo ist dèr banhof"),
        ("Was kostet das?", "Combien ça coûte ?", "vass kostèt dass"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment dit-on « excusez-moi » ?",
         "choix": ["Entschuldigung", "Auf Wiedersehen", "Guten Abend"], "bonne": 0,
         "explication": "Entschuldigung sert à aborder poliment quelqu'un."},
        {"type": "traduction", "question": "Traduis : « Was kostet das? »",
         "reponses": ["combien ça coûte", "combien cela coûte", "combien coute", "c'est combien"],
         "explication": "kosten = coûter."},
        {"type": "complete", "question": "Complète : « Wo ___ der Bahnhof? »",
         "reponses": ["ist"], "explication": "sein → ist."},
    ],
)

# ------------------- A1 · deuxième série (build 1.038.1) -------------------
# Dix leçons de grammaire et de situations concrètes, dans la continuité des
# dix premières : articles, négation, modalité, possessifs, accusatif, heure,
# restaurant, transports, logement, passé. Toujours 5 exercices par leçon.
_lecon(
    cle="a1-11", niveau="A1", ordre=11, minutes=9,
    titre="Les articles et le genre (der, die, das)",
    objectif="Choisir le bon article et repérer les terminaisons qui trahissent le genre.",
    explication=(
        "En allemand, chaque nom a un genre : masculin (der), féminin (die) ou neutre "
        "(das). Le genre ne suit pas toujours le sens : « das Mädchen » (la jeune fille) "
        "est neutre et « die Person » est féminin. Trois repères très fiables : les noms "
        "en -ung, -heit, -keit et -schaft sont féminins (die Wohnung, die Freiheit) ; "
        "ceux en -chen et -lein sont neutres (das Mädchen, das Fräulein) ; les jours, les "
        "mois, les saisons et les voitures sont masculins (der Montag, der Sommer, der "
        "Wagen). Au pluriel, l'article est toujours « die » : die Kinder."
    ),
    vocabulaire=[
        ("der Mann", "l'homme", "dèr mann"),
        ("die Frau", "la femme", "di fraou"),
        ("das Kind", "l'enfant", "dass kint"),
        ("das Mädchen", "la jeune fille", "dass mèdkhèn"),
        ("die Wohnung", "l'appartement", "di vohnoung"),
        ("das Zimmer", "la chambre", "dass tsimmer"),
    ],
    phrases=[
        ("Das ist ein Mann.", "C'est un homme.", "dass isst aïn mann"),
        ("Die Wohnung ist klein.", "L'appartement est petit.", "di vohnoung isst klaïn"),
        ("Das Mädchen ist nett.", "La jeune fille est gentille.", "dass mèdkhèn isst nèt"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel article pour « Frau » ?",
         "choix": ["der", "die", "das"], "bonne": 1,
         "explication": "« die Frau » : les noms en -e sont très souvent féminins."},
        {"type": "qcm", "question": "Quel est le genre de « Mädchen » (la jeune fille) ?",
         "choix": ["masculin", "féminin", "neutre"], "bonne": 2,
         "explication": "Les noms en -chen sont neutres : das Mädchen."},
        {"type": "complete", "question": "Complète : « ___ Kinder spielen im Garten. » (Les enfants jouent dans le jardin.)",
         "reponses": ["Die", "die"],
         "explication": "Au pluriel, l'article est toujours « die »."},
        {"type": "qcm", "question": "Quel mot est féminin ?",
         "choix": ["das Zimmer", "die Wohnung", "der Wagen"], "bonne": 1,
         "explication": "Les noms en -ung sont féminins : die Wohnung."},
        {"type": "traduction", "question": "Traduis en allemand : « l'appartement »",
         "reponses": ["die Wohnung", "wohnung"],
         "explication": "die Wohnung, die Wohnungen (pluriel)."},
    ],
)

_lecon(
    cle="a1-12", niveau="A1", ordre=12, minutes=9,
    titre="La négation : nicht et kein",
    objectif="Dire non correctement, sans confondre « nicht » et « kein ».",
    explication=(
        "Deux outils pour nier. « nicht » nie un verbe, un adjectif ou toute la phrase, "
        "et se place souvent en fin : « Ich verstehe nicht. » ; devant un adjectif, il se "
        "met juste avant : « Das ist nicht gut. » « kein » nie un nom qui aurait « ein » "
        "ou pas d'article, et il s'accorde : kein (masculin et neutre), keine (féminin et "
        "pluriel) : « Ich habe kein Geld. », « Ich habe keine Zeit. », « Das sind keine "
        "Kinder. » On ne dit jamais « nicht ein » : c'est toujours « kein »."
    ),
    vocabulaire=[
        ("nicht", "ne … pas", "nikht"),
        ("kein / keine", "aucun, pas de", "kaïn / kaïné"),
        ("nichts", "rien", "nikhts"),
        ("niemand", "personne", "niimand"),
        ("nie", "jamais", "nii"),
        ("verstehen", "comprendre", "fèrshtéèn"),
    ],
    phrases=[
        ("Ich verstehe nicht.", "Je ne comprends pas.", "ikh fèrshtéè nikht"),
        ("Ich habe keine Zeit.", "Je n'ai pas de temps.", "ikh habè kaïné tsaït"),
        ("Das ist nicht gut.", "Ce n'est pas bien.", "dass isst nikht gout"),
        ("Ich habe kein Geld.", "Je n'ai pas d'argent.", "ikh habè kaïn guèlt"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment dit-on « Je n'ai pas de temps » ?",
         "choix": ["Ich habe nicht Zeit.", "Ich habe keine Zeit.", "Ich habe kein Zeit."],
         "bonne": 1,
         "explication": "« die Zeit » est féminin : keine Zeit."},
        {"type": "complete", "question": "Complète : « Das ist ___ gut. » (Ce n'est pas bien.)",
         "reponses": ["nicht"],
         "explication": "Devant un adjectif, on utilise « nicht »."},
        {"type": "qcm", "question": "Complète : « Ich habe ___ Geld. » (Je n'ai pas d'argent.)",
         "choix": ["nicht", "keine", "kein"], "bonne": 2,
         "explication": "« das Geld » est neutre : kein Geld."},
        {"type": "traduction", "question": "Traduis en allemand : « Je ne comprends pas. »",
         "reponses": ["ich verstehe nicht", "Ich verstehe nicht"],
         "explication": "Le verbe à la fin, « nicht » après."},
        {"type": "complete", "question": "Complète : « Ich habe ___ Kinder. » (Je n'ai pas d'enfants.)",
         "reponses": ["keine", "keine Kinder"],
         "explication": "Pluriel : keine."},
    ],
)

_lecon(
    cle="a1-13", niveau="A1", ordre=13, minutes=10,
    titre="Les verbes de modalité (können, müssen, wollen…)",
    objectif="Exprimer une capacité, une obligation ou un désir, avec le verbe à la fin.",
    explication=(
        "Cinq verbes reviennent tout le temps : können (pouvoir, savoir), müssen (devoir), "
        "wollen (vouloir), dürfen (avoir le droit) et möchten (désirer, forme polie de "
        "« vouloir »). Règle d'or : le verbe de modalité occupe la deuxième place et le "
        "verbe principal part à la FIN, à l'infinitif : « Ich kann gut kochen. » Au "
        "singulier, la conjugaison est irrégulière et la 3e personne n'a pas de -t : "
        "ich kann, du kannst, er kann ; ich muss, du musst, er muss."
    ),
    vocabulaire=[
        ("können", "pouvoir, savoir", "keunèn"),
        ("müssen", "devoir", "mussèn"),
        ("wollen", "vouloir", "vollèn"),
        ("dürfen", "avoir le droit de", "durfèn"),
        ("möchten", "désirer, voudrais", "meukhtèn"),
        ("arbeiten", "travailler", "arbaïtèn"),
    ],
    phrases=[
        ("Ich kann gut kochen.", "Je sais bien cuisiner.", "ikh kann gout kokhèn"),
        ("Ich muss heute arbeiten.", "Je dois travailler aujourd'hui.", "ikh muss hoïtè arbaïtèn"),
        ("Darf ich hier rauchen?", "Ai-je le droit de fumer ici ?", "darf ikh hir raoukhèn"),
        ("Ich möchte einen Kaffee, bitte.", "Je voudrais un café, s'il vous plaît.",
         "ikh meukhtè aïnen kafé bitè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Complète : « Ich ___ heute arbeiten. » (Je dois travailler aujourd'hui.)",
         "choix": ["kann", "muss", "will"], "bonne": 1,
         "explication": "müssen = devoir, obligation."},
        {"type": "qcm", "question": "Où se place le verbe principal avec un modal ?",
         "choix": ["juste après le modal", "à la fin de la phrase", "avant le sujet"],
         "bonne": 1,
         "explication": "« Ich muss heute arbeiten » : l'infinitif ferme la phrase."},
        {"type": "complete", "question": "Complète : « Ich ___ einen Tee, bitte. » (Je voudrais un thé.)",
         "reponses": ["möchte", "möchte einen Tee", "moechte"],
         "explication": "möchten = forme polie de « vouloir »."},
        {"type": "traduction", "question": "Traduis en allemand : « Je sais nager. »",
         "reponses": ["ich kann schwimmen", "Ich kann schwimmen"],
         "explication": "können + infinitif en fin de phrase."},
        {"type": "qcm", "question": "Que signifie « dürfen » ?",
         "choix": ["devoir", "avoir le droit de", "vouloir"], "bonne": 1,
         "explication": "dürfen = être autorisé à."},
    ],
)

_lecon(
    cle="a1-14", niveau="A1", ordre=14, minutes=9,
    titre="Les possessifs (mein, dein, sein, ihr)",
    objectif="Dire à qui appartient quelque chose, en accordant le possessif.",
    explication=(
        "Les possessifs : mein (mon, ma), dein (ton, ta), sein (son, à lui), ihr (son, à "
        "elle), unser (notre), euer (votre), Ihr (votre, vouvoiement). Ils prennent la "
        "marque du nom qui suit et non celle du possesseur : mein Vater (masculin), mein "
        "Kind (neutre), mais meine Mutter (féminin) et meine Eltern (pluriel). Devant un "
        "nom féminin ou au pluriel, on ajoute donc un -e : meine Schwester, meine Brüder."
    ),
    vocabulaire=[
        ("mein", "mon, ma", "maïn"),
        ("dein", "ton, ta", "daïn"),
        ("sein", "son (à lui)", "zaïn"),
        ("ihr", "son (à elle)", "ir"),
        ("unser", "notre", "ounzèr"),
        ("euer", "votre", "oïèr"),
    ],
    phrases=[
        ("Das ist mein Bruder.", "C'est mon frère.", "dass isst maïn brudèr"),
        ("Meine Mutter heißt Anna.", "Ma mère s'appelle Anna.", "maïné moutèr haïsst Anna"),
        ("Wie heißt dein Vater?", "Comment s'appelle ton père ?", "vi haïsst daïn fatèr"),
        ("Unsere Familie ist groß.", "Notre famille est grande.", "ounzèré familïè isst gross"),
    ],
    exercices=[
        {"type": "qcm", "question": "Complète : « ___ Mutter ist Lehrerin. » (Ma mère est professeure.)",
         "choix": ["Mein", "Meine", "Meinen"], "bonne": 1,
         "explication": "« die Mutter » est féminin : meine Mutter."},
        {"type": "complete", "question": "Complète : « Das ist ___ Vater. » (C'est mon père.)",
         "reponses": ["mein"], "explication": "« der Vater » est masculin : mein Vater."},
        {"type": "qcm", "question": "Que signifie « ihr » ?",
         "choix": ["son (à elle)", "son (à lui)", "notre"], "bonne": 0,
         "explication": "sein = à lui, ihr = à elle."},
        {"type": "traduction", "question": "Traduis en allemand : « ma sœur »",
         "reponses": ["meine Schwester", "meine schwester"],
         "explication": "« die Schwester » est féminin : meine Schwester."},
        {"type": "complete", "question": "Complète : « ___ Eltern sind nett. » (Mes parents sont gentils.)",
         "reponses": ["Meine", "meine"],
         "explication": "Au pluriel, le possessif prend -e : meine Eltern."},
    ],
)

_lecon(
    cle="a1-15", niveau="A1", ordre=15, minutes=10,
    titre="L'accusatif : le complément d'objet",
    objectif="Accorder le nom quand il est le complément direct du verbe.",
    explication=(
        "Après « haben », « brauchen », « kaufen » ou « sehen », le nom est complément "
        "d'objet direct : c'est l'accusatif. Seul le masculin change : der devient den, "
        "ein devient einen. Le féminin, le neutre et le pluriel restent identiques : die "
        "Frau, das Kind, die Kinder. Les possessifs masculins prennent -en : meinen Vater, "
        "deinen Bruder. C'est le seul cas à retenir au niveau A1 : « Ich habe den "
        "Schlüssel. », « Ich brauche einen Stift. »"
    ),
    vocabulaire=[
        ("haben", "avoir", "habèn"),
        ("brauchen", "avoir besoin de", "braoukhèn"),
        ("kaufen", "acheter", "kaoufèn"),
        ("der Schlüssel", "la clé", "dèr shlussèl"),
        ("der Stift", "le stylo", "dèr shtift"),
        ("die Tasche", "le sac", "di tashè"),
    ],
    phrases=[
        ("Ich habe den Schlüssel.", "J'ai la clé.", "ikh habè dén shlussèl"),
        ("Ich brauche einen Stift.", "J'ai besoin d'un stylo.", "ikh braoukhè aïnen shtift"),
        ("Ich kaufe einen Apfel.", "J'achète une pomme.", "ikh kaoufè aïnen apfèl"),
        ("Hast du die Tasche?", "Tu as le sac ?", "hast dou di tashè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Complète : « Ich habe ___ Schlüssel. » (der Schlüssel)",
         "choix": ["der", "den", "dem"], "bonne": 1,
         "explication": "Masculin à l'accusatif : der → den."},
        {"type": "qcm", "question": "Complète : « Ich brauche ___ Tasche. » (die Tasche)",
         "choix": ["eine", "einen", "ein"], "bonne": 0,
         "explication": "Le féminin ne change pas : eine Tasche."},
        {"type": "complete", "question": "Complète : « Ich kaufe ___ Apfel. » (J'achète une pomme.)",
         "reponses": ["einen", "einen Apfel"],
         "explication": "« der Apfel » est masculin : einen Apfel."},
        {"type": "qcm", "question": "Quels noms ne changent pas à l'accusatif ?",
         "choix": ["le masculin seulement", "le féminin, le neutre et le pluriel", "tous"],
         "bonne": 1,
         "explication": "Seul le masculin est marqué."},
        {"type": "traduction", "question": "Traduis en allemand : « J'ai besoin d'un stylo. »",
         "reponses": ["ich brauche einen Stift", "Ich brauche einen Stift",
                      "ich brauche einen stift"],
         "explication": "brauchen + einen + nom masculin."},
    ],
)

_lecon(
    cle="a1-16", niveau="A1", ordre=16, minutes=10,
    titre="L'heure et la journée",
    objectif="Donner l'heure, comprendre « halb drei » et fixer un rendez-vous.",
    explication=(
        "Pour demander l'heure : « Wie viel Uhr ist es? » ou « Wie spät ist es? ». À "
        "l'écrit, aux gares et pour les rendez-vous, on lit de 0 à 24 heures : « Es ist "
        "vierzehn Uhr dreißig. » À l'oral, on utilise douze heures et deux pièges : « halb "
        "drei » veut dire 2 h 30 (la demie de la troisième heure), pas 3 h 30 ; « Viertel "
        "nach drei » = 3 h 15 et « Viertel vor drei » = 2 h 45. Pour l'heure exacte, on dit "
        "« um » : um acht Uhr (à 8 heures), um halb neun (à 8 h 30)."
    ),
    vocabulaire=[
        ("die Uhr", "l'heure, la montre", "di our"),
        ("halb", "et demie", "halp"),
        ("das Viertel", "le quart", "dass firtèl"),
        ("der Morgen", "le matin", "dèr morguèn"),
        ("der Abend", "le soir", "dèr abènt"),
        ("pünktlich", "à l'heure, ponctuel", "punkhtlikh"),
    ],
    phrases=[
        ("Wie viel Uhr ist es?", "Quelle heure est-il ?", "vi fil our isst èss"),
        ("Es ist halb acht.", "Il est 7 h 30.", "èss isst halp akht"),
        ("Der Kurs beginnt um neun Uhr.", "Le cours commence à 9 heures.",
         "dèr kours bèguint oum noïn our"),
        ("Ich komme um Viertel nach acht.", "J'arrive à 8 h 15.",
         "ikh komè oum firtèl nakh akht"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Es ist halb drei » ?",
         "choix": ["3 h 30", "2 h 30", "2 h 15"], "bonne": 1,
         "explication": "« halb drei » = la moitié de la troisième heure, donc 2 h 30."},
        {"type": "qcm", "question": "Comment demande-t-on l'heure ?",
         "choix": ["Wie viel Uhr ist es?", "Wie alt bist du?", "Wo ist die Uhr?"], "bonne": 0,
         "explication": "Littéralement « combien d'heures est-il ? »."},
        {"type": "complete", "question": "Complète : « Der Kurs beginnt ___ neun Uhr. » (à 9 heures)",
         "reponses": ["um"], "explication": "um + heure = à telle heure."},
        {"type": "traduction", "question": "Comment dit-on 8 h 15 ?",
         "reponses": ["Viertel nach acht", "viertel nach acht", "acht Uhr fünfzehn"],
         "explication": "Viertel nach acht = le quart après huit."},
        {"type": "qcm", "question": "À quelle heure correspond « Viertel vor drei » ?",
         "choix": ["3 h 15", "2 h 45", "3 h 45"], "bonne": 1,
         "explication": "« vor » = avant : un quart avant 3 heures, donc 2 h 45."},
    ],
)

_lecon(
    cle="a1-17", niveau="A1", ordre=17, minutes=10,
    titre="Manger et commander au restaurant",
    objectif="Commander un plat, demander l'addition et parler de ses repas.",
    explication=(
        "Pour commander poliment : « Ich möchte…, bitte. » ou « Ich nehme… » (je prends). "
        "On demande la carte avec « Die Speisekarte, bitte. » et l'addition avec « Die "
        "Rechnung, bitte. » Pour dire qu'on a faim ou soif : « Ich habe Hunger. », « Ich "
        "habe Durst. » Les repas : das Frühstück (petit-déjeuner), das Mittagessen "
        "(déjeuner), das Abendessen (dîner). Avant de manger, on souhaite « Guten "
        "Appetit! » ; en trinquant, on dit « Zum Wohl! »."
    ),
    vocabulaire=[
        ("das Restaurant", "le restaurant", "dass rèstorant"),
        ("die Speisekarte", "la carte, le menu", "di shpaïzèkartè"),
        ("die Rechnung", "l'addition", "di rèkhnoung"),
        ("das Wasser", "l'eau", "dass vassèr"),
        ("das Brot", "le pain", "dass broht"),
        ("lecker", "délicieux", "lèkèr"),
    ],
    phrases=[
        ("Ich habe Hunger.", "J'ai faim.", "ikh habè houngèr"),
        ("Die Speisekarte, bitte.", "La carte, s'il vous plaît.", "di shpaïzèkartè bitè"),
        ("Ich nehme Suppe und Brot.", "Je prends de la soupe et du pain.",
         "ikh némè zouppé ount broht"),
        ("Die Rechnung, bitte.", "L'addition, s'il vous plaît.", "di rèkhnoung bitè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment demande-t-on l'addition ?",
         "choix": ["Die Rechnung, bitte.", "Die Speisekarte, bitte.", "Guten Appetit!"],
         "bonne": 0, "explication": "die Rechnung = l'addition."},
        {"type": "qcm", "question": "Que veut dire « Ich habe Hunger » ?",
         "choix": ["J'ai soif", "J'ai faim", "Je suis fatigué"], "bonne": 1,
         "explication": "der Hunger = la faim ; der Durst = la soif."},
        {"type": "complete", "question": "Complète : « Ich ___ eine Suppe, bitte. » (Je prends une soupe.)",
         "reponses": ["nehme"], "explication": "nehmen = prendre ; ich nehme."},
        {"type": "traduction", "question": "Traduis en allemand : « L'eau, s'il vous plaît. »",
         "reponses": ["das Wasser bitte", "Das Wasser, bitte.", "wasser bitte"],
         "explication": "das Wasser + bitte."},
        {"type": "qcm", "question": "Que dit-on juste avant de manger ?",
         "choix": ["Zum Wohl!", "Guten Appetit!", "Gute Nacht!"], "bonne": 1,
         "explication": "« Zum Wohl! » sert à trinquer."},
    ],
)

_lecon(
    cle="a1-18", niveau="A1", ordre=18, minutes=11,
    titre="Les transports et demander son chemin",
    objectif="Prendre le bus ou le train et comprendre un itinéraire simple.",
    explication=(
        "Les transports : der Bus, der Zug (le train), die Straßenbahn (le tram), das "
        "Auto, das Fahrrad (le vélo) et zu Fuß (à pied). Pour demander son chemin : « Wie "
        "komme ich zum Bahnhof? » — on contracte « zu » + datif en zum (masculin et "
        "neutre) ou zur (féminin) : zum Bahnhof, zur Schule. Les réponses utiles : "
        "geradeaus (tout droit), links (à gauche), rechts (à droite), « die erste Straße "
        "links » (la première rue à gauche). On commence toujours par « Entschuldigung »."
    ),
    vocabulaire=[
        ("der Bahnhof", "la gare", "dèr banhof"),
        ("der Bus", "le bus", "dèr buss"),
        ("der Zug", "le train", "dèr tsoug"),
        ("die Straße", "la rue", "di shtrassé"),
        ("geradeaus", "tout droit", "guèradè-aos"),
        ("links / rechts", "à gauche / à droite", "links / rèkhts"),
    ],
    phrases=[
        ("Wie komme ich zum Bahnhof?", "Comment vais-je à la gare ?",
         "vi komè ikh tsum banhof"),
        ("Gehen Sie geradeaus.", "Allez tout droit.", "guéèn zi guèradè-aos"),
        ("Die erste Straße links.", "La première rue à gauche.", "di èrstè shtrassé links"),
        ("Ich fahre mit dem Bus.", "Je prends le bus.", "ikh farè mit dém buss"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « geradeaus » ?",
         "choix": ["à gauche", "tout droit", "à droite"], "bonne": 1,
         "explication": "geradeaus = droit devant soi."},
        {"type": "qcm", "question": "Complète : « Wie komme ich ___ Bahnhof? »",
         "choix": ["zum", "zur", "beim"], "bonne": 0,
         "explication": "« der Bahnhof » est masculin : zu + dem = zum."},
        {"type": "complete", "question": "Complète : « Die erste Straße ___ » (à gauche)",
         "reponses": ["links"], "explication": "links = à gauche, rechts = à droite."},
        {"type": "traduction", "question": "Traduis en allemand : « Je prends le train. »",
         "reponses": ["ich fahre mit dem Zug", "Ich fahre mit dem Zug",
                      "ich fahre mit dem zug"],
         "explication": "mit + datif : mit dem Zug."},
        {"type": "qcm", "question": "Quel transport roule sur des rails ?",
         "choix": ["der Bus", "der Zug", "das Fahrrad"], "bonne": 1,
         "explication": "der Zug = le train."},
    ],
)

_lecon(
    cle="a1-19", niveau="A1", ordre=19, minutes=10,
    titre="Le logement et la chambre",
    objectif="Décrire où l'on habite et situer un objet dans une pièce.",
    explication=(
        "Pour dire où l'on vit : « Ich wohne in einer Wohnung. » ou « Ich wohne in einem "
        "Haus. » Les pièces : das Wohnzimmer (salon), das Schlafzimmer (chambre), die "
        "Küche (cuisine), das Bad (salle de bain), der Balkon (balcon). « Es gibt… » = il "
        "y a, et il est suivi de l'accusatif : « Es gibt einen Balkon. » Pour situer, les "
        "prépositions in, auf, unter, neben, vor, hinter, zwischen se construisent avec le "
        "datif quand on répond à « où ? » : in der Küche, auf dem Tisch, neben dem Bett."
    ),
    vocabulaire=[
        ("die Wohnung", "l'appartement", "di vohnoung"),
        ("das Haus", "la maison", "dass haous"),
        ("die Küche", "la cuisine", "di kukhè"),
        ("das Schlafzimmer", "la chambre", "dass shlaf-tsimmer"),
        ("der Tisch", "la table", "dèr tish"),
        ("das Bett", "le lit", "dass bèt"),
    ],
    phrases=[
        ("Ich wohne in einer Wohnung.", "J'habite dans un appartement.",
         "ikh vohnè in aïnèr vohnoung"),
        ("Es gibt eine Küche und ein Bad.", "Il y a une cuisine et une salle de bain.",
         "èss guibt aïné kukhè ount aïn bad"),
        ("Das Buch liegt auf dem Tisch.", "Le livre est sur la table.",
         "dass boukh likht aouf dém tish"),
        ("Wo wohnst du?", "Où habites-tu ?", "voh vohnst dou"),
    ],
    exercices=[
        {"type": "qcm", "question": "Complète : « Es gibt ___ Balkon. » (Il y a un balcon.)",
         "choix": ["ein", "einen", "einem"], "bonne": 1,
         "explication": "« es gibt » appelle l'accusatif : einen Balkon."},
        {"type": "qcm", "question": "Comment dit-on « la cuisine » ?",
         "choix": ["das Schlafzimmer", "die Küche", "das Bad"], "bonne": 1,
         "explication": "die Küche = la cuisine."},
        {"type": "complete", "question": "Complète : « Das Buch liegt ___ dem Tisch. » (sur la table)",
         "reponses": ["auf"], "explication": "auf + datif : auf dem Tisch."},
        {"type": "traduction", "question": "Traduis en allemand : « J'habite dans une maison. »",
         "reponses": ["ich wohne in einem Haus", "Ich wohne in einem Haus",
                      "ich wohne in einem haus"],
         "explication": "« das Haus » est neutre : in einem Haus."},
        {"type": "qcm", "question": "Que signifie « Es gibt » ?",
         "choix": ["il y a", "il faut", "il est"], "bonne": 0,
         "explication": "Littéralement « il donne », mais on traduit par « il y a »."},
    ],
)

_lecon(
    cle="a1-20", niveau="A1", ordre=20, minutes=12,
    titre="Raconter ce qu'on a fait (Perfekt)",
    objectif="Parler du passé proche avec « haben » ou « sein » et le participe passé.",
    explication=(
        "Pour raconter au passé, l'allemand parlé utilise le parfait (Perfekt) : "
        "l'auxiliaire haben ou sein au présent, puis le participe passé à la FIN de la "
        "phrase. La plupart des verbes prennent haben : « Ich habe gearbeitet. » Les "
        "verbes de mouvement ou de changement d'état prennent sein : « Ich bin gefahren. », "
        "« Ich bin gekommen. » Le participe des verbes faibles se forme avec ge- et -t : "
        "machen → gemacht ; les verbes forts avec ge- et -en : essen → gegessen, gehen → "
        "gegangen, sehen → gesehen."
    ),
    vocabulaire=[
        ("haben", "avoir (auxiliaire)", "habèn"),
        ("sein", "être (auxiliaire)", "zaïn"),
        ("gemacht", "fait", "guèmakht"),
        ("gegessen", "mangé", "guègèssèn"),
        ("gefahren", "allé (en véhicule)", "guèfarèn"),
        ("gestern", "hier", "guèstèrn"),
    ],
    phrases=[
        ("Ich habe gestern gearbeitet.", "Hier, j'ai travaillé.",
         "ikh habè guèstèrn guè-arbaïtèt"),
        ("Ich bin nach Hause gegangen.", "Je suis rentré à la maison.",
         "ikh bin nakh haouzè guègangèn"),
        ("Wir haben zusammen gegessen.", "Nous avons mangé ensemble.",
         "vir habèn tsouzamèn guègèssèn"),
        ("Hast du gut geschlafen?", "Tu as bien dormi ?", "hast dou gout guèshlafèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Complète : « Ich ___ gestern gearbeitet. » (Hier, j'ai travaillé.)",
         "choix": ["bin", "habe", "hat"], "bonne": 1,
         "explication": "« arbeiten » se conjugue avec haben : ich habe gearbeitet."},
        {"type": "qcm", "question": "Quel auxiliaire utilise-t-on avec « gehen » ?",
         "choix": ["haben", "sein", "werden"], "bonne": 1,
         "explication": "Verbe de mouvement : ich bin gegangen."},
        {"type": "complete", "question": "Complète : « Ich habe Brot ___. » (J'ai mangé du pain.)",
         "reponses": ["gegessen"], "explication": "essen → gegessen."},
        {"type": "traduction", "question": "Traduis en allemand : « J'ai travaillé. »",
         "reponses": ["ich habe gearbeitet", "Ich habe gearbeitet"],
         "explication": "haben + participe passé en fin de phrase."},
        {"type": "qcm", "question": "Où se place le participe passé ?",
         "choix": ["au début", "juste après l'auxiliaire", "à la fin de la phrase"],
         "bonne": 2, "explication": "« Ich habe gestern gearbeitet. »"},
    ],
)

# ============================ NIVEAU A2 ====================================
_lecon(
    cle="a2-01", niveau="A2", ordre=1, minutes=10,
    titre="Présenter sa routine quotidienne",
    objectif="Raconter une journée avec les verbes séparables.",
    explication=(
        "Pour la routine, deux verbes reviennent sans cesse : « aufstehen » (se "
        "lever) et « einschlafen » (s'endormir). Ce sont des verbes **séparables** : "
        "le préfixe part à la fin de la phrase. « Ich stehe um sieben Uhr auf. » "
        "L'heure se dit avec « um » : um sieben Uhr."
    ),
    vocabulaire=[
        ("aufstehen", "se lever", "aoufshtéèn"), ("frühstücken", "prendre le petit-déjeuner", "frühshtukèn"),
        ("die Arbeit", "le travail", "di arbaït"), ("der Morgen", "le matin", "dèr morguèn"),
        ("der Abend", "le soir", "dèr abènt"), ("schlafen", "dormir", "shlafèn"),
    ],
    phrases=[
        ("Ich stehe um sieben Uhr auf.", "Je me lève à sept heures.", "ikh shtéè oum zibèn our aouf"),
        ("Nach dem Frühstück gehe ich zur Arbeit.",
         "Après le petit-déjeuner, je vais au travail.", "nakh déèm frühtshtuk guéè ikh tsour arbaït"),
        ("Am Abend sehe ich fern.", "Le soir, je regarde la télévision.", "am abènt zéè ikh fèrn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Où va le préfixe de « aufstehen » ?",
         "choix": ["juste après le verbe", "à la fin de la phrase", "il ne bouge pas"],
         "bonne": 1, "explication": "Ich stehe … auf : le préfixe ferme la phrase."},
        {"type": "complete", "question": "Complète : « Ich stehe um sieben Uhr ___ . »",
         "reponses": ["auf"], "explication": "aufstehen → stehe … auf."},
        {"type": "traduction", "question": "Traduis : « Ich frühstücke um acht Uhr. »",
         "reponses": ["je prends le petit-déjeuner à huit heures", "je prends mon petit-déjeuner à huit heures", "je petit-déjeune à huit heures"],
         "explication": "frühstücken = prendre le petit-déjeuner."},
    ],
)

_lecon(
    cle="a2-02", niveau="A2", ordre=2, minutes=10,
    titre="Faire les courses",
    objectif="Acheter au marché et demander une quantité.",
    explication=(
        "Pour acheter, on utilise « Ich hätte gern… » (je voudrais bien…) ou "
        "« Ich brauche… » (j'ai besoin de…). Les quantités : ein Kilo, ein Liter, "
        "ein Paket, eine Flasche. Au marché, on demande « Wieviel kostet das? » "
        "et l'on paie « bar » (en espèces) ou « mit Karte » (par carte)."
    ),
    vocabulaire=[
        ("das Brot", "le pain", "dass brot"), ("die Milch", "le lait", "di milkh"),
        ("das Obst", "les fruits", "dass opst"), ("das Gemüse", "les légumes", "dass guèmüzè"),
        ("das Kilo", "le kilo", "dass kilo"), ("die Rechnung", "l'addition", "di rèkhnioung"),
    ],
    phrases=[
        ("Ich hätte gern ein Kilo Tomaten.", "Je voudrais un kilo de tomates.",
         "ikh hètè guèrn aïn kilo tomatèn"),
        ("Haben Sie frisches Brot?", "Avez-vous du pain frais ?", "habèn zi frishèss brot"),
        ("Ich bezahle mit Karte.", "Je paie par carte.", "ikh bètsalè mit kartè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment demander poliment un produit ?",
         "choix": ["Ich hätte gern…", "Gib mir…", "Ich bin…"], "bonne": 0,
         "explication": "« Ich hätte gern » est la formule polie du commerce."},
        {"type": "traduction", "question": "Traduis : « das Gemüse »",
         "reponses": ["les légumes", "les legumes"], "explication": "das Gemüse = les légumes."},
        {"type": "complete", "question": "Complète : « ___ kostet das? » (Combien ça coûte ?)",
         "reponses": ["Wieviel", "wieviel", "Wie viel", "wie viel"], "explication": "Wieviel = combien."},
    ],
)

_lecon(
    cle="a2-03", niveau="A2", ordre=3, minutes=10,
    titre="Parler de ses activités",
    objectif="Dire ce que l'on aime faire pendant son temps libre.",
    explication=(
        "« gern » (volontiers) se place juste après le verbe : « Ich lese gern » "
        "(j'aime lire). Pour aimer une activité, on préfère souvent « Ich mag… » "
        "(j'aime bien) ou « Ich interessiere mich für… » (je m'intéresse à…). "
        "Le sport se pratique avec « spielen » : Fußball spielen, Tennis spielen."
    ),
    vocabulaire=[
        ("die Freizeit", "le temps libre", "di fraïtsaït"), ("lesen", "lire", "lézèn"),
        ("musik hören", "écouter de la musique", "mouzik heurèn"),
        ("Fußball spielen", "jouer au football", "foussbal shpilèn"),
        ("singen", "chanter", "zingèn"), ("tanzen", "danser", "tantsèn"),
    ],
    phrases=[
        ("In meiner Freizeit lese ich gern.", "Pendant mon temps libre, j'aime lire.",
         "in maïnèr fraïtsaït lévè ikh guèrn"),
        ("Ich interessiere mich für Musik.", "Je m'intéresse à la musique.",
         "ikh intèrèssirè mikh für mouzik"),
        ("Am Wochenende spiele ich Fußball.", "Le week-end, je joue au football.",
         "am vokhènèntè shpilè ikh foussbal"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Ich lese gern » ?",
         "choix": ["Je dois lire", "J'aime lire", "Je lis mal"], "bonne": 1,
         "explication": "gern + verbe = aimer faire cette activité."},
        {"type": "traduction", "question": "Traduis : « die Freizeit »",
         "reponses": ["le temps libre", "les loisirs", "loisirs"], "explication": "Freizeit = temps libre."},
        {"type": "complete", "question": "Complète : « Ich interessiere ___ für Musik. »",
         "reponses": ["mich"], "explication": "sich interessieren für : ich interessiere mich."},
    ],
)

_lecon(
    cle="a2-04", niveau="A2", ordre=4, minutes=11,
    titre="Comprendre des conversations simples",
    objectif="Repérer l'essentiel d'un échange à l'oral.",
    explication=(
        "À l'oral, on n'entend pas tout : on cherche l'essentiel (qui, quoi, où, "
        "quand). Quelques mots de liaison aident à suivre : « zuerst » (d'abord), "
        "« dann » (ensuite), « danach » (après), « schließlich » (enfin). Les "
        "Allemands parlent vite : demandez « Können Sie das wiederholen? »."
    ),
    vocabulaire=[
        ("zuerst", "d'abord", "tsouèrst"), ("dann", "ensuite", "dann"),
        ("danach", "après cela", "danakh"), ("schließlich", "enfin", "shliesslikh"),
        ("wiederholen", "répéter", "vidèrholèn"),
        ("Können Sie das wiederholen?", "Pouvez-vous répéter ?", "keunèn zi dass vidèrholèn"),
    ],
    phrases=[
        ("Zuerst frühstücke ich, dann gehe ich zur Arbeit.",
         "D'abord je déjeune, ensuite je vais au travail.",
         "tsouèrst frühtshtükè ikh, dann guéè ikh tsour arbaït"),
        ("Ich habe das nicht verstanden.", "Je n'ai pas compris.",
         "ikh habè dass nikht fèrshtandèn"),
        ("Können Sie bitte langsamer sprechen?",
         "Pouvez-vous parler plus lentement ?", "keunèn zi bitè langzamèr shprékhèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « danach » ?",
         "choix": ["d'abord", "après cela", "enfin"], "bonne": 1,
         "explication": "danach = après cela, puis."},
        {"type": "traduction", "question": "Traduis : « Ich habe das nicht verstanden. »",
         "reponses": ["je n'ai pas compris", "je n ai pas compris"],
         "explication": "verstehen = comprendre."},
        {"type": "complete", "question": "Complète : « Können Sie das bitte ___? » (répéter)",
         "reponses": ["wiederholen"], "explication": "wiederholen = répéter."},
    ],
)

_lecon(
    cle="a2-05", niveau="A2", ordre=5, minutes=10,
    titre="Décrire une personne",
    objectif="Parler du physique et du caractère de quelqu'un.",
    explication=(
        "Deux verbes : « sein » pour ce qu'on est (Ich bin geduldig) et « haben » "
        "pour ce qu'on possède (Ich habe braune Augen). Les adjectifs de caractère "
        "sont très utiles pour un dossier Au Pair : freundlich (aimable), "
        "geduldig (patient), zuverlässig (fiable), hilfsbereit (serviable)."
    ),
    vocabulaire=[
        ("freundlich", "aimable", "froïntlikh"), ("geduldig", "patient", "guèdouldikh"),
        ("zuverlässig", "fiable", "tsoufèrlèssikh"), ("hilfsbereit", "serviable", "hilfsbèraït"),
        ("die Augen", "les yeux", "di aougèn"), ("die Haare", "les cheveux", "di harè"),
    ],
    phrases=[
        ("Sie ist freundlich und geduldig.", "Elle est aimable et patiente.",
         "zi ist froïntlikh ount guèdouldikh"),
        ("Er hat braune Augen.", "Il a les yeux marron.", "éèr hat braounè aougèn"),
        ("Ich bin zuverlässig und hilfsbereit.", "Je suis fiable et serviable.",
         "ikh bin tsoufèrlèssikh ount hilfsbèraït"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « geduldig » ?",
         "choix": ["pressé", "patient", "fatigué"], "bonne": 1, "explication": "Geduld = la patience."},
        {"type": "traduction", "question": "Traduis : « zuverlässig »",
         "reponses": ["fiable", "sérieux", "serieux"], "explication": "zuverlässig = fiable."},
        {"type": "complete", "question": "Complète : « Sie ___ freundlich. » (Elle est aimable.)",
         "reponses": ["ist"], "explication": "sein → sie ist."},
    ],
)

_lecon(
    cle="a2-06", niveau="A2", ordre=6, minutes=10,
    titre="Exprimer ses besoins",
    objectif="Demander de l'aide et dire ce dont on a besoin.",
    explication=(
        "Trois formules couvrent presque tout : « Ich brauche… » (j'ai besoin de), "
        "« Ich möchte… » (je voudrais), « Können Sie mir helfen? » (pouvez-vous "
        "m'aider ?). Pour exprimer une obligation : « Ich muss… » (je dois). "
        "La forme polie utilise toujours le subjonctif « könnte » (pourrais)."
    ),
    vocabulaire=[
        ("brauchen", "avoir besoin de", "braoukhèn"), ("die Hilfe", "l'aide", "di hilfè"),
        ("müssen", "devoir", "müssèn"), ("können", "pouvoir", "keunèn"),
        ("dringend", "urgent", "dringuènt"), ("vielleicht", "peut-être", "filïkht"),
    ],
    phrases=[
        ("Ich brauche Hilfe.", "J'ai besoin d'aide.", "ikh braoukhè hilfè"),
        ("Können Sie mir bitte helfen?", "Pouvez-vous m'aider, s'il vous plaît ?",
         "keunèn zi mir bitè hèlfèn"),
        ("Ich muss noch etwas erledigen.", "Je dois encore faire quelque chose.",
         "ikh mouss nokh ètvas èrlédigèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Ich brauche… » ?",
         "choix": ["J'ai besoin de…", "Je donne…", "Je cherche…"], "bonne": 0,
         "explication": "brauchen = avoir besoin de."},
        {"type": "traduction", "question": "Traduis : « Können Sie mir helfen? »",
         "reponses": ["pouvez-vous m'aider", "pouvez vous m aider", "est-ce que vous pouvez m'aider"],
         "explication": "helfen = aider ; mir = à moi."},
        {"type": "complete", "question": "Complète : « Ich ___ noch etwas erledigen. » (Je dois encore faire quelque chose.)",
         "reponses": ["muss"], "explication": "müssen → ich muss."},
    ],
)

_lecon(
    cle="a2-07", niveau="A2", ordre=7, minutes=11,
    titre="Parler de ses expériences",
    objectif="Raconter au passé avec le parfait.",
    explication=(
        "Pour raconter ce qui s'est passé, l'allemand oral utilise le **parfait** : "
        "auxiliaire « haben » ou « sein » + participe passé. « Ich habe gearbeitet » "
        "(j'ai travaillé), « Ich bin gefahren » (j'ai pris la voiture). Les verbes "
        "de mouvement utilisent « sein ». Le participe se place à la fin."
    ),
    vocabulaire=[
        ("gearbeitet", "travaillé", "guèarbaïtèt"), ("gemacht", "fait", "guèmakht"),
        ("gefahren", "allé (en véhicule)", "guèfarèn"), ("gelernt", "appris", "guèlèrnt"),
        ("die Erfahrung", "l'expérience", "di èrfaroung"), ("schon", "déjà", "shon"),
    ],
    phrases=[
        ("Ich habe zwei Jahre als Babysitter gearbeitet.",
         "J'ai travaillé deux ans comme baby-sitter.",
         "ikh habè tsvaï yarè als bébisitèr guèarbaïtèt"),
        ("Ich bin schon nach Europa gefahren.",
         "Je suis déjà allé(e) en Europe.", "ikh bin shon nakh éouropa guèfarèn"),
        ("Ich habe Deutsch gelernt.", "J'ai appris l'allemand.", "ikh habè doïtch guèlèrnt"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel auxiliaire pour « Ich ___ nach Berlin gefahren » ?",
         "choix": ["habe", "bin", "ist"], "bonne": 1,
         "explication": "Les verbes de mouvement utilisent sein : ich bin gefahren."},
        {"type": "traduction", "question": "Traduis : « Ich habe Deutsch gelernt. »",
         "reponses": ["j'ai appris l'allemand", "j ai appris l allemand"],
         "explication": "lernen = apprendre ; participe : gelernt."},
        {"type": "complete", "question": "Complète : « Ich habe zwei Jahre ___ . » (travaillé)",
         "reponses": ["gearbeitet"], "explication": "arbeiten → gearbeitet."},
    ],
)

# ============================ NIVEAU B1 ====================================
_lecon(
    cle="b1-01", niveau="B1", ordre=1, minutes=12,
    titre="Communiquer avec fluidité",
    objectif="Tenir une conversation courante sans bloquer.",
    explication=(
        "À ce niveau, l'enjeu n'est pas le vocabulaire mais les **connecteurs** : "
        "« eigentlich » (en fait), « übrigens » (d'ailleurs), « trotzdem » "
        "(quand même), « deshalb » (c'est pourquoi). Ils donnent du temps pour "
        "réfléchir et rendent le discours naturel. Deux formules de secours : "
        "« Wie sagt man…? » (comment dit-on…) et « Moment, ich überlege » (un instant, je réfléchis)."
    ),
    vocabulaire=[
        ("eigentlich", "en fait", "aïguèntlikh"), ("übrigens", "d'ailleurs", "übriguèns"),
        ("trotzdem", "quand même", "trotstdéèm"), ("deshalb", "c'est pourquoi", "dèsshalb"),
        ("überlegen", "réfléchir", "überlégèn"),
        ("Wie sagt man das auf Deutsch?", "Comment dit-on en allemand ?", "vi zakht mann dass aouf doïtch"),
    ],
    phrases=[
        ("Eigentlich möchte ich in Deutschland studieren.",
         "En fait, je voudrais étudier en Allemagne.",
         "aïguèntlikh meukhtè ikh in doïtchland shtoudirèn"),
        ("Übrigens, ich spreche auch ein bisschen Englisch.",
         "D'ailleurs, je parle aussi un peu anglais.",
         "übriguèns, ikh shprékhè aokh aïn bisshèn ènglish"),
        ("Es war schwierig, trotzdem habe ich es geschafft.",
         "C'était difficile, j'y suis quand même arrivé(e).",
         "èss var shvirikh, trotstdéèm habè ikh èss guèshaft"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « deshalb » ?",
         "choix": ["cependant", "c'est pourquoi", "ensuite"], "bonne": 1,
         "explication": "deshalb = c'est pour cette raison."},
        {"type": "traduction", "question": "Traduis : « Wie sagt man das auf Deutsch? »",
         "reponses": ["comment dit-on ça en allemand", "comment dit on cela en allemand", "comment dit-on en allemand"],
         "explication": "Formule de secours indispensable."},
        {"type": "complete", "question": "Complète : « ___ möchte ich in Deutschland studieren. » (En fait…)",
         "reponses": ["Eigentlich", "eigentlich"], "explication": "eigentlich = en fait."},
    ],
)

_lecon(
    cle="b1-02", niveau="B1", ordre=2, minutes=12,
    titre="Expliquer ses projets",
    objectif="Parler de l'avenir avec « werden » et « vorhaben ».",
    explication=(
        "Deux façons de parler du futur : le futur simple avec « werden » (Ich "
        "werde in Deutschland leben) ou le présent + indication de temps, très "
        "courant (Nächtes Jahr gehe ich nach Deutschland). « vorhaben » (avoir "
        "l'intention) est parfait en entretien : « Was hast du vor? »"
    ),
    vocabulaire=[
        ("werden", "devenir / aller (futur)", "vérdèn"),
        ("vorhaben", "avoir l'intention", "forhabèn"),
        ("das Ziel", "le but", "dass tsil"), ("der Plan", "le plan", "dèr plan"),
        ("nächstes Jahr", "l'année prochaine", "nèkhtèss yar"),
        ("die Zukunft", "l'avenir", "di tsoukunft"),
    ],
    phrases=[
        ("Ich werde im Sommer nach Deutschland gehen.",
         "J'irai en Allemagne cet été.", "ikh vérdè im zomèr nakh doïtchland guéèn"),
        ("Mein Ziel ist es, Germanistik zu studieren.",
         "Mon but est d'étudier la germanistique.",
         "maïn tsil ist èss, guèrmanistik tsou shtoudirèn"),
        ("Was hast du nächstes Jahr vor?",
         "Qu'as-tu prévu pour l'année prochaine ?", "vass hast dou nèkhtèss yar for"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel verbe marque le futur ?",
         "choix": ["haben", "werden", "sein"], "bonne": 1,
         "explication": "werden + infinitif = futur."},
        {"type": "traduction", "question": "Traduis : « die Zukunft »",
         "reponses": ["l'avenir", "avenir", "le futur"], "explication": "Zukunft = avenir."},
        {"type": "complete", "question": "Complète : « Mein ___ ist es, in Deutschland zu arbeiten. » (but)",
         "reponses": ["Ziel", "ziel"], "explication": "das Ziel = le but."},
    ],
)

_lecon(
    cle="b1-03", niveau="B1", ordre=3, minutes=12,
    titre="Comprendre des conversations longues",
    objectif="Suivre un échange et en reformuler l'idée.",
    explication=(
        "Pour comprendre un long échange, on trie : sujet, positions, conclusion. "
        "Reformuler est une compétence à part entière : « Wenn ich das richtig "
        "verstehe, … » (si je comprends bien…), « Das heißt also, … » (cela veut "
        "donc dire…). Cela prouve à votre interlocuteur que vous suivez."
    ),
    vocabulaire=[
        ("verstehen", "comprendre", "fèrshtéèn"),
        ("meinen", "vouloir dire / penser", "maïnèn"),
        ("die Meinung", "l'avis", "di maïnioung"),
        ("zusammenfassen", "résumer", "tsouzamènfassèn"),
        ("das Thema", "le sujet", "dass téma"),
    ],
    phrases=[
        ("Wenn ich das richtig verstehe, suchst du eine Au-pair.",
         "Si je comprends bien, tu cherches une Au Pair.",
         "vèn ikh dass rikhtikh fèrshtéè, zoukhst dou aïnè Au-pair"),
        ("Das heißt also, du bist flexibel.",
         "Cela veut donc dire que tu es flexible.", "dass haïsst also, dou bist flèksibl"),
        ("Kannst du das zusammenfassen?", "Peux-tu résumer ?", "kannst dou dass tsouzamènfassèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Wenn ich das richtig verstehe… » ?",
         "choix": ["Si je comprends bien…", "Je ne comprends pas…", "Explique-moi…"],
         "bonne": 0, "explication": "Formule de reformulation utile en entretien."},
        {"type": "traduction", "question": "Traduis : « die Meinung »",
         "reponses": ["l'avis", "avis", "l'opinion", "opinion"], "explication": "die Meinung = l'avis."},
        {"type": "complete", "question": "Complète : « Das heißt ___, du bist flexibel. » (donc)",
         "reponses": ["also"], "explication": "also = donc."},
    ],
)

_lecon(
    cle="b1-04", niveau="B1", ordre=4, minutes=12,
    titre="Exprimer ses opinions",
    objectif="Donner son avis et le justifier poliment.",
    explication=(
        "Les formules d'opinion : « Ich finde, dass… » (je trouve que…), « Meiner "
        "Meinung nach… » (à mon avis…), « Ich bin der Meinung, dass… ». Pour "
        "nuancer : « einerseits… andererseits » (d'une part… d'autre part). "
        "Attention : avec « weil », le verbe passe à la fin."
    ),
    vocabulaire=[
        ("die Meinung", "l'opinion", "di maïnioung"),
        ("finden", "trouver (un avis)", "findèn"),
        ("zustimmen", "être d'accord", "tsoushtimèn"),
        ("widersprechen", "contredire", "vidèrshprékhèn"),
        ("vielleicht", "peut-être", "filïkht"),
    ],
    phrases=[
        ("Ich finde, dass Kinder viel Aufmerksamkeit brauchen.",
         "Je trouve que les enfants ont besoin de beaucoup d'attention.",
         "ikh findè, dass kindèr fil aoufmèrksamkaït braoukhèn"),
        ("Meiner Meinung nach ist das eine gute Idee.",
         "À mon avis, c'est une bonne idée.", "maïnèr maïnioung nakh ist dass aïnè goutè idé"),
        ("Da stimme ich dir zu.", "Là, je suis d'accord avec toi.", "da shtimè ikh dir tsou"),
    ],
    exercices=[
        {"type": "qcm", "question": "Après « weil », où va le verbe conjugué ?",
         "choix": ["en deuxième position", "à la fin", "en premier"], "bonne": 1,
         "explication": "weil est une conjonction subordonnante : verbe à la fin."},
        {"type": "traduction", "question": "Traduis : « Meiner Meinung nach… »",
         "reponses": ["à mon avis", "a mon avis", "selon moi"], "explication": "Formule d'opinion."},
        {"type": "complete", "question": "Complète : « Ich ___ , dass das stimmt. » (je trouve)",
         "reponses": ["finde"], "explication": "finden → ich finde."},
    ],
)

_lecon(
    cle="b1-05", niveau="B1", ordre=5, minutes=14,
    titre="Se préparer à un entretien en allemand",
    objectif="Répondre aux cinq questions classiques d'un entretien.",
    explication=(
        "Un entretien (Bewerbungsgespräch) suit presque toujours le même ordre : "
        "se présenter, expliquer sa motivation, décrire son expérience avec les "
        "enfants, parler de ses qualités, poser une question. Préparez trois "
        "phrases par thème : c'est suffisant et cela sonne naturel. Terminez "
        "toujours par une question (« Haben Sie noch Fragen an mich? »)."
    ),
    vocabulaire=[
        ("das Gespräch", "l'entretien", "dass guèshprékh"),
        ("die Motivation", "la motivation", "di motivatsionn"),
        ("die Erfahrung", "l'expérience", "di èrfaroung"),
        ("die Familie", "la famille", "di familïè"),
        ("die Aufgabe", "la tâche", "di aoufgabè"),
    ],
    phrases=[
        ("Ich bin geduldig und verantwortungsbewusst.",
         "Je suis patiente et responsable.", "ikh bin guèdouldikh ount fèrantvortoungsbèvoust"),
        ("Ich habe Erfahrung mit Kindern.", "J'ai de l'expérience avec les enfants.",
         "ikh habè èrfaroung mit kindèrn"),
        ("Haben Sie noch Fragen an mich?",
         "Avez-vous encore des questions à me poser ?", "habèn zi nokh fragèn an mikh"),
    ],
    exercices=[
        {"type": "qcm", "question": "Par quoi terminer un entretien ?",
         "choix": ["Par une question à la famille", "Par un silence", "Par une plainte"],
         "bonne": 0, "explication": "« Haben Sie noch Fragen an mich? » laisse une bonne impression."},
        {"type": "traduction", "question": "Traduis : « Ich habe Erfahrung mit Kindern. »",
         "reponses": ["j'ai de l'expérience avec les enfants", "j ai de l experience avec les enfants"],
         "explication": "Erfahrung mit = expérience avec."},
        {"type": "complete", "question": "Complète : « Ich bin geduldig und ___ . » (responsable)",
         "reponses": ["verantwortungsbewusst", "verantwortungsvoll"],
         "explication": "verantwortungsbewusst = responsable, conscient de ses responsabilités."},
    ],
)

# ============================ NIVEAU B2 ====================================
_lecon(
    cle="b2-01", niveau="B2", ordre=1, minutes=14,
    titre="Argumenter : thèse et contre-thèse",
    objectif="Défendre une position en la nuançant, à l'écrit comme à l'oral.",
    explication=(
        "En B2, on ne se contente plus de donner son avis : on organise une "
        "**argumentation**. La structure attendue est « einerseits… andererseits » "
        "(d'une part… d'autre part), puis une concession « zwar… aber » (certes… "
        "mais), une conséquence « deshalb/daher », une conclusion « deshalb "
        "komme ich zu dem Schluss, dass… ». « dennoch » (néanmoins) et « im "
        "Gegenteil » (au contraire) marquent l'opposition fine. Un débat réussi "
        "reprend l'argument de l'autre avant de le réfuter : « Du hast zwar "
        "recht, aber… »."
    ),
    vocabulaire=[
        ("das Argument", "l'argument", "dass argoumènt"),
        ("die Gegenposition", "la position opposée", "di guégènpozitsion"),
        ("einerseits", "d'une part", "aïnèrzaïts"),
        ("andererseits", "d'autre part", "andèrzaïts"),
        ("dennoch", "néanmoins", "dènokh"),
        ("widerlegen", "réfuter", "vidèrlégèn"),
        ("der Schluss", "la conclusion", "dèr shlouss"),
    ],
    phrases=[
        ("Einerseits spart man Zeit, andererseits verliert man den Kontakt.",
         "D'une part on gagne du temps, d'autre part on perd le contact.",
         "aïnèrzaïts shpart man tsaït, andèrzaïts fèrlirt man dèn kontakht"),
        ("Du hast zwar recht, aber die Kosten sind zu hoch.",
         "Tu as certes raison, mais les coûts sont trop élevés.",
         "dou hast tsvar rèkht, abèr di kostèn zint tsou hokh"),
        ("Deshalb komme ich zu dem Schluss, dass wir warten sollten.",
         "C'est pourquoi j'arrive à la conclusion que nous devrions attendre.",
         "dèsshalb komè ikh tsou dém shlouss, dass vir vartèn zoltèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « zwar… aber » ?",
         "choix": ["certes… mais", "parce que… donc", "d'abord… ensuite"], "bonne": 0,
         "explication": "zwar… aber introduit une concession suivie d'un contraste."},
        {"type": "qcm", "question": "Quel mot introduit une conclusion ?",
         "choix": ["dennoch", "deshalb", "übrigens"], "bonne": 1,
         "explication": "deshalb = c'est pourquoi. dennoch = néanmoins."},
        {"type": "qcm", "question": "« im Gegenteil » veut dire…",
         "choix": ["au contraire", "en général", "par exemple"], "bonne": 0,
         "explication": "im Gegenteil renforce l'opposition."},
        {"type": "complete", "question": "Complète : « ___ spart man Zeit, andererseits kostet es Arbeitsplätze. » (d'une part)",
         "reponses": ["einerseits", "Einerseits"], "explication": "einerseits ouvre la première branche de l'argumentation."},
    ],
)

_lecon(
    cle="b2-02", niveau="B2", ordre=2, minutes=14,
    titre="Konjunktiv II : hypothèses et politesse",
    objectif="Formuler une hypothèse, un conseil, une demande polie.",
    explication=(
        "Le subjonctif II exprime l'**irréel** et la **politesse**. Formes à "
        "connaître : wäre (serait), hätte (aurait), würde (ferait), könnte "
        "(pourrait), müsste (devrait), sollte (devrait, conseil). "
        "« Wenn ich Zeit hätte, würde ich mehr lesen. » Pour conseiller : "
        "« An deiner Stelle würde ich… » (à ta place, je…). Pour demander "
        "poliment : « Könnten Sie mir bitte helfen? » — beaucoup plus doux que "
        "« Können Sie… »."
    ),
    vocabulaire=[
        ("wäre", "serait", "vèrè"),
        ("hätte", "aurait", "hètè"),
        ("würde", "ferait (auxiliaire du conditionnel)", "vurdè"),
        ("könnte", "pourrait", "keuntè"),
        ("die Bedingung", "la condition", "di bèdingoung"),
        ("der Vorschlag", "la proposition", "dèr forshlak"),
    ],
    phrases=[
        ("Wenn ich in Deutschland wäre, würde ich jeden Tag Deutsch sprechen.",
         "Si j'étais en Allemagne, je parlerais allemand tous les jours.",
         "vèn ikh in doïtchland vèrè, vurdè ikh yédèn tak doïtch shprékhèn"),
        ("An deiner Stelle würde ich mich sofort bewerben.",
         "À ta place, je postulerais tout de suite.",
         "an daïnèr shtèlè vurdè ikh mikh zofort bèvèrbèn"),
        ("Könnten Sie mir bitte den Weg zeigen?",
         "Pourriez-vous m'indiquer le chemin, s'il vous plaît ?",
         "keuntèn zi mir bitè dèn vék tsaïgèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quelle est la forme correcte du Konjunktiv II de « sein » ?",
         "choix": ["bin", "wäre", "war"], "bonne": 1,
         "explication": "sein → wäre (irréel) ; war est le prétérit."},
        {"type": "qcm", "question": "« An deiner Stelle… » sert à…",
         "choix": ["donner un conseil", "raconter un souvenir", "compter"], "bonne": 0,
         "explication": "C'est la formule du conseil : à ta place…"},
        {"type": "qcm", "question": "Quelle demande est la plus polie ?",
         "choix": ["Gib mir das Buch!", "Könnten Sie mir das Buch geben?", "Ich will das Buch."],
         "bonne": 1, "explication": "Le Konjunktiv II adoucit la demande."},
        {"type": "complete", "question": "Complète : « Wenn ich Zeit ___ , würde ich mehr lesen. » (avais)",
         "reponses": ["hätte", "Hätte"], "explication": "haben → hätte au Konjunktiv II."},
    ],
)

_lecon(
    cle="b2-03", niveau="B2", ordre=3, minutes=14,
    titre="La voix passive (Passiv)",
    objectif="Décrire un processus sans nommer l'auteur.",
    explication=(
        "Le passif se forme avec **werden + participe II** : « Das Haus wird "
        "gebaut » (la maison est construite). L'agent facultatif se met avec "
        "« von » + datif : « Das Buch wurde von Goethe geschrieben ». Au passé : "
        "wurde + participe II. Avec un modal : « Das muss gemacht werden ». "
        "On l'emploie pour les **procédures**, les **règles** et les **articles "
        "de presse** : « Die Straße wird gesperrt »."
    ),
    vocabulaire=[
        ("werden", "devenir (aussi auxiliaire du passif)", "vèrdèn"),
        ("gebaut", "construit", "gèbaout"),
        ("die Maßnahme", "la mesure", "di massnâmè"),
        ("gesperrt", "fermé (barrage)", "gèshpèrt"),
        ("der Antrag", "la demande (administrative)", "dèr antrak"),
        ("bearbeitet", "traité (dossier)", "bèarbaïtèt"),
    ],
    phrases=[
        ("Die Anträge werden bis Freitag bearbeitet.",
         "Les demandes sont traitées jusqu'à vendredi.",
         "di antrègè vèrdèn bis fraïtakh bèarbaïtèt"),
        ("Das Formular muss online ausgefüllt werden.",
         "Le formulaire doit être rempli en ligne.",
         "dass formoular mouss onlaïn aousgèfult vèrdèn"),
        ("Die Brücke wurde 1990 gebaut.",
         "Le pont a été construit en 1990.",
         "di broukè vurdè naountsèkhntsikh gèbaout"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment se forme le passif au présent ?",
         "choix": ["haben + participe II", "werden + participe II", "sein + infinitif"], "bonne": 1,
         "explication": "werden + participe II = passif."},
        {"type": "qcm", "question": "« Die Straße wird gesperrt » signifie…",
         "choix": ["la rue est fermée", "la rue se ferme mal", "la rue fermera"], "bonne": 0,
         "explication": "Passif de procédure : la rue est fermée."},
        {"type": "qcm", "question": "Comment introduit-on l'agent du passif ?",
         "choix": ["mit + accusatif", "von + datif", "für + datif"], "bonne": 1,
         "explication": "von + datif : von Goethe, von der Lehrerin."},
        {"type": "complete", "question": "Complète : « Das Formular ___ ausgefüllt. » (doit être)",
         "reponses": ["muss", "muss zuerst"], "explication": "Modal + participe II + werden (werden sous-entendu à l'oral)."},
    ],
)

_lecon(
    cle="b2-04", niveau="B2", ordre=4, minutes=14,
    titre="Le style soutenu : nominalisation et prépositions",
    objectif="Écrire un texte administratif ou professionnel correct.",
    explication=(
        "L'allemand soutenu préfère les **groupes nominaux** aux verbes : "
        "« eine Entscheidung treffen » (prendre une décision) plutôt que "
        "« entscheiden ». Les prépositions du registre écrit : « wegen » "
        "(à cause de), « trotz » (malgré), « während » (pendant), "
        "« aufgrund » (en raison de) — toutes suivies du **génitif** : "
        "« wegen des Wetters ». « bezüglich » (concernant) ouvre un courrier : "
        "« Bezüglich Ihrer Anfrage… »."
    ),
    vocabulaire=[
        ("treffen", "prendre (une décision)", "tréfèn"),
        ("die Entscheidung", "la décision", "di èntshaïdoung"),
        ("wegen", "à cause de (+ génitif)", "végèn"),
        ("trotz", "malgré (+ génitif)", "trots"),
        ("aufgrund", "en raison de (+ génitif)", "aoufground"),
        ("bezüglich", "concernant", "bètsuglikh"),
    ],
    phrases=[
        ("Wegen des schlechten Wetters fällt der Kurs aus.",
         "À cause du mauvais temps, le cours est annulé.",
         "végèn dèss shlèkhtèn vètèrs fèlt dèr kours aouss"),
        ("Trotz der Schwierigkeiten haben wir das Ziel erreicht.",
         "Malgré les difficultés, nous avons atteint l'objectif.",
         "trots dèr shviriçkaïtèn habèn vir dass tsil èrraïkht"),
        ("Bezüglich Ihrer Anfrage teilen wir Ihnen mit, dass…",
         "Concernant votre demande, nous vous informons que…",
         "bètsuglikh irèr anfragè taïlèn vir inèn mit, dass"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel cas suit « wegen » ?",
         "choix": ["l'accusatif", "le datif", "le génitif"], "bonne": 2,
         "explication": "wegen + génitif : wegen des Wetters."},
        {"type": "qcm", "question": "Quel nom va avec « treffen » ?",
         "choix": ["eine Entscheidung", "ein Argument", "ein Formular"], "bonne": 0,
         "explication": "eine Entscheidung treffen = prendre une décision."},
        {"type": "qcm", "question": "« trotz » signifie…",
         "choix": ["malgré", "pendant", "grâce à"], "bonne": 0,
         "explication": "trotz + génitif = malgré."},
        {"type": "complete", "question": "Complète : « ___ der Schwierigkeiten haben wir es geschafft. » (Malgré)",
         "reponses": ["Trotz", "trotz"], "explication": "Trotz ouvre le groupe prépositionnel en tête de phrase."},
    ],
)

_lecon(
    cle="b2-05", niveau="B2", ordre=5, minutes=15,
    titre="Candidater : CV, lettre et entretien",
    objectif="Postuler en Allemagne avec le vocabulaire exact.",
    explication=(
        "Un dossier de candidature (die Bewerbung) comprend : der Lebenslauf "
        "(CV, souvent en tableau), das Anschreiben (lettre de motivation) et "
        "die Zeugnisse (diplômes). Un entretien : das Vorstellungsgespräch. "
        "On parle de ses Stärken (forces) et Schwächen (faiblesses) : "
        "« Ich bin belastbar » (je résiste à la pression), « Ich arbeite "
        "gerne im Team ». Question classique : « Warum haben Sie sich bei uns "
        "beworben? » (pourquoi avez-vous postulé chez nous ?)."
    ),
    vocabulaire=[
        ("die Bewerbung", "la candidature", "di bèvèrboung"),
        ("der Lebenslauf", "le CV", "dèr lèbènzlaouf"),
        ("das Anschreiben", "la lettre de motivation", "dass anshraïbèn"),
        ("das Vorstellungsgespräch", "l'entretien d'embauche", "dass forchtèloungsgèshprèkh"),
        ("belastbar", "résistant au stress", "bèlastbar"),
        ("die Erfahrung", "l'expérience", "di èrfaroung"),
    ],
    phrases=[
        ("Ich habe drei Jahre Erfahrung in diesem Bereich.",
         "J'ai trois ans d'expérience dans ce domaine.",
         "ikh habè draï yarè èrfaroung in dizèm bèraïkh"),
        ("Ich arbeite gerne im Team und bin flexibel.",
         "J'aime travailler en équipe et je suis flexible.",
         "ikh arbïtè guèrnè im tim ount bin flèksibl"),
        ("Warum haben Sie sich bei uns beworben?",
         "Pourquoi avez-vous postulé chez nous ?",
         "varoum habèn zi zikh baï ouns bèvorbèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « der Lebenslauf » ?",
         "choix": ["la lettre de motivation", "le CV", "l'entretien"], "bonne": 1,
         "explication": "der Lebenslauf = le parcours de vie, donc le CV."},
        {"type": "qcm", "question": "« Ich bin belastbar » veut dire…",
         "choix": ["je suis résistant au stress", "je suis disponible tout de suite", "je parle allemand"],
         "bonne": 0, "explication": "belastbar = qui supporte la charge."},
        {"type": "qcm", "question": "Quel document accompagne le CV ?",
         "choix": ["das Anschreiben", "die Zeugnisnote", "die Anmeldung"], "bonne": 0,
         "explication": "das Anschreiben = la lettre de motivation."},
        {"type": "complete", "question": "Complète : « Ich habe viel ___ mit Kindern. » (expérience)",
         "reponses": ["Erfahrung", "erfahrung"], "explication": "Erfahrung mit = expérience avec."},
    ],
)

_lecon(
    cle="b2-06", niveau="B2", ordre=6, minutes=15,
    titre="Discours rapporté et presse",
    objectif="Rapporter les propos d'autrui et lire un article allemand.",
    explication=(
        "Le discours rapporté utilise le **Konjunktiv I** : « Er sagt, er sei "
        "krank » (il dit qu'il est malade). Les formes fréquentes : sei (soit), "
        "habe (ait), könne (puisse), müsse (doive). Dans la presse : « laut "
        "Angaben » (selon des informations), die Schlagzeile (le titre), "
        "der Bericht (le reportage), die Quelle (la source). Attention : on "
        "ne recopie pas une information sans sa source — « laut Polizei »."
    ),
    vocabulaire=[
        ("die Schlagzeile", "le gros titre", "di shlaktsaïlè"),
        ("der Bericht", "le reportage", "dèr bèrikht"),
        ("die Quelle", "la source", "di kvèlè"),
        ("laut", "selon", "laout"),
        ("berichten", "rapporter", "bèrikhtèn"),
        ("angeblich", "soi-disant", "angèblikh"),
    ],
    phrases=[
        ("Er sagt, er habe keine Zeit.",
         "Il dit qu'il n'a pas le temps.",
         "èr zakht, èr habè kaïnè tsaït"),
        ("Laut Polizei ist niemand verletzt worden.",
         "Selon la police, personne n'a été blessé.",
         "laout politsaï ist nimant fèrlètst vordèn"),
        ("Die Zeitung berichtet über die neue Regelung.",
         "Le journal rapporte la nouvelle réglementation.",
         "di tsaïtoung bèrikhtèt übèr di noïè régèloung"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quel mode sert au discours rapporté ?",
         "choix": ["le Konjunktiv I", "le prétérit", "l'impératif"], "bonne": 0,
         "explication": "Le Konjunktiv I marque la citation, sans prendre parti."},
        {"type": "qcm", "question": "« laut Polizei » signifie…",
         "choix": ["selon la police", "contre la police", "avec la police"], "bonne": 0,
         "explication": "laut = selon (pour citer une source)."},
        {"type": "qcm", "question": "Que veut dire « angeblich » ?",
         "choix": ["soi-disant", "absolument", "prochainement"], "bonne": 0,
         "explication": "angeblich signale une information non vérifiée."},
        {"type": "complete", "question": "Complète : « Er sagt, er ___ krank. » (soit)",
         "reponses": ["sei", "Sei"], "explication": "sein → sei au Konjunktiv I."},
    ],
)

# ==================== PARCOURS AU PAIR (Deutsch für Au-pairs) ==============
_lecon(
    cle="aup-01", niveau="AUP", ordre=1, minutes=12,
    titre="Se présenter à une famille d'accueil",
    objectif="Faire une présentation de 30 secondes, claire et chaleureuse.",
    explication=(
        "Une présentation Au Pair se joue en quatre phrases : qui je suis, d'où je "
        "viens, ce que je fais, pourquoi je viens. Restez simple : la famille doit "
        "comprendre votre allemand, pas admirer votre grammaire. Sourire et "
        "regarder son interlocuteur comptent autant que les mots."
    ),
    vocabulaire=[
        ("die Gastfamilie", "la famille d'accueil", "di gastfamilïè"),
        ("vorstellen", "se présenter", "forchtèlèn"),
        ("Ich komme aus…", "Je viens de…", "ikh komè aos"),
        ("Ich bin … Jahre alt", "J'ai … ans", "ikh bin … yarè alt"),
        ("Ich freue mich", "Je suis ravi(e)", "ikh froïè mikh"),
    ],
    phrases=[
        ("Hallo, ich heiße Miora und komme aus Madagaskar.",
         "Bonjour, je m'appelle Miora et je viens de Madagascar.",
         "halo, ikh haïssè Miora ount komè aos Madagaskar"),
        ("Ich bin achtzehn Jahre alt und möchte Au-pair in Deutschland werden.",
         "J'ai dix-huit ans et je souhaite devenir Au Pair en Allemagne.",
         "ikh bin akhttséèn yarè alt ount meukhtè Au-pair in doïtchland vérdèn"),
        ("Ich freue mich auf das Gespräch.",
         "Je me réjouis de cette conversation.", "ikh froïè mikh aouf dass guèshprékh"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Ich komme aus Madagaskar » ?",
         "choix": ["J'habite à Madagascar", "Je viens de Madagascar", "Je vais à Madagascar"],
         "bonne": 1, "explication": "kommen aus = venir de."},
        {"type": "traduction", "question": "Traduis : « die Gastfamilie »",
         "reponses": ["la famille d'accueil", "famille d'accueil", "la famille hôte"],
         "explication": "Gast = hôte, invité."},
        {"type": "complete", "question": "Complète : « Ich habe ___ Jahre alt. » → écris plutôt la phrase correcte : « Ich ___ achtzehn Jahre alt. »",
         "reponses": ["bin"], "explication": "L'âge : ich bin … Jahre alt."},
    ],
)

_lecon(
    cle="aup-02", niveau="AUP", ordre=2, minutes=12,
    titre="Parler de son expérience avec les enfants",
    objectif="Raconter une expérience réelle avec des enfants.",
    explication=(
        "C'est LA question centrale d'un entretien Au Pair. Une expérience "
        "familiale compte autant qu'un emploi : frères et sœurs, cousins, "
        "baby-sitting bénévole. Donnez un âge et une activité, c'est plus "
        "convaincant qu'une phrase vague : « Ich habe einen Bruder, er ist acht »."
    ),
    vocabulaire=[
        ("aufpassen", "garder (des enfants)", "aoufpazèn"),
        ("die Babysitterin", "la baby-sitter", "di bébisitèrinn"),
        ("der Bruder / die Schwester", "le frère / la sœur", "dèr broudèr / di shvèstèr"),
        ("besuchen", "rendre visite / fréquenter", "bèzoukhèn"),
        ("die Schule", "l'école", "di shoulè"),
        ("helfen", "aider", "hèlfèn"),
    ],
    phrases=[
        ("Ich passe oft auf meine kleinen Cousins auf.",
         "Je garde souvent mes petits cousins.",
         "ikh passè oft aouf maïnè klaïnèn kousins aouf"),
        ("Ich habe meinem Bruder bei den Hausaufgaben geholfen.",
         "J'ai aidé mon frère à faire ses devoirs.",
         "ikh habè maïnem broudèr baï dèn hausaoufgabèn guèholfèn"),
        ("Ich spiele gern mit Kindern und bastle mit ihnen.",
         "J'aime jouer avec les enfants et bricoler avec eux.",
         "ikh shpilè guèrn mit kindèrn ount bastlè mit inèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « aufpassen » ?",
         "choix": ["attendre", "garder / surveiller", "apprendre"], "bonne": 1,
         "explication": "aufpassen = surveiller, garder des enfants."},
        {"type": "traduction", "question": "Traduis : « Ich spiele gern mit Kindern. »",
         "reponses": ["j'aime jouer avec les enfants", "j aime jouer avec des enfants"],
         "explication": "mit + datif : mit Kindern."},
        {"type": "complete", "question": "Complète : « Ich ___ auf meine kleinen Cousins auf. » (je garde)",
         "reponses": ["passe"], "explication": "aufpassen → ich passe … auf."},
    ],
)

_lecon(
    cle="aup-03", niveau="AUP", ordre=3, minutes=11,
    titre="Présenter ses qualités et ses motivations",
    objectif="Dire pourquoi vous voulez partir, et ce que vous apportez.",
    explication=(
        "Une motivation se construit en deux temps : ce que je cherche (découvrir "
        "la culture, progresser en allemand) et ce que j'apporte (patience, "
        "sérieux, envie de partager). Évitez « Ich weiß nicht » : même une "
        "réponse courte vaut mieux qu'un silence."
    ),
    vocabulaire=[
        ("die Motivation", "la motivation", "di motivatsionn"),
        ("geduldig", "patient", "guèdouldikh"),
        ("verantwortungsbewusst", "responsable", "fèrantvortoungsbèvoust"),
        ("die Kultur", "la culture", "di koultour"),
        ("kennenlernen", "faire connaissance avec", "kènènlèrnèn"),
    ],
    phrases=[
        ("Ich möchte die deutsche Sprache und Kultur kennenlernen.",
         "Je souhaite découvrir la langue et la culture allemandes.",
         "ikh meukhtè diï doïtchè shprakhè ount koultour kènènlèrnèn"),
        ("Ich bin freundlich, geduldig und verantwortungsbewusst.",
         "Je suis aimable, patiente et responsable.",
         "ikh bin froïntlikh, guèdouldikh ount fèrantvortoungsbèvoust"),
        ("Ich möchte selbstständiger werden.", "Je souhaite devenir plus autonome.",
         "ikh meukhtè zèlbshtèndigèr vérdèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « kennenlernen » ?",
         "choix": ["apprendre par cœur", "faire connaissance avec", "oublier"], "bonne": 1,
         "explication": "kennen (connaître) + lernen (apprendre) = découvrir."},
        {"type": "traduction", "question": "Traduis : « Ich bin geduldig. »",
         "reponses": ["je suis patient", "je suis patiente"], "explication": "geduldig = patient(e)."},
        {"type": "complete", "question": "Complète : « Ich möchte selbstständiger ___ . » (devenir)",
         "reponses": ["werden"], "explication": "werden = devenir."},
    ],
)

_lecon(
    cle="aup-04", niveau="AUP", ordre=4, minutes=11,
    titre="Parler de ses loisirs et de ses habitudes",
    objectif="Montrer que vous savez occuper des enfants.",
    explication=(
        "Les familles cherchent quelqu'un qui saura proposer des activités. Citez "
        "des choses simples et réalisables avec des enfants : dessiner, lire, "
        "chanter, jouer dehors, cuisiner. « basteln » (bricoler) et « vorlesen » "
        "(lire à voix haute) sont deux mots très appréciés."
    ),
    vocabulaire=[
        ("basteln", "bricoler", "bastlèn"), ("vorlesen", "lire à voix haute", "forlézèn"),
        ("zeichnen", "dessiner", "tsaïkhnèn"), ("kochen", "cuisiner", "kokhèn"),
        ("spazieren gehen", "se promener", "shpatsirèn guéèn"),
        ("die Gewohnheit", "l'habitude", "di guèvohnhaït"),
    ],
    phrases=[
        ("Ich bastle und zeichne gern mit Kindern.",
         "J'aime bricoler et dessiner avec les enfants.",
         "ikh bastlè ount tsaïkhnè guèrn mit kindèrn"),
        ("Ich lese den Kindern gern vor.", "J'aime faire la lecture aux enfants.",
         "ikh lévè dèn kindèrn guèrn for"),
        ("Jeden Tag gehen wir eine Stunde spazieren.",
         "Chaque jour, nous allons nous promener une heure.",
         "yédèn tak guéèn vir aïnè shtoundè shpatsirèn"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « vorlesen » ?",
         "choix": ["lire à voix haute", "écrire", "compter"], "bonne": 0,
         "explication": "vor (devant) + lesen (lire) = lire à voix haute."},
        {"type": "traduction", "question": "Traduis : « basteln »",
         "reponses": ["bricoler", "faire du bricolage", "bricolage"], "explication": "basteln = bricoler."},
        {"type": "complete", "question": "Complète : « Wir gehen jeden Tag ___ . » (nous promener)",
         "reponses": ["spazieren"], "explication": "spazieren gehen = se promener."},
    ],
)

_lecon(
    cle="aup-05", niveau="AUP", ordre=5, minutes=12,
    titre="Comprendre les consignes des parents",
    objectif="Recevoir une consigne et la reformuler pour vérifier.",
    explication=(
        "Une consigne mal comprise peut devenir un incident. La règle d'or : "
        "**répéter** avant d'agir. « Also, ich hole die Kinder um vier Uhr ab, "
        "richtig? » (donc je récupère les enfants à quatre heures, c'est bien ça ?). "
        "Les horaires se disent avec « um » + heure, la durée avec « von … bis »."
    ),
    vocabulaire=[
        ("die Anweisung", "la consigne", "di anvaïzoung"),
        ("abholen", "aller chercher", "apholèn"),
        ("bringen", "apporter / emmener", "bringèn"),
        ("pünktlich", "à l'heure", "pünktlikh"),
        ("zu Hause", "à la maison", "tsou haouzè"),
        ("Alles klar", "C'est compris", "allèss klar"),
    ],
    phrases=[
        ("Können Sie das bitte wiederholen?", "Pouvez-vous répéter, s'il vous plaît ?",
         "keunèn zi dass bitè vidèrholèn"),
        ("Also, ich hole die Kinder um vier Uhr ab, richtig?",
         "Donc je vais chercher les enfants à quatre heures, c'est bien ça ?",
         "also, ikh holè di kindèr oum fir our ap, rikhtikh"),
        ("Alles klar, ich mache das.", "C'est compris, je le fais.", "allèss klar, ikh makhè dass"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « abholen » ?",
         "choix": ["aller chercher quelqu'un", "raccompagner", "téléphoner"], "bonne": 0,
         "explication": "abholen = passer prendre quelqu'un."},
        {"type": "traduction", "question": "Traduis : « pünktlich »",
         "reponses": ["à l'heure", "a l heure", "ponctuel"], "explication": "pünktlich = à l'heure."},
        {"type": "complete", "question": "Complète : « Ich hole die Kinder ___ vier Uhr ab. »",
         "reponses": ["um"], "explication": "L'heure : um vier Uhr."},
    ],
)

_lecon(
    cle="aup-06", niveau="AUP", ordre=6, minutes=12,
    titre="Parler avec les enfants",
    objectif="Utiliser les phrases du quotidien avec un enfant.",
    explication=(
        "Avec les enfants, on utilise l'impératif et un vocabulaire simple. Les "
        "phrases les plus utiles : « Komm bitte her! » (viens), « Wasch dir die "
        "Hände » (lave-toi les mains), « Sei vorsichtig » (sois prudent), « Super "
        "gemacht! » (bravo !). L'encouragement compte autant que la consigne."
    ),
    vocabulaire=[
        ("herkommen", "venir ici", "hèrkomèn"),
        ("sich die Hände waschen", "se laver les mains", "zikh di hèndè vashèn"),
        ("vorsichtig", "prudent", "forziktikh"),
        ("spielen", "jouer", "shpilèn"),
        ("Super gemacht!", "Bravo !", "zoupèr guèmakht"),
    ],
    phrases=[
        ("Komm bitte her, wir essen jetzt.", "Viens, on mange maintenant.",
         "kom bitè hèr, vir èssèn yèts"),
        ("Wasch dir bitte die Hände.", "Lave-toi les mains, s'il te plaît.",
         "vash dir bitè di hèndè"),
        ("Sei vorsichtig auf der Treppe!", "Sois prudent dans l'escalier !",
         "zaï forziktikh aouf dèr trèpè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que signifie « Super gemacht! » ?",
         "choix": ["C'est raté !", "Bravo !", "Attention !"], "bonne": 1,
         "explication": "« bien fait » : bravo, félicitations."},
        {"type": "traduction", "question": "Traduis : « Sei vorsichtig! »",
         "reponses": ["sois prudent", "sois prudente", "fais attention"], "explication": "vorsichtig = prudent."},
        {"type": "complete", "question": "Complète : « ___ dir bitte die Hände. » (lave-toi)",
         "reponses": ["Wasch", "wasch"], "explication": "sich die Hände waschen → Wasch dir…"},
    ],
)

_lecon(
    cle="aup-07", niveau="AUP", ordre=7, minutes=14,
    titre="Préparer un entretien Au Pair",
    objectif="Préparer ses réponses aux questions les plus fréquentes.",
    explication=(
        "Un entretien Au Pair dure souvent 30 à 45 minutes en visioconférence. "
        "Préparez : votre présentation, votre expérience, vos qualités, vos "
        "questions. Testez votre matériel, installez-vous dans un endroit calme, "
        "et gardez sous les yeux trois phrases écrites — c'est autorisé et cela "
        "rassure."
    ),
    vocabulaire=[
        ("das Vorstellungsgespräch", "l'entretien d'embauche", "dass forchtèloungsguèshprékh"),
        ("die Frage", "la question", "di fragè"),
        ("die Antwort", "la réponse", "di antvort"),
        ("sich vorbereiten", "se préparer", "zikh forbèraïtèn"),
        ("die Unterlagen", "les documents", "di ountèrlagèn"),
    ],
    phrases=[
        ("Ich habe mich gut vorbereitet.", "Je me suis bien préparé(e).",
         "ikh habè mikh gout forbèraïtèt"),
        ("Darf ich eine Frage stellen?", "Puis-je poser une question ?",
         "darf ikh aïnè fragè shtèlèn"),
        ("Vielen Dank für das Gespräch.", "Merci beaucoup pour cet entretien.",
         "filèn dank für dass guèshprékh"),
    ],
    exercices=[
        {"type": "qcm", "question": "Comment demander à poser une question ?",
         "choix": ["Darf ich eine Frage stellen?", "Ich habe fertig.", "Keine Ahnung."],
         "bonne": 0, "explication": "Formule polie et très appréciée."},
        {"type": "traduction", "question": "Traduis : « Ich habe mich gut vorbereitet. »",
         "reponses": ["je me suis bien préparé", "je me suis bien preparee", "je me suis bien préparée"],
         "explication": "sich vorbereiten = se préparer."},
        {"type": "complete", "question": "Complète : « Vielen ___ für das Gespräch. » (merci)",
         "reponses": ["Dank", "dank"], "explication": "Vielen Dank = merci beaucoup."},
    ],
)

_lecon(
    cle="aup-08", niveau="AUP", ordre=8, minutes=13,
    titre="Répondre aux questions d'une famille d'accueil",
    objectif="Répondre aux questions délicates avec honnêteté.",
    explication=(
        "Trois questions reviennent toujours : « Pourquoi l'Allemagne ? », "
        "« Combien de temps ? » et « Que ferez-vous si l'enfant ne veut pas "
        "obéir ? ». Pour la dernière, montrez que vous restez calme et que vous "
        "prévenez les parents plutôt que de punir vous-même."
    ),
    vocabulaire=[
        ("die Dauer", "la durée", "di daour"),
        ("die Geduld", "la patience", "di guèdould"),
        ("die Regeln", "les règles", "di réguèln"),
        ("ruhig bleiben", "rester calme", "rouikh blaïbèn"),
        ("die Eltern informieren", "informer les parents", "di èltèrn informirèn"),
    ],
    phrases=[
        ("Ich möchte ein Jahr bleiben.", "Je souhaite rester un an.",
         "ikh meukhtè aïn yar blaïbèn"),
        ("Ich bleibe ruhig und spreche mit den Eltern.",
         "Je reste calme et je parle avec les parents.",
         "ikh blaïbè rouikh ount shprékhè mit dèn èltèrn"),
        ("Ich respektiere die Regeln der Familie.",
         "Je respecte les règles de la famille.",
         "ikh rèspektirè di réguèln dèr familïè"),
    ],
    exercices=[
        {"type": "qcm", "question": "Que faire si un enfant refuse d'obéir ?",
         "choix": ["Crier plus fort", "Rester calme et prévenir les parents",
                   "L'ignorer toute la journée"], "bonne": 1,
         "explication": "La bonne réponse attendue en entretien : calme + dialogue avec les parents."},
        {"type": "traduction", "question": "Traduis : « Ich respektiere die Regeln. »",
         "reponses": ["je respecte les règles", "je respecte les regles"], "explication": "Regeln = les règles."},
        {"type": "complete", "question": "Complète : « Ich bleibe ___ und spreche mit den Eltern. » (calme)",
         "reponses": ["ruhig"], "explication": "ruhig = calme."},
    ],
)

_lecon(
    cle="aup-09", niveau="AUP", ordre=9, minutes=15,
    titre="Simuler une conversation avec une famille allemande",
    objectif="Enchaîner un échange complet, de la présentation au départ.",
    explication=(
        "Cette leçon rassemble tout : saluer, se présenter, parler de son "
        "expérience, poser une question, conclure. Entraînez-vous à voix haute, "
        "puis avec le bouton 🔊 pour comparer votre prononciation. Un dialogue "
        "réussi n'est pas parfait : il est **compréhensible**."
    ),
    vocabulaire=[
        ("die Begrüßung", "l'accueil / la salutation", "di bègruüssoung"),
        ("der Abschied", "les adieux", "dèr apshièd"),
        ("sich bedanken", "remercier", "zikh bèdankèn"),
        ("das Interesse", "l'intérêt", "dass intèrèssè"),
    ],
    phrases=[
        ("Guten Tag, vielen Dank, dass ich mich vorstellen darf.",
         "Bonjour, merci de me permettre de me présenter.",
         "goutèn tak, filèn dank, dass ikh mikh forchtèlèn darf"),
        ("Ich habe drei Jahre Erfahrung mit Kindern und ich koche gern.",
         "J'ai trois ans d'expérience avec les enfants et j'aime cuisiner.",
         "ikh habè draï yarè èrfaroung mit kindèrn ount ikh kokhè guèrn"),
        ("Haben Sie noch Fragen? Ich freue mich auf Ihre Antwort.",
         "Avez-vous encore des questions ? Je me réjouis de votre réponse.",
         "habèn zi nokh fragèn · ikh froïè mikh aouf irè antvort"),
    ],
    exercices=[
        {"type": "qcm", "question": "Quelle est la bonne formule pour commencer ?",
         "choix": ["Guten Tag, vielen Dank, dass ich mich vorstellen darf.",
                   "Tschüss!", "Ich weiß nicht."], "bonne": 0,
         "explication": "Formule complète et polie d'ouverture."},
        {"type": "traduction", "question": "Traduis : « Ich freue mich auf Ihre Antwort. »",
         "reponses": ["je me réjouis de votre réponse", "je me rejouis de votre reponse", "j'attends votre réponse avec impatience"],
         "explication": "sich freuen auf = se réjouir de."},
        {"type": "complete", "question": "Complète : « Ich habe drei Jahre Erfahrung ___ Kindern. » (avec)",
         "reponses": ["mit"], "explication": "Erfahrung mit = expérience avec."},
    ],
)

# ---------------------------------------------------------------------------
# Build 1.038.1 — deux exercices de plus pour chaque leçon A1 d'origine.
# La leçon garde son texte et ses trois premiers exercices : on ajoute
# seulement du pratique, sans rien réécrire.
# ---------------------------------------------------------------------------
EXOS_A1_SUPPLEMENTAIRES = {
    "a1-01": [
        {"type": "qcm", "question": "Comment se prononce la lettre « v » dans « Vater » ?",
         "choix": ["[v] comme « vélo »", "[f] comme « fille »", "[w] comme « wagon »"],
         "bonne": 1, "explication": "« Vater » se prononce [fatèr]."},
        {"type": "complete", "question": "Complète : « Ich ___ meinen Namen. » (J'épelle mon nom.)",
         "reponses": ["buchstabiere"], "explication": "buchstabieren = épeler."},
    ],
    "a1-02": [
        {"type": "qcm", "question": "Que répond-on à « Wie heißt du? » (tutoiement) ?",
         "choix": ["Ich heiße Miora.", "Ich bin achtzehn.", "Aus Madagaskar."], "bonne": 0,
         "explication": "On répond avec « Ich heiße… » ou « Ich bin… »."},
        {"type": "complete", "question": "Complète : « ___ Abend! » (Bonsoir !)",
         "reponses": ["Guten", "guten"], "explication": "« Guten Abend » = bonsoir."},
    ],
    "a1-03": [
        {"type": "qcm", "question": "Comment dit-on 100 ?",
         "choix": ["hundert", "tausend", "zehn"], "bonne": 0,
         "explication": "hundert = 100, tausend = 1 000."},
        {"type": "complete", "question": "Écris 15 en toutes lettres : ___",
         "reponses": ["fünfzehn", "fuenfzehn"], "explication": "fünf + zehn = fünfzehn."},
    ],
    "a1-04": [
        {"type": "qcm", "question": "Quel mois est « der Januar » ?",
         "choix": ["janvier", "juin", "juillet"], "bonne": 0,
         "explication": "Januar = janvier, Juni = juin, Juli = juillet."},
        {"type": "complete", "question": "Complète : « ___ ist Montag. » (Aujourd'hui, c'est lundi.)",
         "reponses": ["Heute", "heute"], "explication": "heute = aujourd'hui."},
    ],
    "a1-05": [
        {"type": "qcm", "question": "Quelle couleur est « blau » ?",
         "choix": ["rouge", "bleu", "vert"], "bonne": 1,
         "explication": "blau = bleu ; rot = rouge ; grün = vert."},
        {"type": "traduction", "question": "Traduis en français : « das Buch »",
         "reponses": ["le livre"], "explication": "das Buch : neutre."},
    ],
    "a1-06": [
        {"type": "qcm", "question": "Que signifie « der Onkel » ?",
         "choix": ["l'oncle", "le cousin", "le grand-père"], "bonne": 0,
         "explication": "der Onkel = l'oncle ; die Tante = la tante."},
        {"type": "complete", "question": "Complète : « Das ist ___ Schwester. » (C'est ma sœur.)",
         "reponses": ["meine"], "explication": "« die Schwester » est féminin : meine."},
    ],
    "a1-07": [
        {"type": "qcm", "question": "Quelle est la forme de « haben » avec « wir » ?",
         "choix": ["habe", "habt", "haben"], "bonne": 2,
         "explication": "wir haben, ihr habt, sie haben."},
        {"type": "complete", "question": "Complète : « Er ___ Schüler. » (Il est élève.)",
         "reponses": ["ist"], "explication": "sein : ich bin, du bist, er ist."},
    ],
    "a1-08": [
        {"type": "qcm", "question": "Quelle phrase est correcte ?",
         "choix": ["Ich gehe heute zur Schule.", "Ich heute gehe zur Schule.",
                   "Heute ich gehe zur Schule."], "bonne": 0,
         "explication": "Le verbe conjugué occupe la deuxième place."},
        {"type": "traduction", "question": "Traduis en français : « Ich wohne in Antananarivo. »",
         "reponses": ["j'habite à antananarivo", "j’habite à antananarivo",
                      "je vis à antananarivo", "j'habite a antananarivo"],
         "explication": "wohnen = habiter."},
    ],
    "a1-09": [
        {"type": "qcm", "question": "Quel mot signifie « combien ? »",
         "choix": ["wie viel", "wo", "wer"], "bonne": 0,
         "explication": "wie viel = combien ; wo = où ; wer = qui."},
        {"type": "complete", "question": "Complète : « ___ heißt du? » (Comment t'appelles-tu ?)",
         "reponses": ["Wie", "wie"], "explication": "« Wie » = comment."},
    ],
    "a1-10": [
        {"type": "qcm", "question": "Que répond-on à « Wie geht es dir? »",
         "choix": ["Danke, gut.", "Ich heiße Miora.", "Das kostet 3 Euro."], "bonne": 0,
         "explication": "« Danke, gut » = merci, bien."},
        {"type": "traduction", "question": "Traduis en français : « Ich möchte ein Wasser, bitte. »",
         "reponses": ["je voudrais de l'eau s'il vous plaît", "je voudrais une eau s'il vous plaît",
                      "je voudrais de l'eau", "je voudrais une eau"],
         "explication": "möchten = voudrais."},
    ],
}

for _lecon_a1 in LECONS:
    _complement = EXOS_A1_SUPPLEMENTAIRES.get(_lecon_a1["cle"])
    if _complement:
        _lecon_a1["exercices"].extend(_complement)

# ---------------------------------------------------------------------------
# Bibliothèque de phrases (écran « Phrases »), avec prononciation simplifiée
# ---------------------------------------------------------------------------
PHRASES = [
    {"cle": "p01", "de": "Hallo! Ich heiße ...", "fr": "Bonjour ! Je m'appelle ...",
     "pron": "halo · ikh haïsse", "theme": "Se présenter"},
    {"cle": "p02", "de": "Ich komme aus Madagaskar.", "fr": "Je viens de Madagascar.",
     "pron": "ikh komè aos Madagaskar", "theme": "Se présenter"},
    {"cle": "p03", "de": "Ich bin ... Jahre alt.", "fr": "J'ai ... ans.",
     "pron": "ikh bin ... yarè alt", "theme": "Se présenter"},
    {"cle": "p04", "de": "Ich möchte Au-pair in Deutschland werden.",
     "fr": "Je souhaite devenir Au Pair en Allemagne.",
     "pron": "ikh meukhtè Au-pair in doïtchland vérdèn", "theme": "Projet Au Pair"},
    {"cle": "p05", "de": "Ich liebe Kinder und verbringe gerne Zeit mit ihnen.",
     "fr": "J'aime les enfants et j'aime passer du temps avec eux.",
     "pron": "ikh libè kindèr ount fèrbringè guèrnè tsaït mit inèn", "theme": "Projet Au Pair"},
    {"cle": "p06", "de": "Ich bin freundlich, geduldig und verantwortungsbewusst.",
     "fr": "Je suis aimable, patiente et responsable.",
     "pron": "ikh bin froïntlikh, guèdouldikh ount fèrantvortoungsbèvoust", "theme": "Qualités"},
    {"cle": "p07", "de": "Ich möchte die deutsche Sprache und Kultur kennenlernen.",
     "fr": "Je souhaite découvrir la langue et la culture allemandes.",
     "pron": "ikh meukhtè diï doïtchè shprakhè ount koultour kènènlèrnèn",
     "theme": "Motivation"},
    {"cle": "p08", "de": "Ich habe Erfahrung mit Kindern.",
     "fr": "J'ai de l'expérience avec les enfants.",
     "pron": "ikh habè èrfaroung mit kindèrn", "theme": "Expérience"},
    {"cle": "p09", "de": "Haben Sie noch Fragen an mich?",
     "fr": "Avez-vous encore des questions à me poser ?",
     "pron": "habèn zi nokh fragèn an mikh", "theme": "Entretien"},
    {"cle": "p10", "de": "Vielen Dank für das Gespräch.",
     "fr": "Merci beaucoup pour cet entretien.",
     "pron": "filèn dank für dass guèshprékh", "theme": "Entretien"},
    {"cle": "p11", "de": "Entschuldigung, können Sie das wiederholen?",
     "fr": "Excusez-moi, pouvez-vous répéter ?",
     "pron": "èntshouldigoung, keunèn zi dass vidèrholèn", "theme": "Se débrouiller"},
    {"cle": "p12", "de": "Ich verstehe nicht, bitte langsamer.",
     "fr": "Je ne comprends pas, plus lentement s'il vous plaît.",
     "pron": "ikh fèrshtéè nikht, bitè langzamèr", "theme": "Se débrouiller"},
]

# ---------------------------------------------------------------------------
# Build 1.041.2 — LE PROGRAMME OFFICIEL A1 (31 leçons, a1-21 → a1-51)
# ---------------------------------------------------------------------------
# Le fondateur a remis le sommaire du cours A1 (A1.1 puis A1.2 « Berlin ») et a
# demandé un cours long sur chaque sous-titre, avec exemples et exercices. Le
# contenu vit dans `app/deutsch_a1_programme/` (données pures) et vient
# s'ajouter ici, sans toucher aux vingt leçons historiques.
from .deutsch_a1_programme import LECONS as _LECONS_PROGRAMME_A1  # noqa: E402

for _nouvelle in _LECONS_PROGRAMME_A1:
    _lecon(**_nouvelle)


# ---------------------------------------------------------------------------
# Outils de lecture (utilisés par les routes et les tests)
# ---------------------------------------------------------------------------
def par_cle(cle: str):
    """La leçon correspondante, ou ``None``."""
    return next((l for l in LECONS if l["cle"] == cle), None)


def lecons_du_niveau(niveau: str):
    return sorted([l for l in LECONS if l["niveau"] == niveau], key=lambda l: l["ordre"])


def lecons_ordonnees():
    """Toutes les leçons dans l'ordre du parcours (A1 → A2 → B1 → Au Pair)."""
    ordre = {n["cle"]: i for i, n in enumerate(NIVEAUX)}
    return sorted(LECONS, key=lambda l: (ordre[l["niveau"]], l["ordre"]))


def index_lecon(cle: str) -> int:
    """Position de la leçon dans le parcours (0 = première). -1 si inconnue."""
    for i, lecon in enumerate(lecons_ordonnees()):
        if lecon["cle"] == cle:
            return i
    return -1


def total_lecons() -> int:
    return len(LECONS)


def phrase(cle: str):
    return next((p for p in PHRASES if p["cle"] == cle), None)


def verifier_exercice(exercice: dict, reponse) -> bool:
    """Corrige une réponse d'exercice — même logique que le navigateur.

    La correction vit ici, côté serveur : le navigateur ne fait qu'afficher le
    résultat, il ne décide jamais qu'une réponse est juste.
    """
    if exercice.get("type") == "qcm":
        try:
            return int(reponse) == int(exercice.get("bonne", -1))
        except (TypeError, ValueError):
            return False
    texte = str(reponse or "").strip().lower()
    texte = " ".join(texte.replace("’", "'").split())
    attendues = exercice.get("reponses") or []
    for candidate in attendues:
        if " ".join(str(candidate).strip().lower().replace("’", "'").split()) == texte:
            return True
    return False


# Sanity check au chargement : une leçon mal formée doit se voir tout de suite.
for _l in LECONS:
    assert _l["niveau"] in {n["cle"] for n in NIVEAUX}, _l["cle"]
    assert _l["vocabulaire"] and _l["phrases"] and _l["exercices"], _l["cle"]
    for _e in _l["exercices"]:
        if _e["type"] == "qcm":
            assert 0 <= _e["bonne"] < len(_e["choix"]), _l["cle"]
        else:
            assert _e.get("reponses"), _l["cle"]
