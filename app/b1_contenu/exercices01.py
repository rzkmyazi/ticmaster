# -*- coding: utf-8 -*-
"""
Module 1 — Exercices
=====================

PARTIE 1 du cahier des charges : « Ne jamais mélanger les leçons et les
exercices. » Les exercices vivent donc dans un fichier distinct, avec leurs
propres identifiants (`m01-l01-ex01`), et se consultent depuis la section
« Exercices » sans passer par la leçon.

Six types, notés différemment :

- `qcm`        une bonne réponse parmi plusieurs
- `vrai_faux`  jugement
- `complete`   un trou à remplir (plusieurs réponses acceptées)
- `ordre`      remettre les mots dans l'ordre
- `appariement`relier deux colonnes
- `correction` trouver et corriger l'erreur
- `traduction` traduire dans un sens ou dans l'autre

Chaque question porte son **explication en français** : votre Partie 7 exige
que la correction dise *pourquoi*, pas seulement *quoi*.
"""

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle,
        "module_cle": "m01",
        "lecon_cle": lecon,
        "type": type_,
        "difficulte": difficulte,
        "consigne": consigne,
        "questions": questions,
        "points": points if points is not None else len(questions),
    })


# ===========================================================================
# LEÇON 1 — Futur I
# ===========================================================================
_ex("m01-l01-ex01", "m01-l01", "qcm", "facile",
    "Choisissez la forme correcte de werden.",
    [
        {"q": "Ich ___ morgen früh aufstehen.",
         "choix": ["werde", "wirst", "wird"], "bonne": 0,
         "explication": "À la première personne du singulier, werden donne "
                        "« werde ». Les formes sont : ich werde, du wirst, "
                        "er/sie/es wird."},
        {"q": "Du ___ das sicher schaffen.",
         "choix": ["werde", "wirst", "werdet"], "bonne": 1,
         "explication": "Deuxième personne du singulier : du wirst. Attention, "
                        "le radical change (e → i) et la terminaison est -st."},
        {"q": "Meine Eltern ___ uns besuchen.",
         "choix": ["werden", "wird", "werdet"], "bonne": 0,
         "explication": "« Meine Eltern » est un pluriel : wir/sie werden. "
                        "« wird » est réservé à la troisième personne du singulier."},
        {"q": "Ihr ___ heute viel lernen.",
         "choix": ["werden", "werdet", "wird"], "bonne": 1,
         "explication": "Deuxième personne du pluriel : ihr werdet. C'est la "
                        "seule forme qui ne prenne pas -en au pluriel."},
    ])

_ex("m01-l01-ex02", "m01-l01", "ordre", "intermédiaire",
    "Remettez les mots dans l'ordre correct.",
    [
        {"q": "werde / nach Berlin / ich / fahren / morgen",
         "bonne": "Ich werde morgen nach Berlin fahren.",
         "explication": "Position 1 : sujet. Position 2 : werden conjugué. "
                        "Milieu : indication de temps puis de lieu. Fin : "
                        "l'infinitif."},
        {"q": "lernen / du / wirst / Deutsch / nächstes Jahr",
         "bonne": "Du wirst nächstes Jahr Deutsch lernen.",
         "explication": "L'infinitif ferme toujours la phrase. L'indication de "
                        "temps vient avant l'objet."},
        {"q": "wird / sie / ein Haus / kaufen / bald",
         "bonne": "Sie wird bald ein Haus kaufen.",
         "explication": "L'adverbe « bald » se place juste après le verbe "
                        "conjugué, avant l'objet."},
        {"q": "am Wochenende / wir / arbeiten / werden / viel",
         "bonne": "Am Wochenende werden wir viel arbeiten.",
         "explication": "Quand la phrase commence par un complément, le sujet "
                        "passe après le verbe : c'est l'inversion, obligatoire."},
    ])

