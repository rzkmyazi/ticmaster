# -*- coding: utf-8 -*-
"""
Module 1 — Pläne, Wünsche und Zukunft
Plans, souhaits et avenir
==========================================

Source pédagogique : *Netzwerk neu B1*, Klett 2021, chapitre 6 « Blick nach
vorn » (p. 64-73) pour le Futur I, et chapitre 1 « Gute Reise! » (p. 8-17)
pour les souhaits et les projets de voyage.

Les leçons, exemples, dialogues et exercices ci-dessous sont **originaux**.
La progression, la grammaire et le vocabulaire thématique suivent le manuel ;
aucune page n'est reproduite (voir INVENTAIRE-NETZWERK-B1.md, partie « droit »).

Structure d'une leçon, imposée par le cahier des charges (Partie 3) :
  titre allemand · traduction · objectifs · introduction · explication
  détaillée en français · règles · structure des phrases · tableaux ·
  exemples traduits · comparaison avec le français · erreurs fréquentes
  des francophones · exceptions · vocabulaire · expressions · dialogue
  d'application · résumé · points essentiels.
"""

MODULE = {
    "cle": "m01",
    "numero": 1,
    "titre_de": "Pläne, Wünsche und Zukunft",
    "titre_fr": "Plans, souhaits et avenir",
    "resume_fr": (
        "Parler de ce qu'on fera demain, de ce qu'on voudrait faire un jour, "
        "et de ce qui arrivera si… Futur I avec werden, verbes de volonté "
        "(wollen, möchten, vorhaben) et hypothèses sur l'avenir."
    ),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 6 « Blick nach vorn » (p. 64-73)",
    "grammaire": (
        "Futur I avec werden · place du verbe à l'infinitif · wollen, möchten, "
        "vorhaben, planen, beabsichtigen · futur sans werden (présent + indication "
        "de temps) · hypothèses avec wenn / falls · wahrscheinlich, vielleicht, "
        "bestimmt, sicher"
    ),
}

LECONS = []

