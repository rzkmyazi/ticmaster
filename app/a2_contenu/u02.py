# -*- coding: utf-8 -*-
"""Unité 2 — MEDIEN (Médias).

Thème du manuel : médias et communication numérique.
Objectifs : parler des médias · justifier une opinion · exprimer son point de
vue · faire des propositions · réagir aux propositions · parler d'Internet ·
utiliser un ordinateur · comprendre des informations simples dans les médias.

Grammaire du sommaire : Nebensätze mit weil · Nebensätze mit dass.

**Contenu original.** Aucun texte, dialogue ou exercice du manuel n'est
reproduit.
"""
from __future__ import annotations

from ._util import (appariement, completion, dialogue, dictee, exercice, grammaire,
                    lecon, module, mot, ordre, production, qcm, traduction,
                    vrai_faux)

CLE = "u02"

LEÇONS = [
    lecon(
        cle=f"{CLE}-l01", ordre=1, minutes=30,
        titre_de="Medien im Alltag",
        titre_fr="Les médias au quotidien",
        objectifs=[
            "Nommer les médias : Internet, télévision, radio, journaux.",
            "Dire pourquoi on utilise un média (Nebensatz mit weil).",
            "Comprendre et produire une justification simple.",
        ],
        intro=(
            "En Allemagne, on parle beaucoup de médias : les journaux régionaux, "
            "la radio du Land, les offres en ligne. Savoir dire « je lis le "
            "journal en ligne **parce que** c'est rapide », c'est une compétence "
            "quotidienne. La proposition subordonnée avec **weil** est l'outil "
            "exact : elle répond à la question « warum ? »."
        ),
        grammaire=[
            grammaire(
                titre="1. Le Nebensatz mit weil : dire pourquoi",
                texte=(
                    "**weil** introduit une proposition subordonnée de cause. Le "
                    "verbe conjugué est **à la fin** de la proposition : **Ich "
                    "lese die Zeitung online, weil es schneller ist.** (je lis le "
                    "journal en ligne parce que c'est plus rapide).\n\n"
                    "La proposition principale peut venir avant ou après : **Weil "
                    "es schnell ist, lese ich die Zeitung online.** Dans ce cas, "
                    "le verbe de la principale suit immédiatement la virgule.\n\n"
                    "Attention à l'ordre des mots : dans la subordonnée, le sujet "
                    "peut être après d'autres éléments, mais le verbe reste "
                    "dernière : **…, weil ich jeden Morgen zehn Minuten lese.**"
                ),
                tableau={
                    "entetes": ["Élément", "Position", "Exemple"],
                    "lignes": [
                        ["verbe de la subordonnée", "à la fin",
                         "…, weil ich online lese."],
                        ["sujet", "après weil (ou plus loin)",
                         "…, weil **ich** online lese."],
                        ["verbe de la principale (si weil d'abord)", "juste après la virgule",
                         "Weil es schnell ist, **lese** ich …"],
                    ],
                },
                exemples=[
                    ["Ich höre das Radio, weil ich Deutsch lernen will.",
                     "J'écoute la radio parce que je veux apprendre l'allemand.",
                     "weil + verbe à la fin"],
                    ["Weil es bequem ist, lese ich auf dem Tablet.",
                     "Parce que c'est pratique, je lis sur la tablette.",
                     "proposition en tête : verbe après la virgule"],
                    ["Ich sehe selten fern, weil ich keine Zeit habe.",
                     "Je regarde rarement la télé parce que je n'ai pas le temps.",
                     "cause négative"],
                    ["Er liest die Zeitung, weil er über Politik informiert sein will.",
                     "Il lit le journal parce qu'il veut être informé sur la politique.",
                     "weil + infinitif à la fin"],
                    ["Sie nutzt soziale Medien, weil ihre Freunde das tun.",
                     "Elle utilise les réseaux sociaux parce que ses amis le font.",
                     "comparaison de motif"],
                ],
                erreurs=[
                    ["Ich lese online, weil es ist schnell.",
                     "Ich lese online, weil es schnell ist.",
                     "le verbe est à la fin dans la subordonnée."],
                    ["Weil es schnell ist, ich lese online.",
                     "Weil es schnell ist, lese ich online.",
                     "le verbe de la principale suit la virgule."],
                ],
                comparaison=(
                    "En français, « parce que » n'impose pas de placer le verbe à "
                    "la fin. L'allemand, si : c'est la seule différence à gérer."
                ),
                conseil="Posez la question « warum ? » : si la réponse commence par weil, le verbe part à la fin.",
            ),
            grammaire(
                titre="2. Le vocabulaire des médias",
                texte=(
                    "Les noms de médias sont souvent précédés d'un article : **die "
                    "Zeitung** (le journal), **das Internet** (l'internet), **der "
                    "Fernseher** (le poste de télévision), **der Computer**. Pour "
                    "parler d'une action, on utilise des verbes composés : **nutzen** "
                    "(utiliser), **suchen** (chercher), **laden** (télécharger), "
                    "**schreiben** (écrire), **lesen** (lire), **hören** (écouter), "
                    "**sehen** (regarder)."
                ),
                tableau={
                    "entetes": ["Allemand", "Français", "Exemple"],
                    "lignes": [
                        ["die Zeitung", "le journal", "Ich lese die Zeitung."],
                        ["das Internet", "l'internet", "Das Internet ist schnell."],
                        ["der Fernseher", "la télévision", "Ich sehe selten fern."],
                        ["der Computer", "l'ordinateur", "Mein Computer ist alt."],
                        ["die App", "l'application", "Die App ist praktisch."],
                        ["die Nachrichten", "les nouvelles", "Ich schaue die Nachrichten."],
                    ],
                },
                exemples=[
                    ["Ich lese Nachrichten auf dem Handy.",
                     "Je lis les nouvelles sur le téléphone.", "das Handy"],
                    ["Meine Mutter hört jeden Morgen das Radio.",
                     "Ma mère écoute la radio tous les matins.", "hören, pas hören zu"],
                    ["Er lädt eine App herunter.", "Il télécharge une application.",
                     "herunterladen, séparable"],
                    ["Wir schreiben uns oft per E-Mail.", "Nous nous écrivons souvent par e-mail.",
                     "sich schreiben"],
                    ["Sie sucht einen Film im Internet.", "Elle cherche un film sur internet.",
                     "suchen + accusatif"],
                ],
                erreurs=[
                    ["Ich sehe einen Film im Fernseher.",
                     "Ich sehe einen Film im Fernseher.",
                     "correct ; on dit aussi « fernsehen » : Ich sehe fern."],
                ],
                conseil="Associez chaque média à un verbe : lesen (Zeitung), hören (Radio), sehen (Fernsehen), suchen (Internet).",
            ),
        ],
        vocabulaire=[
            mot("die Zeitung (die Zeitungen)", "le journal", "Ich lese die Zeitung.",
                "Je lis le journal."),
            mot("das Internet", "l'internet", "Das Internet ist schnell.", "L'internet est rapide."),
            mot("der Fernseher (die Fernseher)", "le poste de télévision",
                "Ich sehe selten fern.", "Je regarde rarement la télé."),
            mot("das Radio (die Radios)", "la radio", "Ich höre das Radio.",
                "J'écoute la radio."),
            mot("der Computer (die Computer)", "l'ordinateur", "Mein Computer ist alt.",
                "Mon ordinateur est vieux."),
            mot("das Handy (die Handys)", "le téléphone portable",
                "Ich lese Nachrichten auf dem Handy.", "Je lis les nouvelles sur le téléphone."),
            mot("die App (die Apps)", "l'application", "Die App ist praktisch.",
                "L'application est pratique."),
            mot("die Nachrichten", "les nouvelles", "Ich schaue die Nachrichten.",
                "Je regarde les nouvelles."),
            mot("die E-Mail (die E-Mails)", "l'e-mail", "Ich schreibe eine E-Mail.",
                "J'écris un e-mail."),
            mot("die Webseite (die Webseiten)", "le site internet",
                "Die Webseite ist einfach.", "Le site est simple."),
            mot("das Programm (die Programme)", "le programme",
                "Das Programm ist gut.", "Le programme est bien."),
            mot("nutzen", "utiliser", "Ich nutze das Internet oft.", "J'utilise souvent internet."),
            mot("suchen", "chercher", "Ich suche einen Film.", "Je cherche un film."),
            mot("herunterladen", "télécharger", "Ich lade eine App herunter.",
                "Je télécharge une application."),
        ],
        dialogues=[
            dialogue(
                titre="Im Café — welches Medium nutzt du?",
                presentation="Deux collègues discutent de leurs habitudes médiatiques.",
                situation="La salle de pause, lundi matin.",
                lignes=[
                    ("Lena", "Ich lese jeden Morgen die Zeitung, weil ich informiert sein will.",
                     "Je lis le journal tous les matins parce que je veux être informée."),
                    ("Marco", "Ich lese die Zeitung lieber online, weil es schneller ist.",
                     "Je préfère lire le journal en ligne parce que c'est plus rapide."),
                    ("Lena", "Ich höre auch das Radio, wenn ich Auto fahre.",
                     "J'écoute aussi la radio quand je conduis."),
                    ("Marco", "Ich sehe selten fern, weil ich keine Zeit habe.",
                     "Je regarde rarement la télé parce que je n'ai pas le temps."),
                    ("Lena", "Und du, was machst du auf dem Computer?",
                     "Et toi, que fais-tu sur l'ordinateur ?"),
                    ("Marco", "Ich suche oft etwas im Internet und schreibe E-Mails.",
                     "Je cherche souvent des choses sur internet et j'écris des e-mails."),
                    ("Lena", "Ich nutze lieber mein Handy. Es ist bequemer.",
                     "Je préfère utiliser mon téléphone. C'est plus pratique."),
                ],
                explications=[
                    {"expression": "weil ich informiert sein will",
                     "sens": "parce que je veux être informé",
                     "note": "will + infinitif : le verbe modal reste au présent."},
                    {"expression": "wenn ich Auto fahre",
                     "sens": "quand je conduis",
                     "note": "wenn pour une habitude, pas weil."},
                ],
                prononciation=[
                    {"son": "z", "explication": "« ts », pas « z ».",
                     "exemples": ["Zeitung", "schneller", "zuerst"]},
                ],
            ),
            dialogue(
                titre="Ein Problem mit dem Computer",
                presentation="Marco demande de l'aide à sa collègue Lena, car son ordinateur ne marche pas.",
                situation="Au bureau, un après-midi.",
                lignes=[
                    ("Marco", "Lena, mein Computer ist langsam. Was soll ich tun?",
                     "Lena, mon ordinateur est lent. Que dois-je faire ?"),
                    ("Lena", "Starte den Computer neu. Das hilft oft.",
                     "Redémarre l'ordinateur. Ça aide souvent."),
                    ("Marco", "Ich habe das schon gemacht, aber es ist noch langsam.",
                     "Je l'ai déjà fait, mais il est encore lent."),
                    ("Lena", "Dann such nach dem Programm, das zu viel Platz braucht.",
                     "Alors cherche le programme qui prend trop de place."),
                    ("Marco", "Wo finde ich das?",
                     "Où est-ce que je trouve ça ?"),
                    ("Lena", "Klic auf « Einstellungen » und dann auf « Programme ».",
                     "Clique sur « Paramètres » puis sur « Programmes »."),
                    ("Marco", "Danke! Das ist einfacher als ich dachte.",
                     "Merci ! C'est plus simple que je ne le pensais."),
                    ("Lena", "Kein Problem. Wenn du noch etwas brauchst, frag mich.",
                     "Pas de problème. Si tu as encore besoin de quelque chose, demande-moi."),
                ],
                explications=[
                    {"expression": "Was soll ich tun?", "sens": "que dois-je faire ?",
                     "note": "sollen pour un conseil ou une obligation."},
                    {"expression": "Klic auf …", "sens": "clique sur …",
                     "note": "impératif de klicken."},
                    {"expression": "Wenn du noch etwas brauchst, …",
                     "sens": "si tu as encore besoin de quelque chose, …",
                     "note": "wenn + virgule + verbe en tête."},
                ],
                prononciation=[
                    {"son": "ch", "explication": "doux après i, e, ä, ö, ü.",
                     "exemples": ["einfach", "auch", "noch"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "ie", "explication": "se prononce « i » long.",
             "exemples": ["lieber", "viel", "mir"]},
            {"son": "ei", "explication": "se prononce « aille ».",
             "exemples": ["ein", "mein", "Zeit"]},
        ],
        erreurs=[
            ["Ich sehe fern, weil ich mag Filme.",
             "Ich sehe fern, weil ich Filme mag.",
             "verbe à la fin dans la subordonnée."],
            ["Ich höre Radio, weil es ist gut.",
             "Ich höre Radio, weil es gut ist.",
             "weil + verbe à la fin."],
        ],
        resume=(
            "**weil** introduit la cause ; le verbe de la subordonnée est à la "
            "fin. Les médias courants : die Zeitung, das Internet, der Fernseher, "
            "das Radio, der Computer, das Handy, die App. Les verbes associés : "
            "lesen, hören, sehen, nutzen, suchen, herunterladen."
        ),
        essentiel=[
            "Nebensatz mit weil : verbe à la fin.",
            "Weil en tête → verbe de la principale juste après la virgule.",
            "Vocabulaire : Zeitung, Internet, Fernseher, Radio, Computer, Handy.",
            "Verbes : nutzen, suchen, herunterladen, lesen, hören, sehen.",
        ],
        expressions=[
            "Ich lese lieber online. — Je préfère lire en ligne.",
            "Was soll ich tun ? — Que dois-je faire ?",
            "Kein Problem. — Pas de problème.",
            "Wenn du noch etwas brauchst, frag mich. — Si tu as besoin, demande-moi.",
        ],
    ),
    lecon(
        cle=f"{CLE}-l02", ordre=2, minutes=30,
        titre_de="Meine Meinung sagen",
        titre_fr="Exprimer mon opinion",
        objectifs=[
            "Dire ce que l'on pense avec le Nebensatz mit dass.",
            "Justifier une opinion simplement.",
            "Employer les verbes denken, meinen, finden, glauben.",
        ],
        intro=(
            "Donner son avis est une compétence clé au A2 : à table, au travail, "
            "entre amis. L'allemand utilise souvent une tournure en **dass** : "
            "**Ich finde, dass** Internet praktisch **ist**. La règle est la même "
            "que pour weil : le verbe part à la fin de la subordonnée."
        ),
        grammaire=[
            grammaire(
                titre="1. Le Nebensatz mit dass : penser que, dire que",
                texte=(
                    "**dass** (un mot, pas « das » l'article) introduit une "
                    "proposition au contenu rapporté : **Ich denke, dass die Zeit "
                    "online schneller ist.** Le verbe conjugué est **à la fin**.\n\n"
                    "Verbes fréquents : **denken** (penser), **meinen** (penser, "
                    "trouver), **finden** (trouver), **glauben** (croire), "
                    "**wissen** (savoir), **hören** (entendre dire).\n\n"
                    "On peut omettre « dass » dans la langue parlée, mais le verbe "
                    "reste à la fin : **Ich finde, die Zeit online ist schneller.** "
                    "À l'écrit, gardez « dass »."
                ),
                tableau={
                    "entetes": ["Verbe", "Exemple"],
                    "lignes": [
                        ["denken", "Ich denke, dass Internet praktisch ist."],
                        ["meinen", "Ich meine, dass der Film langweilig ist."],
                        ["finden", "Ich finde, dass die App gut ist."],
                        ["glauben", "Ich glaube, dass er recht hat."],
                        ["wissen", "Ich weiß, dass du Deutsch lernst."],
                    ],
                },
                exemples=[
                    ["Ich finde, dass soziale Medien nützlich sind.",
                     "Je trouve que les réseaux sociaux sont utiles.", "trouver + dass"],
                    ["Ich glaube, dass die Zeitung teuer ist.",
                     "Je crois que le journal est cher.", "glauben"],
                    ["Ich denke, dass wir mehr lesen sollten.",
                     "Je pense que nous devrions lire plus.", "devoir au conditionnel dans la subordonnée"],
                    ["Meinst du, dass der Computer zu alt ist?",
                     "Penses-tu que l'ordinateur soit trop vieux ?",
                     "question : verbe en tête, dass en fin de chaîne"],
                    ["Ich bin der Meinung, dass jeder eigene Entscheidungen trifft.",
                     "Je suis d'avis que chacun prend ses propres décisions.",
                     "formule plus formelle"],
                ],
                erreurs=[
                    ["Ich finde, dass die App ist gut.",
                     "Ich finde, dass die App gut ist.",
                     "verbe à la fin de la subordonnée en dass."],
                    ["Ich finde, das die App gut ist.",
                     "Ich finde, dass die App gut ist.",
                     "dass (conjonction) s'écrit avec deux s ; das est l'article."],
                ],
                comparaison=(
                    "En français, « je trouve que… » garde l'ordre sujet-verbe. En "
                    "allemand, la subordonnée en dass place le verbe à la fin."
                ),
                conseil="Écrivez la subordonnée à part, le verbe en dernier, puis insérez-la après la virgule.",
            ),
            grammaire(
                titre="2. Justifier : weil ou denn ?",
                texte=(
                    "Pour justifier, on dispose de trois outils : **weil** "
                    "(subordonnée, verbe à la fin), **denn** (coordination, verbe "
                    "en position 2) et **deshalb** (conséquent, en tête ou après le "
                    "verbe). **Ich lese online, denn es ist schnell.** — **Es ist "
                    "schnell, deshalb lese ich online.**"
                ),
                tableau={
                    "entetes": ["Mot", "Type", "Place du verbe"],
                    "lignes": [
                        ["weil", "subordonnée", "à la fin"],
                        ["denn", "coordination", "position 2"],
                        ["deshalb", "conséquent", "position 2 ou en tête"],
                    ],
                },
                exemples=[
                    ["Ich lese online, denn es ist schnell.",
                     "Je lis en ligne, car c'est rapide.", "denn : verbe en position 2"],
                    ["Es ist schnell, deshalb lese ich online.",
                     "C'est rapide, donc je lis en ligne.", "deshalb en tête"],
                    ["Ich nutze das Handy, weil es bequem ist.",
                     "J'utilise le téléphone parce que c'est pratique.", "weil"],
                    ["Ich habe keine Zeit, deshalb sehe ich selten fern.",
                     "Je n'ai pas le temps, donc je regarde rarement la télé.",
                     "deshalb après le verbe"],
                    ["Denn ich lerne Deutsch, brauche ich Nachrichten.",
                     "Car j'apprends l'allemand, j'ai besoin de nouvelles.",
                     "denn en tête"],
                ],
                erreurs=[
                    ["Ich lese online, weil es schnell.",
                     "Ich lese online, weil es schnell ist.",
                     "weil exige le verbe à la fin."],
                ],
                conseil="weil → verbe à la fin ; denn → verbe en position 2. Ne les mélangez pas.",
            ),
        ],
        vocabulaire=[
            mot("die Meinung (die Meinungen)", "l'opinion", "Meine Meinung ist klar.",
                "Mon opinion est claire."),
            mot("der Eindruck (die Eindrücke)", "l'impression",
                "Der Eindruck ist gut.", "L'impression est bonne."),
            mot("die Diskussion (die Diskussionen)", "la discussion",
                "Wir haben eine Diskussion.", "Nous avons une discussion."),
            mot("der Kommentar (die Kommentare)", "le commentaire",
                "Der Kommentar ist kurz.", "Le commentaire est court."),
            mot("die Nachricht (die Nachrichten)", "la nouvelle, le message",
                "Die Nachricht ist wichtig.", "La nouvelle est importante."),
            mot("das Thema (die Themen)", "le sujet, le thème",
                "Das Thema ist interessant.", "Le sujet est intéressant."),
            mot("der/die Erwachsene", "l'adulte", "Er ist erwachsen.", "Il est adulte."),
            mot("nützlich", "utile", "Die App ist nützlich.", "L'application est utile."),
            mot("praktisch", "pratique", "Das Handy ist praktisch.", "Le téléphone est pratique."),
            mot("meinen", "penser, trouver", "Was meinst du?", "Qu'en penses-tu ?"),
            mot("denken", "penser", "Ich denke oft an dich.", "Je pense souvent à toi."),
            mot("glauben", "croire", "Ich glaube dir.", "Je te crois."),
            mot("informieren", "informer", "Die Zeitung informiert.", "Le journal informe."),
            mot("diskutieren", "discuter", "Wir diskutieren oft.", "Nous discutons souvent."),
        ],
        dialogues=[
            dialogue(
                titre="Meinungen über soziale Medien",
                presentation="Deux amis discutent des réseaux sociaux.",
                situation="Un parc, un dimanche après-midi.",
                lignes=[
                    ("Sam", "Ich finde, dass soziale Medien nützlich sind.",
                     "Je trouve que les réseaux sociaux sont utiles."),
                    ("Nina", "Ich glaube, dass sie oft Zeit kosten.",
                     "Je crois qu'ils coûtent souvent du temps."),
                    ("Sam", "Stimmt. Aber ich denke, dass man dort viel lernen kann.",
                     "C'est vrai. Mais je pense qu'on peut apprendre beaucoup là-bas."),
                    ("Nina", "Ich bin der Meinung, dass man mehr lesen sollte.",
                     "Je suis d'avis qu'on devrait lire plus."),
                    ("Sam", "Lesen ist wichtig, denn es trainiert die Sprache.",
                     "Lire est important, car ça entraîne la langue."),
                    ("Nina", "Deshalb lese ich lieber Bücher.",
                     "C'est pourquoi je préfère lire des livres."),
                    ("Sam", "Gut. Aber ich höre auch Podcasts, weil ich unterwegs bin.",
                     "Bien. Mais j'écoute aussi des podcasts parce que je suis en déplacement."),
                ],
                explications=[
                    {"expression": "Stimmt.", "sens": "c'est vrai",
                     "note": "pour approuver."},
                    {"expression": "Deshalb lese ich …", "sens": "c'est pourquoi je lis …",
                     "note": "deshalb en tête, verbe en position 2."},
                ],
                prononciation=[
                    {"son": "sp", "explication": "« shp » au début d'un mot.",
                     "exemples": ["sprechen", "Spiel", "verstehen"]},
                ],
            ),
            dialogue(
                titre="Eine Diskussion im Kurs",
                presentation="Le professeur demande aux élèves leur avis sur les journaux.",
                situation="Cours d'allemand, un jeudi matin.",
                lignes=[
                    ("Herr Braun", "Was meinen Sie: Sind Zeitungen noch wichtig?",
                     "Qu'en pensez-vous : les journaux sont-ils encore importants ?"),
                    ("Amina", "Ich denke, dass Zeitungen wichtig sind, weil sie gut recherchieren.",
                     "Je pense que les journaux sont importants parce qu'ils enquêtent bien."),
                    ("Jonas", "Ich finde, dass Online-Medien schneller sind.",
                     "Je trouve que les médias en ligne sont plus rapides."),
                    ("Herr Braun", "Und was ist mit Fehlinformationen?",
                     "Et qu'en est-il des fausses informations ?"),
                    ("Amina", "Das ist ein Problem, denn nicht alles ist wahr.",
                     "C'est un problème, car tout n'est pas vrai."),
                    ("Jonas", "Deshalb prüfe ich die Quelle.",
                     "C'est pourquoi je vérifie la source."),
                    ("Herr Braun", "Das ist sehr gut. Danke für die Diskussion.",
                     "C'est très bien. Merci pour la discussion."),
                ],
                explications=[
                    {"expression": "Was meinen Sie?", "sens": "qu'en pensez-vous ?",
                     "note": "meinen + question en W."},
                    {"expression": "Deshalb prüfe ich …", "sens": "c'est pourquoi je vérifie …",
                     "note": "deshalb en tête."},
                ],
                prononciation=[
                    {"son": "qu", "explication": "« kv », pas « ku ».",
                     "exemples": ["Quelle", "prüfen", "quake"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "th", "explication": "« t » simple, pas « z ».",
             "exemples": ["Thema", "Theater", "thun"]},
        ],
        erreurs=[
            ["Ich finde, dass die Zeitung ist gut.",
             "Ich finde, dass die Zeitung gut ist.",
             "verbe à la fin en dass."],
            ["Ich finde, das die Zeitung gut ist.",
             "Ich finde, dass die Zeitung gut ist.",
             "dass avec deux s."],
        ],
        resume=(
            "**dass** introduit une opinion rapportée ; le verbe est à la fin. "
            "Verbes : denken, meinen, finden, glauben. Pour justifier : weil "
            "(verbe à la fin), denn (position 2), deshalb (conséquent)."
        ),
        essentiel=[
            "Nebensatz mit dass : verbe à la fin.",
            "dass s'écrit avec deux s ; das est l'article.",
            "weil / denn / deshalb : trois niveaux de justification.",
            "Vocabulaire : die Meinung, die Diskussion, der Kommentar, nützlich.",
        ],
        expressions=[
            "Ich finde, dass … — Je trouve que …",
            "Was meinst du ? — Qu'en penses-tu ?",
            "Ich bin der Meinung, dass … — Je suis d'avis que …",
            "Stimmt. — C'est vrai.",
            "Deshalb … — C'est pourquoi …",
        ],
    ),
    lecon(
        cle=f"{CLE}-l03", ordre=3, minutes=30,
        titre_de="Vorschläge machen und reagieren",
        titre_fr="Faire des propositions et réagir",
        objectifs=[
            "Faire une proposition avec les formes A2.",
            "Accepter ou refuser poliment une proposition.",
            "Employer le vocabulaire d'Internet et de l'ordinateur.",
        ],
        intro=(
            "Au A2, on propose, on accepte, on refuse : « Et si on regardait un "
            "film en ligne ? » — « Bonne idée, mais je préfère un journal. » "
            "Quatre structures suffisent pour proposer et réagir, et elles "
            "reviennent dans toutes les conversations."
        ),
        grammaire=[
            grammaire(
                titre="1. Proposer et réagir",
                texte=(
                    "Proposer : **Lass uns …** (faisons…), **Warum nicht … ?**, "
                    "**Wie wäre es mit … ?**, **Ich schlage vor, … zu …**. "
                    "Accepter : **Gute Idee.**, **Das machen wir.**, **Einverstanden.**, "
                    "**Warum nicht.** Refuser poliment : **Ich möchte lieber …**, "
                    "**Das ist schwierig, weil …**, **Leider nicht.**\n\n"
                    "« Lass uns » est l'impératif de « lassen » à la 1re personne "
                    "du pluriel, suivi de l'infinitif : **Lass uns einen Film "
                    "sehen.**"
                ),
                tableau={
                    "entetes": ["Intention", "Forme", "Exemple"],
                    "lignes": [
                        ["proposer (on)", "Lass uns + infinitif",
                         "Lass uns einen Film sehen."],
                        ["proposer (idée)", "Wie wäre es mit … ?",
                         "Wie wäre es mit einem Spiel?"],
                        ["proposer (suggestion)", "Ich schlage vor, … zu …",
                         "Ich schlage vor, online zu lesen."],
                        ["accepter", "Gute Idee. / Einverstanden.",
                         "Gute Idee, das machen wir."],
                        ["refuser poliment", "Ich möchte lieber …",
                         "Ich möchte lieber einen Journal lesen."],
                    ],
                },
                exemples=[
                    ["Lass uns einen Film auf dem Computer sehen.",
                     "Regardons un film sur l'ordinateur.", "lass uns + infinitif"],
                    ["Wie wäre es mit einer kleinen Pause?",
                     "Et si on faisait une petite pause ?", "proposition douce"],
                    ["Ich schlage vor, zuerst die Nachrichten zu lesen.",
                     "Je propose de lire d'abord les nouvelles.", "vorschlagen + zu"],
                    ["Gute Idee! Ich bin einverstanden.",
                     "Bonne idée ! Je suis d'accord.", "acceptation"],
                    ["Leider nicht, ich habe keine Zeit.",
                     "Malheureusement non, je n'ai pas le temps.", "refus poli"],
                ],
                erreurs=[
                    ["Lass uns wir einen Film sehen.",
                     "Lass uns einen Film sehen.",
                     "lass uns contient déjà le « nous » : pas de « wir »."],
                    ["Ich schlage vor, dass wir lesen.",
                     "Ich schlage vor, zu lesen.",
                     "après vorschlagen, on emploie l'infinitif avec zu."],
                ],
                conseil="Apprenez « Lass uns … » et « Ich schlage vor, … zu … » : ce sont les deux formes les plus utiles.",
            ),
        ],
        vocabulaire=[
            mot("der Vorschlag (die Vorschläge)", "la proposition, la suggestion",
                "Der Vorschlag ist gut.", "La proposition est bonne."),
            mot("die Idee (die Ideen)", "l'idée", "Die Idee ist praktisch.",
                "L'idée est pratique."),
            mot("der Film (die Filme)", "le film", "Wir sehen einen Film.",
                "Nous regardons un film."),
            mot("das Spiel (die Spiele)", "le jeu", "Das Spiel ist einfach.",
                "Le jeu est simple."),
            mot("die Pause (die Pausen)", "la pause", "Wir machen eine Pause.",
                "Nous faisons une pause."),
            mot("der Tipp (die Tipps)", "le conseil", "Ein Tipp: oft üben.",
                "Un conseil : s'entraîner souvent."),
            mot("die Kamera (die Kameras)", "la caméra", "Die Kamera ist klein.",
                "La caméra est petite."),
            mot("der Drucker (die Drucker)", "l'imprimante", "Der Drucker ist laut.",
                "L'imprimante est bruyante."),
            mot("die Maus (die Mäuse)", "la souris", "Die Maus funktioniert nicht.",
                "La souris ne marche pas."),
            mot("die Tastatur (die Tastaturen)", "le clavier", "Die Tastatur ist neu.",
                "Le clavier est neuf."),
            mot("klicken", "cliquer", "Klicke auf den Link.", "Clique sur le lien."),
            mot("öffnen", "ouvrir", "Öffne die Datei.", "Ouvre le fichier."),
            mot("speichern", "enregistrer", "Speichere das Dokument.",
                "Enregistre le document."),
            mot("drucken", "imprimer", "Ich drucke den Text.", "J'imprime le texte."),
            mot("vorschlagen", "proposer", "Ich schlage vor, zu lesen.",
                "Je propose de lire."),
        ],
        dialogues=[
            dialogue(
                titre="Freitagabend — was sollen wir machen?",
                presentation="Deux amis décident quoi faire le vendredi soir.",
                situation="Chez Lena, un vendredi soir.",
                lignes=[
                    ("Lena", "Lass uns einen Film sehen!",
                     "Regardons un film !"),
                    ("Marco", "Gute Idee. Wie wäre es mit einem Krimi?",
                     "Bonne idée. Et si on prenait un polar ?"),
                    ("Lena", "Ich möchte lieber eine Komödie.",
                     "Je préfère une comédie."),
                    ("Marco", "Okay. Wo sehen wir ihn? Im Internet oder im Fernsehen?",
                     "D'accord. Où le regarde-t-on ? Sur internet ou à la télé ?"),
                    ("Lena", "Ich schlage vor, online zu schauen, weil es mehr Auswahl gibt.",
                     "Je propose de regarder en ligne parce qu'il y a plus de choix."),
                    ("Marco", "Einverstanden. Ich öffne die App.",
                     "D'accord. J'ouvre l'application."),
                ],
                explications=[
                    {"expression": "Lass uns …", "sens": "faisons…",
                     "note": "impératif de « lassen » à la 1re personne du pluriel."},
                    {"expression": "Wie wäre es mit … ?", "sens": "et si … ?",
                     "note": "proposition douce."},
                ],
                prononciation=[
                    {"son": "ö", "explication": "eu fermé.", "exemples": ["Krimi", "können", "schön"]},
                ],
            ),
            dialogue(
                titre="Hilfe am Computer",
                presentation="Lena aide Marco à imprimer un document.",
                situation="À la bibliothèque, un après-midi.",
                lignes=[
                    ("Marco", "Lena, der Drucker funktioniert nicht. Was soll ich tun?",
                     "Lena, l'imprimante ne marche pas. Que dois-je faire ?"),
                    ("Lena", "Klicke zuerst auf « Datei » und dann auf « Drucken ».",
                     "Clique d'abord sur « Fichier » puis sur « Imprimer »."),
                    ("Marco", "Ich sehe die Schaltfläche nicht.",
                     "Je ne vois pas le bouton."),
                    ("Lena", "Wie wäre es, wenn wir das Dokument neu öffnen?",
                     "Et si on rouvrait le document ?"),
                    ("Marco", "Gute Idee. Danke!",
                     "Bonne idée. Merci !"),
                    ("Lena", "Kein Problem. Lass uns das Dokument speichern.",
                     "Pas de problème. Enregistrons le document."),
                ],
                explications=[
                    {"expression": "Was soll ich tun?", "sens": "que dois-je faire ?",
                     "note": "sollen pour une demande de conseil."},
                    {"expression": "Lass uns … speichern", "sens": "enregistrons…",
                     "note": "lass uns + infinitif."},
                ],
                prononciation=[
                    {"son": "tz", "explication": "« ts », comme dans « Katz ».",
                     "exemples": ["Katze", "sitzen", "Setzen"]},
                ],
            ),
        ],
        prononciation=[
            {"son": "sch", "explication": "« ch » doux.", "exemples": ["schauen", "Schaltfläche", "drucken"]},
        ],
        erreurs=[
            ["Lass uns wir lesen.", "Lass uns lesen.", "pas de « wir » après lass uns."],
            ["Ich schlage vor, dass wir lesen.", "Ich schlage vor, zu lesen.", "vorschlagen + zu + infinitif."],
        ],
        resume=(
            "Proposer : Lass uns …, Wie wäre es mit … ?, Ich schlage vor, … zu …. "
            "Accepter : Gute Idee, Einverstanden. Refuser poliment : Ich möchte "
            "lieber …, Leider nicht. Vocabulaire informatique : der Drucker, die "
            "Maus, die Tastatur, klicken, öffnen, speichern, drucken."
        ),
        essentiel=[
            "Lass uns + infinitif (sans « wir »).",
            "Ich schlage vor, … zu …",
            "Accepter / refuser poliment.",
            "Vocabulaire : Drucker, Maus, Tastatur, speichern, drucken.",
        ],
        expressions=[
            "Lass uns … — Faisons …",
            "Wie wäre es mit … ? — Et si … ?",
            "Gute Idee! — Bonne idée !",
            "Ich möchte lieber … — Je préfère …",
            "Leider nicht. — Malheureusement non.",
        ],
    ),
]

EXERCICES = [
    exercice("u02-l01-ex01", "u02", "u02-l01", "vocab-de-fr",
             "Reliez chaque mot allemand à sa traduction française.",
             [appariement("", [
                 ["die Zeitung", "le journal"], ["das Internet", "l'internet"],
                 ["der Fernseher", "la télévision"], ["das Radio", "la radio"],
                 ["der Computer", "l'ordinateur"], ["das Handy", "le téléphone"],
                 ["die App", "l'application"], ["die Nachrichten", "les nouvelles"],
                 ["die E-Mail", "l'e-mail"], ["die Webseite", "le site internet"],
             ], "Vérifiez l'article : der / die / das.")]),
    exercice("u02-l01-ex02", "u02", "u02-l01", "vocab-fr-de",
             "Reliez chaque mot français à sa traduction allemande.",
             [appariement("", [
                 ["le programme", "das Programm"], ["le site", "die Webseite"],
                 ["le clavier", "die Tastatur"], ["la souris", "die Maus"],
                 ["l'imprimante", "der Drucker"], ["la caméra", "die Kamera"],
                 ["la pause", "die Pause"], ["le film", "der Film"],
                 ["le jeu", "das Spiel"], ["le conseil", "der Tipp"],
             ], "Pensez à l'article allemand.")]),
    exercice("u02-l01-ex03", "u02", "u02-l01", "articles-pluriels",
             "Choisissez la forme correcte.",
             [qcm("___ Zeitung ist interessant. (der)",
                  ["Die", "Der", "Das"], 0, "Zeitung est féminin : die."),
              qcm("___ Internet ist schnell. (das)",
                  ["Das", "Die", "Der"], 0, "Internet est neutre : das."),
              qcm("Ich sehe einen Film auf ___ Fernseher. (der)",
                  ["dem", "den", "der"], 0, "sur le poste : datif masculin dem."),
              qcm("Wir schreiben ___ E-Mail. (die)",
                  ["eine", "einen", "einem"], 0, "écrire un e-mail : accusatif féminin eine."),
              qcm("___ App ist praktisch. (die)",
                  ["Die", "Der", "Das"], 0, "App est féminin : die.")]),
    exercice("u02-l01-ex04", "u02", "u02-l01", "conjugaison",
             "Mettez le verbe au Perfekt.",
             [completion("Ich ___ die Zeitung ___. (lesen)",
                         ["habe … gelesen", "habe gelesen"], "lesen → hat gelesen."),
              completion("Ich ___ die App ___. (herunterladen)",
                         ["habe … heruntergeladen", "habe heruntergeladen"],
                         "herunterladen → hat heruntergeladen."),
              completion("Ich ___ den Film ___. (sehen)",
                         ["habe … gesehen", "habe gesehen"], "sehen → hat gesehen."),
              completion("Ich ___ eine E-Mail ___. (schreiben)",
                         ["habe … geschrieben", "habe geschrieben"], "schreiben → hat geschrieben.")]),
    exercice("u02-l02-ex01", "u02", "u02-l02", "grammaire",
             "Choisissez la bonne construction.",
             [qcm("Ich lese online, ___ es schnell ist.",
                  ["weil", "denn", "dass"], 0, "weil introduit la cause, verbe à la fin."),
              qcm("Weil es schnell ist, ___ ich online.",
                  ["lese", "ich lese", "lesen"], 0, "verbe en tête après la virgule."),
              qcm("Ich finde, ___ die App gut ist.",
                  ["dass", "weil", "denn"], 0, "dass pour une opinion rapportée."),
              qcm("Ich lese online, ___ es schnell ist.",
                  ["denn", "weil", "dass"], 1, "denn : coordination, verbe en position 2."),
              qcm("Das ist schnell, ___ lese ich online.",
                  ["deshalb", "weil", "dass"], 0, "deshalb = donc, conséquent.")]),
    exercice("u02-l02-ex02", "u02", "u02-l02", "completion",
             "Complétez avec le mot qui convient.",
             [completion("Ich lese die Zeitung ___, weil ich informiert sein will. (online)",
                         ["online"], "online = en ligne."),
              completion("___ ist schnell, deshalb lese ich online. (es)",
                         ["Es"], "pronom neutre."),
              completion("Ich finde, ___ soziale Medien nützlich sind. (dass)",
                         ["dass"], "dass + verbe à la fin."),
              completion("Ich höre das Radio, wenn ich ___ fahre. (Auto)",
                         ["Auto"], "Auto fahren = conduire.")]),
    exercice("u02-l02-ex03", "u02", "u02-l02", "ordre",
             "Remettez les mots dans l'ordre.",
             [ordre("ich / lese / online / weil / es / schnell / ist",
                    ["Ich lese online, weil es schnell ist."],
                    "weil + verbe à la fin."),
              ordre("weil / es / schnell / ist / lese / ich / online",
                    ["Weil es schnell ist, lese ich online."],
                    "weil en tête, verbe après la virgule."),
              ordre("ich / finde / dass / die / App / gut / ist",
                    ["Ich finde, dass die App gut ist."],
                    "dass + verbe à la fin."),
              ordre("ich / höre / das Radio / wenn / ich / Auto / fahre",
                    ["Ich höre das Radio, wenn ich Auto fahre."],
                    "wenn + verbe à la fin.")]),
    exercice("u02-l02-ex04", "u02", "u02-l02", "traduction-de-fr",
             "Traduisez en français.",
             [traduction("Ich lese die Zeitung online, weil es schneller ist.",
                         ["Je lis le journal en ligne parce que c'est plus rapide."],
                         "weil + verbe à la fin."),
              traduction("Weil es bequem ist, lese ich auf dem Tablet.",
                         ["Parce que c'est pratique, je lis sur la tablette."],
                         "weil en tête."),
              traduction("Ich finde, dass soziale Medien nützlich sind.",
                         ["Je trouve que les réseaux sociaux sont utiles."],
                         "trouver + dass.")]),
    exercice("u02-l02-ex05", "u02", "u02-l02", "traduction-fr-de",
             "Traduisez en allemand.",
             [traduction("Je lis en ligne parce que c'est rapide.",
                         ["Ich lese online, weil es schnell ist.",
                          "Ich lese online, weil es schnell ist"],
                         "weil + verbe à la fin."),
              traduction("Je pense que le journal est cher.",
                         ["Ich denke, dass die Zeitung teuer ist.",
                          "Ich denke, dass die Zeitung teuer ist"],
                         "denken + dass."),
              traduction("C'est rapide, donc je lis en ligne.",
                         ["Es ist schnell, deshalb lese ich online.",
                          "Es ist schnell, deshalb lese ich online"],
                         "deshalb en tête, verbe en position 2.")]),
    exercice("u02-l02-ex06", "u02", "u02-l02", "comprehension-ecrite",
             "Lisez le texte et répondez.",
             [qcm("Texte : « Ich heiße Lena. Ich lese jeden Morgen die Zeitung, weil ich informiert sein will. Ich höre auch das Radio, wenn ich Auto fahre. Ich sehe selten fern, weil ich keine Zeit habe. » — Pourquoi lit-elle le journal ?",
                  ["Parce qu'elle veut être informée", "Parce qu'elle n'a pas le temps",
                   "Parce qu'elle conduit"], 0, "« weil ich informiert sein will »."),
              qcm("Quand écoute-t-elle la radio ?",
                  ["Quand elle conduit", "Le soir", "Au travail"], 0,
                  "« wenn ich Auto fahre »."),
              qcm("Regarde-t-elle souvent la télé ?",
                  ["Non, rarement", "Oui, souvent", "Oui, tous les jours"], 0,
                  "« selten ».")]),
    exercice("u02-l02-ex07", "u02", "u02-l02", "comprehension-orale",
             "Écoute indicative : recopiez la phrase entendue.",
             [dictee("Écoute : « Ich lese die Zeitung online. »",
                     ["Ich lese die Zeitung online.", "Ich lese die Zeitung online"],
                     "online = en ligne."),
              dictee("Écoute : « Weil es schnell ist. »",
                     ["Weil es schnell ist.", "Weil es schnell ist"],
                     "weil + verbe à la fin."),
              dictee("Écoute : « Ich höre das Radio. »",
                     ["Ich höre das Radio.", "Ich höre das Radio"],
                     "hören, pas « hören zu ».")]),
    exercice("u02-l03-ex01", "u02", "u02-l03", "dialogue-complet",
             "Complétez le dialogue.",
             [completion("Ich lese online, ___ es schneller ist. (weil)",
                         ["weil"], "weil + verbe à la fin."),
              completion("Ich höre das Radio, ___ ich Auto fahre. (wenn)",
                         ["wenn"], "wenn pour une habitude."),
              completion("Ich ___ eine E-Mail. (schreiben)",
                         ["schreibe"], "schreiben, présent."),
              completion("___ App ist praktisch. (die)",
                         ["Die"], "article féminin.")]),
    exercice("u02-l03-ex02", "u02", "u02-l03", "expression-ecrite",
             "Écrivez un petit texte sur vos habitudes médiatiques.",
             [production("Écrivez cinq phrases : ce que vous lisez, écoutez, regardez, et pourquoi.",
                         "Ich lese …, weil … . Ich höre …, wenn … . Ich sehe selten …, weil … .",
                         ["ich lese", "weil", "ich höre", "wenn", "ich sehe"],
                         "Utilisez weil pour la cause, wenn pour la condition/habitude.",
                         "Relisez : le verbe de la subordonnée est à la fin.")]),
    exercice("u02-l03-ex03", "u02", "u02-l03", "expression-orale",
             "Préparez une présentation orale sur vos médias préférés.",
             [production("Présentez oralement vos médias préférés et justifiez.",
                         "Ich lese …, weil … . Ich höre …, wenn … . Meine Meinung ist … .",
                         ["ich lese", "weil", "ich höre", "wenn", "meine meinung"],
                         "Parlez lentement, justifiez avec weil.",
                         "Enregistrez-vous si possible.")]),
    exercice("u02-l03-ex04", "u02", "u02-l03", "mise-en-situation",
             "Mise en situation : proposez une activité à un ami.",
             [production("Proposez à un ami de regarder un film et réagissez à sa réponse.",
                         "Lass uns einen Film sehen! — Gute Idee. / Ich möchte lieber … .",
                         ["lass uns", "gute idee", "ich möchte lieber", "wie wäre es"],
                         "Utilisez Lass uns … et Wie wäre es mit … ?",
                         "Jouez la scène avec un partenaire.")]),
    exercice("u02-l03-ex05", "u02", "u02-l03", "mini-evaluation",
             "Mini-évaluation de l'unité 2.",
             [qcm("Choisissez la phrase correcte.",
                  ["Ich lese online, weil es schnell ist.",
                   "Ich lese online, weil es ist schnell.",
                   "Ich lese online, weil es schnell."], 0,
                  "weil + verbe à la fin."),
              qcm("« Ich finde, ___ die App gut ist. »",
                  ["dass", "weil", "denn"], 0, "trouver + dass."),
              completion("Lass ___ einen Film sehen! (uns)",
                         ["uns"], "lass uns, sans « wir »."),
              traduction("C'est rapide, donc je lis en ligne.",
                         ["Es ist schnell, deshalb lese ich online.",
                          "Es ist schnell, deshalb lese ich online"],
                         "deshalb en tête."),
              qcm("« Lass uns lesen » signifie :",
                  ["Lisons", "Lis", "Nous lisons"], 0, "impératif de « nous ».")]),
]

MODULE = [module(
    cle=CLE, numero=2, genre="unite",
    titre_de="Medien", titre_fr="Médias",
    resume_fr=(
        "Parler des médias, justifier une opinion, exprimer son point de vue, "
        "faire des propositions et réagir. Grammaire : Nebensätze mit weil et "
        "mit dass."
    ),
    objectifs=[
        "Parler des médias et d'Internet.",
        "Justifier une opinion avec weil, denn, deshalb.",
        "Exprimer son point de vue avec dass.",
        "Faire des propositions et y réagir.",
        "Utiliser un ordinateur (verbes courants).",
    ],
    grammaire=("Nebensätze mit weil\nNebensätze mit dass\nVorschläge machen"),
    lecons=LEÇONS, exercices=EXERCICES, couvre="2",
)]

EVALUATION = {
    "cle": f"{CLE}-eval", "module_cle": CLE, "genre": "unite",
    "titre": "Évaluation unité 2 — Medien",
    "consigne": "Quatre compétences. HÖREN et LESEN sont corrigés automatiquement ; SCHREIBEN et SPRECHEN reçoivent une correction indicatif.",
    "parties": [
        {"competence": "HOREN", "titre": "HÖREN — écouter et comprendre",
         "questions": [
             dictee("Écoute : « Ich lese die Zeitung online. »",
                    ["Ich lese die Zeitung online.", "Ich lese die Zeitung online"],
                    "online = en ligne."),
             dictee("Écoute : « Weil es schnell ist. »",
                    ["Weil es schnell ist.", "Weil es schnell ist"],
                    "weil + verbe à la fin."),
             qcm("Écoute : que signifie « deshalb » ?",
                 ["donc", "parce que", "si"], 0, "deshalb = donc."),
         ]},
        {"competence": "LESEN", "titre": "LESEN — lire et comprendre",
         "questions": [
             qcm("Texte : « Ich finde, dass soziale Medien nützlich sind. Ich glaube, dass sie oft Zeit kosten. » — Que pense la personne ?",
                 ["Les réseaux sont utiles mais prennent du temps",
                  "Les réseaux sont inutiles", "Les réseaux sont chers"], 0,
                 "« nützlich » + « Zeit kosten »."),
             qcm("Quelle tournure introduit une opinion ?",
                 ["dass", "weil", "wenn"], 0, "dass."),
         ]},
        {"competence": "SCHREIBEN", "titre": "SCHREIBEN — écrire",
         "questions": [
             production("Écrivez cinq phrases sur vos médias, avec au moins une justification.",
                       "Ich lese …, weil … . Ich finde, dass … . Ich schlage vor, … zu … .",
                       ["ich lese", "weil", "ich finde", "dass", "ich schlage vor"],
                       "Utilisez weil et dass correctement.",
                       "Relisez : verbe à la fin dans les subordonnées."),
         ]},
        {"competence": "SPRECHEN", "titre": "SPRECHEN — parler",
         "questions": [
             production("Donnez votre avis sur les réseaux sociaux et justifiez.",
                       "Ich finde, dass … . Weil … . Deshalb … .",
                       ["ich finde", "dass", "weil", "deshalb"],
                       "Structurez : opinion, cause, conséquence.",
                       "Enregistrez-vous si possible."),
         ]},
    ],
}