_ex("m01-l01-ex03", "m01-l01", "correction", "avancé",
    "Chaque phrase contient une erreur. Corrigez-la.",
    [
        {"q": "Ich werde nach Deutschland fahren im Sommer.",
         "bonne": "Ich werde im Sommer nach Deutschland fahren.",
         "explication": "Rien ne se place après l'infinitif en fin de "
                        "proposition principale. L'indication de temps remonte "
                        "avant l'infinitif."},
        {"q": "Ich werde bin morgen Lehrer.",
         "bonne": "Ich werde morgen Lehrer.",
         "explication": "werden ne prend pas sein comme auxiliaire : il est "
                        "lui-même le verbe. « Ich werde Lehrer » = je deviens "
                        "professeur ; au futur, on dirait « Ich will Lehrer "
                        "werden »."},
        {"q": "Wirst du kommen? Ja, ich werde.",
         "bonne": "Wirst du kommen? Ja, ich werde kommen.",
         "explication": "En allemand, werden ne reste pas seul en fin de "
                        "phrase pour reprendre un verbe, contrairement à "
                        "l'anglais (Yes, I will)."},
        {"q": "Wir werden haben viel Zeit.",
         "bonne": "Wir werden viel Zeit haben.",
         "explication": "L'infinitif occupé la dernière position, l'objet se "
                        "place avant lui."},
    ])

_ex("m01-l01-ex04", "m01-l01", "traduction", "intermédiaire",
    "Traduisez en allemand, au futur I.",
    [
        {"q": "Demain, j'irai à Antananarivo.",
         "bonne": ["Ich werde morgen nach Antananarivo fahren.",
                   "Morgen werde ich nach Antananarivo fahren."],
         "explication": "Les deux ordres sont corrects : l'indication de temps "
                        "peut ouvrir la phrase, avec inversion."},
        {"q": "Nous apprendrons l'allemand ensemble.",
         "bonne": ["Wir werden zusammen Deutsch lernen."],
         "explication": "« zusammen » se place avant l'objet et l'infinitif "
                        "ferme la phrase."},
        {"q": "Il ne viendra pas demain.",
         "bonne": ["Er wird morgen nicht kommen.",
                   "Morgen wird er nicht kommen."],
         "explication": "nicht se place juste avant l'infinitif final."},
        {"q": "Est-ce que tu feras tes devoirs ce soir ?",
         "bonne": ["Wirst du heute Abend deine Hausaufgaben machen?",
                   "Wirst du deine Hausaufgaben heute Abend machen?"],
         "explication": "Question : le verbe conjugué (wirst) passe en "
                        "position 1, le sujet juste après."},
    ])

_ex("m01-l01-ex05", "m01-l01", "vrai_faux", "facile",
    "Vrai ou faux ? Corrigez mentalement les phrases fausses.",
    [
        {"q": "« Morgen fahre ich nach Berlin » est incorrect : il faut "
              "obligatoirement employer werden pour parler du futur.",
         "bonne": False,
         "explication": "FAUX. Le présent accompagné d'une indication de temps "
                        "est la manière la plus courante de parler du futur en "
                        "allemand. werden ajoute une nuance d'insistance."},
        {"q": "Dans « Ich werde Deutsch lernen », l'infinitif se trouve en fin "
              "de phrase.",
         "bonne": True,
         "explication": "VRAI. C'est la parenthèse verbale (Satzklammer) : "
                        "werden en position 2, l'infinitif à la fin."},
        {"q": "« Ich werde Lehrer » signifie « je serai professeur ».",
         "bonne": False,
         "explication": "FAUX. Cela signifie « je deviens professeur ». "
                        "werden + nom = devenir."},
        {"q": "Le futur I peut exprimer une supposition sur le présent.",
         "bonne": True,
         "explication": "VRAI. « Er wird krank sein » peut signifier « il doit "
                        "être malade ». Le contexte décide."},
    ])

# ===========================================================================
# LEÇON 2 — Projets et intentions
# ===========================================================================
_ex("m01-l02-ex01", "m01-l02", "qcm", "facile",
    "Choisissez la construction correcte.",
    [
        {"q": "Ich ___ nach Deutschland zu fahren.",
         "choix": ["habe vor", "will", "möchte"], "bonne": 0,
         "explication": "Seuls vorhaben, planen et beabsichtigen acceptent "
                        "zu + infinitif. wollen et möchten prennent "
                        "l'infinitif nu."},
        {"q": "Ich möchte Deutsch ___.",
         "choix": ["zu lernen", "lernen", "lerne"], "bonne": 1,
         "explication": "möchten est un verbe de modalité : infinitif nu, "
                        "sans zu, en fin de phrase."},
        {"q": "Wir planen, im Sommer ___.",
         "choix": ["reisen", "zu reisen", "reist"], "bonne": 1,
         "explication": "planen est un verbe ordinaire : il exige zu + "
                        "infinitif. Et la virgule est obligatoire."},
        {"q": "Ich lerne Deutsch, ___ in Deutschland zu studieren.",
         "choix": ["um", "damit", "weil"], "bonne": 0,
         "explication": "Le même sujet dans les deux propositions → um … zu. "
                        "damit s'emploierait si les sujets diffèrent."},
    ])