# ===========================================================================
# LEÇON 1 — Futur I
# ===========================================================================
LECONS.append({
    "cle": "m01-l01",
    "ordre": 1,
    "minutes": 30,
    "titre_de": "Das Futur I mit „werden“",
    "titre_fr": "Le futur I avec « werden »",
    "objectifs": [
        "Former le futur I avec l'auxiliaire werden.",
        "Placer correctement le verbe à l'infinitif en fin de phrase.",
        "Distinguer futur I et futur proche (présent + indication de temps).",
        "Reconnaître les trois valeurs du futur I : prévision, intention, promesse.",
    ],

    "intro": (
        "En allemand, on parle très souvent de l'avenir **au présent**, "
        "accompagné d'une indication de temps : «Morgen fahre ich nach "
        "Antananarivo» — *demain, je vais à Antananarivo*. Le futur I avec "
        "werden existe, mais il n'est pas obligatoire. Il apparaît quand on "
        "veut insister sur trois choses : une prévision, une promesse, ou une "
        "intention déjà décidée. C'est exactement ce que le chapitre 6 de "
        "Netzwerk neu B1 appelle « Blick nach vorn » — regard vers l'avenir."
    ),

    "explication": [
        {
            "titre": "1. La forme : werden + infinitif",
            "texte": (
                "Le futur I se construit avec l'auxiliaire **werden** conjugué, "
                "et le verbe principal à l'infinitif placé à la fin de la "
                "phrase. La partie conjuguée occupe la deuxième position, "
                "l'infinitif occupe la dernière : c'est la structure de la "
                "phrase allemande (la « Satzklammer », la parenthèse verbale), "
                "la même qu'avec les verbes de modalité."
            ),
            "tableau": {
                "titre": "Conjugaison de werden au présent",
                "entetes": ["Personne", "Forme", "Exemple", "Traduction"],
                "lignes": [
                    ["ich", "werde", "Ich werde lernen.", "J'apprendrai."],
                    ["du", "wirst", "Du wirst lernen.", "Tu apprendras."],
                    ["er / sie / es", "wird", "Er wird lernen.", "Il apprendra."],
                    ["wir", "werden", "Wir werden lernen.", "Nous apprendrons."],
                    ["ihr", "werdet", "Ihr werdet lernen.", "Vous apprendrez."],
                    ["sie / Sie", "werden", "Sie werden lernen.", "Ils apprendront. / Vous apprendrez."],
                ],
            },
        },
        {
            "titre": "2. La structure de la phrase",
            "texte": (
                "Le schéma est toujours le même : **position 1** (sujet ou "
                "complément), **position 2** (werden conjugué), **milieu**, "
                "**fin** (infinitif). Si la phrase commence par un complément, "
                "le sujet passe après werden — c'est l'inversion, "
                "indispensable en allemand."
            ),
            "tableau": {
                "titre": "La parenthèse verbale",
                "entetes": ["Position 1", "Position 2", "Milieu", "Fin"],
                "lignes": [
                    ["Ich", "werde", "nächstes Jahr in Deutschland", "arbeiten."],
                    ["Nächstes Jahr", "werde", "ich in Deutschland", "arbeiten."],
                    ["Meine Schwester", "wird", "bald ein Haus", "kaufen."],
                    ["Wir", "werden", "am Wochenende viel", "lernen."],
                ],
            },
        },
        {
            "titre": "3. Les trois valeurs du futur I",
            "texte": (
                "Le futur I ne sert pas seulement à situer dans le temps. Il "
                "exprime trois choses différentes, et c'est cela qu'il faut "
                "comprendre avant d'apprendre la forme."
            ),
            "liste": [
                "**La prévision** — ce qu'on croit devoir arriver : «Es wird "
                "morgen regnen.» (Il pleuvra demain.)",
                "**L'intention** — ce qu'on a décidé de faire : «Ich werde "
                "Deutsch weiterlernen.» (Je continuerai à apprendre l'allemand.)",
                "**La promesse** — ce qu'on s'engage à faire : «Ich werde dir "
                "helfen.» (Je t'aiderai.)",
                "**La supposition dans le présent** — usage particulier : "
                "«Er wird krank sein.» signifie ici *il doit être malade*, pas "
                "*il sera malade*. Le contexte décide.",
            ],
        },
        {
            "titre": "4. Futur I ou présent + indication de temps ?",
            "texte": (
                "C'est le point le plus important de la leçon, et celui que les "
                "manuels français expliquent mal. Quand une indication de temps "
                "rend l'avenir évident, **l'allemand préfère le présent**. Le "
                "futur I devient alors un choix stylistique : il souligne une "
                "décision, une promesse ou une prévision."
            ),
            "tableau": {
                "titre": "Les deux sont corrects — mais pas équivalents",
                "entetes": ["En allemand", "En français", "Nuance"],
                "lignes": [
                    ["Morgen fahre ich nach Berlin.", "Demain, je vais à Berlin.",
                     "Simple information, neutre."],
                    ["Morgen werde ich nach Berlin fahren.", "Demain, j'irai à Berlin.",
                     "Insiste sur le fait que c'est décidé."],
                    ["Ich rufe dich später an.", "Je t'appelle plus tard.",
                     "Neutre, usage le plus courant."],
                    ["Ich werde dich anrufen.", "Je t'appellerai.",
                     "Presque une promesse."],
                ],
            },
        },
        {
            "titre": "5. Le futur II — pour être complet",
            "texte": (
                "Il existe un futur II : werden + participe II + haben/sein. "
                "Il exprime une action **terminée** dans le futur, ou une "
                "supposition sur le passé. Il est rare et surtout écrit. "
                "Exemple : «Bis 2030 werde ich das Studium abgeschlossen "
                "haben.» (En 2030, j'aurai terminé mes études.) Au niveau B1, "
                "il suffit de le reconnaître : on ne vous demandera pas de le "
                "produire spontanément."
            ),
        },
    ],

    "comparaison_fr": (
        "Le français a un futur simple en un seul mot (*j'irai*) et un futur "
        "proche (*je vais aller*). L'allemand fonctionne autrement : il "
        "utilise massivement **le présent** quand le contexte est clair, et "
        "réserve *werden* à l'insistance. Conséquence pratique : un "
        "francophone qui traduit mot à mot « je ferai » par « ich werde "
        "machen » sonne... correct, mais lourd. Dans une conversation "
        "ordinaire, « ich mache das morgen » est plus naturel."
    ),

    "erreurs": [
        {
            "faux": "Ich werde nach Berlin fahren morgen.",
            "juste": "Ich werde morgen nach Berlin fahren.",
            "pourquoi": (
                "L'infinitif doit occuper la **dernière** position. Placer une "
                "indication de temps après lui casse la parenthèse verbale. "
                "En allemand, rien ne vient après l'infinitif en fin de "
                "proposition principale."
            ),
        },
        {
            "faux": "Ich werde bin Lehrer.",
            "juste": "Ich werde Lehrer.",
            "pourquoi": (
                "Attention au piège : **werden** a deux vies. Suivi d'un nom "
                "sans article, il signifie *devenir* : « Ich werde Lehrer » = "
                "je deviens professeur. Pour le futur, il faut un infinitif à "
                "la fin : « Ich werde Lehrer werden » — mais cette forme est "
                "lourde, on dira plutôt « Ich will Lehrer werden »."
            ),
        },
        {
            "faux": "Ich werde lernen Deutsch.",
            "juste": "Ich werde Deutsch lernen.",
            "pourquoi": (
                "L'infinitif ferme la phrase ; le complément d'objet se place "
                "avant lui. Beaucoup de francophones calquent l'ordre français "
                "« apprendre l'allemand » et le laissent tel quel."
            ),
        },
        {
            "faux": "Werde ich das machen? — Ja, du wirst.",
            "juste": "Werde ich das machen? — Ja, du wirst es machen.",
            "pourquoi": (
                "Contrairement à l'anglais (*Yes, you will*), l'allemand ne "
                "laisse pas werden seul en fin de phrase. Il faut répéter "
                "l'infinitif, ou répondre « Ja » tout court."
            ),
        },
    ],

    "exceptions": [
        "Les verbes **sein, haben, wissen** et les verbes de modalité se "
        "rencontrent rarement au futur I : leur présent suffit et sonne mieux "
        "(« Ich bin morgen da », et non « Ich werde morgen da sein »).",
        "**werden** est aussi l'auxiliaire du passif : « Das Haus wird "
        "gebaut » = la maison est construite (passif présent), et non « sera "
        "construite ». C'est l'infinitif final qui distingue les deux : "
        "futur actif = werden + infinitif ; passif = werden + participe II.",
        "Le futur I s'emploie pour une **supposition** au présent : « Sie wird "
        "jetzt zu Hause sein » = elle doit être à la maison maintenant.",
    ],

    "vocabulaire": [
        ["die Zukunft", "die Zukünfte (rare)", "l'avenir", "Die Zukunft beginnt heute.",
         "L'avenir commence aujourd'hui."],
        ["der Plan", "die Pläne", "le plan, le projet", "Ich habe einen Plan für den Sommer.",
         "J'ai un plan pour l'été."],
        ["der Vorsatz", "die Vorsätze", "la résolution", "Mein Vorsatz: mehr Deutsch sprechen.",
         "Ma résolution : parler plus allemand."],
        ["die Absicht", "die Absichten", "l'intention", "Das war keine Absicht.",
         "Ce n'était pas mon intention."],
        ["das Ziel", "die Ziele", "le but, l'objectif", "Mein Ziel ist das Niveau B1.",
         "Mon objectif est le niveau B1."],
        ["der Traum", "die Träume", "le rêve", "Mein Traum ist ein Haus am Meer.",
         "Mon rêve est une maison au bord de la mer."],
        ["die Hoffnung", "die Hoffnungen", "l'espoir", "Ich habe die Hoffnung nicht aufgegeben.",
         "Je n'ai pas abandonné l'espoir."],
        ["die Erwartung", "die Erwartungen", "l'attente", "Die Erwartungen sind hoch.",
         "Les attentes sont élevées."],
        ["die Prognose", "die Prognosen", "la prévision", "Die Prognose für 2030 ist optimistisch.",
         "La prévision pour 2030 est optimiste."],
        ["planen", "—", "planifier", "Wir planen eine Reise nach Deutschland.",
         "Nous planifions un voyage en Allemagne."],
        ["vorhaben", "hat vor", "avoir l'intention de", "Ich habe vor, nach Berlin zu ziehen.",
         "J'ai l'intention de m'installer à Berlin."],
        ["beabsichtigen", "—", "avoir l'intention (soutenu)", "Er beabsichtigt zu kündigen.",
         "Il a l'intention de démissionner."],
        ["hoffen", "—", "espérer", "Ich hoffe, dass du kommst.",
         "J'espère que tu viendras."],
        ["erwarten", "—", "s'attendre à", "Wir erwarten gute Nachrichten.",
         "Nous nous attendons à de bonnes nouvelles."],
        ["verwirklichen", "—", "réaliser (un rêve)", "Sie will ihren Traum verwirklichen.",
         "Elle veut réaliser son rêve."],
        ["später", "—", "plus tard", "Später werde ich das machen.",
         "Plus tard, je le ferai."],
        ["in fünf Jahren", "—", "dans cinq ans", "In fünf Jahren spreche ich fließend.",
         "Dans cinq ans, je parlerai couramment."],
        ["irgendwann", "—", "un jour (indéterminé)", "Irgendwann reise ich nach Wien.",
         "Un jour, je voyagerai à Vienne."],
    ],

    "familles": [
        {"titre": "planen — la famille du projet",
         "liste": [
             ("der Plan", "le plan"), ("die Planung", "la planification"),
             ("der Planer", "le planificateur"), ("ungeplant", "non planifié"),
             ("verplanen", "planifier en détail"),
         ]},
        {"titre": "die Absicht — la famille de l'intention",
         "liste": [
             ("beabsichtigen", "avoir l'intention de"),
             ("die Absicht", "l'intention"),
             ("absichtlich", "volontairement"),
             ("unbeabsichtigt", "sans le faire exprès"),
         ]},
        {"titre": "der Traum — la famille du rêve",
         "liste": [
             ("träumen", "rêver"), ("der Traum", "le rêve"),
             ("traumhaft", "splendide, de rêve"),
             ("der Albtraum", "le cauchemar"), ("traumlos", "sans rêve"),
         ]},
    ],

    "synonymes": [
        ("planen", "vorhaben", "planifier / avoir l'intention — *vorhaben* est plus concret"),
        ("die Zukunft", "das Futur", "l'avenir — *Futur* est réservé à la grammaire"),
        ("hoffen", "wünschen", "espérer / souhaiter — *hoffen* suppose une attente"),
        ("erwarten", "rechnen mit", "s'attendre à"),
    ],
    "antonymes": [
        ("die Zukunft", "die Vergangenheit", "l'avenir / le passé"),
        ("der Plan", "der Zufall", "le plan / le hasard"),
        ("die Hoffnung", "die Verzweiflung", "l'espoir / le désespoir"),
        ("absichtlich", "unabsichtlich", "volontairement / involontairement"),
    ],

    "expressions": [
        ["Was hast du vor?", "Qu'est-ce que tu prévois de faire ?",
         "Question très courante ; la réponse appelle vorhaben ou planen."],
        ["Ich habe mir vorgenommen, ...", "Je me suis promis de...",
         "sich vornehmen = se promettre. Suivi de zu + infinitif."],
        ["Das lasse ich mir nicht entgehen.", "Je ne veux pas rater ça.",
         "S'emploie pour une occasion à saisir."],
        ["Auf mich kannst du zählen.", "Tu peux compter sur moi.",
         "Formule d'engagement, sœur de la promesse au futur I."],
        ["Wer weiß, was die Zukunft bringt.", "Qui sait ce que l'avenir apportera.",
         "Expression pour esquiver une prédiction."],
        ["Es bleibt abzuwarten.", "Il reste à voir.",
         "Soutenu ; fréquent dans la presse."],
    ],

    "dialogue": {
        "titre": "Unser Plan für den Sommer",
        "presentation": (
            "Hery et Nirina, deux élèves malgaches qui apprennent l'allemand, "
            "parlent de leur projet d'été. Observez les trois manières de "
            "parler de l'avenir : le présent + indication de temps, werden, et "
            "les verbes de volonté."
        ),
        "lignes": [
            ["Hery", "Nirina, was hast du diesen Sommer vor?",
             "Nirina, qu'est-ce que tu prévois de faire cet été ?"],
            ["Nirina", "Ich fahre im Juli nach Antsirabe. Meine Tante hat dort ein Haus.",
             "Je vais à Antsirabe en juillet. Ma tante y a une maison."],
            ["Hery", "Schön! Und im August?",
             "Bien ! Et en août ?"],
            ["Nirina", "Im August werde ich Deutsch lernen — jeden Tag zwei Stunden. Ich will die B1-Prüfung machen.",
             "En août, j'apprendrai l'allemand — deux heures chaque jour. Je veux passer l'examen B1."],
            ["Hery", "Wow. Das ist ein echtes Ziel. Wann wirst du die Prüfung machen?",
             "Ah ! Ça, c'est un vrai objectif. Quand passeras-tu l'examen ?"],
            ["Nirina", "Ich hoffe im November. Und du? Was hast du vor?",
             "J'espère en novembre. Et toi ? Qu'est-ce que tu prévois ?"],
            ["Hery", "Ich weiß es noch nicht. Vielleicht werde ich bei meinem Onkel arbeiten. Er braucht Hilfe im Geschäft.",
             "Je ne sais pas encore. Peut-être que je travaillerai chez mon oncle. Il a besoin d'aide dans sa boutique."],
            ["Nirina", "Das klingt gut. Wenn du bei ihm arbeitest, hast du auch Zeit zum Lernen?",
             "Ça a l'air bien. Si tu travailles chez lui, auras-tu aussi le temps d'apprendre ?"],
            ["Hery", "Ich werde nur vormittags arbeiten. Am Nachmittag lerne ich Deutsch.",
             "Je ne travaillerai que le matin. L'après-midi, j'apprends l'allemand."],
            ["Nirina", "Perfekt. Dann machen wir im November die Prüfung zusammen. Versprochen?",
             "Parfait. Alors nous passerons l'examen ensemble en novembre. Promis ?"],
            ["Hery", "Versprochen! Ich werde dich nicht vergessen, wenn ich zu müde bin.",
             "Promis ! Je ne t'oublierai pas quand je serai trop fatigué."],
            ["Nirina", "Gut, denn ich werde dich daran erinnern. Auf jeden Fall!",
             "Bien, parce que je te le rappellerai. Dans tous les cas !"],
        ],
        "notes": [
            "« Ich fahre im Juli nach Antsirabe » : présent + indication de temps — le futur le plus courant.",
            "« Ich werde Deutsch lernen » : futur I, ici pour marquer une décision ferme.",
            "« Wann wirst du … machen ? » : question, werden en position 2, infinitif en fin.",
            "« Ich hoffe im November » : hoffen sans dass fonctionne, le complément suit directement.",
            "« Wenn du … arbeitest, hast du … » : condition, puis inversion dans la principale.",
        ],
    },

    "resume": (
        "Le futur I se construit avec werden (position 2) et l'infinitif en fin "
        "de phrase. Il exprime une prévision, une promesse ou une intention. "
        "Mais l'allemand courant préfère souvent le présent accompagné d'une "
        "indication de temps : « morgen fahre ich » est aussi correct, et plus "
        "courant, que « morgen werde ich fahren ». Le choix dépend de ce que "
        "l'on veut souligner, pas de la grammaire."
    ),

    "essentiel": [
        "werden + infinitif à la fin : la parenthèse verbale, comme avec les verbes de modalité.",
        "ich werde, du wirst, er wird, wir werden, ihr werdet, sie werden.",
        "Présent + indication de temps = futur courant, souvent préférable.",
        "Ne jamais rien placer après l'infinitif en fin de proposition principale.",
        "Attention à werden = devenir quand il n'y a pas d'infinitif : « Ich werde Lehrer ».",
    ],
})


