# -*- coding: utf-8 -*-
"""Leçons complémentaires issues du dépouillement des pages 86 à 135.

Quatre points figuraient dans le livre et manquaient au programme :
les particules modales (ch. 7), les formules d'aide et d'avertissement
(ch. 8), les degrés d'appréciation (ch. 9) et l'art de trancher dans un
débat (ch. 11). Le contenu est rédigé ici, en original.
"""

def _base(cle, ordre, minutes, titre_de, titre_fr, objectifs, intro, explication,
          comparaison_fr, erreurs, exceptions, vocabulaire, familles, synonymes,
          antonymes, expressions, dialogue, resume, essentiel, exemples):
    return {
        "cle": cle, "ordre": ordre, "minutes": minutes,
        "titre_de": titre_de, "titre_fr": titre_fr, "objectifs": objectifs,
        "intro": intro, "explication": explication,
        "comparaison_fr": comparaison_fr, "erreurs": erreurs,
        "exceptions": exceptions, "vocabulaire": vocabulaire,
        "familles": familles, "synonymes": synonymes, "antonymes": antonymes,
        "expressions": expressions, "dialogue": dialogue, "resume": resume,
        "essentiel": essentiel, "exemples": exemples,
    }


MODALPARTIKELN = _base(
    "m07-l04", 4, 30,
    "Modalpartikeln: aber, denn, ja, mal, wohl",
    "Les particules modales : ce que l'allemand dit sans le dire",
    ["Reconnaître les cinq particules les plus fréquentes.",
     "Comprendre ce qu'elles ajoutent : étonnement, insistance, adoucissement.",
     "Les employer à la bonne place, jamais en tête de phrase.",
     "Éviter de les traduire mot à mot, source de contresens."],
    ("Une **particule modale** ne change pas le contenu d'une phrase : elle "
     "change ce que le locuteur **ressent** et ce qu'il attend de l'autre. "
     "*Komm mal her!* et *Komm her!* décrivent le même geste, mais la première "
     "version est plus douce, presque amicale. Ces mots sont partout à l'oral "
     "B1, et nulle part dans les dictionnaires sous leur vrai sens."),
    [
     {"titre": "1. À quoi sert une particule modale",
      "texte": ("Elle exprime l'**attitude du locuteur** face à ce qu'il dit : "
                "surprise, évidence, atténuation, reproche. Elle ne porte "
                "aucun accent et reste **dans le champ du verbe**, jamais en "
                "position 1. Si on la supprime, la phrase reste grammaticale ; "
                "elle perd seulement sa couleur.")},
     {"titre": "2. denn — l'intérêt réel",
      "texte": ("Dans une **question**, *denn* marque la curiosité, l'envie de "
                "savoir : *Wo warst du **denn** gestern?* « Où étais-tu donc "
                "hier ? » Ne pas confondre avec la conjonction *denn* (« car ») "
                "qui, elle, est en position 1 et introduit une explication.")},
     {"titre": "3. ja — l'évidence et l'étonnement",
      "texte": ("*ja* signale que l'information est **déjà connue** ou évidente : "
                "*Du weißt **ja**, dass ich früh gehen muss.* Mais dans "
                "*Du bist **ja** schon da!*, la même particule exprime la "
                "**surprise**. Le contexte décide : insignifiance admise, ou "
                "étonnement.")},
     {"titre": "4. mal — l'adoucisseur",
      "texte": ("*mal* ôte le poids d'une demande. *Kannst du **mal** schauen?* "
                "n'est pas « regarde une fois » mais « tu peux jeter un œil ? » "
                "C'est la particule la plus employée à l'oral : elle transforme "
                "un ordre en requête.")},
     {"titre": "5. aber et wohl — la surprise et la conjecture",
      "texte": ("*aber* en milieu de phrase marque l'**étonnement** : *Du bist "
                "**aber** früh dran!* « Tu es sacrément en avance ! » *wohl* "
                "exprime la **supposition** : *Das ist **wohl** ein Irrtum.* "
                "« C'est sans doute une erreur. » Attention : *wohl* n'a rien "
                "à voir avec *wohl* (« bien-être ») de *sich wohl fühlen*.")},
    ],
    ("Le français dispose de mots équivalents — « donc », « bien », « un peu », "
     "« sans doute » — mais ils ne se placent pas de la même façon. L'allemand "
     "glisse la particule après le verbe conjugué : *Du bist ja heute müde* ; le "
     "français dirait « tu es fatigué aujourd'hui, d'ailleurs ». Souvent, mieux "
     "vaut d'ailleurs ne pas traduire du tout : la particule disparaît et "
     "l'intonation porte le sens."),
    [
     {"faux": "Ich trinke ja keinen Kaffee, denn ich schlafe schlecht.",
      "juste": "Ich trinke ja keinen Kaffee — ich schlafe davon schlecht.",
      "pourquoi": ("*denn* comme conjonction demande une position 1. Deux "
                   "*denn* dans la même phrase, l'un après l'autre, brouillent "
                   "le message.")},
     {"faux": "Mal ich gehe ein bisschen spazieren.",
      "juste": "Ich gehe mal ein bisschen spazieren.",
      "pourquoi": ("La particule ne peut pas ouvrir la phrase : elle reste "
                   "**après le verbe conjugué**.")},
     {"faux": "Du bist aber müde — non, ici *aber* veut dire « mais ».",
      "juste": "Du bist aber müde. = Tu es vraiment fatigué.",
      "pourquoi": ("En milieu de phrase, *aber* n'est pas la conjonction mais, "
                   "c'est la particule d'étonnement.")},
     {"faux": "Das ist wohl wahr — *wohl* = « bien ».",
      "juste": "Das ist wohl wahr. = C'est sans doute vrai.",
      "pourquoi": ("La particule *wohl* exprime la conjecture ; « bien » se "
                   "dit *gut* ou *schön*.")},
    ],
    ["**denn** reste invariable et ne se sépare jamais du verbe : *Wo denn?*",
     "**ja** peut se combiner avec **doch** : *Das ist ja doch nicht so schwer.*",
     "**mal** apparaît aussi dans *nicht mal* (pas même) : *Er hat **nicht "
     "mal** angerufen.* Ici, mal n'est plus une particule mais un adverbe.",
     "À l'écrit soutenu, les particules disparaissent presque entièrement : "
     "elles appartiennent à la langue orale et aux dialogues."],
    [["denn", "", "donc (curiosité)", "Was machst du denn?", "Qu'est-ce que tu fais donc ?"],
     ["ja", "", "bien, tu sais", "Das ist ja schön!", "C'est bien beau !"],
     ["mal", "", "un peu (adoucit)", "Komm mal her.", "Viens un peu ici."],
     ["aber", "", "mais (étonnement)", "Du bist aber früh!", "Tu es drôlement en avance !"],
     ["wohl", "", "sans doute", "Er ist wohl krank.", "Il est sans doute malade."],
     ["doch", "", "si, pourtant", "Das ist doch klar.", "C'est pourtant clair."],
     ["eigentlich", "", "en fait, au fond", "Was willst du eigentlich?", "Que veux-tu au fond ?"],
     ["halt", "", "ben, quoi", "Das ist halt so.", "C'est comme ça, voilà."],
     ["überhaupt", "", "d'ailleurs, du tout", "Ist das überhaupt möglich?", "Est-ce seulement possible ?"],
     ["ruhig", "", "volontiers", "Du kannst ruhig mitkommen.", "Tu peux venir, si tu veux."],
     ["schon", "", "déjà, certes", "Das wird schon klappen.", "Ça va s'arranger."],
     ["bloß", "", "surtout (mise en garde)", "Mach das bloß nicht!", "Ne fais surtout pas ça !"],
     ["der Ton", "-ö+e", "le ton", "Achte auf den Ton.", "Fais attention au ton."],
     ["die Nuance", "-n", "la nuance", "Eine kleine Nuance.", "Une petite nuance."],
     ["wirken", "", "faire effet, sembler", "Das wirkt freundlich.", "Cela paraît aimable."]],
    [{"titre": "doch — l'insistance",
      "liste": [("doch", "si, pourtant"), ("dennoch", "néanmoins"),
                ("trotzdem", "malgré tout"), ("obwohl", "bien que")]},
     {"titre": "wohl — l'incertitude",
      "liste": [("wohl", "sans doute"), ("vielleicht", "peut-être"),
                ("wahrscheinlich", "probablement"), ("sicher", "sûrement")]}],
    [("ja", "doch", "évidence / insistance"),
     ("mal", "einmal", "adoucir — einmal est la forme pleine"),
     ("wohl", "vermutlich", "sans doute")],
    [("ja", "nein", "oui / non"),
     ("wohl", "sicher", "sans doute / sûrement"),
     ("ruhig", "aufgeregt", "calmement / avec agitation")],
    [["Was ist denn los?", "Qu'est-ce qui se passe donc ?", "denn dans une question."],
     ["Das ist ja interessant!", "C'est bien intéressant !", "ja d'étonnement."],
     ["Kannst du mir mal helfen?", "Tu peux m'aider un instant ?", "mal adoucit la demande."],
     ["Du bist aber pünktlich!", "Tu es drôlement ponctuel !", "aber d'étonnement."],
     ["Das ist wohl nicht dein Ernst.", "Ce n'est sans doute pas sérieux.", "wohl de conjecture."]],
    {"titre": "Im Büro am Morgen",
     "presentation": ("Quatre particules modales en situation réelle : "
                      "observez ce qu'elles changent au ton."),
     "de": [
       "Hery: Du bist ja schon da!",
       "Naina: Ja, ich konnte nicht schlafen. Und du?",
       "Hery: Ich bin wohl etwas zu spät. Ist der Chef denn schon hier?",
       "Naina: Nein, noch nicht. Kannst du mal nachsehen?",
       "Hery: Klar. — Übrigens, das ist ja ein neuer Computer!",
       "Naina: Ja, aber er funktioniert nicht richtig. Kannst du dir das mal ansehen?",
       "Hery: Das ist wohl ein Softwareproblem. Ich schaue gleich mal.",
       "Naina: Danke dir. Du bist aber nett heute!",
     ],
     "fr": [
       "Hery : Tu es déjà là !",
       "Naina : Oui, je n'arrivais pas à dormir. Et toi ?",
       "Hery : Je suis sans doute un peu en retard. Le chef est donc déjà là ?",
       "Naina : Non, pas encore. Tu peux jeter un œil ?",
       "Hery : Bien sûr. — Au fait, c'est un nouvel ordinateur, dis donc !",
       "Naina : Oui, mais il ne fonctionne pas correctement. Tu peux y regarder un instant ?",
       "Hery : C'est sans doute un problème de logiciel. Je regarde tout de suite.",
       "Naina : Merci. Tu es bien aimable aujourd'hui !",
     ]},
    ("Les particules modales ne changent pas l'information, elles changent la "
     "relation. *denn* = curiosité, *ja* = évidence ou surprise, *mal* = "
     "adoucissement, *aber* = étonnement, *wohl* = supposition. Elles se "
     "placent après le verbe conjugué et disparaissent à l'écrit soutenu."),
    ["denn dans une question = curiosité ; denn en tête = « car ».",
     "ja = évidence (« tu sais bien ») ou surprise.",
     "mal adoucit une demande.",
     "aber en milieu de phrase = étonnement, pas opposition.",
     "wohl = sans doute ; à ne pas confondre avec sich wohl fühlen.",
     "Jamais de particule en position 1."],
    [
     {"de": "Du bist ja schon fertig!",
      "mot_a_mot": "tu es bien déjà prêt",
      "fr": "Tu es déjà prêt, dis donc !",
      "cas": [["Du", "nominatif", "sujet de bist"]],
      "note": "ja n'ajoute aucune information : il marque la surprise du locuteur."},
     {"de": "Kannst du mir mal kurz helfen?",
      "mot_a_mot": "peux tu à moi une fois brièvement aider",
      "fr": "Tu peux m'aider un instant ?",
      "cas": [["mir", "datif", "helfen + datif de la personne aidée"]],
      "note": "Sans mal, la phrase devient un ordre. Avec mal, c'est une demande."},
     {"de": "Das ist wohl ein Missverständnis.",
      "mot_a_mot": "c'est sans doute un malentendu",
      "fr": "C'est sans doute un malentendu.",
      "cas": [["ein Missverständnis", "nominatif", "attribut du sujet ; das Missverständnis"]],
      "note": "wohl atténue l'affirmation : on n'ose pas dire « c'est un malentendu », on le suppose."},
     {"de": "Wo hast du denn das gelernt?",
      "mot_a_mot": "où as tu donc cela appris",
      "fr": "Où as-tu donc appris cela ?",
      "cas": [["das", "accusatif", "COD de gelernt"],
              ["du", "nominatif", "sujet de hast"]],
      "note": "denn transforme une question d'information en question d'intérêt : on veut vraiment savoir."},
    ])


