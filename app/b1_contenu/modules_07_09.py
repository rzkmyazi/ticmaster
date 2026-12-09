# -*- coding: utf-8 -*-
"""Programme B1 — modules 7 à 9.

m07 Zwischenmenschliches · Plusquamperfekt, bevor/bis/nachdem/seit(dem)/während
m08 Rund um Körper und Geist · nicht/kein/nur + brauchen zu, Reflexivpronomen,
                              zweiteilige Konnektoren
m09 Kunststücke          · Stellung von nicht, Adjektive ohne Artikel

Contenu **original** : progression et points de grammaire du manuel, textes,
dialogues et exercices écrits pour la plateforme.
"""
from __future__ import annotations

MODULES = []


# ===========================================================================
# MODULE 7 — Zwischenmenschliches
# ===========================================================================
MODULES.append({
    "cle": "m07",
    "numero": 7,
    "titre_de": "Zwischenmenschliches",
    "titre_fr": "Les relations humaines",
    "resume_fr": ("Raconter des relations, situer deux événements l'un par "
                  "rapport à l'autre, exprimer des émotions, gérer un conflit "
                  "et s'excuser, décrire une amitié et en parler."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 7 « Zwischenmenschliches » (p. 80-89)",
    "grammaire": ("Plusquamperfekt · bevor / bis / nachdem / seit(dem) / während"),
    "lecons": [
        {
            "cle": "m07-l01",
            "ordre": 1,
            "minutes": 32,
            "titre_de": "Das Plusquamperfekt",
            "titre_fr": "Le plus-que-parfait",
            "objectifs": [
                "Former le plus-que-parfait avec hatte/war + participe II.",
                "Situer un événement antérieur à un autre événement passé.",
                "Choisir entre hatte et war comme auxiliaire.",
                "Raconter un récit à deux niveaux temporels.",
            ],
            "intro": ("Le plus-que-parfait sert à raconter ce qui s'était passé "
                      "**avant** un moment déjà passé. C'est le temps du "
                      "récit à deux étages : *Als ich ankam, **hatte** er "
                      "schon **gegessen***. Il est indispensable avec "
                      "*nachdem*."),
            "explication": [
                {"titre": "1. La formation",
                 "texte": ("**hatte** ou **war** au prétérit + **participe "
                           "II** : *ich hatte gelernt*, *ich war gegangen*. "
                           "Même règle d'auxiliaire qu'au parfait : avoir pour "
                           "les verbes transitifs, être pour les verbes de "
                           "déplacement et de changement d'état.")},
                {"titre": "2. L'emploi typique",
                 "texte": ("On l'emploie quand deux événements passés sont "
                           "décalés : l'événement antérieur au plus-que-parfait, "
                           "l'événement de référence au prétérit ou au parfait. "
                           "*Ich **hatte** den Zug **verpasst**, deshalb "
                           "**kam** ich zu spät.*")},
                {"titre": "3. Avec nachdem",
                 "texte": ("**nachdem** exige le plus-que-parfait dans la "
                           "subordonnée : *Nachdem ich gegessen **hatte**, "
                           "ging ich spazieren.* Le temps de la principale est "
                           "le prétérit ou le parfait. *Nachdem* + deux fois "
                           "le même temps est fautif.")},
                {"titre": "4. hatte ou war ?",
                 "texte": ("**war** avec les verbes qui forment leur parfait "
                           "avec sein : gehen, kommen, fahren, ankommen, "
                           "aufstehen, werden, bleiben, passieren. **hatte** "
                           "avec tous les autres. *Ich **war** schon "
                           "**aufgestanden***, *ich **hatte** schon "
                           "**gefrühstückt***.")},
                {"titre": "5. Le plus-que-parfait dans le récit oral",
                 "texte": ("À l'oral, le plus-que-parfait apparaît souvent "
                           "avec **schon** pour marquer l'antériorité : *Ich "
                           "war noch nicht angekommen, da hatte er schon "
                           "angefangen.*")},
            ],
            "comparaison_fr": ("Le français forme le plus-que-parfait avec "
                               "l'auxiliaire à l'imparfait (« j'avais mangé »). "
                               "L'allemand emploie le prétérit de l'auxiliaire "
                               "(hatte / war) — plus simple, mais l'auxiliaire "
                               "fait toute la difficulté."),
            "erreurs": [
                {"faux": "Ich hatte nach Berlin gefahren.",
                 "juste": "Ich war nach Berlin gefahren.",
                 "pourquoi": ("fahren forme son parfait avec sein, donc war.")},
                {"faux": "Nachdem ich gegessen habe, ging ich spazieren.",
                 "juste": "Nachdem ich gegessen hatte, ging ich spazieren.",
                 "pourquoi": ("nachdem exige le plus-que-parfait dans la "
                              "subordonnée.")},
                {"faux": "Nachdem ich gegessen hatte, hatte ich einen Spaziergang gemacht.",
                 "juste": "Nachdem ich gegessen hatte, machte ich einen Spaziergang.",
                 "pourquoi": ("La principale reste au prétérit (ou au parfait) : "
                              "pas deux plus-que-parfaits.")},
                {"faux": "Als ich kam, er hatte schon bezahlt.",
                 "juste": "Als ich kam, hatte er schon bezahlt.",
                 "pourquoi": ("La subordonnée en tête entraîne l'inversion "
                              "dans la principale.")},
            ],
            "exceptions": [
                "**bevor** peut remplacer nachdem en inversant les "
                "propositions : *Bevor ich ging, hatte ich gegessen.*",
                "Avec **als** pour un événement unique passé : *Als ich "
                "ankam, hatte er schon bezahlt.*",
                "Le plus-que-parfait du passif existe : *Das Haus war gebaut "
                "worden* (la maison avait été construite).",
            ],
            "vocabulaire": [
                ["die Beziehung, -en", "", "la relation",
                 "Unsere Beziehung ist gut.", "Notre relation est bonne."],
                ["die Freundschaft, -en", "", "l'amitié",
                 "Eine Freundschaft braucht Zeit.", "Une amitié demande du temps."],
                ["sich verlieben in", "", "tomber amoureux de",
                 "Er hat sich in sie verliebt.", "Il est tombé amoureux d'elle."],
                ["sich trennen von", "", "se séparer de",
                 "Sie hat sich von ihm getrennt.", "Elle s'est séparée de lui."],
                ["die Hochzeit, -en", "", "le mariage (cérémonie)",
                 "Die Hochzeit war im Juni.", "Le mariage a eu lieu en juin."],
                ["die Ehe", "", "le mariage (état)",
                 "Sie sind seit zehn Jahren in einer Ehe.", "Ils sont mariés depuis dix ans."],
                ["der Streit, -e", "", "la dispute",
                 "Wir hatten einen Streit.", "Nous avons eu une dispute."],
                ["sich streiten mit", "stritt sich, hat sich gestritten", "se disputer avec",
                 "Ich habe mich mit ihm gestritten.", "Je me suis disputé avec lui."],
                ["sich vertragen", "vertrug sich, hat sich vertragen", "se réconcilier",
                 "Sie haben sich wieder vertragen.", "Ils se sont réconciliés."],
                ["die Verabredung, -en", "", "le rendez-vous (amical)",
                 "Ich habe eine Verabredung.", "J'ai un rendez-vous."],
                ["kennenlernen", "", "faire la connaissance de",
                 "Wo habt ihr euch kennengelernt?", "Où vous êtes-vous rencontrés ?"],
                ["sich erinnern an", "", "se souvenir de",
                 "Ich erinnere mich an den Tag.", "Je me souviens de ce jour."],
                ["vermissen", "", "manquer (à quelqu'un)",
                 "Ich vermisse meine Familie.", "Ma famille me manque."],
                ["vertrauen", "", "faire confiance",
                 "Ich vertraue dir.", "Je te fais confiance."],
                ["die Nähe", "", "la proximité", "Nähe schafft Vertrauen.",
                 "La proximité crée la confiance."],
            ],
            "familles": [
                {"titre": "die Freundschaft — l'amitié",
                 "liste": [("die Freundschaft", "l'amitié"), ("der Freund", "l'ami"),
                           ("befreundet", "ami (adj.)"), ("freundlich", "aimable")]},
                {"titre": "streiten — se disputer",
                 "liste": [("sich streiten", "se disputer"), ("der Streit", "la dispute"),
                           ("streitbar", "combatif"), ("unbestritten", "incontesté")]},
            ],
            "synonymes": [
                ("der Streit", "die Auseinandersetzung", "la dispute — plus formel"),
                ("sich vertragen", "sich versöhnen", "se réconcilier"),
                ("vermissen", "entbehren", "manquer, être privé de"),
            ],
            "antonymes": [
                ("die Freundschaft", "die Feindschaft", "amitié / inimitié"),
                ("sich verlieben", "sich trennen", "tomber amoureux / se séparer"),
                ("vertrauen", "misstrauen", "faire confiance / se méfier"),
            ],
            "expressions": [
                ["Wir kennen uns seit der Schule.", "Nous nous connaissons depuis l'école.", "since + date de référence."],
                ["Das war Liebe auf den ersten Blick.", "Ce fut le coup de foudre.", "Expression figée."],
                ["Es tut mir leid.", "Je suis désolé.", "Excuse standard."],
                ["Ich hätte das nicht sagen sollen.", "Je n'aurais pas dû dire cela.", "Regret, subjonctif II."],
                ["Wir reden darüber.", "Nous en parlons.", "Ouverture du dialogue."],
            ],
            "dialogue": {
                "titre": "Ein Missverständnis",
                "presentation": ("Deux amies s'expliquent après une dispute ; "
                                 "elles racontent ce qui s'était passé avant."),
                "de": [
                    "Rina: Du, ich wollte mit dir reden. Gestern war ich wirklich sauer.",
                    "Lala: Ich weiß. Aber ich hatte dir doch eine Nachricht geschrieben!",
                    "Rina: Ich hatte sie nicht gesehen, als ich ankam. Ich war schon gegangen.",
                    "Lala: Ach so. Ich hatte gedacht, du hast einfach keine Lust.",
                    "Rina: Nein. Bevor ich kam, hatte ich einen Termin, und der dauerte länger.",
                    "Lala: Dann war es ein Missverständnis. Es tut mir leid.",
                    "Rina: Mir auch. Nachdem wir das geklärt haben, bin ich erleichtert.",
                    "Lala: Gut. Wir verabreden uns neu — diesmal mit mehr Zeit.",
                ],
                "fr": [
                    "Rina : Dis, je voulais te parler. Hier, j'étais vraiment énervée.",
                    "Lala : Je sais. Mais je t'avais écrit un message !",
                    "Rina : Je ne l'avais pas vu quand je suis arrivée. J'étais déjà partie.",
                    "Lala : Ah, d'accord. J'avais pensé que tu n'avais simplement pas envie.",
                    "Rina : Non. Avant de venir, j'avais un rendez-vous, et il a duré plus longtemps.",
                    "Lala : C'était donc un malentendu. Je suis désolée.",
                    "Rina : Moi aussi. Une fois cela clarifié, je suis soulagée.",
                    "Lala : Bien. On se redonne rendez-vous — cette fois avec plus de temps.",
                ],
            },
            "resume": ("Plus-que-parfait : hatte ou war + participe II. Il marque "
                       "l'antériorité par rapport à un événement passé. nachdem "
                       "exige le plus-que-parfait dans la subordonnée et le "
                       "prétérit dans la principale. L'auxiliaire suit la même "
                       "règle qu'au parfait."),
            "essentiel": [
                "hatte / war + participe II.",
                "nachdem + plus-que-parfait → principale au prétérit.",
                "war pour les verbes de déplacement.",
                "schon marque l'antériorité.",
                "bevor + prétérit peut remplacer nachdem.",
            ],
        },
        {
            "cle": "m07-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "bevor, bis, seit, während",
            "titre_fr": "Situer deux actions : bevor, bis, seit(dem), während",
            "objectifs": [
                "Distinguer bevor et bis.",
                "Employer seit et seitdem avec les temps justes.",
                "Utiliser während comme conjonction de simultanéité.",
                "Construire des phrases à deux événements.",
            ],
            "intro": ("Ces quatre conjonctions disent des choses différentes : "
                      "**avant que**, **jusqu'à ce que**, **depuis que**, "
                      "**pendant que**. Deux d'entre elles (seit et während) "
                      "ont un sens proche en français et se confondent souvent."),
            "explication": [
                {"titre": "1. bevor / bis",
                 "texte": ("**bevor** (avant que) : *Bevor ich gehe, rufe ich "
                           "dich an.* **bis** (jusqu'à ce que) : *Ich warte, "
                           "bis du kommst.* bevor suppose une action avant une "
                           "autre ; bis marque une limite dans le temps.")},
                {"titre": "2. seit / seitdem",
                 "texte": ("**seit** existe comme préposition de temps (+ "
                           "datif) et comme conjonction (souvent **seitdem**). "
                           "Avec une conjonction, le verbe est à la fin : "
                           "*Seitdem er in Berlin wohnt, lernt er mehr Deutsch.*")},
                {"titre": "3. während",
                 "texte": ("**während** (pendant que) exprime la simultanéité : "
                           "*Während ich koche, hört sie Musik.* Comme "
                           "préposition, il gouverne le génitif (*während des "
                           "Urlaubs*).")},
                {"titre": "4. Le temps dans la subordonnée",
                 "texte": ("Toutes ces conjonctions sont **subordonnantes** : "
                           "verbe conjugué à la fin, et la subordonnée en tête "
                           "entraîne l'inversion dans la principale : *Bevor "
                           "ich gehe, **rufe ich** dich an.*")},
                {"titre": "5. Nuances à retenir",
                 "texte": ("**bis** peut suivre une durée : *Ich bleibe bis "
                           "freitag* (préposition, accusatif). **seitdem** "
                           "insiste sur le changement de point de départ. "
                           "**während** peut aussi exprimer le contraste : "
                           "*Während er reich ist, hat sie kaum Geld.*")},
            ],
            "comparaison_fr": ("« Depuis que » et « pendant que » se disent "
                               "tous deux avec des formes proches en français "
                               "parlé. En allemand, seit = point de départ "
                               "jusqu'à maintenant, während = simultanéité "
                               "bornée — le premier implique une continuation."),
            "erreurs": [
                {"faux": "Bevor ich gehe, ich rufe dich an.",
                 "juste": "Bevor ich gehe, rufe ich dich an.",
                 "pourquoi": ("Subordonnée en position 1 → inversion.")},
                {"faux": "Ich warte, bis du kommen kannst — mais : Ich warte, bis du kommst.",
                 "juste": "Ich warte, bis du kommst.",
                 "pourquoi": ("können n'est pas nécessaire ; le modal est "
                              "possible mais alourdit.")},
                {"faux": "Während ich koche, sie hört Musik.",
                 "juste": "Während ich koche, hört sie Musik.",
                 "pourquoi": ("Inversion après la subordonnée.")},
                {"faux": "Seitdem er in Berlin wohnt, er lernt mehr.",
                 "juste": "Seitdem er in Berlin wohnt, lernt er mehr.",
                 "pourquoi": ("Verbe en position 2 dans la principale.")},
            ],
            "exceptions": [
                "**seit** peut se construire avec le présent ou le parfait : "
                "*Seitdem er hier war, ist er müde* / *Seitdem er hier war, "
                "hat er geschlafen.*",
                "**bevor** peut être remplacé par **ehe**, littéraire.",
                "**während** + génitif et **während** + subordonnée coexistent ; "
                "la conjonction est plus fréquente à l'oral.",
            ],
            "vocabulaire": [
                ["bevor", "", "avant que", "Bevor du gehst, ruf an.",
                 "Avant de partir, appelle."],
                ["bis", "", "jusqu'à ce que", "Warte, bis ich komme.",
                 "Attends que je vienne."],
                ["seitdem", "", "depuis que", "Seitdem wir hier wohnen, sind wir ruhiger.",
                 "Depuis que nous habitons ici, nous sommes plus tranquilles."],
                ["während", "", "pendant que", "Während er arbeitet, schläft das Kind.",
                 "Pendant qu'il travaille, l'enfant dort."],
                ["sobald", "", "dès que", "Sobald er kommt, fangen wir an.",
                 "Dès qu'il arrive, nous commençons."],
                ["solange", "", "tant que", "Solange es regnet, bleiben wir hier.",
                 "Tant qu'il pleut, nous restons ici."],
                ["danach", "", "après cela", "Danach gingen wir nach Hause.",
                 "Après cela, nous sommes rentrés."],
                ["zuvor", "", "auparavant", "Zuvor hatte ich angerufen.",
                 "Auparavant, j'avais appelé."],
                ["gleichzeitig", "", "en même temps", "Sie telefonierte und kochte gleichzeitig.",
                 "Elle téléphonait et cuisinait en même temps."],
                ["inzwischen", "", "entre-temps", "Inzwischen ist alles geklärt.",
                 "Entre-temps, tout est clarifié."],
                ["die Verzögerung, -en", "", "le retard",
                 "Es gab eine Verzögerung von einer Stunde.", "Il y a eu un retard d'une heure."],
                ["pünktlich", "", "ponctuel", "Er ist immer pünktlich.",
                 "Il est toujours ponctuel."],
                ["rechtzeitig", "", "à temps", "Komm bitte rechtzeitig.",
                 "Viens à temps, s'il te plaît."],
                ["die Geduld", "", "la patience", "Hab Geduld, es dauert.",
                 "Aie de la patience, cela prend du temps."],
                ["sich beeilen", "", "se dépêcher", "Beeil dich, sonst kommen wir zu spät.",
                 "Dépêche-toi, sinon nous serons en retard."],
            ],
            "familles": [
                {"titre": "während — pendant",
                 "liste": [("während", "pendant que"), ("die Weile", "un moment"),
                           ("eine Weile", "un certain temps"),
                           ("derweil", "pendant ce temps")]},
                {"titre": "die Zeit — le temps",
                 "liste": [("die Zeit", "le temps"), ("zeitig", "tôt"),
                           ("rechtzeitig", "à temps"), ("die Verzögerung", "le retard")]},
            ],
            "synonymes": [
                ("bevor", "ehe", "avant que — ehe est littéraire"),
                ("während", "solange", "pendant que / tant que"),
                ("seitdem", "seit", "depuis que — seitdem insiste sur le point de départ"),
            ],
            "antonymes": [
                ("bevor", "nachdem", "avant que / après que"),
                ("gleichzeitig", "nacheinander", "en même temps / successivement"),
                ("pünktlich", "zu spät", "ponctuel / en retard"),
            ],
            "expressions": [
                ["Bevor ich es vergesse, …", "Avant que je l'oublie, …", "Formule de transition."],
                ["Warte, bis ich fertig bin.", "Attends que j'aie fini.", "bis + verbe final."],
                ["Seitdem ich hier bin, …", "Depuis que je suis ici, …", "Très fréquent en entretien."],
                ["Während der Arbeit höre ich Musik.", "Pendant le travail, j'écoute de la musique.", "während + génitif."],
                ["Sobald wie möglich", "Dès que possible", "Formule écrite."],
            ],
            "dialogue": {
                "titre": "Abholung am Flughafen",
                "presentation": ("Deux collègues organisent l'accueil d'une "
                                 "invitée ; ils enchaînent les conjonctions "
                                 "temporelles."),
                "de": [
                    "Tovo: Bevor ich zum Flughafen fahre, muss ich noch tanken.",
                    "Naina: Warte, bis ich die Adresse gefunden habe.",
                    "Tovo: Okay. Während du suchst, rufe ich im Hotel an.",
                    "Naina: Seitdem sie den neuen Flugplan haben, landen die Maschinen später.",
                    "Tovo: Sobald sie landet, schreibe ich dir eine Nachricht.",
                    "Naina: Gut. Danach fahren wir direkt ins Hotel, bevor es dunkel wird.",
                    "Tovo: Und solange wir warten, trinken wir einen Kaffee.",
                    "Naina: Abgemacht!",
                ],
                "fr": [
                    "Tovo : Avant d'aller à l'aéroport, je dois encore prendre de l'essence.",
                    "Naina : Attends que j'aie trouvé l'adresse.",
                    "Tovo : D'accord. Pendant que tu cherches, j'appelle l'hôtel.",
                    "Naina : Depuis qu'ils ont le nouvel horaire de vol, les avions atterrissent plus tard.",
                    "Tovo : Dès qu'elle atterrit, je t'envoie un message.",
                    "Naina : Bien. Ensuite nous allons directement à l'hôtel, avant qu'il fasse nuit.",
                    "Tovo : Et tant que nous attendons, nous buvons un café.",
                    "Naina : Marché conclu !",
                ],
            },
            "resume": ("Quatre conjonctions temporelles subordonnantes : bevor "
                       "(avant que), bis (jusqu'à ce que), seitdem (depuis "
                       "que), während (pendant que). Toutes envoient le verbe à "
                       "la fin et provoquent l'inversion quand elles ouvrent "
                       "la phrase."),
            "essentiel": [
                "bevor = avant que ; bis = jusque-là.",
                "seitdem + présent ou parfait.",
                "während = simultanéité ; + génitif comme préposition.",
                "Verbe conjugué à la fin dans toutes ces subordonnées.",
                "sobald / solange complètent la série.",
            ],
        },
        {
            "cle": "m07-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Gefühle ausdrücken",
            "titre_fr": "Exprimer ses émotions et réagir",
            "objectifs": [
                "Nommer et exprimer une émotion.",
                "Réagir à une nouvelle avec la bonne nuance.",
                "Employer les verbes pronominaux d'émotion.",
                "S'excuser et apaiser un conflit.",
            ],
            "intro": ("Les relations se jouent sur les mots justes : *verliebt*, "
                      "*genervt*, *gerührt*, *eifersüchtig*. Cette leçon donne "
                      "de quoi dire ce qu'on ressent, comprendre ce que "
                      "l'autre ressent, et désamorcer un conflit."),
            "explication": [
                {"titre": "1. Le vocabulaire de base",
                 "texte": ("sich freuen (se réjouir), aufgebracht sein (être "
                           "bouleversé), genervt sein (être énervé), "
                           "eifersüchtig (jaloux), gerührt (ému), enttäuscht "
                           "(déçu), erleichtert (soulagé), sauer (furtif pour "
                           "« fâché »).")},
                {"titre": "2. Construire avec les prépositions",
                 "texte": ("sich freuen **auf** / **über** ; sich ärgern "
                           "**über** ; Angst haben **vor** + datif ; sich "
                           "schämen **für** ; stolz sein **auf** ; verliebt "
                           "sein **in** + accusatif ; zufrieden sein **mit** + "
                           "datif.")},
                {"titre": "3. Réagir à une nouvelle",
                 "texte": ("Bonne nouvelle : *Das freut mich für dich!* *Toll!* "
                           "*Herzlichen Glückwunsch!* Mauvaise : *Das tut mir "
                           "leid.* *Das ist ja schrecklich.* *Kann ich dir "
                           "helfen?* Neutre : *Ach so.* *Verstehe.* *Interessant.*")},
                {"titre": "4. S'excuser",
                 "texte": ("*Es tut mir leid.* *Entschuldigung.* *Ich "
                           "entschuldige mich für …* *Das war meine Schuld.* "
                           "*Ich hätte das nicht sagen sollen.* Pour accepter : "
                           "*Kein Problem.* *Schon gut.* *Das kann passieren.*")},
                {"titre": "5. Le rôle de l'intonation",
                 "texte": ("En allemand, l'intonation montante signale la "
                           "surprise (*Wirklich?*), descendante l'évidence. Un "
                           "*Na ja* traînant peut marquer le doute. À l'oral du "
                           "B1, l'intonation compte autant que le lexique.")},
            ],
            "comparaison_fr": ("Le français emploie des tournures réflexives "
                               "(« se fâcher ») et des expressions imagées. "
                               "L'allemand préfère les adjectifs d'état avec "
                               "sein : *Ich bin sauer* plutôt que « je me fâche ». "
                               "Le résultat est plus direct."),
            "erreurs": [
                {"faux": "Ich bin genervt über den Lärm.",
                 "juste": "Ich bin genervt von dem Lärm.",
                 "pourquoi": ("genervt se construit avec **von** + datif.")},
                {"faux": "Ich habe Angst über Hunde.",
                 "juste": "Ich habe Angst vor Hunden.",
                 "pourquoi": ("Angst haben **vor** + datif.")},
                {"faux": "Ich freue mich für dich auf deinen Erfolg.",
                 "juste": "Ich freue mich für dich über deinen Erfolg.",
                 "pourquoi": ("L'événement est passé : über ; für marque la "
                              "solidarité avec la personne.")},
                {"faux": "Das tut mir leid für dich.",
                 "juste": "Das tut mir leid.",
                 "pourquoi": ("La formule est figée ; *für dich* est inutile.")},
            ],
            "exceptions": [
                "**sauer** (fâché) est familier ; à l'écrit, on préfère "
                "*verärgert*.",
                "**gerührt** (ému) s'emploie pour un attendrissement positif ; "
                "pour une émotion forte, *bewegt*.",
                "**eifersüchtig** s'emploie aussi seul : *Er ist eifersüchtig* "
                "(sans complément).",
            ],
            "vocabulaire": [
                ["die Stimmung, -en", "", "l'ambiance, l'humeur",
                 "Die Stimmung war angespannt.", "L'ambiance était tendue."],
                ["verliebt", "", "amoureux", "Sie sind verliebt.",
                 "Ils sont amoureux."],
                ["eifersüchtig", "", "jaloux", "Er wird schnell eifersüchtig.",
                 "Il devient vite jaloux."],
                ["genervt", "", "énervé", "Ich war total genervt.",
                 "J'étais complètement énervé."],
                ["erleichtert", "", "soulagé", "Ich war sehr erleichtert.",
                 "J'étais très soulagé."],
                ["gerührt", "", "ému", "Sie war gerührt von dem Geschenk.",
                 "Elle était émue du cadeau."],
                ["sauer", "", "fâché (familier)", "Bist du noch sauer?",
                 "Tu es encore fâché ?"],
                ["sich schämen", "", "avoir honte", "Ich schäme mich für meinen Fehler.",
                 "J'ai honte de mon erreur."],
                ["das Missverständnis, -se", "", "le malentendu",
                 "Es war nur ein Missverständnis.", "Ce n'était qu'un malentendu."],
                ["sich entschuldigen", "", "s'excuser", "Ich entschuldige mich.",
                 "Je m'excuse."],
                ["verzeihen", "verzieh, hat verziehen", "pardonner",
                 "Kannst du mir verzeihen?", "Peux-tu me pardonner ?"],
                ["sich vertragen", "", "se réconcilier", "Wir haben uns wieder vertragen.",
                 "Nous nous sommes réconciliés."],
                ["die Schuld", "", "la faute", "Das war meine Schuld.",
                 "C'était ma faute."],
                ["das Gefühl, -e", "", "le sentiment", "Ich habe ein gutes Gefühl dabei.",
                 "J'ai un bon pressentiment."],
                ["mitfühlen", "", "compatir", "Ich fühle mit dir mit.",
                 "Je compatis."],
            ],
            "familles": [
                {"titre": "sich entschuldigen — s'excuser",
                 "liste": [("sich entschuldigen", "s'excuser"),
                           ("die Entschuldigung", "l'excuse"),
                           ("unentschuldigt", "sans excuse"),
                           ("verzeihen", "pardonner")]},
                {"titre": "das Gefühl — le sentiment",
                 "liste": [("das Gefühl", "le sentiment"), ("fühlen", "sentir"),
                           ("gefühllos", "insensible"),
                           ("mitfühlen", "compatir")]},
            ],
            "synonymes": [
                ("sauer", "verärgert", "fâché — le second est neutre"),
                ("genervt", "verärgert", "énervé"),
                ("die Schuld", "der Fehler", "la faute / l'erreur"),
            ],
            "antonymes": [
                ("erleichtert", "belastet", "soulagé / accablé"),
                ("verliebt", "enttäuscht", "amoureux / déçu"),
                ("sich entschuldigen", "beschuldigen", "s'excuser / accuser"),
            ],
            "expressions": [
                ["Das freut mich für dich!", "Je suis content pour toi !", "Réaction à une bonne nouvelle."],
                ["Das tut mir leid.", "Je suis désolé.", "Nouvelle négative."],
                ["Ich fühle mit dir.", "Je compatis.", "Empathie."],
                ["Das war nicht so gemeint.", "Ce n'était pas méchant.", "Se justifier."],
                ["Lass uns darüber reden.", "Parlons-en.", "Apaiser."],
            ],
            "dialogue": {
                "titre": "Nach dem Streit",
                "presentation": ("Deux amis se retrouvent après une dispute et "
                                 "mettent des mots sur leurs émotions."),
                "de": [
                    "Elia: Ich wollte mich bei dir entschuldigen. Ich war gestern wirklich sauer.",
                    "Manda: Schon gut. Ich war auch genervt, aber ich hätte nicht so reagieren sollen.",
                    "Elia: Es war ein Missverständnis. Ich hatte Angst, dass du mir nicht vertraust.",
                    "Manda: Nein, im Gegenteil. Ich schäme mich ein bisschen für mein Verhalten.",
                    "Elia: Das kann passieren. Ich bin jedenfalls erleichtert, dass wir reden.",
                    "Manda: Ich auch. Und ich verspreche dir: nächstes Mal sage ich es früher.",
                    "Elia: Abgemacht. Komm, wir gehen einen Kaffee trinken.",
                ],
                "fr": [
                    "Elia : Je voulais m'excuser. Hier, j'étais vraiment fâché.",
                    "Manda : C'est bon. J'étais aussi énervé, mais je n'aurais pas dû réagir comme ça.",
                    "Elia : C'était un malentendu. J'avais peur que tu ne me fasses pas confiance.",
                    "Manda : Non, au contraire. J'ai un peu honte de mon comportement.",
                    "Elia : Cela peut arriver. En tout cas, je suis soulagé que nous parlions.",
                    "Manda : Moi aussi. Et je te promets : la prochaine fois, je le dis plus tôt.",
                    "Elia : Marché conclu. Viens, on va prendre un café.",
                ],
            },
            "resume": ("Exprimer une émotion avec les adjectifs d'état + sein et "
                       "les prépositions fixes (Angst vor, stolz auf, verliebt "
                       "in, zufrieden mit). Réagir avec la formule adaptée. "
                       "S'excuser : Es tut mir leid, Ich entschuldige mich für…"),
            "essentiel": [
                "Angst haben vor + datif ; stolz auf + accusatif.",
                "verliebt in ; zufrieden mit.",
                "Das freut mich für dich ! / Das tut mir leid.",
                "Es tut mir leid = excuse standard.",
                "Ich hätte das nicht sagen sollen = regret.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 8 — Rund um Körper und Geist
# ===========================================================================
MODULES.append({
    "cle": "m08",
    "numero": 8,
    "titre_de": "Rund um Körper und Geist",
    "titre_fr": "Corps et esprit",
    "resume_fr": ("Parler de santé, de bien-être et de sport, nier avec "
                  "nicht/kein/nur, employer brauchen zu, utiliser les verbes "
                  "réflexifs et les connecteurs en deux parties."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 8 « Rund um Körper und Geist » (p. 90-99)",
    "grammaire": ("nicht / kein / nur · brauchen + zu · Reflexivpronomen · "
                  "zweiteilige Konnektoren"),
    "lecons": [
        {
            "cle": "m08-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "nicht, kein, nur",
            "titre_fr": "Nier avec nicht, kein et nur",
            "objectifs": [
                "Choisir entre nicht et kein.",
                "Placer nicht correctement dans la phrase.",
                "Employer nur et erst avec la bonne nuance.",
                "Nier une proposition entière.",
            ],
            "intro": ("Le français connaît « ne … pas » ; l'allemand a **deux** "
                      "négations : *nicht* (pas) et *kein* (aucun, pas de). "
                      "Le choix dépend de ce que l'on nie, et leur place dans "
                      "la phrase obéit à des règles précises."),
            "explication": [
                {"titre": "1. kein : quand il y a un nom indéfini",
                 "texte": ("**kein** remplace l'article indéfini ou l'absence "
                           "d'article : *Ich habe **kein** Auto* (je n'ai pas "
                           "de voiture). Il se décline comme ein : kein, keine, "
                           "kein, keine au nominatif et accusatif, au pluriel "
                           "keine.")},
                {"titre": "2. nicht : tout le reste",
                 "texte": ("**nicht** nie un verbe, un adjectif, un adverbe, un "
                           "nom défini : *Ich arbeite **nicht**.* *Das ist "
                           "**nicht** teuer.* *Ich kenne **nicht** den Mann* "
                           "(ou plutôt : *Ich kenne den Mann nicht*).")},
                {"titre": "3. Placement de nicht",
                 "texte": ("Il se place le plus loin possible à droite, "
                           "**après** les compléments : *Ich habe gestern "
                           "meinen Bruder **nicht** gesehen.* Mais **avant** un "
                           "adjectif, un adverbe ou une préposition : *Ich bin "
                           "**nicht** zufrieden*, *Ich fahre **nicht** nach "
                           "Berlin*.")},
                {"titre": "4. nur et erst",
                 "texte": ("**nur** = seulement : *Ich habe nur zehn Euro.* "
                           "**erst** = seulement (dans le temps, avant une "
                           "échéance) : *Es ist erst acht Uhr.* *Ich bin erst "
                           "seit einer Woche hier.* **erst** insiste sur la "
                           "faible quantité **à un moment donné**.")},
                {"titre": "5. Nier une proposition entière",
                 "texte": ("*Das stimmt nicht.* *Ich weiß es nicht.* *Nein, "
                           "danke.* Pour renforcer : *überhaupt nicht* (pas du "
                           "tout), *gar nicht* (pas du tout, familier), "
                           "*keineswegs* (nullement, soutenu).")},
            ],
            "comparaison_fr": ("Le français utilise « ne … pas de » pour nier "
                               "un nom indéfini ; l'allemand a un mot dédié, "
                               "**kein**, qui est le plus souvent employé par "
                               "erreur à la place de nicht. Une phrase comme "
                               "*Ich habe nicht Auto* est un calque direct du "
                               "français."),
            "erreurs": [
                {"faux": "Ich habe nicht Zeit.",
                 "juste": "Ich habe keine Zeit.",
                 "pourquoi": ("Zeit est un nom sans article : kein.")},
                {"faux": "Das ist kein teuer.",
                 "juste": "Das ist nicht teuer.",
                 "pourquoi": ("teuer est un adjectif : nicht.")},
                {"faux": "Ich habe gestern nicht meinen Bruder gesehen.",
                 "juste": "Ich habe gestern meinen Bruder nicht gesehen.",
                 "pourquoi": ("nicht se place le plus à droite possible.")},
                {"faux": "Es ist nur acht Uhr (pour « il est seulement huit heures »).",
                 "juste": "Es ist erst acht Uhr.",
                 "pourquoi": ("Pour une heure qui paraît tôt : erst.")},
            ],
            "exceptions": [
                "**nicht** peut nier un groupe nominal pour insister : *Nicht "
                "das Auto, sondern das Fahrrad.*",
                "**kein** ne s'emploie jamais au génitif quand il n'y a pas de "
                "nom suivant : *Ich habe keine.*",
                "**nur** peut aussi bien porter sur un nom que sur un verbe : "
                "*Ich habe nur kurz geschlafen.*",
            ],
            "vocabulaire": [
                ["die Gesundheit", "", "la santé", "Gesundheit ist das Wichtigste.",
                 "La santé est le plus important."],
                ["gesund", "", "sain", "Ich lebe gesünder als früher.",
                 "Je vis plus sainement qu'avant."],
                ["die Ernährung", "", "l'alimentation", "Die Ernährung ist entscheidend.",
                 "L'alimentation est déterminante."],
                ["sich ernähren", "", "s' alimenter, se nourrir",
                 "Ich ernähre mich vegetarisch.", "Je me nourris de façon végétarienne."],
                ["die Bewegung", "", "le mouvement, l'activité physique",
                 "Bewegung hilft gegen Stress.", "L'activité physique aide contre le stress."],
                ["sich bewegen", "", "bouger", "Ich bewege mich zu wenig.",
                 "Je bouge trop peu."],
                ["der Stress", "", "le stress", "Ich habe viel Stress.",
                 "J'ai beaucoup de stress."],
                ["entspannen", "", "se détendre", "Am Wochenende entspanne ich mich.",
                 "Le week-end, je me détends."],
                ["die Entspannung", "", "la détente", "Entspannung ist wichtig.",
                 "La détente est importante."],
                ["der Schlaf", "", "le sommeil", "Guter Schlaf ist wichtig.",
                 "Un bon sommeil est important."],
                ["schlaflos", "", "sans sommeil", "Ich habe schlaflose Nächte.",
                 "J'ai des nuits blanches."],
                ["die Fitness", "", "la forme physique", "Ich arbeite an meiner Fitness.",
                 "Je travaille ma condition physique."],
                ["das Training", "", "l'entraînement", "Das Training ist heute ausgefallen.",
                 "L'entraînement de hoje a été annulé."],
                ["die Vorsorge", "", "la prévention", "Vorsorge ist besser als Therapie.",
                 "Mieux vaut prévenir que guérir."],
                ["der Termin beim Arzt", "", "le rendez-vous chez le médecin",
                 "Ich habe einen Termin beim Arzt.", "J'ai un rendez-vous chez le médecin."],
            ],
            "familles": [
                {"titre": "gesund — sain",
                 "liste": [("gesund", "sain"), ("die Gesundheit", "la santé"),
                           ("ungesund", "malsain"),
                           ("die Gesundheitsvorsorge", "la prévention santé")]},
                {"titre": "sich bewegen — bouger",
                 "liste": [("sich bewegen", "bouger"), ("die Bewegung", "le mouvement"),
                           ("beweglich", "mobile"), ("unbewegt", "immobile")]},
            ],
            "synonymes": [
                ("die Ernährung", "die Kost", "l'alimentation"),
                ("entspannen", "sich erholen", "se détendre / se reposer"),
                ("der Stress", "die Belastung", "le stress / la charge"),
            ],
            "antonymes": [
                ("gesund", "krank", "sain / malade"),
                ("entspannen", "sich anstrengen", "se détendre / s'efforcer"),
                ("die Bewegung", "die Ruhe", "le mouvement / le repos"),
            ],
            "expressions": [
                ["Ich habe keine Zeit.", "Je n'ai pas le temps.", "kein + nom."],
                ["Das ist nicht mein Problem.", "Ce n'est pas mon problème.", "nicht + nom défini."],
                ["Es ist noch nicht so weit.", "Ce n'est pas encore le moment.", "nicht + adverbe."],
                ["Nicht nur …, sondern auch …", "Non seulement …, mais aussi …", "Corrélation."],
                ["überhaupt nicht", "pas du tout", "Renforcement."],
            ],
            "dialogue": {
                "titre": "Gesunder Alltag",
                "presentation": ("Un collègue explique ses nouvelles habitudes "
                                 "à une amie, en maniant nicht, kein et nur."),
                "de": [
                    "Sariaka: Du siehst gut aus. Was hast du gemacht?",
                    "Faly: Ich habe keine Lust mehr auf Fast Food gehabt.",
                    "Sariaka: Und isst du nur noch Gemüse?",
                    "Faly: Nein, nicht nur Gemüse. Ich esse auch Fisch, aber keinen Zucker.",
                    "Sariaka: Und Sport?",
                    "Faly: Ich gehe dreimal pro Woche laufen. Es ist nicht immer einfach.",
                    "Sariaka: Ich habe leider keine Zeit für Sport.",
                    "Faly: Das ist nicht wahr — du brauchst nur zwanzig Minuten.",
                ],
                "fr": [
                    "Sariaka : Tu as bonne mine. Qu'est-ce que tu as fait ?",
                    "Faly : Je n'avais plus envie de malbouffe.",
                    "Sariaka : Et tu ne manges plus que des légumes ?",
                    "Faly : Non, pas seulement des légumes. Je mange aussi du poisson, mais pas de sucre.",
                    "Sariaka : Et le sport ?",
                    "Faly : Je vais courir trois fois par semaine. Ce n'est pas toujours facile.",
                    "Sariaka : Malheureusement, je n'ai pas le temps de faire du sport.",
                    "Faly : Ce n'est pas vrai — tu n'as besoin que de vingt minutes.",
                ],
            },
            "resume": ("kein devant un nom indéfini ou sans article ; nicht "
                       "partout ailleurs. nicht se place le plus à droite "
                       "possible, sauf devant un adjectif ou un adverbe. nur = "
                       "seulement ; erst = seulement dans le temps."),
            "essentiel": [
                "kein Auto, keine Zeit, kein Geld.",
                "Das ist nicht teuer / nicht wichtig.",
                "nicht après les compléments.",
                "nur = seulement (quantité) ; erst = seulement (temps).",
                "nicht nur …, sondern auch …",
            ],
        },
        {
            "cle": "m08-l02",
            "ordre": 2,
            "minutes": 28,
            "titre_de": "brauchen + zu",
            "titre_fr": "brauchen zu : exprimer l'inutilité",
            "objectifs": [
                "Former brauchen + nicht + zu + infinitif.",
                "Employer brauchen nur pour exprimer une nécessité minimale.",
                "Distinguer müssen et brauchen nicht.",
                "Reconnaître les variantes avec nicht brauchen.",
            ],
            "intro": ("« Tu n'as pas besoin de… » se rend par **brauchen + "
                      "nicht + zu + infinitif** : *Du brauchst nicht zu "
                      "kommen.* brauchen fonctionne ici comme un semi-modal et "
                      "gardera toujours **zu**. C'est une tournure très "
                      "fréquente à l'oral."),
            "explication": [
                {"titre": "1. La structure de base",
                 "texte": ("**brauchen + nicht + zu + infinitif** : *Ich "
                           "brauche nicht zu arbeiten.* (je n'ai pas besoin de "
                           "travailler). Le verbe conjugué est brauchen, "
                           "l'infinitif est à la fin, précédé de zu.")},
                {"titre": "2. müssen nicht ≠ nicht müssen",
                 "texte": ("**Du musst nicht kommen** et **Du brauchst nicht zu "
                           "kommen** signifient la même chose : « tu n'es pas "
                           "obligé de venir ». Attention : *Du darfst nicht "
                           "kommen* signifie « tu n'as pas le droit de venir » "
                           "— interdiction, pas absence d'obligation.")},
                {"titre": "3. brauchen nur",
                 "texte": ("**brauchen nur zu** = « n'avoir qu'à » : *Du "
                           "brauchst nur zu fragen.* (tu n'as qu'à demander). "
                           "Tournure courante et utile pour rassurer.")},
                {"titre": "4. brauchen comme verbe plein",
                 "texte": ("Sans zu, brauchen signifie « avoir besoin de » et "
                           "prend un accusatif : *Ich brauche ein Auto.* Il "
                           "peut aussi prendre zu quand le sens est actif : *Ich "
                           "brauche dich, um zu helfen* — la tournure zu "
                           "apparaît alors normalement.")},
                {"titre": "5. Les variantes",
                 "texte": ("On entend parfois *Du brauchst nicht kommen* "
                           "(sans zu) à l'oral familier, mais la forme correcte "
                           "et attendue à l'examen est **avec zu**. Avec un "
                           "modal : *Du brauchst das nicht zu machen* (et non "
                           "*brauchst nicht machen*).")},
            ],
            "comparaison_fr": ("Le français dit « tu n'as pas besoin de » + "
                               "infinitif. L'allemand suit exactement ce "
                               "modèle : **nicht brauchen zu** + infinitif. La "
                               "structure est donc plus proche du français que "
                               "celle des modaux — un point facile à retenir."),
            "erreurs": [
                {"faux": "Du brauchst nicht kommen.",
                 "juste": "Du brauchst nicht zu kommen.",
                 "pourquoi": ("brauchen semi-modal exige zu, contrairement aux "
                              "modaux purs.")},
                {"faux": "Du brauchst nicht zu kommst.",
                 "juste": "Du brauchst nicht zu kommen.",
                 "pourquoi": ("Après zu : infinitif, jamais conjugué.")},
                {"faux": "Du musst nicht kommen = tu ne dois pas venir (interdiction).",
                 "juste": "Du darfst nicht kommen = interdiction / Du musst nicht kommen = pas nécessaire.",
                 "pourquoi": ("müssen + nicht = absence d'obligation ; dürfen + "
                              "nicht = interdiction.")},
                {"faux": "Ich brauche nicht zu keinem Arzt gehen.",
                 "juste": "Ich brauche zu keinem Arzt zu gehen.",
                 "pourquoi": ("La négation peut porter sur le nom (kein) ou sur "
                              "le verbe (nicht), jamais les deux.")},
            ],
            "exceptions": [
                "**brauchen** peut se conjuguer comme un modal dans un style "
                "oral : *Du brauchst nicht kommen* — toléré, mais non "
                "recommandé à l'écrit.",
                "Dans une subordonnée : *… weil du nicht zu kommen brauchst.*",
                "Avec **nur** : *Du brauchst nur anzurufen.* (tu n'as qu'à "
                "appeler).",
            ],
            "vocabulaire": [
                ["brauchen", "", "avoir besoin", "Ich brauche Hilfe.",
                 "J'ai besoin d'aide."],
                ["das Bedürfnis, -se", "", "le besoin", "Ich habe kein Bedürfnis zu reden.",
                 "Je n'ai pas besoin de parler."],
                ["nötig", "", "nécessaire", "Das ist nicht nötig.",
                 "Ce n'est pas nécessaire."],
                ["die Notwendigkeit", "", "la nécessité", "Es besteht keine Notwendigkeit.",
                 "Il n'y a pas de nécessité."],
                ["verzichten auf", "", "renoncer à", "Ich verzichte auf Zucker.",
                 "Je renonce au sucre."],
                ["die Ausnahme, -n", "", "l'exception", "Nur eine Ausnahme!",
                 "Juste une exception !"],
                ["erforderlich", "", "requis", "Ein Rezept ist erforderlich.",
                 "Une ordonnance est requise."],
                ["vermeiden", "", "éviter", "Stress ist zu vermeiden.",
                 "Le stress est à éviter."],
                ["die Ursache, -n", "", "la cause", "Die Ursache ist unklar.",
                 "La cause n'est pas claire."],
                ["die Folge, -n", "", "la conséquence", "Die Folgen sind ernst.",
                 "Les conséquences sont sérieuses."],
                ["der Rat", "", "le conseil", "Danke für den Rat.",
                 "Merci pour le conseil."],
                ["empfehlen", "empfahl, hat empfohlen", "recommander",
                 "Ich empfehle dir Sport.", "Je te recommande le sport."],
                ["sich beschweren", "", "se plaindre", "Er beschwert sich oft.",
                 "Il se plaint souvent."],
                ["die Beschwerde, -n", "", "la plainte", "Ich habe keine Beschwerden.",
                 "Je n'ai pas de plaintes."],
                ["der Mangel, -ä+e", "", "le manque", "Es gibt einen Mangel an Ärzten.",
                 "Il manque des médecins."],
            ],
            "familles": [
                {"titre": "brauchen — avoir besoin",
                 "liste": [("brauchen", "avoir besoin"), ("das Bedürfnis", "le besoin"),
                           ("die Brache", "la friche"),
                           ("gebrauchen", "utiliser")]},
                {"titre": "nötig — nécessaire",
                 "liste": [("nötig", "nécessaire"), ("die Not", "la détresse"),
                           ("die Notwendigkeit", "la nécessité"),
                           ("notfalls", "en cas de nécessité")]},
            ],
            "synonymes": [
                ("brauchen", "benötigen", "avoir besoin — plus formel"),
                ("nötig", "erforderlich", "nécessaire"),
                ("verzichten auf", "aufgeben", "renoncer à / abandonner"),
            ],
            "antonymes": [
                ("brauchen", "verzichten", "avoir besoin / renoncer"),
                ("nötig", "überflüssig", "nécessaire / superflu"),
                ("vermeiden", "suchen", "éviter / chercher"),
            ],
            "expressions": [
                ["Du brauchst nur zu fragen.", "Tu n'as qu'à demander.", "Rassurer."],
                ["Das ist nicht nötig.", "Ce n'est pas nécessaire.", "Refus poli."],
                ["Du musst nicht, du kannst.", "Tu n'es pas obligé, tu peux.", "Distinction utile."],
                ["Ohne Stress geht es besser.", "Sans stress, ça va mieux.", "Conseil."],
                ["Es besteht kein Grund zur Sorge.", "Il n'y a pas lieu de s'inquiéter.", "Formule rassurante."],
            ],
            "dialogue": {
                "titre": "Vor der Prüfung",
                "presentation": ("Une formatrice rassure une candidate "
                                 "stressée en utilisant brauchen zu."),
                "de": [
                    "Rachel: Ich bin so nervös. Muss ich alle Wörter wiederholen?",
                    "Frau Stolz: Nein, du brauchst nicht alle Wörter zu wiederholen.",
                    "Rachel: Und was ist mit dem Schreiben?",
                    "Frau Stolz: Du brauchst nur die Struktur zu kennen. Der Rest kommt von selbst.",
                    "Rachel: Muss ich die Prüfung bestehen, um den Kurs zu beenden?",
                    "Frau Stolz: Du musst nicht, aber es wäre gut. Du brauchst keine Angst zu haben.",
                    "Rachel: Danke. Dann brauche ich jetzt nur noch einen Tee.",
                    "Frau Stolz: Genau. Und Ruhe — das ist nicht zu unterschätzen.",
                ],
                "fr": [
                    "Rachel : Je suis tellement nerveuse. Dois-je tout réviser, mot par mot ?",
                    "Mme Stolz : Non, tu n'as pas besoin de réviser tous les mots.",
                    "Rachel : Et l'écrit ?",
                    "Mme Stolz : Tu n'as qu'à connaître la structure. Le reste vient de soi.",
                    "Rachel : Dois-je réussir l'examen pour terminer le cours ?",
                    "Mme Stolz : Tu n'es pas obligée, mais ce serait bien. Tu n'as pas à avoir peur.",
                    "Rachel : Merci. Alors je n'ai plus qu'à me faire un thé.",
                    "Mme Stolz : Exactement. Et du calme — ce n'est pas à sous-estimer.",
                ],
            },
            "resume": ("brauchen + nicht + zu + infinitif exprime l'absence "
                       "d'obligation. Du musst nicht = pas nécessaire ; du "
                       "darfst nicht = interdit. brauchen nur zu = n'avoir qu'à. "
                       "brauchen seul + accusatif = avoir besoin de."),
            "essentiel": [
                "Du brauchst nicht zu kommen (zu obligatoire).",
                "müssen nicht = pas nécessaire ; dürfen nicht = interdit.",
                "Du brauchst nur zu fragen = tu n'as qu'à demander.",
                "Ich brauche ein Auto = verbe plein.",
                "Négation simple : soit nicht, soit kein, jamais les deux.",
            ],
        },
        {
            "cle": "m08-l03",
            "ordre": 3,
            "minutes": 28,
            "titre_de": "Reflexivpronomen",
            "titre_fr": "Les pronoms réfléchis",
            "objectifs": [
                "Former et employer les verbes réflexifs.",
                "Distinguer le réflexif accusatif et datif.",
                "Repérer les verbes vraiment réflexifs.",
                "Éviter les calques du français.",
            ],
            "intro": ("Beaucoup de verbes allemands sont réflexifs là où le "
                      "français ne l'est pas : *sich erholen* (se reposer), "
                      "*sich beeilen* (se dépêcher), *sich fühlen* (se sentir). "
                      "Inversement, certains verbes allemands ne le sont pas "
                      "(*telefonieren*, *sich kämmen* vs. *se peigner*)."),
            "explication": [
                {"titre": "1. Le pronom réfléchi",
                 "texte": ("Accusatif : mich, dich, sich, uns, euch, sich. "
                           "Datif : mir, dir, sich, uns, euch, sich. Le datif "
                           "apparaît quand un complément direct est déjà "
                           "présent : *Ich wasche **mir** die Hände.*")},
                {"titre": "2. Verbe réflexif à l'accusatif",
                 "texte": ("*Ich freue mich.* *Du interessierst dich.* *Er "
                           "beeilt sich.* *Wir erholen uns.* Le pronom change "
                           "avec la personne — c'est le point que les "
                           "francophones oublient.")},
                {"titre": "3. Verbe réflexif au datif",
                 "texte": ("*Ich Wasche **mir** die Haare.* *Du putzt **dir** "
                           "die Zähne.* *Er kauft **sich** ein Auto.* Ici le "
                           "réfléchi est le bénéficiaire, le COD étant "
                           "die Haare, die Zähne, ein Auto.")},
                {"titre": "4. Les verbes dits « réfléchis »",
                 "texte": ("Certains n'existent qu'avec sich : *sich "
                           "erkälten*, *sich beeilen*, *sich ausruhen*, *sich "
                           "entspannen*, *sich schämen*. D'autres changent de "
                           "sens : *sich vorstellen* (se présenter) vs. "
                           "*vorstellen* (présenter, s'imaginer).")},
                {"titre": "5. Position du sich",
                 "texte": ("En proposition principale, le réfléchi se place "
                           "juste après le verbe conjugué : *Ich habe **mich** "
                           "gestern erkältet.* Avec un complément en tête, le "
                           "pronom reste collé au verbe : *Gestern habe **ich "
                           "mich** erkältet.*")},
            ],
            "comparaison_fr": ("Le français a des verbes pronominaux "
                               "nombreux, mais les deux langues ne coïncident "
                               "pas toujours : *sich erholen* n'est pas « se "
                               "reposer » mot à mot, *sich freuen* n'a pas de "
                               "correspondant pronominal unique. Il faut "
                               "apprendre le verbe avec son pronom."),
            "erreurs": [
                {"faux": "Ich freue mich nicht über — mais : Ich interessiere mich für …",
                 "juste": "Ich interessiere mich für …",
                 "pourquoi": ("interessieren est réflexif à l'accusatif.")},
                {"faux": "Ich wasche mich die Hände.",
                 "juste": "Ich wasche mir die Hände.",
                 "pourquoi": ("Le COD est die Hände ; le pronom est au datif.")},
                {"faux": "Wir erholen uns gut — mais : Er erholt ihn gut.",
                 "juste": "Er erholt sich gut.",
                 "pourquoi": ("Le verbe est réflexif : sich, pas ihn.")},
                {"faux": "Ich mich habe erkältet.",
                 "juste": "Ich habe mich erkältet.",
                 "pourquoi": ("mich se place après le verbe conjugué.")},
            ],
            "exceptions": [
                "**sich lassen** + infinitif (vu au module 2) est une tournure "
                "réflexive figée.",
                "**sich vorstellen** = se présenter ; **jemandem etwas "
                "vorstellen** = présenter quelque chose à quelqu'un.",
                "**sich anziehen** (s'habiller) / **jemanden anziehen** "
                "(habiller quelqu'un) : le sens change avec ou sans sich.",
            ],
            "vocabulaire": [
                ["sich erholen", "", "se reposer, récupérer", "Ich erhole mich im Urlaub.",
                 "Je me repose en vacances."],
                ["sich beeilen", "", "se dépêcher", "Beeil dich, wir sind spät!",
                 "Dépêche-toi, nous sommes en retard !"],
                ["sich fühlen", "", "se sentir", "Ich fühle mich gut.",
                 "Je me sens bien."],
                ["sich erkälten", "", "s' enrhumer", "Ich habe mich erkältet.",
                 "Je me suis enrhumé."],
                ["sich ausruhen", "", "se reposer", "Ruh dich ein bisschen aus.",
                 "Repose-toi un peu."],
                ["sich entspannen", "", "se détendre", "Ich entspanne mich beim Lesen.",
                 "Je me détends en lisant."],
                ["sich anmelden", "", "s'inscrire", "Ich melde mich für den Kurs an.",
                 "Je m'inscris au cours."],
                ["sich beschweren", "", "se plaindre", "Er beschwert sich über den Lärm.",
                 "Il se plaint du bruit."],
                ["sich interessieren für", "", "s'intéresser à",
                 "Ich interessiere mich für Meditation.", "Je m'intéresse à la méditation."],
                ["sich waschen", "", "se laver", "Ich wasche mir die Hände.",
                 "Je me lave les mains."],
                ["sich die Zähne putzen", "", "se brosser les dents",
                 "Ich putze mir die Zähne.", "Je me brosse les dents."],
                ["sich verletzen", "", "se blesser", "Er hat sich beim Sport verletzt.",
                 "Il s'est blessé en faisant du sport."],
                ["sich gewöhnen an", "", "s'habituer à", "Ich gewöhne mich an das Klima.",
                 "Je m'habitue au climat."],
                ["sich treffen", "", "se retrouver", "Wir treffen uns um acht.",
                 "Nous nous retrouvons à huit heures."],
                ["sich unterhalten", "", "discuter", "Wir haben uns lange unterhalten.",
                 "Nous avons longuement discuté."],
            ],
            "familles": [
                {"titre": "sich erholen — se reposer",
                 "liste": [("sich erholen", "se reposer"), ("die Erholung", "le repos"),
                           ("erholsam", "reposant"), ("unerholt", "non reposé")]},
                {"titre": "sich bewegen — bouger",
                 "liste": [("sich bewegen", "bouger"), ("die Bewegung", "le mouvement"),
                           ("bewegt", "ému, agité"), ("unbeweglich", "immobile")]},
            ],
            "synonymes": [
                ("sich erholen", "sich ausruhen", "récupérer / se reposer"),
                ("sich beeilen", "sich sputen", "se dépêcher — familier"),
                ("sich unterhalten", "sich unterreden", "discuter — formel"),
            ],
            "antonymes": [
                ("sich entspannen", "sich anstrengen", "se détendre / s'efforcer"),
                ("sich erkälten", "sich erholen", "s' enrhumer / récupérer"),
                ("sich treffen", "sich trennen", "se retrouver / se séparer"),
            ],
            "expressions": [
                ["Beeil dich!", "Dépêche-toi !", "Impératif réflexif."],
                ["Ich fühle mich wohl.", "Je me sens bien.", "Formule de bien-être."],
                ["Wie fühlst du dich?", "Comment te sens-tu ?", "Question de politesse."],
                ["Ruh dich aus!", "Repose-toi !", "Conseil."],
                ["Das trifft sich gut.", "Cela tombe bien.", "sich treffen, sens figuré."],
            ],
            "dialogue": {
                "titre": "Nach dem Sport",
                "presentation": ("Deux collègues parlent de leur routine de "
                                 "santé, avec plusieurs verbes réflexifs."),
                "de": [
                    "Noro: Du siehst entspannt aus. Erholst du dich gut?",
                    "Sitra: Ja, ich fühle mich viel besser. Ich habe mich angemeldet in einem Yoga-Kurs.",
                    "Noro: Wirklich? Ich interessiere mich auch dafür, aber ich habe keine Zeit.",
                    "Sitra: Du musst dich nicht beeilen. Einmal pro Woche reicht.",
                    "Noro: Ich habe mich letzten Monat erkältet und war lange schwach.",
                    "Sitra: Dann ruh dich aus und fang langsam an. Ich habe mir auch einen Plan gemacht.",
                    "Noro: Klingt gut. Treffen wir uns am Samstag im Park?",
                    "Sitra: Gerne. Ich freue mich darauf!",
                ],
                "fr": [
                    "Noro : Tu as l'air détendue. Tu récupères bien ?",
                    "Sitra : Oui, je me sens beaucoup mieux. Je me suis inscrite à un cours de yoga.",
                    "Noro : Vraiment ? Ça m'intéresse aussi, mais je n'ai pas le temps.",
                    "Sitra : Tu n'as pas à te presser. Une fois par semaine suffit.",
                    "Noro : Je me suis enrhumée le mois dernier et j'ai été longtemps faible.",
                    "Sitra : Alors repose-toi et commence doucement. Je me suis aussi fait un plan.",
                    "Noro : Ça a l'air bien. On se retrouve samedi au parc ?",
                    "Sitra : Volontiers. Je m'en réjouis !",
                ],
            },
            "resume": ("Pronoms réfléchis : mich, dich, sich, uns, euch, sich "
                       "(accusatif) ; mir, dir, sich, uns, euch, sich (datif). "
                       "Le datif apparaît quand un COD est déjà présent. Le "
                       "pronom se place juste après le verbe conjugué."),
            "essentiel": [
                "Accusatif : mich, dich, sich…",
                "Datif : mir, dir, sich… (Ich wasche mir die Hände).",
                "Le pronom suit le verbe conjugué.",
                "Certains verbes n'existent qu'avec sich.",
                "Apprendre le verbe avec son pronom.",
            ],
        },
        {
            "cle": "m08-l04",
            "ordre": 4,
            "minutes": 28,
            "titre_de": "Zweiteilige Konnektoren",
            "titre_fr": "Les connecteurs en deux parties",
            "objectifs": [
                "Employer nicht nur … sondern auch, sowohl … als auch.",
                "Utiliser entweder … oder, weder … noch.",
                "Maîtriser je … desto (aperçu).",
                "Construire des phrases équilibrées et nuancées.",
            ],
            "intro": ("Ces connecteurs fonctionnent **par paires** : le premier "
                      "élément annonce le second, qui doit venir. Ils "
                      "structurent les idées et sont très appréciés à l'écrit "
                      "du B1 — à condition de les employer correctement."),
            "explication": [
                {"titre": "1. nicht nur … sondern auch",
                 "texte": ("*Ich spreche nicht nur Deutsch, sondern auch "
                           "Englisch.* (non seulement … mais aussi). Renforce "
                           "l'information en l'élargissant.")},
                {"titre": "2. sowohl … als auch",
                 "texte": ("*Ich spreche sowohl Deutsch als auch Englisch.* "
                           "Même sens, registre plus soutenu. Attention : "
                           "*sowohl* ne s'emploie pas seul.")},
                {"titre": "3. entweder … oder",
                 "texte": ("*Ich fahre entweder mit dem Zug oder mit dem Auto.* "
                           "(soit … soit). L'alternative est exclusive. Ne pas "
                           "confondre avec *oder* seul, plus simple.")},
                {"titre": "4. weder … noch",
                 "texte": ("*Ich habe weder Zeit noch Geld.* (ni … ni). "
                           "**weder** est déjà une négation : la phrase ne "
                           "contient pas de *nicht* supplémentaire.")},
                {"titre": "5. je … desto (aperçu)",
                 "texte": ("*Je mehr ich lerne, desto besser verstehe ich.* "
                           "(plus … plus). Le verbe suit **je** à la fin, et "
                           "**desto** entraîne l'inversion. Vu en détail au "
                           "module 12.")},
            ],
            "comparaison_fr": ("Le français a des équivalents exacts (non "
                               "seulement… mais aussi, soit… soit, ni… ni) mais "
                               "les place différemment. En allemand, le premier "
                               "élément occupe souvent la position 1 ou la "
                               "position initiale du groupe nié, ce qui "
                               "modifie l'ordre des mots."),
            "erreurs": [
                {"faux": "Nicht nur ich spreche Deutsch, sondern Englisch auch.",
                 "juste": "Ich spreche nicht nur Deutsch, sondern auch Englisch.",
                 "pourquoi": ("La paire encadre les deux éléments comparés.")},
                {"faux": "Ich habe weder Zeit nicht noch Geld.",
                 "juste": "Ich habe weder Zeit noch Geld.",
                 "pourquoi": ("weder … noch est déjà négatif : pas de nicht.")},
                {"faux": "Entweder ich fahre mit dem Zug oder mit dem Auto.",
                 "juste": "Ich fahre entweder mit dem Zug oder mit dem Auto.",
                 "pourquoi": ("entweder vient après le verbe, dans le groupe "
                              "verbal.")},
                {"faux": "Sowohl ich spreche Deutsch als auch Englisch.",
                 "juste": "Ich spreche sowohl Deutsch als auch Englisch.",
                 "pourquoi": ("sowohl … als auch encadre les deux éléments "
                              "comparés, après le verbe.")},
            ],
            "exceptions": [
                "**nicht nur …, sondern auch** peut encadrer des propositions "
                "complètes : *Nicht nur, dass er zu spät kam, sondern er "
                "entschuldigte sich auch nicht.*",
                "**weder … noch** peut se placer en tête : *Weder Zeit noch "
                "Geld habe ich.*",
                "**entweder … oder** se combine souvent avec une question : "
                "*Entweder du kommst mit, oder du bleibst hier.*",
            ],
            "vocabulaire": [
                ["sowohl … als auch", "", "aussi bien … que", "Sowohl Sport als auch Ernährung sind wichtig.",
                 "Le sport comme l'alimentation sont importants."],
                ["entweder … oder", "", "soit … soit", "Entweder heute oder morgen.",
                 "Soit aujourd'hui, soit demain."],
                ["weder … noch", "", "ni … ni", "Weder Tee noch Kaffee.",
                 "Ni thé ni café."],
                ["nicht nur … sondern auch", "", "non seulement … mais aussi",
                 "Nicht nur gesund, sondern auch lecker.", "Non seulement sain, mais aussi bon."],
                ["einerseits … andererseits", "", "d'un côté … de l'autre",
                 "Einerseits ja, andererseits nein.", "D'un côté oui, de l'autre non."],
                ["zwar … aber", "", "certes … mais", "Zwar teuer, aber gut.",
                 "Certes cher, mais bon."],
                ["je … desto", "", "plus … plus", "Je mehr, desto besser.",
                 "Plus il y en a, mieux c'est."],
                ["die Alternative, -n", "", "l'alternative", "Es gibt keine Alternative.",
                 "Il n'y a pas d'alternative."],
                ["die Entscheidung, -en", "", "la décision", "Die Entscheidung ist schwer.",
                 "La décision est difficile."],
                ["sich entscheiden", "", "décider", "Ich kann mich nicht entscheiden.",
                 "Je n'arrive pas à décider."],
                ["die Wahl, -en", "", "le choix", "Die Wahl ist frei.",
                 "Le choix est libre."],
                ["gleichzeitig", "", "simultanément", "Beides gleichzeitig ist schwer.",
                 "Les deux en même temps, c'est difficile."],
                ["verzichten auf", "", "renoncer à", "Ich verzichte auf beides.",
                 "Je renonce aux deux."],
                ["die Ergänzung, -en", "", "le complément", "Sport ist eine gute Ergänzung.",
                 "Le sport est un bon complément."],
                ["die Balance", "", "l'équilibre", "Die Balance ist wichtig.",
                 "L'équilibre est important."],
            ],
            "familles": [
                {"titre": "die Wahl — le choix",
                 "liste": [("die Wahl", "le choix"), ("wählen", "choisir"),
                           ("die Auswahl", "la sélection"),
                           ("die Wahlmöglichkeit", "la possibilité de choix")]},
                {"titre": "sich entscheiden — décider",
                 "liste": [("sich entscheiden", "décider"), ("die Entscheidung", "la décision"),
                           ("entscheidend", "décisif"),
                           ("unentschieden", "indécis")]},
            ],
            "synonymes": [
                ("sowohl … als auch", "nicht nur … sondern auch", "les deux termes"),
                ("entweder … oder", "oder", "alternative exclusive / simple choix"),
                ("weder … noch", "nicht … und nicht", "ni…ni / pas…et pas"),
            ],
            "antonymes": [
                ("entweder … oder", "sowohl … als auch", "l'un ou l'autre / les deux"),
                ("weder … noch", "sowohl … als auch", "ni l'un ni l'autre / les deux"),
                ("die Entscheidung", "der Zweifel", "la décision / le doute"),
            ],
            "expressions": [
                ["Nicht nur …, sondern auch …", "Non seulement …, mais aussi …", "Élargir une information."],
                ["Weder Fisch noch Fleisch.", "Ni chair ni poisson (rester vague).", "Expression figée."],
                ["Entweder ganz oder gar nicht.", "Tout ou rien.", "Expression motivante."],
                ["Zwar …, aber …", "Certes …, mais …", "Concession."],
                ["Je länger, desto besser.", "Plus longtemps, mieux c'est.", "Aperçu du module 12."],
            ],
            "dialogue": {
                "titre": "Ein neuer Lebensstil",
                "presentation": ("Deux amies comparent leurs habitudes avec "
                                 "les connecteurs en deux parties."),
                "de": [
                    "Kanto: Ich mache sowohl Sport als auch Meditation.",
                    "Hoby: Wirklich? Ich habe weder Zeit noch Energie dafür.",
                    "Kanto: Es geht nicht nur um Zeit, sondern auch um Gewohnheit.",
                    "Hoby: Da hast du recht. Aber ich muss mich entweder morgens oder abends entscheiden.",
                    "Kanto: Genau. Einerseits ist morgens besser, andererseits ist abends ruhiger.",
                    "Hoby: Zwar schwer, aber ich versuche es. Je nachdem, wie ich mich fühle.",
                    "Kanto: Und was isst du?",
                    "Hoby: Ich esse sowohl Gemüse als auch Reis, aber weder Zucker noch Fast Food.",
                ],
                "fr": [
                    "Kanto : Je fais à la fois du sport et de la méditation.",
                    "Hoby : Vraiment ? Moi, je n'ai ni le temps ni l'énergie pour ça.",
                    "Kanto : Ce n'est pas seulement une question de temps, mais aussi d'habitude.",
                    "Hoby : Tu as raison. Mais je dois décider soit le matin, soit le soir.",
                    "Kanto : Exactement. D'un côté, le matin est mieux, de l'autre, le soir est plus calme.",
                    "Hoby : Certes difficile, mais je vais essayer. Selon comment je me sens.",
                    "Kanto : Et que manges-tu ?",
                    "Hoby : Je mange à la fois des légumes et du riz, mais ni sucre ni malbouffe.",
                ],
            },
            "resume": ("Paires corrélatives : nicht nur … sondern auch, sowohl … "
                       "als auch, entweder … oder, weder … noch, einerseits … "
                       "andererseits, zwar … aber, je … desto. Le premier "
                       "élément annonce le second, qui ne peut pas être omis."),
            "essentiel": [
                "weder … noch est déjà négatif.",
                "entweder … oder = alternative exclusive.",
                "sowohl … als auch = les deux, registre soutenu.",
                "je … desto : verbe en fin après je, inversion après desto.",
                "Ne jamais supprimer la seconde partie de la paire.",
            ],
        },
    ],
})


# ===========================================================================
# MODULE 9 — Kunststücke
# ===========================================================================
MODULES.append({
    "cle": "m09",
    "numero": 9,
    "titre_de": "Kunststücke",
    "titre_fr": "Tours d'artiste — arts et culture",
    "resume_fr": ("Parler d'art, de spectacles et de créativité, maîtriser la "
                  "place de nicht, employer les adjectifs sans article, "
                  "commenter une œuvre et défendre un jugement esthétique."),
    "chapitre_manuel": "Netzwerk neu B1 — Kap. 9 « Kunststücke » (p. 100-115)",
    "grammaire": ("Stellung von nicht · Adjektive ohne Artikel"),
    "lecons": [
        {
            "cle": "m09-l01",
            "ordre": 1,
            "minutes": 30,
            "titre_de": "Die Stellung von nicht",
            "titre_fr": "La place de nicht dans la phrase",
            "objectifs": [
                "Placer nicht selon la fonction du mot nié.",
                "Distinguer la négation de phrase et la négation de mot.",
                "Nier une subordonnée au bon endroit.",
                "Éviter les placements calqués sur le français.",
            ],
            "intro": ("La place de *nicht* n'est pas libre : elle indique **ce "
                      "que l'on nie**. Déplacée, elle change le sens de la "
                      "phrase. C'est une des différences les plus sensibles "
                      "avec le français, où « ne … pas » encadre le verbe."),
            "explication": [
                {"titre": "1. La règle générale",
                 "texte": ("*nicht* se place **le plus à droite possible**, "
                           "après tous les compléments, devant le participe ou "
                           "l'infinitif final : *Ich habe gestern den Film "
                           "**nicht** gesehen.*")},
                {"titre": "2. Devant ce qu'on nie précisément",
                 "texte": ("Si l'on nie un élément particulier, nicht vient "
                           "**juste devant** : *Ich fahre **nicht** nach Berlin* "
                           "(mais ailleurs), *Ich fahre **nicht** morgen* (mais "
                           "un autre jour), *Nicht ich habe das gesagt* (mais "
                           "quelqu'un d'autre).")},
                {"titre": "3. Devant un adjectif ou un adverbe",
                 "texte": ("*Das ist **nicht** teuer.* *Er arbeitet **nicht** "
                           "schnell.* La négation précède l'adjectif attribut "
                           "ou l'adverbe qu'elle modifie.")},
                {"titre": "4. Dans une subordonnée",
                 "texte": ("*Ich weiß, dass er **nicht** kommt.* *Ich glaube, "
                           "dass sie das **nicht** verstanden hat.* Le verbe "
                           "reste à la fin, nicht se place devant le groupe "
                           "verbal final.")},
                {"titre": "5. Négation de phrase",
                 "texte": ("Pour nier toute la phrase, on peut placer nicht en "
                           "tête : *Nicht, dass ich das schlecht finde, aber…* "
                           "(ce n'est pas que je trouve cela mauvais, mais…). "
                           "Très fréquent à l'oral pour atténuer.")},
            ],
            "comparaison_fr": ("Le français encadre le verbe : « je ne "
                               "comprends pas ». L'allemand place la négation "
                               "selon l'élément nié — ce qui permet de nier "
                               "**un seul mot** sans changer la phrase. À "
                               "l'oral, l'accent tonique accompagne nicht."),
            "erreurs": [
                {"faux": "Ich nicht habe das gesagt.",
                 "juste": "Ich habe das nicht gesagt.",
                 "pourquoi": ("nicht se place après les compléments.")},
                {"faux": "Ich habe nicht gestern den Film gesehen.",
                 "juste": "Ich habe gestern den Film nicht gesehen.",
                 "pourquoi": ("Ici on nie le film, pas la date : nicht va à "
                              "droite. *Nicht gestern* signifierait « pas hier "
                              "mais un autre jour ».")},
                {"faux": "Das ist teuer nicht.",
                 "juste": "Das ist nicht teuer.",
                 "pourquoi": ("nicht précède l'adjectif attribut.")},
                {"faux": "Ich weiß, dass er kommt nicht.",
                 "juste": "Ich weiß, dass er nicht kommt.",
                 "pourquoi": ("nicht précède le verbe final.")},
            ],
            "exceptions": [
                "Avec **sondern**, la négation est souvent reprise "
                "explicitement : *Nicht heute, sondern morgen.*",
                "**nicht** peut nier un nom défini : *Ich kenne nicht den "
                "Autor, sondern nur das Buch* (mais le placement est alors "
                "marqué).",
                "Les adverbes de négation *gar nicht*, *überhaupt nicht*, "
                "*noch nicht* se placent comme nicht.",
            ],
            "vocabulaire": [
                ["die Kunst", "", "l'art", "Kunst ist Geschmackssache.",
                 "L'art, c'est une question de goût."],
                ["das Kunstwerk, -e", "", "l'œuvre d'art",
                 "Das Kunstwerk hängt im Museum.", "L'œuvre est exposée au musée."],
                ["die Ausstellung, -en", "", "l'exposition",
                 "Die Ausstellung ist noch bis Sonntag offen.", "L'exposition est ouverte jusqu'à dimanche."],
                ["der Künstler, -", "", "l'artiste", "Der Künstler lebt in Berlin.",
                 "L'artiste vit à Berlin."],
                ["die Bühne, -n", "", "la scène", "Sie steht gern auf der Bühne.",
                 "Elle aime être sur scène."],
                ["das Publikum", "", "le public", "Das Publikum war begeistert.",
                 "Le public était enthousiaste."],
                ["begeistern", "", "enthousiasmer", "Der Film hat mich begeistert.",
                 "Le film m'a enthousiasmé."],
                ["beeindruckend", "", "impressionnant", "Ein beeindruckendes Bild.",
                 "Une image impressionnante."],
                ["gefallen", "gefiel, hat gefallen", "plaire",
                 "Mir gefällt das Bild nicht.", "Cette image ne me plaît pas."],
                ["der Geschmack", "", "le goût", "Über Geschmack lässt sich streiten.",
                 "Des goûts et des couleurs on ne discute pas."],
                ["kreativ", "", "créatif", "Sie ist sehr kreativ.",
                 "Elle est très créative."],
                ["die Darstellung, -en", "", "la représentation",
                 "Die Darstellung ist abstrakt.", "La représentation est abstraite."],
                ["die Bedeutung, -n", "", "la signification",
                 "Was ist die Bedeutung davon?", "Quelle en est la signification ?"],
                ["der Eindruck, -ä+e", "", "l'impression",
                 "Ich hatte einen starken Eindruck.", "J'ai eu une forte impression."],
                ["bewundern", "", "admirer", "Ich bewundere ihre Arbeit.",
                 "J'admire son travail."],
            ],
            "familles": [
                {"titre": "die Kunst — l'art",
                 "liste": [("die Kunst", "l'art"), ("der Künstler", "l'artiste"),
                           ("künstlich", "artificiel"), ("die Kunsthalle", "le centre d'art")]},
                {"titre": "die Ausstellung — l'exposition",
                 "liste": [("die Ausstellung", "l'exposition"),
                           ("ausstellen", "exposer"),
                           ("der Aussteller", "l'exposant"),
                           ("die Ausstellungsfläche", "la surface d'exposition")]},
            ],
            "synonymes": [
                ("das Kunstwerk", "das Werk", "l'œuvre"),
                ("beeindruckend", "eindrucksvoll", "impressionnant"),
                ("begeistern", "faszinieren", "enthousiasmer / fasciner"),
            ],
            "antonymes": [
                ("begeistern", "langweilen", "enthousiasmer / ennuyer"),
                ("beeindruckend", "enttäuschend", "impressionnant / décevant"),
                ("kreativ", "unfantasievoll", "créatif / sans imagination"),
            ],
            "expressions": [
                ["Das spricht mich nicht an.", "Cela ne me touche pas.", "Avis esthétique négatif."],
                ["Das ist nicht mein Geschmack.", "Ce n'est pas mon goût.", "nicht devant le nom nié."],
                ["Was hältst du davon?", "Qu'en penses-tu ?", "Demander un avis."],
                ["Ich habe einen anderen Eindruck.", "J'ai une autre impression.", "Nuancer."],
                ["Nicht schlecht!", "Pas mal !", "Négation de phrase atténuée."],
            ],
            "dialogue": {
                "titre": "In der Galerie",
                "presentation": ("Deux visiteurs commentent une exposition ; "
                                 "ils nuancent avec nicht et kein."),
                "de": [
                    "Mialy: Das Bild gefällt mir nicht besonders.",
                    "Tahina: Mir auch nicht. Ich finde die Farben nicht passend.",
                    "Mialy: Nicht das Bild selbst stört mich, sondern der Rahmen.",
                    "Tahina: Interessant. Ich habe einen ganz anderen Eindruck.",
                    "Mialy: Das ist keine Kritik am Künstler — Kunst ist Geschmackssache.",
                    "Tahina: Genau. Ich bin nicht begeistert, aber ich bewundere die Arbeit.",
                    "Mialy: Das nächste Bild ist beeindruckender.",
                    "Tahina: Ja, das ist nicht zu übersehen.",
                ],
                "fr": [
                    "Mialy : Ce tableau ne me plaît pas particulièrement.",
                    "Tahina : À moi non plus. Je trouve les couleurs peu adaptées.",
                    "Mialy : Ce n'est pas le tableau lui-même qui me gêne, mais le cadre.",
                    "Tahina : Intéressant. J'ai une impression complètement différente.",
                    "Mialy : Ce n'est pas une critique de l'artiste — l'art, c'est une affaire de goût.",
                    "Tahina : Exactement. Je ne suis pas enthousiasmée, mais j'admire le travail.",
                    "Mialy : Le tableau suivant est plus impressionnant.",
                    "Tahina : Oui, ça ne se rate pas.",
                ],
            },
            "resume": ("nicht se place le plus à droite possible ; s'il nie un "
                       "élément précis, il se met juste devant lui. Devant un "
                       "adjectif attribut, ebenfalls devant. Dans une "
                       "subordonnée, devant le verbe final."),
            "essentiel": [
                "nicht après les compléments.",
                "nicht devant un adjectif attribut.",
                "Nicht gestern = pas hier (et non : pas le film).",
                "Dans une subordonnée : nicht + verbe final.",
                "Version atténuée : Nicht, dass ich das schlecht finde, aber…",
            ],
        },
        {
            "cle": "m09-l02",
            "ordre": 2,
            "minutes": 30,
            "titre_de": "Adjektive ohne Artikel",
            "titre_fr": "Les adjectifs sans article",
            "objectifs": [
                "Maîtriser la déclinaison forte de l'adjectif.",
                "Employer un adjectif substantivé.",
                "Traiter le cas des adjectifs au comparatif.",
                "Reconnaître les emplois au neutre et au pluriel.",
            ],
            "intro": ("Quand il n'y a pas d'article devant le nom, l'adjectif "
                      "porte **lui-même** la marque du cas et du genre : *guter "
                      "Wein*, *guten Weins*, *gutem Wein*. C'est la "
                      "déclinaison **forte**, distincte de la faible vue avec "
                      "der/die/das."),
            "explication": [
                {"titre": "1. Les terminaisons normales",
                 "texte": ("Masculin : guter (nom.), guten (acc.), gutem "
                           "(dat.), guten (gén.). Féminin : gute, gute, guter, "
                           "guter. Neutre : gutes, gutes, gutem, guten. Pluriel : "
                           "gute, gute, guten, guter.")},
                {"titre": "2. Pourquoi c'est simple",
                 "texte": ("Les terminaisons sont **celles de l'article défini** "
                           "sauf au génitif masculin et neutre (où l'adjectif "
                           "prend -en). C'est un repère : si l'article défini "
                           "aurait la terminaison -er, -es, -em, l'adjectif la "
                           "prend aussi.")},
                {"titre": "3. Dans les expressions courantes",
                 "texte": ("*mit großem Interesse* (avec grand intérêt), *aus "
                           "gutem Grund* (à juste titre), *in kurzer Zeit* (en "
                           "peu de temps), *bei schlechtem Wetter* (par mauvais "
                           "temps). Ces tours sont figés : les mémoriser évite "
                           "de réfléchir à chaque fois.")},
                {"titre": "4. Les adjectifs substantivés",
                 "texte": ("*der/die Deutsche* (l'Allemand), *ein Bekannter* "
                           "(une connaissance), *der/die Angestellte* "
                           "(l'employé). Ils suivent la déclinaison adjectivale "
                           "et non celle du nom : *mit einem Bekannten*, *den "
                           "Deutschen*.")},
                {"titre": "5. Comparatif et superlatif",
                 "texte": ("*mit schnellerem Auto*, *aus bester Absicht*, "
                           "*nach längstem Warten*. Le comparatif et le "
                           "superlatif se déclinent de la même manière que le "
                           "positif, avec la marque en plus.")},
            ],
            "comparaison_fr": ("Le français n'a pas de déclinaison adjectivale : "
                               "l'adjectif est invariable en cas. L'allemand "
                               "l'accorde en genre, nombre et cas, et quand il "
                               "n'y a pas d'article, l'adjectif est la **seule** "
                               "marque du cas."),
            "erreurs": [
                {"faux": "Ich trinke guter Wein.",
                 "juste": "Ich trinke guten Wein.",
                 "pourquoi": ("Accusatif avec nom masculin sans article : "
                              "guten.")},
                {"faux": "mit gutes Wetter",
                 "juste": "mit gutem Wetter",
                 "pourquoi": ("Datif neutre sans article : -em.")},
                {"faux": "aus guter Grund",
                 "juste": "aus gutem Grund",
                 "pourquoi": ("Datif masculin : -em.")},
                {"faux": "ein Bekannte",
                 "juste": "ein Bekannter",
                 "pourquoi": ("Adjectif substantivé masculin nominatif : -er.")},
            ],
            "exceptions": [
                "Après **etwas**, **nichts**, **viel**, **wenig**, l'adjectif "
                "est souvent décliné fortement : *nichts Neues*, *etwas "
                "Wichtiges*.",
                "Après **alle**, **beide**, **manche**, l'adjectif prend -en : "
                "*alle jungen Leute*.",
                "L'adjectif au superlatif après **am** reste invariable : *am "
                "besten*.",
            ],
            "vocabulaire": [
                ["der Künstler, -", "", "l'artiste", "Ein bekannter Künstler.",
                 "Un artiste connu."],
                ["bekannt", "", "connu", "Sie ist eine bekannte Sängerin.",
                 "C'est une chanteuse connue."],
                ["ausgezeichnet", "", "excellent", "Ausgezeichnete Musik.",
                 "De la musique excellente."],
                ["mit großem Interesse", "", "avec grand intérêt",
                 "Ich habe mit großem Interesse gelesen.", "J'ai lu avec grand intérêt."],
                ["aus gutem Grund", "", "à juste titre", "Aus gutem Grund feiern wir.",
                 "C'est à juste titre que nous fêtons."],
                ["bei schlechtem Wetter", "", "par mauvais temps",
                 "Bei schlechtem Wetter bleiben wir drin.", "Par mauvais temps, nous restons à l'intérieur."],
                ["in kurzer Zeit", "", "en peu de temps",
                 "Er lernt in kurzer Zeit viel.", "Il apprend beaucoup en peu de temps."],
                ["etwas Neues", "", "quelque chose de nouveau",
                 "Ich möchte etwas Neues sehen.", "Je voudrais voir quelque chose de nouveau."],
                ["nichts Wichtiges", "", "rien d'important",
                 "Es gibt nichts Wichtiges zu sagen.", "Il n'y a rien d'important à dire."],
                ["der Bekannte, -n", "", "la connaissance (personne)",
                 "Ein Bekannter von mir ist Kurator.", "Une de mes connaissances est conservateur."],
                ["der Angestellte, -n", "", "l'employé",
                 "Die Angestellten streiken.", "Les employés font grève."],
                ["der Verwandte, -n", "", "le parent", "Meine Verwandten kommen.",
                 "Mes parents arrivent."],
                ["spannend", "", "passionnant", "Ein spannendes Buch.",
                 "Un livre passionnant."],
                ["anspruchsvoll", "", "exigeant", "Anspruchsvolle Kunst.",
                 "Un art exigeant."],
                ["außergewöhnlich", "", "exceptionnel", "Außergewöhnliche Farben.",
                 "Des couleurs exceptionnelles."],
            ],
            "familles": [
                {"titre": "kennen — connaître",
                 "liste": [("kennen", "connaître"), ("bekannt", "connu"),
                           ("der Bekannte", "la connaissance"),
                           ("die Bekanntschaft", "la connaissance (relation)")]},
                {"titre": "die Kunst — l'art",
                 "liste": [("die Kunst", "l'art"), ("künstlerisch", "artistique"),
                           ("die Kunstform", "la forme artistique"),
                           ("der Kunstmarkt", "le marché de l'art")]},
            ],
            "synonymes": [
                ("ausgezeichnet", "hervorragend", "excellent"),
                ("spannend", "fesselnd", "passionnant"),
                ("außergewöhnlich", "ungewöhnlich", "exceptionnel / inhabituel"),
            ],
            "antonymes": [
                ("ausgezeichnet", "miserabel", "excellent / misérable"),
                ("bekannt", "unbekannt", "connu / inconnu"),
                ("anspruchsvoll", "anspruchslos", "exigeant / peu exigeant"),
            ],
            "expressions": [
                ["mit großem Interesse", "avec grand intérêt", "Formule écrite."],
                ["aus gutem Grund", "à juste titre", "Justifier une décision."],
                ["etwas Neues", "quelque chose de nouveau", "Adjectif substantivé neutre."],
                ["nichts Besonderes", "rien de spécial", "Réponse courante."],
                ["ein Bekannter von mir", "une de mes connaissances", "Adjectif substantivé."],
            ],
            "dialogue": {
                "titre": "Ein Gespräch über ein Buch",
                "presentation": ("Un bibliothécaire conseille une lectrice avec "
                                 "des adjectifs sans article."),
                "de": [
                    "Frau Mertens: Ich suche etwas Spannendes für den Urlaub.",
                    "Herr Oka: Da habe ich gutes Material. Kennen Sie diesen Autor?",
                    "Frau Mertens: Nein, er ist mir unbekannt.",
                    "Herr Oka: Er schreibt anspruchsvolle Romane mit großem Humor.",
                    "Frau Mertens: Klingt gut. Ist es etwas Leichtes?",
                    "Herr Oka: Nicht unbedingt. Aber aus gutem Grund empfiehlt ihn die Presse.",
                    "Frau Mertens: Dann nehme ich es mit. Danke für guten Rat.",
                    "Herr Oka: Gern. Bei schönem Wetter lesen Sie es im Park!",
                ],
                "fr": [
                    "Mme Mertens : Je cherche quelque chose de passionnant pour les vacances.",
                    "M. Oka : J'ai de bonnes choses. Connaissez-vous cet auteur ?",
                    "Mme Mertens : Non, il m'est inconnu.",
                    "M. Oka : Il écrit des romans exigeants avec beaucoup d'humour.",
                    "Mme Mertens : Cela semble bien. Est-ce quelque chose de léger ?",
                    "M. Oka : Pas forcément. Mais c'est à juste titre que la presse le recommande.",
                    "Mme Mertens : Alors je le prends. Merci pour le bon conseil.",
                    "M. Oka : Volontiers. Par beau temps, lisez-le au parc !",
                ],
            },
            "resume": ("Sans article, l'adjectif prend la terminaison de "
                       "l'article défini (sauf au génitif masculin/neutre : "
                       "-en). Les adjectifs substantivés suivent cette "
                       "déclinaison. Comparatif et superlatif se déclinent "
                       "aussi."),
            "essentiel": [
                "guter Wein, guten Wein, gutem Wein.",
                "mit großem Interesse, aus gutem Grund.",
                "etwas Neues, nichts Wichtiges.",
                "ein Bekannter, die Angestellten.",
                "Les expressions figées se mémorisent telles quelles.",
            ],
        },
    ],
})