_ex("m01-l02-ex02", "m01-l02", "complete", "intermédiaire",
    "Complétez avec zu (si nécessaire) ou rien du tout.",
    [
        {"q": "Ich habe vor, nach Wien ___ fahren.",
         "bonne": ["zu"], "explication": "vorhaben exige zu + infinitif."},
        {"q": "Sie will ein Haus ___ kaufen.",
         "bonne": [""], "explication": "wollen est un modal : pas de zu."},
        {"q": "Wir beabsichtigen, die Firma ___ verkaufen.",
         "bonne": ["zu"], "explication": "beabsichtigen exige zu."},
        {"q": "Möchtest du etwas ___ trinken?",
         "bonne": [""], "explication": "möchten est un modal : pas de zu."},
        {"q": "Ich habe mir vorgenommen, mehr ___ lesen.",
         "bonne": ["zu"], "explication": "sich vornehmen exige zu + infinitif."},
    ])

_ex("m01-l02-ex03", "m01-l02", "appariement", "intermédiaire",
    "Reliez chaque verbe à sa construction.",
    [
        {"q": "wollen", "bonne": "infinitif nu", "choix": ["infinitif nu", "zu + infinitif", "dass + subordonnée"],
         "explication": "wollen est un modal : « Ich will lernen. »"},
        {"q": "vorhaben", "bonne": "zu + infinitif", "choix": ["infinitif nu", "zu + infinitif", "dass + subordonnée"],
         "explication": "« Ich habe vor, zu lernen. »"},
        {"q": "planen", "bonne": "zu + infinitif", "choix": ["infinitif nu", "zu + infinitif", "dass + subordonnée"],
         "explication": "« Ich plane, zu lernen. »"},
        {"q": "möchten", "bonne": "infinitif nu", "choix": ["infinitif nu", "zu + infinitif", "dass + subordonnée"],
         "explication": "« Ich möchte lernen. »"},
        {"q": "hoffen", "bonne": "dass + subordonnée", "choix": ["infinitif nu", "zu + infinitif", "dass + subordonnée"],
         "explication": "hoffen se construit le plus souvent avec dass : "
                        "« Ich hoffe, dass du kommst. »"},
    ])

_ex("m01-l02-ex04", "m01-l02", "traduction", "avancé",
    "Traduisez en allemand en employant le verbe indiqué.",
    [
        {"q": "J'ai l'intention d'apprendre l'allemand. (vorhaben)",
         "bonne": ["Ich habe vor, Deutsch zu lernen."],
         "explication": "vorhaben + virgule + zu + infinitif en fin."},
        {"q": "Nous prévoyons de partir en juillet. (planen)",
         "bonne": ["Wir planen, im Juli abzufahren.",
                   "Wir planen, im Juli zu fahren."],
         "explication": "planen + zu. Si le verbe est séparable, zu se colle "
                        "à l'infinitif : abzufahren."},
        {"q": "Je me suis promis de lire davantage. (sich vornehmen)",
         "bonne": ["Ich habe mir vorgenommen, mehr zu lesen."],
         "explication": "Parfait de sich vornehmen : habe mir vorgenommen."},
        {"q": "Elle économise pour acheter une voiture. (um … zu)",
         "bonne": ["Sie spart, um ein Auto zu kaufen."],
         "explication": "um + complément + zu + infinitif. Même sujet : ella "
                        "économise et ella achète."},
    ])

_ex("m01-l02-ex05", "m01-l02", "correction", "avancé",
    "Corrigez l'erreur de construction.",
    [
        {"q": "Ich will zu lernen Deutsch.",
         "bonne": "Ich will Deutsch lernen.",
         "explication": "Deux fautes : zu est interdit avec wollen, et "
                        "l'infinitif doit précéder le complément."},
        {"q": "Ich habe vor nach Hause zu gehen.",
         "bonne": "Ich habe vor, nach Hause zu gehen.",
         "explication": "La virgule est obligatoire devant zu + infinitif "
                        "dépendant de vorhaben."},
        {"q": "Um Deutsch lernen, ich brauche Zeit.",
         "bonne": "Um Deutsch zu lernen, brauche ich Zeit.",
         "explication": "Il manque zu devant l'infinitif, et la principale "
                        "doit commencer par le verbe après la virgule."},
        {"q": "Ich strebe an eine Ausbildung.",
         "bonne": "Ich strebe eine Ausbildung an.",
         "explication": "anstreben est séparable : la particule an reste en "
                        "fin de proposition."},
    ])

