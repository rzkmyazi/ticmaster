# -*- coding: utf-8 -*-
"""Contenu original du programme B1 — Modules 1 à 3.

Chapitre 1 « Gute Reise! » · chapitre 2 « Das ist ja praktisch! » ·
chapitre 3 « Veränderungen ».

**Tout le contenu est rédigé ici, en original.** Les PDF Netzwerk neu B1 ont
servi de référence à la progression grammaticale (sommaire du manuel) ; aucun
texte, aucun exercice n'en est reproduit. Voir `README-CONTENU.md`.
"""

#: Un module par chapitre du manuel, dans l'ordre.
MODULES = []


MODULES.append({
    "cle": "m01",
    "numero": 1,
    "titre_de": "Gute Reise!",
    "titre_fr": "Bon voyage !",
    "resume_fr": ("Parler de ses goûts et de ses dégoûts en voyage, comprendre et "
                  "mener une conversation sur la préparation d'un voyage, lire "
                  "des informations sur une destination, raconter un souvenir "
                  "de vacances, comprendre des annonces."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 1 « Gute Reise! » (p. 8-17)",
    "grammaire": ("Infinitiv mit zu · Nebensatz mit da-/weil · Nebensatz mit "
                  "obwohl"),
    "lecons": [
        {
            "cle": "m01-l01",
            "ordre": 1,
            "minutes": 32,
            "titre_de": "Infinitiv mit zu",
            "titre_fr": "L'infinitif avec « zu »",
            "objectifs": [
                "Former une proposition infinitive avec zu.",
                "Choisir entre zu + infinitif et une subordonnée en dass.",
                "Reconnaître les verbes qui appellent zu (vorhaben, versuchen, hoffen…).",
                "Éviter les fautes de francophones : verbe à la fin, zu séparé dans les verbes séparables.",
            ],
            "intro": ("En français, on dit volontiers « je pense partir demain », "
                      "deux verbes à la suite. L'allemand fait pareil, mais il "
                      "marque la liaison par **zu** : « Ich habe vor, morgen "
                      "abzufahren ». Ce petit mot dit que le deuxième verbe "
                      "dépend du premier. C'est l'outil le plus fréquent pour "
                      "parler d'un projet — et le plus facile à mal placer."),
            "explication": [
                {"titre": "1. La place de zu : juste devant l'infinitif, à la fin",
                 "texte": ("zu se place directement devant l'infinitif, et "
                           "l'ensemble va **à la fin** de la proposition : "
                           "*Ich hoffe, dich bald zu sehen.* En français, "
                           "l'infinitif suit le premier verbe ; en allemand, "
                           "il attend la fin. Le premier verbe, lui, reste en "
                           "position 2 : *Ich **hoffe**, dich bald zu sehen.")},
                {"titre": "2. Verbes séparables : zu s'insère à l'intérieur",
                 "texte": ("Avec un verbe séparable, zu se glisse **entre** le "
                           "préfixe et le verbe, et tout s'écrit en un mot : "
                           "anrufen → *anzurufen* ; aufstehen → *aufzustehen* ; "
                           "mitkommen → *mitzukommen*. "
                           "*Ich habe vergessen, dich **anzurufen**.*")},
                {"titre": "3. Quand zu n'est pas utilisé",
                 "texte": ("Pas de zu après les verbes de modalité (können, "
                           "müssen, wollen, dürfen, sollen, mögen), après "
                           "**werden** (futur), après les verbes de perception "
                           "(sehen, hören, fühlen) et après lassen. On dit "
                           "*Ich muss arbeiten*, jamais *Ich muss zu arbeiten*.")},
                {"titre": "4. Le verbe qui commande : avec ou sans sujet propre",
                 "texte": ("Si le sujet de l'infinitif est le même que celui du "
                           "premier verbe, la proposition infinitive suffit : "
                           "*Ich versuche, pünktlich zu sein.* Si le sujet "
                           "diffère, il faut une subordonnée avec dass ou une "
                           "proposition avec zu à la voix passive. "
                           "*Ich hoffe, dass du kommst.*")},
                {"titre": "5. La virgule",
                 "texte": ("Depuis la réforme de l'orthographe, la virgule "
                           "devant une proposition infinitive développée est "
                           "**obligatoire** quand elle dépend d'un nom "
                           "(*Ich habe den Plan, …*) ou d'un corrélatif "
                           "(*Ich freue mich darauf, …*). Elle reste "
                           "recommandée ailleurs : *Ich hoffe(,) dich zu sehen.*")},
            ],
            "comparaison_fr": ("Le français utilise « de » ou « à » devant un "
                               "infinitif (espérer **de** venir, réussir **à** "
                               "venir). L'allemand n'a qu'un mot, **zu**, et il "
                               "ne le choisit pas selon le verbe : le choix est "
                               "toujours le même. En revanche, la place change "
                               "tout : le français met l'infinitif juste après, "
                               "l'allemand l'envoie en fin de phrase."),
            "erreurs": [
                {"faux": "Ich hoffe dich zu sehen bald.",
                 "juste": "Ich hoffe, dich bald zu sehen.",
                 "pourquoi": ("L'infinitif avec zu forme un bloc à la fin : "
                              "l'adverbe bald se place avant, pas après.")},
                {"faux": "Ich habe vor, morgen abzufahren nach Berlin.",
                 "juste": "Ich habe vor, morgen nach Berlin abzufahren.",
                 "pourquoi": ("Rien ne vient après le bloc zu + infinitif : "
                              "tous les compléments passent devant.")},
                {"faux": "Ich muss zu arbeiten.",
                 "juste": "Ich muss arbeiten.",
                 "pourquoi": ("Après un verbe de modalité, pas de zu en "
                              "allemand — c'est l'inverse du français « je "
                              "dois travailler » qui n'en met pas non plus, "
                              "mais l'erreur vient du calque de « il faut "
                              "travailler ».")},
                {"faux": "Ich habe vergessen dich zu anrufen.",
                 "juste": "Ich habe vergessen, dich anzurufen.",
                 "pourquoi": ("Verbe séparable : zu s'insère entre le préfixe "
                              "et le radical, et le tout s'écrit en un mot.")},
            ],
            "exceptions": [
                "**brauchen** + zu : *Du brauchst nicht zu kommen* (tu n'as pas "
                "besoin de venir). C'est le seul verbe semi-modal qui garde zu.",
                "**scheinen** + zu : *Er scheint zu schlafen* (il semble dormir).",
                "**pflegen** + zu : *Sie pflegt früh aufzustehen* (elle a "
                "l'habitude de se lever tôt) — registre soutenu.",
                "Après **haben** et **sein**, zu exprime l'obligation : *Ich "
                "habe noch viel zu tun* (j'ai encore beaucoup à faire).",
            ],
            "vocabulaire": [
                ["vorhaben", "hatte vor, hat vorgehabt", "avoir l'intention de",
                 "Ich habe vor, im Sommer nach Deutschland zu fahren.",
                 "J'ai l'intention d'aller en Allemagne cet été."],
                ["versuchen", "versuchte, hat versucht", "essayer de",
                 "Ich versuche, jeden Tag zwanzig Minuten zu lernen.",
                 "J'essaie d'apprendre vingt minutes chaque jour."],
                ["hoffen", "hoffte, hat gehofft", "espérer",
                 "Ich hoffe, bald einen Termin zu bekommen.",
                 "J'espère obtenir bientôt un rendez-vous."],
                ["vergessen", "vergaß, hat vergessen", "oublier de",
                 "Vergiss nicht, die Fahrkarte zu kaufen!",
                 "N'oublie pas d'acheter le billet !"],
                ["anfangen", "fing an, hat angefangen", "commencer à",
                 "Er fängt an, sich für den Kurs anzumelden.",
                 "Il commence à s'inscrire au cours."],
                ["aufhören", "hörte auf, hat aufgehört", "arrêter de",
                 "Sie hat aufgehört, jeden Abend fernzusehen.",
                 "Elle a arrêté de regarder la télé chaque soir."],
                ["die Absicht, -en", "", "l'intention",
                 "Ich habe die Absicht, länger zu bleiben.",
                 "J'ai l'intention de rester plus longtemps."],
                ["der Vorschlag, -ä+e", "", "la proposition",
                 "Das ist ein guter Vorschlag, den wir prüfen sollten.",
                 "C'est une bonne proposition que nous devrions examiner."],
                ["sich freuen auf", "freute sich, hat sich gefreut", "se réjouir de (à venir)",
                 "Ich freue mich darauf, dich wiederzusehen.",
                 "Je me réjouis de te revoir."],
                ["wieder sehen", "sah wieder, hat wiedergesehen", "revoir",
                 "Ich hoffe, die Familie im September wiederzusehen.",
                 "J'espère revoir la famille en septembre."],
                ["die Reise, -n", "", "le voyage",
                 "Die Reise nach München dauert vier Stunden.",
                 "Le voyage jusqu'à Munich dure quatre heures."],
                ["die Fahrkarte, -n", "", "le billet de transport",
                 "Ich habe vergessen, die Fahrkarte zu entwerten.",
                 "J'ai oublié de composter le billet."],
                ["buchen", "buchte, hat gebucht", "réserver",
                 "Wir versuchen, ein günstiges Hotel zu buchen.",
                 "Nous essayons de réserver un hôtel bon marché."],
                ["das Ziel, -e", "", "le but, la destination",
                 "Mein Ziel ist es, das Zertifikat B1 zu schaffen.",
                 "Mon but est d'obtenir le certificat B1."],
                ["erreichen", "erreichte, hat erreicht", "atteindre, joindre",
                 "Ich versuche, den Zug um acht zu erreichen.",
                 "J'essaie d'attraper le train de huit heures."],
                ["sparen", "sparte, hat gespart", "économiser",
                 "Sie hat vor, ein Jahr lang zu sparen.",
                 "Elle a l'intention d'économiser pendant un an."],
                ["teilnehmen an", "nahm teil, hat teilgenommen", "participer à",
                 "Ich habe vor, an einem Sprachkurs teilzunehmen.",
                 "J'ai l'intention de participer à un cours de langue."],
                ["sich vorstellen", "stellte sich vor, hat sich vorgestellt", "s'imaginer, se présenter",
                 "Ich kann mir nicht vorstellen, allein zu reisen.",
                 "Je ne peux pas m'imaginer voyager seul."],
            ],
            "familles": [
                {"titre": "vorhaben — avoir l'intention",
                 "liste": [("vorhaben", "avoir l'intention"),
                           ("die Absicht", "l'intention"),
                           ("vorhaben (das)", "le projet, l'intention"),
                           ("planen", "planifier")]},
                {"titre": "die Reise — le voyage",
                 "liste": [("die Reise", "le voyage"),
                           ("reisen", "voyager"),
                           ("der Reisende", "le voyageur"),
                           ("das Reiseziel", "la destination"),
                           ("die Reisevorbereitung", "la préparation du voyage")]},
                {"titre": "hoffen — espérer",
                 "liste": [("hoffen", "espérer"),
                           ("die Hoffnung", "l'espoir"),
                           ("hoffnungsvoll", "plein d'espoir"),
                           ("hoffentlich", "espérons-le, si tout va bien")]},
            ],
            "synonymes": [
                ("vorhaben", "planen", "avoir l'intention / planifier — "
                 "*vorhaben* décrit une intention précise et proche, *planen* un projet plus élaboré"),
                ("hoffen", "sich freuen auf", "espérer / attendre avec joie — "
                 "l'espoir est neutre, la joie est positive"),
                ("versuchen", "probieren", "essayer (un effort) / essayer "
                 "(une chose, goûter) — on essaie une méthode avec "
                 "*versuchen*, un gâteau avec *probieren*"),
            ],
            "antonymes": [
                ("hoffen", "befürchten", "espérer / craindre"),
                ("anfangen", "aufhören", "commencer / arrêter"),
                ("der Vorschlag", "das Verbot", "la proposition / l'interdiction"),
            ],
            "expressions": [
                ["Ich habe vor, … zu …", "J'ai l'intention de …", "Formule clé pour annoncer un projet."],
                ["Es lohnt sich, … zu …", "Cela vaut la peine de …", "S'emploie avec un infinitif : *Es lohnt sich, früh zu buchen.*"],
                ["Ich versuche, mein Bestes zu geben.", "J'essaie de faire de mon mieux.", "Expression figée, très courante à l'oral."],
                ["Ich kann es kaum erwarten, … zu …", "J'ai hâte de …", "Littéralement « je peux à peine attendre »."],
                ["Sag mir Bescheid, wenn du etwas brauchst.", "Fais-moi signe si tu as besoin de quelque chose.", "Sag Bescheid = informe, préviens."],
            ],
            "dialogue": {
                "titre": "Die Reise nach Deutschland",
                "presentation": ("Ravaka et Sahondra, deux amies malgaches qui "
                                 "préparent un séjour linguistique en Allemagne, "
                                 "parlent de leurs projets."),
                "de": [
                    "Ravaka: Hast du schon vor, dieses Jahr nach Deutschland zu fahren?",
                    "Sahondra: Ja, ich habe vor, im September zu fliegen. Und du?",
                    "Ravaka: Ich versuche, mein Visum früher zu bekommen, damit ich im August fahren kann.",
                    "Sahondra: Gute Idee. Ich hoffe, dass die Botschaft nicht zu lange braucht.",
                    "Ravaka: Ich habe vergessen, einen Termin online zu buchen. Das muss ich noch machen.",
                    "Sahondra: Vergiss es nicht! Es lohnt sich, früh einen Termin zu haben.",
                    "Ravaka: Stimmt. Ich habe die Absicht, mich gleich morgen anzumelden.",
                    "Sahondra: Perfekt. Dann können wir künftig zusammen üben, Deutsch zu sprechen.",
                ],
                "fr": [
                    "Ravaka : As-tu l'intention d'aller en Allemagne cette année ?",
                    "Sahondra : Oui, j'ai l'intention de partir en avion en septembre. Et toi ?",
                    "Ravaka : J'essaie d'obtenir mon visa plus tôt, pour pouvoir partir en août.",
                    "Sahondra : Bonne idée. J'espère que l'ambassade ne mettra pas trop longtemps.",
                    "Ravaka : J'ai oublié de réserver un rendez-vous en ligne. Il faut encore que je le fasse.",
                    "Sahondra : Ne l'oublie pas ! Cela vaut la peine d'avoir un rendez-vous tôt.",
                    "Ravaka : C'est vrai. J'ai l'intention de m'inscrire dès demain.",
                    "Sahondra : Parfait. Alors nous pourrons nous entraîner ensemble à parler allemand.",
                ],
            },
            "resume": ("L'infinitif avec zu se place à la fin de la proposition, "
                       "après tous les compléments. Avec un verbe séparable, zu "
                       "s'insère entre le préfixe et le radical (anzurufen). On "
                       "n'ajoute pas zu après un verbe de modalité, werden ou "
                       "lassen. La structure sert à exprimer projets, espoirs, "
                       "tentatives — exactement ce dont on a besoin pour parler "
                       "d'un voyage."),
            "essentiel": [
                "zu + infinitif à la fin : la proposition infinitive forme un bloc.",
                "Verbe séparable : zu à l'intérieur, un seul mot (aufzustehen).",
                "Jamais de zu après können, müssen, wollen, dürfen, sollen, werden, lassen.",
                "Rien ne se place après le bloc zu + infinitif.",
                "Pas de zu après les semi-modaux brauchen et scheinen ? Si — eux le gardent : brauchst nicht zu kommen.",
            ],
        },
        {
            "cle": "m01-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Nebensatz mit da und weil",
            "titre_fr": "Les subordonnées avec « da » et « weil »",
            "objectifs": [
                "Distinguer weil (cause nouvelle) et da (cause connue).",
                "Placer correctement le verbe conjugué à la fin.",
                "Répondre à une question avec weil plutôt que avec denn.",
                "Éviter la confusion weil / dass, très fréquente à l'écrit.",
            ],
            "intro": ("Dire « parce que » est indispensable en voyage : justifier "
                      "un retard, expliquer un choix, répondre à une remarque. "
                      "L'allemand dispose de deux outils proches — **weil** et "
                      "**da** — plus un troisième, **denn**, qui ne se construit "
                      "pas du tout de la même façon. Choisir le bon mot n'est "
                      "pas décoratif : c'est ce qui rend une réponse naturelle."),
            "explication": [
                {"titre": "1. weil : la cause que l'on apprend",
                 "texte": ("weil introduit une subordonnée : le verbe conjugué "
                           "va **à la fin**. *Ich bleibe heute im Hotel, weil "
                           "ich krank bin.* On l'emploie quand l'information "
                           "est **nouvelle** pour l'interlocuteur — c'est la "
                           "réponse naturelle à une question en warum.")},
                {"titre": "2. da : la cause déjà connue",
                 "texte": ("da fonctionne comme weil pour la construction (verbe "
                           "à la fin), mais suppose que la cause est **déjà "
                           "connue** ou évidente. La subordonnée passe souvent "
                           "en tête de phrase. *Da ich krank bin, bleibe ich im "
                           "Hotel.* Traduction : « Comme je suis malade, … »")},
                {"titre": "3. denn : la coordination, verbe en position 2",
                 "texte": ("denn ne crée pas de subordonnée : le verbe reste en "
                           "position 2. *Ich bleibe im Hotel, denn ich bin "
                           "krank.* C'est le plus simple à construire, mais on "
                           "l'utilise moins dans une réponse directe à warum.")},
                {"titre": "4. Le piège de la double conjonction",
                 "texte": ("Une seule conjonction par proposition. "
                           "*~~Weil ich bin krank, deshalb bleibe ich hier.~~* "
                           "est fautif : soit *Weil ich krank bin, bleibe ich "
                           "hier*, soit *Ich bin krank, deshalb bleibe ich "
                           "hier.*")},
                {"titre": "5. da et weil en début de phrase",
                 "texte": ("Quand la subordonnée ouvre la phrase, elle compte "
                           "comme position 1 : le verbe principal vient juste "
                           "après la virgule, puis le sujet. "
                           "*Da es regnet, **nehme ich** den Bus.* — pas "
                           "*~~da nehme ich~~*.")},
            ],
            "comparaison_fr": ("Le français distingue « parce que » (réponse) et "
                               "« comme » (cause connue, en début de phrase). "
                               "C'est exactement la différence entre weil et da. "
                               "Le « car » français, plus littéraire et qui "
                               "coordonne deux propositions indépendantes, "
                               "correspond à denn."),
            "erreurs": [
                {"faux": "Ich bleibe hier, weil ich bin krank.",
                 "juste": "Ich bleibe hier, weil ich krank bin.",
                 "pourquoi": ("weil est une conjonction de subordination : le "
                              "verbe conjugué part à la fin. C'est la faute "
                              "numéro un des francophones, parce qu'en français "
                              "l'ordre ne change pas.")},
                {"faux": "Weil ich krank bin, deshalb bleibe ich hier.",
                 "juste": "Weil ich krank bin, bleibe ich hier.",
                 "pourquoi": ("weil et deshalb remplissent la même fonction : "
                              "on en garde un seul. Deux marqueurs de cause "
                              "dans la même phrase ne se cumulent pas.")},
                {"faux": "Da ich krank bin, ich bleibe hier.",
                 "juste": "Da ich krank bin, bleibe ich hier.",
                 "pourquoi": ("La subordonnée en tête occupe la position 1 : "
                              "le verbe principal vient en position 2, avant "
                              "le sujet.")},
                {"faux": "Ich bleibe hier, weil dass ich krank bin.",
                 "juste": "Ich bleibe hier, weil ich krank bin.",
                 "pourquoi": ("weil et dass ne se combinent jamais. On choisit "
                              "l'un ou l'autre ; avec weil on exprime la cause, "
                              "avec dass on rapporte un fait.")},
            ],
            "exceptions": [
                "**zumal** (d'autant plus que) et **da ja** renforcent da dans "
                "un registre soutenu : *Da du ja Bescheid weißt, …*",
                "À l'oral, weil est parfois suivi de l'ordre normal (verbe en "
                "position 2) : *Weil ich bin krank.* C'est toléré dans la "
                "langue parlée relâchée, mais **faux à l'écrit** — et aux "
                "examens.",
                "**deshalb, deswegen, darum, daher** sont des adverbes : ils "
                "occupent la position 1 et entraînent l'inversion "
                "(*deshalb bleibe ich*).",
            ],
            "vocabulaire": [
                ["weil", "", "parce que", "Ich komme später, weil der Bus Verspätung hat.",
                 "Je viendrai plus tard parce que le bus a du retard."],
                ["da", "", "comme, étant donné que", "Da es regnet, bleiben wir zu Hause.",
                 "Comme il pleut, nous restons à la maison."],
                ["denn", "", "car", "Ich nehme ein Taxi, denn ich bin spät dran.",
                 "Je prends un taxi, car je suis en retard."],
                ["deshalb", "", "c'est pourquoi", "Der Zug fällt aus, deshalb nehme ich den Bus.",
                 "Le train est supprimé, c'est pourquoi je prends le bus."],
                ["die Verspätung, -en", "", "le retard", "Der Zug hat zwanzig Minuten Verspätung.",
                 "Le train a vingt minutes de retard."],
                ["der Grund, -ü+e", "", "la raison", "Aus diesem Grund bleibe ich hier.",
                 "Pour cette raison, je reste ici."],
                ["krank", "kranker, am kranksten", "malade", "Ich bin krank und kann nicht reisen.",
                 "Je suis malade et je ne peux pas voyager."],
                ["das Wetter", "", "le temps (météo)", "Da das Wetter schlecht ist, bleiben wir im Hotel.",
                 "Comme le temps est mauvais, nous restons à l'hôtel."],
                ["der Regen", "", "la pluie", "Wegen des Regens fällt das Fest aus.",
                 "À cause de la pluie, la fête est annulée."],
                ["die Entschuldigung, -en", "", "l'excuse", "Als Entschuldigung schicke ich eine Nachricht.",
                 "Pour m'excuser, j'envoie un message."],
                ["ausfallen", "fiel aus, ist ausgefallen", "être annulé", "Der Flug fällt wegen des Sturms aus.",
                 "Le vol est annulé à cause de la tempête."],
                ["sich verspäten", "verspätete sich, hat sich verspätet", "être en retard",
                 "Ich habe mich um zehn Minuten verspätet.",
                 "J'ai eu dix minutes de retard."],
                ["der Anschluss, -ü+e", "", "la correspondance", "Ich habe den Anschluss verpasst, weil der Zug spät war.",
                 "J'ai raté la correspondance parce que le train était en retard."],
                ["umbuchen", "buchte um, hat umgebucht", "modifier une réservation",
                 "Da mein Flug ausfällt, muss ich umbuchen.",
                 "Comme mon vol est annulé, je dois changer ma réservation."],
                ["die Unterkunft, -ü+e", "", "l'hébergement", "Da die Unterkunft voll ist, suche ich ein anderes Hotel.",
                 "Comme l'hébergement est complet, je cherche un autre hôtel."],
            ],
            "familles": [
                {"titre": "der Grund — la raison",
                 "liste": [("der Grund", "la raison"), ("begründen", "justifier"),
                           ("die Begründung", "la justification"),
                           ("grundsätzlich", "par principe")]},
                {"titre": "reisen — voyager (les déboires)",
                 "liste": [("die Verspätung", "le retard"),
                           ("der Ausfall", "l'annulation"),
                           ("die Umbuchung", "le changement de réservation"),
                           ("die Entschädigung", "l'indemnisation")]},
            ],
            "synonymes": [
                ("weil", "denn", "parce que / car — même sens, construction "
                 "différente : weil envoie le verbe à la fin, denn non"),
                ("da", "weil", "comme / parce que — da suppose la cause connue"),
                ("deshalb", "deswegen", "c'est pourquoi / pour cette raison — "
                 " interchangeables à l'écrit courant"),
            ],
            "antonymes": [
                ("weil", "obwohl", "parce que / bien que"),
                ("der Grund", "die Folge", "la cause / la conséquence"),
                ("pünktlich", "verspätet", "à l'heure / en retard"),
            ],
            "expressions": [
                ["Aus diesem Grund …", "Pour cette raison …", "Adverbe en position 1, verbe en 2 : *Aus diesem Grund bleibe ich hier.*"],
                ["Das hat seinen Grund.", "Cela a sa raison.", "Tournure pour ne pas encore révéler la cause."],
                ["Entschuldigen Sie die Verspätung.", "Excusez-moi pour le retard.", "Formule polie à l'accueil d'un hôtel."],
                ["Es tut mir leid, aber …", "Je suis désolé, mais …", "Précède souvent une explication avec weil."],
                ["Das liegt daran, dass …", "C'est parce que …", "Alternative fréquente à weil, avec dass."],
            ],
            "dialogue": {
                "titre": "Am Bahnhof",
                "presentation": ("Tahina attend sa correspondance à la gare de "
                                 "Francfort. L'employée du guichet l'aide à "
                                 "réorganiser son trajet."),
                "de": [
                    "Tahina: Guten Tag, ich brauche Ihre Hilfe. Mein Zug hat Verspätung, deshalb habe ich den Anschluss verpasst.",
                    "Angestellte: Da der Regionalzug ausgefallen ist, können Sie den nächsten um 18:40 nehmen.",
                    "Tahina: Gut. Ich muss auch umbuchen, weil mein Hotel in Heidelberg ist.",
                    "Angestellte: Kein Problem. Möchten Sie einen Platz reservieren?",
                    "Tahina: Ja bitte, denn der letzte Zug ist oft voll.",
                    "Angestellte: Hier ist Ihre neue Fahrkarte. Da Sie schon bezahlt haben, kostet das nichts.",
                    "Tahina: Vielen Dank. Und entschuldigen Sie, weil ich so viele Fragen stelle.",
                    "Angestellte: Das macht nichts. Gute Reise!",
                ],
                "fr": [
                    "Tahina : Bonjour, j'ai besoin de votre aide. Mon train a du retard, c'est pourquoi j'ai raté la correspondance.",
                    "L'employée : Comme le train régional a été supprimé, vous pouvez prendre le suivant à 18h40.",
                    "Tahina : Bien. Je dois aussi modifier ma réservation, parce que mon hôtel est à Heidelberg.",
                    "L'employée : Pas de problème. Voulez-vous réserver une place ?",
                    "Tahina : Oui, s'il vous plaît, car le dernier train est souvent plein.",
                    "L'employée : Voici votre nouveau billet. Comme vous avez déjà payé, cela ne coûte rien.",
                    "Tahina : Merci beaucoup. Et excusez-moi de poser autant de questions.",
                    "L'employée : Ce n'est rien. Bon voyage !",
                ],
            },
            "resume": ("weil et da introduisent une subordonnée : le verbe "
                       "conjugué va à la fin. weil apporte une cause nouvelle "
                       "(réponse à warum), da une cause connue ou évidente. "
                       "denn coordonne et laisse le verbe en position 2. On "
                       "n'emploie qu'un marqueur de cause par phrase, et une "
                       "subordonnée en tête entraîne l'inversion après la "
                       "virgule."),
            "essentiel": [
                "weil / da : verbe conjugué à la fin de la subordonnée.",
                "da = cause connue, weil = cause nouvelle (réponse à warum).",
                "denn : coordination, verbe en position 2.",
                "Un seul marqueur de cause : jamais weil … deshalb.",
                "Subordonnée en tête → verbe principal en position 2, puis sujet.",
            ],
        },
        {
            "cle": "m01-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Nebensatz mit obwohl",
            "titre_fr": "La subordonnée avec « obwohl »",
            "objectifs": [
                "Exprimer une concession avec obwohl.",
                "Opposer obwohl (subordination) et trotzdem (adverbe).",
                "Construire correctement une phrase à double marqueur.",
                "Nuancer un récit de voyage en reconnaissant le contraste.",
            ],
            "intro": ("Les voyages sont pleins de contrastes : « Bien qu'il "
                      "pleuve, nous sortons ». C'est le rôle d'**obwohl**, la "
                      "concession. Sa particularité est d'inverser l'attente : "
                      "la seconde proposition aurait dû découler de la première, "
                      "et c'est le contraire qui se produit. Mal construit, il "
                      "produit une phrase que l'Allemand n'achève pas "
                      "mentalement."),
            "explication": [
                {"titre": "1. Construction : comme weil, verbe à la fin",
                 "texte": ("obwohl est une conjonction de subordination. "
                           "*Obwohl es regnet, gehen wir spazieren.* Le verbe "
                           "conjugué (regnet) est en dernière position de la "
                           "subordonnée. Rien ne change selon que la "
                           "subordonnée est avant ou après.")},
                {"titre": "2. obwohl ou trotzdem ?",
                 "texte": ("obwohl crée une **subordonnée** (verbe à la fin). "
                           "trotzdem est un **adverbe** qui se place en "
                           "position 1 et provoque l'inversion : *Es regnet, "
                           "trotzdem gehen wir spazieren.* Attention : "
                           "trotzdem s'écrit en un mot quand c'est l'adverbe ; "
                           "**trotz** + génitif est une préposition "
                           "(*trotz des Regens*), et **trotz dem** n'existe pas.")},
                {"titre": "3. Le contraste attendu",
                 "texte": ("obwohl n'a de sens que si la deuxième proposition "
                           "**contredit** l'attente créée par la première. "
                           "*Obwohl ich müde bin, schlafe ich* n'est pas une "
                           "concession, c'est une contradiction. La phrase "
                           "correcte serait *Obwohl ich müde bin, arbeite ich "
                           "weiter.*")},
                {"titre": "4. obwohl + négation : la fausse simplicité",
                 "texte": ("On peut combiner obwohl et une négation, mais le "
                           "sens devient subtil. *Obwohl er nicht viel Geld "
                           "hat, reist er viel* (bien qu'il n'ait pas beaucoup "
                           "d'argent). Ne pas confondre avec *trotzdem er "
                           "nicht viel Geld hat*, qui est fautif : trotzdem "
                           "n'est pas une conjonction de subordination.")},
                {"titre": "5. Les variantes soutenues",
                 "texte": ("**obgleich** et **obschon** signifient la même "
                           "chose qu'obwohl, dans un registre plus littéraire. "
                           "**Wenn … auch** permet une autre construction : "
                           "*Wenn es auch regnet, gehen wir spazieren.* À "
                           "l'examen, obwohl suffit toujours.")},
            ],
            "comparaison_fr": ("Le français dispose de « bien que » (+ "
                               "subjonctif) et « même si » (+ indicatif). "
                               "L'allemand n'a pas de subjonctif après obwohl : "
                               "on emploie l'indicatif. C'est une simplification "
                               "pour un francophone, à condition de ne pas "
                               "calquer le subjonctif."),
            "erreurs": [
                {"faux": "Obwohl es regnet, wir gehen spazieren.",
                 "juste": "Obwohl es regnet, gehen wir spazieren.",
                 "pourquoi": ("La subordonnée en tête occupe la place 1 : le "
                              "verbe de la principale vient en position 2, "
                              "avant le sujet.")},
                {"faux": "Obwohl ich müde bin, aber ich arbeite weiter.",
                 "juste": "Obwohl ich müde bin, arbeite ich weiter.",
                 "pourquoi": ("aber est une conjonction de coordination : elle "
                              "ne se combine pas avec obwohl. Le contraste est "
                              "déjà exprimé par obwohl.")},
                {"faux": "Trotzdem es regnet, gehen wir spazieren.",
                 "juste": "Obwohl es regnet, gehen wir spazieren.",
                 "pourquoi": ("trotzdem est un adverbe, pas une conjonction : "
                              "il ne peut pas introduire une subordonnée.")},
                {"faux": "Obwohl des Regens gehen wir spazieren.",
                 "juste": "Trotz des Regens gehen wir spazieren.",
                 "pourquoi": ("Devant un nom, c'est la préposition trotz (+ "
                              "génitif) qu'il faut, pas obwohl.")},
            ],
            "exceptions": [
                "Après obwohl, on trouve parfois un ordre verbe-second à "
                "l'oral relâché (*Obwohl es regnet, wir gehen …*). C'est "
                "**faux** à l'écrit et éliminatoire à l'examen.",
                "**obwohl** peut être renforcé : *obwohl … doch* — *Obwohl er "
                "wenig Zeit hat, kommt er doch.*",
                "Ne pas confondre avec **ob** (si, interrogation indirecte) : "
                "*Ich weiß nicht, ob er kommt.*",
            ],
            "vocabulaire": [
                ["obwohl", "", "bien que", "Obwohl es kalt ist, schwimmen wir.",
                 "Bien qu'il fasse froid, nous nageons."],
                ["trotzdem", "", "malgré cela, quand même", "Es ist kalt, trotzdem schwimmen wir.",
                 "Il fait froid, malgré cela nous nageons."],
                ["trotz", "", "malgré (+ génitif)", "Trotz des Regens machen wir einen Ausflug.",
                 "Malgré la pluie, nous faisons une excursion."],
                ["obgleich", "", "quoique (soutenu)", "Obgleich er müde ist, bleibt er.",
                 "Quoiqu'il soit fatigué, il reste."],
                ["der Ausflug, -ü+e", "", "l'excursion", "Trotz des Wetters machen wir einen Ausflug.",
                 "Malgré le temps, nous faisons une excursion."],
                ["die Aussicht, -en", "", "la vue", "Obwohl es neblig ist, ist die Aussicht schön.",
                 "Bien qu'il y ait du brouillard, la vue est belle."],
                ["wandern", "wanderte, ist gewandert", "randonner", "Obwohl es regnet, wandern wir weiter.",
                 "Bien qu'il pleuve, nous continuons à randonner."],
                ["die Wanderung, -en", "", "la randonnée", "Die Wanderung war anstrengend, aber schön.",
                 "La randonnée était fatigante, mais belle."],
                ["anstrengend", "anstrengender, am anstrengendsten", "fatigant",
                 "Obwohl die Tour anstrengend war, hat sie Spaß gemacht.",
                 "Bien que la randonnée ait été fatigante, elle a été amusante."],
                ["die Landschaft, -en", "", "le paysage", "Trotz der Kälte ist die Landschaft wunderschön.",
                 "Malgré le froid, le paysage est magnifique."],
                ["der Nebel", "", "le brouillard", "Obwohl der Nebel dicht ist, fahren wir weiter.",
                 "Bien que le brouillard soit épais, nous continuons."],
                ["die Unterkunft, -ü+e", "", "l'hébergement", "Obwohl die Unterkunft einfach ist, ist sie sauber.",
                 "Bien que l'hébergement soit simple, il est propre."],
                ["sich ausruhen", "ruhte sich aus, hat sich ausgeruht", "se reposer",
                 "Obwohl wir müde sind, ruhen wir uns nicht aus.",
                 "Bien que nous soyons fatigués, nous ne nous reposons pas."],
                ["weiterfahren", "fuhr weiter, ist weitergefahren", "continuer le trajet",
                 "Obwohl es spät ist, fahren wir weiter.",
                 "Bien qu'il soit tard, nous continuons le trajet."],
                ["die Erwartung, -en", "", "l'attente", "Gegen alle Erwartungen war das Wetter gut.",
                 "Contre toute attente, le temps était beau."],
            ],
            "familles": [
                {"titre": "trotz — la concession",
                 "liste": [("trotz", "malgré (+ génitif)"),
                           ("trotzdem", "malgré cela"),
                           ("der Trotz", "l'entêtement"),
                           ("trotzig", "têtu")]},
                {"titre": "wandern — la randonnée",
                 "liste": [("wandern", "randonner"), ("die Wand", "le mur"),
                           ("der Wanderer", "le randonneur"),
                           ("die Wanderung", "la randonnée")]},
            ],
            "synonymes": [
                ("obwohl", "obgleich", "bien que / quoique — même construction, "
                 "obgleich plus littéraire"),
                ("trotzdem", "dennoch", "malgré cela / néanmoins — dennoch est "
                 "plus soutenu"),
                ("trotz", "ungeachtet", "malgré — ungeachtet est très formel"),
            ],
            "antonymes": [
                ("obwohl", "weil", "bien que / parce que"),
                ("trotzdem", "deshalb", "malgré cela / c'est pourquoi"),
                ("die Erwartung", "die Überraschung", "l'attente / la surprise"),
            ],
            "expressions": [
                ["Gegen alle Erwartungen …", "Contre toute attente …", "S'accorde avec obwohl dans une description de voyage."],
                ["Es war anstrengend, aber es hat sich gelohnt.", "C'était fatigant, mais cela valait la peine.", "Le contraste peut aussi se dire avec aber."],
                ["Auch wenn es regnet, …", "Même s'il pleut, …", "Variante de obwohl, avec auch wenn."],
                ["Und trotzdem …", "Et pourtant …", "En début de phrase, souligne la surprise."],
                ["Das hätte ich nicht erwartet.", "Je ne m'y attendais pas.", "Formule pour accueillir un contraste."],
            ],
            "dialogue": {
                "titre": "Trotz des Wetters",
                "presentation": ("Deux collègues, Fara et Nalisoa, racontent "
                                 "leur week-end de randonnée dans les Alpes "
                                 "bavaroises."),
                "de": [
                    "Fara: Wie war euer Wochenende? Ihr wolltet doch wandern, oder?",
                    "Nalisoa: Ja. Obwohl der Wetterbericht Regen gemeldet hatte, sind wir losgefahren.",
                    "Fara: Mutig! Und wie war es dann?",
                    "Nalisoa: Trotz des Regens war die Wanderung wunderschön. Obwohl der Weg rutschig war, sind wir bis zum Gipfel gekommen.",
                    "Fara: Und die Aussicht?",
                    "Nalisoa: Obwohl es neblig war, konnten wir das Tal sehen. Es war anstrengend, trotzdem hat es sich gelohnt.",
                    "Fara: Ihr habt Glück gehabt. Ich war zu Hause, weil ich krank war.",
                    "Nalisoa: Schade. Aber obwohl du nicht dabei warst, hast du nichts verpasst — die Rückfahrt war ein Albtraum.",
                ],
                "fr": [
                    "Fara : Comment était votre week-end ? Vous vouliez faire de la randonnée, non ?",
                    "Nalisoa : Oui. Bien que la météo ait annoncé de la pluie, nous sommes partis.",
                    "Fara : Courageux ! Et comment ça s'est passé ?",
                    "Nalisoa : Malgré la pluie, la randonnée était magnifique. Bien que le chemin ait été glissant, nous sommes arrivés au sommet.",
                    "Fara : Et la vue ?",
                    "Nalisoa : Bien qu'il y ait eu du brouillard, nous avons pu voir la vallée. C'était fatigant, malgré cela cela valait la peine.",
                    "Fara : Vous avez eu de la chance. Moi je suis resté à la maison parce que j'étais malade.",
                    "Nalisoa : Dommage. Mais bien que tu n'aies pas été là, tu n'as rien manqué — le retour a été un cauchemar.",
                ],
            },
            "resume": ("obwohl introduit une subordonnée de concession : le verbe "
                       "conjugué va à la fin, et la seconde proposition "
                       "contredit l'attente. trotzdem est un adverbe (position "
                       "1, inversion), trotz une préposition suivie du génitif. "
                       "On n'ajoute ni aber ni deshalb après obwohl. Quand la "
                       "subordonnée ouvre la phrase, le verbe principal vient "
                       "en position 2."),
            "essentiel": [
                "obwohl : verbe conjugué à la fin de la subordonnée.",
                "obwohl ≠ trotzdem : conjonction contre adverbe.",
                "obwohl + aber est fautif : le contraste est déjà exprimé.",
                "trotz + génitif devant un nom (trotz des Regens).",
                "La concession doit contredire une attente, sinon la phrase n'a pas de sens.",
            ],
        },
        {
            "cle": "m01-l04",
            "ordre": 4,
            "minutes": 26,
            "titre_de": "Reisevorbereitung und Reiseziele",
            "titre_fr": "Préparer un voyage, parler d'une destination",
            "objectifs": [
                "Raconter un souvenir de voyage au passé composé et au prétérit.",
                "Décrire un lieu : situation, paysage, impressions.",
                "Exprimer un goût et un dégoût avec Gefallen.",
                "Lire un avis de voyage et en extraire l'essentiel.",
            ],
            "intro": ("Ce n'est pas la grammaire qui bloquera le plus souvent un "
                      "élève de B1 en voyage, mais **les mots** : comment dire "
                      "qu'on a aimé, détesté, qu'on a trouvé trop cher, qu'on "
                      "a été déçu ? Cette leçon rassemble les briques utiles "
                      "pour raconter une destination — et réutilise les trois "
                      "structures des leçons précédentes."),
            "explication": [
                {"titre": "1. Dire qu'on aime : drei Verben, drei constructions",
                 "texte": ("**mögen** + accusatif : *Ich mag die Berge.* "
                           "**gefallen** + datif, au nominatif pour la chose : "
                           "*Der See **gefällt mir***. **Gefallen** + préposition "
                           "auf : *Die Altstadt **gefällt mir**, aber ich "
                           "freue mich **auf** den Markt.* Attention à l'ordre : "
                           "la chose aimée est sujet de gefallen, donc le "
                           "verbe s'accorde avec elle.")},
                {"titre": "2. Décrire une destination : les trois niveaux",
                 "texte": ("**Lage** (où) : an der Küste, im Süden, am Fluss, "
                           "in den Bergen. **Landschaft** (ce qu'on voit) : die "
                           "Berge, der See, die Altstadt, die Landschaft. "
                           "**Eindruck** (ce qu'on en pense) : ruhig, lebhaft, "
                           "touristisch, gemütlich, überfüllt. Une bonne "
                           "description combine les trois.")},
                {"titre": "3. Le comparatif du voyage",
                 "texte": ("Cette leçon annonce le chapitre 5. Signalons déjà "
                           "l'essentiel : *so … wie* (égalité), *… er als* "
                           "(supériorité). *Das Hotel ist teurer als erwartet.* "
                           "Certains comparatifs sont irréguliers : gut → "
                           "besser, viel → mehr, gern → lieber, hoch → höher.")},
                {"titre": "4. Raconter au passé",
                 "texte": ("Pour un récit de voyage, deux temps se partagent le "
                           "travail. Le **Perfekt** domine à l'oral : *Wir "
                           "**sind** ans Meer **gefahren**.* Le **Präteritum** "
                           "reste obligatoire pour sein, haben, les modaux : "
                           "*Es **war** wunderschön.* Le récit passe donc de "
                           "l'un à l'autre sans complexe.")},
                {"titre": "5. Lire une annonce de voyage",
                 "texte": ("Repérer d'abord les **mots-clés** (Preis, Transfer, "
                           "Unterkunft, Verpflegung, Stornierung), puis les "
                           "conditions (ab, bis, inklusive, zzgl.). Une "
                           "annonce contient toujours un piège : une "
                           "prestation notée « zzgl. » (en sus) passe "
                           "inaperçue au premier vol et coûte cher au second.")},
            ],
            "comparaison_fr": ("Le français a un seul verbe, « aimer », pour "
                               "tout : j'aime ce pays, j'aime cette tarte, "
                               "j'aime voyager. L'allemand répartit : les "
                               "personnes et les choses qu'on apprécie "
                               "durablement avec mögen ; ce qui produit une "
                               "impression agréable avec gefallen ; l'envie "
                               "immédiate avec Lust haben auf."),
            "erreurs": [
                {"faux": "Ich gefalle die Berge.",
                 "juste": "Die Berge gefallen mir.",
                 "pourquoi": ("gefallen fonctionne à l'envers du français : "
                              "c'est la chose aimée qui est sujet, et la "
                              "personne au datif. Le verbe s'accorde avec la "
                              "chose : *die Berge gefallen*, *der See gefällt*.")},
                {"faux": "Ich habe nach Berlin gefahren.",
                 "juste": "Ich bin nach Berlin gefahren.",
                 "pourquoi": ("fahren/gehen/reisen/fliegen expriment un "
                              "déplacement : ils forment le passé composé avec "
                              "sein, jamais avec haben.")},
                {"faux": "Das Hotel war mehr gut als erwartet.",
                 "juste": "Das Hotel war besser als erwartet.",
                 "pourquoi": ("gut a un comparatif irrégulier : besser.")},
                {"faux": "Mir gefällt die Museen nicht.",
                 "juste": "Mir gefallen die Museen nicht.",
                 "pourquoi": ("Le verbe s'accorde avec le sujet réel (*die "
                              "Museen*, pluriel) et non avec le pronom au datif.")},
            ],
            "exceptions": [
                "**Gefällt dir …?** est la question naturelle pour demander un "
                "avis sur un lieu — plus idiomatique que *Magst du …?* quand il "
                "s'agit d'un endroit.",
                "**mir ist** vs **ich bin** : *Mir ist kalt* (j'ai froid — "
                "sensation) contre *Ich bin kalt* (je suis froid — température "
                "du corps, ou ton distant).",
                "Les verbes de position : **liegen** (être allongé), **stehen** "
                "(être debout), **hängen** (être suspendu) — à distinguer de "
                "legen, stellen, hängen (avec accusatif), qui supposent un mouvement.",
            ],
            "vocabulaire": [
                ["die Landschaft, -en", "", "le paysage", "Die Landschaft an der Mosel ist einmalig.",
                 "Le paysage de la Moselle est unique."],
                ["die Küste, -n", "", "la côte", "Wir haben zwei Wochen an der Küste verbracht.",
                 "Nous avons passé deux semaines sur la côte."],
                ["der See, -n", "", "le lac", "Der See war im August angenehm warm.",
                 "Le lac était agréablement chaud en août."],
                ["das Meer, -e", "", "la mer", "Das Meer war ruhig, ideal zum Schwimmen.",
                 "La mer était calme, idéale pour nager."],
                ["die Altstadt, -ä+e", "", "la vieille ville", "Die Altstadt ist klein, aber sehr gemütlich.",
                 "La vieille ville est petite, mais très agréable."],
                ["gemütlich", "gemütlicher, am gemütlichsten", "agréable, convivial",
                 "Das Café war gemütlich und nicht zu teuer.",
                 "Le café était agréable et pas trop cher."],
                ["überfüllt", "überfüllter, am überfülltesten", "bondé",
                 "Am Wochenende ist der Strand völlig überfüllt.",
                 "Le week-end, la plage est complètement bondée."],
                ["ruhig", "ruhiger, am ruhigsten", "calme", "Das Dorf ist ruhig und grün.",
                 "Le village est calme et verdoyant."],
                ["lebhaft", "lebhafter, am lebhaftesten", "animé", "Die Innenstadt ist abends sehr lebhaft.",
                 "Le centre-ville est très animé le soir."],
                ["der Aufenthalt, -e", "", "le séjour", "Unser Aufenthalt dauerte zehn Tage.",
                 "Notre séjour a duré dix jours."],
                ["die Unterkunft, -ü+e", "", "l'hébergement", "Die Unterkunft war einfach, aber sauber.",
                 "L'hébergement était simple, mais propre."],
                ["die Verpflegung", "", "la restauration, les repas", "Die Verpflegung ist im Preis inklusive.",
                 "Les repas sont inclus dans le prix."],
                ["buchen", "buchte, hat gebucht", "réserver", "Ich habe die Reise im März gebucht.",
                 "J'ai réservé le voyage en mars."],
                ["stornieren", "stornierte, hat storniert", "annuler",
                 "Die Stornierung kostet fünfzig Euro.",
                 "L'annulation coûte cinquante euros."],
                ["empfehlen", "empfahl, hat empfohlen", "recommander",
                 "Ich kann das Hotel nur empfehlen.",
                 "Je ne peux que recommander l'hôtel."],
                ["enttäuscht", "enttäuschter, am enttäuschtsten", "déçu",
                 "Wir waren von der Unterkunft enttäuscht.",
                 "Nous avons été déçus par l'hébergement."],
                ["begeistert", "begeisterter, am begeistertsten", "enthousiaste",
                 "Alle waren vom Essen begeistert.",
                 "Tous étaient enthousiastes pour la nourriture."],
                ["sich erholen", "erholte sich, hat sich erholt", "se reposer, récupérer",
                 "Am Meer habe ich mich richtig erholt.",
                 "Au bord de la mer, je me suis vraiment reposé."],
                ["der Reiseführer, -", "", "le guide (personne et livre)",
                 "Unser Reiseführer hat uns die Altstadt gezeigt.",
                 "Notre guide nous a montré la vieille ville."],
            ],
            "familles": [
                {"titre": "die Reise — le voyage",
                 "liste": [("die Reise", "le voyage"), ("der Reiseführer", "le guide"),
                           ("das Reiseziel", "la destination"),
                           ("die Reisevorbereitung", "la préparation")]},
                {"titre": "gefallen — plaire",
                 "liste": [("gefallen", "plaire"), ("der Gefallen", "le service rendu"),
                           ("gefallen an", "prendre plaisir à"),
                           ("missfallen", "déplaire")]},
            ],
            "synonymes": [
                ("gemütlich", "behaglich", "agréable / confortable — proche, "
                 "behaglich insiste sur le bien-être physique"),
                ("das Meer", "der Ozean", "la mer / l'océan"),
                ("empfehlen", "raten", "recommander / conseiller — raten "
                 "s'emploie pour un conseil donné à quelqu'un"),
            ],
            "antonymes": [
                ("ruhig", "laut", "calme / bruyant"),
                ("lebhaft", "langweilig", "animé / ennuyeux"),
                ("begeistert", "enttäuscht", "enthousiaste / déçu"),
                ("gemütlich", "unbequem", "agréable / inconfortable"),
            ],
            "expressions": [
                ["Wie hat es dir gefallen?", "Comment as-tu trouvé ?", "Question clé du récit de voyage."],
                ["Es war eine Reise wert.", "Cela valait le voyage.", "Formule de bilan positive."],
                ["Das würde ich weiterempfehlen.", "Je le recommanderais.", "Conditionnel passé, très poli."],
                ["Ich habe genug vom Reisen.", "J'en ai assez de voyager.", "Exprimer la lassitude."],
                ["Lass uns nächstes Jahr wiederkommen.", "Revenons l'année prochaine.", "Projet immédiat, avec lassen."],
            ],
            "dialogue": {
                "titre": "Erzähl mir von deiner Reise",
                "presentation": ("Volana rentre d'un séjour de deux semaines sur "
                                 "la côte baltique. Sa voisine Lanto lui pose "
                                 "les questions qu'on pose toujours après un voyage."),
                "de": [
                    "Lanto: Du bist zurück! Wie war die Reise?",
                    "Volana: Wunderschön. Wir sind zwei Wochen an der Ostsee gewesen.",
                    "Lanto: Und die Unterkunft?",
                    "Volana: Einfach, aber gemütlich. Obwohl sie nicht zentral war, hat sie mir sehr gefallen.",
                    "Lanto: Was hat dir am besten gefallen?",
                    "Volana: Die Landschaft. Da es oft windig war, haben wir weniger geschwommen, aber wir sind jeden Tag gewandert.",
                    "Lanto: Und das Essen?",
                    "Volana: Begeistert! Der Fisch war frisch und nicht zu teuer. Ich kann die Region nur empfehlen.",
                ],
                "fr": [
                    "Lanto : Tu es rentrée ! Comment était le voyage ?",
                    "Volana : Magnifique. Nous avons été deux semaines à la Baltique.",
                    "Lanto : Et l'hébergement ?",
                    "Volana : Simple, mais agréable. Bien qu'il n'ait pas été central, il m'a beaucoup plu.",
                    "Lanto : Qu'est-ce qui t'a le plus plu ?",
                    "Volana : Le paysage. Comme il y avait souvent du vent, nous avons moins nagé, mais nous avons randonné chaque jour.",
                    "Lanto : Et la nourriture ?",
                    "Volana : Enthousiaste ! Le poisson était frais et pas trop cher. Je ne peux que recommander la région.",
                ],
            },
            "resume": ("Pour parler d'une destination, on combine trois niveaux : "
                       "situation (an der Küste, im Süden), paysage (Berge, "
                       "Altstadt) et impression (gemütlich, überfüllt). "
                       "Gefallen place la chose aimée en sujet et la personne "
                       "au datif. Le récit de voyage se fait au Perfekt pour "
                       "les actions et au prétérit pour sein et haben."),
            "essentiel": [
                "Die Berge gefallen mir : la chose est sujet, la personne au datif.",
                "Les verbes de déplacement → passé composé avec sein.",
                "gut → besser, viel → mehr, gern → lieber : comparatifs irréguliers.",
                "Décrire = situation + paysage + impression.",
                "« zzgl. » sur une annonce signifie « en supplément » : à vérifier avant de payer.",
            ],
        },
    ],
})


MODULES.append({
    "cle": "m02",
    "numero": 2,
    "titre_de": "Das ist ja praktisch!",
    "titre_fr": "C'est pratique !",
    "resume_fr": ("Parler des achats et des services, exprimer une conséquence, "
                  "réclamer, comprendre des informations sur une technique "
                  "nouvelle, donner ses raisons et ses contre-raisons, écrire "
                  "un commentaire, comparer des publicités, dire son avis sur "
                  "la publicité."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 2 « Das ist ja praktisch! » (p. 18-27)",
    "grammaire": ("Verb lassen · Folgen ausdrücken: deshalb / deswegen / darum / "
                  "daher, sodass / so … dass · Genitiv · Präpositionen wegen und "
                  "trotz"),
    "lecons": [
        {
            "cle": "m02-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "Das Verb lassen",
            "titre_fr": "Le verbe « lassen »",
            "objectifs": [
                "Employer lassen au sens de « faire faire ».",
                "Distinguer lassen (faire faire) et lassen (laisser).",
                "Construire lassen + infinitif sans zu.",
                "Reconnaître les tournures figées : sich lassen, laisser tomber.",
            ],
            "intro": ("**lassen** est le verbe le plus souple de l'allemand — et "
                      "l'un de ceux qui trahissent le plus vite un francophone, "
                      "parce qu'il porte deux sens opposés : « laisser » et "
                      "« faire faire ». *Ich lasse mein Auto reparieren* ne "
                      "signifie pas que je laisse ma voiture se réparer, mais "
                      "que je **la fais réparer**."),
            "explication": [
                {"titre": "1. lassen + infinitif : faire faire",
                 "texte": ("Le schéma est **lassen + infinitif sans zu**, "
                           "l'infinitif en fin de phrase. *Ich lasse mein Fahrrad "
                           "reparieren* (je fais réparer mon vélo). L'infinitif "
                           "ne prend **jamais** zu, même si le français le "
                           "suggère par « faire + infinitif ».")},
                {"titre": "2. Les deux sens : laisser ou faire faire",
                 "texte": ("Le contexte tranche. **Laisser** : *Lass mich "
                           "sprechen!* (laisse-moi parler), *Ich lasse dich "
                           "gehen* (je te laisse partir). **Faire faire** : "
                           "*Ich lasse die Heizung reparieren* (je fais réparer "
                           "le chauffage). Le test : si quelqu'un d'autre "
                           "accomplit l'action, c'est « faire faire ».")},
                {"titre": "3. sich lassen : la possibilité",
                 "texte": ("**sich lassen** + infinitif exprime la possibilité, "
                           "comme können + passif : *Das lässt sich reparieren* "
                           "= *Das kann repariert werden* (cela peut être "
                           "réparé). Très fréquent dans les notices : *Das "
                           "lässt sich leicht montieren.*")},
                {"titre": "4. lassen au passé et au parfait",
                 "texte": ("Prétérit : *ließ*. Parfait : **hat gelassen** avec "
                           "l'infinitif qui l'accompagne : *Ich habe mein Auto "
                           "reparieren lassen* — et non *reparieren gelassen*. "
                           "Quand deux infinitifs se suivent, l'auxiliaire est "
                           "**haben**, même si le verbe principal exprimerait "
                           "un déplacement.")},
                {"titre": "5. lassen séparable : loslassen, auslassen",
                 "texte": ("Les composés se conjuguent normalement : *loslassen* "
                           "(lâcher), *auslassen* (omettre), *nachlassen* "
                           "(diminuer), *zulassen* (autoriser). *Der Regen hat "
                           "nachgelassen.*")},
            ],
            "comparaison_fr": ("Le français distingue nettement « laisser » et "
                               "« faire faire » (je fais réparer). L'allemand "
                               "emploie lassen pour les deux, ce qui demande "
                               "une attention réelle. En revanche, là où le "
                               "français dit « se laisser + infinitif », "
                               "l'allemand utilise souvent sich lassen."),
            "erreurs": [
                {"faux": "Ich lasse mein Auto zu reparieren.",
                 "juste": "Ich lasse mein Auto reparieren.",
                 "pourquoi": ("Après lassen, l'infinitif ne prend **jamais** zu.")},
                {"faux": "Ich habe mein Auto reparieren gelassen.",
                 "juste": "Ich habe mein Auto reparieren lassen.",
                 "pourquoi": ("Quand lassen est suivi d'un infinitif, il reste "
                              "lui-même à l'infinitif au parfait : *reparieren "
                              "lassen*.")},
                {"faux": "Ich lasse mich die Haare schneiden.",
                 "juste": "Ich lasse mir die Haare schneiden.",
                 "pourquoi": ("La personne concernée se met au **datif** : on "
                              "fait faire quelque chose à soi (mir).")},
                {"faux": "Das kann repariert lassen.",
                 "juste": "Das lässt sich reparieren.",
                 "pourquoi": ("sich lassen est une tournure figée : elle ne se "
                              "combine pas avec un participe.")},
            ],
            "exceptions": [
                "**lass uns** / **lass uns … gehen** : l'impératif de proposition "
                "(*Lass uns nach Hause gehen* — allons chez nous).",
                "**Ich lasse mich nicht** : « je ne me laisse pas faire ». "
                "Expression très courante de refus.",
                "**lass mal** (oral) : « laisse tomber » ou « attends voir », "
                "selon l'intonation. À éviter à l'écrit d'examen.",
                "**sich lassen** + adjectif : *Das lässt sich gut an* "
                "(cela se présente bien, ça promet).",
            ],
            "vocabulaire": [
                ["lassen", "ließ, hat gelassen", "laisser, faire faire",
                 "Ich lasse die Waschmaschine reparieren.",
                 "Je fais réparer la machine à laver."],
                ["reparieren", "reparierte, hat repariert", "réparer",
                 "Kannst du das Handy reparieren lassen?",
                 "Tu peux faire réparer le téléphone ?"],
                ["sich lassen", "", "pouvoir être, se laisser",
                 "Das Problem lässt sich leicht lösen.",
                 "Le problème peut être facilement résolu."],
                ["loslassen", "ließ los, hat losgelassen", "lâcher",
                 "Lass die Kiste nicht los!",
                 "Ne lâche pas la caisse !"],
                ["auslassen", "ließ aus, hat ausgelassen", "omettre, sauter",
                 "Du hast einen Satz ausgelassen.",
                 "Tu as omis une phrase."],
                ["zulassen", "ließ zu, hat zugelassen", "autoriser, admettre",
                 "Die Behörde lässt das nicht zu.",
                 "L'administration ne l'autorise pas."],
                ["nachlassen", "ließ nach, hat nachgelassen", "diminuer, faiblir",
                 "Der Regen hat endlich nachgelassen.",
                 "La pluie a enfin diminué."],
                ["die Reparatur, -en", "", "la réparation",
                 "Die Reparatur kostet achtzig Euro.",
                 "La réparation coûte quatre-vingts euros."],
                ["die Werkstatt, -ä+e", "", "l'atelier, le garage",
                 "Die Werkstatt ist bis Freitag geschlossen.",
                 "L'atelier est fermé jusqu'à vendredi."],
                ["der Kundendienst", "", "le service après-vente",
                 "Der Kundendienst kommt nächste Woche.",
                 "Le service après-vente vient la semaine prochaine."],
                ["die Garantie, -n", "", "la garantie",
                 "Die Garantie gilt noch zwei Jahre.",
                 "La garantie est encore valable deux ans."],
                ["das Gerät, -e", "", "l'appareil",
                 "Das Gerät lässt sich einfach bedienen.",
                 "L'appareil est simple à utiliser."],
                ["kaputt", "kaputter, am kaputtesten", "cassé, en panne",
                 "Der Drucker ist schon wieder kaputt.",
                 "L'imprimante est de nouveau en panne."],
                ["funktionieren", "funktionierte, hat funktioniert", "fonctionner",
                 "Seit dem Update funktioniert die App nicht mehr.",
                 "Depuis la mise à jour, l'application ne fonctionne plus."],
                ["montieren", "montierte, hat montiert", "monter, installer",
                 "Das Regal lässt sich ohne Werkzeug montieren.",
                 "L'étagère peut se monter sans outil."],
            ],
            "familles": [
                {"titre": "lassen — les composés",
                 "liste": [("lassen", "laisser"), ("loslassen", "lâcher"),
                           ("auslassen", "omettre"), ("zulassen", "autoriser"),
                           ("nachlassen", "diminuer")]},
                {"titre": "reparieren — la réparation",
                 "liste": [("reparieren", "réparer"), ("die Reparatur", "la réparation"),
                           ("der Reparaturdienst", "le service de réparation"),
                           ("unreparierbar", "irréparable")]},
            ],
            "synonymes": [
                ("reparieren", "instand setzen", "réparer / remettre en état — "
                 "la seconde est administrative"),
                ("kaputt", "defekt", "cassé / défectueux — defekt est plus "
                 "technique"),
                ("zulassen", "erlauben", "autoriser — zulassen s'emploie pour "
                 "une autorisation officielle"),
            ],
            "antonymes": [
                ("reparieren", "zerstören", "réparer / détruire"),
                ("zulassen", "verbieten", "autoriser / interdire"),
                ("funktionieren", "ausfallen", "fonctionner / tomber en panne"),
            ],
            "expressions": [
                ["Lass mich in Ruhe!", "Laisse-moi tranquille !", "Impératif avec lassen, très fréquent."],
                ["Das lässt sich machen.", "C'est faisable.", "Réponse positive et prudente à une demande."],
                ["Ich lasse mir das nicht gefallen.", "Je ne me laisse pas faire.", "Formule de refus ferme."],
                ["Lass uns das später besprechen.", "Parlons-en plus tard.", "Proposition polie pour reporter."],
                ["Er hat sich gehen lassen.", "Il s'est laissé aller.", "lassen + gehen, sens figuré."],
            ],
            "dialogue": {
                "titre": "Die kaputte Waschmaschine",
                "presentation": ("Nirina appelle le service après-vente : sa "
                                 "machine à laver est en panne et sous garantie."),
                "de": [
                    "Nirina: Guten Tag, meine Waschmaschine ist kaputt. Ich möchte sie reparieren lassen.",
                    "Kundendienst: Wann haben Sie das Gerät gekauft?",
                    "Nirina: Vor acht Monaten, deshalb lässt sich die Reparatur kostenlos machen.",
                    "Kundendienst: Das stimmt, die Garantie gilt noch. Lässt sich das Problem beschreiben?",
                    "Nirina: Das Wasser läuft nicht ab. Und die Trommel lässt sich nicht mehr drehen.",
                    "Kundendienst: Dann schicke ich einen Techniker. Lassen Sie die Maschine bitte angeschlossen.",
                    "Nirina: In Ordnung. Lass mich noch die Seriennummer suchen.",
                    "Kundendienst: Danke. Der Techniker kommt am Donnerstag zwischen acht und zwölf.",
                ],
                "fr": [
                    "Nirina : Bonjour, ma machine à laver est en panne. Je voudrais la faire réparer.",
                    "Service après-vente : Quand avez-vous acheté l'appareil ?",
                    "Nirina : Il y a huit mois, c'est pourquoi la réparation peut se faire gratuitement.",
                    "Service après-vente : C'est exact, la garantie est encore valable. Peut-on décrire le problème ?",
                    "Nirina : L'eau ne s'écoule pas. Et le tambour ne tourne plus.",
                    "Service après-vente : Alors j'envoie un technicien. Laissez la machine branchée, s'il vous plaît.",
                    "Nirina : D'accord. Laisse-moi encore chercher le numéro de série.",
                    "Service après-vente : Merci. Le technicien vient jeudi entre huit heures et midi.",
                ],
            },
            "resume": ("lassen + infinitif sans zu exprime « faire faire » ou "
                       "« laisser », selon que l'action est accomplie par "
                       "quelqu'un d'autre ou non. sich lassen + infinitif "
                       "exprime la possibilité. Au parfait, lassen reste à "
                       "l'infinitif : Ich habe es reparieren lassen. La "
                       "personne concernée se met au datif : Ich lasse mir die "
                       "Haare schneiden."),
            "essentiel": [
                "lassen + infinitif : jamais de zu.",
                "Deux sens : laisser (je laisse partir) et faire faire (je fais réparer).",
                "sich lassen = pouvoir être : Das lässt sich lösen.",
                "Parfait : Ich habe es reparieren lassen (lassen reste infinif).",
                "Personne concernée au datif : Ich lasse mir die Haare schneiden.",
            ],
        },
        {
            "cle": "m02-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Folgen ausdrücken",
            "titre_fr": "Exprimer la conséquence",
            "objectifs": [
                "Distinguer deshalb, deswegen, darum et daher.",
                "Construire sodass et so … dass sans confondre les deux.",
                "Maîtriser l'inversion après un adverbe de conséquence.",
                "Éviter d'accumuler deux marqueurs dans la même phrase.",
            ],
            "intro": ("Quatre mots pour une seule idée : **deshalb, deswegen, "
                      "darum, daher** signifient tous « c'est pourquoi ». Ils "
                      "sont interchangeables la plupart du temps, mais leur "
                      "construction obéit à une règle stricte : ils occupent la "
                      "position 1 et **poussent le sujet après le verbe**. "
                      "C'est ce renversement qui trahit les francophones."),
            "explication": [
                {"titre": "1. L'inversion, règle absolue",
                 "texte": ("Un adverbe en position 1 ne peut pas être suivi du "
                           "sujet. *Der Bus fällt aus, deshalb **nehme ich** "
                           "den Zug* — jamais *~~deshalb ich nehme~~*. Le "
                           "français dit « c'est pourquoi je prends », l'ordre "
                           "naturel ; l'allemand inversé.")},
                {"titre": "2. Les quatre synonymes",
                 "texte": ("**deshalb** et **deswegen** sont les plus fréquents "
                           "à l'oral. **darum** est courant à l'écrit "
                           "journalistique. **daher** appartient au registre "
                           "soutenu. Tous quatre expriment la conséquence "
                           "d'une cause exprimée juste avant.")},
                {"titre": "3. sodass : la conséquence comme subordonnée",
                 "texte": ("**sodass** (ou *so dass*) introduit une "
                           "subordonnée : le verbe va à la fin. *Ich habe "
                           "lange gespart, sodass ich mir jetzt ein Auto "
                           "kaufen kann.* On l'emploie quand la conséquence "
                           "est une observation, non une intention.")},
                {"titre": "4. so … dass : avec un adjectif",
                 "texte": ("Quand la conséquence découle d'un **degré**, on "
                           "emploie **so + adjectif + dass** : *Es war so "
                           "kalt, dass wir nicht schwimmen konnten.* Ne pas "
                           "confondre avec sodass, qui relie deux propositions "
                           "entières sans adjectif intermédiaire.")},
                {"titre": "5. Le piège du cumul",
                 "texte": ("Une cause, une conséquence, un connecteur. "
                           "*~~Weil er krank ist, deshalb kommt er nicht~~* "
                           "est fautif deux fois : weil ouvre une "
                           "subordonnée, deshalb une principale. Deux "
                           "connecteurs de la même chaîne ne cohabitent pas.")},
            ],
            "comparaison_fr": ("Le français marque la conséquence par « donc », "
                               "« c'est pourquoi », « si bien que ». L'allemand "
                               "choisit selon la structure : adverbe + "
                               "inversion (deshalb), subordonnée avec verbe à "
                               "la fin (sodass), ou corrélation avec adjectif "
                               "(so … dass). Le français n'impose pas "
                               "l'inversion, d'où la faute."),
            "erreurs": [
                {"faux": "Der Bus fällt aus, deshalb ich nehme den Zug.",
                 "juste": "Der Bus fällt aus, deshalb nehme ich den Zug.",
                 "pourquoi": ("L'adverbe en position 1 impose l'inversion : le "
                              "sujet passe après le verbe conjugué.")},
                {"faux": "Es war so kalt, sodass wir nicht schwimmen konnten.",
                 "juste": "Es war so kalt, dass wir nicht schwimmen konnten.",
                 "pourquoi": ("Avec un adjectif, la corrélation est so … dass. "
                              "sodass relie deux propositions complètes, sans "
                              "adjectif.")},
                {"faux": "Weil es regnet, deshalb bleiben wir hier.",
                 "juste": "Weil es regnet, bleiben wir hier.",
                 "pourquoi": ("weil contient déjà la causalité : ajouter "
                              "deshalb est redondant et interdit.")},
                {"faux": "Ich habe gespart, sodass ich kaufen kann ein Auto.",
                 "juste": "Ich habe gespart, sodass ich mir ein Auto kaufen kann.",
                 "pourquoi": ("sodass ouvre une subordonnée : le verbe reste à "
                              "la fin, rien ne vient après.")},
            ],
            "exceptions": [
                "**darum** a aussi le sens de « autour de cela » dans d'autres "
                "contextes : *Es geht darum, …* (il s'agit de …).",
                "**folglich** et **infolgedessen** expriment la conséquence "
                "dans un registre scientifique.",
                "À l'oral, on entend souvent **deswegen** expédié en fin de "
                "proposition ; c'est possible mais change la construction : "
                "*Ich nehme den Zug deswegen* est correct, mais moins courant.",
            ],
            "vocabulaire": [
                ["deshalb", "", "c'est pourquoi", "Es regnet, deshalb bleiben wir drinnen.",
                 "Il pleut, c'est pourquoi nous restons à l'intérieur."],
                ["deswegen", "", "pour cette raison", "Der Zug hat Verspätung, deswegen komme ich später.",
                 "Le train est en retard, pour cette raison j'arrive plus tard."],
                ["darum", "", "c'est pourquoi", "Die Wohnung ist klein, darum suchen wir eine größere.",
                 "L'appartement est petit, c'est pourquoi nous en cherchons un plus grand."],
                ["daher", "", "d'où, par conséquent", "Er hat viel gelernt, daher hat er bestanden.",
                 "Il a beaucoup appris, par conséquent il a réussi."],
                ["sodass", "", "de sorte que, si bien que", "Sie hat früh gebucht, sodass sie günstig fliegt.",
                 "Elle a réservé tôt, si bien qu'elle vole bon marché."],
                ["die Folge, -n", "", "la conséquence", "Die Folgen der Entscheidung waren groß.",
                 "Les conséquences de la décision ont été grandes."],
                ["die Ursache, -n", "", "la cause", "Was war die Ursache des Problems?",
                 "Quelle était la cause du problème ?"],
                ["verursachen", "verursachte, hat verursacht", "causer, provoquer",
                 "Der Sturm hat große Schäden verursacht.",
                 "La tempête a causé de grands dégâts."],
                ["der Grund", "-, -ü+e", "la raison", "Aus diesem Grund bleibe ich hier.",
                 "Pour cette raison, je reste ici."],
                ["die Wirkung, -en", "", "l'effet", "Das Medikament hat eine schnelle Wirkung.",
                 "Le médicament a un effet rapide."],
                ["folglich", "", "par conséquent", "Ich habe keinen Termin, folglich musste ich warten.",
                 "Je n'avais pas de rendez-vous, par conséquent j'ai dû attendre."],
                ["die Konsequenz, -en", "", "la conséquence (choisie)", "Er hat die Konsequenzen akzeptiert.",
                 "Il a accepté les conséquences."],
                ["zur Folge haben", "", "avoir pour conséquence",
                 "Der Streik hat viele Verspätungen zur Folge.",
                 "La grève a pour conséquence de nombreux retards."],
                ["dementsprechend", "", "en conséquence, conformément",
                 "Die Preise sind hoch, dementsprechend ist die Qualität.",
                 "Les prix sont élevés, la qualité l'est en conséquence."],
            ],
            "familles": [
                {"titre": "die Folge — la conséquence",
                 "liste": [("die Folge", "la conséquence"), ("folgen", "suivre"),
                           ("folglich", "par conséquent"),
                           ("infolgedessen", "en conséquence")]},
                {"titre": "die Ursache — la cause",
                 "liste": [("die Ursache", "la cause"), ("verursachen", "causer"),
                           ("ursprünglich", "à l'origine")]},
            ],
            "synonymes": [
                ("deshalb", "deswegen", "c'est pourquoi — interchangeables en "
                 "langue courante"),
                ("darum", "daher", "c'est pourquoi / par conséquent — daher "
                 "plus soutenu"),
                ("die Folge", "die Konsequenz", "la conséquence subie / la "
                 "conséquence assumée"),
            ],
            "antonymes": [
                ("die Folge", "die Ursache", "la conséquence / la cause"),
                ("deshalb", "weil", "c'est pourquoi / parce que"),
                ("verursachen", "verhindern", "causer / empêcher"),
            ],
            "expressions": [
                ["Das hat Konsequenzen.", "Cela aura des conséquences.", "Formule d'avertissement."],
                ["Es geht darum, dass …", "Il s'agit de …", "Autre emploi de darum."],
                ["Für dich ist es deshalb wichtig, …", "C'est pourquoi il est important pour toi de …", "Enchaînement typique d'un commentaire."],
                ["Die Ursache liegt darin, dass …", "La cause réside dans le fait que …", "Structure argumentative de niveau B1+."],
                ["Also musste ich eine Entscheidung treffen.", "J'ai donc dû prendre une décision.", "« Also » remplit souvent le rôle de deshalb à l'oral."],
            ],
            "dialogue": {
                "titre": "Der Lieferdienst",
                "presentation": ("Deux colocataires, Miora et Andry, attendent "
                                 "une livraison qui n'arrive pas."),
                "de": [
                    "Miora: Die Lieferung ist schon zwei Stunden unterwegs, deshalb rufe ich den Dienst an.",
                    "Andry: Gut. Sag mir Bescheid, was sie sagen.",
                    "Miora: Der Fahrer hat Verspätung, deswegen kommt er erst um acht.",
                    "Andry: Dann müssen wir unsere Pläne ändern. Sodass wir heute Abend nicht ausgehen können?",
                    "Miora: Ja, leider. Das Restaurant war so voll, dass wir ohnehin kaum einen Tisch bekämen.",
                    "Andry: Stimmt. Darum bestellen wir lieber hier.",
                    "Miora: Ich habe deshalb schon angekündigt, dass wir zu Hause essen.",
                    "Andry: Perfekt. Das hat den Vorteil, dass es günstiger wird.",
                ],
                "fr": [
                    "Miora : La livraison est en route depuis deux heures, c'est pourquoi j'appelle le service.",
                    "Andry : Bien. Fais-moi signe quand tu sauras ce qu'ils disent.",
                    "Miora : Le conducteur a du retard, pour cette raison il n'arrive qu'à huit heures.",
                    "Andry : Alors nous devons changer nos plans. Si bien que nous ne pouvons pas sortir ce soir ?",
                    "Miora : Oui, malheureusement. Le restaurant était tellement plein que nous aurions de toute façon eu du mal à avoir une table.",
                    "Andry : C'est vrai. C'est pourquoi nous ferions mieux de commander ici.",
                    "Miora : J'ai donc déjà annoncé que nous mangerons à la maison.",
                    "Andry : Parfait. Cela a l'avantage de coûter moins cher.",
                ],
            },
            "resume": ("deshalb, deswegen, darum et daher sont des adverbes de "
                       "conséquence : position 1, inversion du sujet. sodass "
                       "introduit une subordonnée à verbe final. so + adjectif + "
                       "dass relie un degré à sa conséquence. On n'emploie "
                       "jamais deux marqueurs de la même chaîne cause-conséquence."),
            "essentiel": [
                "deshalb / deswegen / darum / daher : adverbe en 1, verbe en 2.",
                "sodass : subordonnée, verbe à la fin.",
                "so + adjectif + dass : quand il y a un degré.",
                "Jamais weil … deshalb dans la même phrase.",
                "Une cause, une conséquence, un seul connecteur.",
            ],
        },
        {
            "cle": "m02-l03",
            "ordre": 3,
            "minutes": 30,
            "titre_de": "Der Genitiv",
            "titre_fr": "Le génitif",
            "objectifs": [
                "Former le génitif des articles, des adjectifs et des noms.",
                "Employer le génitif pour exprimer l'appartenance.",
                "Reconnaître les prépositions qui le gouvernent : wegen, trotz, während, statt.",
                "Décider entre génitif et von + datif.",
            ],
            "intro": ("Le génitif fait peur parce que le français l'a presque "
                      "perdu : on dit « le livre **de** Paul » avec de + nom, "
                      "sans terminaison. L'allemand, lui, **modifie** l'article "
                      "et souvent le nom. La bonne nouvelle : les formes sont "
                      "régulières, et trois prépositions très utiles — wegen, "
                      "trotz, während — l'emploient constamment."),
            "explication": [
                {"titre": "1. Les articles au génitif",
                 "texte": ("**masculin** : des (der → des), **neutre** : des, "
                           "**féminin** : der, **pluriel** : der. "
                           "*das Auto **des** Mannes*, *das Auto **der** Frau*, "
                           "*die Autos **der** Kinder*. Attention : le féminin "
                           "et le pluriel ont la même forme (der).")},
                {"titre": "2. La terminaison du nom masculin et neutre",
                 "texte": ("Au génitif, les noms masculins et neutres prennent "
                           "**-s** ou **-es**. On choisit -es après une "
                           "syllabe brève ou terminée par une sifflante : "
                           "*des Mann**es***, *des Kind**es***, mais *des "
                           "Auto**s***. Les noms en -e prennent -s : *des "
                           "Kunde**s***.")},
                {"titre": "3. Le génitif saxon et le génitif de possession",
                 "texte": ("L'allemand n'a pas de « de » : il place le "
                           "possesseur **après** l'objet possédé, au génitif. "
                           "*Das Haus meines Bruders* (la maison de mon frère). "
                           "Quand le possesseur est un nom propre, on utilise "
                           "souvent **von** : *das Haus von Anna* — plus "
                           "naturel à l'oral.")},
                {"titre": "4. Les prépositions du génitif",
                 "texte": ("**wegen** (à cause de), **trotz** (malgré), "
                           "**während** (pendant), **statt / anstatt** (au lieu "
                           "de), **außerhalb** (en dehors de), **innerhalb** "
                           "(à l'intérieur de). *Wegen **des Regens***, *trotz "
                           "**der Kälte***, *während **des Kurses***.")},
                {"titre": "5. Le génitif sans article",
                 "texte": ("Quand aucun article ne précède, l'adjectif prend la "
                           "marque forte : *trotz **schlechten Wetters***. Et "
                           "certains noms masculins faibles (n-Deklination) "
                           "prennent -en : *wegen **des Studenten***.")},
            ],
            "comparaison_fr": ("Le français marque la possession par « de » "
                               "invariable. L'allemand marque l'article (des, "
                               "der) et souvent le nom (-s, -es). L'erreur "
                               "classique du francophone est d'oublier la "
                               "terminaison du nom : *das Auto des Mann* au "
                               "lieu de *des Mannes*."),
            "erreurs": [
                {"faux": "Das ist das Haus von meiner Schwester Bruder.",
                 "juste": "Das ist das Haus des Bruders meiner Schwester.",
                 "pourquoi": ("La possession se rend par le génitif, et le "
                              "déterminant précède le possédé. On évite "
                              "d'empiler deux « von ».")},
                {"faux": "Wegen dem Regen bleiben wir zu Hause.",
                 "juste": "Wegen des Regens bleiben wir zu Hause.",
                 "pourquoi": ("wegen gouverne le **génitif**. La forme « wegen "
                              "dem » s'entend à l'oral très relâché, mais est "
                              "fausse à l'écrit.")},
                {"faux": "Das Auto des Mann fährt schnell.",
                 "juste": "Das Auto des Mannes fährt schnell.",
                 "pourquoi": ("Au génitif, le nom masculin ou neutre prend une "
                              "terminaison : -s ou -es.")},
                {"faux": "Trotz der Kälte, wir sind rausgegangen.",
                 "juste": "Trotz der Kälte sind wir rausgegangen.",
                 "pourquoi": ("Le complément en position 1 entraîne "
                              "l'inversion : le verbe vient ensuite.")},
            ],
            "exceptions": [
                "**Während** suivi du datif arrive dans la langue orale "
                "courante (*während dem Essen*), mais le génitif reste la "
                "norme à l'écrit.",
                "**Wegen** en fin de proposition (postposition) reste au "
                "génitif : *des Wetters wegen*.",
                "**Statt** peut être suivi d'un infinitif : *statt zu "
                "arbeiten* (au lieu de travailler).",
                "Les noms propres en -s prennent une apostrophe : *Das ist "
                "Anna's Buch* — l'usage admet *Annas Buch* sans apostrophe.",
            ],
            "vocabulaire": [
                ["wegen", "", "à cause de (+ génitif)", "Wegen des Sturms bleiben die Fähren im Hafen.",
                 "À cause de la tempête, les ferries restent au port."],
                ["trotz", "", "malgré (+ génitif)", "Trotz der Kälte war die Wanderung schön.",
                 "Malgré le froid, la randonnée était belle."],
                ["während", "", "pendant (+ génitif)", "Während des Kurses darf man nicht telefonieren.",
                 "Pendant le cours, on ne peut pas téléphoner."],
                ["statt / anstatt", "", "au lieu de (+ génitif)", "Statt eines Autos kaufe ich ein Fahrrad.",
                 "Au lieu d'une voiture, j'achète un vélo."],
                ["außerhalb", "", "en dehors de", "Außerhalb der Stadt ist es ruhiger.",
                 "En dehors de la ville, c'est plus calme."],
                ["innerhalb", "", "à l'intérieur de", "Innerhalb einer Woche antworten wir.",
                 "Nous répondons sous une semaine."],
                ["der Besitzer, -", "", "le propriétaire", "Der Besitzer des Hauses wohnt im Erdgeschoss.",
                 "Le propriétaire de la maison habite au rez-de-chaussée."],
                ["die Eigenschaft, -en", "", "la propriété, la qualité", "Die Eigenschaften des Geräts sind gut.",
                 "Les qualités de l'appareil sont bonnes."],
                ["die Größe, -n", "", "la taille", "Die Größe des Zimmers ist ausreichend.",
                 "La taille de la chambre est suffisante."],
                ["der Preis, -e", "", "le prix", "Die Preise der Wohnungen sind gestiegen.",
                 "Les prix des appartements ont augmenté."],
                ["die Qualität, -en", "", "la qualité", "Die Qualität des Essens war ausgezeichnet.",
                 "La qualité de la nourriture était excellente."],
                ["die Anschaffung, -en", "", "l'acquisition", "Die Anschaffung eines neuen Geräts lohnt sich.",
                 "L'acquisition d'un nouvel appareil vaut la peine."],
                ["der Grund", "-, -ü+e", "la raison, le terrain", "Das Grundstück des Nachbarn ist groß.",
                 "Le terrain du voisin est grand."],
                ["die Erlaubnis, -se", "", "l'autorisation", "Ohne Erlaubnis des Vermieters ist das nicht erlaubt.",
                 "Ce n'est pas permis sans l'autorisation du bailleur."],
            ],
            "familles": [
                {"titre": "der Besitz — la possession",
                 "liste": [("der Besitz", "la possession"), ("besitzen", "posséder"),
                           ("der Besitzer", "le propriétaire"),
                           ("besitzlos", "sans possession")]},
                {"titre": "die Größe — la taille",
                 "liste": [("die Größe", "la taille"), ("groß", "grand"),
                           ("größer", "plus grand"), ("vergrößern", "agrandir")]},
            ],
            "synonymes": [
                ("wegen", "aufgrund", "à cause de / en raison de — aufgrund "
                 "est plus administratif"),
                ("trotz", "ungeachtet", "malgré — ungeachtet est très formel"),
                ("der Besitzer", "der Eigentümer", "le possesseur / le "
                 "propriétaire légal"),
            ],
            "antonymes": [
                ("trotz", "dank", "malgré / grâce à"),
                ("innerhalb", "außerhalb", "à l'intérieur / à l'extérieur"),
                ("der Besitzer", "der Mieter", "le propriétaire / le locataire"),
            ],
            "expressions": [
                ["Wegen Umbau geschlossen", "Fermé pour cause de travaux", "Panneau très fréquent dans la rue."],
                ["Während der Fahrt bitte nicht aufstehen.", "Ne pas se lever pendant le trajet.", "Annonce de train."],
                ["Trotz aller Bemühungen …", "Malgré tous les efforts …", "Formule d'écrit argumentatif."],
                ["Das ist Sache des Chefs.", "C'est l'affaire du patron.", "Le génitif sans article, avec l'adjectif fort."],
                ["Anstatt zu klagen, handle lieber.", "Au lieu de te plaindre, agis plutôt.", "statt + infinitif."],
            ],
            "dialogue": {
                "titre": "Wegen des Umzugs",
                "presentation": ("Haja doit changer d'appartement en raison de "
                                 "son nouveau travail. Il appelle sa future "
                                 "agence immobilière."),
                "de": [
                    "Haja: Guten Tag, ich rufe wegen der Wohnung in der Bahnhofstraße an.",
                    "Agentur: Guten Tag. Die Wohnung des Hauses im zweiten Stock ist noch frei.",
                    "Haja: Sehr gut. Wie hoch ist die Miete innerhalb der ersten sechs Monate?",
                    "Agentur: Das sind 720 Euro monatlich, Nebenkosten des Gebäudes nicht inbegriffen.",
                    "Haja: Und trotz der Nebenkosten ist das ein guter Preis.",
                    "Agentur: Ja, wegen der Lage am Park ist die Wohnung begehrt.",
                    "Haja: Während der Besichtigung am Samstag könnte ich die Papiere mitbringen.",
                    "Agentur: Perfekt. Bringen Sie bitte einen Nachweis des Einkommens mit.",
                ],
                "fr": [
                    "Haja : Bonjour, j'appelle au sujet de l'appartement de la Bahnhofstraße.",
                    "Agence : Bonjour. L'appartement de l'immeuble au deuxième étage est encore libre.",
                    "Haja : Très bien. Quel est le loyer pendant les six premiers mois ?",
                    "Agence : Cela fait 720 euros par mois, les charges de l'immeuble non comprises.",
                    "Haja : Et malgré les charges, c'est un bon prix.",
                    "Agence : Oui, en raison de la situation près du parc, l'appartement est recherché.",
                    "Haja : Pendant la visite de samedi, je pourrais apporter les papiers.",
                    "Agence : Parfait. Apportez aussi une preuve de vos revenus.",
                ],
            },
            "resume": ("Le génitif marque la possession : des / der pour l'article, "
                       "-s ou -es pour le nom masculin et neutre. Les "
                       "prépositions wegen, trotz, während, statt et außerhalb "
                       "gouvernent le génitif. Sans article, l'adjectif prend "
                       "la marque forte (trotz schlechten Wetters). Le "
                       "complément en tête entraîne l'inversion."),
            "essentiel": [
                "Génitif : des (m./n.), der (f./pl.).",
                "Nom masculin ou neutre : -s ou -es (des Mannes, des Autos).",
                "wegen, trotz, während, statt + génitif.",
                "Sans article : adjectif fort (trotz schlechten Wetters).",
                "Complément en position 1 → inversion du sujet.",
            ],
        },
        {
            "cle": "m02-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Kaufen, reklamieren, Werbung verstehen",
            "titre_fr": "Acheter, réclamer, comprendre la publicité",
            "objectifs": [
                "Mener une réclamation orale et écrire une réclamation.",
                "Comprendre les conditions de vente (Umtausch, Garantie, Rückgabe).",
                "Comparer des publicités et repérer les procédés de persuasion.",
                "Exprimer un avis nuancé sur la publicité.",
            ],
            "intro": ("Savoir réclamer est une compétence de survie : le colis "
                      "n'arrive pas, l'appareil tombe en panne à trois mois, le "
                      "prix affiché n'est pas celui de la caisse. Cette leçon "
                      "donne la langue de la réclamation — et, pour aller plus "
                      "loin, les outils pour démonter une publicité."),
            "explication": [
                {"titre": "1. Réclamer : les quatre phrases indispensables",
                 "texte": ("**Ich möchte reklamieren** (je voudrais réclamer) ; "
                           "**Das Gerät ist defekt** (l'appareil est "
                           "défectueux) ; **Ich habe einen Anspruch auf "
                           "Garantie** (j'ai droit à la garantie) ; **Ich bitte "
                           "um einen Umtausch** (je demande un échange). Ces "
                           "quatre phrases suffisent à régler la plupart des "
                           "situations.")},
                {"titre": "2. Umtausch, Rückgabe, Garantie, Gewährleistung",
                 "texte": ("**Umtausch** : échange d'un article. **Rückgabe / "
                           "Rückgaberecht** : droit de rétractation (14 jours "
                           "souvent). **Garantie** : garantie commerciale du "
                           "fabricant. **Gewährleistung** : garantie légale "
                           "due par le vendeur — c'est elle qui s'applique "
                           "pendant 2 ans en Allemagne.")},
                {"titre": "3. Lire une publicité : les cinq procédés",
                 "texte": ("Les **superlatifs** (der beste, der günstigste), "
                           "les **impératifs** (Greifen Sie zu!), les "
                           "**réductions fictives** (–50 % sur un prix "
                           "gonflé), le **témoignage** (Ich habe abgenommen, "
                           "meine Familie auch), et l'**urgence** (nur noch "
                           "heute). Les repérer, c'est arrêter d'être "
                           "influencé.")},
                {"titre": "4. Comparer deux offres",
                 "texte": ("Les comparatifs de la publicité : *günstiger, "
                           "schneller, besser, kleiner*. Attention : "
                           "**günstig** signifie « bon marché », **billig** "
                           "peut être péjoratif (de mauvaise qualité). En "
                           "suisse, **gratis** devient souvent **gratuit** — "
                           "mais à l'examen de Goethe, on répond en allemand "
                           "standard.")},
                {"titre": "5. Donner son avis sur la publicité",
                 "texte": ("Les amorces : *Ich finde es übertrieben, wenn …* ; "
                           "*Meiner Meinung nach …* ; *Einerseits ist es "
                           "nützlich, andererseits wird man manipuliert.* "
                           "Structurer en deux temps — avantage, inconvénient "
                           "— correspond exactement au commentaire demandé à "
                           "l'épreuve écrite.")},
            ],
            "comparaison_fr": ("Le français dit « réclamer » pour demander "
                               "réparation ; l'allemand distingue "
                               "*reklamieren* (signaler un défaut à "
                               "l'occasion d'un achat) et *sich beschweren* "
                               "(se plaindre d'un comportement). Le premier "
                               "est commercial, le second relationnel."),
            "erreurs": [
                {"faux": "Ich möchte beschweren das Gerät.",
                 "juste": "Ich möchte das Gerät reklamieren.",
                 "pourquoi": ("Pour un défaut d'article, le verbe est "
                              "reklamieren. sich beschweren concerne le "
                              "comportement de quelqu'un, et se construit avec "
                              "über + accusatif.")},
                {"faux": "Ich habe gekauft das Handy vor drei Monaten.",
                 "juste": "Ich habe das Handy vor drei Monaten gekauft.",
                 "pourquoi": ("Au passé composé, le participe reste à la fin, "
                              "après les compléments de temps.")},
                {"faux": "Das ist der günstigste Preis als in anderen Läden.",
                 "juste": "Das ist der günstigste Preis im Vergleich zu anderen Läden.",
                 "pourquoi": ("Un superlatif ne se combine pas avec als. On "
                              "emploie im Vergleich zu.")},
                {"faux": "Ich bin einverstanden mit der Werbung nicht.",
                 "juste": "Ich bin mit der Werbung nicht einverstanden.",
                 "pourquoi": ("nicht précède l'élément qu'il nie ; ici, "
                              "c'est le groupe prépositionnel qu'on nie.")},
            ],
            "exceptions": [
                "En Allemagne, le délai de rétractation est de **14 jours** "
                "pour un achat à distance (Widerrufsrecht), distinct de la "
                "Gewährleistung de 24 mois.",
                "**Gutschrift** : avoir, note de crédit ; **Nachnahme** : "
                "paiement à la livraison ; **Lieferzeit** : délai de livraison "
                "— trois mots à connaître dans un bon de commande.",
                "**Umtausch ausgeschlossen** signifie « ni repris ni échangé » — "
                "mention à repérer avant de payer.",
            ],
            "vocabulaire": [
                ["reklamieren", "reklamierte, hat reklamiert", "réclamer (un article)",
                 "Ich reklamiere den defekten Drucker.",
                 "Je réclame l'imprimante défectueuse."],
                ["sich beschweren über", "beschwerte sich, hat sich beschwert", "se plaindre de",
                 "Ich beschwere mich über die Lieferzeit.",
                 "Je me plains du délai de livraison."],
                ["der Umtausch", "(-s, -e)", "l'échange",
                 "Umtausch ist innerhalb von zwei Wochen möglich.",
                 "L'échange est possible sous deux semaines."],
                ["die Rückgabe", "", "le retour, la restitution",
                 "Die Rückgabe ist kostenlos.",
                 "Le retour est gratuit."],
                ["die Garantie, -n", "", "la garantie (fabricant)",
                 "Die Garantie beträgt zwei Jahre.",
                 "La garantie est de deux ans."],
                ["die Gewährleistung", "", "la garantie légale",
                 "Die Gewährleistung gilt für zwei Jahre.",
                 "La garantie légale s'applique pendant deux ans."],
                ["der Beleg, -e", "", "le justificatif, le ticket",
                 "Ohne Beleg kein Umtausch.",
                 "Pas d'échange sans justificatif."],
                ["die Rechnung, -en", "", "la facture",
                 "Die Rechnung habe ich per E-Mail bekommen.",
                 "J'ai reçu la facture par e-mail."],
                ["die Werbung", "", "la publicité",
                 "Die Werbung im Fernsehen ist oft übertrieben.",
                 "La publicité à la télévision est souvent exagérée."],
                ["die Anzeige, -n", "", "l'annonce",
                 "Die Anzeige verspricht mehr, als sie hält.",
                 "L'annonce promet plus qu'elle ne tient."],
                ["die Lieferung, -en", "", "la livraison",
                 "Die Lieferung dauert fünf Werktage.",
                 "La livraison prend cinq jours ouvrés."],
                ["die Lieferzeit, -en", "", "le délai de livraison",
                 "Die Lieferzeit beträgt zehn Tage.",
                 "Le délai de livraison est de dix jours."],
                ["übertrieben", "übertriebener, am übertriebensten", "exagéré",
                 "Die Werbung ist total übertrieben.",
                 "La publicité est complètement exagérée."],
                ["glaubwürdig", "glaubwürdiger, am glaubwürdigsten", "crédible",
                 "Ich finde die Werbung nicht glaubwürdig.",
                 "Je ne trouve pas la publicité crédible."],
                ["sich lohnen", "lohnte sich, hat sich gelohnt", "valoir la peine",
                 "Der Umtausch hat sich gelohnt.",
                 "L'échange en valait la peine."],
            ],
            "familles": [
                {"titre": "die Werbung — la publicité",
                 "liste": [("die Werbung", "la publicité"), ("werben", "faire de la publicité"),
                           ("der Werbespot", "le spot publicitaire"),
                           ("der Werbebrief", "le publipostage")]},
                {"titre": "die Lieferung — la livraison",
                 "liste": [("die Lieferung", "la livraison"), ("liefern", "livrer"),
                           ("der Lieferant", "le fournisseur"),
                           ("die Lieferzeit", "le délai")]},
            ],
            "synonymes": [
                ("reklamieren", "beanstanden", "réclamer / contester — "
                 "beanstanden est plus formel"),
                ("das Geschäft", "der Laden", "le commerce / la boutique"),
                ("übertrieben", "überspitzt", "exagéré — nuances proches"),
            ],
            "antonymes": [
                ("die Werbung", "die Information", "la publicité / l'information"),
                ("glaubwürdig", "unglaubwürdig", "crédible / peu crédible"),
                ("der Umtausch", "der Verkauf", "l'échange / la vente"),
            ],
            "expressions": [
                ["Ich möchte reklamieren.", "Je voudrais faire une réclamation.", "Phrase d'ouverture au service client."],
                ["Ich habe einen Anspruch auf …", "J'ai droit à …", "Formule juridique utile."],
                ["Ohne Beleg kein Umtausch.", "Pas d'échange sans ticket.", "Ce que répond le vendeur."],
                ["Ich werde die Stiftung Warentest prüfen.", "Je vais consulter le test Stiftung Warentest.", "L'équivalent allemand de 60 Millions de consommateurs."],
                ["Das ist reine Werbung.", "C'est de la pure publicité.", "Formule pour dénoncer un argument creux."],
            ],
            "dialogue": {
                "titre": "Die Reklamation",
                "presentation": ("Sitra rapporte un téléphone acheté trois mois "
                                 "plus tôt ; il ne s'allume plus. Elle s'explique "
                                 "avec la vendeuse."),
                "de": [
                    "Sitra: Guten Tag, ich möchte dieses Handy reklamieren. Es funktioniert seit einer Woche nicht mehr.",
                    "Verkäuferin: Haben Sie den Beleg dabei?",
                    "Sitra: Ja, hier ist die Rechnung. Ich habe es vor drei Monaten gekauft.",
                    "Verkäuferin: Dann gilt die Gewährleistung, weil das Gerät jünger als zwei Jahre ist.",
                    "Sitra: Ich bitte um einen Umtausch, wegen der langen Wartezeit.",
                    "Verkäuferin: Ein Umtausch ist möglich, sodass Sie sofort ein neues Gerät haben.",
                    "Sitra: Danke. Obwohl ich die Verpackung nicht mehr habe, ist das kein Problem?",
                    "Verkäuferin: Nein, der Beleg ist wichtiger als die Verpackung.",
                ],
                "fr": [
                    "Sitra : Bonjour, je voudrais réclamer ce téléphone. Il ne fonctionne plus depuis une semaine.",
                    "La vendeuse : Avez-vous le justificatif ?",
                    "Sitra : Oui, voici la facture. Je l'ai acheté il y a trois mois.",
                    "La vendeuse : Alors la garantie légale s'applique, car l'appareil a moins de deux ans.",
                    "Sitra : Je demande un échange, en raison de la longue attente.",
                    "La vendeuse : L'échange est possible, de sorte que vous aurez tout de suite un appareil neuf.",
                    "Sitra : Merci. Bien que je n'aie plus l'emballage, ce n'est pas un problème ?",
                    "La vendeuse : Non, le justificatif compte plus que l'emballage.",
                ],
            },
            "resume": ("Une réclamation s'ouvre par *Ich möchte reklamieren* et "
                       "s'appuie sur le Beleg. La Gewährleistung (garantie "
                       "légale, 2 ans) est distincte de la Garantie du "
                       "fabricant. Dans une publicité, on repère superlatifs, "
                       "impératifs, fausses réductions et appels à l'urgence. "
                       "Un avis se construit en deux temps : avantage, puis "
                       "inconvénient."),
            "essentiel": [
                "reklamieren = signaler un défaut d'article ; sich beschweren = se plaindre de quelqu'un.",
                "Gewährleistung (légale, 2 ans) ≠ Garantie (fabricant).",
                "Umtausch / Rückgabe : échange / retour.",
                "Publicité : superlatifs, impératifs, urgence, témoignages.",
                "Avis structuré = avantage + inconvénient.",
            ],
        },
    ],
})


MODULES.append({
    "cle": "m03",
    "numero": 3,
    "titre_de": "Veränderungen",
    "titre_fr": "Changements",
    "resume_fr": ("Comprendre des récits de vie, raconter le passé, parler du "
                  "bonheur, situer dans le temps, comprendre une émission de "
                  "radio, décrire un objet ou un événement, parler des bonnes "
                  "manières."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 3 « Veränderungen » (p. 28-37)",
    "grammaire": ("Präteritum · Zeitangaben: Präpositionen mit Dativ und Genitiv"),
    "lecons": [
        {
            "cle": "m03-l01",
            "ordre": 1,
            "minutes": 32,
            "titre_de": "Das Präteritum",
            "titre_fr": "Le prétérit",
            "objectifs": [
                "Conjuguer les verbes faibles et forts au prétérit.",
                "Choisir entre prétérit et passé composé.",
                "Employer le prétérit des verbes de modalité.",
                "Raconter au passé en mélangeant les deux temps.",
            ],
            "intro": ("Le prétérit est le temps du **récit écrit** et de la "
                      "narration à l'oral. Le français l'a presque abandonné "
                      "au profit du passé composé ; l'allemand le garde, "
                      "surtout pour *sein*, *haben*, les modaux et dans un "
                      "récit suivi. C'est aussi le temps des contes — donc "
                      "celui qu'on rencontre le plus en lisant."),
            "explication": [
                {"titre": "1. Verbes faibles : une seule terminaison",
                 "texte": ("Radical + **-te** + terminaison : *machen* → ich "
                           "machte, du machtest, er machte, wir machten, ihr "
                           "machtet, sie machten. Pour les radicaux en -t ou "
                           "-d, on intercale un e : *arbeiten* → ich "
                           "arbeit**e**te.")},
                {"titre": "2. Verbes forts : le radical change",
                 "texte": ("Pas de règle unique, mais des séries : *gehen* → "
                           "ging, *kommen* → kam, *sehen* → sah, *finden* → "
                           "fand, *sprechen* → sprach. La 1ʳᵉ et la 3ᵉ "
                           "personne du singulier **n'ont pas de "
                           "terminaison** : *ich ging*, *er ging*.")},
                {"titre": "3. Prétérit ou parfait ?",
                 "texte": ("Le **prétérit** domine à l'écrit et pour *sein*, "
                           "*haben*, les modaux et les verbes comme *geben*, "
                           "*finden*, *wissen*. Le **passé composé** domine à "
                           "l'oral pour tout le reste. Dans un récit oral, on "
                           "mélange : *Ich war in Berlin und habe dort einen "
                           "Freund getroffen.*")},
                {"titre": "4. Les modaux au prétérit",
                 "texte": ("können → konnte, müssen → musste, wollen → "
                           "wollte, sollen → sollte, dürfen → durfte, mögen → "
                           "mochte. Attention à **wollte** (voulait) contre "
                           "**wollte** de *wollen* — et à **möchte** au "
                           "présent, qui n'a pas de prétérit propre.")},
                {"titre": "5. Les verbes mixtes",
                 "texte": ("Certains ajoutent -te **et** changent de voyelle : "
                           "bringen → brachte, denken → dachte, kennen → "
                           "kannte, wissen → wusste, brennen → brannte. Ils "
                           "sont peu nombreux mais très fréquents.")},
            ],
            "comparaison_fr": ("Le français oppose passé composé (oral) et "
                               "passé simple (écrit littéraire). L'allemand "
                               "fait de même entre Perfekt et Präteritum, mais "
                               "le prétérit reste **vivant à l'oral** pour "
                               "sein, haben et les modaux — d'où des phrases "
                               "comme *Ich war krank* plutôt que *Ich bin krank "
                               "gewesen*."),
            "erreurs": [
                {"faux": "Ich habe gestern müde gewesen.",
                 "juste": "Ich war gestern müde.",
                 "pourquoi": ("Avec sein, le prétérit est la forme naturelle. "
                              "Le parfait *bin gewesen* existe mais est rare.")},
                {"faux": "Ich konnte nicht kommen, weil ich habe gearbeitet.",
                 "juste": "Ich konnte nicht kommen, weil ich gearbeitet habe.",
                 "pourquoi": ("Dans une subordonnée, l'auxiliaire passe à la "
                              "fin : participe puis auxiliaire.")},
                {"faux": "Er gehte nach Hause.",
                 "juste": "Er ging nach Hause.",
                 "pourquoi": ("gehen est fort : son prétérit est ging, pas "
                              "gehte.")},
                {"faux": "Ich habe gemusst zu gehen.",
                 "juste": "Ich musste gehen.",
                 "pourquoi": ("Les modaux s'emploient au prétérit, pas au "
                              "parfait, dans un récit.")},
            ],
            "exceptions": [
                "**werden** → wurde ; **sein** → war ; **haben** → hatte ; "
                "**tun** → tat.",
                "Le prétérit de **mögen** est mochte ; le subjonctif II "
                "möchte sert de présent poli.",
                "**wissen** : ich wusste, du wusstest, er wusste — 1ʳᵉ et 3ᵉ "
                "personne identiques, comme tous les prétérits forts.",
            ],
            "vocabulaire": [
                ["die Vergangenheit", "", "le passé", "In der Vergangenheit war alles anders.",
                 "Dans le passé, tout était différent."],
                ["erleben", "erlebte, hat erlebt", "vivre, connaître (un événement)",
                 "Ich habe in Deutschland viel erlebt.",
                 "J'ai vécu beaucoup de choses en Allemagne."],
                ["das Erlebnis, -se", "", "l'expérience vécue",
                 "Das war ein tolles Erlebnis.",
                 "C'était une expérience formidable."],
                ["sich verändern", "veränderte sich, hat sich verändert", "changer (soi-même)",
                 "Die Stadt hat sich sehr verändert.",
                 "La ville a beaucoup changé."],
                ["die Veränderung, -en", "", "le changement",
                 "Die Veränderungen waren positiv.",
                 "Les changements ont été positifs."],
                ["früher", "", "autrefois", "Früher wohnte ich auf dem Land.",
                 "Autrefois, j'habitais à la campagne."],
                ["damals", "", "à l'époque", "Damals war ich noch Student.",
                 "À l'époque, j'étais encore étudiant."],
                ["inzwischen", "", "entre-temps", "Inzwischen wohne ich in der Stadt.",
                 "Entre-temps, j'habite en ville."],
                ["bereits", "", "déjà", "Er war bereits achtzehn.",
                 "Il avait déjà dix-huit ans."],
                ["plötzlich", "", "soudain", "Plötzlich klingelte das Telefon.",
                 "Soudain, le téléphone a sonné."],
                ["endlich", "", "enfin", "Endlich war der Winter vorbei.",
                 "Enfin, l'hiver était passé."],
                ["der Abschied, -e", "", "les adieux", "Der Abschied war schwer.",
                 "Les adieux ont été difficiles."],
                ["umziehen", "zog um, ist umgezogen", "déménager",
                 "Wir sind 2019 nach Antananarivo umgezogen.",
                 "Nous avons déménagé à Antananarivo en 2019."],
                ["der Umzug, -ü+e", "", "le déménagement",
                 "Der Umzug war anstrengend.",
                 "Le déménagement a été fatigant."],
                ["aufwachsen", "wuchs auf, ist aufgewachsen", "grandir",
                 "Ich bin in einem Dorf aufgewachsen.",
                 "J'ai grandi dans un village."],
            ],
            "familles": [
                {"titre": "verändern — changer",
                 "liste": [("verändern", "changer"), ("die Veränderung", "le changement"),
                           ("veränderbar", "modifiable"), ("unverändert", "inchangé")]},
                {"titre": "ziehen — tirer, déménager",
                 "liste": [("ziehen", "tirer"), ("umziehen", "déménager"),
                           ("der Umzug", "le déménagement"),
                           ("einziehen", "emménager")]},
            ],
            "synonymes": [
                ("früher", "ehemals", "autrefois — ehemals est plus formel"),
                ("damals", "zu jener Zeit", "à l'époque — la seconde est "
                 "littéraire"),
                ("sich verändern", "sich wandeln", "changer — sich wandeln "
                 "insiste sur une transformation profonde"),
            ],
            "antonymes": [
                ("früher", "heute", "autrefois / aujourd'hui"),
                ("die Vergangenheit", "die Zukunft", "le passé / l'avenir"),
                ("damals", "jetzt", "à l'époque / maintenant"),
            ],
            "expressions": [
                ["Früher war alles anders.", "Autrefois, tout était différent.", "Ouverture classique d'un récit de vie."],
                ["Das war eine schwierige Zeit.", "C'était une période difficile.", "Pour parler d'un changement douloureux."],
                ["Ich habe mich daran gewöhnt.", "Je m'y suis habitué.", "gewöhnen an + accusatif."],
                ["Es hat sich viel verändert.", "Beaucoup a changé.", "Bilan neutre d'une évolution."],
                ["Rückblickend würde ich sagen, …", "Avec le recul, je dirais que …", "Formule d'écrit B1+."],
            ],
            "dialogue": {
                "titre": "Als ich nach Deutschland kam",
                "presentation": ("Fenosoa raconte à sa collègue allemande son "
                                 "arrivée en Allemagne, il y a cinq ans."),
                "de": [
                    "Katrin: Erzähl mal, wie war es, als du nach Deutschland kamst?",
                    "Fenosoa: Ich war zweiundzwanzig und sehr aufgeregt. Damals konnte ich kaum Deutsch.",
                    "Katrin: Und wie hast du Arbeit gefunden?",
                    "Fenosoa: Zuerst arbeitete ich in einem Café. Früher hatte ich in Antananarivo Buchhaltung studiert.",
                    "Katrin: Das war sicher schwer.",
                    "Fenosoa: Ja. Obwohl ich müde war, lernte ich abends Deutsch. Nach einem Jahr fand ich eine Stelle im Büro.",
                    "Katrin: Und heute?",
                    "Fenosoa: Heute bin ich froh. Die Veränderung war groß, aber sie hat sich gelohnt.",
                ],
                "fr": [
                    "Katrin : Raconte, comment c'était quand tu es arrivé en Allemagne ?",
                    "Fenosoa : J'avais vingt-deux ans et j'étais très nerveux. À l'époque, je parlais à peine allemand.",
                    "Katrin : Et comment as-tu trouvé du travail ?",
                    "Fenosoa : D'abord j'ai travaillé dans un café. Avant, j'avais étudié la comptabilité à Antananarivo.",
                    "Katrin : Cela a sûrement été difficile.",
                    "Fenosoa : Oui. Bien que je sois fatigué, j'apprenais l'allemand le soir. Au bout d'un an, j'ai trouvé un poste au bureau.",
                    "Katrin : Et aujourd'hui ?",
                    "Fenosoa : Aujourd'hui, je suis content. Le changement a été grand, mais il en valait la peine.",
                ],
            },
            "resume": ("Le prétérit des verbes faibles : radical + -te + "
                       "terminaison. Les verbes forts changent de voyelle et "
                       "n'ont pas de terminaison aux 1ʳᵉ et 3ᵉ personnes du "
                       "singulier. Le prétérit domine à l'écrit et pour sein, "
                       "haben et les modaux ; le passé composé domine à l'oral."),
            "essentiel": [
                "Faibles : machte, machtest, machte, machten…",
                "Forts : ich ging / er ging (pas de -e).",
                "sein → war, haben → hatte, werden → wurde.",
                "Modaux au prétérit : konnte, musste, wollte, sollte, durfte.",
                "Mixtes : brachte, dachte, kannte, wusste.",
            ],
        },
        {
            "cle": "m03-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Zeitangaben",
            "titre_fr": "Indiquer le temps : prépositions au datif et au génitif",
            "objectifs": [
                "Employer in, an, um, vor, nach, seit avec le datif.",
                "Distinguer seit (durée encore en cours) et vor (moment passé).",
                "Utiliser während et innerhalb avec le génitif.",
                "Éviter les confusions courantes : vor/seit, in/im, am/ans.",
            ],
            "intro": ("Situer dans le temps est un besoin permanent : depuis "
                      "quand, il y a combien de temps, pendant combien de "
                      "temps. L'allemand répartit ces idées sur des "
                      "prépositions qui gouvernent tantôt le **datif**, "
                      "tantôt le **génitif** — et deux d'entre elles, **seit** "
                      "et **vor**, sont la source d'erreurs constantes."),
            "explication": [
                {"titre": "1. Les prépositions du datif",
                 "texte": ("**in** (dans un délai futur) : *in zwei Wochen* ; "
                           "**an** (un jour, une date) : *am Montag* ; "
                           "**um** (une heure) : *um acht Uhr* ; **vor** (il y "
                           "a) : *vor drei Jahren* ; **nach** (après) : *nach "
                           "dem Essen* ; **seit** (depuis) : *seit 2020* ; "
                           "**bei** (chez, au moment de) : *beim Essen*.")},
                {"titre": "2. seit contre vor : le piège majeur",
                 "texte": ("**seit** + datif exprime une durée **encore en "
                           "cours** : *Ich lerne seit zwei Jahren Deutsch* "
                           "(j'apprends depuis deux ans, et je continue). "
                           "**vor** + datif situe un moment **révolu** : *Ich "
                           "habe vor zwei Jahren angefangen* (j'ai commencé il "
                           "y a deux ans). Le français confond souvent les "
                           "deux dans « depuis ».")},
                {"titre": "3. Les prépositions du génitif",
                 "texte": ("**während** (pendant) : *während des Kurses* ; "
                           "**innerhalb** (dans un délai) : *innerhalb einer "
                           "Woche* ; **außerhalb** (en dehors de) : *außerhalb "
                           "der Öffnungszeiten* ; **statt** (au lieu de) ; "
                           "**wegen** et **trotz** (vus au module 2).")},
                {"titre": "4. am, im, um : les contractions",
                 "texte": ("**an + dem** = am (jour, date) ; **in + dem** = im "
                           "(mois, année, saison) : *im März*, *im Jahr 2020*, "
                           "*im Winter* ; **in + das** = ins (direction) : *ins "
                           "Kino*. Attention : *am Wochenende* mais *im "
                           "Urlaub*.")},
                {"titre": "5. Exprimer la durée",
                 "texte": ("Pour « pendant », deux solutions : **während** + "
                           "génitif (registre écrit), ou l'accusatif sans "
                           "préposition : *Ich war zwei Wochen dort* (j'y suis "
                           "resté deux semaines). Avec **für** : *für eine "
                           "Woche* (pour une semaine, dans le futur).")},
            ],
            "comparaison_fr": ("Le français utilise « depuis » pour le passé "
                               "(depuis 2020) et le présent continu (depuis "
                               "deux ans). L'allemand sépare : **seit** quand "
                               "ça dure encore, **vor** quand c'est révolu. "
                               "C'est une distinction que le français ne fait "
                               "pas, d'où un effort conscient à fournir."),
            "erreurs": [
                {"faux": "Ich lerne Deutsch vor zwei Jahren.",
                 "juste": "Ich lerne seit zwei Jahren Deutsch.",
                 "pourquoi": ("L'apprentissage dure encore : c'est seit. vor "
                              "signifierait que cela s'est passé il y a deux "
                              "ans et n'a pas continué.")},
                {"faux": "Ich habe seit zwei Jahren angefangen.",
                 "juste": "Ich habe vor zwei Jahren angefangen.",
                 "pourquoi": ("Le commencement est un point révolu : vor. "
                              "seit exigerait une action qui se poursuit.")},
                {"faux": "Während dem Kurs darf man nicht telefonieren.",
                 "juste": "Während des Kurses darf man nicht telefonieren.",
                 "pourquoi": ("während gouverne le génitif à l'écrit.")},
                {"faux": "Am nächsten Monat fahre ich nach Berlin.",
                 "juste": "Nächsten Monat fahre ich nach Berlin.",
                 "pourquoi": ("Pour un mois, pas d'article : *nächsten Monat* "
                              "seul. *Am* s'emploie pour les jours.")},
            ],
            "exceptions": [
                "**seit** peut être suivi du présent **ou** du parfait : *Ich "
                "lerne seit zwei Jahren* / *Ich habe seit zwei Jahren "
                "gelernt* — les deux sont corrects, la première insiste sur la "
                "continuité.",
                "**vor** + datif pour une durée déjà écoulée : *vor einer "
                "Stunde* (il y a une heure).",
                "**ab** + datif pour un point de départ futur : *ab Montag* "
                "(à partir de lundi).",
                "**bis** + accusatif pour une limite : *bis nächste Woche* "
                "(jusqu'à la semaine prochaine).",
            ],
            "vocabulaire": [
                ["seit", "", "depuis (durée en cours)", "Ich wohne seit 2021 in Mainz.",
                 "J'habite à Mayence depuis 2021."],
                ["vor", "", "il y a (+ datif)", "Wir haben uns vor drei Jahren kennengelernt.",
                 "Nous nous sommes rencontrés il y a trois ans."],
                ["während", "", "pendant (+ génitif)", "Während des Studiums habe ich gearbeitet.",
                 "Pendant mes études, j'ai travaillé."],
                ["innerhalb", "", "dans un délai de", "Innerhalb von zwei Tagen antworten wir.",
                 "Nous répondons dans les deux jours."],
                ["außerhalb", "", "en dehors de", "Außerhalb der Arbeitszeit bin ich nicht erreichbar.",
                 "En dehors des heures de travail, je ne suis pas joignable."],
                ["ab", "", "à partir de", "Ab nächster Woche läuft der Kurs.",
                 "Le cours commence à partir de la semaine prochaine."],
                ["bis", "", "jusqu'à", "Der Kurs dauert bis Ende Mai.",
                 "Le cours dure jusqu'à fin mai."],
                ["der Zeitraum, -ä+e", "", "la période", "In diesem Zeitraum war ich krank.",
                 "Pendant cette période, j'étais malade."],
                ["der Zeitpunkt, -e", "", "le moment précis", "Der Zeitpunkt war ungünstig.",
                 "Le moment était mal choisi."],
                ["die Dauer, -n", "", "la durée", "Die Dauer des Kurses beträgt drei Monate.",
                 "La durée du cours est de trois mois."],
                ["dauern", "dauerte, hat gedauert", "durer", "Die Fahrt dauert zwei Stunden.",
                 "Le trajet dure deux heures."],
                ["die Frist, -en", "", "le délai (administratif)", "Die Frist endet am Freitag.",
                 "Le délai expire vendredi."],
                ["fristgerecht", "", "dans les délais", "Die Bewerbung kam fristgerecht an.",
                 "La candidature est arrivée dans les délais."],
                ["rechtzeitig", "", "à temps", "Bitte kommen Sie rechtzeitig.",
                 "Veuillez venir à temps."],
                ["inzwischen", "", "entre-temps", "Inzwischen habe ich das Diplom.",
                 "Entre-temps, j'ai obtenu le diplôme."],
            ],
            "familles": [
                {"titre": "die Zeit — le temps",
                 "liste": [("die Zeit", "le temps"), ("zeitig", "tôt"),
                           ("rechtzeitig", "à temps"), ("der Zeitraum", "la période"),
                           ("die Zeitangabe", "l'indication de temps")]},
                {"titre": "dauern — durer",
                 "liste": [("dauern", "durer"), ("die Dauer", "la durée"),
                           ("andauernd", "durable, continuel"),
                           ("die Ausdauer", "l'endurance")]},
            ],
            "synonymes": [
                ("während", "zeit", "pendant — zeit + génitif est plus rare et "
                 "soutenu (zeit meines Lebens)"),
                ("ab", "von … an", "à partir de — von heute an"),
                ("die Frist", "der Termin", "le délai / le rendez-vous"),
            ],
            "antonymes": [
                ("seit", "bis", "depuis / jusqu'à"),
                ("vor", "in", "il y a / dans (futur)"),
                ("innerhalb", "außerhalb", "à l'intérieur / en dehors"),
            ],
            "expressions": [
                ["Seit wann …?", "Depuis quand … ?", "Question clé, répond avec seit."],
                ["Vor kurzem habe ich …", "Récemment, j'ai …", "vor kurzem = il y a peu."],
                ["Das ist schon lange her.", "Cela fait longtemps.", "Pour un événement révolu, avec vor."],
                ["Wie lange dauert es?", "Combien de temps cela dure-t-il ?", "Réponse : Es dauert zwei Stunden."],
                ["Innerhalb weniger Minuten war alles vorbei.", "En quelques minutes, tout était fini.", "innerhalb + génitif."],
            ],
            "dialogue": {
                "titre": "Seit wann lernst du Deutsch?",
                "presentation": ("Ronja interroge son voisin de cours sur son "
                                 "parcours, en utilisant les prépositions de temps."),
                "de": [
                    "Ronja: Seit wann lernst du eigentlich Deutsch?",
                    "Tahiry: Ich lerne seit zwei Jahren, aber richtig angefangen habe ich vor drei Jahren.",
                    "Ronja: Und das Zertifikat B1? Wann machst du die Prüfung?",
                    "Tahiry: In vier Monaten. Während des Kurses übe ich jeden Tag eine Stunde.",
                    "Ronja: Das ist viel. Hast du innerhalb der Woche überhaupt Zeit?",
                    "Tahiry: Abends ja. Außerhalb der Arbeitszeit lerne ich von sieben bis acht.",
                    "Ronja: Und vor dem Kurs?",
                    "Tahiry: Vor dem Kurs war ich nervös, aber inzwischen geht es besser.",
                ],
                "fr": [
                    "Ronja : Depuis quand apprends-tu l'allemand, en fait ?",
                    "Tahiry : J'apprends depuis deux ans, mais j'ai vraiment commencé il y a trois ans.",
                    "Ronja : Et le certificat B1 ? Quand passes-tu l'examen ?",
                    "Tahiry : Dans quatre mois. Pendant le cours, je m'entraîne une heure par jour.",
                    "Ronja : C'est beaucoup. As-tu seulement le temps d'ici la fin de la semaine ?",
                    "Tahiry : Le soir, oui. En dehors des heures de travail, j'apprends de sept à huit.",
                    "Ronja : Et avant le cours ?",
                    "Tahiry : Avant le cours, j'étais nerveux, mais entre-temps ça va mieux.",
                ],
            },
            "resume": ("Les prépositions de temps au datif : in (dans), an (jour), "
                       "um (heure), vor (il y a), nach (après), seit (depuis, "
                       "durée en cours), ab (à partir de), bis (jusqu'à). Au "
                       "génitif : während, innerhalb, außerhalb, statt, wegen, "
                       "trotz. La distinction seit / vor est celle qui coûte le "
                       "plus cher en expression écrite."),
            "essentiel": [
                "seit = durée qui continue ; vor = moment révolu.",
                "während, innerhalb, außerhalb + génitif.",
                "am + jour, im + mois, um + heure.",
                "ab = à partir de (futur), bis = jusqu'à.",
                "Pour une durée passée, souvent sans préposition : zwei Wochen.",
            ],
        },
        {
            "cle": "m03-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Über Glück und Zufriedenheit sprechen",
            "titre_fr": "Parler du bonheur et de la satisfaction",
            "objectifs": [
                "Exprimer la joie, la déception, la satisfaction.",
                "Distinguer Glück (bonheur, chance) et Glück haben.",
                "Utiliser les verbes pronominaux de sentiment.",
                "Décrire ce qui contribue au bonheur personnel.",
            ],
            "intro": ("Le mot **Glück** cache deux idées que le français "
                      "distingue : le bonheur durable (das Glück) et la chance "
                      "(Glück haben). Cette leçon donne les mots justes pour "
                      "parler de ce qui rend heureux — un thème très fréquent "
                      "aux épreuves orales du B1."),
            "explication": [
                {"titre": "1. Glück : deux sens, deux taxes",
                 "texte": ("**das Glück** (le bonheur) est un nom ; **Glück "
                           "haben** signifie « avoir de la chance ». "
                           "*Ich habe Glück gehabt* (j'ai eu de la chance) ne "
                           "veut pas dire « j'ai été heureux ». Pour cela : "
                           "*Ich bin glücklich* ou *Ich war glücklich*.")},
                {"titre": "2. Les adjectifs de sentiment",
                 "texte": ("glücklich (heureux), zufrieden (satisfait), froh "
                           "(content), stolz (fier), traurig (triste), "
                           "enttäuscht (déçu), dankbar (reconnaissant). "
                           "Construction avec **über** + accusatif pour la "
                           "cause : *Ich bin glücklich über das Ergebnis.*")},
                {"titre": "3. Les verbes pronominaux",
                 "texte": ("**sich freuen über** (+ accusatif) : se réjouir de "
                           "quelque chose de passé ou présent. **sich freuen "
                           "auf** (+ accusatif) : se réjouir de quelque chose "
                           "à venir. **sich ärgern über** : s'énerver de. "
                           "**sich interessieren für** : s'intéresser à.")},
                {"titre": "4. Les constructions avec dass et zu",
                 "texte": ("*Ich bin froh, **dass** ich hier bin.* *Ich bin "
                           "froh, hier **zu** sein.* Le sens est identique ; "
                           "la seconde est plus concise et plus fréquente à "
                           "l'écrit. Attention : quand les sujets diffèrent, "
                           "seule la subordonnée avec dass est possible.")},
                {"titre": "5. Nuancer : le superlatif et le comparatif",
                 "texte": ("*am glücklichsten* (le plus heureux), *glücklicher "
                           "als* (plus heureux que), *so glücklich wie* (aussi "
                           "heureux que). Pour nuancer : *ziemlich* (assez), "
                           "*sehr* (très), *besonders* (particulièrement), "
                           "*überhaupt nicht* (pas du tout).")},
            ],
            "comparaison_fr": ("Le français distingue « heureux » (état) et "
                               "« chanceux » (hasard). L'allemand emploie le "
                               "même mot Glück pour les deux notions, mais "
                               "avec deux constructions : *Glück haben* pour la "
                               "chance, *glücklich sein* pour le bonheur."),
            "erreurs": [
                {"faux": "Ich habe Glück, weil ich eine gute Arbeit habe.",
                 "juste": "Ich bin glücklich, weil ich eine gute Arbeit habe.",
                 "pourquoi": ("Avoir un emploi satisfaisant est un bonheur "
                              "durable, pas un coup de chance : c'est "
                              "glücklich, pas Glück haben.")},
                {"faux": "Ich freue mich für den Urlaub.",
                 "juste": "Ich freue mich auf den Urlaub.",
                 "pourquoi": ("Pour ce qui est à venir : sich freuen **auf**. "
                              "sich freuen über concerne le passé ou le présent.")},
                {"faux": "Ich bin zufrieden über das Ergebnis.",
                 "juste": "Ich bin zufrieden mit dem Ergebnis.",
                 "pourquoi": ("zufrieden se construit avec **mit** + datif, "
                              "contrairement à glücklich über.")},
                {"faux": "Ich ärgere mich auf den Verkehr.",
                 "juste": "Ich ärgere mich über den Verkehr.",
                 "pourquoi": ("sich ärgern **über** + accusatif.")},
            ],
            "exceptions": [
                "**Glückwunsch!** (félicitations) et **Viel Glück!** (bonne "
                "chance) sont deux formules distinctes — ne pas les "
                "interchanger.",
                "**zufrieden sein mit** peut aussi s'employer absolument : "
                "*Ich bin zufrieden* (je suis satisfait, sans préciser de quoi).",
                "Le nom **die Zufriedenheit** (la satisfaction) est plus "
                "formel que l'adjectif.",
            ],
            "vocabulaire": [
                ["das Glück", "", "le bonheur, la chance", "Glück kann man nicht kaufen.",
                 "Le bonheur ne s'achète pas."],
                ["glücklich", "glücklicher, am glücklichsten", "heureux",
                 "Ich bin glücklich, hier zu sein.",
                 "Je suis heureux d'être ici."],
                ["zufrieden", "zufriedener, am zufriedensten", "satisfait",
                 "Ich bin mit meinem Leben zufrieden.",
                 "Je suis satisfait de ma vie."],
                ["froh", "froher, am frohesten", "content",
                 "Ich bin froh über deine Hilfe.",
                 "Je suis content de ton aide."],
                ["stolz", "stolzer, am stolzesten", "fier",
                 "Sie ist stolz auf ihre Tochter.",
                 "Elle est fière de sa fille."],
                ["dankbar", "dankbarer, am dankbarsten", "reconnaissant",
                 "Ich bin dir sehr dankbar.",
                 "Je te suis très reconnaissant."],
                ["traurig", "trauriger, am traurigsten", "triste",
                 "Er war traurig über die Nachricht.",
                 "Il était triste à cause de la nouvelle."],
                ["enttäuscht", "enttäuschter, am enttäuschtsten", "déçu",
                 "Ich war enttäuscht von dem Film.",
                 "J'ai été déçu par le film."],
                ["sich freuen über", "freute sich, hat sich gefreut", "se réjouir de (passé)",
                 "Ich freue mich über das Geschenk.",
                 "Je me réjouis du cadeau."],
                ["sich freuen auf", "", "se réjouir de (à venir)",
                 "Ich freue mich auf das Wochenende.",
                 "Je me réjouis du week-end."],
                ["sich ärgern über", "ärgerte sich, hat sich geärgert", "s'énerver de",
                 "Ich ärgere mich über den Lärm.",
                 "Je m'énerve à cause du bruit."],
                ["der Zufall, -ü+e", "", "le hasard",
                 "Das war reiner Zufall.",
                 "C'était du pur hasard."],
                ["die Zufriedenheit", "", "la satisfaction",
                 "Zufriedenheit ist wichtiger als Geld.",
                 "La satisfaction est plus importante que l'argent."],
                ["genießen", "genoss, hat genossen", "savourer, profiter de",
                 "Ich genieße die freie Zeit.",
                 "Je savoure le temps libre."],
                ["sich erholen", "erholte sich, hat sich erholt", "se reposer",
                 "Im Urlaub erhole ich mich richtig.",
                 "En vacances, je me repose vraiment."],
            ],
            "familles": [
                {"titre": "das Glück — le bonheur",
                 "liste": [("das Glück", "le bonheur"), ("glücklich", "heureux"),
                           ("glücklicherweise", "heureusement"),
                           ("das Unglück", "le malheur")]},
                {"titre": "zufrieden — satisfait",
                 "liste": [("zufrieden", "satisfait"), ("die Zufriedenheit", "la satisfaction"),
                           ("unzufrieden", "insatisfait"),
                           ("zufriedenstellen", "satisfaire")]},
            ],
            "synonymes": [
                ("glücklich", "selig", "heureux — selig est intense et "
                 "littéraire"),
                ("zufrieden", "erfreut", "satisfait / réjoui"),
                ("sich freuen", "sich erfreuen an", "se réjouir / jouir de — "
                 "la seconde est soutenue"),
            ],
            "antonymes": [
                ("glücklich", "unglücklich", "heureux / malheureux"),
                ("zufrieden", "unzufrieden", "satisfait / insatisfait"),
                ("sich freuen", "sich ärgern", "se réjouir / s'énerver"),
            ],
            "expressions": [
                ["Glück im Unglück haben", "Avoir de la chance dans le malheur", "Expression très courante."],
                ["Ich kann mich nicht beschweren.", "Je ne peux pas me plaindre.", "Formule modeste de satisfaction."],
                ["Das macht mich glücklich.", "Cela me rend heureux.", "machen + adjectif + accusatif."],
                ["Es kommt darauf an, was man daraus macht.", "Cela dépend de ce qu'on en fait.", "Formule philosophique de B1."],
                ["Hauptsache, es geht dir gut.", "L'essentiel, c'est que tu ailles bien.", "Hauptsache = l'important."],
            ],
            "dialogue": {
                "titre": "Was macht dich glücklich?",
                "presentation": ("Deux amies, Sofia et Vola, discutent de ce "
                                 "qui compte vraiment pour elles."),
                "de": [
                    "Sofia: Sag mal, was macht dich eigentlich glücklich?",
                    "Vola: Gute Frage. Ich bin zufrieden, wenn meine Familie gesund ist.",
                    "Sofia: Und die Arbeit?",
                    "Vola: Ich mag meinen Beruf, aber ich freue mich am meisten auf den Feierabend.",
                    "Sofia: Ich habe Glück gehabt mit meiner Stelle. Das war reiner Zufall.",
                    "Vola: Wirklich? Und bist du jetzt glücklich?",
                    "Vola: Ja, obwohl ich wenig Freizeit habe, bin ich dankbar für alles.",
                    "Sofia: Das klingt schön. Ich ärgere mich oft über Kleinigkeiten.",
                ],
                "fr": [
                    "Sofia : Dis-moi, qu'est-ce qui te rend heureuse, en fait ?",
                    "Vola : Bonne question. Je suis satisfaite quand ma famille est en bonne santé.",
                    "Sofia : Et le travail ?",
                    "Vola : J'aime mon métier, mais ce que j'attends le plus, c'est la fin de la journée.",
                    "Sofia : J'ai eu de la chance avec mon poste. C'était du pur hasard.",
                    "Vola : Vraiment ? Et tu es heureuse maintenant ?",
                    "Vola : Oui, bien que j'aie peu de temps libre, je suis reconnaissante pour tout.",
                    "Sofia : Cela sonne bien. Moi je m'énerve souvent pour des broutilles.",
                ],
            },
            "resume": ("Glück haben (avoir de la chance) ≠ glücklich sein (être "
                       "heureux). Les adjectifs de sentiment se construisent "
                       "avec des prépositions : glücklich über, zufrieden mit, "
                       "stolz auf, enttäuscht von. sich freuen über (passé) "
                       "s'oppose à sich freuen auf (à venir)."),
            "essentiel": [
                "Glück haben = avoir de la chance ; glücklich sein = être heureux.",
                "sich freuen auf (futur) ≠ sich freuen über (passé/présent).",
                "zufrieden mit + datif ; stolz auf + accusatif.",
                "dankbar für ; enttäuscht von.",
                "Superlatifs : am glücklichsten, am zufriedensten.",
            ],
        },
    ],
})
