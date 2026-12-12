# -*- coding: utf-8 -*-
"""Chapitre 6 — Zeit mit Freunden.

Inviter et répondre à une invitation, le week-end et les sorties, le parfait
(Perfekt) avec haben et sein, les verbes de loisirs au passé.

**Contenu original.** La progression suit celle du chapitre 6 du manuel de
référence ; les dialogues, les exemples et les exercices sont écrits pour
TIC MASTER.
"""

LEÇONS = [
    # -----------------------------------------------------------------------
    {
        "cle": "c06-l01",
        "ordre": 1,
        "minutes": 32,
        "titre_de": "Hast du Lust? — Einladungen und Verabredungen",
        "titre_fr": "Ça te dit ? — Invitations et rendez-vous",
        "objectifs": [
            "Inviter quelqu'un à une activité et répondre à une invitation.",
            "Employer les formules de proposition et de refus poli.",
            "Utiliser les verbes de modalité au négatif.",
            "Comprendre les messages écrits : SMS, invitations, courriels.",
        ],
        "intro": (
            "Inviter un ami en allemand ne se fait pas avec une seule phrase. Il y "
            "a le ton familier — *Hast du Lust?* —, le ton neutre — *Wollen wir …?* "
            "— et le ton soutenu — *Hätten Sie Zeit?*. Et refuser demande autant de "
            "soin que proposer : un refus sec ferme une porte, un refus expliqué la "
            "laisse ouverte."
        ),
        "explication": [
            {
                "titre": "1. Proposer — trois registres",
                "texte": (
                    "| Registre | Formule | Sens |\n|---|---|---|\n"
                    "| **Familier** | **Hast du Lust?** | Ça te dit ? |\n"
                    "| **Familier** | **Hast du Zeit?** | Tu as du temps ? |\n"
                    "| **Neutre** | **Wollen wir …?** | On … ? |\n"
                    "| **Neutre** | **Wir könnten …** | On pourrait … |\n"
                    "| **Soutenu** | **Hätten Sie Zeit?** | Auriez-vous du temps ? |\n\n"
                    "La structure la plus fréquente : **Hast du Lust, … zu …?**\n"
                    "- *Hast du Lust, ins Kino zu gehen?* — Ça te dit d'aller au cinéma ?\n"
                    "- *Hast du Lust, am Samstag zu kommen?* — Ça te dit de venir samedi ?\n\n"
                    "L'infinitif avec zu va à la fin, comme toujours dans une "
                    "proposition infinitive."
                ),
            },
            {
                "titre": "2. Accepter — et montrer son enthousiasme",
                "texte": (
                    "**Acceptations de base :**\n"
                    "- **Ja, gern!** — Oui, volontiers !\n"
                    "- **Gerne!** — Avec plaisir ! (très fréquent)\n"
                    "- **Klar!** — Bien sûr ! (familier)\n"
                    "- **Das klingt gut!** — Ça a l'air bien !\n\n"
                    "**Avec enthousiasme :**\n"
                    "- **Super!** / **Toll!** / **Genial!** — Super ! / Génial ! / Génial !\n"
                    "- **Da freue ich mich!** — J'en suis ravi(e) !\n"
                    "- **Das ist eine tolle Idee!** — C'est une super idée !\n\n"
                    "Retiens **gerne** : c'est l'acceptation la plus utile, polie, "
                    "courte, utilisable dans presque toutes les situations."
                ),
            },
            {
                "titre": "3. Refuser — la formule en trois parties",
                "texte": (
                    "Un refus poli allemand suit presque toujours ce modèle :\n\n"
                    "**1. Le regret** → **2. La raison** → **3. La contre-proposition**\n\n"
                    "- *Leider kann ich am Samstag nicht.* (regret)\n"
                    "  *Ich muss arbeiten.* (raison)\n"
                    "  *Aber am Sonntag habe ich Zeit.* (contre-proposition)\n\n"
                    "L'adverbe **leider** (malheureusement) est indispensable en "
                    "position 1. Sans lui, le refus paraît brutal.\n\n"
                    "Autres raisons : *Ich habe keine Zeit.* · *Ich bin schon informiert "
                    "…* · *Ich bin krank.* · *Meine Eltern kommen zu Besuch.*"
                ),
            },
            {
                "titre": "4. Annuler ou décaler",
                "texte": (
                    "Il faut parfois se désengager :\n\n"
                    "- **Es tut mir leid, aber ich muss absagen.** — Je suis désolé, je "
                    "dois annuler.\n"
                    "- **Können wir das verschieben?** — Pouvons-nous décaler ?\n"
                    "- **Passt es dir nächste Woche?** — Ça te va la semaine prochaine ?\n"
                    "- **Ich melde mich.** — Je te recontacte.\n\n"
                    "**absagen** (annuler) et **zusagen** (accepter) sont séparables : "
                    "*Ich **sage** den Termin **ab**.* · *Ich **sage** für Samstag "
                    "**zu**.*"
                ),
            },
            {
                "titre": "5. Comprendre une invitation écrite",
                "texte": (
                    "Un SMS ou courriel allemand suit souvent ce schéma :\n\n"
                    "*Hallo [prénom], hast du am [jour] Zeit? Wir wollen ins [lieu] "
                    "gehen. Treffen wir uns um [heure] vor dem [lieu]? Sag mir bitte "
                    "Bescheid. Liebe Grüße, [prénom]*\n\n"
                    "Vocabulaire du message :\n"
                    "- **Bescheid sagen** — prévenir, répondre\n"
                    "- **Liebe Grüße / LG** — affectueusement (formule de fin)\n"
                    "- **Viele Grüße** — bien cordialement (plus neutre)\n"
                    "- **Bis dann!** — À bientôt !\n"
                    "- **LG** est l'abréviation de « Liebe Grüße » dans les SMS."
                ),
            },
            {
                "titre": "6. Les pronoms personnels à l'accusatif — mich, dich, ihn, sie, es",
                "texte": (
                    "Quand on veut éviter de répéter un nom déjà cité, on emploie un "
                    "**pronom**. Comme ce nom est complément d'objet, le pronom se met "
                    "à l'**accusatif**.\n\n"
                    "| Nominatif | Accusatif | Français |\n|---|---|---|\n"
                    "| ich | **mich** | moi |\n"
                    "| du | **dich** | toi |\n"
                    "| er | **ihn** | lui |\n"
                    "| sie | **sie** | elle |\n"
                    "| es | **es** | lui (neutre) |\n"
                    "| wir | **uns** | nous |\n"
                    "| ihr | **euch** | vous |\n"
                    "| sie / Sie | **sie / Sie** | eux, elles / vous |\n\n"
                    "Cinq formes seulement changent : **mich, dich, ihn, uns, euch**. "
                    "Pour *sie* et *es*, rien ne bouge.\n\n"
                    "**En contexte** :\n"
                    "- *Kennst du Luca? — Ja, ich kenne **ihn** gut.*\n"
                    "- *Wo ist die Einladung? — Ich habe **sie** schon.*\n"
                    "- *Hast du das Geschenk? — Ja, ich habe **es**.*\n"
                    "- *Ladet ihr uns ein? — Ja, wir laden **euch** ein.*\n"
                    "- *Er ruft **mich** heute Abend an.* — Il m'appelle ce soir.\n\n"
                    "**Position** : le pronom à l'accusatif vient **tout de suite après "
                    "le verbe conjugué**, avant les compléments ordinaires : "
                    "*Ich rufe **ihn** heute an.* (et non : Ich rufe heute ihn an.)\n\n"
                    "**Piège fréquent** : *mich* n'est pas *mir*. *mich* est un "
                    "complément d'objet direct, *mir* un destinataire. Comparez : "
                    "*Sie hilft **mir**.* (elle m'aide — datif) / *Sie liebt **mich**.* "
                    "(elle m'aime — accusatif)."
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — invitations",
            "points": [
                {"son": "ei", "explication": "« aï ».",
                 "exemples": ["Zeit → tsaït", "Einladung → AÏN-la-doung", "leider → LAÏ-da"]},
                {"son": "eu", "explication": "« oï ».",
                 "exemples": ["Freunde → FROÏN-de", "Lust → louste", "heute → HOÏ-te"]},
                {"son": "ch après i", "explication": "Chuintement doux.",
                 "exemples": ["ich → ih-ch", "nicht → nih-t", "mich → mih-ch"]},
                {"son": "g final", "explication": "Se prononce « ch » doux après i ou e.",
                 "exemples": ["Lustig → LOUS-tich", "billig → BI-lich", "zwanzig → TSVAN-tsich"]},
                {"son": "sch", "explication": "« ch » de « chat ».",
                 "exemples": ["Samstag → ZAMS-takh", "schade → CHA-de", "schön → cheune"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — invitations",
            "entrees": [
                {"de": "die Einladung, -en", "fr": "l'invitation",
                 "exemple": "Danke für die Einladung!", "exemple_fr": "Merci pour l'invitation !"},
                {"de": "einladen (lädt ein)", "fr": "inviter",
                 "exemple": "Ich lade dich zum Essen ein.", "exemple_fr": "Je t'invite à manger."},
                {"de": "die Lust", "fr": "l'envie",
                 "exemple": "Hast du Lust?", "exemple_fr": "Ça te dit ?"},
                {"de": "die Zeit", "fr": "le temps",
                 "exemple": "Ich habe keine Zeit.", "exemple_fr": "Je n'ai pas le temps."},
                {"de": "leider", "fr": "malheureusement",
                 "exemple": "Leider kann ich nicht.", "exemple_fr": "Malheureusement, je ne peux pas."},
                {"de": "absagen (sagt ab)", "fr": "annuler",
                 "exemple": "Ich muss leider absagen.", "exemple_fr": "Je dois malheureusement annuler."},
                {"de": "zusagen (sagt zu)", "fr": "accepter (une invitation)",
                 "exemple": "Ich sage für Samstag zu.", "exemple_fr": "J'accepte pour samedi."},
                {"de": "verschieben (verschiebt)", "fr": "décaler",
                 "exemple": "Können wir das verschieben?", "exemple_fr": "Pouvons-nous décaler ?"},
                {"de": "Bescheid sagen", "fr": "prévenir, répondre",
                 "exemple": "Sag mir bitte Bescheid.", "exemple_fr": "Dis-moi s'il te plaît."},
                {"de": "sich freuen (freut sich)", "fr": "se réjouir",
                 "exemple": "Ich freue mich sehr.", "exemple_fr": "Je me réjouis beaucoup."},
                {"de": "die Idee, -n", "fr": "l'idée",
                 "exemple": "Eine gute Idee!", "exemple_fr": "Une bonne idée !"},
                {"de": "gemeinsam / zusammen", "fr": "ensemble",
                 "exemple": "Wir machen das gemeinsam.", "exemple_fr": "Nous le faisons ensemble."},
                {"de": "die Party, -s", "fr": "la soirée, la fête",
                 "exemple": "Kommst du zur Party?", "exemple_fr": "Tu viens à la fête ?"},
                {"de": "das Fest, -e", "fr": "la fête",
                 "exemple": "Das Fest ist am Samstag.", "exemple_fr": "La fête est samedi."},
                {"de": "mitbringen (bringt mit)", "fr": "apporter (avec soi)",
                 "exemple": "Was soll ich mitbringen?", "exemple_fr": "Qu'est-ce que je dois apporter ?"},
                {"de": "nächste Woche", "fr": "la semaine prochaine",
                 "exemple": "Passt es dir nächste Woche?", "exemple_fr": "Ça te va la semaine prochaine ?"},
                {"de": "vielleicht", "fr": "peut-être",
                 "exemple": "Vielleicht am Sonntag.", "exemple_fr": "Peut-être dimanche."},
                {"de": "schade", "fr": "dommage",
                 "exemple": "Schade, dass du nicht kommst.", "exemple_fr": "Dommage que tu ne viennes pas."},
                {"de": "die Grüße (pl.)", "fr": "les salutations",
                 "exemple": "Liebe Grüße!", "exemple_fr": "Affectueusement !"},
                {"de": "sich treffen (trifft sich)", "fr": "se retrouver",
                 "exemple": "Wir treffen uns um acht.", "exemple_fr": "On se retrouve à huit heures."},
                {"de": "mich", "fr": "moi (accusatif)",
                 "exemple": "Ruft er mich heute an?", "exemple_fr": "Il m'appelle aujourd'hui ?"},
                {"de": "dich", "fr": "toi (accusatif)",
                 "exemple": "Ich habe dich gestern gesehen.", "exemple_fr": "Je t'ai vu hier."},
                {"de": "ihn", "fr": "lui (accusatif, masculin)",
                 "exemple": "Kennst du Jonas? Ja, ich kenne ihn.", "exemple_fr": "Tu connais Jonas ? Oui, je le connais."},
                {"de": "sie (accusatif)", "fr": "la / les (accusatif)",
                 "exemple": "Die Einladung? Ich habe sie schon.", "exemple_fr": "L'invitation ? Je l'ai déjà."},
                {"de": "euch", "fr": "vous (accusatif, tutoiement pluriel)",
                 "exemple": "Wir laden euch ein.", "exemple_fr": "Nous vous invitons."},
                {"de": "kennen (kennt)", "fr": "connaître",
                 "exemple": "Ich kenne ihn gut.", "exemple_fr": "Je le connais bien."},
                {"de": "kennenlernen (lernt kennen)", "fr": "faire la connaissance de",
                 "exemple": "Freut mich, dich kennenzulernen!", "exemple_fr": "Enchanté(e) de faire ta connaissance !"},
                {"de": "besuchen (besucht)", "fr": "rendre visite à",
                 "exemple": "Wir besuchen ihn am Samstag.", "exemple_fr": "Nous lui rendons visite samedi."},
                {"de": "lieben (liebt)", "fr": "aimer (fortement)",
                 "exemple": "Ich liebe meine Familie.", "exemple_fr": "J'aime ma famille."},
                {"de": "abholen (holt ab)", "fr": "venir chercher",
                 "exemple": "Ich hole dich um acht ab.", "exemple_fr": "Je viens te chercher à huit heures."},
                {"de": "Wir sehen uns!", "fr": "On se voit ! / À bientôt !",
                 "exemple": "Bis Samstag — wir sehen uns!", "exemple_fr": "À samedi — on se voit !"},
                {"de": "das Treffen, -", "fr": "la rencontre, le rendez-vous",
                 "exemple": "Das Treffen war sehr schön.", "exemple_fr": "La rencontre était très belle."},
            ],
        },
        "erreurs": [
            {"faux": "Hast du Lust ins Kino gehen?", "juste": "Hast du Lust, ins Kino zu gehen?",
             "pourquoi": "La proposition infinitive exige zu et l'infinitif à la fin : … zu gehen."},
            {"faux": "Nein, ich will nicht.", "juste": "Leider kann ich nicht.",
             "pourquoi": "« Ich will nicht » est sec et peut blesser. Le refus poli commence par leider."},
            {"faux": "Ich habe nicht Zeit.", "juste": "Ich habe keine Zeit.",
             "pourquoi": "Zeit est un nom : la négation est kein (keine Zeit), pas nicht."},
            {"faux": "Ich lade dich zum Essen ein. (sans « ein »)", "juste": "Ich lade dich zum Essen ein.",
             "pourquoi": "einladen est séparable : la particule ein reste à la fin. Sans elle, le verbe n'existe pas."},
            {"faux": "Ich kenne er gut.", "juste": "Ich kenne ihn gut.",
             "pourquoi": "Complément d'objet direct : accusatif. er → ihn."},
            {"faux": "Sie hilft mich.", "juste": "Sie hilft mir.",
             "pourquoi": "helfen demande le datif (mir), pas l'accusatif (mich)."},
        ],
        "dialogue": {
            "titre": "Eine Einladung am Telefon",
            "presentation": ("Une amie appelle pour inviter à une fête. Tutoiement."),
            "lignes": [
                {"qui": "Nina", "de": "Hallo Sahondra! Sag mal, hast du am Samstag Zeit?",
                 "fr": "Salut Sahondra ! Dis, tu as du temps samedi ?"},
                {"qui": "Sahondra", "de": "Am Samstag? Warum fragst du?",
                 "fr": "Samedi ? Pourquoi tu demandes ?"},
                {"qui": "Nina", "de": "Ich mache eine kleine Party. Hast du Lust zu kommen?",
                 "fr": "J'organise une petite fête. Ça te dit de venir ?"},
                {"qui": "Sahondra", "de": "Oh, gern! Das ist eine tolle Idee. Um wie viel Uhr?",
                 "fr": "Oh, volontiers ! C'est une super idée. À quelle heure ?"},
                {"qui": "Nina", "de": "Ab acht. Und bring bitte deine Schwester mit!",
                 "fr": "À partir de vingt heures. Et amène ta sœur s'il te plaît !"},
                {"qui": "Sahondra", "de": "Leider kann meine Schwester nicht. Sie muss arbeiten.",
                 "fr": "Malheureusement, ma sœur ne peut pas. Elle doit travailler."},
                {"qui": "Nina", "de": "Schade. Aber du kommst doch?",
                 "fr": "Dommage. Mais toi, tu viens quand même ?"},
                {"qui": "Sahondra", "de": "Natürlich! Soll ich etwas mitbringen?",
                 "fr": "Bien sûr ! Dois-je apporter quelque chose ?"},
                {"qui": "Nina", "de": "Nur gute Laune! Bis Samstag!",
                 "fr": "Seulement la bonne humeur ! À samedi !"},
            ],
            "explications": [
                {"expression": "Sag mal", "sens": "Dis donc",
                 "note": "Formule d'ouverture familière, pour introduire une demande "
                         "sans brusquerie."},
                {"expression": "doch", "sens": "quand même, si (insistance)",
                 "note": "Ici, doch renforce l'espoir : « tu viens quand même ? ». "
                         "Ce n'est pas la réponse « si »."},
                {"expression": "gute Laune", "sens": "la bonne humeur",
                 "note": "die Laune = l'humeur. « Ich habe gute Laune »."},
                {"expression": "Bis Samstag!", "sens": "À samedi !",
                 "note": "bis + jour, pour un congé avant une rencontre prévue."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Eine Einladung am Telefon',
                "presentation": (
                    'Une amie appelle pour inviter à une fête. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Nina', "de": 'Hallo Sahondra! Sag mal, hast du am Samstag Zeit?', "fr": 'Salut Sahondra ! Dis, tu as du temps samedi ?'},
                    {"qui": 'Sahondra', "de": 'Am Samstag? Warum fragst du?', "fr": 'Samedi ? Pourquoi tu demandes ?'},
                    {"qui": 'Nina', "de": 'Ich mache eine kleine Party. Hast du Lust zu kommen?', "fr": "J'organise une petite fête. Ça te dit de venir ?"},
                    {"qui": 'Sahondra', "de": 'Oh, gern! Das ist eine tolle Idee. Um wie viel Uhr?', "fr": "Oh, volontiers ! C'est une super idée. À quelle heure ?"},
                    {"qui": 'Nina', "de": 'Ab acht. Und bring bitte deine Schwester mit!', "fr": "À partir de vingt heures. Et amène ta sœur s'il te plaît !"},
                    {"qui": 'Sahondra', "de": 'Leider kann meine Schwester nicht. Sie muss arbeiten.', "fr": 'Malheureusement, ma sœur ne peut pas. Elle doit travailler.'},
                    {"qui": 'Nina', "de": 'Schade. Aber du kommst doch?', "fr": 'Dommage. Mais toi, tu viens quand même ?'},
                    {"qui": 'Sahondra', "de": 'Natürlich! Soll ich etwas mitbringen?', "fr": 'Bien sûr ! Dois-je apporter quelque chose ?'},
                    {"qui": 'Nina', "de": 'Nur gute Laune! Bis Samstag!', "fr": 'Seulement la bonne humeur ! À samedi !'},
                ],
                "explications": [
                    {"expression": 'Sag mal', "sens": 'Dis donc', "note": "Formule d'ouverture familière, pour introduire une demande sans brusquerie."},
                    {"expression": 'doch', "sens": 'quand même, si (insistance)', "note": "Ici, doch renforce l'espoir : « tu viens quand même ? ». Ce n'est pas la réponse « si »."},
                    {"expression": 'gute Laune', "sens": 'la bonne humeur', "note": "die Laune = l'humeur. « Ich habe gute Laune »."},
                    {"expression": 'Bis Samstag!', "sens": 'À samedi !', "note": 'bis + jour, pour un congé avant une rencontre prévue.'},
                ],
            },
            {
                "titre": 'Absage per SMS',
                "presentation": (
                    'Un étudiant doit annuler une sortie par SMS. Il cherche les mots justes pour ne pas blesser.'
                ),
                "lignes": [
                    {"qui": 'Jonas (SMS)', "de": 'Hey Tovo, es tut mir leid, aber ich muss heute absagen.', "fr": "Salut Tovo, je suis désolé, mais je dois annuler aujourd'hui."},
                    {"qui": 'Jonas (SMS)', "de": 'Meine Mutter kommt überraschend zu Besuch.', "fr": "Ma mère vient en visite à l'improviste."},
                    {"qui": 'Jonas (SMS)', "de": 'Können wir das auf nächste Woche verschieben?', "fr": 'Pouvons-nous décaler à la semaine prochaine ?'},
                    {"qui": 'Jonas (SMS)', "de": 'Ich lade dich dann zum Essen ein. Liebe Grüße, Jonas', "fr": "Je t'invite à manger pour compenser. Affectueusement, Jonas"},
                    {"qui": 'Tovo (SMS)', "de": 'Kein Problem! Familienbesuch geht vor.', "fr": 'Pas de problème ! La visite familiale passe avant.'},
                    {"qui": 'Tovo (SMS)', "de": 'Nächste Woche passt mir gut. Mittwoch?', "fr": 'La semaine prochaine me va bien. Mercredi ?'},
                    {"qui": 'Jonas (SMS)', "de": 'Mittwoch ist perfekt. Danke für dein Verständnis!', "fr": "Mercredi, c'est parfait. Merci de ta compréhension !"},
                    {"qui": 'Tovo (SMS)', "de": 'Bis Mittwoch! LG', "fr": 'À mercredi ! Affectueusement'},
                ],
                "explications": [
                    {"expression": 'Es tut mir leid', "sens": 'Je suis désolé', "note": "Formule d'excuse standard. Plus fort que « Entschuldigung »."},
                    {"expression": 'überraschend', "sens": "à l'improviste", "note": 'Adjectif employé comme adverbe : überraschend zu Besuch kommen.'},
                    {"expression": 'geht vor', "sens": 'passe avant, est prioritaire', "note": 'vorgehen (séparable) = avoir la priorité.'},
                    {"expression": 'LG', "sens": 'affectueusement (abréviation SMS)', "note": 'Abréviation de « Liebe Grüße ».'},
                ],
            },
        ],
        "resume": (
            "Pour inviter : Hast du Lust, … zu …? · Wollen wir …? · Hätten Sie Zeit? "
            "Pour accepter : Ja, gern! · Gerne! · Das klingt gut! Pour refuser, trois "
            "parties : Leider … + la raison + une contre-proposition. Pour annuler : "
            "Es tut mir leid, ich muss absagen · Können wir das verschieben? "
            "einladen et absagen sont séparables : Ich lade dich ein."
        ),
        "essentiel": [
            "Hast du Lust, … zu …? · Wollen wir …? · Hätten Sie Zeit?",
            "Accepter : Ja, gern! · Gerne! · Klar! · Das klingt gut!",
            "Refuser : Leider kann ich nicht + raison + contre-proposition",
            "Ich lade dich ein · Ich muss absagen · Können wir das verschieben?",
            "Bescheid sagen · Liebe Grüße (LG) · Bis dann!",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c06-l02",
        "ordre": 2,
        "minutes": 34,
        "titre_de": "Was hast du gemacht? — Das Perfekt",
        "titre_fr": "Qu'est-ce que tu as fait ? — Le passé composé",
        "objectifs": [
            "Former le passé composé avec haben et sein.",
            "Choisir le bon auxiliaire selon le verbe.",
            "Placer le participe passé à la fin de la phrase.",
            "Distinguer les verbes réguliers, irréguliers et séparables au parfait.",
        ],
        "intro": (
            "C'est le temps du récit dans la conversation allemande : on ne raconte "
            "presque jamais une sortie au passé simple, on emploie le **Perfekt**. "
            "Il se construit avec deux morceaux : l'auxiliaire (**haben** ou **sein**) "
            "en position 2, et le **participe passé** à la fin. Une fois la règle "
            "comprise, on peut raconter sa semaine."
        ),
        "explication": [
            {
                "titre": "1. La structure : auxiliaire + participe à la fin",
                "texte": (
                    "**Sujet + haben/sein (position 2) + … + participe passé (fin)**\n\n"
                    "- *Ich **habe** gestern Fußball **gespielt**.*\n"
                    "- *Wir **sind** ins Kino **gegangen**.*\n"
                    "- *Er **hat** einen Film **gesehen**.*\n\n"
                    "L'auxiliaire porte la conjugaison ; le participe ne change jamais. "
                    "C'est exactement la structure du français « j'ai joué », mais "
                    "l'auxiliaire et le participe sont **séparés** par les compléments."
                ),
            },
            {
                "titre": "2. Le participe des verbes réguliers : ge-…-t",
                "texte": (
                    "**ge- + radical + -t**\n\n"
                    "| Infinitif | Participe |\n|---|---|\n"
                    "| spielen | **gespielt** |\n"
                    "| machen | **gemacht** |\n"
                    "| lernen | **gelernt** |\n"
                    "| kochen | **gekocht** |\n"
                    "| arbeiten | **gearbeitet** |\n"
                    "| besuchen | **besucht** (pas de ge-) |\n\n"
                    "Deux exceptions à retenir :\n"
                    "- les verbes en **-ieren** ne prennent pas ge- : *studieren → studiert*\n"
                    "- les verbes à préfixe inséparable (be-, ver-, er-) non plus : "
                    "*besuchen → besucht*, *verstehen → verstanden*\n"
                    "- les radicaux en **-t/-d** ajoutent un -e- : *arbeiten → gearbeitet*"
                ),
            },
            {
                "titre": "3. Le participe des verbes irréguliers : ge-…-en",
                "texte": (
                    "**ge- + radical modifié + -en**\n\n"
                    "| Infinitif | Participe |\n|---|---|\n"
                    "| gehen | **gegangen** |\n"
                    "| kommen | **gekommen** |\n"
                    "| sehen | **gesehen** |\n"
                    "| essen | **gegessen** |\n"
                    "| trinken | **getrunken** |\n"
                    "| lesen | **gelesen** |\n"
                    "| sprechen | **gesprochen** |\n"
                    "| fahren | **gefahren** |\n"
                    "| schlafen | **geschlafen** |\n"
                    "| treffen | **getroffen** |\n\n"
                    "Ces formes s'apprennent par cœur. Il n'y a pas de règle qui "
                    "permette de prévoir que sehen donne gesehen et non « geseht »."
                ),
            },
            {
                "titre": "4. avoir ou être — le choix de l'auxiliaire",
                "texte": (
                    "**Avec sein** — trois catégories seulement :\n\n"
                    "1. Les verbes de **mouvement** avec un but : gehen, kommen, fahren, "
                    "fliegen, reisen.\n"
                    "2. Les verbes de **changement d'état** : aufwachen, einschlafen, "
                    "sterben, wachsen.\n"
                    "3. Deux exceptions absolues : **sein** (gewesen) et **bleiben** "
                    "(geblieben).\n\n"
                    "**Avec haben** — tous les autres, y compris :\n"
                    "- les verbes de loisirs sans but : spielen, lesen, tanzen, kochen\n"
                    "- arbeiten, machen, lernen\n"
                    "- les verbes avec un COD (transitifs)\n\n"
                    "*Ich **bin** nach Berlin gefahren.* (mouvement) → *Ich **habe** das "
                    "Buch gelesen.* (COD)"
                ),
            },
            {
                "titre": "5. Les verbes séparables au parfait",
                "texte": (
                    "La particule reste **attachée devant** le verbe, et le ge- se "
                    "place **entre** la particule et le radical :\n\n"
                    "| Infinitif | Participe |\n|---|---|\n"
                    "| aufstehen | **aufgestanden** |\n"
                    "| anrufen | **angerufen** |\n"
                    "| einkaufen | **eingekauft** |\n"
                    "| fernsehen | **ferngesehen** |\n"
                    "| aufräumen | **aufgeräumt** |\n\n"
                    "- *Ich **bin** um sechs **aufgestanden**.*\n"
                    "- *Ich **habe** dich gestern **angerufen**.*\n"
                    "- *Wir **haben** **eingekauft**.*"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — le parfait",
            "points": [
                {"son": "ge- initial", "explication": "Se prononce « gué », sans insister.",
                 "exemples": ["gespielt → gué-CHPILT", "gegangen → gué-GAN-guen", "gemacht → gué-MAKHT"]},
                {"son": "-en final (participes)", "explication": "Le -en se prononce « eune », très léger.",
                 "exemples": ["gegangen → gué-GAN-guen", "gesehen → gué-ZÉ-hen", "getrunken → gué-TROUN-ken"]},
                {"son": "ie", "explication": "« i » long.",
                 "exemples": ["gespielt → gué-CHPILT", "gelesen → gué-LÉ-zen", "Bier → bir"]},
                {"son": "ch après e/i", "explication": "Chuintement doux.",
                 "exemples": ["gesprochen → gué-CHPRO-chen", "gesehen → gué-ZÉ-hen", "ich → ih-ch"]},
                {"son": "-iert final", "explication": "Se prononce « irt ».",
                 "exemples": ["studiert → chtou-DIRT", "telefoniert → té-lé-fo-NIRT", "probirt → pro-BIRT"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — raconter au passé",
            "entrees": [
                {"de": "gestern", "fr": "hier",
                 "exemple": "Gestern habe ich gearbeitet.", "exemple_fr": "Hier, j'ai travaillé."},
                {"de": "letzte Woche", "fr": "la semaine dernière",
                 "exemple": "Letzte Woche bin ich gereist.", "exemple_fr": "La semaine dernière, j'ai voyagé."},
                {"de": "gewesen (sein)", "fr": "été (participe de sein)",
                 "exemple": "Ich bin in Berlin gewesen.", "exemple_fr": "J'ai été à Berlin."},
                {"de": "gegangen (gehen)", "fr": "allé",
                 "exemple": "Wir sind ins Kino gegangen.", "exemple_fr": "Nous sommes allés au cinéma."},
                {"de": "gefahren (fahren)", "fr": "allé (en véhicule)",
                 "exemple": "Ich bin mit dem Zug gefahren.", "exemple_fr": "J'ai pris le train."},
                {"de": "gesehen (sehen)", "fr": "vu",
                 "exemple": "Hast du den Film gesehen?", "exemple_fr": "As-tu vu le film ?"},
                {"de": "gegessen (essen)", "fr": "mangé",
                 "exemple": "Wir haben Pizza gegessen.", "exemple_fr": "Nous avons mangé de la pizza."},
                {"de": "getrunken (trinken)", "fr": "bu",
                 "exemple": "Ich habe Kaffee getrunken.", "exemple_fr": "J'ai bu du café."},
                {"de": "gespielt (spielen)", "fr": "joué",
                 "exemple": "Wir haben Fußball gespielt.", "exemple_fr": "Nous avons joué au football."},
                {"de": "gemacht (machen)", "fr": "fait",
                 "exemple": "Was hast du gemacht?", "exemple_fr": "Qu'as-tu fait ?"},
                {"de": "getroffen (treffen)", "fr": "rencontré",
                 "exemple": "Ich habe Freunde getroffen.", "exemple_fr": "J'ai retrouvé des amis."},
                {"de": "geblieben (bleiben)", "fr": "resté",
                 "exemple": "Ich bin zu Hause geblieben.", "exemple_fr": "Je suis resté à la maison."},
                {"de": "gearbeitet (arbeiten)", "fr": "travaillé",
                 "exemple": "Ich habe viel gearbeitet.", "exemple_fr": "J'ai beaucoup travaillé."},
                {"de": "gekauft (kaufen)", "fr": "acheté",
                 "exemple": "Ich habe Brot gekauft.", "exemple_fr": "J'ai acheté du pain."},
                {"de": "der Film, -e", "fr": "le film",
                 "exemple": "Der Film war gut.", "exemple_fr": "Le film était bien."},
                {"de": "das Kino, -s", "fr": "le cinéma",
                 "exemple": "Wir gehen ins Kino.", "exemple_fr": "Nous allons au cinéma."},
                {"de": "das Konzert, -e", "fr": "le concert",
                 "exemple": "Das Konzert war super.", "exemple_fr": "Le concert était super."},
                {"de": "die Ausstellung, -en", "fr": "l'exposition",
                 "exemple": "Ich war in einer Ausstellung.", "exemple_fr": "J'étais à une exposition."},
                {"de": "zusammen", "fr": "ensemble",
                 "exemple": "Wir waren zusammen im Kino.", "exemple_fr": "Nous étions ensemble au cinéma."},
                {"de": "schön", "fr": "beau, agréable",
                 "exemple": "Es war sehr schön.", "exemple_fr": "C'était très agréable."},
            ],
        },
        "erreurs": [
            {"faux": "Ich habe nach Berlin gefahren.", "juste": "Ich bin nach Berlin gefahren.",
             "pourquoi": "fahren est un verbe de mouvement avec un but : l'auxiliaire est sein."},
            {"faux": "Ich bin Fußball gespielt.", "juste": "Ich habe Fußball gespielt.",
             "pourquoi": "spielen n'est pas un mouvement : l'auxiliaire est haben."},
            {"faux": "Ich habe aufgestehen um sechs.", "juste": "Ich bin um sechs aufgestanden.",
             "pourquoi": "aufstehen → aufgestanden (irrégulier) et l'auxiliaire est sein (mouvement)."},
            {"faux": "Ich habe das Buch ge lesen.", "juste": "Ich habe das Buch gelesen.",
             "pourquoi": "Le participe de lesen est gelesen, en un seul mot. Il ne se sépare pas."},
            {"faux": "Ich habe gestudiert.", "juste": "Ich habe studiert.",
             "pourquoi": "Les verbes en -ieren ne prennent pas ge- au participe."},
        ],
        "dialogue": {
            "titre": "Wie war dein Wochenende?",
            "presentation": ("Le lundi matin, deux collègues se racontent leur week-end. "
                             "Tutoiement."),
            "lignes": [
                {"qui": "Tim", "de": "Und, wie war dein Wochenende?",
                 "fr": "Alors, comment était ton week-end ?"},
                {"qui": "Fara", "de": "Sehr schön! Ich bin am Samstag ins Konzert gegangen.",
                 "fr": "Très bien ! Samedi, je suis allée au concert."},
                {"qui": "Tim", "de": "Wirklich? Welche Musik haben sie gespielt?",
                 "fr": "Vraiment ? Quelle musique ont-ils jouée ?"},
                {"qui": "Fara", "de": "Jazz. Es war fantastisch. Danach haben wir noch etwas getrunken.",
                 "fr": "Du jazz. C'était fantastique. Ensuite, on a encore bu quelque chose."},
                {"qui": "Tim", "de": "Und am Sonntag?",
                 "fr": "Et dimanche ?"},
                {"qui": "Fara", "de": "Am Sonntag bin ich zu Hause geblieben. Ich habe geschlafen und gelesen.",
                 "fr": "Dimanche, je suis restée à la maison. J'ai dormi et lu."},
                {"qui": "Tim", "de": "Ich habe am Samstag Fußball gespielt und am Sonntag gearbeitet.",
                 "fr": "Moi, j'ai joué au football samedi et j'ai travaillé dimanche."},
                {"qui": "Fara", "de": "Gearbeitet? Das ist ja schade!",
                 "fr": "Travaillé ? C'est dommage !"},
            ],
            "explications": [
                {"expression": "wie war …?", "sens": "comment était … ?",
                 "note": "war est le prétérit de sein. Pour un récit court, on l'emploie "
                         "même si la règle générale est le parfait."},
                {"expression": "sie haben gespielt", "sens": "ils ont joué",
                 "note": "sie peut être « elle » ou « ils/elles ». Ici, le pluriel, à "
                         "cause de haben."},
                {"expression": "noch etwas", "sens": "encore quelque chose",
                 "note": "noch + quantité indéfinie. « Noch etwas trinken » = boire "
                         "encore un verre."},
                {"expression": "ja", "sens": "mais (particule d'insistance)",
                 "note": "« Das ist ja schade » — ja n'est pas « oui » ici : il renforce "
                         "le regret."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Wie war dein Wochenende?',
                "presentation": (
                    'Le lundi matin, deux collègues se racontent leur week-end. Tutoiement.'
                ),
                "lignes": [
                    {"qui": 'Tim', "de": 'Und, wie war dein Wochenende?', "fr": 'Alors, comment était ton week-end ?'},
                    {"qui": 'Fara', "de": 'Sehr schön! Ich bin am Samstag ins Konzert gegangen.', "fr": 'Très bien ! Samedi, je suis allée au concert.'},
                    {"qui": 'Tim', "de": 'Wirklich? Welche Musik haben sie gespielt?', "fr": 'Vraiment ? Quelle musique ont-ils jouée ?'},
                    {"qui": 'Fara', "de": 'Jazz. Es war fantastisch. Danach haben wir noch etwas getrunken.', "fr": "Du jazz. C'était fantastique. Ensuite, on a encore bu quelque chose."},
                    {"qui": 'Tim', "de": 'Und am Sonntag?', "fr": 'Et dimanche ?'},
                    {"qui": 'Fara', "de": 'Am Sonntag bin ich zu Hause geblieben. Ich habe geschlafen und gelesen.', "fr": "Dimanche, je suis restée à la maison. J'ai dormi et lu."},
                    {"qui": 'Tim', "de": 'Ich habe am Samstag Fußball gespielt und am Sonntag gearbeitet.', "fr": "Moi, j'ai joué au football samedi et j'ai travaillé dimanche."},
                    {"qui": 'Fara', "de": 'Gearbeitet? Das ist ja schade!', "fr": "Travaillé ? C'est dommage !"},
                ],
                "explications": [
                    {"expression": 'wie war …?', "sens": 'comment était … ?', "note": "war est le prétérit de sein. Pour un récit court, on l'emploie même si la règle générale est le parfait."},
                    {"expression": 'sie haben gespielt', "sens": 'ils ont joué', "note": 'sie peut être « elle » ou « ils/elles ». Ici, le pluriel, à cause de haben.'},
                    {"expression": 'noch etwas', "sens": 'encore quelque chose', "note": 'noch + quantité indéfinie. « Noch etwas trinken » = boire encore un verre.'},
                    {"expression": 'ja', "sens": "mais (particule d'insistance)", "note": "« Das ist ja schade » — ja n'est pas « oui » ici : il renforce le regret."},
                ],
            },
            {
                "titre": 'Erzähl von deiner Reise',
                "presentation": (
                    "Une jeune fille raconte son premier voyage en Allemagne à sa famille d'accueil. Vouvoiement."
                ),
                "lignes": [
                    {"qui": 'Frau Hoffmann', "de": 'Wie war Ihre Reise nach Deutschland, Ravaka?', "fr": "Comment s'est passé votre voyage en Allemagne, Ravaka ?"},
                    {"qui": 'Ravaka', "de": 'Sehr gut, danke. Ich bin mit dem Flugzeug geflogen.', "fr": "Très bien, merci. J'ai pris l'avion."},
                    {"qui": 'Frau Hoffmann', "de": 'Haben Sie in Frankfurt lange gewartet?', "fr": 'Avez-vous attendu longtemps à Francfort ?'},
                    {"qui": 'Ravaka', "de": 'Nein, nur zwei Stunden. Dann bin ich mit dem Zug weitergefahren.', "fr": "Non, seulement deux heures. Ensuite j'ai continué en train."},
                    {"qui": 'Frau Hoffmann', "de": 'Und haben Sie schon Deutsch gesprochen?', "fr": 'Et avez-vous déjà parlé allemand ?'},
                    {"qui": 'Ravaka', "de": 'Ein bisschen! Am Flughafen habe ich einen Kaffee bestellt.', "fr": "Un peu ! À l'aéroport, j'ai commandé un café."},
                    {"qui": 'Frau Hoffmann', "de": 'Und hat es geklappt?', "fr": 'Et ça a marché ?'},
                    {"qui": 'Ravaka', "de": 'Ja, es hat geklappt. Der Mann hat gelacht und mir geholfen.', "fr": "Oui, ça a marché. L'homme a ri et m'a aidée."},
                ],
                "explications": [
                    {"expression": 'gewartet', "sens": 'attendu', "note": 'warten → gewartet (régulier). Avec haben : Ich habe gewartet.'},
                    {"expression": 'geklappt', "sens": 'marché (réussi)', "note": "klappen = marcher, fonctionner. « Es klappt » est très courant à l'oral."},
                    {"expression": 'weitergefahren', "sens": 'continué (en véhicule)', "note": 'weiterfahren, séparable : weiter- + ge- + fahren → weitergefahren.'},
                ],
            },
        ],
        "resume": (
            "Le parfait se construit avec **haben** ou **sein** en position 2 et le "
            "**participe passé** à la fin. Réguliers : ge-…-t (gespielt). Irréguliers : "
            "ge-…-en (gesehen). Verbes en -ieren et à préfixe inséparable : pas de ge- "
            "(studiert, besucht). Séparables : particule + ge + verbe (aufgestanden). "
            "**sein** pour les mouvements (gehen, kommen, fahren), les changements "
            "d'état, et pour sein et bleiben."
        ),
        "essentiel": [
            "Perfekt = haben/sein en position 2 + participe à la FIN",
            "Réguliers : ge-…-t · Irréguliers : ge-…-en",
            "-ieren et be-/ver- : pas de ge- (studiert, besucht)",
            "Séparables : aufgestanden, eingekauft, angerufen",
            "sein : gehen, kommen, fahren + sein (gewesen), bleiben (geblieben)",
        ],
    },

    # -----------------------------------------------------------------------
    {
        "cle": "c06-l03",
        "ordre": 3,
        "minutes": 30,
        "titre_de": "Geburtstag und Feste — Wünsche und Glückwünsche",
        "titre_fr": "Anniversaires et fêtes — Souhaits et félicitations",
        "objectifs": [
            "Féliciter, offrir et remercier.",
            "Parler des fêtes allemandes et des traditions.",
            "Employer le datif après les verbes de don (schenken, geben).",
            "Utiliser les ordinaux pour les dates.",
        ],
        "intro": (
            "En Allemagne, un anniversaire se fête **le jour même**, jamais en "
            "avance : souhaiter un bon anniversaire la veille porte malheur. Cette "
            "leçon donne les formules des fêtes — anniversaire, Noël, Nouvel An — et "
            "la structure de la phrase avec le **datif**, le cas du destinataire."
        ),
        "explication": [
            {
                "titre": "1. Le datif — le cas du destinataire",
                "texte": (
                    "Après **schenken** (offrir), **geben** (donner), **helfen** "
                    "(aider), **danken** (remercier), le complément passe au **datif** :\n\n"
                    "| Genre | Nominatif | Datif |\n|---|---|---|\n"
                    "| masculin | der / ein Freund | **dem / einem** Freund |\n"
                    "| féminin | die / eine Freundin | **der / einer** Freundin |\n"
                    "| neutre | das / ein Kind | **dem / einem** Kind |\n"
                    "| pluriel | die Freunde | **den** Freunden |\n\n"
                    "Exemples :\n"
                    "- *Ich schenke **der** Mutter Blumen.* — J'offre des fleurs à ma mère.\n"
                    "- *Ich gebe **dem** Kind ein Buch.*\n"
                    "- *Ich helfe **meinem** Bruder.* (mon → meinem au datif)"
                ),
            },
            {
                "titre": "2. Les deux compléments : datif puis accusatif",
                "texte": (
                    "Avec deux compléments, l'ordre est : **datif (personne) avant "
                    "accusatif (chose)**.\n\n"
                    "- *Ich schenke **meiner Mutter** (dat.) **ein Buch** (acc.).*\n"
                    "- *Ich gebe **dem Kind** (dat.) **einen Apfel** (acc.).*\n\n"
                    "Si l'accusatif est un **pronom**, il passe en premier :\n"
                    "- *Ich gebe **es** (acc.) **dem Kind** (dat.).* — Je le donne à l'enfant.\n\n"
                    "C'est une des rares règles d'ordre des mots qu'il faut mémoriser : "
                    "personne + chose, sauf si la chose est un pronom."
                ),
            },
            {
                "titre": "3. Féliciter et souhaiter",
                "texte": (
                    "**Anniversaire :**\n"
                    "- **Herzlichen Glückwunsch zum Geburtstag!** — Meilleurs vœux d'anniversaire !\n"
                    "- **Alles Gute zum Geburtstag!** — Bon anniversaire ! (plus courant)\n"
                    "- **Herzlichen Glückwunsch!** — Félicitations ! (aussi pour une réussite)\n\n"
                    "**Autres fêtes :**\n"
                    "- **Frohes Neues Jahr!** / **Frohes neues!** — Bonne année !\n"
                    "- **Frohe Weihnachten!** — Joyeux Noël !\n"
                    "- **Schöne Feiertage!** — Bonnes fêtes !\n"
                    "- **Viel Glück!** — Bonne chance !\n"
                    "- **Guten Rutsch!** — Bonne glissade (dans l'année) ! (familier, 31 déc.)\n\n"
                    "**Remercier :**\n"
                    "- **Vielen Dank!** / **Danke schön!** / **Das ist sehr lieb von dir!**"
                ),
            },
            {
                "titre": "4. Les dates et les ordinaux",
                "texte": (
                    "Pour une date, on emploie **am** + ordinal + -ten :\n\n"
                    "- **am ersten** Januar — le 1er janvier\n"
                    "- **am zweiten** Mai — le 2 mai\n"
                    "- **am dritten** Oktober — le 3 octobre\n"
                    "- **am einundzwanzigsten** Juni — le 21 juin\n\n"
                    "À l'écrit : **am 1. Januar** (point après le chiffre).\n\n"
                    "Question : **Wann hast du Geburtstag?** — Quand est ton anniversaire ?\n"
                    "Réponse : **Am … Mai.** — Le … mai.\n\n"
                    "Les mois sont tous masculins et s'apprennent facilement : Januar, "
                    "Februar, März, April, Mai, Juni, Juli, August, September, Oktober, "
                    "November, Dezember."
                ),
            },
            {
                "titre": "5. Les fêtes allemandes — repères culturels",
                "texte": (
                    "| Fête | Quand | Notes |\n|---|---|---|\n"
                    "| **Weihnachten** | 24-26 déc. | La fête familiale principale ; "
                    "cadeaux le 24 au soir. |\n"
                    "| **Silvester** | 31 déc. | Feux d'artifice ; on se souhaite "
                    "« Guten Rutsch ». |\n"
                    "| **Ostern** | printemps | Œufs colorés, lapin de Pâques. |\n"
                    "| **Karneval / Fasching** | février | Surtout dans le Rhin. |\n"
                    "| **Tag der Deutschen Einheit** | 3 oct. | Fête nationale, jour férié. |\n\n"
                    "Remarque culturelle importante : l'anniversaire ne se souhaite "
                    "**jamais en avance**. On attend le jour même — ou, à la rigueur, "
                    "on fête un peu en retard."
                ),
            },
            {
                "titre": "6. Le prétérit de haben et sein — war et hatte",
                "texte": (
                    "Le **parfait** (Perfekt) est la forme normale pour raconter un "
                    "événement passé à l'oral. Mais deux verbes échappent à la règle : "
                    "**haben** et **sein** s'emploient presque toujours au "
                    "**prétérit** (*Präteritum*), même en parlant.\n\n"
                    "| Personne | sein | haben |\n|---|---|---|\n"
                    "| ich | **war** | **hatte** |\n"
                    "| du | **warst** | **hattest** |\n"
                    "| er / sie / es | **war** | **hatte** |\n"
                    "| wir | **waren** | **hatten** |\n"
                    "| ihr | **wart** | **hattet** |\n"
                    "| sie / Sie | **waren** | **hatten** |\n\n"
                    "On dit donc :\n"
                    "- *Ich **war** gestern bei meiner Oma.* (plutôt que : Ich bin bei meiner Oma gewesen.)\n"
                    "- *Wir **hatten** viel Spaß auf der Party.* (plutôt que : Wir haben viel Spaß gehabt.)\n"
                    "- *Wo **warst** du am Wochenende?* — Où étais-tu ce week-end ?\n"
                    "- *Das **war** super!* — C'était super !\n\n"
                    "**Point de vigilance** : für **war**, il ne faut pas d'auxiliaire. "
                    "« Ich habe gewesen » n'existe pas. De même, *haben* ne se met "
                    "jamais au parfait dans la conversation : *Ich habe gehabt* est "
                    "compréhensible mais maladroit — on dit *Ich hatte*.\n\n"
                    "**Formules figées au prétérit**, très fréquentes :\n"
                    "- *Es war einmal…* — Il était une fois…\n"
                    "- *Ich war noch nie in Berlin.* — Je n'ai jamais été à Berlin.\n"
                    "- *Wie war das Fest?* — Comment était la fête ?\n"
                    "- *Das hätte ich nicht gedacht!* — Je ne l'aurais pas pensé !\n\n"
                    "**Comparaison à retenir** :\n"
                    "| Parfait (action, oral) | Prétérit (war/hatte) |\n|---|---|\n"
                    "| Ich bin nach Hamburg gefahren. | Ich **war** in Hamburg. |\n"
                    "| Ich habe ein Geschenk gekauft. | Ich **hatte** kein Geld mehr. |"
                ),
            },
        ],
        "prononciation": {
            "titre": "Prononciation — fêtes et souhaits",
            "points": [
                {"son": "gl (Glückwunsch)", "explication": "« gu-luk » : le g est prononcé, "
                                                          "puis l.",
                 "exemples": ["Glück → glük", "Glückwunsch → GLÜK-vounch", "glauben → GLAO-ben"]},
                {"son": "ü", "explication": "Lèvres en « u », langue en « i ».",
                 "exemples": ["Glück → glük", "wünschen → VÜN-chen", "Bücher → BÜ-cheu"]},
                {"son": "-sch final", "explication": "« ch » de « chat ».",
                 "exemples": ["Glückwunsch → GLÜK-vounch", "Wunsch → vounch", "Tisch → tich"]},
                {"son": "Weihnachten", "explication": "Le h de Weih- s'entend à peine : "
                                                      "« VAÏ-nakh-ten ».",
                 "exemples": ["Weihnachten → VAÏ-nakh-ten", "Weihnacht → VAÏ-nakht", "Nacht → nakht"]},
                {"son": "ei", "explication": "« aï ».",
                 "exemples": ["Weihnachten → VAÏ-nakh-ten", "Schein → chaïn", "mein → maïn"]},
            ],
        },
        "vocabulaire": {
            "titre": "Vocabulaire — fêtes et cadeaux",
            "entrees": [
                {"de": "der Geburtstag, -e", "fr": "l'anniversaire",
                 "exemple": "Wann hast du Geburtstag?", "exemple_fr": "Quand est ton anniversaire ?"},
                {"de": "die Party, -s", "fr": "la fête, la soirée",
                 "exemple": "Ich mache eine Party.", "exemple_fr": "J'organise une fête."},
                {"de": "das Geschenk, -e", "fr": "le cadeau",
                 "exemple": "Danke für das Geschenk!", "exemple_fr": "Merci pour le cadeau !"},
                {"de": "schenken (schenkt)", "fr": "offrir",
                 "exemple": "Ich schenke ihr Blumen.", "exemple_fr": "Je lui offre des fleurs."},
                {"de": "geben (gibt)", "fr": "donner",
                 "exemple": "Ich gebe dem Kind ein Buch.", "exemple_fr": "Je donne un livre à l'enfant."},
                {"de": "helfen (hilft)", "fr": "aider",
                 "exemple": "Ich helfe meiner Mutter.", "exemple_fr": "J'aide ma mère."},
                {"de": "danken (dankt)", "fr": "remercier",
                 "exemple": "Ich danke dir sehr.", "exemple_fr": "Je te remercie beaucoup."},
                {"de": "der Glückwunsch, -̈e", "fr": "les félicitations",
                 "exemple": "Herzlichen Glückwunsch!", "exemple_fr": "Félicitations !"},
                {"de": "Weihnachten", "fr": "Noël",
                 "exemple": "Frohe Weihnachten!", "exemple_fr": "Joyeux Noël !"},
                {"de": "Silvester", "fr": "la Saint-Sylvestre",
                 "exemple": "Guten Rutsch!", "exemple_fr": "Bonne année ! (avant le 31)"},
                {"de": "Ostern", "fr": "Pâques",
                 "exemple": "Frohe Ostern!", "exemple_fr": "Joyeuses Pâques !"},
                {"de": "der Kuchen, -", "fr": "le gâteau",
                 "exemple": "Ich backe einen Kuchen.", "exemple_fr": "Je fais un gâteau."},
                {"de": "die Blume, -n", "fr": "la fleur",
                 "exemple": "Ich kaufe Blumen.", "exemple_fr": "J'achète des fleurs."},
                {"de": "die Karte, -n", "fr": "la carte",
                 "exemple": "Ich schreibe eine Karte.", "exemple_fr": "J'écris une carte."},
                {"de": "feiern (feiert)", "fr": "fêter, célébrer",
                 "exemple": "Wir feiern heute.", "exemple_fr": "Nous fêtons aujourd'hui."},
                {"de": "der Monat, -e", "fr": "le mois",
                 "exemple": "Der Monat ist Mai.", "exemple_fr": "Le mois est mai."},
                {"de": "der Januar bis Dezember", "fr": "janvier à décembre",
                 "exemple": "Mein Geburtstag ist im Januar.", "exemple_fr": "Mon anniversaire est en janvier."},
                {"de": "das Jahr, -e", "fr": "l'année",
                 "exemple": "Frohes neues Jahr!", "exemple_fr": "Bonne année !"},
                {"de": "überraschen (überrascht)", "fr": "surprendre",
                 "exemple": "Ich möchte dich überraschen.", "exemple_fr": "Je voudrais te surprendre."},
                {"de": "die Tradition, -en", "fr": "la tradition",
                 "exemple": "Das ist eine deutsche Tradition.", "exemple_fr": "C'est une tradition allemande."},
                {"de": "war", "fr": "j'étais / il était (sein, prétérit)",
                 "exemple": "Ich war gestern bei meiner Oma.", "exemple_fr": "Hier, j'étais chez ma grand-mère."},
                {"de": "warst", "fr": "tu étais",
                 "exemple": "Wo warst du am Wochenende?", "exemple_fr": "Où étais-tu ce week-end ?"},
                {"de": "waren", "fr": "nous étions / ils étaient",
                 "exemple": "Wir waren auf einer Party.", "exemple_fr": "Nous étions à une fête."},
                {"de": "hatte", "fr": "j'avais / il avait (haben, prétérit)",
                 "exemple": "Ich hatte viel Spaß.", "exemple_fr": "Je me suis beaucoup amusé."},
                {"de": "hattest", "fr": "tu avais",
                 "exemple": "Hattest du ein Geschenk?", "exemple_fr": "Avais-tu un cadeau ?"},
                {"de": "hatten", "fr": "nous avions / ils avaient",
                 "exemple": "Wir hatten keine Zeit.", "exemple_fr": "Nous n'avions pas le temps."},
                {"de": "Das war super!", "fr": "C'était super !",
                 "exemple": "Das war super, danke!", "exemple_fr": "C'était super, merci !"},
                {"de": "Wie war das Fest?", "fr": "Comment était la fête ?",
                 "exemple": "Wie war das Fest bei Luca?", "exemple_fr": "Comment était la fête chez Luca ?"},
                {"de": "Es war einmal …", "fr": "Il était une fois …",
                 "exemple": "Es war einmal ein kleines Dorf.", "exemple_fr": "Il était une fois un petit village."},
                {"de": "Ich war noch nie …", "fr": "Je n'ai jamais été …",
                 "exemple": "Ich war noch nie in Berlin.", "exemple_fr": "Je n'ai jamais été à Berlin."},
                {"de": "das Wochenende, -n", "fr": "le week-end",
                 "exemple": "Am Wochenende war ich zu Hause.", "exemple_fr": "Le week-end, j'étais à la maison."},
                {"de": "das Geschenk, -e", "fr": "le cadeau",
                 "exemple": "Ich hatte ein Geschenk für Lena.", "exemple_fr": "J'avais un cadeau pour Lena."},
            ],
        },
        "erreurs": [
            {"faux": "Ich schenke meiner Mutter ein Buch geschenkt.", "juste": "Ich schenke meiner Mutter ein Buch.",
             "pourquoi": "Un seul verbe conjugué suffit : schenken est déjà le verbe de la phrase, pas de participe."},
            {"faux": "Ich helfe mein Bruder.", "juste": "Ich helfe meinem Bruder.",
             "pourquoi": "helfen entraîne le datif : mein → meinem (masculin)."},
            {"faux": "Alles Gute zu deinem Geburtstag (veille).", "juste": "Alles Gute zum Geburtstag — le jour même.",
             "pourquoi": "En Allemagne, on ne souhaite pas l'anniversaire en avance : cela porterait malheur."},
            {"faux": "Ich schenke ein Buch meiner Mutter le jour.", "juste": "Ich schenke meiner Mutter ein Buch.",
             "pourquoi": "L'ordre est : datif (personne) puis accusatif (chose) — sauf si la chose est un pronom."},
            {"faux": "Ich habe gewesen.", "juste": "Ich war.",
             "pourquoi": "sein ne se met pas au parfait avec gewesen dans la conversation : on emploie le prétérit war."},
            {"faux": "Ich habe gehabt viel Spaß.", "juste": "Ich hatte viel Spaß.",
             "pourquoi": "haben s'emploie au prétérit (hatte). En outre, le complément se place après le verbe conjugué."},
        ],
        "dialogue": {
            "titre": "Der Geburtstag von Jonas",
            "presentation": ("Trois amis préparent l'anniversaire de Jonas. Ils "
                             "organisent le cadeau. Tutoiement."),
            "lignes": [
                {"qui": "Mia", "de": "Jonas hat am Samstag Geburtstag. Was schenken wir ihm?",
                 "fr": "Jonas a son anniversaire samedi. Qu'est-ce qu'on lui offre ?"},
                {"qui": "Tovo", "de": "Er kocht gern. Vielleicht ein gutes Kochbuch?",
                 "fr": "Il aime cuisiner. Peut-être un bon livre de cuisine ?"},
                {"qui": "Nina", "de": "Gute Idee. Ich schenke ihm ein Buch über italienische Küche.",
                 "fr": "Bonne idée. Je lui offre un livre sur la cuisine italienne."},
                {"qui": "Mia", "de": "Und wir machen einen Kuchen zusammen.",
                 "fr": "Et nous faisons un gâteau ensemble."},
                {"qui": "Tovo", "de": "Wann sagen wir ihm „Herzlichen Glückwunsch“?",
                 "fr": "Quand lui disons-nous « joyeux anniversaire » ?"},
                {"qui": "Mia", "de": "Am Samstag, um Punkt acht. Nicht früher!",
                 "fr": "Samedi, à huit heures pile. Pas plus tôt !"},
                {"qui": "Nina", "de": "Stimmt, man gratuliert nicht vorher in Deutschland.",
                 "fr": "C'est vrai, on ne félicite pas en avance en Allemagne."},
                {"qui": "Tovo", "de": "Und ich bringe Getränke mit. Was trinkt er gern?",
                 "fr": "Et j'apporte des boissons. Qu'est-ce qu'il aime boire ?"},
                {"qui": "Mia", "de": "Er trinkt gern Apfelsaft. Und er mag keinen Alkohol.",
                 "fr": "Il aime le jus de pomme. Et il n'aime pas l'alcool."},
            ],
            "explications": [
                {"expression": "Was schenken wir ihm?", "sens": "Qu'est-ce qu'on lui offre ?",
                 "note": "ihm est le datif de er (« à lui »). C'est le destinataire du cadeau."},
                {"expression": "um Punkt acht", "sens": "à huit heures pile",
                 "note": "Punkt = point, pile. Très allemand : la ponctualité est une "
                         "marque de respect."},
                {"expression": "man gratuliert", "sens": "on félicite",
                 "note": "man est le pronom indéfini « on » ; verbe à la 3e personne du "
                         "singulier."},
                {"expression": "vorher", "sens": "avant, auparavant",
                 "note": "opposé à nachher (après). Ici : ne pas féliciter avant le jour."},
            ],
        },
        "dialogues": [
            {
                "titre": 'Der Geburtstag von Jonas',
                "presentation": (
                    "Trois amis préparent l'anniversaire de Jonas. Ils organisent le cadeau. Tutoiement."
                ),
                "lignes": [
                    {"qui": 'Mia', "de": 'Jonas hat am Samstag Geburtstag. Was schenken wir ihm?', "fr": "Jonas a son anniversaire samedi. Qu'est-ce qu'on lui offre ?"},
                    {"qui": 'Tovo', "de": 'Er kocht gern. Vielleicht ein gutes Kochbuch?', "fr": 'Il aime cuisiner. Peut-être un bon livre de cuisine ?'},
                    {"qui": 'Nina', "de": 'Gute Idee. Ich schenke ihm ein Buch über italienische Küche.', "fr": 'Bonne idée. Je lui offre un livre sur la cuisine italienne.'},
                    {"qui": 'Mia', "de": 'Und wir machen einen Kuchen zusammen.', "fr": 'Et nous faisons un gâteau ensemble.'},
                    {"qui": 'Tovo', "de": 'Wann sagen wir ihm „Herzlichen Glückwunsch“?', "fr": 'Quand lui disons-nous « joyeux anniversaire » ?'},
                    {"qui": 'Mia', "de": 'Am Samstag, um Punkt acht. Nicht früher!', "fr": 'Samedi, à huit heures pile. Pas plus tôt !'},
                    {"qui": 'Nina', "de": 'Stimmt, man gratuliert nicht vorher in Deutschland.', "fr": "C'est vrai, on ne félicite pas en avance en Allemagne."},
                    {"qui": 'Tovo', "de": 'Und ich bringe Getränke mit. Was trinkt er gern?', "fr": "Et j'apporte des boissons. Qu'est-ce qu'il aime boire ?"},
                    {"qui": 'Mia', "de": 'Er trinkt gern Apfelsaft. Und er mag keinen Alkohol.', "fr": "Il aime le jus de pomme. Et il n'aime pas l'alcool."},
                ],
                "explications": [
                    {"expression": 'Was schenken wir ihm?', "sens": "Qu'est-ce qu'on lui offre ?", "note": "ihm est le datif de er (« à lui »). C'est le destinataire du cadeau."},
                    {"expression": 'um Punkt acht', "sens": 'à huit heures pile', "note": 'Punkt = point, pile. Très allemand : la ponctualité est une marque de respect.'},
                    {"expression": 'man gratuliert', "sens": 'on félicite', "note": 'man est le pronom indéfini « on » ; verbe à la 3e personne du singulier.'},
                    {"expression": 'vorher', "sens": 'avant, auparavant', "note": 'opposé à nachher (après). Ici : ne pas féliciter avant le jour.'},
                ],
            },
            {
                "titre": 'Frohe Weihnachten bei der Gastfamilie',
                "presentation": (
                    "Premier Noël en Allemagne. La famille d'accueil explique ses traditions. Vouvoiement avec les parents."
                ),
                "lignes": [
                    {"qui": 'Herr Hoffmann', "de": 'Wie feiert man Weihnachten in Madagaskar?', "fr": 'Comment fête-t-on Noël à Madagascar ?'},
                    {"qui": 'Ravaka', "de": 'Bei uns ist es warm. Man geht in die Kirche und isst mit der Familie.', "fr": "Chez nous, il fait chaud. On va à l'église et on mange en famille."},
                    {"qui": 'Frau Hoffmann', "de": 'In Deutschland ist Weihnachten am 24. Dezember, am Abend.', "fr": "En Allemagne, Noël, c'est le 24 décembre, le soir."},
                    {"qui": 'Ravaka', "de": 'Am 24. und nicht am 25.?', "fr": 'Le 24 et non le 25 ?'},
                    {"qui": 'Frau Hoffmann', "de": 'Genau. Der 24. ist Heiligabend. Da gibt es die Geschenke.', "fr": "Exactement. Le 24, c'est la veillée de Noël. C'est là qu'il y a les cadeaux."},
                    {"qui": 'Ravaka', "de": 'Und was schenkt man in Deutschland?', "fr": "Et qu'offre-t-on en Allemagne ?"},
                    {"qui": 'Herr Hoffmann', "de": 'Kleine Sachen: Bücher, Schokolade, manchmal selbst gemachte Geschenke.', "fr": 'De petites choses : des livres, du chocolat, parfois des cadeaux faits maison.'},
                    {"qui": 'Ravaka', "de": 'Das gefällt mir. Ich schenke Lena ein Buch über Madagaskar.', "fr": "Ça me plaît. J'offre à Lena un livre sur Madagascar."},
                    {"qui": 'Frau Hoffmann', "de": 'Das ist sehr lieb von Ihnen. Frohe Weihnachten!', "fr": "C'est très gentil de votre part. Joyeux Noël !"},
                ],
                "explications": [
                    {"expression": 'Wie feiert man …?', "sens": 'Comment fête-t-on … ?', "note": 'man pour une pratique générale, sans sujet identifiable.'},
                    {"expression": 'am 24. Dezember', "sens": 'le 24 décembre', "note": "am + ordinal écrit en chiffres + point. À l'oral : am vierundzwanzigsten Dezember."},
                    {"expression": 'Heiligabend', "sens": 'la veillée de Noël (24 déc.)', "note": 'Ne pas confondre avec Weihnachten, qui couvre les trois jours.'},
                    {"expression": 'selbst gemachte', "sens": 'faits maison', "note": "selbst = soi-même, gemacht = fait. L'adjectif s'accorde : selbst gemachte Geschenke."},
                ],
            },
        ],
        "resume": (
            "Le datif est le cas du destinataire : Ich schenke **der** Mutter Blumen, "
            "Ich helfe **meinem** Bruder. Avec deux compléments, la personne (datif) "
            "vient avant la chose (accusatif), sauf si la chose est un pronom. "
            "Féliciter : Herzlichen Glückwunsch! · Alles Gute zum Geburtstag! · Frohe "
            "Weihnachten! · Guten Rutsch! Points culturels : on ne félicite jamais "
            "un anniversaire en avance, et Noël se fête le 24 au soir."
        ),
        "essentiel": [
            "Datif : dem / der / dem / den + einem, einer, meinem",
            "schenken, geben, helfen, danken → datif",
            "Ordre : personne (datif) avant chose (accusatif)",
            "Herzlichen Glückwunsch! · Alles Gute zum Geburtstag! · Frohes neues Jahr!",
            "On ne souhaite JAMAIS l'anniversaire en avance, ni Noël le 23.",
        ],
    },
]

EXERCICES = []


def _ex(cle, lecon, type_, difficulte, consigne, questions, points=None):
    EXERCICES.append({
        "cle": cle, "module_cle": "c06", "lecon_cle": lecon, "type": type_,
        "difficulte": difficulte, "consigne": consigne, "questions": questions,
        "points": points or len(questions),
    })


# --- Leçon 1 : invitations ------------------------------------------------
_ex("c06-l01-ex01", "c06-l01", "qcm", "decouverte",
    "Choisissez la formule correcte.",
    [
        {"q": "Pour inviter un ami :",
         "choix": ["Hast du Lust, ins Kino zu gehen?", "Hast du Lust ins Kino gehen?",
                   "Du gehst ins Kino?", "Ins Kino zu gehen?"],
         "bonne": 0,
         "explication": "La proposition infinitive exige zu + infinitif à la fin."},
        {"q": "Pour accepter poliment :",
         "choix": ["Nein", "Gerne!", "Vielleicht nicht.", "Ich weiß nicht."], "bonne": 1,
         "explication": "Gerne! est l'acceptation standard, courte et polie."},
        {"q": "Pour refuser poliment :",
         "choix": ["Ich will nicht.", "Leider kann ich nicht.", "Nein.", "Das ist falsch."],
         "bonne": 1,
         "explication": "Leider adoucit le refus. C'est la forme attendue en allemand."},
        {"q": "« Ich habe ___ Zeit. » (négation)",
         "choix": ["nicht", "kein", "keine", "keinen"], "bonne": 2,
         "explication": "Zeit est un nom féminin : keine Zeit."},
        {"q": "Pour annuler un rendez-vous :",
         "choix": ["Ich muss absagen.", "Ich sage ab.", "Ich will nicht.", "Ich komme nicht."],
         "bonne": 0,
         "explication": "absagen = annuler. La formule polie : Ich muss leider absagen."},
    ])

_ex("c06-l01-ex02", "c06-l01", "complete", "entrainement",
    "Complétez avec le verbe séparable (einladen, mitbringen, absagen).",
    [
        {"q": "Ich ___ dich zum Essen ___ . (einladen)", "bonne": ["lade ... ein", "lade ein"],
         "explication": "einladen : lade … ein. La particule reste à la fin."},
        {"q": "Soll ich etwas ___? (mitbringen)", "bonne": ["mitbringen"],
         "explication": "Après un modal, le verbe séparable reste ENTIER à la fin."},
        {"q": "Ich muss leider ___ . (absagen)", "bonne": ["absagen"],
         "explication": "Après müssen, l'infinitif entier : absagen."},
        {"q": "Ich ___ für Samstag ___ . (zusagen)", "bonne": ["sage ... zu", "sage zu"],
         "explication": "zusagen : sage … zu. La particule zu à la fin."},
    ])

_ex("c06-l01-ex03", "c06-l01", "traduction", "entrainement",
    "Traduisez en allemand.",
    [
        {"q": "Ça te dit de venir ?",
         "bonne": ["Hast du Lust zu kommen?", "Hast du Lust, zu kommen?"],
         "explication": "Hast du Lust, zu kommen?"},
        {"q": "Malheureusement, je ne peux pas.",
         "bonne": ["Leider kann ich nicht.", "Leider kann ich nicht"],
         "explication": "Leider en tête, puis verbe + sujet."},
        {"q": "Je dois annuler.",
         "bonne": ["Ich muss absagen.", "Ich muss absagen"],
         "explication": "müssen + infinitif à la fin."},
        {"q": "C'est une bonne idée.",
         "bonne": ["Das ist eine gute Idee.", "Das ist eine gute Idee"],
         "explication": "L'adjectif s'accorde : eine gute Idee (féminin)."},
    ])

_ex("c06-l01-ex04", "c06-l01", "vrai_faux", "decouverte",
    "Vrai ou faux ?",
    [
        {"q": "« Leider kann ich nicht » est un refus poli.", "bonne": True,
         "explication": "Leider adoucit : c'est la formule attendue."},
        {"q": "« Ich will nicht » est la meilleure façon de refuser une invitation.",
         "bonne": False,
         "explication": "Trop direct : cela peut blesser. On emploie Leider kann ich nicht."},
        {"q": "« Hast du Lust, ins Kino zu gehen? » est correct.", "bonne": True,
         "explication": "zu + infinitif à la fin : la proposition infinitive est correcte."},
        {"q": "einladen est un verbe séparable.", "bonne": True,
         "explication": "Ich lade dich ein — la particule ein va à la fin."},
    ])

# --- Leçon 2 : le parfait -------------------------------------------------
_ex("c06-l02-ex01", "c06-l02", "qcm", "decouverte",
    "Choisissez l'auxiliaire ou la forme correcte.",
    [
        {"q": "« Ich ___ nach Berlin gefahren. »",
         "choix": ["habe", "bin", "ist", "hat"], "bonne": 1,
         "explication": "fahren est un mouvement avec un but : sein → ich bin gefahren."},
        {"q": "« Ich ___ Fußball gespielt. »",
         "choix": ["bin", "habe", "ist", "hat"], "bonne": 1,
         "explication": "spielen n'est pas un mouvement : haben → ich habe gespielt."},
        {"q": "Participe de sehen :",
         "choix": ["geseht", "gesehen", "geseht.", "seh"], "bonne": 1,
         "explication": "sehen est irrégulier : gesehen."},
        {"q": "Participe de arbeiten :",
         "choix": ["gearbeit", "gearbeitet", "arbeitet", "gearbeiten"], "bonne": 1,
         "explication": "Radical en -t : on ajoute -e- → gearbeitet."},
        {"q": "Participe de aufstehen :",
         "choix": ["geaufstanden", "aufgestanden", "aufgestehen", "gestanden auf"],
         "bonne": 1,
         "explication": "Séparable : particule + ge + participe → aufgestanden."},
    ])

_ex("c06-l02-ex02", "c06-l02", "complete", "entrainement",
    "Complétez avec hab/sein et le participe.",
    [
        {"q": "Ich ___ gestern gearbeitet. (auxiliaire)", "bonne": ["habe"],
         "explication": "arbeiten → haben : ich habe gearbeitet."},
        {"q": "Wir ___ ins Kino gegangen. (auxiliaire)", "bonne": ["sind"],
         "explication": "gehen est un mouvement : wir sind gegangen."},
        {"q": "Er ___ Kaffee getrunken. (auxiliaire)", "bonne": ["hat"],
         "explication": "trinken : haben → er hat getrunken."},
        {"q": "Sie ___ zu Hause geblieben. (auxiliaire)", "bonne": ["ist"],
         "explication": "bleiben se construit avec sein : sie ist geblieben."},
        {"q": "Ich ___ dich gestern angerufen. (auxiliaire)", "bonne": ["habe"],
         "explication": "anrufen : haben → ich habe angerufen."},
    ])

_ex("c06-l02-ex03", "c06-l02", "correction", "consolidation",
    "Corrigez le participe ou l'auxiliaire.",
    [
        {"q": "Ich habe nach Berlin gefahren.", "bonne": ["Ich bin nach Berlin gefahren."],
         "explication": "fahren : auxiliaire sein."},
        {"q": "Ich bin Fußball gespielt.", "bonne": ["Ich habe Fußball gespielt."],
         "explication": "spielen : auxiliaire haben."},
        {"q": "Ich habe gestudiert.", "bonne": ["Ich habe studiert."],
         "explication": "Les verbes en -ieren ne prennent pas ge-."},
        {"q": "Ich bin aufgestehen um sechs.", "bonne": ["Ich bin um sechs aufgestanden."],
         "explication": "aufstehen → aufgestanden, et l'heure passe avant le participe."},
    ])

_ex("c06-l02-ex04", "c06-l02", "traduction", "consolidation",
    "Traduisez au parfait.",
    [
        {"q": "J'ai joué au football.",
         "bonne": ["Ich habe Fußball gespielt.", "Ich habe Fußball gespielt"],
         "explication": "haben + participe à la fin : habe … gespielt."},
        {"q": "Nous sommes allés au cinéma.",
         "bonne": ["Wir sind ins Kino gegangen.", "Wir sind ins Kino gegangen"],
         "explication": "gehen : sein (mouvement) + gegangen."},
        {"q": "As-tu vu le film ?",
         "bonne": ["Hast du den Film gesehen?", "Hast du den Film gesehen"],
         "explication": "Question : auxiliaire en tête, participe à la fin."},
        {"q": "Je suis resté à la maison.",
         "bonne": ["Ich bin zu Hause geblieben.", "Ich bin zu Hause geblieben"],
         "explication": "bleiben : sein + geblieben."},
    ])

# --- Leçon 3 : fêtes et datif ---------------------------------------------
_ex("c06-l03-ex01", "c06-l03", "qcm", "decouverte",
    "Choisissez la forme correcte au datif.",
    [
        {"q": "« Ich schenke ___ Mutter Blumen. »",
         "choix": ["die", "der", "dem", "den"], "bonne": 1,
         "explication": "die Mutter → datif : der Mutter."},
        {"q": "« Ich helfe ___ Bruder. »",
         "choix": ["mein", "meinen", "meinem", "meiner"], "bonne": 2,
         "explication": "der Bruder → datif : meinem Bruder."},
        {"q": "« Ich gebe ___ Kind ein Buch. »",
         "choix": ["das", "dem", "den", "der"], "bonne": 1,
         "explication": "das Kind → datif : dem Kind."},
        {"q": "« Ich danke ___ . » (à toi)",
         "choix": ["du", "dich", "dir", "dein"], "bonne": 2,
         "explication": "danken entraîne le datif : dir."},
        {"q": "Ordre correct avec deux compléments :",
         "choix": ["Ich schenke ein Buch meiner Mutter.", "Ich schenke meiner Mutter ein Buch.",
                   "Ich meiner Mutter schenke ein Buch.", "Ich schenke meiner Mutter Bücher ein."],
         "bonne": 1,
         "explication": "Personne (datif) avant chose (accusatif)."},
    ])

_ex("c06-l03-ex02", "c06-l03", "complete", "entrainement",
    "Complétez avec l'article au datif.",
    [
        {"q": "Ich schenke ___ Freundin ein Buch.", "bonne": ["der"],
         "explication": "die Freundin → datif : der Freundin."},
        {"q": "Ich gebe ___ Kind einen Apfel.", "bonne": ["dem"],
         "explication": "das Kind → datif : dem Kind."},
        {"q": "Ich helfe ___ Eltern. (les parents)", "bonne": ["den"],
         "explication": "Pluriel au datif : den Eltern (avec -n au nom)."},
        {"q": "Ich danke ___ Lehrer. (le professeur)", "bonne": ["dem"],
         "explication": "der Lehrer → datif : dem Lehrer."},
        {"q": "Ich schenke ___ Bruder eine Karte.", "bonne": ["meinem"],
         "explication": "mein + masculin datif : meinem Bruder."},
    ])

_ex("c06-l03-ex03", "c06-l03", "appariement", "entrainement",
    "Associez chaque fête à sa formule.",
    [
        {"q": "Geburtstag", "bonne": ["Herzlichen Glückwunsch!"], "explication": "Anniversaire : Herzlichen Glückwunsch!"},
        {"q": "Weihnachten", "bonne": ["Frohe Weihnachten!"], "explication": "Noël : Frohe Weihnachten!"},
        {"q": "Silvester", "bonne": ["Guten Rutsch!"], "explication": "31 décembre : Guten Rutsch!"},
        {"q": "Neues Jahr", "bonne": ["Frohes neues Jahr!"], "explication": "Nouvel An : Frohes neues Jahr!"},
        {"q": "Ostern", "bonne": ["Frohe Ostern!"], "explication": "Pâques : Frohe Ostern!"},
    ])

_ex("c06-l03-ex04", "c06-l03", "traduction", "consolidation",
    "Traduisez en allemand.",
    [
        {"q": "J'offre des fleurs à ma mère.",
         "bonne": ["Ich schenke meiner Mutter Blumen.", "Ich schenke meiner Mutter Blumen"],
         "explication": "Datif (meiner Mutter) + accusatif (Blumen)."},
        {"q": "Joyeux anniversaire !",
         "bonne": ["Alles Gute zum Geburtstag!", "Herzlichen Glückwunsch zum Geburtstag!"],
         "explication": "Les deux formules sont correctes ; la première est la plus courante."},
        {"q": "Joyeux Noël !",
         "bonne": ["Frohe Weihnachten!", "Frohe Weihnachten"],
         "explication": "Formule fixe : Frohe Weihnachten!"},
        {"q": "J'aide mon frère.",
         "bonne": ["Ich helfe meinem Bruder."],
         "explication": "helfen + datif : meinem Bruder."},
    ])

# --- Leçon 1 bis : pronoms accusatifs --------------------------------------
_ex("c06-l01-ex05", "c06-l01", "qcm", "entrainement",
    "Remplacez le nom par le pronom correct.",
    [
        {"q": "« Kennst du Jonas? — Ja, ich kenne ___ . »",
         "choix": ["er", "ihn", "ihm", "es"], "bonne": 1,
         "explication": "Jonas est masculin, complément d'objet direct : ihn."},
        {"q": "« Wo ist die Einladung? — Ich habe ___ schon. »",
         "choix": ["sie", "ihn", "es", "ihm"], "bonne": 0,
         "explication": "die Einladung est féminin : sie (identique au nominatif)."},
        {"q": "« Hast du das Geschenk? — Ja, ich habe ___ . »",
         "choix": ["sie", "ihn", "es", "euch"], "bonne": 2,
         "explication": "das Geschenk est neutre : es (identique au nominatif)."},
        {"q": "« Ladet ihr uns ein? — Ja, wir laden ___ ein. »",
         "choix": ["sie", "euch", "uns", "mich"], "bonne": 1,
         "explication": "vous, tutoiement pluriel, accusatif : euch."},
        {"q": "« Er ruft ___ heute Abend an. » (moi)",
         "choix": ["mir", "mich", "ich", "meiner"], "bonne": 1,
         "explication": "anrufen + accusatif : mich."},
    ])

_ex("c06-l01-ex06", "c06-l01", "vrai_faux", "entrainement",
    "Vrai ou faux ?",
    [
        {"q": "À l'accusatif, « er » devient « ihn ».", "bonne": True,
         "explication": "er → ihn, comme der → den."},
        {"q": "« sie » change de forme à l'accusatif.", "bonne": False,
         "explication": "sie reste sie à l'accusatif, singulier comme pluriel."},
        {"q": "« Ich rufe heute ihn an » est la place habituelle du pronom.", "bonne": False,
         "explication": "Le pronom vient juste après le verbe conjugué : Ich rufe ihn heute an."},
        {"q": "helfen demande l'accusatif.", "bonne": False,
         "explication": "helfen demande le datif : Sie hilft mir."},
        {"q": "« dich » est l'accusatif de « du ».", "bonne": True,
         "explication": "du → dich à l'accusatif."},
    ])

# --- Leçon 3 bis : war et hatte -------------------------------------------
_ex("c06-l03-ex05", "c06-l03", "qcm", "decouverte",
    "Choisissez la forme correcte du prétérit.",
    [
        {"q": "« Ich ___ gestern bei meiner Oma. »",
         "choix": ["war", "hatte", "bin", "wäre"], "bonne": 0,
         "explication": "sein au prétérit : ich war."},
        {"q": "« Wir ___ viel Spaß auf der Party. »",
         "choix": ["waren", "hatten", "sind", "haben"], "bonne": 1,
         "explication": "haben au prétérit : wir hatten."},
        {"q": "« Wo ___ du am Wochenende? »",
         "choix": ["hattest", "warst", "bist", "hatte"], "bonne": 1,
         "explication": "du de sein au prétérit : warst."},
        {"q": "Quelle phrase est incorrecte ?",
         "choix": ["Ich war in Berlin.", "Ich hatte keine Zeit.",
                   "Ich habe gewesen in Berlin.", "Das war super!"],
         "bonne": 2,
         "explication": "« Ich habe gewesen » n'existe pas : on dit Ich war."},
        {"q": "« Wie ___ das Fest? »",
         "choix": ["war", "hatte", "ist", "hat"], "bonne": 0,
         "explication": "Comment était la fête ? — Wie war das Fest?"},
    ])

_ex("c06-l03-ex06", "c06-l03", "complete", "entrainement",
    "Complétez avec le prétérit de sein ou haben.",
    [
        {"q": "Ich ___ gestern im Kino. (sein)", "bonne": ["war"],
         "explication": "ich war = j'étais."},
        {"q": "Wir ___ keine Zeit. (haben)", "bonne": ["hatten"],
         "explication": "wir hatten = nous avions."},
        {"q": "___ du ein Geschenk? (haben)", "bonne": ["Hattest", "hattest"],
         "explication": "du hattest = tu avais."},
        {"q": "Wo ___ ihr am Wochenende? (sein)", "bonne": ["wart"],
         "explication": "ihr wart = vous étiez."},
        {"q": "Das Fest ___ sehr schön. (sein)", "bonne": ["war"],
         "explication": "er/sie/es war = il/elle était."},
    ])

# --- Évaluation de fin de chapitre ----------------------------------------
_ex("c06-exam", "c06-l01", "evaluation", "consolidation",
    "Évaluation du chapitre 6 — toutes les leçons.",
    [
        {"q": "Correction de « Hast du Lust ins Kino gehen? »",
         "choix": ["Hast du Lust, ins Kino zu gehen?", "Hast du Lust ins Kino zu gehen?",
                   "Hast du Lust, ins Kino gehen?", "Hast du Lust, gehen ins Kino zu?"],
         "bonne": 0,
         "explication": "zu + infinitif à la fin, virgule après Lust."},
        {"q": "Refus poli :",
         "choix": ["Nein!", "Leider kann ich nicht.", "Ich will nicht.", "Das geht nicht."],
         "bonne": 1,
         "explication": "Leider adoucit le refus."},
        {"q": "« Ich ___ nach Berlin gefahren. »",
         "choix": ["habe", "bin", "ist", "hat"], "bonne": 1,
         "explication": "fahren : auxiliaire sein."},
        {"q": "« Ich ___ Fußball gespielt. »",
         "choix": ["bin", "habe", "ist", "hat"], "bonne": 1,
         "explication": "spielen : auxiliaire haben."},
        {"q": "Participe de aufstehen :",
         "choix": ["geaufstanden", "aufgestanden", "aufgestehen", "aufstand"], "bonne": 1,
         "explication": "Séparable : particule + ge + participe."},
        {"q": "Participe de studieren :",
         "choix": ["gestudiert", "studiert", "studierte", "gestudieren"], "bonne": 1,
         "explication": "Les verbes en -ieren ne prennent pas ge-."},
        {"q": "« Ich schenke ___ Mutter Blumen. »",
         "choix": ["die", "der", "dem", "den"], "bonne": 1,
         "explication": "Féminin au datif : der Mutter."},
        {"q": "« Ich helfe ___ Bruder. »",
         "choix": ["mein", "meinen", "meinem", "meine"], "bonne": 2,
         "explication": "Masculin au datif : meinem Bruder."},
        {"q": "Ordre correct :",
         "choix": ["Ich schenke ein Buch meiner Mutter.", "Ich schenke meiner Mutter ein Buch.",
                   "Ich meiner Mutter ein Buch schenke.", "Ein Buch schenke meiner Mutter ich."],
         "bonne": 1,
         "explication": "Personne (datif) avant chose (accusatif)."},
        {"q": "Que ne faut-il jamais faire en Allemagne ?",
         "choix": ["Offrir des fleurs", "Souhaiter l'anniversaire en avance",
                   "Apporter un gâteau", "Inviter des amis"],
         "bonne": 1,
         "explication": "Cela porterait malheur : on attend le jour même."},
        {"q": "Traduisez : « Nous sommes allés au cinéma. »",
         "bonne": ["Wir sind ins Kino gegangen.", "Wir sind ins Kino gegangen"],
         "explication": "sein + gegangen, complément avant le participe."},
        {"q": "Traduisez : « J'offre un livre à mon frère. »",
         "bonne": ["Ich schenke meinem Bruder ein Buch.", "Ich schenke meinem Bruder ein Buch"],
         "explication": "Datif (meinem Bruder) puis accusatif (ein Buch)."},
    ])

MODULE = [{
    "cle": "c06",
    "numero": 6,
    "genre": "chapitre",
    "titre_de": "Zeit mit Freunden",
    "titre_fr": "Du temps avec les amis",
    "resume_fr": ("Inviter, accepter et refuser poliment. Raconter au passé avec le "
                  "parfait. Fêter un anniversaire et employer le datif."),
    "objectifs": [
        "Inviter, accepter, refuser et annuler poliment.",
        "Former le passé composé avec haben et sein.",
        "Raconter son week-end et ses sorties.",
        "Féliciter et offrir un cadeau.",
        "Employer le datif après schenken, geben, helfen, danken.",
    ],
    "grammaire": "Le parfait (Perfekt) : haben/sein + participe\nAuxiliaire sein : mouvements, changements d'état, sein/bleiben\nParticipes réguliers et irréguliers\nParticipes séparables\nLe datif (dem, der, den)",
    "lecons": LEÇONS,
    "exercices": EXERCICES,
}]