# ===========================================================================
# LEÇON 3 — Hypothèses
# ===========================================================================
_ex("m01-l03-ex01", "m01-l03", "qcm", "facile",
    "wenn, falls, als ou wann ?",
    [
        {"q": "___ ich Zeit habe, komme ich mit.",
         "choix": ["Wenn", "Wann", "Als"], "bonne": 0,
         "explication": "Condition future ou habituelle → wenn."},
        {"q": "___ warst du in Berlin?",
         "choix": ["Wenn", "Wann", "Falls"], "bonne": 1,
         "explication": "Question directe sur le temps → wann."},
        {"q": "___ ich klein war, wohnten wir in Toamasina.",
         "choix": ["Wenn", "Wann", "Als"], "bonne": 2,
         "explication": "Événement unique du passé → als. « Quand j'étais "
                        "petit » est une fois, pas une répétition."},
        {"q": "___ du kommst, bring bitte Brot mit.",
         "choix": ["Als", "Falls", "Wann"], "bonne": 1,
         "explication": "L'arrivée est incertaine → falls, « au cas où »."},
        {"q": "Immer ___ es schneite, freuten sich die Kinder.",
         "choix": ["wenn", "als", "wann"], "bonne": 0,
         "explication": "Répétition dans le passé → wenn, avec « immer »."},
    ])

_ex("m01-l03-ex02", "m01-l03", "ordre", "intermédiaire",
    "Remettez dans l'ordre : attention à l'inversion.",
    [
        {"q": "Zeit / ich / wenn / habe / komme / ich",
         "bonne": "Wenn ich Zeit habe, komme ich.",
         "explication": "Subordonnée en position 1 → la principale commence "
                        "par le verbe."},
        {"q": "regnet / falls / es / bleiben / wir / zu Hause",
         "bonne": "Falls es regnet, bleiben wir zu Hause.",
         "explication": "Même règle avec falls : verbe de la subordonnée en "
                        "fin, verbe de la principale en position 1."},
        {"q": "komme / wahrscheinlich / ich / später",
         "bonne": "Wahrscheinlich komme ich später.",
         "explication": "Adverbe en position 1 → verbe en position 2, sujet "
                        "après."},
        {"q": "du / das / schaffst / bestimmt",
         "bonne": "Bestimmt schaffst du das.",
         "explication": "bestimmt en tête : verbe en position 2."},
    ])

_ex("m01-l03-ex03", "m01-l03", "complete", "intermédiaire",
    "Complétez avec l'adverbe qui correspond au degré de certitude indiqué.",
    [
        {"q": "Es regnet morgen. (probabilité forte) → Es wird ___ regnen.",
         "bonne": ["wahrscheinlich", "bestimmt", "sicher"],
         "explication": "Trois adverbes conviennent pour une forte "
                        "probabilité ; wahrscheinlich est le plus neutre."},
        {"q": "Ich weiß es nicht genau, aber ___ komme ich. (doute)",
         "bonne": ["vielleicht"],
         "explication": "vielleicht exprime le doute, l'éventualité."},
        {"q": "Das ist ___ unmöglich. (quasi-certitude négative)",
         "bonne": ["kaum"],
         "explication": "kaum = presque pas. « Das ist kaum unmöglich » = "
                        "c'est presque impossible."},
        {"q": "___ rufe ich dich an. (dans tous les cas)",
         "bonne": ["auf jeden Fall", "unbedingt"],
         "explication": "auf jeden Fall = dans tous les cas ; unbedingt = "
                        "absolument."},
    ])

_ex("m01-l03-ex04", "m01-l03", "vrai_faux", "facile",
    "Vrai ou faux ?",
    [
        {"q": "« Wann ich Zeit habe, komme ich » est correct.",
         "bonne": False,
         "explication": "FAUX. wann ne sert qu'aux questions. Il faut wenn."},
        {"q": "Après une subordonnée en tête de phrase, la principale "
              "commence par son verbe.",
         "bonne": True,
         "explication": "VRAI. C'est l'inversion : « Wenn ich Zeit habe, "
                        "komme ich. »"},
        {"q": "« Falls » insiste sur le caractère incertain de la condition.",
         "bonne": True,
         "explication": "VRAI. falls = au cas où."},
        {"q": "« Als ich klein war » signifie « chaque fois que j'étais petit ».",
         "bonne": False,
         "explication": "FAUX. als marque un événement unique du passé. Pour "
                        "la répétition : « immer wenn ich klein war »."},
    ])