# ===========================================================================
# LEÇON 2 — Exprimer ses projets et ses intentions
# ===========================================================================
LECONS.append({
    "cle": "m01-l02",
    "ordre": 2,
    "minutes": 30,
    "titre_de": "Pläne und Absichten ausdrücken",
    "titre_fr": "Exprimer ses projets et ses intentions",
    "objectifs": [
        "Employer wollen, möchten, vorhaben, planen et beabsichtigen.",
        "Distinguer le souhait (möchten) de la décision (wollen).",
        "Comprendre la différence entre vorhaben + zu et planen + zu.",
        "Construire des phrases d'objectif avec um ... zu.",
    ],
    "intro": (
        "Quand on parle de l'avenir, on ne dit pas seulement ce qui arrivera : "
        "on dit ce qu'on **veut**. L'allemand dispose pour cela de plusieurs "
        "verbes, et le choix entre eux n'est pas décoratif. *Möchten* est le "
        "souhait poli, *wollen* la volonté ferme, *vorhaben* le projet concret "
        "et *planen* l'organisation. Un apprenant qui n'emploie que *wollen* "
        "passe pour quelqu'un d'autoritaire ; qui n'emploie que *möchten* "
        "paraît hésitant."
    ),
    "explication": [
        {
            "titre": "1. Les quatre verbes, du doux au fort",
            "texte": (
                "Du plus poli au plus catégorique : **möchten** (je "
                "voudrais) → **vorhaben** (j'ai l'intention de) → **planen** "
                "(je prévois de) → **wollen** (je veux). Chacun occupe "
                "position 2, le complément venant au milieu et l'infinitif à "
                "la fin."
            ),
            "tableau": {
                "titre": "Le degré de volonté",
                "entetes": ["Verbe", "Exemple", "Traduction", "Nuance"],
                "lignes": [
                    ["möchten", "Ich möchte nach Deutschland fahren.",
                     "Je voudrais aller en Allemagne.", "Poli, avec une réserve."],
                    ["vorhaben", "Ich habe vor, nach Deutschland zu fahren.",
                     "J'ai l'intention d'aller en Allemagne.", "Projet arrêté."],
                    ["planen", "Ich plane, nach Deutschland zu fahren.",
                     "Je prévois d'aller en Allemagne.", "Organisation."],
                    ["wollen", "Ich will nach Deutschland fahren.",
                     "Je veux aller en Allemagne.", "Décision ferme."],
                    ["beabsichtigen", "Ich beabsichtige, zu fahren.",
                     "J'ai l'intention de partir.", "Soutenu, formel."],
                ],
            },
        },
        {
            "titre": "2. vorhaben et planen : zu + infinitif obligatoire",
            "texte": (
                "C'est la faute la plus fréquente à ce niveau. **wollen** et "
                "**möchten** sont des verbes de modalité : ils prennent "
                "l'infinitif nu, sans *zu*. **vorhaben** et **planen** sont "
                "des verbes ordinaires : ils exigent **zu + infinitif**, "
                "placé à la fin."
            ),
            "tableau": {
                "titre": "Avec ou sans zu",
                "entetes": ["Sans zu (verbe de modalité)", "Avec zu (verbe ordinaire)"],
                "lignes": [
                    ["Ich will Deutsch lernen.",
                     "Ich habe vor, Deutsch zu lernen."],
                    ["Ich möchte nach Berlin fahren.",
                     "Ich plane, nach Berlin zu fahren."],
                    ["Er will das Studium beenden.",
                     "Er beabsichtigt, das Studium zu beenden."],
                ],
            },
        },
        {
            "titre": "3. werden + vorhaben : le projet déjà engagé",
            "texte": (
                "On retrouve souvent la combinaison du futur I et de vorhaben : "
                "«Ich habe vor, im Sommer nach Deutschland zu fliegen.» = *Mon "
                "projet est de voler en Allemagne cet été*. Avec werden "
                "s'ajoute l'annonce : «Nächstes Jahr werde ich vorhaben...» est "
                "maladroit (on ne planifie pas de préparer). On dit simplement "
                "«Nächstes Jahr habe ich vor, ...»."
            ),
            "liste": [
                "**vorhaben** + zu : « Ich habe vor, **zu** reisen. » — je projette.",
                "**planen** + zu : « Ich plane, **zu** reisen. » — j'organise.",
                "**werden** + infinitif : « Ich **werde** reisen. » — je déclare que je partirai.",
            ],
        },
        {
            "titre": "4. L'objectif : um ... zu",
            "texte": (
                "Pour dire *ce dans quel but*, on emploie **um … zu** + "
                "infinitif, avec le même sujet dans les deux propositions. Si "
                "les sujets diffèrent, il faut **damit** (voir module 5). "
                "Ordre : um + complément + zu + infinitif en fin."
            ),
            "tableau": {
                "titre": "um ... zu",
                "entetes": ["Allemand", "Français"],
                "lignes": [
                    ["Ich lerne Deutsch, um in Deutschland zu studieren.",
                     "J'apprends l'allemand pour étudier en Allemagne."],
                    ["Sie spart Geld, um eine Reise zu machen.",
                     "Elle économise pour faire un voyage."],
                    ["Wir treffen uns, um über den Plan zu sprechen.",
                     "Nous nous retrouvons pour parler du plan."],
                ],
            },
        },
        {
            "titre": "5. Les résolutions : sich vornehmen",
            "texte": (
                "Pour parler de ses résolutions — le mot *der Vorsatz* — "
                "l'expression est **sich vornehmen** : se promettre de. "
                "«Ich nehme mir vor, jeden Tag Deutsch zu sprechen.» Le verbe "
                "est séparable : *nehme* en position 2, *vor* à la fin de la "
                "proposition principale — mais s'il y a zu + infinitif, *vor* "
                "se colle à l'infinitif : « vorzunehmen »."
            ),
            "liste": [
                "« Ich nehme mir vor, mehr zu lesen. » — je me promets de lire davantage.",
                "« Ich habe mir vorgenommen, ab morgen zwei Stunden zu lernen. » — au parfait.",
                "« mein Vorsatz für dieses Jahr » — ma résolution pour cette année.",
            ],
        },
    ],
    "comparaison_fr": (
        "Le français a « vouloir » et « vouloir bien » ; l'allemand a voulu et "
        "möchten, mais ce dernier est un conditionnel de politesse (mögen → "
        "möchte) qui s'emploie énormément : dans un magasin, un restaurant, "
        "une demande courtoise. Deuxième différence : le français « avoir "
        "l'intention de » se traduit **exactement** par vorhaben + zu, avec "
        "la même construction. C'est le seul cas où le calque fonctionne."
    ),
    "erreurs": [
        {
            "faux": "Ich habe vor nach Deutschland zu fahren.",
            "juste": "Ich habe vor, nach Deutschland zu fahren.",
            "pourquoi": (
                "La **virgule** est obligatoire devant zu + infinitif quand "
                "l'infinitif dépend de vorhaben, planen, beabsichtigen. Sans "
                "elle, la phrase reste compréhensible mais l'orthographe "
                "est fautive — et c'est exactement ce qu'un correcteur "
                "d'examen sanctionne."
            ),
        },
        {
            "faux": "Ich will zu lernen Deutsch.",
            "juste": "Ich will Deutsch lernen.",
            "pourquoi": (
                "wollen est un modal : **pas de zu**. Et l'infinitif ferme la "
                "phrase ; l'objet se place avant. Les deux fautes se cumulent "
                "chez beaucoup de francophones."
            ),
        },
        {
            "faux": "Ich möchte lernen Deutsch zu Hause.",
            "juste": "Ich möchte zu Hause Deutsch lernen.",
            "pourquoi": (
                "Avec les modaux, l'infinitif reste **en fin de phrase**, "
                "même s'il y a plusieurs compléments. Ordre : lieu, objet, "
                "verbe."
            ),
        },
        {
            "faux": "Um in Deutschland studieren zu können, ich muss Deutsch lernen.",
            "juste": "Um in Deutschland studieren zu können, muss ich Deutsch lernen.",
            "pourquoi": (
                "Quand une phrase commence par une subordonnée ou un groupe "
                "introduit par um, la principale commence par le **verbe** : "
                "il n'y a alors plus de sujet en position 1. C'est "
                "l'inversion, la règle la plus systématiquement oubliée."
            ),
        },
    ],
    "exceptions": [
        "**mögen** sans umlaut au présent (*ich mag*) signifie *aimer bien* : "
        "«Ich mag Kaffee». Sa forme möchten (*ich möchte*) est un autre sens : "
        "*je voudrais*. Ne pas les confondre.",
        "**wollen** au pluriel (wir wollen, sie wollen) a la même forme qu'au "
        "présent des verbes de modalité — d'où la confusion possible avec le "
        "futur, qui n'utilise jamais wollen comme auxiliaire.",
        "Au parfait, les modaux prennent l'infinitif au lieu du participe : "
        "« Ich habe nach Berlin fahren wollen » (et non *gewollt*).",
    ],
    "vocabulaire": [
        ["wollen", "hat gewollt", "vouloir", "Ich will das schaffen.",
         "Je veux y arriver."],
        ["möchten", "hat gemocht (aimer) / hat wollen", "vouloir (poli)", "Ich möchte einen Kaffee.",
         "Je voudrais un café."],
        ["vorhaben", "hat vorgehabt", "avoir l'intention de", "Was hast du heute vor?",
         "Qu'est-ce que tu prévois aujourd'hui ?"],
        ["sich vornehmen", "hat sich vorgenommen", "se promettre de", "Ich habe mir vorgenommen, früher aufzustehen.",
         "Je me suis promis de me lever plus tôt."],
        ["beabsichtigen", "hat beabsichtigt", "avoir l'intention (formel)", "Wir beabsichtigen, die Firma zu verkaufen.",
         "Nous avons l'intention de vendre l'entreprise."],
        ["der Vorsatz", "die Vorsätze", "la résolution", "Neujahrsvorsätze halten selten lange.",
         "Les résolutions du nouvel an tiennent rarement longtemps."],
        ["die Entscheidung", "die Entscheidungen", "la décision", "Das war eine schwere Entscheidung.",
         "Ce fut une décision difficile."],
        ["sich entscheiden", "hat sich entschieden", "se décider", "Ich habe mich für Berlin entschieden.",
         "Je me suis décidé pour Berlin."],
        ["die Möglichkeit", "die Möglichkeiten", "la possibilité", "Es gibt viele Möglichkeiten.",
         "Il y a beaucoup de possibilités."],
        ["der Wunsch", "die Wünsche", "le souhait", "Hast du einen Wunsch?",
         "As-tu un souhait ?"],
        ["sich wünschen", "hat sich gewünscht", "souhaiter (pour soi)", "Ich wünsche mir ein Fahrrad.",
         "Je souhaite un vélo."],
        ["das Vorhaben", "die Vorhaben", "le projet, l'intention", "Das ist ein großes Vorhaben.",
         "C'est un grand projet."],
        ["verwirklichen", "hat verwirklicht", "réaliser", "Er will seine Idee verwirklichen.",
         "Il veut réaliser son idée."],
        ["aufgeben", "hat aufgegeben", "abandonner", "Gib deinen Traum nicht auf!",
         "N'abandonne pas ton rêve !"],
        ["erreichen", "hat erreicht", "atteindre", "Du wirst dein Ziel erreichen.",
         "Tu atteindras ton but."],
        ["anfangen", "hat angefangen", "commencer", "Ich fange morgen an.",
         "Je commence demain."],
        ["weitermachen", "hat weitergemacht", "continuer", "Mach weiter, du bist gut!",
         "Continue, tu es bon !"],
        ["endlich", "—", "enfin", "Endlich habe ich Zeit.",
         "Enfin, j'ai le temps."],
    ],
    "familles": [
        {"titre": "wollen — la famille de la volonté",
         "liste": [("der Wille", "la volonté"), ("willentlich", "volontaire"),
                   ("willenlos", "sans volonté"), ("der Willkomm", "l'accueil (rare)")]},
        {"titre": "entscheiden — la famille de la décision",
         "liste": [("die Entscheidung", "la décision"),
                   ("entscheidend", "décisif"), ("unentschieden", "indécis"),
                   ("sich entscheiden", "se décider")]},
        {"titre": "der Wunsch — la famille du souhait",
         "liste": [("wünschen", "souhaiter"), ("wünschenswert", "souhaitable"),
                   ("der Wunschzettel", "la liste de souhaits"),
                   ("unwünschenswert", "non souhaitable")]},
    ],
    "synonymes": [
        ("wollen", "beabsichtigen", "vouloir / avoir l'intention — second plus formel"),
        ("möchten", "gern haben wollen", "vouloir poliment"),
        ("der Plan", "das Vorhaben", "le plan / le projet en cours"),
        ("erreichen", "schaffen", "atteindre / y arriver"),
    ],
    "antonymes": [
        ("anfangen", "aufhören", "commencer / arrêter"),
        ("erreichen", "verfehlen", "atteindre / manquer"),
        ("die Entscheidung", "der Zweifel", "la décision / le doute"),
        ("wollen", "ablehnen", "vouloir / refuser"),
    ],
    "expressions": [
        ["Ich habe es mir anders überlegt.", "J'ai changé d'avis.",
         "S'emploie quand on abandonne un projet."],
        ["Das nehme ich mir fest vor.", "Je me le promets fermement.",
         "Renforce un Vorsatz."],
        ["Ich lasse mich überraschen.", "Je me laisse surprendre.",
         "Pour ne pas annoncer ses projets."],
        ["Es kommt darauf an.", "Ça dépend.",
         "Réponse fréquente à « Was hast du vor ? »."],
        ["So weit bin ich noch nicht.", "Je n'en suis pas encore là.",
         "Pour temporiser, très courant."],
        ["Erst mal sehen.", "On verra bien.",
         "Familier ; équivalent de « on verra »."],
    ],
    "dialogue": {
        "titre": "Ein Gespräch über den Urlaub",
        "presentation": (
            "Deux collègues, Rado et Sabine, parlent de leurs vacances. "
            "Repérez les quatre verbes de volonté et les deux constructions "
            "d'objectif."
        ),
        "lignes": [
            ["Sabine", "Was hast du diesen Sommer vor, Rado?",
             "Qu'est-ce que tu prévois cet été, Rado ?"],
            ["Rado", "Ich habe vor, mit meiner Familie nach Nosy Be zu fahren. Wir möchten endlich einmal tauchen.",
             "J'ai l'intention d'aller à Nosy Be avec ma famille. Nous voudrions enfin faire de la plongée."],
            ["Sabine", "Schön! Und wie wollt ihr das finanzieren?",
             "Chouette ! Et comment voulez-vous financer ça ?"],
            ["Rado", "Wir sparen seit Januar. Ich plane, jeden Monat 200 Euro zurückzulegen.",
             "Nous économisons depuis janvier. Je prévois de mettre de côté 200 euros par mois."],
            ["Sabine", "Das ist ein guter Plan. Ich selbst will dieses Jahr nicht reisen.",
             "C'est un bon plan. Moi, cette année, je ne veux pas voyager."],
            ["Rado", "Warum nicht? Du wolltest doch immer nach Italien!",
             "Pourquoi pas ? Tu as toujours voulu aller en Italie !"],
            ["Sabine", "Ich weiß. Aber ich habe mir vorgenommen, ein neues Studium zu beginnen. Ich brauche das Geld dafür.",
             "Je sais. Mais je me suis promis de commencer de nouvelles études. J'ai besoin de l'argent pour ça."],
            ["Rado", "Was willst du studieren?",
             "Qu'est-ce que tu veux étudier ?"],
            ["Sabine", "Umwelttechnik. Ich beabsichtige, das neben der Arbeit zu machen.",
             "Les techniques de l'environnement. J'ai l'intention de le faire à côté du travail."],
            ["Rado", "Das ist mutig. Ich hoffe, du schaffst es.",
             "C'est courageux. J'espère que tu y arriveras."],
            ["Sabine", "Danke. Und du? Wirst du am Ende müde sein?",
             "Merci. Et toi ? Seras-tu fatigué à la fin ?"],
            ["Rado", "Bestimmt. Aber ich werde trotzdem jeden Tag im Meer schwimmen — das nehme ich mir fest vor.",
             "Certainement. Mais je nagerai quand même chaque jour dans la mer — je me le promets fermement."],
        ],
        "notes": [
            "« Ich habe vor, … zu fahren » : vorhaben + zu, avec la virgule.",
            "« Wir möchten tauchen » : modal, pas de zu.",
            "« Ich plane, … zurückzulegen » : planen + zu.",
            "« Ich habe mir vorgenommen » : parfait de sich vornehmen.",
            "« Um … zu machen » : l'objectif, ici avec beabsichtigen en principale.",
        ],
    },
    "resume": (
        "Quatre verbes expriment le projet, du plus doux au plus fort : "
        "möchten, vorhaben, planen, wollen — et beabsichtigen, plus formel. "
        "Les verbes de modalité (wollen, möchten) prennent l'infinitif nu ; "
        "les autres (vorhaben, planen, beabsichtigen) exigent zu + infinitif "
        "et une virgule. Pour dire le but, um … zu + infinitif quand le sujet "
        "est le même, damit sinon."
    ),
    "essentiel": [
        "möchten = je voudrais (poli) ; wollen = je veux (ferme).",
        "wollen et möchten : infinitif nu, en fin de phrase.",
        "vorhaben, planen, beabsichtigen : virgule + zu + infinitif à la fin.",
        "um … zu + infinitif exprime le but, avec sujet identique.",
        "sich vornehmen = se promettre de ; parfait : ich habe mir vorgenommen.",
    ],
})