HILFE = _base(
    "m08-l05", 5, 28,
    "Hilfe anbieten, annehmen, ablehnen – und warnen",
    "Proposer, accepter, refuser de l'aide — et avertir",
    ["Proposer son aide avec trois niveaux de politesse.",
     "Accepter ou refuser sans blesser.",
     "Avertir et déconseiller avec la force voulue.",
     "Restituer les idées d'un texte lu."],
    ("Ces formules reviennent à l'examen et dans la vie quotidienne : proposer "
     "son aide, la refuser poliment, mettre en garde. Le principe est constant : "
     "plus la formule est **longue et indirecte**, plus elle est polie. Une "
     "phrase sèche n'est pas impolie par ses mots, mais par sa brièveté."),
    [
     {"titre": "1. Proposer son aide",
      "texte": ("Trois degrés : *Brauchen Sie Hilfe?* (neutre) · *Kann ich "
                "Ihnen helfen?* (courant) · *Darf ich Ihnen behilflich sein?* "
                "(soutenu). La forme avec **brauchen + nur + zu** est la plus "
                "élégante : *Sie brauchen nur zu rufen.* « Vous n'avez qu'à "
                "appeler. »")},
     {"titre": "2. Accepter",
      "texte": ("*Ja, das wäre sehr nett.* · *Gern, vielen Dank.* · *Danke, das "
                "wäre toll.* L'allemand accepte franchement : une acceptation "
                "trop modeste (*ach nein, nicht nötig*) est comprise comme un "
                "refus.")},
     {"titre": "3. Refuser — la règle d'or",
      "texte": ("Un refus commence toujours par un **remerciement**, puis une "
                "raison, puis une ouverture : *Danke, das ist wirklich nett von "
                "Ihnen, aber ich schaffe es allein.* Refuser sans remercier "
                "passe pour de l'ingratitude, même entre collègues.")},
     {"titre": "4. Avertir : trois forces",
      "texte": ("**Conseil** : *Du solltest nicht so viel arbeiten.* "
                "**Mise en garde** : *Ich muss dich warnen: …* **Danger "
                "immédiat** : *Sei vorsichtig!* / *Pass auf!* La différence "
                "n'est pas la politesse mais l'**urgence** : on tutoie un "
                "proche pour le danger, on vouvoie pour un conseil formel.")},
     {"titre": "5. Restituer un texte lu",
      "texte": ("*Im Text geht es um …* (le sujet) · *Die wichtigsten Themen "
                "sind …* (l'essentiel) · *Außerdem steht im Text, dass …* "
                "(l'ajout) · *Besonders interessant ist der Punkt …* (le "
                "choix). Ces quatre formules suffisent à résumer n'importe quel "
                "article au niveau B1.")},
    ],
    ("Le français refuse souvent par précaution oratoire — « oh non, ne vous "
     "dérangez pas » — et l'Allemand comprend un refus. En allemand, si l'on "
     "veut accepter, il faut le dire clairement : *Ja, gern.* La politesse "
     "allemande consiste à être **précis**, pas à être vague."),
    [
     {"faux": "Nein, nein, nicht nötig. (pour accepter poliment)",
      "juste": "Ja, gern, vielen Dank!",
      "pourquoi": "L'allemand interprète « nicht nötig » comme un refus ferme."},
     {"faux": "Ich will nicht so viel arbeiten. (comme conseil)",
      "juste": "Du solltest nicht so viel arbeiten.",
      "pourquoi": "Le conseil s'adresse à l'autre : solltest, pas wollen."},
     {"faux": "Sie brauchen nicht zu rufen. (pour dire « vous n'avez qu'à appeler »)",
      "juste": "Sie brauchen nur zu rufen.",
      "pourquoi": ("*nicht* supprime l'invitation ; *nur* la rend aimable. Une "
                   "seule lettre change le sens du tout au tout.")},
     {"faux": "Im Text geht es über ein Museum.",
      "juste": "Im Text geht es um ein Museum.",
      "pourquoi": "La locution figée est es geht um + accusatif."},
    ],
    ["**Darf ich Ihnen behilflich sein?** appartient à la langue du commerce : "
     "ne l'emploie pas entre amis.",
     "À l'impératif d'avertissement, le tutoiement est obligatoire : *Sei "
     "vorsichtig*, jamais *Seien Sie vorsichtig* pour un danger immédiat "
     "partagé — sauf registre formel.",
     "*Ich kann Ihnen nur dringend raten, …* est la formule la plus forte avant "
     "la menace : elle annonce un conseil qu'on ignore à ses risques."],
    [["die Hilfe", "-n", "l'aide", "Brauchen Sie Hilfe?", "Vous avez besoin d'aide ?"],
     ["helfen", "half, hat geholfen", "aider", "Kann ich Ihnen helfen?", "Puis-je vous aider ?"],
     ["annehmen", "nahm an, hat angenommen", "accepter", "Gern nehme ich das an.", "J'accepte volontiers."],
     ["ablehnen", "lehnte ab, hat abgelehnt", "refuser", "Er hat das Angebot abgelehnt.", "Il a refusé l'offre."],
     ["warnen vor", "", "avertir de", "Ich warne dich vor diesem Vertrag.", "Je t'avertis au sujet de ce contrat."],
     ["raten", "riet, hat geraten", "conseiller", "Ich rate dir zu warten.", "Je te conseille d'attendre."],
     ["dringend", "", "urgent, instamment", "Ich rate dir dringend ab.", "Je te le déconseille vivement."],
     ["vorsichtig", "", "prudent", "Sei vorsichtig!", "Sois prudent !"],
     ["die Gefahr", "-en", "le danger", "Es besteht keine Gefahr.", "Il n'y a pas de danger."],
     ["der Rat", "-ä+e", "le conseil", "Ein guter Rat.", "Un bon conseil."],
     ["behilflich", "", "utile, serviable", "Darf ich behilflich sein?", "Puis-je vous être utile ?"],
     ["schaffen", "schaffte, hat geschafft", "y arriver", "Ich schaffe es allein.", "J'y arrive seul."],
     ["die Mühe", "-n", "la peine, l'effort", "Machen Sie sich keine Mühe.", "Ne vous donnez pas cette peine."],
     ["nötig", "", "nécessaire", "Das ist nicht nötig.", "Ce n'est pas nécessaire."],
     ["der Hinweis", "-e", "l'indication, le signalement", "Danke für den Hinweis.", "Merci pour l'indication."]],
    [{"titre": "helfen — aider",
      "liste": [("helfen", "aider"), ("die Hilfe", "l'aide"),
                ("der Helfer", "l'aidant"), ("hilflos", "sans défense")]},
     {"titre": "warnen — avertir",
      "liste": [("warnen", "avertir"), ("die Warnung", "l'avertissement"),
                ("das Warnsignal", "le signal d'alarme"), ("gewarnt", "averti")]}],
    [("die Hilfe", "die Unterstützung", "l'aide / le soutien"),
     ("raten", "empfehlen", "conseiller"),
     ("warnen", "aufmerksam machen", "avertir / attirer l'attention")],
    [("annehmen", "ablehnen", "accepter / refuser"),
     ("vorsichtig", "leichtsinnig", "prudent / imprudent"),
     ("helfen", "hindern", "aider / empêcher")],
    [["Brauchen Sie noch Hilfe?", "Vous avez encore besoin d'aide ?", "Proposition neutre."],
     ["Gern, vielen Dank.", "Volontiers, merci beaucoup.", "Acceptation franche."],
     ["Das ist wirklich nett von Ihnen, aber …", "C'est vraiment aimable de votre part, mais …", "Refus poli."],
     ["Ich kann Ihnen nur dringend raten, …", "Je ne peux que vous conseiller vivement de …", "Mise en garde forte."],
     ["Im Text geht es um …", "Le texte porte sur …", "Restitution du sujet."]],
    {"titre": "Hilfe im Alltag",
     "presentation": ("Une voisine propose son aide, une autre la refuse "
                      "poliment, puis on avertit d'un danger."),
     "de": [
       "Frau Ott: Guten Tag, brauchen Sie Hilfe mit den Kisten?",
       "Hery: Das ist wirklich nett von Ihnen, aber ich schaffe es allein.",
       "Frau Ott: Sie brauchen nur zu rufen, wenn es zu schwer wird.",
       "Hery: Danke, das mache ich gern. — Übrigens, Ihr Sohn trägt das Regal ganz allein.",
       "Frau Ott: Ich muss ihn warnen: Das ist zu schwer für ihn.",
       "Hery: Ja, seien Sie vorsichtig. Es könnte kippen.",
       "Frau Ott: Danke für den Hinweis. Ich rate ihm, eine zweite Person zu holen.",
       "Hery: Wenn Sie möchten, helfe ich ihm gleich.",
     ],
     "fr": [
       "Mme Ott : Bonjour, vous avez besoin d'aide avec les cartons ?",
       "Hery : C'est vraiment aimable de votre part, mais j'y arrive seul.",
       "Mme Ott : Vous n'avez qu'à appeler si c'est trop lourd.",
       "Hery : Merci, je le ferai volontiers. — Au fait, votre fils porte l'étagère tout seul.",
       "Mme Ott : Je dois l'avertir : c'est trop lourd pour lui.",
       "Hery : Oui, soyez prudente. Cela pourrait basculer.",
       "Mme Ott : Merci pour l'indication. Je lui conseille de prendre une seconde personne.",
       "Hery : Si vous voulez, je l'aide tout de suite.",
     ]},
    ("Proposer trois degrés, accepter franchement (Ja, gern), refuser en "
     "remerciant puis en expliquant. Avertir selon l'urgence : solltest pour "
     "un conseil, Ich muss Sie warnen pour une mise en garde, Sei vorsichtig "
     "pour un danger immédiat."),
    ["Brauchen Sie Hilfe? / Kann ich Ihnen helfen? / Darf ich behilflich sein?",
     "Ja, gern, vielen Dank — l'acceptation se dit clairement.",
     "Refus : remerciement + raison + ouverture.",
     "Sie brauchen nur zu rufen = vous n'avez qu'à appeler.",
     "Sei vorsichtig ! pour un danger ; Du solltest … pour un conseil."],
    [
     {"de": "Brauchen Sie Hilfe? Sie brauchen nur zu rufen.",
      "mot_a_mot": "avez vous besoin d'aide ? vous avez besoin seulement à appeler",
      "fr": "Vous avez besoin d'aide ? Vous n'avez qu'à appeler.",
      "cas": [["Hilfe", "accusatif", "COD de brauchen, sans article"],
              ["Sie", "nominatif", "sujet"]],
      "note": "brauchen + nur + zu + infinitif : la formule polie la plus utile de cette leçon."},
     {"de": "Das ist wirklich nett von Ihnen, aber ich schaffe es allein.",
      "mot_a_mot": "c'est vraiment gentil de vous, mais je réussis le seul",
      "fr": "C'est vraiment aimable de votre part, mais j'y arrive seul.",
      "cas": [["von Ihnen", "datif", "von + datif, origine du geste"],
              ["es", "accusatif", "COD de schaffen"]],
      "note": "Le refus se construit : remerciement (nett), conjonction (aber), solution (ich schaffe es)."},
     {"de": "Ich muss Sie warnen: Der Weg ist gefährlich.",
      "mot_a_mot": "je dois vous avertir: le chemin est dangereux",
      "fr": "Je dois vous avertir : le chemin est dangereux.",
      "cas": [["Sie", "accusatif", "COD de warnen"],
              ["Der Weg", "nominatif", "sujet de ist"]],
      "note": "warnen est transitif direct (accusatif), contrairement au français « avertir de »."},
     {"de": "Ich rate dir dringend, einen Arzt zu rufen.",
      "mot_a_mot": "je conseille à toi instamment, un médecin à appeler",
      "fr": "Je te conseille vivement d'appeler un médecin.",
      "cas": [["dir", "datif", "raten + datif de la personne"],
              ["einen Arzt", "accusatif", "COD de rufen ; der Arzt → einen"]],
      "note": "raten demande le datif pour la personne et zu + infinitif pour l'action conseillée."},
    ])