# ===========================================================================
# LEÇON 4 — Rêves et ambitions
# ===========================================================================
_ex("m01-l04-ex01", "m01-l04", "qcm", "facile",
    "Choisissez la préposition ou le mot correct.",
    [
        {"q": "Ich träume ___ einem Haus am Meer.",
         "choix": ["von", "über", "an"], "bonne": 0,
         "explication": "träumen von + datif : la préposition fait partie du "
                        "verbe."},
        {"q": "Ich habe ___ ein Ziel gesetzt.",
         "choix": ["mir", "mich", "mein"], "bonne": 0,
         "explication": "sich ein Ziel setzen est réfléchi au DATIF : mir."},
        {"q": "Sie ___ eine Ausbildung in Berlin an.",
         "choix": ["strebt", "streben", "strebe"], "bonne": 0,
         "explication": "Troisième personne du singulier de anstreben : "
                        "strebt … an."},
        {"q": "« ___ » signifie « le but » en allemand.",
         "choix": ["das Ziel", "der Traum", "der Ehrgeiz"], "bonne": 0,
         "explication": "das Ziel = le but. der Traum = le rêve, der Ehrgeiz = "
                        "l'ambition (zèle)."},
    ])

_ex("m01-l04-ex02", "m01-l04", "appariement", "intermédiaire",
    "Reliez chaque mot allemand à sa traduction.",
    [
        {"q": "die Herausforderung", "bonne": "le défi",
         "choix": ["le défi", "la chance", "l'échec", "le succès"],
         "explication": "die Herausforderung = le défi, ce qui met au défi."},
        {"q": "der Erfolg", "bonne": "le succès",
         "choix": ["le défi", "la chance", "l'échec", "le succès"],
         "explication": "der Erfolg = le succès ; son contraire est der "
                        "Misserfolg."},
        {"q": "die Ausbildung", "bonne": "la formation professionnelle",
         "choix": ["la formation professionnelle", "les études", "la carrière", "le but"],
         "explication": "die Ausbildung est une formation en entreprise ; das "
                        "Studium est un cursus universitaire."},
        {"q": "der Ehrgeiz", "bonne": "l'ambition (zèle)",
         "choix": ["l'ambition (zèle)", "le rêve", "le but", "la chance"],
         "explication": "der Ehrgeiz a souvent une nuance critique, contrairement "
                        "à die Ambition."},
    ])

_ex("m01-l04-ex03", "m01-l04", "correction", "avancé",
    "Corrigez la faute.",
    [
        {"q": "Ich träume über eine Weltreise.",
         "bonne": "Ich träume von einer Weltreise.",
         "explication": "träumen von + datif, jamais über."},
        {"q": "Ich habe ein Ziel gesetzt.",
         "bonne": "Ich habe mir ein Ziel gesetzt.",
         "explication": "Le verbé réfléchi au datif est obligatoire."},
        {"q": "Ich strebe an mein Ziel.",
         "bonne": "Ich strebe mein Ziel an.",
         "explication": "anstreben est séparable : an va en fin de phrase."},
        {"q": "Ich möchte erreichen mein Ziel.",
         "bonne": "Ich möchte mein Ziel erreichen.",
         "explication": "L'infinitif ferme la phrase avec les modaux."},
    ])

_ex("m01-l04-ex04", "m01-l04", "traduction", "avancé",
    "Traduisez en allemand.",
    [
        {"q": "Je rêve d'un travail en Allemagne.",
         "bonne": ["Ich träume von einer Arbeit in Deutschland.",
                   "Ich träume von einem Job in Deutschland."],
         "explication": "träumen von + datif : einer Arbeit, einem Job."},
        {"q": "Mon objectif est de réussir l'examen B1.",
         "bonne": ["Mein Ziel ist, die B1-Prüfung zu bestehen.",
                   "Mein Ziel ist es, die B1-Prüfung zu bestehen."],
         "explication": "Mein Ziel ist + zu + infinitif, avec virgule. On "
                        "ajoute souvent « es » comme appel."},
        {"q": "Je me suis fixé un but clair.",
         "bonne": ["Ich habe mir ein klares Ziel gesetzt."],
         "explication": "Parfait de sich ein Ziel setzen, avec l'adjectif "
                        "décliné : ein klares Ziel."},
        {"q": "Dans quelques années, je voudrais travailler en Allemagne.",
         "bonne": ["In ein paar Jahren möchte ich in Deutschland arbeiten.",
                   "In ein paar Jahren will ich in Deutschland arbeiten."],
         "explication": "L'indication de temps en tête → inversion : möchte "
                        "ich."},
    ])