# ===========================================================================
# LEÇON 3 — Hypothèses et pronostics
# ===========================================================================
LECONS.append({
    "cle": "m01-l03",
    "ordre": 3,
    "minutes": 28,
    "titre_de": "Hypothesen und Vorhersagen",
    "titre_fr": "Hypothèses et prévisions",
    "objectifs": [
        "Formuler une hypothèse sur l'avenir avec wenn et falls.",
        "Distinguer wenn (si, répétitif) de falls (au cas où).",
        "Exprimer différents degrés de certitude.",
        "Employer les adverbes de probabilité correctement.",
    ],
    "intro": (
        "On ne dit pas seulement ce qui arrivera : on dit **ce qui arrivera "
        "si**. C'est le mécanisme des hypothèses, et l'allemand le marque "
        "avec deux mots proches mais différents : *wenn* et *falls*. Les "
        "confondre ne produit pas une faute de grammaire — la phrase reste "
        "correcte — mais un changement de sens que l'interlocuteur entend."
    ),
    "explication": [
        {
            "titre": "1. La phrase conditionnelle : wenn",
            "texte": (
                "**wenn** (si) introduit une subordonnée : le verbe conjugué "
                "part à la **fin**. Si la subordonnée ouvre la phrase, la "
                "principale commence par son verbe — c'est l'inversion. "
                "Comparez : «Wenn ich Zeit habe, komme ich» (verbe de la "
                "principale en position 1) et «Ich komme, wenn ich Zeit habe» "
                "(principale d'abord, verbe en position 2)."
            ),
            "tableau": {
                "titre": "Deux ordres possibles, deux effets",
                "entetes": ["Ordre", "Exemple", "Remarque"],
                "lignes": [
                    ["Subordonnée d'abord",
                     "Wenn ich Zeit habe, komme ich.",
                     "Verbe de la principale juste après la virgule."],
                    ["Principale d'abord",
                     "Ich komme, wenn ich Zeit habe.",
                     "Verbe de la subordonnée en dernier."],
                    ["Subordonnée au milieu",
                     "Ich komme, wenn ich Zeit habe, um 18 Uhr.",
                     "Rare, à éviter au B1."],
                ],
            },
        },
        {
            "titre": "2. wenn ou falls ?",
            "texte": (
                "**wenn** s'emploie quand la condition est habituelle, "
                "répétée, ou considérée comme normale. **falls** s'emploie "
                "quand on envisage un cas **incertain** — l'équivalent de "
                "*au cas où*. La frontière est souple, mais voici la règle "
                "pratique."
            ),
            "tableau": {
                "titre": "La nuance",
                "entetes": ["Allemand", "Français", "Pourquoi"],
                "lignes": [
                    ["Wenn es morgen regnet, bleiben wir zu Hause.",
                     "S'il pleut demain, nous restons à la maison.",
                     "Condition normale, probable."],
                    ["Falls es morgen regnet, bleiben wir zu Hause.",
                     "Au cas où il pleuvrait demain, nous restons à la maison.",
                     "La pluie est envisagée comme un cas incertain."],
                    ["Wenn ich in Berlin bin, besuche ich dich.",
                     "Quand je suis à Berlin, je te rends visite.",
                     "Habitude, répétition."],
                    ["Falls du kommst, bring bitte Brot mit.",
                     "Si tu viens (au cas où), apporte du pain.",
                     "Arrivée incertaine."],
                ],
            },
        },
        {
            "titre": "3. wenn a trois sens",
            "texte": (
                "Le même mot traduit **si**, **quand** et **chaque fois "
                "que**. C'est une source de confusion considérable pour un "
                "francophone, qui dispose de trois mots là où l'allemand n'en "
                "a qu'un. Le contexte décide, et le temps verbal aide : "
                "**als** pour un événement unique du passé, **wenn** pour le "
                "répété et le futur."
            ),
            "tableau": {
                "titre": "wenn / als / wann",
                "entetes": ["Mot", "Sens", "Exemple"],
                "lignes": [
                    ["wenn", "si / quand (répété, futur)", "Wenn ich Zeit habe, lerne ich."],
                    ["als", "quand (une fois, passé)", "Als ich klein war, wohnte ich in Toamasina."],
                    ["wann", "quand ? (question)", "Wann kommst du?"],
                ],
            },
        },
        {
            "titre": "4. Les degrés de certitude",
            "texte": (
                "Une prévision n'est jamais sûre à cent pour cent. L'allemand "
                "dispose d'une échelle d'adverbes, du doute à la quasi-"
                "certitude. Les placer correctement change le sens de la "
                "phrase, et c'est ce qu'un examinateur remarque."
            ),
            "tableau": {
                "titre": "Du doute à la certitude",
                "entetes": ["Adverbe", "Français", "Exemple"],
                "lignes": [
                    ["kaum", "presque pas", "Das wird kaum passieren."],
                    ["vielleicht", "peut-être", "Vielleicht komme ich später."],
                    ["wahrscheinlich", "probablement", "Wahrscheinlich regnet es."],
                    ["wohl", "sans doute (doux)", "Er ist wohl krank."],
                    ["bestimmt", "sûrement", "Bestimmt schaffst du das."],
                    ["sicher", "certainement", "Das ist sicher richtig."],
                    ["auf jeden Fall", "dans tous les cas", "Auf jeden Fall rufe ich an."],
                    ["unbedingt", "absolument", "Ich muss das unbedingt sehen."],
                ],
            },
        },
        {
            "titre": "5. La condition irréelle — aperçu",
            "texte": (
                "Quand la condition est **irréelle** (elle ne se réalisera "
                "pas), l'allemand emploie le Konjunktiv II, que vous "
                "étudierez au module 4 : «Wenn ich reich wäre, würde ich "
                "reisen.» (Si j'étais riche, je voyagerais.) Retenez dès "
                "maintenant le réflexe : condition réelle → indicatif ; "
                "condition irréelle → Konjunktiv II."
            ),
            "tableau": {
                "titre": "Réel ou irréel",
                "entetes": ["Type", "Allemand", "Français"],
                "lignes": [
                    ["Réelle", "Wenn ich Zeit habe, komme ich.",
                     "Si j'ai le temps, je viens. (c'est possible)"],
                    ["Irréele", "Wenn ich Zeit hätte, würde ich kommen.",
                     "Si j'avais le temps, je viendrais. (mais je ne l'ai pas)"],
                ],
            },
        },
    ],
    "comparaison_fr": (
        "Le français distingue *si* (condition), *quand* (temps) et *lorsque*. "
        "L'allemand emploie **wenn** pour les trois, avec **als** réservé au "
        "passé unique et **wann** à l'interrogation. Un francophone traduit "
        "spontanément « quand » par *wann* — c'est la faute classique : *wann* "
        "ne s'emploie que dans une question, directe ou indirecte. « Quand je "
        "serai grand » ne se dit jamais *wann ich groß bin*, mais **wenn ich "
        "groß bin**."
    ),
    "erreurs": [
        {
            "faux": "Wann ich Zeit habe, komme ich.",
            "juste": "Wenn ich Zeit habe, komme ich.",
            "pourquoi": (
                "*wann* ne sert qu'à poser une question : «Wann kommst du?» "
                "Pour une condition, c'est toujours **wenn**. C'est l'erreur "
                "la plus fréquente des francophones, parce que la traduction "
                "mentale de « quand » est immédiate."
            ),
        },
        {
            "faux": "Wenn ich Zeit habe, ich komme.",
            "juste": "Wenn ich Zeit habe, komme ich.",
            "pourquoi": (
                "Après une subordonnée en tête de phrase, la principale "
                "commence par le **verbe**. Placer le sujet en premier est la "
                "faute de structure la plus sanctionnée à l'écrit."
            ),
        },
        {
            "faux": "Falls ich komme, ich bringe Brot mit.",
            "juste": "Falls ich komme, bringe ich Brot mit.",
            "pourquoi": (
                "Même règle d'inversion, avec falls. Le verbe séparable "
                "reste entier : *bringe* en position 1, *mit* à la fin."
            ),
        },
        {
            "faux": "Vielleicht ich werde kommen.",
            "juste": "Vielleicht komme ich. / Vielleicht werde ich kommen.",
            "pourquoi": (
                "Si la phrase commence par un adverbe (*vielleicht*), le "
                "verbe vient en position 2 **avant** le sujet. Et rappelez-"
                "vous qu'avec *vielleicht*, le présent suffit presque "
                "toujours."
            ),
        },
    ],
    "exceptions": [
        "**wenn** peut aussi signifier *chaque fois que* : «Immer wenn es "
        "schneit, freuen sich die Kinder.» — *chaque fois qu'il neige*.",
        "**falls** est rare à l'oral spontané ; on l'entend surtout quand on "
        "veut insister sur l'incertitude, ou dans un courriel professionnel.",
        "La subordonnée conditionnelle peut être **sans wenn** : «Habe ich "
        "Zeit, komme ich» (verbe en position 1). Correct mais littéraire ; "
        "ne pas l'employer au B1.",
        "**ob** (si, interrogatif indirect) est encore autre chose : «Ich "
        "weiß nicht, ob er kommt» = je ne sais pas s'il vient. Ne pas "
        "confondre avec wenn.",
    ],
    "vocabulaire": [
        ["wenn", "—", "si, quand (condition)", "Wenn du willst, gehen wir.",
         "Si tu veux, nous y allons."],
        ["falls", "—", "au cas où, si", "Falls es regnet, bleiben wir hier.",
         "Au cas où il pleuvrait, nous restons ici."],
        ["vielleicht", "—", "peut-être", "Vielleicht habe ich Glück.",
         "Peut-être que j'aurai de la chance."],
        ["wahrscheinlich", "—", "probablement", "Wahrscheinlich kommt sie zu spät.",
         "Elle arrivera probablement en retard."],
        ["bestimmt", "—", "sûrement", "Das klappt bestimmt.",
         "Ça marchera sûrement."],
        ["sicher", "—", "certainement", "Bist du sicher?",
         "Es-tu sûr ?"],
        ["kaum", "—", "presque pas", "Das glaube ich kaum.",
         "J'y crois à peine."],
        ["möglich", "—", "possible", "Ist das möglich?",
         "Est-ce possible ?"],
        ["die Wahrscheinlichkeit", "die Wahrscheinlichkeiten", "la probabilité", "Die Wahrscheinlichkeit ist hoch.",
         "La probabilité est élevée."],
        ["die Bedingung", "die Bedingungen", "la condition", "Unter einer Bedingung: du kommst mit.",
         "À une condition : tu viens avec moi."],
        ["die Vorhersage", "die Vorhersagen", "la prévision", "Die Wettervorhersage sagt Regen.",
         "La météo annonce de la pluie."],
        ["die Prognose", "die Prognosen", "le pronostic", "Die Prognose ist unsicher.",
         "Le pronostic est incertain."],
        ["rechnen mit", "hat gerechnet", "compter sur", "Ich rechne mit Schwierigkeiten.",
         "Je compte sur des difficultés."],
        ["annehmen", "hat angenommen", "supposer", "Ich nehme an, er kommt nicht.",
         "Je suppose qu'il ne viendra pas."],
        ["vermuten", "hat vermutet", "soupçonner, supposer", "Wir vermuten einen Fehler.",
         "Nous supposons une erreur."],
        ["glauben", "hat geglaubt", "croire", "Ich glaube, es wird klappen.",
         "Je crois que ça va marcher."],
        ["das Risiko", "die Risiken", "le risque", "Es gibt ein Risiko.",
         "Il y a un risque."],
        ["der Zweifel", "die Zweifel", "le doute", "Ich habe keine Zweifel.",
         "Je n'ai aucun doute."],
    ],
    "familles": [
        {"titre": "möglich — la famille du possible",
         "liste": [("die Möglichkeit", "la possibilité"),
                   ("unmöglich", "impossible"), ("möglicherweise", "éventuellement"),
                   ("die Unmöglichkeit", "l'impossibilité")]},
        {"titre": "die Bedingung — la famille de la condition",
         "liste": [("bedingt", "conditionnel, conditionné"),
                   ("bedingungslos", "inconditionnel"),
                   ("die Bedingungslosigkeit", "l'absence de condition"),
                   ("bedingen", "conditionner")]},
        {"titre": "wahr — la famille de la vérité",
         "liste": [("die Wahrheit", "la vérité"), ("wirklich", "réellement"),
                   ("wahrscheinlich", "vraisemblable"),
                   ("verwirklichen", "réaliser")]},
    ],
    "synonymes": [
        ("wahrscheinlich", "wohl", "probablement — second plus oral"),
        ("bestimmt", "sicher", "sûrement — second plus formel"),
        ("annehmen", "vermuten", "supposer"),
        ("falls", "wenn", "si — falls insiste sur l'incertitude"),
    ],
    "antonymes": [
        ("sicher", "unsicher", "certain / incertain"),
        ("möglich", "unmöglich", "possible / impossible"),
        ("der Zweifel", "die Sicherheit", "le doute / la certitude"),
        ("wahrscheinlich", "unwahrscheinlich", "probable / improbable"),
    ],
    "expressions": [
        ["Das ist gut möglich.", "C'est bien possible.", "Nuance entre le oui et le non."],
        ["Ich bin mir nicht sicher.", "Je n'en suis pas sûr.", "Formule fréquente, très utile."],
        ["Es hängt davon ab, ob ...", "Cela dépend de si...", "Introduit une interrogative indirecte."],
        ["Wenn alles gut geht, ...", "Si tout se passe bien...", "Prévision prudente."],
        ["Lieber auf Nummer sicher gehen.", "Jouer la sécurité.", "Familier ; très courant."],
        ["Das lasse ich auf mich zukommen.", "Je laisse venir.", "Attitude face à l'incertain."],
    ],
    "dialogue": {
        "titre": "Bleiben wir oder fahren wir?",
        "presentation": (
            "Trois amis hésitent sur leur programme du week-end. Observez "
            "wenn et falls, l'inversion après la subordonnée, et les adverbes "
            "de probabilité."
        ),
        "lignes": [
            ["Fara", "Fahren wir am Samstag an den Strand?",
             "Nous allons à la plage samedi ?"],
            ["Tiana", "Wenn das Wetter gut ist, ja. Ich habe die Vorhersage gelesen.",
             "Si le temps est beau, oui. J'ai lu la prévision."],
            ["Fara", "Und was sagt sie?",
             "Et qu'est-ce qu'elle dit ?"],
            ["Tiana", "Wahrscheinlich sonnig am Vormittag, aber am Nachmittag könnte es regnen.",
             "Probablement ensoleillé le matin, mais l'après-midi, il pourrait pleuvoir."],
            ["Hery", "Falls es regnet, können wir ins Museum gehen. Das ist auch schön.",
             "Au cas où il pleuvrait, nous pouvons aller au musée. C'est bien aussi."],
            ["Fara", "Gute Idee. Aber wenn wir ins Museum gehen, müssen wir früh anfangen.",
             "Bonne idée. Mais si nous allons au musée, nous devons commencer tôt."],
            ["Hery", "Bestimmt. Das Museum schließt um 17 Uhr.",
             "Sûrement. Le musée ferme à 17 h."],
            ["Tiana", "Also: Wenn das Wetter gut ist, fahren wir an den Strand. Falls nicht, gehen wir ins Museum.",
             "Donc : si le temps est beau, nous allons à la plage. Sinon, nous allons au musée."],
            ["Fara", "Einverstanden. Und wann entscheiden wir?",
             "D'accord. Et quand décidons-nous ?"],
            ["Tiana", "Am Samstagmorgen um sieben. Dann wissen wir es sicher.",
             "Samedi matin à sept heures. Alors nous saurons avec certitude."],
            ["Hery", "Gut. Vielleicht habe ich bis dahin das Auto repariert.",
             "Bien. Peut-être que d'ici là j'aurai réparé la voiture."],
            ["Fara", "Vielleicht? Hery, du musst es bis Freitag reparieren!",
             "Peut-être ? Hery, tu dois la réparer d'ici vendredi !"],
        ],
        "notes": [
            "« Wenn das Wetter gut ist » : condition réelle, verbe en fin de subordonnée.",
            "« Falls es regnet » : le cas incertain, avec inversion dans la principale.",
            "« könnten » : Konjunktiv II de können, la possibilité atténuée.",
            "« Vielleicht habe ich » : adverbe en tête, verbe en position 2, sujet après.",
        ],
    },
    "resume": (
        "Les hypothèses sur l'avenir se forment avec **wenn** (condition "
        "normale) ou **falls** (cas incertain), suivis d'une subordonnée dont "
        "le verbe est en fin. Si la subordonnée ouvre la phrase, la principale "
        "commence par le verbe. Les adverbes de probabilité — vielleicht, "
        "wahrscheinlich, bestimmt, sicher — permettent de doser la certitude. "
        "Et pour l'irréel, on passe au Konjunktiv II, étudié au module 4."
    ),
    "essentiel": [
        "wenn = si / quand (répété ou futur) ; als = quand (une fois, passé) ; wann = quand ? (question).",
        "falls = au cas où, quand la condition est incertaine.",
        "Verbe de la subordonnée en fin ; verbe de la principale en position 1 si la subordonnée ouvre.",
        "Échelle de certitude : kaum < vielleicht < wahrscheinlich < wohl < bestimmt ≈ sicher.",
        "Condition irréelle → Konjunktiv II (module 4).",
    ],
})