GRAD = _base(
    "m09-l04", 4, 28,
    "Gefallen und abstufen: total, ziemlich, eher",
    "Dire ce qu'on aime, et à quel degré",
    ["Employer gefallen correctement (la chose est sujet, la personne au datif).",
     "Graduer un jugement avec les particules de degré.",
     "Relativiser une opinion sans la retirer.",
     "Éviter le calque du français « j'aime »."],
    ("En allemand, dire ce qu'on aime change la structure de la phrase : ce n'est "
     "pas moi qui aime, c'est **la chose qui me plaît**. *Das Bild gefällt mir.* "
     "Le sujet est l'objet aimé, la personne passe au datif. C'est le piège "
     "numéro un des francophones, et il se double d'un second : graduer ce "
     "jugement avec *total*, *ziemlich*, *eher*."),
    [
     {"titre": "1. gefallen : l'inversion obligatoire",
      "texte": ("*Das Bild gefällt **mir**.* Le tableau = sujet (nominatif) ; "
                "*mir* = datif. Le français fait l'inverse : « j'aime le "
                "tableau », où « je » est sujet. D'où la faute classique : "
                "*Ich gefalle das Bild*. On retient la formule : **la chose + "
                "gefallen + personne au datif**.")},
     {"titre": "2. Les degrés : du plus fort au plus tiède",
      "texte": ("*total* / *wirklich* / *besonders* — avis fort · *ziemlich* — "
                "assez fort · *relativ* / *eher* — plutôt · *eigentlich nicht* — "
                "en fait non. Ces mots se placent **devant** l'adjectif ou "
                "l'adverbe : *Das Bild gefällt mir **total** gut.*")},
     {"titre": "3. Relativiser plutôt que contredire",
      "texte": ("*Es war **ziemlich** gut* laisse une réserve ; *es war **ganz** "
                "gut* la retire. En conversation, *eher* et *relativ* "
                "permettent de nuancer sans offenser : *Ich finde das **eher** "
                "langweilig.* C'est plus diplomatique que *Das ist langweilig.*")},
     {"titre": "4. Les autres verbes d'appréciation",
      "texte": ("*mögen* (aimer bien, COD à l'accusatif : *Ich mag das Bild*) · "
                "*gefallen* (plaire, datif) · *interessieren* (*Das interessiert "
                "mich*) · *ansprechen* (*Das spricht mich an*) · *begeistern* "
                "(*Das begeistert mich*). Chacun a sa construction : les "
                "apprendre par paires verbe + complément.")},
    ],
    ("Le français emploie « j'aime » pour tout : les gens, les choses, les "
     "activités. L'allemand distingue : *Ich mag* + accusatif (goût personnel), "
     "*gefallen* + datif (effet produit), *gern* + verbe (plaisir à faire). "
     "*Ich mag das Bild* et *Das Bild gefällt mir* ne disent pas tout à fait la "
     "même chose : le premier est un goût, le second un jugement."),
    [
     {"faux": "Ich gefalle das Bild sehr.",
      "juste": "Das Bild gefällt mir sehr.",
      "pourquoi": ("Le sujet de gefallen est la chose aimée ; la personne est au "
                   "datif. *Ich gefalle* voudrait dire « je plais ».")},
     {"faux": "Das Bild gefällt mich.",
      "juste": "Das Bild gefällt mir.",
      "pourquoi": "gefallen exige le datif : mir, pas mich."},
     {"faux": "Ich mag sehr das Bild.",
      "juste": "Ich mag das Bild sehr.",
      "pourquoi": ("En allemand, le complément se place avant l'adverbe de "
                   "degré : das Bild sehr, pas *sehr das Bild*.")},
     {"faux": "Das Museum war sehr langweilig — non, ici sehr affaiblit.",
      "juste": "Das Museum war ziemlich langweilig.",
      "pourquoi": ("*sehr langweilig* est parfaitement correct : c'est *ziemlich* "
                   "qui atténue. Ne pas confondre les deux sens.")},
    ],
    ["**gefallen** ne s'emploie presque jamais au subjonctif II ; pour adoucir, "
     "on ajoute *eigentlich*, *relativ*.",
     "**mögen** au subjonctif II (*ich möchte*) ne signifie plus « aimer » mais "
     "« vouloir » : *Ich möchte einen Kaffee.*",
     "**gern** se place après le verbe conjugué : *Ich trinke gern Tee* ; "
     "*lieber* (préférence) et *am liebsten* (préférence absolue) suivent la "
     "même place."],
    [["gefallen", "gefiel, hat gefallen", "plaire", "Das Bild gefällt mir.", "Le tableau me plaît."],
     ["mögen", "mochte, hat gemocht", "aimer bien", "Ich mag das Bild.", "J'aime bien le tableau."],
     ["ansprechen", "sprach an, hat angesprochen", "plaire, toucher", "Das spricht mich an.", "Cela me touche."],
     ["begeistern", "", "enthousiasmer", "Das begeistert mich.", "Cela m'enthousiasme."],
     ["total", "", "totalement", "Das gefällt mir total.", "Cela me plaît totalement."],
     ["ziemlich", "", "assez", "Es war ziemlich gut.", "C'était assez bien."],
     ["eher", "", "plutôt", "Ich finde es eher langweilig.", "Je trouve cela plutôt ennuyeux."],
     ["eigentlich", "", "en fait", "Eigentlich nicht.", "En fait non."],
     ["relativ", "", "relativement", "Ich bin relativ begeistert.", "Je suis relativement enthousiaste."],
     ["besonders", "", "particulièrement", "Das finde ich besonders gut.", "Je trouve cela particulièrement bien."],
     ["die Ausstellung", "-en", "l'exposition", "Die Ausstellung war gut.", "L'exposition était bien."],
     ["der Geschmack", "-ä+e", "le goût", "Das ist Geschmackssache.", "C'est une question de goût."],
     ["hässlich", "", "laid", "Das finde ich hässlich.", "Je trouve cela laid."],
     ["witzig", "", "drôle", "Ich finde es witzig.", "Je trouve cela drôle."],
     ["durch einander", "", "en désordre", "Es war ziemlich durcheinander.", "C'était assez confus."]],
    [{"titre": "gefallen — plaire",
      "liste": [("gefallen", "plaire"), ("die Gefälligkeit", "le service rendu"),
                ("gefälligst", "s'il te plaît (sec)"), ("das Gefallen", "le plaisir rendu")]},
     {"titre": "der Geschmack — le goût",
      "liste": [("der Geschmack", "le goût"), ("schmecken", "avoir du goût"),
                ("geschmackvoll", "de bon goût"), ("geschmacklos", "sans goût")]}],
    [("gefallen", "zusagen", "plaire / convenir"),
     ("gut finden", "gefallen", "trouver bien / plaire"),
     ("ziemlich", "recht", "assez")],
    [("gefallen", "missfallen", "plaire / déplaire"),
     ("begeistert", "enttäuscht", "enthousiaste / déçu"),
     ("gut", "schlecht", "bien / mal")],
    [["Das gefällt mir total gut.", "Cela me plaît totalement.", "Degré le plus fort."],
     ["Ich finde das eher langweilig.", "Je trouve cela plutôt ennuyeux.", "Nuance polie."],
     ["Mich spricht es eigentlich nicht an.", "Cela ne me touche pas vraiment.", "Refus doux."],
     ["Geschmackssache.", "Question de goût.", "Formule de clôture d'un désaccord."],
     ["Ich bin relativ begeistert.", "Je suis relativement enthousiaste.", "Réserve exprimée."]],
    {"titre": "Nach der Ausstellung",
     "presentation": ("Deux visiteurs comparent leurs impressions : un avis fort, "
                      "un avis nuancé, un désaccord sans conflit."),
     "de": [
       "Fara: Wie hat dir die Ausstellung gefallen?",
       "Tobias: Das erste Bild gefällt mir total gut. Und dir?",
       "Fara: Ehrlich gesagt finde ich es eher langweilig.",
       "Tobias: Wirklich? Mich spricht die Farbe sehr an.",
       "Fara: Die Farbe ist schön, aber das Motiv interessiert mich nicht.",
       "Tobias: Das ist wohl Geschmackssache.",
       "Fara: Die Fotos im zweiten Raum finde ich allerdings ziemlich gut.",
       "Tobias: Dann sind wir uns ja doch einig — teilweise.",
     ],
     "fr": [
       "Fara : Comment as-tu trouvé l'exposition ?",
       "Tobias : Le premier tableau me plaît totalement. Et toi ?",
       "Fara : Franchement, je le trouve plutôt ennuyeux.",
       "Tobias : Vraiment ? Moi, la couleur me touche beaucoup.",
       "Fara : La couleur est belle, mais le motif ne m'intéresse pas.",
       "Tobias : C'est sans doute une question de goût.",
       "Fara : Les photos de la seconde salle, en revanche, je les trouve assez bonnes.",
       "Tobias : Alors nous sommes d'accord — en partie.",
     ]},
    ("gefallen se construit à l'envers du français : la chose est sujet, la "
     "personne au datif. Le degré se place devant l'adjectif (total, ziemlich, "
     "eher). Nuancer par eher ou relativ évite le conflit ; zu binaire "
     "catégorie.» Geschmackssache clôt un désaccord."),
    ["Das Bild gefällt mir — jamais *Ich gefalle das Bild*.",
     "Degrés : total / wirklich / besonders > ziemlich > relativ / eher > eigentlich nicht.",
     "mögen + accusatif : Ich mag das Bild.",
     "Nuancer, c'est être poli : eher langweilig plutôt que langweilig.",
     "Geschmackssache = question de goût, formule de désaccord apaisé."],
    [
     {"de": "Das Bild gefällt mir total gut.",
      "mot_a_mot": "le tableau plaît à moi totalement bien",
      "fr": "Ce tableau me plaît énormément.",
      "cas": [["Das Bild", "nominatif", "sujet de gefallen — c'est la chose qui plaît"],
              ["mir", "datif", "gefallen + datif de la personne à qui la chose plaît"]],
      "note": "Le sujet est le tableau, pas moi : c'est l'inverse de « j'aime le tableau »."},
     {"de": "Mich interessiert die Farbe, aber das Motiv spricht mich nicht an.",
      "mot_a_mot": "moi intéresse la couleur, mais le motif parle moi pas à",
      "fr": "La couleur m'intéresse, mais le motif ne me touche pas.",
      "cas": [["Mich", "accusatif", "COD de interessieren, placé en tête pour l'insistance"],
              ["die Farbe", "nominatif", "sujet de interessiert"],
              ["mich", "accusatif", "COD de ansprechen"]],
      "note": "interessieren et ansprechen prennent l'accusatif, contrairement à gefallen qui prend le datif."},
     {"de": "Ich finde die Ausstellung eher langweilig als spannend.",
      "mot_a_mot": "je trouve l'exposition plutôt ennuyeuse que passionnante",
      "fr": "Je trouve l'exposition plutôt ennuyeuse que passionnante.",
      "cas": [["die Ausstellung", "accusatif", "COD de finden"],
              ["eher … als", "—", "comparaison de préférence, invariable"]],
      "note": "eher … als permet de comparer deux jugements sans en rejeter un totalement."},
     {"de": "Geschmackssache: Mir gefällt es, ihm nicht.",
      "mot_a_mot": "question de goût: à moi plaît il, à lui pas",
      "fr": "Question de goût : il me plaît, à lui non.",
      "cas": [["Mir", "datif", "gefallen + datif"],
              ["ihm", "datif", "second destinataire du jugement"]],
      "note": "Le pronom au datif suffit à exprimer le désaccord : pas besoin de répéter gefällt."},
    ])