_ex("m01-l04-ex05", "m01-l04", "vrai_faux", "facile",
    "Vrai ou faux ?",
    [
        {"q": "« das Ziel » et « der Traum » sont synonymes.",
         "bonne": False,
         "explication": "FAUX. Le but est mesurable et planifié ; le rêve ne "
                        "l'est pas. La leçon insiste sur cette différence."},
        {"q": "« anstreben » est un verbe séparable.",
         "bonne": True,
         "explication": "VRAI. ich strebe … an."},
        {"q": "« Ich habe mir vorgenommen » est le parfait de « sich "
              "vornehmen ».",
         "bonne": True,
         "explication": "VRAI. vornehmen → hat vorgenommen, avec le réfléchi "
                        "au datif."},
        {"q": "« Ehrgeiz » est toujours un compliment en allemand.",
         "bonne": False,
         "explication": "FAUX. Il peut être critique : excès d'ambition."},
    ])


# ===========================================================================
# TEST DE RÉVISION DU MODULE 1
# ===========================================================================
_ex("m01-test", "", "test", "avancé",
    "Test de révision du module 1 — 20 points. Reprenez la leçon concernée "
    "si un point échoue.",
    [
        {"q": "Complétez : Ich ___ morgen nach Deutschland fahren.",
         "bonne": ["werde"],
         "explication": "Futur I, première personne du singulier."},
        {"q": "Complétez : Du ___ das schaffen.",
         "bonne": ["wirst"],
         "explication": "Deuxième personne du singulier de werden."},
        {"q": "Choisissez : Ich habe vor, nach Berlin ___ fahren.",
         "bonne": ["zu"],
         "explication": "vorhaben exige zu + infinitif."},
        {"q": "Choisissez : Ich möchte Deutsch ___.",
         "bonne": ["lernen"],
         "explication": "Modal : infinitif nu."},
        {"q": "wenn, falls, als ou wann ? ___ ich klein war, wohnte ich in "
              "Fianarantsoa.",
         "bonne": ["Als"],
         "explication": "Événement unique du passé."},
        {"q": "wenn, falls, als ou wann ? ___ du kommst, bring Brot mit.",
         "bonne": ["Falls"],
         "explication": "Condition incertaine."},
        {"q": "Traduisez : Dans cinq ans, je parlerai couramment l'allemand.",
         "bonne": ["In fünf Jahren werde ich fließend Deutsch sprechen."],
         "explication": "Inversion après l'indication de temps."},
        {"q": "Corrigez : Ich werde bin morgen in Berlin.",
         "bonne": ["Ich werde morgen in Berlin sein."],
         "explication": "werden ne se combine pas avec bin ; l'infinitif sein "
                        "va en fin."},
        {"q": "Complétez : Ich träume ___ einem Haus am Meer.",
         "bonne": ["von"],
         "explication": "träumen von + datif."},
        {"q": "Corrigez : Ich habe ein Ziel gesetzt.",
         "bonne": ["Ich habe mir ein Ziel gesetzt."],
         "explication": "Réfléchi au datif."},
        {"q": "Quel adverbe exprime une forte probabilité ? "
              "(vielleicht / wahrscheinlich / kaum)",
         "bonne": ["wahrscheinlich"],
         "explication": "wahrscheinlich > vielleicht > kaum."},
        {"q": "Corrigez la structure : Wenn ich Zeit habe, ich komme.",
         "bonne": ["Wenn ich Zeit habe, komme ich."],
         "explication": "Après une subordonnée, la principale commence par le "
                        "verbe."},
        {"q": "Transformez au futur I : Ich lerne Deutsch.",
         "bonne": ["Ich werde Deutsch lernen."],
         "explication": "werden en position 2, infinitif en fin."},
        {"q": "Transformez en condition irréelle : Wenn ich Zeit habe, komme "
              "ich. (mais je n'ai pas le temps)",
         "bonne": ["Wenn ich Zeit hätte, würde ich kommen."],
         "explication": "Condition irréelle → Konjunktiv II (hätte, würde)."},
        {"q": "Traduisez : Tu vas y arriver ! (encouragement)",
         "bonne": ["Du schaffst das!", "Du wirst das schaffen!"],
         "explication": "Les deux sont corrects ; le présent est plus "
                        "spontané."},
    ])