# ===========================================================================
# LEÇON 4 — Rêves et ambitions
# ===========================================================================
LECONS.append({
    "cle": "m01-l04",
    "ordre": 4,
    "minutes": 26,
    "titre_de": "Träume und Ziele",
    "titre_fr": "Rêves et ambitions",
    "objectifs": [
        "Parler de ses rêves et de ses ambitions avec justesse.",
        "Employer les verbes träumen, hoffen, sich wünschen, anstreben.",
        "Utiliser les comparatifs pour situer un objectif.",
        "Structurer un petit récit d'ambition personnelle.",
    ],
    "intro": (
        "Un rêve se dit avec *träumen von* — rêver **de**. Un objectif se dit "
        "avec *sich ein Ziel setzen* — se fixer un but. Entre les deux, il y a "
        "toute la distance du projet, et l'allemand a des mots pour chaque "
        "étape : der Traum, die Hoffnung, das Ziel, die Ambition. Cette leçon "
        "vous apprend à les employer sans confondre le rêve et l'objectif — "
        "nuance que le B1 attend désormais de vous."
    ),
    "explication": [
        {
            "titre": "1. träumen von + datif",
            "texte": (
                "Le verbe **träumen** se construit avec **von** + datif quand "
                "il s'agit du contenu du rêve : «Ich träume von einer Reise "
                "nach Wien.» (Je rêve d'un voyage à Vienne.) Au sens propre — "
                "le rêve pendant le sommeil — on peut aussi employer "
                "*träumen*, mais sans von : «Ich habe schlecht geträumt.»"
            ),
            "tableau": {
                "titre": "Les constructions de träumen",
                "entetes": ["Construction", "Exemple", "Sens"],
                "lignes": [
                    ["träumen von + D", "Ich träume von einem Haus am Meer.",
                     "Rêver de (désir)."],
                    ["träumen (seul)", "Ich habe gut geträumt.",
                     "Rêver pendant le sommeil."],
                    ["der Traum von + D", "Der Traum von Freiheit.",
                     "Le rêve de liberté."],
                    ["traumhaft", "Eine traumhafte Aussicht.",
                     "Une vue de rêve."],
                ],
            },
        },
        {
            "titre": "2. Objectif et ambition : le vocabulaire précis",
            "texte": (
                "Le français emploie « but », « objectif », « ambition » de "
                "façon assez libre. L'allemand distingue : **das Ziel** est le "
                "but atteignable, mesurable ; **die Ambition** a une "
                "connotation de dépassement, parfois négative ; **der "
                "Ehrgeiz** (l'ambition au sens du zèle) est souvent critique. "
                "En exagérer l'usage fait passer pour prétentieux."
            ),
            "tableau": {
                "titre": "Choisir le bon mot",
                "entetes": ["Mot", "Sens", "Quand l'employer"],
                "lignes": [
                    ["das Ziel", "le but, l'objectif", "Neutre : « Mein Ziel ist B1. »"],
                    ["das Vorhaben", "le projet concret", "Quand on a un plan."],
                    ["die Ambition", "l'ambition", "Soutenu, un peu solennel."],
                    ["der Ehrgeiz", "l'ambition (zèle)", "Peut être critique : excès d'ambition."],
                    ["der Traum", "le rêve", "Quand on n'a pas de plan."],
                ],
            },
        },
        {
            "titre": "3. Se fixer un objectif : sich ein Ziel setzen",
            "texte": (
                "Trois expressions couvrent la même idée, de la plus neutre à "
                "la plus engageante : **sich ein Ziel setzen** (se fixer un "
                "but), **sich etwas vornehmen** (se promettre), **etwas "
                "anstreben** (viser quelque chose). Anstreben est formel et "
                "s'emploie surtout à l'écrit professionnel."
            ),
            "liste": [
                "« Ich habe mir ein Ziel gesetzt: B1 bis November. »",
                "« Ich habe mir vorgenommen, jeden Tag zu lernen. »",
                "« Ich strebe eine Ausbildung in Deutschland an. » — verbe séparable : *strebe* en position 2, *an* à la fin.",
                "« Ich arbeite daran, mein Ziel zu erreichen. » — arbeiten an + D.",
            ],
        },
        {
            "titre": "4. Situer l'ambition : les comparatifs",
            "texte": (
                "Pour dire *plus grand*, *plus difficile*, *le plus important*, "
                "on emploie le comparatif en **-er** et le superlatif en "
                "**-sten** ou **am -sten**. Le module 5 les étudiera en détail "
                "avec la déclinaison ; voici seulement de quoi parler de ses "
                "ambitions dès maintenant."
            ),
            "tableau": {
                "titre": "Comparatif et superlatif utiles",
                "entetes": ["Positif", "Comparatif", "Superlatif", "Sens"],
                "lignes": [
                    ["groß", "größer", "am größten", "grand"],
                    ["wichtig", "wichtiger", "am wichtigsten", "important"],
                    ["schwer", "schwerer", "am schwersten", "difficile"],
                    ["gut", "besser", "am besten", "bon"],
                    ["viel", "mehr", "am meisten", "beaucoup"],
                    ["gern", "lieber", "am liebsten", "volontiers"],
                    ["hoch", "höher", "am höchsten", "haut"],
                ],
            },
        },
        {
            "titre": "5. Structurer un récit d'ambition",
            "texte": (
                "Au B1, on demande de raconter ses projets en trois temps : "
                "**le point de départ**, **l'objectif**, **le chemin pour y "
                "arriver**. Voici une charpente réutilisable, avec les "
                "connecteurs qui la tiennent."
            ),
            "tableau": {
                "titre": "La charpente d'un projet",
                "entetes": ["Étape", "Connecteur", "Exemple"],
                "lignes": [
                    ["Point de départ", "Seit / Früher",
                     "Früher konnte ich kein Wort Deutsch."],
                    ["Objectif", "Mein Ziel ist / Ich möchte",
                     "Mein Ziel ist die B1-Prüfung im November."],
                    ["Moyen", "Um ... zu / durch",
                     "Um das zu schaffen, lerne ich täglich zwei Stunden."],
                    ["Conséquence", "deshalb / darum",
                     "Darüber bin ich manchmal müde, aber ich mache weiter."],
                    ["Horizon", "In ein paar Jahren",
                     "In ein paar Jahren möchte ich in Deutschland arbeiten."],
                ],
            },
        },
    ],
    "comparaison_fr": (
        "Le français « rêver de » et « rêver à » n'a qu'un seul équivalent "
        "allemand : **träumen von**. Inversement, « ambition » est neutre en "
        "français, tandis que *Ehrgeiz* peut avoir une nuance critique — "
        "« Er hat viel Ehrgeiz » n'est pas toujours un compliment. C'est le "
        "genre d'écart culturel qui se remarque à l'examen oral."
    ),
    "erreurs": [
        {
            "faux": "Ich träume über ein Haus.",
            "juste": "Ich träume von einem Haus.",
            "pourquoi": (
                "Le verbe träumen exige **von + datif**, jamais *über*. La "
                "préposition fait partie du verbe : on l'apprend avec lui, "
                "comme « träumen von » d'un seul tenant."
            ),
        },
        {
            "faux": "Ich möchte erreichen mein Ziel.",
            "juste": "Ich möchte mein Ziel erreichen.",
            "pourquoi": (
                "L'infinitif ferme la phrase ; l'objet se place avant. Même "
                "règle qu'avec le futur I."
            ),
        },
        {
            "faux": "Ich habe ein Ziel gesetzt.",
            "juste": "Ich habe mir ein Ziel gesetzt.",
            "pourquoi": (
                "Sich ein Ziel setzen est **réfléchi au datif** : on se fixe "
                "le but **à soi-même**. Omettre *mir* est une faute "
                "d'usage très fréquente."
            ),
        },
        {
            "faux": "Ich strebe an eine Ausbildung.",
            "juste": "Ich strebe eine Ausbildung an.",
            "pourquoi": (
                "anstreben est **séparable** : la partie *strebe* reste en "
                "position 2, la particule *an* va en fin de proposition. "
                "L'objet se place entre les deux."
            ),
        },
    ],
    "exceptions": [
        "**hoffen** se construit avec **auf + accusatif** pour un espoir "
        "précis : «Ich hoffe auf gutes Wetter.» — et avec dass pour une "
        "proposition : «Ich hoffe, dass du kommst.»",
        "**warten auf + accusatif** signifie *attendre* : ne pas confondre "
        "avec *erwarten* (s'attendre à) qui est transitif direct : «Ich "
        "erwarte eine Antwort.»",
        "Le superlatif **am liebsten** (volontiers, préférence) est "
        "irrégulier et très fréquent : «Ich fahre am liebsten mit dem Zug.»",
    ],
    "vocabulaire": [
        ["der Traum", "die Träume", "le rêve", "Mein Traum ist ein kleines Haus.",
         "Mon rêve est une petite maison."],
        ["träumen von", "hat geträumt", "rêver de", "Ich träume von einer Weltreise.",
         "Je rêve d'un tour du monde."],
        ["das Ziel", "die Ziele", "le but", "Was ist dein Ziel für dieses Jahr?",
         "Quel est ton but pour cette année ?"],
        ["sich ein Ziel setzen", "hat gesetzt", "se fixer un but", "Ich habe mir ein klares Ziel gesetzt.",
         "Je me suis fixé un but clair."],
        ["die Ambition", "die Ambitionen", "l'ambition", "Sie hat große Ambitionen.",
         "Elle a de grandes ambitions."],
        ["der Ehrgeiz", "—", "l'ambition (zèle)", "Sein Ehrgeiz ist manchmal zu groß.",
         "Son ambition est parfois trop grande."],
        ["anstreben", "hat angestrebt", "viser, aspirer à", "Wir streben eine Lösung an.",
         "Nous visons une solution."],
        ["erreichen", "hat erreicht", "atteindre", "Ich werde mein Ziel erreichen.",
         "J'atteindrai mon but."],
        ["schaffen", "hat geschafft", "réussir, y arriver", "Du schaffst das!",
         "Tu vas y arriver !"],
        ["aufgeben", "hat aufgegeben", "abandonner", "Ich gebe nicht auf.",
         "Je n'abandonne pas."],
        ["die Ausbildung", "die Ausbildungen", "la formation professionnelle", "Sie macht eine Ausbildung als Krankenschwester.",
         "Elle fait une formation d'infirmière."],
        ["das Studium", "die Studien", "les études", "Er beginnt ein Studium in Berlin.",
         "Il commence des études à Berlin."],
        ["die Karriere", "die Karrieren", "la carrière", "Sie macht Karriere in der IT.",
         "Elle fait carrière dans l'informatique."],
        ["der Erfolg", "die Erfolge", "le succès", "Das war ein großer Erfolg.",
         "Ce fut un grand succès."],
        ["der Misserfolg", "die Misserfolge", "l'échec", "Misserfolg gehört dazu.",
         "L'échec en fait partie."],
        ["die Herausforderung", "die Herausforderungen", "le défi", "Das ist eine echte Herausforderung.",
         "C'est un vrai défi."],
        ["die Chance", "die Chancen", "la chance, l'occasion", "Nutze deine Chance!",
         "Saisis ta chance !"],
        ["in ein paar Jahren", "—", "dans quelques années", "In ein paar Jahren möchte ich zurückkommen.",
         "Dans quelques années, je voudrais revenir."],
    ],
    "familles": [
        {"titre": "Ziel — la famille du but",
         "liste": [("zielen", "viser"), ("zielstrebig", "déterminé, tenace"),
                   ("das Zielpublikum", "le public cible"),
                   ("ziellos", "sans but")]},
        {"titre": "Erfolg — la famille du succès",
         "liste": [("erfolgreich", "réussi, prospère"),
                   ("erfolglos", "sans succès"),
                   ("der Erfolgsfaktor", "le facteur de réussite"),
                   ("folgen", "suivre")]},
        {"titre": "Ausbildung — la famille de la formation",
         "liste": [("ausbilden", "former"), ("der Ausbilder", "le formateur"),
                   ("die Ausbildung", "la formation"),
                   ("die Fortbildung", "la formation continue")]},
    ],
    "synonymes": [
        ("das Ziel", "das Vorhaben", "le but / le projet"),
        ("erreichen", "schaffen", "atteindre / y arriver — second plus oral"),
        ("die Herausforderung", "die Aufgabe", "le défi / la tâche"),
        ("der Erfolg", "der Gewinn", "le succès / le gain"),
    ],
    "antonymes": [
        ("der Erfolg", "der Misserfolg", "le succès / l'échec"),
        ("erreichen", "scheitern", "atteindre / échouer"),
        ("die Ambition", "die Gleichgültigkeit", "l'ambition / l'indifférence"),
        ("aufgeben", "weitermachen", "abandonner / continuer"),
    ],
    "expressions": [
        ["Ich habe große Pläne.", "J'ai de grands projets.", "Formule courante, sobre."],
        ["Das ist mein Traumjob.", "C'est le travail de mes rêves.", "Très fréquent dans un entretien."],
        ["Ich arbeite darauf hin.", "J'y travaille.", "Soutenu ; équivalent de « je m'y emploie »."],
        ["Es ist einen Versuch wert.", "Ça vaut un essai.", "Pour encourager."],
        ["Ich bin meinem Ziel einen Schritt näher.", "Je suis un pas plus près de mon but.", "Formule motivante, employée dans les cours."],
        ["Träume nicht dein Leben, lebe deinen Traum.", "Ne rêve pas ta vie, vis ton rêve.", "Maxime célèbre ; connue en allemand."],
    ],
    "dialogue": {
        "titre": "Ihr habt ein Jahr, um B1 zu schaffen",
        "presentation": (
            "Une professeure, Frau Andrianina, reçoit trois élèves au début "
            "d'année. Chacun annonce son rêve et son objectif — et la "
            "professeure les distingue."
        ),
        "lignes": [
            ["Frau Andrianina", "So, ein neues Schuljahr. Was ist euer Ziel?",
             "Bon, une nouvelle année. Quel est votre objectif ?"],
            ["Tsiory", "Mein Ziel ist die B1-Prüfung im November. Ich möchte in Deutschland studieren.",
             "Mon objectif est l'examen B1 en novembre. Je voudrais étudier en Allemagne."],
            ["Frau Andrianina", "Gut, Tsiory. Das ist ein konkretes Ziel. Und du, Fy?",
             "Bien, Tsiory. C'est un objectif concret. Et toi, Fy ?"],
            ["Fy", "Ich träume von einem Job im Tourismus. Aber ich weiß nicht, ob das realistisch ist.",
             "Je rêve d'un emploi dans le tourisme. Mais je ne sais pas si c'est réaliste."],
            ["Frau Andrianina", "Das ist ein Traum, kein Ziel. Geben wir ihm einen Plan. Was fehlt dir?",
             "C'est un rêve, pas un objectif. Donnons-lui un plan. Que te manque-t-il ?"],
            ["Fy", "Mein Deutsch ist noch nicht gut genug.",
             "Mon allemand n'est pas encore assez bon."],
            ["Frau Andrianina", "Also setzen wir uns ein Ziel: B1 bis April, dann B2 bis Dezember.",
             "Alors fixons-nous un objectif : B1 jusqu'en avril, puis B2 jusqu'en décembre."],
            ["Hery", "Und ich? Ich möchte eine Ausbildung in Berlin anstreben.",
             "Et moi ? Je voudrais viser une formation à Berlin."],
            ["Frau Andrianina", "Sehr gut. Um das zu schaffen, brauchst du ein Praktikum und ein Praktikumszeugnis.",
             "Très bien. Pour y arriver, tu as besoin d'un stage et d'une attestation de stage."],
            ["Hery", "Das ist machbar. Ich arbeite darauf hin.",
             "C'est faisable. J'y travaille."],
            ["Frau Andrianina", "Einverstanden. Und vergesst nicht: Ein Ziel ohne Plan ist nur ein Wunsch.",
             "D'accord. Et n'oubliez pas : un objectif sans plan n'est qu'un souhait."],
            ["Tsiory", "Das schreiben wir an die Tafel!",
             "On l'écrit au tableau !"],
        ],
        "notes": [
            "« Mein Ziel ist … » : le but, formulation neutre et claire.",
            "« Ich träume von einem Job » : rêver de + datif.",
            "« anstreben » au milieu de la phrase : *strebe* en position 2, *an* à la fin.",
            "« Um das zu schaffen » : le moyen, um … zu, avec inversion dans la principale.",
            "« Das ist machbar » : c'est faisable — adjectif en -bar, très productif.",
        ],
    },
    "resume": (
        "Le rêve se dit avec **träumen von** + datif ; l'objectif avec **das "
        "Ziel** et **sich ein Ziel setzen**. Entre les deux, l'allemand "
        "distingue soigneusement die Ambition (ambition en général), der "
        "Ehrgeiz (zèle, parfois critiqué) et das Vorhaben (projet concret). "
        "Pour raconter son projet, on suit trois temps : point de départ, "
        "objectif, moyen — avec les connecteurs seit, um … zu, deshalb."
    ),
    "essentiel": [
        "träumen von + datif : toujours cette préposition, jamais über.",
        "sich ein Ziel setzen : réfléchi au datif — ich habe mir ein Ziel gesetzt.",
        "das Ziel (but) ≠ der Traum (rêve) : le premier a un plan, l'autre non.",
        "anstreben est séparable : ich strebe … an.",
        "Le comparatif -er et le superlatif am -sten servent à situer l'ambition.",
    ],
})