VERMITTELN = _base(
    "m11-l05", 5, 30,
    "In einer Diskussion vermitteln",
    "Trancher dans un débat",
    ["Recueillir les positions sans prendre parti trop vite.",
     "Reformuler l'argument de l'autre.",
     "Proposer un compromis et le faire accepter.",
     "Clore un débat en résumant les points d'accord."],
    ("Dans une discussion B1 — et dans la vie d'une colocation, d'une réunion, "
     "d'une famille — savoir **trancher** est une compétence à part entière. "
     "Elle ne consiste pas à avoir raison, mais à faire apparaître ce que les "
     "deux camps ont déjà en commun. C'est l'exercice 10 du livre (p. 131) : "
     "quatre personnes, un budget, et une seule décision."),
    [
     {"titre": "1. Écouter avant de trancher",
      "texte": ("Reprendre la position de l'autre avant de répondre : *Wenn ich "
                "Sie richtig verstehe, geht es Ihnen vor allem um …* Cette "
                "reformulation fait deux choses : elle prouve l'écoute et elle "
                "oblige l'autre à préciser. C'est le geste le plus efficace "
                "d'une médiation.")},
     {"titre": "2. Reconnaître ce qui est juste",
      "texte": ("*Da haben Sie recht.* · *Das sehe ich auch so.* · *Das ist ein "
                "wichtiger Punkt.* Reconnaître un point n'est pas capituler : "
                "c'est ce qui autorise le désaccord ensuite. Sans concession, "
                "l'objection suivante paraît agressive.")},
     {"titre": "3. Dire ce qui manque",
      "texte": ("*Was noch fehlt, ist …* · *Sie vergessen aber, dass …* · *Das "
                "ist nur ein Aspekt.* Ces formules ajoutent sans nier. Éviter : "
                "*Das ist falsch* — qui attaque la personne autant que l'idée.")},
     {"titre": "4. Proposer un compromis",
      "texte": ("*Ich würde vorschlagen, dass wir …* · *Wie wäre es, wenn wir "
                "zuerst … und danach …?* · *Könnten wir uns darauf einigen, "
                "dass …?* Le compromis doit être **concret** : qui fait quoi, "
                "quand, avec quel budget.")},
     {"titre": "5. Clore la discussion",
      "texte": ("*Wir haben uns darauf geeinigt, dass …* · *Halten wir fest: …* "
                "· *Dann machen wir es so.* Une discussion sans conclusion "
                "recommence la semaine suivante. Résumer à voix haute ce qui a "
                "été décidé, et le noter.")},
    ],
    ("Le débat français valorise la joute : on avance une thèse, on la défend. "
     "Le débat allemand valorise la **structure** : on reformule, on numérote, "
     "on conclut. Une intervention sans *erstens / zweitens* ni conclusion est "
     "perçue comme confuse, même si les idées sont bonnes."),
    [
     {"faux": "Das ist falsch. (pour contredire)",
      "juste": "Das sehe ich anders, und zwar aus folgendem Grund: …",
      "pourquoi": ("*Das ist falsch* attaque la personne ; la formule longue "
                   "attaque l'idée et laisse la place à la discussion.")},
     {"faux": "Je laisse l'autre finir puis je donne mon avis sans le citer.",
      "juste": "Je reformule d'abord : Wenn ich Sie richtig verstehe, …",
      "pourquoi": "Sans reformulation, l'autre répète son argument : le débat tourne en rond."},
     {"faux": "On conclut par « on verra ».",
      "juste": "Wir haben uns darauf geeinigt, dass …",
      "pourquoi": ("Sans décision nommée, rien n'est décidé : le débat "
                   "recommencera à l'identique.")},
     {"faux": "Je propose un compromis vague : « trouvons un équilibre ».",
      "juste": "Ich schlage vor, dass wir 60 Prozent für A und 40 für B ausgeben.",
      "pourquoi": "Un compromis sans chiffre n'est pas un compromis."},
    ],
    ["Dans un débat formel, le vouvoiement reste obligatoire jusqu'à ce que "
     "l'animateur propose le tutoiement.",
     "**Erstens / zweitens / drittens** exigent une suite réelle : annoncer "
     "« trois points » puis n'en donner que deux décrédibilise.",
     "On ne coupe pas la parole : *Lassen Sie mich bitte ausreden* est la "
     "formule pour réclamer la parole, pas pour la prendre."],
    [["vermitteln", "", "arbitrer, servir d'intermédiaire", "Sie vermittelt in der Diskussion.", "Elle arbitre la discussion."],
     ["der Standpunkt", "-e", "le point de vue", "Das ist nur ein Aspekt.", "Ce n'est qu'un aspect."],
     ["der Aspekt", "-e", "l'aspect", "Wir müssen mehrere Aspekte achten.", "Nous devons considérer plusieurs aspects."],
     ["einigen sich", "", "se mettre d'accord", "Wir haben uns geeinigt.", "Nous nous sommes mis d'accord."],
     ["der Kompromiss", "-e", "le compromis", "Ein guter Kompromiss.", "Un bon compromis."],
     ["ausreden", "redete aus, hat ausgeredet", "finir de parler", "Lassen Sie mich ausreden.", "Laissez-moi finir."],
     ["unterbrechen", "unterbrach, hat unterbrochen", "interrompre", "Er hat mich unterbrochen.", "Il m'a interrompu."],
     ["die Mehrheit", "-en", "la majorité", "Die Mehrheit stimmt zu.", "La majorité approuve."],
     ["abstimmen", "", "voter", "Wir stimmen morgen ab.", "Nous votons demain."],
     ["festhalten", "hielt fest, hat festgehalten", "retenir, noter", "Halten wir das fest.", "Retenons cela."],
     ["der Vorschlag", "-ä+e", "la proposition", "Ein konkreter Vorschlag.", "Une proposition concrète."],
     ["das Budget", "-s", "le budget", "Das Budget ist begrenzt.", "Le budget est limité."],
     ["der Widerspruch", "-ä+e", "la contradiction", "Da gibt es einen Widerspruch.", "Il y a une contradiction."],
     ["berücksichtigen", "", "prendre en compte", "Wir berücksichtigen beide Seiten.", "Nous prenons en compte les deux parties."],
     ["die Lösung", "-en", "la solution", "Welche Lösung schlagen Sie vor?", "Quelle solution proposez-vous ?"]],
    [{"titre": "einigen — se mettre d'accord",
      "liste": [("sich einigen", "se mettre d'accord"), ("die Einigung", "l'accord"),
                ("einig", "d'accord"), ("die Vereinigung", "l'association")]},
     {"titre": "sprechen — parler",
      "liste": [("ausreden", "finir de parler"), ("unterbrechen", "interrompre"),
                ("die Rede", "le discours"), ("der Redner", "l'orateur")]}],
    [("vermitteln", "schlichten", "arbitrer / apaiser"),
     ("der Standpunkt", "die Position", "le point de vue"),
     ("sich einigen", "zu einer Lösung kommen", "se mettre d'accord")],
    [("zustimmen", "widersprechen", "approuver / contredire"),
     ("der Kompromiss", "die Konfrontation", "le compromis / l'affrontement"),
     ("ausreden", "unterbrechen", "finir de parler / couper")],
    [["Wenn ich Sie richtig verstehe, …", "Si je vous comprends bien, …", "Reformulation."],
     ["Da haben Sie recht, aber …", "Vous avez raison là-dessus, mais …", "Concession puis objection."],
     ["Das ist nur ein Aspekt.", "Ce n'est qu'un aspect.", "Ajout sans négation."],
     ["Wir haben uns darauf geeinigt, dass …", "Nous nous sommes mis d'accord sur le fait que …", "Clôture."],
     ["Halten wir fest: …", "Retenons ceci : …", "Mise au clair finale."]],
    {"titre": "Die Diskussion über den Hof",
     "presentation": ("Quatre voisins, un budget, deux projets. Un cinquième "
                      "arbitre : observez comment il ne tranche jamais seul."),
     "de": [
       "Frau Ott: Wir haben 20 000 Euro. Ich würde das ganze Geld in den Spielplatz stecken.",
       "Hery: Wenn ich Sie richtig verstehe, geht es Ihnen vor allem um die Kinder.",
       "Frau Ott: Genau.",
       "Hery: Da haben Sie recht. Aber das ist nur ein Aspekt: Die älteren Bewohner brauchen auch einen ruhigen Platz.",
       "Naina: Ich würde vorschlagen, dass wir 12 000 Euro für den Spielplatz und 8 000 für Bänke ausgeben.",
       "Frau Ott: Wie wäre es, wenn wir zuerst den Spielplatz machen und die Bänke im Herbst?",
       "Hery: Das sehe ich auch so. Halten wir fest: Spielplatz zuerst, Bänke später.",
       "Naina: Dann haben wir uns geeinigt.",
     ],
     "fr": [
       "Mme Ott : Nous avons 20 000 euros. Je mettrais tout l'argent dans l'aire de jeux.",
       "Hery : Si je vous comprends bien, il s'agit surtout des enfants pour vous.",
       "Mme Ott : Exactement.",
       "Hery : Là-dessus vous avez raison. Mais ce n'est qu'un aspect : les habitants âgés ont aussi besoin d'un endroit calme.",
       "Naina : Je proposerais de consacrer 12 000 euros à l'aire de jeux et 8 000 aux bancs.",
       "Mme Ott : Et si nous faisions d'abord l'aire de jeux, et les bancs à l'automne ?",
       "Hery : Je le vois ainsi aussi. Retenons ceci : aire de jeux d'abord, bancs ensuite.",
       "Naina : Alors nous sommes d'accord.",
     ]},
    ("Trancher se fait en cinq temps : reformuler, reconnaître, ajouter ce qui "
     "manque, proposer du concret, clore en nommant la décision. On ne gagne "
     "pas un débat en ayant raison, mais en rendant l'accord possible."),
    ["Reformuler avant de répondre : Wenn ich Sie richtig verstehe, …",
     "Reconnaître : Da haben Sie recht — puis aber.",
     "Ajouter sans nier : Das ist nur ein Aspekt.",
     "Un compromis se chiffre : qui, quoi, quand, combien.",
     "Clore : Wir haben uns darauf geeinigt, dass …"],
    [
     {"de": "Wenn ich Sie richtig verstehe, geht es Ihnen um die Kosten.",
      "mot_a_mot": "si je vous entends correctement, va il à vous autour des coûts",
      "fr": "Si je vous comprends bien, il s'agit des coûts pour vous.",
      "cas": [["Sie", "accusatif", "COD de verstehen"],
              ["Ihnen", "datif", "es geht um + accusatif, mais ici Ihnen est le datif de la personne concernée"]],
      "note": "La reformulation est la seule formule qui oblige l'autre à écouter : on lui rend ses mots."},
     {"de": "Da haben Sie recht, aber wir müssen auch die anderen berücksichtigen.",
      "mot_a_mot": "là avez vous raison, mais nous devons aussi les autres prendre en compte",
      "fr": "Vous avez raison sur ce point, mais nous devons aussi prendre les autres en compte.",
      "cas": [["recht", "accusatif", "recht haben + accusatif"],
              ["die anderen", "accusatif", "COD de berücksichtigen"]],
      "note": "La concession ouvre la voie à l'objection ; sans elle, l'objection ferme la discussion."},
     {"de": "Ich würde vorschlagen, dass wir das Geld aufteilen.",
      "mot_a_mot": "je voudrais proposer, que nous l'argent partageons",
      "fr": "Je proposerais de partager l'argent.",
      "cas": [["das Geld", "accusatif", "COD de aufteilen"]],
      "note": "würde vorschlagen + dass : la proposition la plus commune en réunion."},
     {"de": "Halten wir fest: Der Spielplatz wird zuerst gebaut.",
      "mot_a_mot": "tenons nous ferme: la aire de jeux devient d'abord construite",
      "fr": "Retenons ceci : l'aire de jeux sera construite en premier.",
      "cas": [["Der Spielplatz", "nominatif", "sujet du passif"]],
      "note": "Le passif convient pour fixer une décision : la décision devient un fait, plus une opinion."},
    ])

LECONS_LIVRE_86_135 = [MODALPARTIKELN, HILFE, GRAD, VERMITTELN]
